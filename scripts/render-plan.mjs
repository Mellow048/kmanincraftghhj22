#!/usr/bin/env node
/**
 * Splits one composition into frame ranges, so a long film can be rendered by
 * several machines side by side and joined afterwards (.github/workflows/render.yml).
 *
 *   node scripts/render-plan.mjs in-this-town-monster-egg
 *   node scripts/render-plan.mjs the-hallway --chunk 270 --max 20 --scale 0.5
 *
 * Prints key=value lines, and inside GitHub Actions also appends them to $GITHUB_OUTPUT:
 *   matrix={"include":[{"index":"00","from":0,"to":264}, …]}
 *   chunks=20  frames=5300  fps=30  size=540x960
 *
 * A chunk is about nine seconds of film (--chunk 270 frames), and there are at most twenty
 * (--max 20): that is how many jobs a free GitHub account runs at once. A 20-second short
 * becomes three chunks, a three-minute film twenty.
 * It asks Remotion for the length, so it is right for every film, with or without narration.
 */
import fs from "node:fs";
import path from "node:path";
import process from "node:process";
import { fileURLToPath } from "node:url";
import { bundle } from "@remotion/bundler";
import { openBrowser, selectComposition } from "@remotion/renderer";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const opt = (name, fallback) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 && args[i + 1] !== undefined ? args[i + 1] : fallback;
};
const id = args[0];
if (!id || id.startsWith("--")) {
  console.error("Usage: node scripts/render-plan.mjs <composition> [--chunk 270] [--max 20] [--scale 1]");
  process.exit(1);
}
const perChunk = Math.max(30, Number(opt("chunk", "270")) || 270);
const maxArg = opt("max", "").trim();
const scale = Number(opt("scale", "1")) || 1;
const framesArg = opt("frames", "").trim();
const chrome = opt("chrome", process.env.REMOTION_CHROME || null);
const gl = opt("gl", process.env.REMOTION_GL || "swangle");

const log = (...parts) => console.error(...parts);

