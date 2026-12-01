import { Vox, actionProgress, cam, storyScene } from '../../engine';
import type { ShotSubject, Vec3 } from '../../engine';
import { Hero, Poppy, ease, jolt, ramp, timing, wordAt } from './kit';
import { route, tableAt, tabletop } from './marks';

// Disposable blocking study. Replace the PREMISE, keep the craft: action → travel → consequence.
// The rooted stem bends, not the pot. The lens and the reaching hand share its mark.
const root: Vec3 = [tableAt[0], tabletop + .21, tableAt[2]];
const flower: Vec3 = [root[0], root[1] + .35, root[2]];
const FlinchingFlower = ({ bend, position }: { bend: number; position: Vec3 }) => (
  <group position={position}>
    <Vox kind="stone" tint="#ae603e" tile={.24} position={[0, -.455, 0]} size={[.24, .21, .24]} />
    <Poppy position={[0, -.35, 0]} rotation={[0, 0, bend]} scale={1.12} />
  </group>
);
const faceBox: ShotSubject = { key: 'teller', center: [0, 1.25, 0], size: [.50, .50, .48], body: [.27, 1.44] };
const feetAndFace: ShotSubject = { ...faceBox, center: [0, .74, 0], size: [.60, 1.48, .50] };
const blossom: ShotSubject = { key: 'flower', center: [0, -.08, 0], size: [.63, .48, .30] };
const flinch = wordAt('1.town', 'flinched'), other = wordAt('1.turn', 'other');
// Start mid-attempt: the stem is already edging away on “In this town”. It peeks
// upright as the hand pauses, then recoils fully on the measured word.
const wary = (t: number) => .38 * (1 - actionProgress(t, 0, .32, 'inOutSine'));
const recoil = (t: number, at: number) => actionProgress(t, at, .17, 'outCubic');

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Even the flower was shy",
  shots: [
    {
      cue: "1.town",
      subjects: [faceBox, blossom],

      ...cam.push({ on: [-.34, 1.18, 0], dist: 3.85, to: 3.85, yaw: 47, pitch: 8, fov: 41 }),
      locked: true,
      zone: 'village',
      note: 'Lock the lens so the face, hand and pot share one reference frame. On flinched the stem snaps back in 0.17s, whatever the time between cuts.',
      stage: (t) => <>
        <Hero key="teller" position={route(0).position} rotationY={1.38} animation="reach" blendTo="talk" blend={Math.max(wary(t), ease(ramp(t, flinch - .48, flinch)))} time={t} face={t < flinch ? 'smile' : 'wow'} lookAt={flower} />
        <FlinchingFlower key="flower" position={flower} bend={-wary(t) - .78 * recoil(t, flinch) + jolt(t, flinch, .15)} />
      </>,
    },
    {
      cue: "1.around",
      subjects: [feetAndFace, blossom],
      ...cam.truck({ on: [-.8, .38, 1.22], by: [1.6, 0, 0], dist: 6.8, yaw: 4, pitch: 39, fov: 44 }),
      zone: 'village',
      note: 'Track from high above the table so the audience sees the path. His feet go around its front, not through the wood.',
      stage: (t) => {
        const { walking, ...feet } = route.atSpeed(t, .03, 2.25);
        return <>
          <Hero key="teller" {...feet} animation={walking ? "walk" : "idle"} plantFeet time={t} face="uneasy" lookAt={flower} />
          <FlinchingFlower key="flower" position={flower} bend={-.78 * (1 - actionProgress(t, .08, .55, 'outSine'))} />
        </>;
      },
    },
    {
      cue: "1.turn",
      subjects: [faceBox, blossom],
      ...cam.push({ on: [.34, 1.20, 0], dist: 3.95, to: 3.66, yaw: -51, pitch: 9, fov: 43 }),
      zone: 'village',
      note: 'Reverse to the second attempt. This time the red head bends the OTHER way while the reaching arm drops.',
      stage: (t) => <>
        <Hero key="teller" position={route(1).position} rotationY={-1.38} animation="reach" blendTo="shrug" blend={1 - ease(ramp(t, other, other + .34))} time={t} face={t < other ? 'brave' : 'frown'} lookAt={flower} />
        <FlinchingFlower key="flower" position={flower} bend={.78 * recoil(t, other) - jolt(t, other, .15)} />
      </>,
    },
  ],
});
