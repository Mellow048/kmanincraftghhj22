// mcshort: the 2K 60 fps final of a path R Minecraft short, in chunks that START on shot boundaries.
//   node scripts/mcshort/render_final.mjs <slug> "<Upload Title>" [--base short] [--max 1200] [--conc 2] [--audio <wav>]
//   [--scale 1.3333] [--only 3]
// Why chunks: a 2K render loses the WebGL context when one chunk crosses several set switches (mc-joaquin shots 10, 21;
// 1540-frame chunks died, <= 1250 lived). So: chunks of whole shots, at most --max frames (60 fps frames), concurrency 2.
// A chunk that fails is split at its middle shot boundary and retried; a one-shot chunk is retried once at concurrency 1.
// Chunks already rendered with the right frame count are kept (re-run = resume). Then concat -c copy + mux --audio
// (default out/<slug>/final/stems/mix.wav, else the project voice) -> out/<slug>/final/<Upload Title>.mp4.
// Run it with Bash run_in_background. One render command at a time on the shared GPU.
import path from "node:path";
import fs from "node:fs";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
// REMOTION_TMP: optional temp folder for the bundle copies (~300 MB each), e.g. on a drive with more room
const TMP = process.env.REMOTION_TMP;
if (TMP) { fs.mkdirSync(TMP, { recursive: true }); process.env.TEMP = process.env.TMP = process.env.TMPDIR = TMP; }
const { bundle } = await import("../lib/bundle.mjs");
const { renderMedia, selectComposition } = await import("@remotion/renderer");

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const [slug, title] = args;
if (!slug || !title || title.startsWith("--")) throw new Error('usage: render_final.mjs <slug> "<Upload Title>" [--base short] [--max 1200] [--conc 2] [--audio wav]');
const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const cfg = JSON.parse(fs.readFileSync(path.join(REPO, "projects", slug, "anim/project.json"), "utf8"));
const base = opt("--base", "short");
const MAX = Number(opt("--max", "1200"));
const CONC = Number(opt("--conc", "2"));
const scale = Number(opt("--scale", String(4 / 3)));
const only = opt("--only", null);
const BUDGET = Number(opt("--budget", "0"));   // minutes; 0 = no limit. Stop STARTING chunks when the next one could overrun it.
const EST = Number(opt("--est", "45"));        // minutes a chunk may take, until this run has measured one
const stage = (cfg.stage || `public/mc-preview/${slug}`).replace(/^public\//, "");
const plan = JSON.parse(fs.readFileSync(path.join(REPO, "public", stage, base, "plan.json"), "utf8"));
const FINAL = opt("--dir", path.join(REPO, "out", slug, "final"));
const PARTS = path.join(FINAL, "parts");
if (!args.includes("--dry")) fs.mkdirSync(PARTS, { recursive: true });
const safe = title.replace(/[<>:"/\\|?*]/g, "").replace(/\s+/g, " ").trim();
const DRY = args.includes("--dry");
const log = (s) => { console.log(s); if (!DRY) fs.appendFileSync(path.join(FINAL, "parts.log"), s + "\n"); };

// Chrome: CHROME_PATH / REMOTION_CHROME if set, else the usual Windows/macOS/Linux install, else Remotion's own browser
const CHROME_CANDIDATES = ["C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium"];
const BROWSER = process.env.CHROME_PATH || process.env.REMOTION_CHROME || CHROME_CANDIDATES.find((p) => fs.existsSync(p)) || undefined;
const chromiumOptions = { gl: process.env.REMOTION_GL || "angle" };
const inputProps = { base: `${stage}/${base}` };
const serveUrl = await bundle({ entryPoint: path.join(REPO, "src/index.ts"), publicDir: path.join(REPO, "public") });
const composition = await selectComposition({ serveUrl, id: cfg.comp60, inputProps, browserExecutable: BROWSER, chromiumOptions });
const k = composition.fps / (plan.fps || 30);
// shot starts in composition frames; the last shot ends at the composition's end
const starts = plan.shots.map((s) => Math.round(s.startFrame * k)).sort((a, b) => a - b);
const END = composition.durationInFrames;

// greedy chunks of whole shots, each <= MAX frames (a single longer shot is its own chunk)
let chunks = [];
for (let i = 0; i < starts.length;) {
  let j = i + 1;
  while (j < starts.length && starts[j] - starts[i] <= MAX && (starts[j + 1] ?? END) - starts[i] <= MAX) j++;
  chunks.push([starts[i], (starts[j] ?? END) - 1]);
  i = j;
}
log(`${new Date().toISOString()} ${slug} ${cfg.comp60} ${composition.width * scale}x${composition.height * scale} ${END} f, ${chunks.length} chunks: ${chunks.map((c) => c.join("-")).join(" ")}`);
if (DRY) process.exit(0);
if (only) chunks = [chunks[Number(only) - 1]];

const partFile = ([a, b]) => path.join(PARTS, `${String(a).padStart(5, "0")}-${String(b).padStart(5, "0")}.mp4`);
const frameCount = (f) => {
  try {
    return parseInt(execFileSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f]).toString(), 10);
  } catch { return -1; }
};
const videoWidth = (f) => {
  try {
    return parseInt(execFileSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0", f]).toString(), 10);
  } catch { return -1; }
};
const render = async ([a, b], conc) => {
  const out = partFile([a, b]);
  const wantFrames = b - a + 1, wantW = Math.round(composition.width * scale);
  if (fs.existsSync(out)) {                       // resume, but only from parts at THIS resolution
    const n = frameCount(out), w = videoWidth(out);
    if (n === wantFrames && w === wantW) { log(`${a}-${b} kept`); return true; }
    log(`${a}-${b} redo: part is ${n} f ${w}px, want ${wantFrames} f ${wantW}px`);
    fs.rmSync(out, { force: true });
  }
  const t0 = Date.now();
let est = EST;
  try {
    await renderMedia({
      composition, serveUrl, codec: "h264", outputLocation: out, inputProps, frameRange: [a, b], scale, muted: true,
      concurrency: conc, crf: 16, browserExecutable: BROWSER, chromiumOptions, timeoutInMilliseconds: 240000,
      onBrowserLog: (l) => { if (l.type === "error") console.error(`  browser: ${l.text.slice(0, 200)}`); },
    });
  } catch (e) { log(`${a}-${b} FAILED conc ${conc}: ${String(e.message || e).slice(0, 160)}`); return false; }
  const n = frameCount(out);
  const took = (Date.now() - t0) / 60000;
  if (took > est) est = took;                          // this run now knows better than the default
  log(`${a}-${b} ok=${n === b - a + 1 ? 1 : 0} ${n} f ${took.toFixed(1)} min`);
  return n === b - a + 1;
};

const t0 = Date.now();
const spent = () => (Date.now() - t0) / 60000;
const done = [];
const queue = [...chunks];
while (queue.length) {
  if (BUDGET > 0 && spent() + est > BUDGET) {          // the next chunk could run past the budget: end here, not mid-chunk
    log(`time budget ${BUDGET} min: ${spent().toFixed(1)} spent, next chunk allows ~${est.toFixed(0)}: stopping after ${done.length}/${chunks.length}`);
    break;
  }
  const c = queue.shift();
  if (await render(c, CONC)) { done.push(c); continue; }
  const inner = starts.filter((s) => s > c[0] && s <= c[1]);
  if (inner.length) {                                   // split at the middle shot boundary and retry both halves
    const m = inner[Math.floor((inner.length - 1) / 2)];
    queue.unshift([c[0], m - 1], [m, c[1]]);
    log(`${c.join("-")} split at ${m}`);
  } else if (await render(c, 1)) done.push(c);
  else { log(`${c.join("-")} failed twice as one shot: stop`); process.exit(1); }
}
if (only) process.exit(0);
const missing = chunks.filter((c) => !done.some((d) => d[0] === c[0] && d[1] === c[1]));
if (missing.length) {                                   // budget ran out, or a chunk kept failing
  log(`PARTIAL ${done.length}/${chunks.length} chunks done; missing ${missing.map((c) => c.join("-")).join(" ")}`);
  log(`next run resumes from the kept parts (${PARTS})`);
  process.exit(2);                                      // 2 = unfinished, not an error: re-run to continue
}

done.sort((x, y) => x[0] - y[0]);
const list = path.join(PARTS, "list.txt");
fs.writeFileSync(list, done.map((c) => `file '${partFile(c).replace(/\\/g, "/")}'`).join("\n") + "\n");
const video = path.join(PARTS, "video.mp4");
execFileSync("ffmpeg", ["-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", video]);
// Where the soundtrack comes from, in order of preference:
//   1. --audio <file>                 explicit
//   2. out/<slug>/final/stems/mix.wav the stems built for this render
//   3. public/audio/<slug>/mix.mp3    the mix the film itself plays (what CI's `sound.py build` writes)
//   4. projects/<slug>/audio/vo.wav   the raw voice, last resort: no music, no effects
const mix = path.join(FINAL, "stems", "mix.wav");
const filmMix = path.join(REPO, "public", "audio", slug, "mix.mp3");
const voice = path.join(REPO, "projects", slug, cfg.voice || "audio/vo.wav");
const audio = opt("--audio", fs.existsSync(mix) ? mix : fs.existsSync(filmMix) ? filmMix : voice);
if (!fs.existsSync(audio)) throw new Error(`no soundtrack: pass --audio <file> (looked for ${mix}, ${filmMix}, ${voice})`);
if (!args.includes("--audio")) log(`muxing ${path.relative(REPO, audio)}${audio === voice ? " (voice only: no mix found)" : ""}`);
const final = path.join(FINAL, `${safe}.mp4`);
execFileSync("ffmpeg", ["-y", "-v", "error", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "320k", "-shortest", final]);
const n = frameCount(final);
log(`final ${final} ${n} f (${n === END ? "matches" : "MISMATCH vs " + END} the composition)`);
