/** Editorial clock only. This doesn't score animation, predict audience retention, or police holds. */
export function cutCadence(shots, fps, { openingSeconds = 3, holdSeconds = 3 } = {}) {
  const clock = shots.map(({ at, dur, cue }) => ({
    frame: Math.round(at * fps),
    end: Math.round((at + dur) * fps),
    cue,
  }));
  const lengths = clock.map(s => s.end - s.frame).sort((a, b) => a - b);
  const mid = Math.floor(lengths.length / 2);
  const median = lengths.length === 0 ? 0 : lengths.length % 2 ? lengths[mid] : (lengths[mid - 1] + lengths[mid]) / 2;
  return {
    medianSeconds: median / fps,
    opening: clock.filter(s => s.frame < openingSeconds * fps),
    holds: clock.filter(s => s.end - s.frame >= holdSeconds * fps),
  };
}
