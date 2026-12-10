#!/usr/bin/env node
/* Renders the film to PNG frames (and optionally MP4) with no browser.
   Builds one self-contained SVG document per frame, rasterizes with sharp,
   then muxes the narration with ffmpeg. Verification, not delivery. */
const fs = require('fs');
const path = require('path');
const sharp = require(process.env.SHARP_PATH || 'sharp');
const FFMPEG = process.env.FFMPEG || null;

const ROOT = __dirname;
const SRC = ['01-core.js', '02-cast.js', '03-sets.js', '04-act1.js', '05-act2.js', '06-act3.js', '07-act4.js', '08-timeline.js', '99-compose.js']
  .map(f => path.join(ROOT, 'src', f))
  .filter(f => fs.existsSync(f));

let code = SRC.map(f => fs.readFileSync(f, 'utf8')).join('\n');
code += `
module.exports = { SHOTS, TIMELINE, svgFrame, W, H, FPS };
`;

const sandbox = {};
const fn = new Function('module', 'exports', 'require', 'console', code);
const mod = { exports: {} };
fn(mod, mod.exports, require, console);
const { TIMELINE, svgFrame, W, H, FPS } = mod.exports;

const args = process.argv.slice(2);
const only = args.find(a => a.startsWith('--only='));
const fpsOut = Number((args.find(a => a.startsWith('--fps=')) || '--fps=6').split('=')[1]);
const outDir = path.join(ROOT, 'out', 'frames');
fs.mkdirSync(outDir, { recursive: true });

const totalFrames = Math.round(TIMELINE.duration * fpsOut);
const picks = [];
if (only) {
  const ids = only.split('=')[1].split(',');
  for (const s of TIMELINE.shots) {
    if (ids.includes(s.id)) {
      picks.push(Math.round(s.start * fpsOut));
      picks.push(Math.round((s.start + s.dur * 0.35) * fpsOut));
      picks.push(Math.round((s.start + s.dur * 0.75) * fpsOut));
    }
  }
} else {
  for (let f = 0; f < totalFrames; f++) picks.push(f);
}

(async () => {
  console.log(`timeline: ${TIMELINE.shots.length} shots, ${TIMELINE.duration.toFixed(2)}s, ${fpsOut}fps, ${picks.length} frames`);
  let made = 0;
  await Promise.all(picks.map(async (f, i) => {
    const t = f / fpsOut;
    const svg = TIMELINE.frameAt(t);
    const file = path.join(outDir, `f${String(f).padStart(5, '0')}.png`);
    await sharp(Buffer.from(svg)).resize(W, H).png().toFile(file);
    made++;
    if (made % 25 === 0) process.stdout.write(`  ${made}/${picks.length}\r`);
  }));
  console.log(`\nrendered ${made} PNGs -> ${outDir}`);
})();
