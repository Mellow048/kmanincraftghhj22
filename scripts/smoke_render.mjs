#!/usr/bin/env node
/**
 * smoke_render.mjs — Render key frames across ALL shots of one short in a single Chrome pass
 * and stitch them into annotated 4x4 visual audit contact sheets:
 *   out/smoke/<slug>/sheet.png, sheet_2.png, ...
 *
 * Each panel includes:
 *   [shotId] f=<frame> (<camPreset> | look=<looks>)
 *   "<exact spoken narration.md text>"
 *
 * Usage:
 *   npm run smoke -- <slug-or-CompId> [--scale=0.32] [--shots=01,05] [--quick] [--resume]
 */
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import os from "node:os";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";

const ROOT = process.cwd();
const args = process.argv.slice(2);
const target = args.find((a) => !a.startsWith("-"));
const scaleArg = args.find((a) => a.startsWith("--scale="));
const shotsArg = args.find((a) => a.startsWith("--shots="));
const concArg = args.find((a) => a.startsWith("--concurrency="));
const QUICK = args.includes("--quick");
const RESUME = args.includes("--resume");
const SCALE = scaleArg ? Number(scaleArg.split("=")[1]) : 0.22;
const DEFAULT_CONC = os.cpus().length <= 4 ? 1 : 2;
const CONCURRENCY = Math.max(1, Math.min(3, concArg ? Number(concArg.split("=")[1]) || DEFAULT_CONC : DEFAULT_CONC));
const ONLY_SHOTS = shotsArg ? new Set(shotsArg.split("=")[1].split(",").map((s) => s.trim()).filter(Boolean)) : null;

