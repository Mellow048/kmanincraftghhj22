import type { StoryShot } from './story';

type Stage = NonNullable<StoryShot['stage']>;
type Angle = Omit<StoryShot, 'cue' | 'cut' | 'stage'>;
type Setup = {
  /** Duration of the original performance, independent of angle length. */
  duration: number;
  /** Source time at cue-in, for trimming lead-in without changing gait. */
  start?: number;
  /** Optional local speed adjustment for this performance only. */
  rate?: number;
  /** Editorial offsets in seconds from cue-in, in strictly ascending order. */
  cuts: readonly { at: number; angle: Partial<Angle> & Pick<Angle, 'note'> }[];
};

/** Put two or more cameras on ONE deterministic performance. Camera easing
 * uses shot-local time, while an actor and the thing in their hand share the
 * same source time and normalized progress across each edit. */
export function cutPerformance(lead: StoryShot & { stage: Stage }, setup: Setup): StoryShot[] {
  const { duration, start = 0, rate = 1, cuts } = setup;
  if (!Number.isFinite(duration) || duration <= 0 || !Number.isFinite(start) || start < 0 || start >= duration || !Number.isFinite(rate) || rate <= 0) {
    throw new Error(`[${lead.cue}] invalid performance clock.`);
  }
  if (lead.cut !== undefined) throw new Error(`[${lead.cue}] cutPerformance requires a cue-in shot.`);
  let previous = 0;
  for (const cut of cuts) {
    if (!Number.isFinite(cut.at) || cut.at <= previous || !cut.angle.note?.trim()) {
      throw new Error(`[${lead.cue}] inserts need an ascending cue offset and a reason for the new angle.`);
    }
    previous = cut.at;
  }
  const stageAt = (at: number): Stage => local => {
    const t = Math.max(0, Math.min(duration, start + (local + at) * rate));
    return lead.stage(t, { dur: duration, p: t / duration });
  };
  return [
    { ...lead, stage: stageAt(0) },
    ...cuts.map(({ at, angle }) => ({ ...lead, ...angle, cut: at, stage: stageAt(at) })),
  ];
}
