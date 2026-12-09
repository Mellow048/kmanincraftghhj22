#!/usr/bin/env node
/**
 * qa_stills.mjs — Autonomous visual QA for one staged Minecraft short in ONE bundle + ONE Chrome pass.
 *
 *   node scripts/mcshort/qa_stills.mjs <slug-or-CompId> [--scale=0.375] [--thumb-shots=12,24] [--thumb-offsets=0.65,0.35]
 *
 * - Renders a representative beat frame for EVERY shot in plan.json, plus a second late frame for multi-part shots
 *   (cam.shots.length > 1) and shots with late FX (totem pop, reveal, fadeBlack hold), so no shot goes uninspected.
 * - Renders full-res (scale=1, 1080x1920) captionless thumbnail candidates via inputProps { captions: [] }.
 * - Writes labeled 4x3 contact sheets to projects/<slug>/qa/sheet-N.png + projects/<slug>/qa/frames.json.
 *   Individual tiles stay in out/qa/<slug>/ (gitignored); only contact sheets + frames.json are committed.
 */
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";

const ROOT = process.cwd();
const args = process.argv.slice(2);
const target = args.find((a) => !a.startsWith("-"));
const optNum = (name, dflt) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? Number(hit.split("=")[1]) : dflt;
};
const optList = (name, dflt) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.split("=")[1].split(",").filter(Boolean) : dflt;
};
const SCALE = optNum("scale", 0.375);
if (!target) {
  console.error("Usage: node scripts/mcshort/qa_stills.mjs <slug-or-CompId> [--scale=0.375]");
  process.exit(1);
}

let slug = target;
let compId = target;
const projRoot = path.join(ROOT, "projects");
const direct = path.join(projRoot, target, "anim", "project.json");
if (existsSync(direct)) {
  const cfg = JSON.parse(readFileSync(direct, "utf8"));
  slug = cfg.slug || target;
  compId = cfg.comp || target;
} else {
  for (const ent of execFileSync("ls", [projRoot], { encoding: "utf8" }).trim().split(/\s+/)) {
    const p = path.join(projRoot, ent, "anim", "project.json");
    if (!existsSync(p)) continue;
    const cfg = JSON.parse(readFileSync(p, "utf8"));
    if ([cfg.comp, cfg.comp60, cfg.slug].includes(target)) {
      slug = cfg.slug || ent;
      compId = cfg.comp;
      break;
    }
  }
}

