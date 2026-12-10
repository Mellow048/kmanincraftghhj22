#!/usr/bin/env node
/* Renders ONE quarter of the film, frames [0..99].png inside its own folder,
   then encodes that slice to out/chunk-<n>.mp4. Splitting by frame range keeps
   the four runners identical and makes the join a plain stream copy. */
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');
const ROOT = __dirname;

const CHUNK = Number(process.env.CHUNK || 0);
const CHUNKS = Number(process.env.CHUNKS || 4);
const FPS = Number(process.env.FPS_OUT || 12);
const WORKERS = Number(process.env.RENDER_WORKERS || 6);

const sharp = require(process.env.SHARP_PATH ||
  (() => { try { return require.resolve('sharp', { paths: ['/tmp/b/node_modules', process.cwd()] }); }
           catch (e) { return 'sharp'; } })());
sharp.cache(false);
sharp.concurrency(2);

const SRC = ['00-durations.js', '00-narration.js', '01-core.js', '02-cast.js', '03-sets.js',
  '04-act1.js', '05-act2.js', '06-act3.js', '07-act4.js', '08-timeline.js',
  '09-captions.js', '99-compose.js'].map(f => path.join(ROOT, 'src', f)).filter(f => fs.existsSync(f));
let code = SRC.map(f => fs.readFileSync(f, 'utf8')).join('\n');
code += '\nmodule.exports = { TIMELINE, svgFrame, W, H };\n';
const mod = { exports: {} };
new Function('module', 'exports', 'require', 'console', code)(mod, mod.exports, require, console);
const { TIMELINE, W, H } = mod.exports;

const total = Math.round(TIMELINE.duration * FPS);
const per = Math.ceil(total / CHUNKS);
const from = CHUNK * per;
const to = Math.min(total, from + per);      // exclusive

const dir = path.join(ROOT, 'out', 'frames-' + CHUNK);
fs.rmSync(dir, { recursive: true, force: true });
fs.mkdirSync(dir, { recursive: true });

console.log(`film ${TIMELINE.duration.toFixed(2)}s @ ${FPS}fps = ${total} frames`);
console.log(`chunk ${CHUNK}: frames ${from}..${to - 1} (${to - from})`);

(async () => {
  let done = 0;
  const queue = [];
  for (let f = from; f < to; f++) queue.push(f);
  async function worker() {
    for (;;) {
      const f = queue.shift();
      if (f === undefined) return;
      const svg = TIMELINE.frameAt(f / FPS);
      const name = path.join(dir, String(f - from).padStart(5, '0') + '.png');
      await sharp(Buffer.from(svg)).resize(W, H).png({ compressionLevel: 3 }).toFile(name);
      if (++done % 40 === 0) console.log(`  ${done}/${to - from}`);
    }
  }
  await Promise.all(Array.from({ length: WORKERS }, worker));

  const out = path.join(ROOT, 'out', `chunk-${CHUNK}.mp4`);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const ff = process.env.FFMPEG || 'ffmpeg';
  const audio = path.join(ROOT, 'audio', 'narration.mp3');
  const startT = (from / FPS).toFixed(3);
  const dur = ((to - from) / FPS).toFixed(3);

  const args = ['-hide_banner', '-loglevel', 'error', '-y',
    '-framerate', String(FPS), '-i', path.join(dir, '%05d.png')];
  if (fs.existsSync(audio)) {
    // give every chunk the right slice of the same narration track
    args.push('-ss', startT, '-t', dur, '-i', audio);
  }
  args.push('-vf', 'scale=1080:1920:flags=neighbor,format=yuv420p');
  if (fs.existsSync(audio)) args.push('-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2');
  args.push('-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-r', String(FPS),
    '-t', dur, '-movflags', '+faststart', out);

  const r = spawnSync(ff, args, { stdio: 'inherit' });
  if (r.error || r.status !== 0 || !fs.existsSync(out) || fs.statSync(out).size < 1000) {
    console.error('chunk encode failed', r.error && r.error.message, 'status', r.status);
    process.exit(1);
  }
  console.log(`chunk ${CHUNK} -> ${out}  ${(fs.statSync(out).size / 1048576).toFixed(2)} MB`);
  fs.rmSync(dir, { recursive: true, force: true });
})();
