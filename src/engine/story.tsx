import { Fragment } from "react";
import type React from "react";
import type { AnimName, GaitName } from "./anim";
import { useActiveShot, useTime } from "./defineFilm";
import { clamp01, easings, smoothstep } from "./math";
import type { EaseName, Vec3 } from "./math";
import type { CaptionWord, SceneDef, Shot } from "./types";

/**
 * STORY FILMS — the narration is the clock.
 *
 * In a narrated, fast-cut film nobody types `at: 12.4`. The voice is recorded,
 * `scripts/narration.py` measures when each word is said, and every shot is
 * tied to the words spoken over it (a CUE). Change the script, rebuild the
 * timing, and all 80 cuts move with it.
 *
 *   narration.md  →  audio  →  timing.json  →  storyScene(timing, …)
 */

export type Timing = {
  fps: number;
  /** Whole film, seconds. */
  duration: number;
  /** Legacy summary: true if no words were measured. False does not rule out a guessed clip. */
  estimated?: boolean;
  /** Written by new builds. Archived clocks may only record the method per clip. */
  wordTiming?: "estimated" | "aligned" | "partial";
  cues: Array<{ id: string; start: number; end: number; text: string }>;
  words: CaptionWord[];
};

export type StageInfo = {
  /** Continuous seconds since scene start, unchanged by cutting to another camera. */
  sceneTime: number;
  /** Length of this shot in seconds. */
  dur: number;
  /** 0 at the cut in, 1 at the cut out. For shot-wide envelopes only; time
   * physical actions with local seconds (`t`) and their own durations. */
  p: number;
};

export type StoryShot = Omit<Shot, "at" | "dur" | "cue"> & {
  /** Id of the narration line this shot is cut to. */
  cue: string;
  /** Keep the take rolling through this later, contiguous cue (inclusive). */
  through?: string;
  /**
   * A cut INSIDE a line. Leave it out and the shot starts with the line. Give seconds (into the line) and this
   * shot takes over from the one before it, which must be on the same cue: an action line can be three or four
   * angles instead of one. `t` in `stage` then counts from this cut, so subtract `cut` from a `wordAt` time.
   */
  cut?: number;
  /**
   * Who and what is in front of the lens for this shot. `t` is seconds since
   * the cut. It is a plain function: do not call hooks in it (return a
   * component that does, if you need one).
   */
  stage?: (t: number, info: StageInfo) => React.ReactNode;
};

export type StorySceneDef = {
  id: string;
  title: string;
  shots: StoryShot[];
  /** Optional: things that stay for the whole scene. */
  Component?: React.FC;
};

function cueOf(timing: Timing, id: string, sceneId: string) {
  const cue = timing.cues.find((c) => c.id === id);
  if (!cue) {
    throw new Error(
      `[${sceneId}] shot cue "${id}" is not in timing.json. Is the line in narration.md, and did you rebuild the timing?`,
    );
  }
  return cue;
}

/** Build an engine scene whose cuts land on narration cues. */
export function storyScene(timing: Timing, def: StorySceneDef): SceneDef {
  if (def.shots.length === 0) throw new Error(`[${def.id}] a story scene needs at least one shot.`);
  const start = cueOf(timing, def.shots[0].cue, def.id).start;

  let cursor = start;
  let previous = "";
  let previousIndex = -1;
  const groups = def.shots.map((shot) => {
    const cue = cueOf(timing, shot.cue, def.id);
    const i = timing.cues.indexOf(cue);
    const last = shot.through ? timing.cues.indexOf(cueOf(timing, shot.through, def.id)) : i;
    if (last < i) throw new Error(`[${def.id}] through must not precede its first cue.`);
    const cut = shot.cut ?? 0;
    if (!Number.isFinite(cut) || cut < 0 || cut >= cue.end - cue.start) {
      throw new Error(`[${def.id}] shot "${shot.cue}" cuts outside its cue.`);
    }
    if (cut > 0) {
      if (shot.cue !== previous || previousIndex !== i) throw new Error(`[${def.id}] shot "${shot.cue}" cannot cut inside a cue already covered by another take.`);
    } else if (Math.abs(cue.start - cursor) > 1e-3 || (previousIndex >= 0 && i !== previousIndex + 1)) {
      throw new Error(`[${def.id}] cue ${shot.cue} must follow the previous take in order.`);
    }
    const onsets = timing.cues.slice(i, last + 1);
    if (onsets.some((c, n) => n > 0 && Math.abs(c.start - onsets[n - 1].end) > 1e-3)) {
      throw new Error(`[${def.id}] a take can only extend through contiguous cues.`);
    }
    cursor = onsets[onsets.length - 1].end;
    previous = shot.cue;
    previousIndex = last;
    return { begin: cue.start + cut, end: cursor, onsets: cut ? onsets.slice(1) : onsets };
  });
  const shots: Shot[] = def.shots.map((shot, i) => {
    const { begin, end: tail, onsets } = groups[i];
    const next = def.shots[i + 1];
    const end = next?.cut ? groups[i + 1].begin : tail;
    if (end - begin < 0.1) throw new Error(`[${def.id}] shot ${i} on "${shot.cue}" is shorter than a tenth of a second.`);
    const { stage: _stage, cut: _cut, through: _through, ...camera } = shot;
    return { ...camera, at: begin - start, dur: end - begin, cueOnsets: onsets.map(c => ({ id: c.id, at: c.start - start })) };
  });

  const sampleStage = (index: number, local: number) => {
    const { dur, at } = shots[index];
    return def.shots[index].stage?.(local, { dur, p: clamp01(local / dur), sceneTime: at + local });
  };
  const Component: React.FC = () => {
    const t = useTime();
    let index = 0;
    for (let i = 0; i < shots.length; i++) if (shots[i].at <= t + 1e-6) index = i;
    const local = t - shots[index].at;
    return (
      <>
        {def.Component ? <def.Component /> : null}
        {/* The key remounts the stage on every cut, so one shot's state never leaks into the next. */}
        <Fragment key={`${def.shots[index].cue}#${index}`}>{sampleStage(index, local)}</Fragment>
      </>
    );
  };

  return { id: def.id, title: def.title, duration: cursor - start, shots, Component, sampleStage };
}

