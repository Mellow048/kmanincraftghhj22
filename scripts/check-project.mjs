#!/usr/bin/env node
/**
 * Repository contract check:
 *   1. Custom main-character skins exist and pass check_skin.mjs
 *   2. Any projects/<slug>/sets/*.voxel.json validate against mc-assets/manifest.json
 *      (skipped gracefully if mc-assets/manifest.json is not yet extracted)
 */
import { existsSync, readdirSync } from "node:fs";
import { execFileSync } from "node:child_process";
import path from "node:path";

const ROOT = process.cwd();

const run = (cmd, args) => {
  execFileSync(cmd, args, { cwd: ROOT, stdio: "inherit" });
};

// 1. Validate custom main-character skins
const skinsDir = path.join(ROOT, "assets", "skins", "wide");
if (existsSync(skinsDir)) {
  run("node", [path.join(ROOT, "skills/minecraft-story/scripts/check_skin.mjs"), skinsDir]);
}

// 2. Validate projects/* voxel sets if manifest exists
const manifest = path.join(ROOT, "mc-assets", "manifest.json");
const projectsDir = path.join(ROOT, "projects");
if (existsSync(manifest) && existsSync(projectsDir)) {
  for (const entry of readdirSync(projectsDir, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    const setsDir = path.join(projectsDir, entry.name, "sets");
    if (existsSync(setsDir)) {
      run("node", [path.join(ROOT, "src/director/mc.ts"), "mc-validate", setsDir]);
    }
  }
}

// 3. Fast schema/FX/narration/sound preflight
//    CHECK_SCOPE=<slug|CompositionId> narrows it to the film being rendered. A bare run checks every
//    project, so a single pre-existing FAIL in an unrelated film blocks an otherwise healthy render.
const scope = process.env.CHECK_SCOPE;
if (existsSync(path.join(ROOT, "scripts", "preflight.py"))) {
  run("python3", [path.join(ROOT, "scripts", "preflight.py"), ...(scope ? [scope] : [])]);
}

console.log("check: OK");
