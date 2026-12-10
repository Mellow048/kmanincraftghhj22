#!/usr/bin/env node
/* Renders the film to PNG frames (and optionally MP4) with no browser.
   Builds one self-contained SVG document per frame, rasterizes with sharp,
   then muxes the narration with ffmpeg. Verification, not delivery. */
const fs = require('fs');
const path = require('path');
const sharp = require(process.env.SHARP_PATH ||
  (() => { try { return require.resolve('sharp', { paths: ['/tmp/b/node_modules', process.cwd()] }); }
           catch (e) { return 'sharp'; } })());
sharp.cache(false);
sharp.concurrency(4);
const FFMPEG = process.env.FFMPEG || null;

const ROOT = __dirname;
const SRC = ['00-durations.js', '00-narration.js', '01-core.js', '02-cast.js', '03-sets.js', '04-act1.js', '05-act2.js', '06-act3.js', '07-act4.js', '08-timeline.js', '99-compose.js']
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
const ffmpeg = require('child_process').spawnSync;
const FF = FFMPEG || (() => { try { return require('@ffmpeg-installer/ffmpeg').path; } catch (e) { return 'ffmpeg'; } })();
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
  const queue = picks.slice();
  const WORKERS = Number(process.env.RENDER_WORKERS || 8);
  async function worker() {
    for (;;) {
      const f = queue.shift();
      if (f === undefined) return;
      const t = f / fpsOut;
      const svg = TIMELINE.frameAt(t);
      const file = path.join(outDir, `f${String(f).padStart(5, '0')}.png`);
      await sharp(Buffer.from(svg)).resize(W, H).png().toFile(file);
      made++;
      if (made % 50 === 0) console.log(`  ${made}/${picks.length} frames`);
    }
  }
  await Promise.all(Array.from({ length: WORKERS }, worker));
  console.log(`\nrendered ${made} PNGs -> ${outDir}`);

  // --- assemble the MP4 (video + narration mix) ---
  const videoArgs = ['-hide_banner','-loglevel','error','-y','-framerate',String(fpsOut),
    '-i', path.join(outDir,'f%05d.png'),
    '-vf','scale=1080:1920:flags=neighbor,format=yuv420p',
    '-c:v','libx264','-crf','20','-preset','medium','-movflags','+faststart'];

  // narration track: each clip placed at its shot start (+LEAD), padded to the film length
  // the repo pipeline produces one mixed narration.mp3 with aligned word timing;
  // prefer it, fall back to the individual clips I recorded directly.
  const mixPath = path.join(ROOT,'audio','narration.mp3');
  const useMix = fs.existsSync(mixPath);
  const clips = useMix ? [] : TIMELINE.shots.filter(s => s.audio && fs.existsSync(path.join(ROOT,'audio',s.audio)));
  let audioArgs = [], filter = [], mixLabels = [];
  if (clips.length) {
    clips.forEach((s, i) => {
      audioArgs.push('-i', path.join(ROOT,'audio',s.audio));
      const delay = Math.round((s.start + 0.22) * 1000);
      filter.push(`[${i}:a]adelay=${delay}|${delay},volume=1.0[a${i}]`);
      mixLabels.push(`[a${i}]`);
    });
    filter.push(`${mixLabels.join('')}amix=inputs=${clips.length}:duration=longest:normalize=0,apad=whole_dur=${TIMELINE.duration}[aout]`);
  }
  const out = path.join(ROOT,'out','ikeptknocking.mp4');
  fs.mkdirSync(path.dirname(out), { recursive: true });
  // ffmpeg reads the PNG sequence by index, so the frames have to be contiguous
  const missing = [];
  for (let f = 0; f < totalFrames; f++) {
    if (!fs.existsSync(path.join(outDir, f + '.png')) && !fs.existsSync(path.join(outDir, 'f' + String(f).padStart(5,'0') + '.png'))) missing.push(f);
  }
  if (missing.length) {
    console.error('missing ' + missing.length + ' frames: ' + missing.slice(0,8).join(','));
    process.exit(2);
  }
  if (useMix) {
    // narration.mp3 already sits at the right absolute times, and the music beds
    // are mixed under it by the repo's sound stage; mux it straight in.
    videoArgs.push('-i', mixPath);
    const mixArgs = [...videoArgs, '-map','0:v','-map','1:a','-c:a','aac','-b:a','192k',
      '-shortest','-t', TIMELINE.duration.toFixed(2), out];
    console.log('muxing repo narration mix:', mixPath);
    const rr = ffmpeg(FF, mixArgs, { stdio: 'inherit' });
    if (rr.error) console.error('ffmpeg error:', rr.error.message);
    if (rr.status !== 0 || !fs.existsSync(out) || fs.statSync(out).size < 1000) {
      console.error('MP4 mux failed (status ' + rr.status + ')');
      process.exit(1);
    }
    console.log(`MP4 (repo narration) -> ${out}  ${(fs.statSync(out).size / 1048576).toFixed(2)} MB`);
    return;
  }
  if (only) { console.log('partial render (--only): skipping the MP4'); return; }
  const args = [...videoArgs];
  if (clips.length) args.push(...audioArgs, '-filter_complex', filter.join(';'), '-map','0:v','-map','[aout]',
    '-c:a','aac','-b:a','192k','-t', TIMELINE.duration.toFixed(2));
  else args.push('-t', TIMELINE.duration.toFixed(2));
  args.push(out);
  const r = FF ? ffmpeg(FF, args, { stdio: 'inherit' }) : { status: 1, error: new Error('no ffmpeg') };
  if (r.error) console.error('ffmpeg not available:', r.error.message);
  if (r.status !== 0 || !fs.existsSync(out) || fs.statSync(out).size < 1000) {
    console.error('MP4 encode failed (status ' + r.status + ')');
    process.exit(1);
  }
  console.log(`MP4 -> ${out}  ${(fs.statSync(out).size / 1048576).toFixed(2)} MB`);
})();