/**
 * A part of the world that only exists for some shots. A shot names its zone
 * (`zone: "town"`); every other zone is hidden, lights included, so a film can
 * hold a village, a bedroom and a lava lake without drawing all three.
 * A shot with no zone shows everything. "a+b" shows two zones.
 * `with` lists other zones this one also appears in: a town wall that is seen
 * from the town and from outside it is `<Zone name="wall" with={["town", "lake"]}>`.
 */
export const Zone: React.FC<{ name: string; with?: string[]; children: React.ReactNode }> = ({
  name,
  with: companions = [],
  children,
}) => {
  const active = useActiveShot();
  const zone = active?.shot.zone;
  const on = zone === undefined ? null : zone.split("+");
  const visible = on === null || on.includes(name) || companions.some((other) => on.includes(other));
  return <group visible={visible}>{children}</group>;
};

/**
 * Walk in a straight line during a shot. Spread the result into an avatar:
 *   <Hero {...stride([0,0,0], [0,0,3], p)} animation="walk" />
 * The feet follow the ground because `animDistance` is real metres.
 */
export function stride(a: Vec3, b: Vec3, p: number): { position: Vec3; rotationY: number; animDistance: number } {
  const k = clamp01(p);
  const dx = b[0] - a[0];
  const dz = b[2] - a[2];
  return {
    position: [a[0] + dx * k, a[1] + (b[1] - a[1]) * k, a[2] + dz * k],
    rotationY: Math.atan2(dx, dz),
    animDistance: Math.hypot(dx, dz) * k,
  };
}

function lerpAngle(a: number, b: number, k: number): number {
  const diff = Math.atan2(Math.sin(b - a), Math.cos(b - a));
  return a + diff * k;
}

/**
 * Time-windowed walk segment for `storyScene` stages. Spread into an avatar:
 *   <Hero {...walkSegment(A, B, t, 0, 1.4)} face="happy" time={t} />
 * Stationary/vertical-only segments stay `"idle"` (`animDistance: 0`), feet always
 * face the true direction of horizontal travel (`atan2(dx, dz)` — never crab-walking
 * sideways), and after stopping you can turn smoothly toward `endYaw` during `settle`.
 */
export function walkSegment(
  a: Vec3,
  b: Vec3,
  t: number,
  start: number,
  end: number,
  opts: { gait?: GaitName; ease?: EaseName; settle?: number; endYaw?: number; yaw?: number } = {},
): {
  position: Vec3;
  rotationY: number;
  animDistance: number;
  animation: AnimName;
  blendTo?: AnimName;
  blend: number;
} {
  const span = Math.max(1e-3, end - start);
  const raw = clamp01((t - start) / span);
  const k = easings[opts.ease ?? "inOutSine"](raw);
  const dx = b[0] - a[0];
  const dy = b[1] - a[1];
  const dz = b[2] - a[2];
  const horiz = Math.hypot(dx, dz);
  const position: Vec3 = [a[0] + dx * k, a[1] + dy * k, a[2] + dz * k];
  const finalYaw = opts.endYaw ?? opts.yaw;
  const travelYaw = horiz > 1e-4 ? Math.atan2(dx, dz) : (finalYaw ?? 0);
  if (horiz < 1e-4 || t < start) {
    return { position, rotationY: travelYaw, animDistance: 0, animation: "idle", blend: 1 };
  }
  const gait = opts.gait ?? "walk";
  const settle = Math.max(1e-3, opts.settle ?? 0.25);
  const animDistance = horiz * k;
  const turnK = finalYaw !== undefined && t > end ? smoothstep(clamp01((t - end) / settle)) : 0;
  const rotationY = finalYaw !== undefined ? lerpAngle(travelYaw, finalYaw, turnK) : travelYaw;
  if (t <= end) {
    const rampIn = Math.max(1e-3, Math.min(0.16, span * 0.3));
    return {
      position,
      rotationY,
      animDistance,
      animation: gait,
      blendTo: "idle",
      blend: smoothstep(clamp01((t - start) / rampIn)),
    };
  }
  return {
    position,
    rotationY,
    animDistance,
    animation: "idle",
    blendTo: gait,
    blend: smoothstep(clamp01((t - end) / settle)),
  };
}