// Diagnostics: which staged plan.json files exist on disk right now (golems 404 hunt)
try {
  const staged = fs.existsSync(path.join(root, "public", "mc-preview"))
    ? fs.readdirSync(path.join(root, "public", "mc-preview"), { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name)
    : [];
  for (const slug of staged) {
    const pj = path.join(root, "public", "mc-preview", slug, "short", "plan.json");
    console.error(`render-plan diag: public/mc-preview/${slug}/short/plan.json exists=${fs.existsSync(pj)}`);
  }
} catch (e) { console.error(`render-plan diag failed: ${e}`); }

log(`Bundling to measure ${id}…`);
const bundleOut = path.join(root, "node_modules", ".cache", "render-plan-bundle");
const serveUrl = await bundle({ entryPoint: path.join(root, "src", "index.ts"), publicDir: path.join(root, "public"), outDir: bundleOut });
// Some staged plan.json files intermittently 404 from the bundle server (golems) even though
// they exist under public/ — copy each staged short/ dir into the bundle output explicitly.
try {
  const mcRoot = path.join(root, "public", "mc-preview");
  if (fs.existsSync(mcRoot)) {
    for (const slug of fs.readdirSync(mcRoot, { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name)) {
      const srcDir = path.join(mcRoot, slug, "short");
      if (!fs.existsSync(path.join(srcDir, "plan.json"))) continue;
      const dstDir = path.join(bundleOut, "public", "mc-preview", slug, "short");
      fs.mkdirSync(dstDir, { recursive: true });
      for (const f of fs.readdirSync(srcDir)) fs.copyFileSync(path.join(srcDir, f), path.join(dstDir, f));
      console.error(`render-plan diag: copied staged short/ for ${slug} into bundle public`);
    }
  }
} catch (e) { console.error(`render-plan diag copy failed: ${e}`); }
const chromiumOptions = { gl };
const browser = await openBrowser("chrome", { browserExecutable: chrome, chromiumOptions });
let composition;
try {
  composition = await selectComposition({ serveUrl, id, puppeteerInstance: browser, browserExecutable: chrome, chromiumOptions });
} catch (error) {
  log(`No composition "${id}": ${String(error?.message ?? error).split("\n")[0]}`);
  try { await browser.close({ silent: true }); } catch { /* close errors must not mask the real failure */ }
  process.exit(1);
}
await browser.close({ silent: true });

const frames = composition.durationInFrames;
if (!Number.isFinite(frames) || frames <= 0) {
  // NaN duration (e.g. a plan shot with endFrame undefined poisons Math.max in metadata)
  // would silently produce an empty matrix and a mysteriously dead run — fail loudly instead.
  console.error(`render-plan: ${id} reported durationInFrames=${composition.durationInFrames} (fps=${composition.fps}, ${composition.width}x${composition.height}) — refusing empty plan; check staged plan.json (mcshort/build.py).`);
  process.exit(1);
}
// THE THREE-MINUTE WALL (the owner, 2026-11-14: "add a strict rule, no over 3 minutes"). A vertical video over 3:00
// is not a YouTube Short. Such a film is not rendered at all: cut it or split it first.
if (composition.height > composition.width && frames / composition.fps > 180) {
  console.error(`${id} is ${(frames / composition.fps).toFixed(1)}s. STRICT RULE: no vertical film runs over three minutes (YouTube would not treat it as a Short). It will not be rendered. Cut lines (scripts/trim-narration.py) or split the story into parts.`);
  process.exit(1);
}
let ranges = [[0, frames - 1]];
if (framesArg) {
  ranges = framesArg.split(",").map((part) => {
    const m = /^(\d+)\s*-\s*(\d+)$/.exec(part.trim());
    if (!m) {
      log(`Invalid --frames range "${part}". Use e.g. 0-1694 or 0-1694,2102-2317`);
      process.exit(1);
    }
    const a = Math.max(0, Math.min(frames - 1, Number(m[1])));
    const b = Math.max(a, Math.min(frames - 1, Number(m[2])));
    return [a, b];
  });
}
const targetFrames = ranges.reduce((s, [a, b]) => s + (b - a + 1), 0);
// Long 16:9 StoryTime films (9-15 min) split across up to 40 runners unless --max was pinned,
// keeping per-job swangle render times comfortably below GitHub's 120-minute ceiling.
const autoMax = composition.width > composition.height && targetFrames >= 7200 ? 40 : 20;
const maxChunks = Math.max(1, Number(maxArg || autoMax) || autoMax);
const include = [];
let idx = 0;
for (const [ra, rb] of ranges) {
  const span = rb - ra + 1;
  const subCount = Math.max(1, Math.min(maxChunks, Math.ceil(span / perChunk)));
  for (let i = 0; i < subCount; i++) {
    const from = ra + Math.floor((i * span) / subCount);
    const to = ra + Math.floor(((i + 1) * span) / subCount) - 1;
    include.push({ index: String(idx++).padStart(2, "0"), from, to, range: `${ra}-${rb}` });
  }
}
const count = include.length;
// H.264 needs whole, even pixels, and Remotion fails in the middle of a render when a scale
// such as 0.667 gives 1280.64. Say so here, in seconds, not there, after minutes.
const width = composition.width * scale;
const height = composition.height * scale;
if (![width, height].every((n) => Number.isInteger(n) && n % 2 === 0)) {
  log(
    `Scale ${scale} turns ${composition.width}x${composition.height} into ${width}x${height}. ` +
      "Both sides must be whole, even numbers. Use 1, 0.75, 0.5 or 0.25.",
  );
  process.exit(1);
}

log(`${id}: rendering ${targetFrames}/${frames} frames at ${composition.fps} fps (${(targetFrames / composition.fps).toFixed(1)}s) → ${count} chunk${count === 1 ? "" : "s"}`);
const answer =
  [
    `matrix=${JSON.stringify({ include })}`,
    `chunks=${count}`,
    `frames=${targetFrames}`,
    `total_frames=${frames}`,
    `fps=${composition.fps}`,
    `size=${width}x${height}`,
  ].join("\n") + "\n";
// Written to the file directly, not through a shell redirect: a first run also prints
// the browser download to stdout, and GitHub rejects an output file with stray lines.
if (process.env.GITHUB_OUTPUT) fs.appendFileSync(process.env.GITHUB_OUTPUT, answer);
process.stdout.write(answer);
process.exit(0);
