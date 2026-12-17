#!/usr/bin/env node
/**
 * smoke_render.mjs — Render key frames across ALL shots of one short in a single Chrome pass
 * and stitch them into annotated 2x2 visual audit contact sheets:
 *   out/smoke/<slug>/sheet.png, sheet_2.png, ...
 *
 * Each panel includes:
 *   [shotId] f=<frame> (<camPreset> | look=<looks>)
 *   "<exact spoken narration.md text>"
 *
 * Besides a representative mid frame, it renders resolved event / @word anchor frames from the
 * staged direction.json (cuts, waves, prop handoffs, pickups, shatter, acts, ...), clamped to the
 * plan shot bounds, so a narration<->frame mismatch at the cue word is visible on the sheet.
 *
 * Usage:
 *   npm run smoke -- <slug-or-CompId> [--scale=0.5] [--shots=01,05] [--quick] [--resume]
 */
import { existsSync, mkdirSync, readFileSync, statSync, unlinkSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import os from "node:os";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { renderFrames, selectComposition } from "@remotion/renderer";

const ROOT = process.cwd();
const args = process.argv.slice(2);
const target = args.find((a) => !a.startsWith("-"));
const scaleArg = args.find((a) => a.startsWith("--scale="));
const shotsArg = args.find((a) => a.startsWith("--shots="));
const concArg = args.find((a) => a.startsWith("--concurrency="));
const QUICK = args.includes("--quick");
const RESUME = args.includes("--resume");
const NO_SHEETS = args.includes("--no-sheets");
const SHEETS_ONLY = args.includes("--sheets-only");
const shardArg = args.find((a) => a.startsWith("--shard="));
const SHARD = shardArg ? (() => {
  const [i, n] = shardArg.split("=")[1].split("/").map(Number);
  if (!Number.isInteger(i) || !Number.isInteger(n) || n < 1 || i < 0 || i >= n) throw new Error(`bad --shard=${shardArg}`);
  return { index: i, total: n };
})() : null;
const SCALE = scaleArg ? Number(scaleArg.split("=")[1]) : 0.5;
const DEFAULT_CONC = os.cpus().length <= 4 ? 1 : 2;
const CONCURRENCY = Math.max(1, Math.min(3, concArg ? Number(concArg.split("=")[1]) || DEFAULT_CONC : DEFAULT_CONC));
const ONLY_SHOTS = shotsArg ? new Set(shotsArg.split("=")[1].split(",").map((s) => s.trim()).filter(Boolean)) : null;

if (!target) {
  console.error("Usage: npm run smoke -- <slug-or-CompId> [--scale=0.5] [--concurrency=2] [--shots=01,05] [--quick] [--resume]");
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

// Resolved visual anchors come from staged direction.json (all @word refs have already become
// integer local frames). We collect weighted events, dedupe, clamp to plan shot bounds, and cap
// at 3 extra anchors per shot so every sheet stays readable.
function isNum(v) {
  return typeof v === "number" && Number.isFinite(v);
}
function collectAnchorEvents(dirShot) {
  const ev = [];
  const push = (f, w) => { if (isNum(f)) ev.push({ f: Math.round(f), w }); };
  for (const k of dirShot.cam || []) if (k && k.cut) push(k.f, 10);
  for (const w of dirShot.waves || []) {
    if (!w) continue;
    if (Array.isArray(w.cells)) for (const c of w.cells) if (Array.isArray(c) && c.length >= 4) push(c[3], 8);
    push(w.f0, 8); push(w.f1, 8);
  }
  for (const key of ["blockProps", "props"]) {
    const val = dirShot[key];
    if (Array.isArray(val)) {
      for (const bp of val) {
        if (!bp || typeof bp !== "object") continue;
        if (Array.isArray(bp.path)) for (const k of bp.path) if (k && isNum(k.f)) push(k.f, 7);
        if (isNum(bp.f)) push(bp.f, 7);
      }
    } else if (val && typeof val === "object") {
      for (const seq of Object.values(val)) {
        if (!Array.isArray(seq)) continue;
        for (const k of seq) if (k && isNum(k.f)) push(k.f, 7);
      }
    }
  }
  for (const it of dirShot.items || []) {
    if (!it) continue;
    push(it.f, 9);
    if (it.pickup && isNum(it.pickup.f)) push(it.pickup.f, 10);
    for (const mv of it.moves || []) if (mv && isNum(mv.f)) push(mv.f, 8);
  }
  for (const seq of Object.values(dirShot.held || {})) {
    if (!Array.isArray(seq)) continue;
    for (let i = 1; i < seq.length; i++) if (seq[i] && isNum(seq[i].f)) push(seq[i].f, 9);
  }
  for (const sh of dirShot.shatter || []) if (sh && isNum(sh.f)) push(sh.f, 9);
  for (const b of dirShot.bursts || []) if (b && isNum(b.f)) push(b.f, 6);
  for (const fi of dirShot.fires || []) {
    if (!fi || !Array.isArray(fi.cells)) continue;
    for (const c of fi.cells) if (Array.isArray(c) && c.length >= 4) push(c[3], 7);
  }
  for (const name of ["doors", "chests"]) {
    for (const obj of dirShot[name] || []) {
      if (!obj || !Array.isArray(obj.open)) continue;
      for (const pair of obj.open) if (Array.isArray(pair) && isNum(pair[0])) push(pair[0], 7);
    }
  }
  for (const bf of dirShot.blockfx || []) {
    if (!bf) continue;
    if (isNum(bf.f)) push(bf.f, 7);
    if (Array.isArray(bf.taps)) for (const t of bf.taps) if (isNum(t)) push(t, 7);
  }
  for (const name of ["glints", "booms", "eggs"]) {
    for (const obj of dirShot[name] || []) if (obj && isNum(obj.f)) push(obj.f, 6);
  }
  for (const acts of Object.values(dirShot.acts || {})) {
    for (const a of acts || []) if (a && isNum(a.f) && a.kind !== "talk") push(a.f, 4);
  }
  return ev;
}

function anchorFramesForShot(shot, dirShot) {
  const len = Math.max(1, shot.endFrame - shot.startFrame);
  const localMax = len - 1;
  const byLocal = new Map();
  for (const ev of collectAnchorEvents(dirShot || {})) {
    const local = Math.max(0, Math.min(localMax, ev.f));
    if (local <= 0) continue;
    const prev = byLocal.get(local);
    if (prev === undefined || ev.w > prev) byLocal.set(local, ev.w);
  }
  const picked = [...byLocal.entries()]
    .sort((a, b) => (b[1] - a[1]) || (a[0] - b[0]))
    .slice(0, 3)
    .map(([local]) => local)
    .sort((a, b) => a - b);
  return picked.map((local) => Math.max(shot.startFrame, Math.min(shot.endFrame - 1, shot.startFrame + local)));
}

const allFrames = [];
for (let i = 0; i < plan.shots.length; i++) {
  const s = plan.shots[i];
  const len = Math.max(1, s.endFrame - s.startFrame);
  const metaLabel = summarizeShot(s.shotId);
  const text = narLines[s.shotId] || "";
  const add = (frame, meta, anchor = false) => {
    if (allFrames.some((x) => x.shotId === s.shotId && x.frame === frame)) return;
    allFrames.push({ shotId: s.shotId, frame, meta, text, anchor });
  };
  if (i === 0) {
    add(0, `hook f0 | ${metaLabel}`);
    if (len >= 48) {
      const fMid = s.startFrame + Math.floor(len * 0.6);
      add(fMid, metaLabel);
    }
  } else {
    const subCount = (akShots[s.shotId]?.cam?.shots || []).length;
    if (!QUICK && subCount >= 2 && len >= 36) {
      const f1 = s.startFrame + Math.max(4, Math.floor(len * 0.25));
      const f2 = s.startFrame + Math.min(len - 4, Math.floor(len * 0.78));
      add(f1, `subA | ${metaLabel}`);
      add(f2, `subB | ${metaLabel}`);
    } else {
      const f = s.startFrame + Math.min(Math.max(4, Math.floor(len * 0.48)), len - 1);
      add(f, metaLabel);
    }
  }
  for (const af of anchorFramesForShot(s, dir[s.shotId])) {
    add(af, `anchor | ${metaLabel}`, true);
  }
}

// Sharding renders contiguous blocks of shots across parallel CI processes. Each shard narrows the
// composition to its own shots so McShort only loads that shard's staged worlds, and the final
// --sheets-only merge still assembles the full coverage manifest from every fresh tile on disk.
let shardShotIds = null;
let preShardFrames = allFrames;
if (SHARD && SHARD.total > 1) {
  const totalShots = plan.shots.length;
  const start = Math.floor((SHARD.index * totalShots) / SHARD.total);
  const end = Math.floor(((SHARD.index + 1) * totalShots) / SHARD.total);
  shardShotIds = plan.shots.slice(start, end).map((s) => s.shotId);
  const allowed = new Set(shardShotIds);
  preShardFrames = allFrames.filter((x) => allowed.has(x.shotId));
}
let toRender = preShardFrames;
if (SHEETS_ONLY) {
  toRender = [];
} else if (QUICK) {
  const maxQuick = preShardFrames.length > 50 ? 16 : 8;
  const step = Math.max(1, Math.floor(preShardFrames.length / maxQuick));
  const picked = [];
  for (let i = 0; i < preShardFrames.length && picked.length < maxQuick - 1; i += step) picked.push(preShardFrames[i]);
  if (preShardFrames.length > 1 && !picked.includes(preShardFrames[preShardFrames.length - 1])) {
    picked.push(preShardFrames[preShardFrames.length - 1]);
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
  // One renderFrames pass: each browser page loads the world/compiles shaders ONCE, then seeks through
  // its assigned frames. Calling renderStill per frame reloaded the page per still (~20s each on CI,
  // pushing an 84-shot audit past the 90-minute job limit).
  const frameToItems = new Map();
  for (const p of toRender) {
    const outPng = path.join(outDir, `shot_${p.shotId}_f${p.frame}.png`);
    p.file = outPng;
    const arr = frameToItems.get(p.frame) || [];
    arr.push(p);
    frameToItems.set(p.frame, arr);
  }
  const uniqueFrames = [...frameToItems.keys()].sort((a, b) => a - b);
  const orderOf = new Map(uniqueFrames.map((f, i) => [f, i]));
  let logged = 0;
  const inputProps = shardShotIds ? { only: shardShotIds } : {};
  const composition = await selectComposition({ serveUrl, id: compId, inputProps, chromiumOptions, timeoutInMilliseconds: 240000 });
  await renderFrames({
    composition,
    serveUrl,
    inputProps,
    frames: uniqueFrames,
    imageFormat: "png",
    scale: SCALE,
    chromiumOptions,
    concurrency: CONCURRENCY,
    timeoutInMilliseconds: 240000,
    onStart: () => {},
    onFrameUpdate: (rendered, frame) => {
      const idx = orderOf.has(frame) ? orderOf.get(frame) : rendered - 1;
      logged += 1;
      if ((idx + 1) % 6 === 1 || idx === uniqueFrames.length - 1) {
        const p = frameToItems.get(frame)?.[0];
        if (p) console.log(`  rendering [${idx + 1}/${uniqueFrames.length}] shot ${p.shotId} f=${p.frame} (${p.meta})...`);
      }
    },
    onBrowserLog: (log) => {
      if (log.type === "error") renderErrors.push(`frame: ${log.text}`);
    },
    onFrameBuffer: (buffer, frame) => {
      for (const p of frameToItems.get(frame) || []) writeFileSync(p.file, buffer);
    },
  });
}

if (renderErrors.length) {
  console.error(`Browser errors detected during smoke render (${renderErrors.length}):`);
  for (const e of renderErrors.slice(0, 10)) console.error(`  - ${e}`);
  process.exit(1);
}

if (NO_SHEETS) {
  console.log(`Shard ${SHARD ? `${SHARD.index + 1}/${SHARD.total}` : "?"}: rendered ${toRender.length} frame(s); sheets deferred to merge pass.`);
  process.exit(0);
}

// Assemble contact sheets (4 tiles per 2x2 sheet) from fresh tiles on disk
const sheetItems = (QUICK ? toRender : allFrames)
  .map((item) => {
    const fpath = path.join(outDir, `shot_${item.shotId}_f${item.frame}.png`);
    const fresh = existsSync(fpath) && statSync(fpath).mtimeMs >= dirMtimeMs - 1000;
    return fresh ? { ...item, anchor: Boolean(item.anchor), file: fpath } : null;
  })
  .filter(Boolean);

const sheetMetaPath = path.join(outDir, ".sheet_meta.json");
const pyScript = `
import json, pathlib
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
cols = 2
per_sheet = 4
pad = 12
title_size = max(12, min(24, int(round(w * 0.030))))
body_size = max(11, min(22, int(round(w * 0.027))))
line_h = max(14, int(round(body_size * 1.25)))
title_h = max(16, int(round(title_size * 1.35)))
header_h = 10 + title_h + 3 * line_h + 6

def load_font(size):
    for p in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        "DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()

title_font = load_font(title_size)
body_font = load_font(body_size)

def fit_pixels(draw, text, font, max_width):
    if draw.textlength(text, font=font) <= max_width:
        return text
    while len(text) > 1 and draw.textlength(text + "…", font=font) > max_width:
        text = text[:-1]
    return text.rstrip() + "…"

def wrap_pixels(draw, text, font, max_width, max_lines=3):
    words = (text or "").split()
    if not words:
        return []
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = fit_pixels(draw, lines[-1], font, max_width)
    return lines

written = []
for s_idx in range(0, len(items), per_sheet):
    chunk_items = items[s_idx:s_idx + per_sheet]
    chunk_imgs = imgs[s_idx:s_idx + per_sheet]
    c_cols = min(cols, len(chunk_imgs))
    c_rows = (len(chunk_imgs) + c_cols - 1) // c_cols
    sheet_w = c_cols * w + (c_cols + 1) * pad
    sheet_h = c_rows * (h + header_h + pad) + pad
    sheet = Image.new("RGB", (sheet_w, sheet_h), (18, 20, 26))
    draw = ImageDraw.Draw(sheet)
    for idx, (im, meta) in enumerate(zip(chunk_imgs, chunk_items)):
        r, c = divmod(idx, c_cols)
        x = pad + c * (w + pad)
        y = pad + r * (h + header_h + pad)
        sheet.paste(im, (x, y + header_h))
        anchor_tag = " [anchor]" if meta.get("anchor") else ""
        top_line = fit_pixels(draw, f"[{meta['shotId']}] f={meta['frame']}{anchor_tag} ({meta['meta']})", title_font, w - 8)
        draw.text((x + 4, y + 4), top_line, fill=(255, 224, 102), font=title_font)
        wrapped = wrap_pixels(draw, meta.get("text") or "", body_font, w - 8, 3)
        for li, ln in enumerate(wrapped):
            draw.text((x + 4, y + 4 + title_h + li * line_h), ln, fill=(228, 232, 240), font=body_font)
    num = (s_idx // per_sheet) + 1
    out_path = out_dir / ("sheet.png" if num == 1 else f"sheet_{num}.png")
    sheet.save(out_path)
    written.append(out_path.name)
    print(f"Wrote audit sheet: {out_path} ({len(chunk_items)} shots)")

pathlib.Path(${JSON.stringify(sheetMetaPath)}).write_text(json.dumps({
    "tileWidth": w,
    "tileHeight": h,
    "cols": cols,
    "perSheet": per_sheet,
    "sheets": written,
}), encoding="utf-8")
`;
execFileSync("python3", ["-c", pyScript], { stdio: "inherit" });
const sheetMeta = JSON.parse(readFileSync(sheetMetaPath, "utf8"));
try { unlinkSync(sheetMetaPath); } catch {}

const coveredIds = new Set(sheetItems.map((x) => x.shotId));
const totalIds = plan.shots.map((s) => s.shotId);
const missingIds = totalIds.filter((id) => !coveredIds.has(id));
const sheetFiles = sheetMeta.sheets || [];

writeFileSync(
  path.join(outDir, "audit_manifest.json"),
  JSON.stringify(
    {
      slug,
      compId,
      directionMtimeMs: dirMtimeMs,
      auditedAtMs: Date.now(),
      scale: SCALE,
      tileWidth: sheetMeta.tileWidth,
      tileHeight: sheetMeta.tileHeight,
      cols: sheetMeta.cols,
      perSheet: sheetMeta.perSheet,
      fullCoverage: !QUICK && !ONLY_SHOTS && missingIds.length === 0 && coveredIds.size === totalIds.length,
      coveredShots: coveredIds.size,
      totalShots: totalIds.length,
      missingShots: missingIds,
      sheets: sheetFiles,
      frames: sheetItems.map((x) => ({
        shotId: x.shotId,
        frame: x.frame,
        meta: x.meta,
        file: path.relative(outDir, x.file),
        anchor: Boolean(x.anchor),
      })),
    },
    null,
    2
  ) + "\n",
  "utf8"
);
console.log(`Audit summary: ${coveredIds.size}/${totalIds.length} shots covered across ${sheetFiles.length} sheet(s) in ${outDir}`);
