import {
  CitizenLead,
  FloatingItemPyramid,
  FloatingNumber,
  PLACE,
  cam,
  ease,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const countWord = wordAt("4.count", "sixteen");
const bigWord = wordAt("4.big", "emeralds");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "The Pile Grows Itself",
  shots: [
    {
      cue: "4.stack",
      ...cam.push({
        on: on(PLACE.field, 0, 1.5, 0.1),
        dist: 5.6,
        to: 4.6,
        yaw: -16,
        pitch: 13,
        fov: 46,
        screenOffset: [0, 0.05],
      }),
      zone: "field",
      note: "Reverse low angle: Felint tiny under the FloatingItemPyramid climbing overhead.",
      stage: (t) => {
        const grow = ease(ramp(t, 0.12, 2.0));
        return (
          <>
            <FloatingItemPyramid count={Math.min(10, 3 + Math.round(grow * 7))} position={on(PLACE.field, 0.4, 1.8 + grow * 0.35, 1.1)} t={t} scale={0.8 + grow * 0.55} />
            <CitizenLead position={on(PLACE.field, -0.5, 0, 0.55)} rotationY={0.6} animation="reach" face="wow" time={t} />
          </>
        );
      },
    },
    {
      cue: "4.count",
      ...cam.orbit({
        on: on(PLACE.field, 0.1, 1.5, 0.55),
        dist: 4.6,
        distTo: 3.8,
        yaw: -10,
        yawTo: 10,
        pitch: 8,
        fov: 45,
        screenOffset: [0, 0.07],
      }),
      impacts: [{ at: countWord, amp: 0.022, dur: 0.2 }],
      zone: "field",
      note: "The count-up: FloatingNumber climbs 1->1024 while the pyramid reddens? keeps green/gold.",
      stage: (t) => {
        const grow = ease(ramp(t, 0.15, 2.3));
        const n = Math.max(1, Math.round(ease(ramp(t, 0.15, 2.2)) ** 2 * 1024));
        return (
          <>
            <FloatingNumber text={String(n)} color="#3fd46a" position={on(PLACE.field, 0.15, 2.15, 0.25)} height={0.32 + grow * 0.22} />
            <FloatingItemPyramid count={Math.min(10, 2 + Math.round(grow * 8))} position={on(PLACE.field, 0.2, 1.12, 0.7)} t={t} scale={0.62 + grow * 0.4} />
            <CitizenLead position={on(PLACE.field, -0.95, 0, 0.85)} rotationY={0.7} animation="jump" face="grin" animDistance={0.35} time={t} />
          </>
        );
      },
    },
    {
      cue: "4.big",
      ...cam.truck({
        on: on(PLACE.field, -0.8, 1.25, 0.6),
        by: [1.7, 0, 0],
        dist: 5.2,
        yaw: -32,
        pitch: 26,
        fov: 46,
        screenOffset: [0, 0.07],
      }),
      impacts: [{ at: bigWord, amp: 0.02, dur: 0.22 }],
      zone: "field",
      note: "Wide dolly across the rows: pyramid at max, Felint with both arms up.",
      stage: (t) => (
        <>
          <FloatingItemPyramid count={10} position={on(PLACE.field, 0.5, 1.75, 0.75)} t={t} scale={1.15} />
          <FloatingNumber text="1024!" color="#ffd84d" position={on(PLACE.field, 0.5, 1.35, 0)} height={0.26 * pop(t, 0.18)} />
          <CitizenLead position={on(PLACE.field, -0.7, 0, 0.85)} rotationY={0.35} animation="cheer" face="wow" time={t} />
        </>
      ),
    },
    {
      cue: "4.quiet",
      ...cam.push({
        on: on(PLACE.field, 0, 1.15, 0.6),
        dist: 5.0,
        to: 4.2,
        yaw: 8,
        pitch: 8,
        fov: 44,
        screenOffset: [0, 0.08],
      }),
      zone: "field",
      note: "Quiet beat: night-calm face, hands off the chest — the pile grows on its own.",
      stage: (t) => {
        const calmRamp = ramp(t, 0.1, 1.6);
        return (
          <>
            <CitizenLead position={on(PLACE.field, -0.35 - calmRamp * 0.62, 0, 0.35)} rotationY={-Math.PI / 2} animation={calmRamp < 0.75 ? "walk" : "shrug"} face={calmRamp > 0.5 ? "calm" : "grin"} animDistance={0.6} time={t * 0.7} />
            <FloatingItemPyramid count={10} position={on(PLACE.field, 0, 1.78, 0.85)} t={t} scale={1.15} />
          </>
        );
      },
    },
    {
      cue: "4.math",
      ...cam.orbit({
        on: on(PLACE.field, 0.2, 1.35, 0.3),
        dist: 6.0,
        distTo: 5.0,
        yaw: 14,
        yawTo: -14,
        pitch: 8,
        fov: 45,
        screenOffset: [0, 0.06],
      }),
      zone: "field",
      note: "Pull out: scale of the doubling lands against a tiny Felint by the rows.",
      stage: (t) => (
        <>
          <FloatingItemPyramid count={10} position={on(PLACE.field, 0.35, 1.95, 0.8)} t={t} scale={1.2} />
          <CitizenLead position={on(PLACE.field, -1.0, 0, 0.75)} rotationY={0.8} animation="reach" face="smile" time={t} />
          <FloatingNumber text="DAY 10" color="#ffd84d" position={on(PLACE.field, 0.35, 1.5, 0)} height={0.2 * pop(t, 0.25)} />
        </>
      ),
    },
  ],
});