const cfgPath = path.join(projRoot, slug, "anim", "project.json");
const cfg = existsSync(cfgPath) ? JSON.parse(readFileSync(cfgPath, "utf8")) : { slug, comp: compId };
const stage = (cfg.stage || `public/mc-preview/${slug}`).replace(/^public\//, "");
const base = `${stage}/short`;
const shortDir = path.join(ROOT, "public", base);
const plan = JSON.parse(readFileSync(path.join(shortDir, "plan.json"), "utf8"));
const dir = JSON.parse(readFileSync(path.join(shortDir, "direction.json"), "utf8")).shots || {};
const totalFrames = plan.durationInFrames ?? plan.frames ?? plan.shots.at(-1).endFrame;

const picked = [];
for (const s of plan.shots) {
  const d = dir[s.shotId] || {};
  const len = s.endFrame - s.startFrame;
  const parts = d.cam?.shots || [];
  const push = (frac, tag, minOff = 6) => {
    const off = Math.min(Math.max(minOff, Math.floor(len * frac)), Math.max(0, len - 1));
    const frame = s.startFrame + off;
    if (!picked.some((p) => p.frame === frame)) picked.push({ shotId: s.shotId, frame, tag, set: d.set || s.environmentId });
  };
  if (parts.length > 1) {
    // First part just after its opening, second part ~45% into the second part.
    const p1Start = Number(parts[1].start ?? Math.floor(len / 2));
    if (p1Start > 8) push(Math.max(6, Math.floor(p1Start * 0.55)) / len, `part1/${parts[0].shot || "cam"}`, 5);
    const p2Len = Math.max(1, len - p1Start);
    push((p1Start + Math.floor(p2Len * 0.5)) / len, `part2/${parts.at(-1).shot || "cam"}`, p1Start + 3);
  } else {
    // Mid-shot by default; late-shift when a key reveal/pop lands in the back half.
    const lateFx = [...(d.bursts || []), ...(d.totem ? [d.totem] : []), ...(d.doors || []).flatMap((x) => x.open || []).slice(1).map((k) => ({ f: k[0] }))]
      .map((x) => Number(x.f ?? 0))
      .filter((f) => f > len * 0.45 && f < len - 3);
    if (lateFx.length) {
      const f = Math.min(...lateFx);
      push((f + 6) / len, "fx+6", Math.min(f + 6, len - 2));
    } else {
      push(s.shotId === plan.shots[0].shotId ? 10 / Math.max(12, len + 1) : 0.48, parts[0]?.shot || "mid", s.shotId === plan.shots[0].shotId ? 10 : 6);
    }
  }
}
// Always include a pre-fade closing image of the final shot (end - 16 or mid-tail).
const last = plan.shots.at(-1);
if (last) {
  const dLast = dir[last.shotId] || {};
  const lenLast = last.endFrame - last.startFrame;
  const hasFade = Array.isArray(dLast.fadeBlack) && dLast.fadeBlack.length > 0;
  const off = hasFade ? Math.max(6, lenLast - 20) : Math.max(6, Math.floor(lenLast * 0.78));
  const frame = last.startFrame + Math.min(off, lenLast - 1);
  if (!picked.some((p) => p.frame === frame)) picked.push({ shotId: last.shotId, frame, tag: hasFade ? "pre-fade" : "end-hold", set: dLast.set || last.environmentId });
}

const thumbShots = optList("thumb-shots", [plan.shots[Math.min(11, plan.shots.length - 1)]?.shotId, plan.shots[0]?.shotId].filter(Boolean));
const thumbOffsets = optList("thumb-offsets", [0.68]).map(Number);
const thumbs = [];
for (const sid of thumbShots) {
  const s = plan.shots.find((x) => x.shotId === sid);
  if (!s) continue;
  const len = s.endFrame - s.startFrame;
  for (const frac of thumbOffsets) {
    const frame = s.startFrame + Math.min(Math.max(3, Math.floor(len * frac)), len - 1);
    thumbs.push({ shotId: sid, frame, file: path.join(ROOT, "out", "qa", slug, `thumb_${sid}_f${frame}.png`) });
  }
}

const outDir = path.join(ROOT, "out", "qa", slug);
const qaDir = path.join(projRoot, slug, "qa");
mkdirSync(outDir, { recursive: true });
mkdirSync(qaDir, { recursive: true });

const chromiumOptions = { gl: process.env.REMOTION_GL || "swangle" };
const inputProps = { base };
console.log(`QA ${compId}: ${picked.length} beat stills @ scale ${SCALE} + ${thumbs.length} captionless thumb candidates (total ${totalFrames} f)`);
const serveUrl = await bundle({ entryPoint: path.join(ROOT, "src", "index.ts"), publicDir: path.join(ROOT, "public") });
const browser = await openBrowser("chrome", { chromiumOptions });
try {
  const composition = await selectComposition({ serveUrl, id: compId, inputProps, puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000 });
  for (const p of picked) {
    p.file = path.join(outDir, `${p.shotId}_f${p.frame}.png`);
    const t0 = Date.now();
    await renderStill({
      composition, serveUrl, inputProps, output: p.file, frame: p.frame, scale: SCALE, imageFormat: "png",
      puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000,
      onBrowserLog: (l) => { if (l.type === "error") console.error(`  [browser ${p.shotId}] ${l.text.slice(0, 220)}`); },
    });
    console.log(`  [${p.shotId}] f=${p.frame} ${p.tag} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  }
  const thumbComp = await selectComposition({ serveUrl, id: compId, inputProps: { ...inputProps, captions: [] }, puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000 });
  for (const t of thumbs) {
    await renderStill({
      composition: thumbComp, serveUrl, inputProps: { ...inputProps, captions: [] }, output: t.file, frame: t.frame, scale: 1, imageFormat: "png",
      puppeteerInstance: browser, chromiumOptions, timeoutInMilliseconds: 240000,
    });
    console.log(`  [thumb ${t.shotId}] f=${t.frame} -> ${path.relative(ROOT, t.file)}`);
  }
} finally {
  await browser.close({ silent: true });
}

const manifest = { slug, compId, totalFrames, scale: SCALE, picked, thumbs };
writeFileSync(path.join(outDir, "manifest.json"), JSON.stringify(manifest, null, 2));

const py = `
import json, pathlib
from PIL import Image, ImageDraw, ImageFont
m = json.loads(${JSON.stringify(JSON.stringify(manifest))})
qa = pathlib.Path(${JSON.stringify(qaDir)})
items = m["picked"]
cols, per = 4, 12
try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 15)
    small = ImageFont.truetype("DejaVuSans.ttf", 12)
except Exception:
    font = small = ImageFont.load_default()
sheets = []
for page, i0 in enumerate(range(0, len(items), per), 1):
    chunk = items[i0:i0 + per]
    imgs = [Image.open(x["file"]).convert("RGB") for x in chunk]
    w, h = imgs[0].size
    rows = (len(chunk) + cols - 1) // cols
    pad, bar = 10, 38
    sheet = Image.new("RGB", (cols * w + (cols + 1) * pad, rows * (h + bar) + pad), (16, 18, 24))
    dr = ImageDraw.Draw(sheet)
    for idx, (im, meta) in enumerate(zip(imgs, chunk)):
        r, c = divmod(idx, cols)
        x, y = pad + c * (w + pad), pad + r * (h + bar)
        sheet.paste(im, (x, y + bar))
        dr.text((x + 4, y + 2), f"[{meta['shotId']}] f={meta['frame']}  {meta['tag']}", fill=(255, 224, 102), font=font)
        dr.text((x + 4, y + 20), f"set: {meta.get('set') or '?'}  ({meta['frame']/30:.2f}s)", fill=(185, 195, 210), font=small)
    out = qa / f"sheet-{page}.png"
    sheet.save(out)
    sheets.append(str(out))
    print("wrote", out)
for old in qa.glob("sheet-*.png"):
    if str(old) not in sheets:
        old.unlink()
import pathlib as _pl
for old in qa.glob("thumb_*.jpg"):
    old.unlink()
for t in m["thumbs"]:
    im = Image.open(t["file"]).convert("RGB")
    im.resize((540, 960), Image.Resampling.LANCZOS).save(qa / f"thumb_{t['shotId']}_f{t['frame']}.jpg", quality=88)
summary = [{k: v for k, v in x.items() if k != "file"} for x in items]
(qa / "frames.json").write_text(json.dumps({"slug": m["slug"], "compId": m["compId"], "totalFrames": m["totalFrames"], "seconds": round(m["totalFrames"] / 30, 2), "sheets": [pathlib.Path(s).name for s in sheets], "thumbs": [{"shotId": t["shotId"], "frame": t["frame"]} for t in m["thumbs"]], "stills": summary}, indent=2) + "\\n")
`;
execFileSync("python3", ["-c", py], { stdio: "inherit" });
