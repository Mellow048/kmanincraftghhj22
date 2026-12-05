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

/** run every project, report all failures, and fail once at the end (a single unrelated old project used to abort
 * the whole loop before the projects being rendered were ever checked) */
const failures = [];
const runEach = (label, cmd, args) => {
  try {
    execFileSync(cmd, args, { cwd: ROOT, stdio: "pipe" });
  } catch (e) {
    const out = `${e.stdout ?? ""}${e.stderr ?? ""}`;
    const head = out.split("\n").filter((l) => /^\s+(error|FAIL)/.test(l)).slice(0, 6).join("\n");
    failures.push(`${label}:\n${head || (e.message ?? "").split("\n")[0]}`);
    process.stderr.write(`${label} FAILED\n${head ? head + "\n" : ""}`);
  }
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
      runEach(`projects/${entry.name}/sets`, "node", [path.join(ROOT, "src/director/mc.ts"), "mc-validate", setsDir]);
    }
  }
}

if (failures.length) {
  process.stderr.write(`\ncheck: ${failures.length} project(s) failed\n`);
  process.exit(1);
}
console.log("check: OK");
