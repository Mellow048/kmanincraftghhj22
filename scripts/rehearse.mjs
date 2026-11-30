#!/usr/bin/env node
/** Run the real shot recipes and the stage callbacks, without Chrome, a GPU, audio synthesis or a render. */
import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { build } from 'esbuild';
import { cutCadence } from './cut-cadence.mjs';
import { directionReport } from './direction-report.mjs';
import { loadTopic, readScript } from './check-story-film.mjs';

async function loadRehearsal(root, id) {
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id)) throw Error('Expected a film id (kebab-case).');
  let entry = path.join(root, 'src/videos', id, 'film.tsx');
  try { await fs.access(entry); }
  catch (error) {
    if (error.code !== 'ENOENT') throw error;
    entry = path.join(root, 'src/pilots', id, 'film.tsx');
    await fs.access(entry);
  }
  const pilot = entry === path.join(root, 'src/pilots', id, 'film.tsx');
  const out = path.join(root, 'out'); await fs.mkdir(out, { recursive: true });
  const scratch = await fs.mkdtemp(path.join(out, '.rehearse-'));
  try {
    const outfile = path.join(scratch, 'film.mjs');
    await build({ stdin: { contents: `export { film } from ${JSON.stringify(entry)}; export { sampleCameraPose } from "./src/engine/camera-pose";`, resolveDir: root }, outfile, platform: 'node', format: 'esm', target: 'node22', packages: 'external', bundle: true, jsx: 'automatic', logLevel: 'silent' });
    return { ...await import(pathToFileURL(outfile)), pilot };
  } finally { await fs.rm(scratch, { recursive: true, force: true }); }
}

export async function loadFilm(root, id) {
  return (await loadRehearsal(root, id)).film;
}

async function main() {
  const [id, mode = '--draft', extra] = process.argv.slice(2), root = process.cwd();
  if (!id || extra || !['--draft', '--final', '--pre-render'].includes(mode)) throw Error('Usage: npm run rehearse -- <film-id> [--final | --pre-render]');
  // These explicitly registered lighting benches have no actors, script or audio.
  if (['scenery-day', 'scenery-sunset', 'scenery-night'].includes(id)) { console.log('Lighting bench, not a narrative film.'); return; }
  const { film, sampleCameraPose, pilot } = await loadRehearsal(root, id);
  if (pilot && (mode !== '--draft' || !film.pictureCheck || film.totalSeconds < 10 || film.totalSeconds > 15)) {
    throw Error('A picture pilot must use pictureCheck, run 10–15 seconds, and rehearse in --draft mode for the preview workflow.');
  }
  const topic = film.topic && loadTopic(root, film.topic);
  if (film.topic && !topic) throw Error(`Unknown topic: ${film.topic}`);
  const dir = path.join(root, 'src/videos', id);
  let timing, script;
  if (topic?.film?.captions) {
    timing = JSON.parse(await fs.readFile(path.join(dir, 'timing.json'), 'utf8'));
    script = readScript(await fs.readFile(path.join(dir, 'narration.md'), 'utf8'));
    if (!script || script.error) throw Error(script?.error ?? 'No narration block in narration.md.');
  }
  const r = directionReport(film, timing, topic, script, { replayLegacy: mode === '--pre-render', sampleCameraPose });
  for (const src of new Set([timing?.audio, film.audio?.src].filter(Boolean))) {
    try { await fs.access(path.join(root, 'public', src)); }
    catch { r.unfinished.push(`Missing audio asset: public/${src}`); }
  }
  console.log(`${id} · ${r.shots} shots · ${r.sampled ? `${r.changing}/${r.sampled} sampled stages hint at activity (not a render or score)` : 'no per-shot stages to sample; inspect the world/scene performance'}`);
  let sceneAt = 0;
  const cuts = film.scenes.flatMap(scene => {
    const shots = scene.shots.map(shot => ({...shot, at: sceneAt + shot.at}));
    sceneAt += scene.duration;
    return shots;
  });
  const cadence = cutCadence(cuts, film.fps, { maxShotSeconds: film.maxShotSeconds });
  const stamp = shot => `${shot.cue ?? 'shot'}@F${shot.frame}`;
  console.log(`CUTS: median ${cadence.medianSeconds.toFixed(2)}s; first 3s: ${cadence.opening.map(stamp).join(', ') || 'no cuts'}.`);
  if (cadence.holds.length) console.log(`LOOK: holds ≥3s (${cadence.holds.map(stamp).join(', ')}). Check whether the action or reaction earns the time.`);
  for (const shot of cadence.overlength) {
    r.unfinished.push(`${stamp(shot)} holds for ${((shot.end - shot.frame) / film.fps).toFixed(2)}s (ceiling ${film.maxShotSeconds}s). Find the next meaningful action, detail or reaction.`);
  }
  if (film.pictureCheck) console.log(`${r.pictureFrames} output frames checked against required 9:16 subjects and inspectable solids.`);
  for (const message of r.errors) console.error(`ERROR: ${message}`);
  for (const message of r.unfinished) console.log(`DRAFT: ${message}`);
  for (const message of r.review) console.log(`LOOK: ${message}`);
  if (r.errors.length || (mode !== '--draft' && r.unfinished.length)) process.exitCode = 1;
  else if (mode === '--final') console.log('Delivery preflight passed. Review the actual picture AND sound; this cannot certify retention or contact in unmarked scenery.');
  else if (mode === '--pre-render') console.log('Render preflight passed. See LOOK notes and review the picture and mix.');
  else console.log('Rehearsal complete. --final rejects unfinished voice, cuts and mix.');
}
if (process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href === import.meta.url) main().catch(error => { console.error(`rehearsal: ${error.message}`); process.exitCode = 1; });