if (!target) {
  console.error("Usage: npm run smoke -- <slug-or-CompId> [--scale=0.22] [--concurrency=2] [--shots=01,05] [--quick] [--resume]");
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
const akPath = path.join(projDir, slug, "anim", "autokey.json");
const narPath = path.join(projDir, slug, "narration.md");

if (!existsSync(planPath) || !existsSync(dirPath)) {
  console.error(`Missing staged plan/direction under ${shortDir}. Run: npm run stage -- ${slug}`);
  process.exit(1);
}

const plan = JSON.parse(readFileSync(planPath, "utf8"));
const dir = JSON.parse(readFileSync(dirPath, "utf8")).shots || {};
const akShots = existsSync(akPath) ? (JSON.parse(readFileSync(akPath, "utf8")).shots || {}) : {};
const dirMtimeMs = statSync(dirPath).mtimeMs;

// Parse narration lines by cue id
const narLines = {};
if (existsSync(narPath)) {
  for (const line of readFileSync(narPath, "utf8").split(/\r?\n/)) {
    const m = line.trim().match(/^\[(\d+[a-z]?)\]\s+(.+)$/);
    if (m) narLines[m[1]] = m[2].trim();
  }
}

function summarizeShot(shotId) {
  const ak = akShots[shotId] || {};
  const preset = ak.cam?.shot || dir[shotId]?.cam?.shot || "cam";
  const figs = ak.figs || {};
  const looks = Object.entries(figs)
    .map(([fid, fspec]) => (fspec?.look ? `${fid}->${Array.isArray(fspec.look) ? "pt" : fspec.look}` : null))
    .filter(Boolean)
    .slice(0, 2);
  const actTags = Object.entries(ak.acts || {})
    .flatMap(([fid, lst]) => (lst || []).slice(0, 1).map((a) => `${fid}:${a.kind}`))
    .slice(0, 2);
  const parts = [preset];
  if (looks.length) parts.push(looks.join(","));
  else if (actTags.length) parts.push(actTags.join(","));
  return parts.join(" | ");
}

const allFrames = [];
for (let i = 0; i < plan.shots.length; i++) {
  const s = plan.shots[i];
  const len = Math.max(1, s.endFrame - s.startFrame);
  const metaLabel = summarizeShot(s.shotId);
  const text = narLines[s.shotId] || "";
  if (i === 0) {
    allFrames.push({ shotId: s.shotId, frame: 0, meta: `hook f0 | ${metaLabel}`, text });
    if (len >= 48) {
      const fMid = s.startFrame + Math.floor(len * 0.6);
      allFrames.push({ shotId: s.shotId, frame: fMid, meta: metaLabel, text });
    }
  } else {
    const subCount = (akShots[s.shotId]?.cam?.shots || []).length;
    if (!QUICK && subCount >= 2 && len >= 36) {
      const f1 = s.startFrame + Math.max(4, Math.floor(len * 0.25));
      const f2 = s.startFrame + Math.min(len - 4, Math.floor(len * 0.78));
      allFrames.push({ shotId: s.shotId, frame: f1, meta: `subA | ${metaLabel}`, text });
      allFrames.push({ shotId: s.shotId, frame: f2, meta: `subB | ${metaLabel}`, text });
    } else {
      const f = s.startFrame + Math.min(Math.max(4, Math.floor(len * 0.48)), len - 1);
      allFrames.push({ shotId: s.shotId, frame: f, meta: metaLabel, text });
    }
  }
}

let toRender = allFrames;
if (QUICK) {
  const maxQuick = allFrames.length > 50 ? 16 : 8;
  const step = Math.max(1, Math.floor(allFrames.length / maxQuick));
  const picked = [];
  for (let i = 0; i < allFrames.length && picked.length < maxQuick - 1; i += step) picked.push(allFrames[i]);
  if (allFrames.length > 1 && !picked.includes(allFrames[allFrames.length - 1])) {
    picked.push(allFrames[allFrames.length - 1]);
  }
  toRender = picked;
} else if (ONLY_SHOTS) {
  toRender = allFrames.filter((x) => ONLY_SHOTS.has(x.shotId));
}

const outDir = path.join(ROOT, "out", "smoke", slug);
mkdirSync(outDir, { recursive: true });
const chromiumOptions = { gl: "swangle" };

if (RESUME) {
  const before = toRender.length;
  toRender = toRender.filter((p) => {
    const outPng = path.join(outDir, `shot_${p.shotId}_f${p.frame}.png`);
    if (!existsSync(outPng)) return true;
    const st = statSync(outPng);
    return st.size <= 0 || st.mtimeMs < dirMtimeMs - 1000;
  });
  console.log(`Resuming smoke: reusing ${before - toRender.length} fresh frame(s), rendering ${toRender.length}.`);
}

const renderErrors = [];
if (toRender.length > 0) {
  console.log(`Bundling for ${compId} (${toRender.length}/${allFrames.length} frames @ scale=${SCALE}, concurrency=${CONCURRENCY})...`);
  const serveUrl = await bundle({ entryPoint: path.join(ROOT, "src", "index.ts"), publicDir: path.join(ROOT, "public") });

  const BATCH_SIZE = 12;
  for (let batchStart = 0; batchStart < toRender.length; batchStart += BATCH_SIZE) {
    const batch = toRender.slice(batchStart, batchStart + BATCH_SIZE);
    const browser = await openBrowser("chrome", { chromiumOptions });
    try {
      const composition = await selectComposition({ serveUrl, id: compId, puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000 });
      let nextIdx = 0;
      const worker = async () => {
        while (true) {
          const localIdx = nextIdx++;
          if (localIdx >= batch.length) break;
          const globalIdx = batchStart + localIdx;
          const p = batch[localIdx];
          const outPng = path.join(outDir, `shot_${p.shotId}_f${p.frame}.png`);
          if ((globalIdx + 1) % 6 === 1 || globalIdx === toRender.length - 1) {
            console.log(`  rendering [${globalIdx + 1}/${toRender.length}] shot ${p.shotId} f=${p.frame} (${p.meta})...`);
          }
          for (let attempt = 1; attempt <= 2; attempt++) {
            const attemptErrors = [];
            try {
              await renderStill({
                composition,
                serveUrl,
                output: outPng,
                frame: p.frame,
                scale: SCALE,
                imageFormat: "png",
                puppeteerInstance: browser,
                chromiumOptions,
                timeoutInMilliseconds: 240000,
                onBrowserLog: (log) => {
                  if (log.type === "error") attemptErrors.push(`shot ${p.shotId} f=${p.frame}: ${log.text}`);
                },
              });
              renderErrors.push(...attemptErrors);
              break;
            } catch (err) {
              if (attempt === 2) {
                renderErrors.push(...attemptErrors);
                throw err;
              }
              console.warn(`  retrying shot ${p.shotId} f=${p.frame} after transient error: ${String(err?.message || err).slice(0, 120)}`);
            }
          }
          p.file = outPng;
        }
      };
      await Promise.all(Array.from({ length: Math.min(CONCURRENCY, Math.max(1, batch.length)) }, () => worker()));
    } finally {
      await browser.close({ silent: true });
    }
  }
}

if (renderErrors.length) {
  console.error(`Browser errors detected during smoke render (${renderErrors.length}):`);
  for (const e of renderErrors.slice(0, 10)) console.error(`  - ${e}`);
  process.exit(1);
}

// Assemble contact sheets (16 tiles per sheet) from fresh tiles on disk
const sheetItems = (QUICK ? toRender : allFrames)
  .map((item) => {
    const fpath = path.join(outDir, `shot_${item.shotId}_f${item.frame}.png`);
    const fresh = existsSync(fpath) && statSync(fpath).mtimeMs >= dirMtimeMs - 1000;
    return fresh ? { ...item, file: fpath } : null;
  })
  .filter(Boolean);

const pyScript = `
import json, pathlib, textwrap
from PIL import Image, ImageDraw, ImageFont

items = json.loads(${JSON.stringify(JSON.stringify(sheetItems))})
if not items:
    raise SystemExit("No fresh tiles available to build audit sheet!")

out_dir = pathlib.Path(${JSON.stringify(outDir)})
for old in out_dir.glob("sheet*.png"):
    old.unlink()

imgs = []
for x in items:
    im = Image.open(x["file"]).convert("RGB")
    extrema = im.getextrema()
    if all(lo == hi for (lo, hi) in extrema):
        raise SystemExit(f"BLANK/SOLID TILE DETECTED: {x['file']} (extrema={extrema})")
    imgs.append(im)

w, h = imgs[0].size
header_h = 64
cols = 4
per_sheet = 16
pad = 12
font = ImageFont.load_default()
written = []

for s_idx in range(0, len(items), per_sheet):
    chunk_items = items[s_idx:s_idx + per_sheet]
    chunk_imgs = imgs[s_idx:s_idx + per_sheet]
    c_cols = min(cols, len(chunk_imgs))
    c_rows = (len(chunk_imgs) + c_cols - 1) // c_cols
    sheet = Image.new("RGB", (c_cols * w + (c_cols + 1) * pad, c_rows * (h + header_h) + pad), (18, 20, 26))
    draw = ImageDraw.Draw(sheet)
    for idx, (im, meta) in enumerate(zip(chunk_imgs, chunk_items)):
        r, c = divmod(idx, c_cols)
        x = pad + c * (w + pad)
        y = pad + r * (h + header_h)
        sheet.paste(im, (x, y + header_h))
        top_line = f"[{meta['shotId']}] f={meta['frame']} ({meta['meta']})"[:54]
        draw.text((x + 4, y + 3), top_line, fill=(255, 224, 102), font=font)
        wrapped = textwrap.wrap(meta.get("text") or "", width=48)[:3]
        for li, ln in enumerate(wrapped):
            draw.text((x + 4, y + 18 + li * 14), ln, fill=(228, 232, 240), font=font)
    num = (s_idx // per_sheet) + 1
    out_path = out_dir / ("sheet.png" if num == 1 else f"sheet_{num}.png")
    sheet.save(out_path)
    written.append(str(out_path))
    print(f"Wrote audit sheet: {out_path} ({len(chunk_items)} shots)")
`;
execFileSync("python3", ["-c", pyScript], { stdio: "inherit" });

const coveredIds = new Set(sheetItems.map((x) => x.shotId));
const totalIds = plan.shots.map((s) => s.shotId);
const missingIds = totalIds.filter((id) => !coveredIds.has(id));
const sheetFiles = [];
for (let n = 1; n <= Math.ceil(sheetItems.length / 16); n++) {
  sheetFiles.push(n === 1 ? "sheet.png" : `sheet_${n}.png`);
}

writeFileSync(
  path.join(outDir, "audit_manifest.json"),
  JSON.stringify(
    {
      slug,
      compId,
      directionMtimeMs: dirMtimeMs,
      auditedAtMs: Date.now(),
      fullCoverage: !QUICK && missingIds.length === 0,
      coveredShots: coveredIds.size,
      totalShots: totalIds.length,
      missingShots: missingIds,
      sheets: sheetFiles,
    },
    null,
    2
  ) + "\n",
  "utf8"
);
console.log(`Audit summary: ${coveredIds.size}/${totalIds.length} shots covered across ${sheetFiles.length} sheet(s) in ${outDir}`);
