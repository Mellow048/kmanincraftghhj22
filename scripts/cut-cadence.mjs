/** Editorial clock only. This doesn't score animation, predict audience retention, or decide if a cut is meaningful. */
export function cutCadence(shots, fps, { openingSeconds = 3, holdSeconds = 3, maxShotSeconds } = {}) {
  const clock = shots.map(({ at, dur, cue }) => ({
    frame: Math.round(at * fps),
    end: Math.round((at + dur) * fps),
    cue,
  }));
  const lengths = clock.map(s => s.end - s.frame).sort((a, b) => a - b);
  const mid = Math.floor(lengths.length / 2);
  const median = lengths.length === 0 ? 0 : lengths.length % 2 ? lengths[mid] : (lengths[mid - 1] + lengths[mid]) / 2;
  if (maxShotSeconds !== undefined && (!Number.isFinite(maxShotSeconds) || maxShotSeconds <= 0)) {
    throw Error("maxShotSeconds must be a positive, finite number.");
  }
  return {
    medianSeconds: median / fps,
    opening: clock.filter(s => s.frame < openingSeconds * fps),
    holds: clock.filter(s => s.end - s.frame >= holdSeconds * fps),
    overlength: maxShotSeconds === undefined ? [] : clock.filter(s => s.end - s.frame > Math.round(maxShotSeconds * fps)),
  };
}
