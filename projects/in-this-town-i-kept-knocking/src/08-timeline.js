/* ============================================================================
   TIMELINE — put the shots in order, give each one a duration from its own
   audio clip (measured, not guessed), and expose frameAt(seconds).
   ========================================================================== */

const SHOTS = [
  ...SHOTS_A1,
  ...(typeof SHOTS_A2 !== 'undefined' ? SHOTS_A2 : []),
  ...(typeof SHOTS_A3 !== 'undefined' ? SHOTS_A3 : []),
  ...(typeof SHOTS_A4 !== 'undefined' ? SHOTS_A4 : []),
];

/* Measured clip lengths (audio/durations.json, ffprobe); unvoiced beats fall
   back to their minDur so the film still plays end to end. */
const AUDIO_DUR = (typeof MEASURED_DUR !== 'undefined') ? MEASURED_DUR : {
  b01: 2.38, b02: 2.80, b03: 2.04, b04: 2.38, b05: 4.00, b06: 2.04,
  b07: 2.38, b08: 2.12, b09: 2.32, b10: 2.46,
};

const LEAD = 0.22;   // breath before each line
const TAIL = 0.55;   // let the reveal land before the next cut

let cursor = 0;
for (const s of SHOTS) {
  const key = (s.audio || '').replace('.mp3', '');
  const measured = AUDIO_DUR[key];
  s.dur = measured ? Math.max(s.minDur || 0, measured + LEAD + TAIL) : (s.minDur || 2.4);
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
    return svgFrame(shot, u, t, {
      captionText: shot.caption || '',
      captionBeats: shot.captionBeats || [],
      fade,
    });
  },
  shotAt(tSec) {
    for (const s of SHOTS) if (tSec >= s.start && tSec < s.end) return s;
    return SHOTS[SHOTS.length - 1];
  },
};
