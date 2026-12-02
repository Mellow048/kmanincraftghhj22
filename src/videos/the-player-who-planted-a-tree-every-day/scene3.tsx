import {
  BOOK,
  Finn,
  LeafPile,
  OpenBookPage,
  PLACE,
  Player,
  Quill,
  SAPLING,
  Sapling,
  cam,
  ease,
  moveBetween,
  on,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const faceBox = { key: "finn", center: [0, 1.25, 0] as [number, number, number], size: [0.55, 0.65, 0.50] as [number, number, number] };
const modFace = { key: "mod", center: [0, 1.25, 0] as [number, number, number], size: [0.55, 0.65, 0.50] as [number, number, number] };
const quillSub = { key: "quill", center: [0, 0, 0] as [number, number, number], size: [0.45, 0.65, 0.2] as [number, number, number] };

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Broken In Front Of Him",
  shots: [
    {
      cue: "3.mod",
      subjects: [modFace, faceBox],
      ...cam.push({
        on: on(PLACE.spawn, 0.0, 1.3, 0.55),
        dist: 5.0,
        to: 4.3,
        yaw: 12,
        pitch: 7,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Mod stands arms-crossed blocking the center tile as Finn walks up.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, -0.75, 0, 0.5), on(PLACE.spawn, -0.35, 0, 0.55), t, 0, 1.1);
        return (
          <>
            <Finn key="finn" position={w.position} rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="neutral" time={t} />
            <Player key="mod" role="bully" position={on(PLACE.spawn, 0.35, 0, 0.55)} rotationY={-1.2} animation="guard" face="smug" time={t} />
          </>
        );
      },
    },
    {
      cue: "3.rule",
      subjects: [modFace],
      ...cam.push({
        on: on(PLACE.spawn, 0.45, 1.35, 0.55),
        dist: 2.8,
        to: 2.2,
        yaw: -24,
        pitch: 5,
        fov: 40,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Close-up on the Mod pointing sharply down at the stone.",
      stage: (t) => (
        <Player key="mod" role="bully" position={on(PLACE.spawn, 0.45, 0, 0.55)} rotationY={-0.6} animation="point" face="smug" time={t} />
      ),
    },
    {
      cue: "3.plant",
      subjects: [faceBox, SAPLING],
      ...cam.push({
        on: on(PLACE.spawn, -0.05, 0.9, 0.58),
        dist: 4.5,
        to: 3.8,
        yaw: -14,
        pitch: 12,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Finn kneels anyway and presses a fresh green sapling right between them.",
      stage: (t) => (
        <>
          <Finn key="finn" position={on(PLACE.spawn, -0.35, 0, 0.55)} rotationY={1.1} animation="reach" face="neutral" time={t} />
          <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.15, 0, 0.65)} growth={0.4 + 0.6 * ease(ramp(t, 0.1, 0.9))} />
        </>
      ),
    },
    {
      cue: "3.break",
      subjects: [modFace, SAPLING],
      ...cam.push({
        on: on(PLACE.spawn, 0.2, 0.95, 0.58),
        dist: 4.6,
        to: 3.9,
        yaw: 16,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "The Mod swings his arm down; the sapling tilts and snaps.",
      stage: (t) => {
        const hit = ease(ramp(t, Math.max(0.1, wordAt("3.break", "snapped") - 0.15), wordAt("3.break", "snapped") + 0.35));
        return (
          <>
            <Player key="mod" role="bully" position={on(PLACE.spawn, 0.42, 0, 0.5)} rotationY={-0.9} animation="reach" face="smug" time={t} />
            <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.0, 0, 0.68)} lean={hit * 1.1} growth={1 - hit * 0.45} />
          </>
        );
      },
    },
    {
      cue: "3.twig",
      subjects: [faceBox, { key: "leaves", center: [0, 0.1, 0], size: [0.65, 0.25, 0.65] }],
      ...cam.push({
        on: on(PLACE.spawn, -0.1, 0.85, 0.6),
        dist: 4.4,
        to: 3.7,
        yaw: -10,
        pitch: 14,
        fov: 45,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Close-up: Finn picks up the snapped twig and leaves without a word.",
      stage: (t) => (
        <>
          <Finn key="finn" position={on(PLACE.spawn, -0.32, 0, 0.55)} rotationY={0.75} animation="reach" face="worried" time={t} />
          <group key="leaves" position={on(PLACE.spawn, 0.1, 0.02, 0.68)}>
            <LeafPile position={[0, 0, 0]} />
          </group>
        </>
      ),
    },
    {
      cue: "3.write",
      subjects: [BOOK, quillSub],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.38, 0.55),
        dist: 4.8,
        to: 4.1,
        yaw: 10,
        pitch: 6,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Close-up on the book: white quill writes Page 413.",
      stage: (t) => {
        const write = ease(ramp(t, 0.1, 1.1));
        return (
          <>
            <OpenBookPage key="book" position={on(PLACE.spawn, 0, 1.4, 0.55)} scale={0.78} header="PAGE 413 OF 413" lines={["Broke at spawn.", "Plant again."]} progress={write} />
            <Quill key="quill" subjectKey="quill" position={on(PLACE.spawn, 0.2 + Math.sin(t * 9) * 0.08, 1.35, 0.72)} />
          </>
        );
      },
    },
  ],
});
