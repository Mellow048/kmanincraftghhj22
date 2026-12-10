#!/usr/bin/env node
/* Bundle the film into ONE html file: every stage script inlined, every audio
   asset as a data URI. That file plays from a file:// path, a gist, a release
   asset or a static host — no server, no CORS, no build. */
const fs = require('fs');
const path = require('path');
const ROOT = __dirname;

const SRC = ['00-durations.js', '00-narration.js', '01-core.js', '02-cast.js', '03-sets.js',
  '04-act1.js', '05-act2.js', '06-act3.js', '07-act4.js', '08-timeline.js',
  '09-captions.js', '99-compose.js'].filter(f => fs.existsSync(path.join(ROOT, 'src', f)));

/* player.html only links the core files; narration/timing get prepended below */

let html = fs.readFileSync(path.join(ROOT, 'player.html'), 'utf8');

// 1. inline the stage scripts
const LINKED = SRC.filter(f => !f.startsWith('00-'));
const scriptTags = LINKED.map(f => `<script src="src/${f}"></script>`).join('\n');
html = html.replace(scriptTags, () => {
  const pre = SRC.filter(f => f.startsWith('00-'))
    .map(f => `<script>/* ${f} */\n${fs.readFileSync(path.join(ROOT, 'src', f), 'utf8')}\n</script>`).join('\n');
  const body = LINKED.map(f => `<script>/* ${f} */\n${fs.readFileSync(path.join(ROOT, 'src', f), 'utf8')}\n</script>`).join('\n');
  return pre + '\n' + body;
});

// 2. inline audio as data URIs, exposed as window.__ASSETS
const audio = {};
const add = (name) => {
  const p = path.join(ROOT, 'audio', name);
  if (!fs.existsSync(p)) return;
  const b = fs.readFileSync(p);
  const mime = name.endsWith('.mp3') ? 'audio/mpeg' : name.endsWith('.wav') ? 'audio/wav' : 'audio/mp4';
  audio[name] = `data:${mime};base64,${b.toString('base64')}`;
};
for (const f of fs.readdirSync(path.join(ROOT, 'audio'))) if (/\.(mp3|wav|m4a|aac)$/.test(f)) add(f);
const MIX = path.join(ROOT, 'audio', 'narration.mp3');
if (fs.existsSync(MIX)) audio['__mix'] = `data:audio/mpeg;base64,${fs.readFileSync(MIX).toString('base64')}`;
for (const f of ['InThisTownMusic.aac', 'in_this_town_sad.m4a']) {
  const p = path.join(ROOT, f);
  if (!fs.existsSync(p)) continue;
  const b = fs.readFileSync(p);
  audio[f] = `data:${f.endsWith('.aac') ? 'audio/aac' : 'audio/mp4'};base64,${b.toString('base64')}`;
}
/* the stage scripts are already inlined above, so put the asset table first */
html = html.replace(/<script>\/\* 00-durations\.js \*\//,
  () => `<script>window.__ASSETS = ${JSON.stringify(audio)};</script>\n<script>/* 00-durations.js */`);

// 3. teach the player to read from __ASSETS instead of the network
html = html.replace(`const AUDIO_BASE = 'audio/';`, `const AUDIO_BASE = '';`);
html = html.replace("const p = fetch(AUDIO_BASE + name)",
  "const src = (window.__ASSETS && window.__ASSETS[name]) || (AUDIO_BASE + name);\n    const p = fetch(src)");

/* one continuous narration track: schedule it once at t=0 instead of 57 clips */
html = html.replace("for (const s of TIMELINE.shots){\n      const at = now + s.start;",
`const mix = window.__ASSETS && window.__ASSETS.__mix;
    if (mix){
      loadClip('__mix').then(buf => {
        if (!buf) return;
        const src = actx.createBufferSource(); src.buffer = buf;
        src.connect(master); src.start(now);
      });
    }
    for (const s of (mix ? [] : TIMELINE.shots)){
      const at = now + s.start;`);

const out = path.join(ROOT, 'film-player.html');
fs.writeFileSync(out, html);
const mb = (fs.statSync(out).size / 1048576).toFixed(2);
console.log(`film-player.html  ${mb} MB  (${Object.keys(audio).length} audio assets inlined)`);
