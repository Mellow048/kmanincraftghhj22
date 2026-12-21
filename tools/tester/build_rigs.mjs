#!/usr/bin/env node
/**
 * build_rigs.mjs — Bundle tools/tester/rig_bridge.ts (real src/minecraft/mobs + geometry)
 * into tools/tester/tester.html between MC_RIGS_BEGIN / MC_RIGS_END markers.
 * Uses installed esbuild with `three` marked external (resolved by tester.html's importmap).
 * Zero React, zero Remotion, zero Mojang assets.
 */
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../..");
const entry = path.join(here, "rig_bridge.ts");
const htmlPath = path.join(here, "tester.html");
const esbuild = path.join(root, "node_modules/.bin/esbuild");

const bundle = (entryFile) =>
  execFileSync(
    esbuild,
    [
      entryFile,
      "--bundle",
      "--format=esm",
      "--platform=browser",
      "--target=es2022",
      "--external:three",
      "--minify",
    ],
    { cwd: root, encoding: "utf8", maxBuffer: 20 * 1024 * 1024 },
  ).replace(/<\/script/gi, "<\\/script");

const outRigs = bundle(entry);
const outTpl = bundle(path.join(here, "editor_templates.ts"));

const BEGIN = "    <!--MC_RIGS_BEGIN-->\n    <script type=\"module\" id=\"mc-rigs\">\n";
const MID = "\n    </script>\n    <script type=\"module\" id=\"mc-templates\">\n";
const END = "\n    </script>\n    <!--MC_RIGS_END-->";
let html = fs.readFileSync(htmlPath, "utf8");
const block = BEGIN + outRigs.trim() + MID + outTpl.trim() + END;
const reNew = /    <!--MC_RIGS_BEGIN-->[\s\S]*?<!--MC_RIGS_END-->/;
const reOld = /    <script type="module" id="mc-rigs">\/\*MC_RIGS_BEGIN\*\/[\s\S]*?\/\*MC_RIGS_END\*\/<\/script>/;
if (reNew.test(html)) {
  html = html.replace(reNew, () => block);
} else if (reOld.test(html)) {
  html = html.replace(reOld, () => block);
} else {
  const marker = '    <script type="module">';
  if (!html.includes(marker)) throw new Error("Missing <script type=\"module\"> marker in tester.html");
  html = html.replace(marker, () => block + "\n" + marker);
}
fs.writeFileSync(htmlPath, html, "utf8");
console.log(
  `Bundled real MC rigs (${(outRigs.length / 1024).toFixed(1)} KB) + templates (${(outTpl.length / 1024).toFixed(1)} KB) into tools/tester/tester.html`,
);
