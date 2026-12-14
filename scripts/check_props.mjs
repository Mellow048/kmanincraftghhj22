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
import { resolve } from "node:path";

const REPO = resolve(import.meta.dirname, "..");
const STAGER_DEFAULTS = { at: null, heldBy: null, facing: 0 };
const SPECIAL_RENDERER_HINTS = {
  chest: "NEVER swap a chest to 'barrel' when narration says chest! Use props=[{id:'box', chest:true, at:[x,y,z], keys:[...]}] or raw.chests=[...]",
  trapped_chest: "use props=[{id:'box', chest:true, at:[x,y,z], keys:[...]}] or raw.chests",
  ender_chest: "use props=[{id:'box', chest:true, at:[x,y,z], keys:[...]}] or raw.chests",
  shulker_box: "use props=[{id:'box', chest:true, at:[x,y,z]}] or oak_planks",
};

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
        console.error(`  shot ${sid} prop '${raw.id}': ${why}`);
      }
      const dErr = itemDrawError(raw.item);
      if (dErr) {
        bad += 1;
        console.error(`  shot ${sid} prop '${raw.id}': ${dErr}`);
      }
    }
    for (const [idx, it] of ((shot.raw && shot.raw.items) || []).entries()) {
      if (!it || typeof it !== "object" || !it.item) continue;
      const dErr = itemDrawError(it.item);
      if (dErr) {
        bad += 1;
        console.error(`  shot ${sid} raw.items[${idx}]: ${dErr}`);
      }
    }
  }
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
