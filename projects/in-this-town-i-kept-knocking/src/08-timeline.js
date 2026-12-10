/* ============================================================================
   TIMELINE — durations come from the repo narration pipeline when present
   (audio/timing.json: real, aligned clip times), otherwise from the measured
   per-clip mp3 lengths. Shot order never changes.
   ========================================================================== */

const SHOTS = [
  ...SHOTS_A1,
  ...(typeof SHOTS_A2 !== 'undefined' ? SHOTS_A2 : []),
  ...(typeof SHOTS_A3 !== 'undefined' ? SHOTS_A3 : []),
  ...(typeof SHOTS_A4 !== 'undefined' ? SHOTS_A4 : []),
];

const TAIL = 0.55;            // room for a reveal to land before the next cut
const DEFAULT_LINE = 3.0;

/* clip names in narration.md, in shot order (beat numbers 1..56) */
const CLIP_FOR_BEAT = (() => {
  const map = {};
  const groups = [
    ['a1-knock', [1, 2, 3, 4]],
    ['a1-loss', [5, 6, 7, 8]],
    ['a1-week', [9, 10, 11, 12]],
    ['a2-night', [13, 14, 15, 16]],
    ['a2-race', [17, 18, 19, 20]],
    ['a2-proof', [21, 22, 23, 24]],
    ['a2-ceiling', [25, 26, 27]],
    ['a3-tunnel', [28, 29, 30, 31]],
    ['a3-answer', [32, 33, 34, 35]],
    ['a3-trapped', [36, 37, 38, 39]],
    ['a3-plan', [40, 41, 42, 43]],
    ['a3-shake', [44, 45, 46, 47]],
    ['a3-home', [48, 49, 50]],
    ['a4-answer', [51, 52, 53, 54]],
    ['a4-loop', [55, 56]],
  ];
  for (const [name, beats] of groups) for (const b of beats) map[b] = name;
  return map;
})();

/* word onsets for a beat: the words whose index falls inside that beat's line */
const BEAT_WORDS = (() => {
  const out = {};
  if (typeof WORD_LINES === 'undefined') return out;
  for (const line of WORD_LINES) out[line.beat] = line;
  return out;
})();

let cursor = 0;
for (const s of SHOTS) {
  const line = BEAT_WORDS[s.beat];
  const clipName = CLIP_FOR_BEAT[s.beat];
  const clip = (typeof CLIP_TIMING !== 'undefined' && clipName) ? CLIP_TIMING[clipName] : null;
  const fallback = (typeof MEASURED_DUR !== 'undefined' && s.audio) ? MEASURED_DUR[s.audio.replace('.mp3','')] : null;

  if (line && line.end > line.start) {
    // real aligned word span for this exact line
    s.dur = (line.end - line.start) + TAIL;
  } else if (clip && clip.seconds) {
    s.dur = Math.max(s.minDur || 0, clip.seconds / 4 + TAIL);
  } else if (fallback) {
    s.dur = Math.max(s.minDur || 0, fallback + 0.22 + TAIL);
  } else {
    s.dur = s.minDur || DEFAULT_LINE;
  }
  s.start = cursor;
  cursor += s.dur;
  s.end = cursor;
}

const TIMELINE = {
  shots: SHOTS,
  duration: cursor,
  frameAt(tSec) {
    const t = clamp(tSec, 0, cursor - 1e-4);
    let shot = SHOTS[SHOTS.length - 1];
    for (const s of SHOTS) { if (t >= s.start && t < s.end) { shot = s; break; } }
    const u = clamp((t - shot.start) / shot.dur, 0, 1);
    const fade = shot.fade ? shot.fade(u) : 0;
    return svgFrame(shot, u, t, { fade, captions: true });
  },
  shotAt(tSec) {
    for (const s of SHOTS) if (tSec >= s.start && tSec < s.end) return s;
    return SHOTS[SHOTS.length - 1];
  },
};
