import {clamp01, smoothstep, type Vec3} from './math';

/** A travel profile with short acceleration/braking and a constant-speed middle.
 * Ramps are in seconds (or in the caller's clock units), not proportional to a
 * narration line. Unlike full-interval smoothstep, it doesn't coast in and out. */
export function travelProfile(time: number, start: number, end: number, rampIn = .13, rampOut = .18) {
  const duration = end - start;
  if (!(duration > 0) || ![time, start, end, rampIn, rampOut].every(Number.isFinite) || rampIn < 0 || rampOut < 0) {
    throw Error('travelProfile needs a finite clock, increasing bounds and non-negative ramps');
  }
  const elapsed = Math.max(0, Math.min(duration, time - start));
  const ratio = Math.min(1, duration / Math.max(duration, (rampIn + rampOut) * 1.25));
  const enter = rampIn * ratio, exit = rampOut * ratio;
  const area = duration - (enter + exit) / 2;
  if (elapsed < enter) return {progress: elapsed ** 2 / (2 * enter * area), velocity: elapsed / (enter * area)};
  const left = duration - elapsed;
  if (left < exit) return {progress: 1 - left ** 2 / (2 * exit * area), velocity: left / (exit * area)};
  return {progress: clamp01((elapsed - enter / 2) / area), velocity: elapsed > 0 && left > 0 ? 1 / area : 0};
}

/** Distance-driven locomotion. Time is source-performance time, so camera cuts
 * can reuse the same sample. Ground travel excludes stairs' vertical component. */
export function traverse(from: Vec3, to: Vec3, time: number, start: number, end: number, rampIn = .13, rampOut = .18) {
  const {progress,velocity} = travelProfile(time,start,end,rampIn,rampOut);
  const dx=to[0]-from[0], dy=to[1]-from[1], dz=to[2]-from[2], distance=Math.hypot(dx,dz);
  const position: Vec3 = [from[0]+dx*progress,from[1]+dy*progress,from[2]+dz*progress];
  const speed=distance*velocity;
  return {position, rotationY:Math.atan2(dx,dz), animDistance:distance*progress, speed,
    gaitWeight:distance>.05?smoothstep(clamp01(speed/.85)):0, moving:speed>1e-6};
}

/** One-shot action, in seconds. Anticipation and follow-through are distinct from
 * the strike; the strike does not get slower just because the shot is longer. */
export function actionBeat(time: number, hit: number, {windup=.24, strike=.11, recover=.26}={}) {
  if (![time,hit,windup,strike,recover].every(Number.isFinite) || strike<=0 || windup<0 || recover<=0) {
    throw Error('actionBeat needs a finite clock and positive strike/recovery');
  }
  const launch=hit-strike;
  const ease=(t:number)=>smoothstep(clamp01(t));
  const drive=ease((time-launch)/strike), settle=ease((time-hit)/recover);
  const prepare=windup>0?ease((time-launch+windup)/windup):+(time>=launch);
  return {anticipation:prepare*(1-drive), drive, settle, contact:drive*(1-settle)};
}
