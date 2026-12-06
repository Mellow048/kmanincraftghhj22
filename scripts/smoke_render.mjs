#!/usr/bin/env node
/**
 * smoke_render.mjs — Render key FX/opening/closing frames of one short in a single Chrome pass
 * and stitch them into a labeled visual contact sheet (`out/smoke/<slug>/sheet.png`).
 *
 * Usage:
 *   npm run smoke -- <slug-or-CompId> [--scale=0.35]
 */
import { existsSync, mkdirSync, readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";

const ROOT = process.cwd();
const args = process.argv.slice(2);
const target = args.find((a) => !a.startsWith("-"));
const scaleArg = args.find((a) => a.startsWith("--scale="));
const SCALE = scaleArg ? Number(scaleArg.split("=")[1]) : 0.35;

if (!target) {
  console.error("Usage: npm run smoke -- <slug-or-CompId> [--scale=0.35]");
  process.exit(1);
}

// Resolve slug + Remotion CompId
let slug = target;
let compId = target;
const projDir = path.join(ROOT, "projects");
if (existsSync(path.join(projDir, target, "anim", "project.json"))) {
  const cfg = JSON.parse(readFileSync(path.join(projDir, target, "anim", "project.json"), "utf8"));
  slug = cfg.slug || target;
  compId = cfg.comp || target;
} else {
  for (const name of execFileSync("ls", [projDir], { encoding: "utf8" }).trim().split(/\s+/)) {
    const p = path.join(projDir, name, "anim", "project.json");
    if (!existsSync(p)) continue;
    const cfg = JSON.parse(readFileSync(p, "utf8"));
    if ([cfg.comp, cfg.comp60, cfg.slug].includes(target)) {
      slug = cfg.slug || name;
      compId = cfg.comp;
      break;
    }
  }
}

const shortDir = path.join(ROOT, "public", "mc-preview", slug, "short");
const planPath = path.join(shortDir, "plan.json");
const dirPath = path.join(shortDir, "direction.json");
if (!existsSync(planPath) || !existsSync(dirPath)) {
  console.error(`Missing staged plan/direction under ${shortDir}. Run: npm run stage -- ${slug}`);
  process.exit(1);
}

const plan = JSON.parse(readFileSync(planPath, "utf8"));
const dir = JSON.parse(readFileSync(dirPath, "utf8")).shots || {};
const fxKeys = ["cracks", "blockfx", "outlines", "waves", "doors", "bells", "items", "soulFlames",
                "tethers", "wallClocks", "brains", "muscleGates", "pouches", "computers", "toilets", "booms", "shatter"];

// Pick Frame 0, key FX shots (up to 6 evenly spread), and the last shot (<= 8 total)
const picked = [];
const addPick = (shot, tag) => {
  const len = shot.endFrame - shot.startFrame;
  const f = shot.shotId === plan.shots[0]?.shotId ? 0 : shot.startFrame + Math.min(Math.max(6, Math.floor(len * 0.45)), len - 1);
  if (!picked.some((p) => p.shotId === shot.shotId)) picked.push({ shotId: shot.shotId, frame: f, tag });
};

if (plan.shots.length) addPick(plan.shots[0], "hook");
const fxShots = plan.shots.filter((s) => {
  const d = dir[s.shotId] || {};
  return fxKeys.some((k) => d[k] && (!Array.isArray(d[k]) || d[k].length > 0));
});
const stride = Math.max(1, Math.ceil(fxShots.length / 6));
for (let i = 0; i < fxShots.length && picked.length < 7; i += stride) {
  const s = fxShots[i];
  const d = dir[s.shotId] || {};
  const found = fxKeys.filter((k) => d[k] && (!Array.isArray(d[k]) || d[k].length > 0)).slice(0, 2).join("+");
  addPick(s, found || "fx");
}
if (plan.shots.length > 1) addPick(plan.shots[plan.shots.length - 1], "loop/end");

const outDir = path.join(ROOT, "out", "smoke", slug);
mkdirSync(outDir, { recursive: true });
const chromiumOptions = { gl: "swangle" };

console.log(`Bundling for ${compId} (${picked.length} keyframes: ${picked.map((p) => `${p.shotId}@${p.frame}`).join(", ")})...`);
const serveUrl = await bundle({ entryPoint: path.join(ROOT, "src", "index.ts"), publicDir: path.join(ROOT, "public") });
const browser = await openBrowser("chrome", { chromiumOptions });

try {
  const composition = await selectComposition({ serveUrl, id: compId, puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000 });
  for (const p of picked) {
    const outPng = path.join(outDir, `shot_${p.shotId}_f${p.frame}.png`);
    console.log(`  rendering shot ${p.shotId} (frame ${p.frame}, ${p.tag})...`);
    await renderStill({ composition, serveUrl, output: outPng, frame: p.frame, scale: SCALE, imageFormat: "png", puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000 });
    p.file = outPng;
  }
} finally {
  await browser.close({ silent: true });
}

// Build labeled contact sheet via Python Pillow
const pyScript = `
import json, pathlib
from PIL import Image, ImageDraw
items = json.loads(${JSON.stringify(JSON.stringify(picked))})
imgs = [Image.open(x["file"]).convert("RGB") for x in items]
w, h = imgs[0].size
cols = min(4, len(imgs))
rows = (len(imgs) + cols - 1) // cols
pad = 12
sheet = Image.new("RGB", (cols * w + (cols + 1) * pad, rows * (h + 28) + pad), (18, 20, 26))
draw = ImageDraw.Draw(sheet)
for idx, (im, meta) in enumerate(zip(imgs, items)):
    r, c = divmod(idx, cols)
    x, y = pad + c * (w + pad), pad + r * (h + 28)
    sheet.paste(im, (x, y + 24))
    draw.text((x + 6, y + 4), f"[{meta['shotId']}] f={meta['frame']} ({meta['tag']})", fill=(255, 224, 102))
out = pathlib.Path(${JSON.stringify(path.join(outDir, "sheet.png"))})
sheet.save(out)
print(f"Wrote contact sheet: {out}")
`;
execFileSync("python3", ["-c", pyScript], { stdio: "inherit" });
