#!/usr/bin/env node
// check_props.mjs - reject prop dicts BEFORE a CI asset run has to.
//
// mc-stage validates cast copies against the real PropPlacement zod schema
// (src/director/schema/minecraft.ts), a strictObject where `at` and `heldBy` are REQUIRED
// (nullable, not optional) and any unknown key (a stray `keys`) is a hard error. Getting that
// wrong costs a full multi-minute CI asset run to discover, so this script imports the SAME
// schema and applies the SAME normalisation the stager uses (scripts/mcshort/autokey.py:690):
//
//     props = [{"at": None, "heldBy": None, "facing": 0, **p} for p in props]
//
// usage: node scripts/check_props.mjs <slug> [<slug> ...]
// exit:  0 all props valid, 1 any invalid, 2 usage / load error
import { readFileSync, existsSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { resolve } from "node:path";

const REPO = resolve(import.meta.dirname, "..");
const STAGER_DEFAULTS = { at: null, heldBy: null, facing: 0 };
const SPECIAL_RENDERER_HINTS = {
  chest: "NEVER swap a chest to 'barrel' when narration says chest! Use props=[{id:'box', chest:true, at:[x,y,z], open:[[0,0],[f,0.9]]}] or raw.chests=[...]",
  trapped_chest: "use props=[{id:'box', chest:true, at:[x,y,z], open:[[0,0],[f,0.9]]}] or raw.chests",
  ender_chest: "use props=[{id:'box', chest:true, at:[x,y,z], open:[[0,0],[f,0.9]]}] or raw.chests",
  shulker_box: "use props=[{id:'box', chest:true, at:[x,y,z]}] or oak_planks",
};
const FX_ITEMS = new Set(["pouch","pouch_half","megaphone","sandwich","bread","rod","torch","lantern","chisel","hammer","chalk","cap","coin"]);
const FX_HELD_ITEMS = new Set([...FX_ITEMS, "dried_ghast"]);
const EASE_NAMES = new Set(["linear","inOut","cubicOut","expoOut","backOut","expoIn"]);
const HEX_RE = /^#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?(?:[0-9a-fA-F]{2})?$/;
const KEBAB_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;

let FX_TEXTURE_KEYS = null;
function loadFxTextureKeys() {
  if (FX_TEXTURE_KEYS) return FX_TEXTURE_KEYS;
  try {
    const out = execFileSync("python3", ["-c", "import sys,json; sys.path.insert(0,'scripts'); import mc_fx_textures as m; print(json.dumps(m.KEYS))"], { cwd: REPO, encoding: "utf8" });
    FX_TEXTURE_KEYS = new Set(JSON.parse(out));
  } catch {
    FX_TEXTURE_KEYS = new Set();
  }
  return FX_TEXTURE_KEYS;
}
const isV3 = (v) => Array.isArray(v) && v.length === 3 && v.every((x) => typeof x === "number" && Number.isFinite(x));
const isNum = (v) => typeof v === "number" && Number.isFinite(v);
const isFrame = (v) => (Number.isInteger(v)) || (typeof v === "string" && v.trim() && (v.trim().startsWith("@") || ["mid","end"].includes(v.trim()) || /^(mid|end)[+-]/.test(v.trim())));
function validateFxProps(raw, bad, sid) {
  const fp = raw && raw.fxProps;
  if (fp === undefined || fp === null) return;
  if (typeof fp !== "object" || Array.isArray(fp)) {
    bad.push([sid, "raw.fxProps must be an object mapping id -> {item, at?, facing?, scale?, tint?}"]);
    return;
  }
  const allowed = new Set(["item","at","facing","scale","tint"]);
  for (const [pid, spec] of Object.entries(fp)) {
    if (!KEBAB_RE.test(pid)) bad.push([sid, `raw.fxProps id '${pid}' must be kebab-case`]);
    if (!spec || typeof spec !== "object" || Array.isArray(spec)) { bad.push([sid, `raw.fxProps['${pid}'] must be an object`]); continue; }
    const extra = Object.keys(spec).filter((k) => !allowed.has(k));
    if (extra.length) bad.push([sid, `raw.fxProps['${pid}'] unsupported keys ${extra.join(",")}`]);
    if (!FX_ITEMS.has(spec.item)) bad.push([sid, `raw.fxProps['${pid}'].item='${spec.item}' is not a renderer fx item (valid: ${[...FX_ITEMS].join(",")})`]);
    if ("at" in spec && !isV3(spec.at)) bad.push([sid, `raw.fxProps['${pid}'].at must be [x,y,z]`]);
    if ("facing" in spec && !isNum(spec.facing)) bad.push([sid, `raw.fxProps['${pid}'].facing must be a number`]);
    if ("scale" in spec && (!isNum(spec.scale) || spec.scale <= 0 || spec.scale > 4)) bad.push([sid, `raw.fxProps['${pid}'].scale must be in (0,4]`]);
    if ("tint" in spec && (typeof spec.tint !== "string" || !HEX_RE.test(spec.tint))) bad.push([sid, `raw.fxProps['${pid}'].tint must be #rrggbb`]);
  }
}
function validateBlockProps(raw, bad, sid) {
  const bp = raw && raw.blockProps;
  if (bp === undefined || bp === null) return;
  if (!Array.isArray(bp)) { bad.push([sid, "raw.blockProps must be a list"]); return; }
  const texKeys = loadFxTextureKeys();
  const allowedTop = new Set(["path","boxes","f0","f1","shadow","tags","attach","yawMode"]);
  const allowedPath = new Set(["f","at","ease","rot","facing","hidden"]);
  const allowedBox = new Set(["size","off","tex","faces","color","uv"]);
  bp.forEach((spec, idx) => {
    const tag = `raw.blockProps[${idx}]`;
    if (!spec || typeof spec !== "object" || Array.isArray(spec)) { bad.push([sid, `${tag} must be an object`]); return; }
    const extra = Object.keys(spec).filter((k) => !allowedTop.has(k));
    if (extra.length) bad.push([sid, `${tag} unsupported keys ${extra.join(",")}`]);
    if (!Array.isArray(spec.path) || !spec.path.length) bad.push([sid, `${tag}.path must be a non-empty list`]);
    else spec.path.forEach((k, ki) => {
      const kt = `${tag}.path[${ki}]`;
      if (!k || typeof k !== "object" || Array.isArray(k)) { bad.push([sid, `${kt} must be an object`]); return; }
      const ke = Object.keys(k).filter((x) => !allowedPath.has(x));
      if (ke.length) bad.push([sid, `${kt} unsupported keys ${ke.join(",")}`]);
      if (!("f" in k) || !isFrame(k.f)) bad.push([sid, `${kt}.f must be an integer frame or @word/mid/end expression`]);
      if (!isV3(k.at)) bad.push([sid, `${kt}.at must be [x,y,z]`]);
      if ("ease" in k && !EASE_NAMES.has(k.ease)) bad.push([sid, `${kt}.ease='${k.ease}' invalid`]);
      if ("rot" in k && !isV3(k.rot)) bad.push([sid, `${kt}.rot must be [pitch,yaw,roll]`]);
      if ("facing" in k && !isNum(k.facing)) bad.push([sid, `${kt}.facing must be a number`]);
      if ("hidden" in k && typeof k.hidden !== "boolean") bad.push([sid, `${kt}.hidden must be boolean`]);
    });
    if (!Array.isArray(spec.boxes) || !spec.boxes.length) bad.push([sid, `${tag}.boxes must be a non-empty list`]);
    else spec.boxes.forEach((b, bi) => {
      const bt = `${tag}.boxes[${bi}]`;
      if (!b || typeof b !== "object" || Array.isArray(b)) { bad.push([sid, `${bt} must be an object`]); return; }
      const be = Object.keys(b).filter((x) => !allowedBox.has(x));
      if (be.length) bad.push([sid, `${bt} unsupported keys ${be.join(",")}`]);
      if (!isV3(b.size) || b.size.some((v) => v <= 0)) bad.push([sid, `${bt}.size must be [w,h,d] positive`]);
      if ("off" in b && !isV3(b.off)) bad.push([sid, `${bt}.off must be [x,y,z]`]);
      if ("tex" in b && (typeof b.tex !== "string" || (texKeys.size && !texKeys.has(b.tex)))) bad.push([sid, `${bt}.tex='${b.tex}' is not a staged fx texture key`]);
      if ("faces" in b) {
        if (!b.faces || typeof b.faces !== "object" || Array.isArray(b.faces)) bad.push([sid, `${bt}.faces must be an object`]);
        else {
          for (const [fk, fv] of Object.entries(b.faces)) {
            if (!["top","bottom","side","front"].includes(fk)) bad.push([sid, `${bt}.faces unsupported key ${fk}`]);
            else if (typeof fv !== "string" || (texKeys.size && !texKeys.has(fv))) bad.push([sid, `${bt}.faces.${fk}='${fv}' is not a staged fx texture key`]);
          }
        }
      }
      if (!b.tex && !b.faces && !b.color) bad.push([sid, `${bt} needs tex/faces/color`]);
      if ("color" in b && (typeof b.color !== "string" || !HEX_RE.test(b.color))) bad.push([sid, `${bt}.color must be #rrggbb`]);
      if ("uv" in b && !(Array.isArray(b.uv) && b.uv.length === 2 && b.uv.every((v) => isNum(v) && v > 0))) bad.push([sid, `${bt}.uv must be [u,v] positive`]);
    });
    for (const fk of ["f0","f1"]) if (fk in spec && !isFrame(spec[fk])) bad.push([sid, `${tag}.${fk} must be an integer frame`]);
    if ("yawMode" in spec && !["three","mc"].includes(spec.yawMode)) bad.push([sid, `${tag}.yawMode='${spec.yawMode}' invalid (allowed: 'three', 'mc')`]);
    if ("attach" in spec && spec.attach !== null && spec.attach !== undefined) {
      if (!Array.isArray(spec.attach)) bad.push([sid, `${tag}.attach must be a list`]);
      else spec.attach.forEach((ae, ai) => {
        if (!ae || typeof ae !== "object" || typeof ae.who !== "string" || !ae.who.trim()) bad.push([sid, `${tag}.attach[${ai}] must have non-empty string 'who'`]);
        else {
          if ("off" in ae && !isV3(ae.off)) bad.push([sid, `${tag}.attach[${ai}].off must be [x,y,z]`]);
          if ("local" in ae && typeof ae.local !== "boolean") bad.push([sid, `${tag}.attach[${ai}].local must be boolean`]);
        }
      });
    }
    if ("shadow" in spec && typeof spec.shadow !== "boolean") bad.push([sid, `${tag}.shadow must be boolean`]);
    if ("tags" in spec && (!Array.isArray(spec.tags) || spec.tags.some((t) => typeof t !== "string" || !t.trim()))) bad.push([sid, `${tag}.tags must be a list of non-empty strings`]);
  });
}

const manifestPath = resolve(REPO, "mc-assets", "manifest.json");
const manifestItems = existsSync(manifestPath)
  ? (JSON.parse(readFileSync(manifestPath, "utf8")).items || {})
  : {};

let PropPlacement;
try {
  ({ PropPlacement } = await import("../src/director/schema/minecraft.ts"));
} catch (e) {
  console.error("check_props: cannot import the voxel schema:", e.message);
  process.exit(2);
}
if (!PropPlacement) {
  console.error("check_props: schema did not export PropPlacement");
  process.exit(2);
}

function itemDrawError(itemName) {
  if (!itemName || !manifestItems || !Object.keys(manifestItems).length) return null;
  const meta = manifestItems[itemName];
  if (!meta) return `item "${itemName}" is not in mc-assets/manifest.json`;
  if (!meta.blockModel && !(meta.layers && meta.layers.length)) {
    const hint = SPECIAL_RENDERER_HINTS[itemName] || "use a normal drawable item or block prop";
    return `item "${itemName}" is NOT drawable (${meta.kind || "special"} renderer; crashes mc-stage with PROP_NOT_DRAWABLE) — ${hint}`;
  }
  return null;
}

function check(slug) {
  const autokey = resolve(REPO, "projects", slug, "anim", "autokey.json");
  if (!existsSync(autokey)) {
    console.log(`${slug}: no anim/autokey.json (nothing to check)`);
    return 0;
  }
  const ak = JSON.parse(readFileSync(autokey, "utf8"));
  let bad = 0;
  let seen = 0;
  const errs = [];
  for (const [sid, shot] of Object.entries(ak.shots || {})) {
    for (const raw of shot.props || []) {
      seen += 1;
      const candidate = { ...STAGER_DEFAULTS, ...raw };
      const r = PropPlacement.safeParse(candidate);
      if (!r.success) {
        bad += 1;
        const why = r.error.issues
          .map((i) => `${i.path.join(".") || "(root)"}: ${i.message}`)
          .join("; ");
        errs.push([sid, `prop '${raw.id}': ${why}`]);
      }
      const dErr = itemDrawError(raw.item);
      if (dErr) {
        bad += 1;
        errs.push([sid, `prop '${raw.id}': ${dErr}`]);
      }
    }
    const shRaw = shot.raw || {};
    const customErrs = [];
    validateFxProps(shRaw, customErrs, sid);
    validateBlockProps(shRaw, customErrs, sid);
    for (const [idx, it] of (shRaw.items || []).entries()) {
      if (!it || typeof it !== "object" || !it.item) continue;
      const dErr = itemDrawError(it.item);
      if (dErr) {
        bad += 1;
        errs.push([sid, `raw.items[${idx}]: ${dErr}`]);
      }
    }
    for (const [actor, seq] of Object.entries(shRaw.held || {})) {
      if (!Array.isArray(seq)) continue;
      seq.forEach((he, hi) => {
        if (!he || typeof he !== "object" || typeof he.item !== "string") return;
        if (he.item.startsWith("fx:")) {
          const nm = he.item.slice(3);
          if (!FX_HELD_ITEMS.has(nm)) {
            bad += 1;
            customErrs.push([sid, `raw.held['${actor}'][${hi}] fx item '${he.item}' is not a renderer fx item (valid: ${[...FX_HELD_ITEMS].join(",")})`]);
          }
        }
      });
    }
    for (const [esid, msg] of customErrs) {
      bad += 1;
      errs.push([esid, msg]);
    }
  }
  for (const [sid, msg] of errs) console.error(`  shot ${sid} ${msg}`);
  console.log(`${slug}: ${seen} prop(s), ${bad} invalid - ${bad ? "FAIL" : "ok"}`);
  return bad ? 1 : 0;
}

const slugs = process.argv.slice(2);
if (!slugs.length) {
  console.error("usage: node scripts/check_props.mjs <slug> [<slug> ...]");
  process.exit(2);
}
let rc = 0;
for (const s of slugs) rc |= check(s);
process.exit(rc);
