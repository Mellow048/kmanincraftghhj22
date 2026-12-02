import {
  BOOK,
  BurntTree,
  Finn,
  FireCluster,
  OpenBookPage,
  PLACE,
  Player,
  SAPLING,
  Sapling,
  actor,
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
const fireSub = { key: "fire", center: [0, 0.8, 0] as [number, number, number], size: [1.8, 1.5, 0.8] as [number, number, number] };

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The 412-Page Book",
  shots: [
    {
      cue: "2.ask",
      subjects: [actor("narrator"), faceBox],
      ...cam.push({
        on: on(PLACE.spawn, -0.05, 1.15, 0.55),
        onTo: on(PLACE.spawn, -0.05, 1.15, 0.85),
        dist: 5.2,
        to: 4.5,
        yaw: 12,
        pitch: 7,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Narrator catches up with Finn walking across spawn and taps his shoulder.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, -0.55, 0, 0.1), on(PLACE.spawn, -0.32, 0, 0.75), t, 0, 1.1);
        return (
          <>
            <Player key="narrator" role="narrator" position={w.position} rotationY={w.rotationY} animation={w.moving ? "walk" : "talk"} animDistance={w.animDistance} face="worried" time={t} />
            <Finn key="finn" position={on(PLACE.spawn, 0.28, 0, 0.72)} rotationY={-0.65} animation="idle" face="neutral" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.book",
      subjects: [BOOK],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.38, 0.55),
        dist: 4.8,
        to: 4.1,
        yaw: 8,
        pitch: 5,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Close-up on the worn written book opening to Page 1 of 412.",
      stage: (t) => (
        <>
          <Finn position={on(PLACE.spawn, -0.75, 0, 0.25)} rotationY={0.4} animation="hold" face="neutral" time={t} />
          <group key="book" position={on(PLACE.spawn, 0, 1.4 + Math.sin(t * 2) * 0.01, 0.55)}>
            <OpenBookPage position={[0, 0, 0]} scale={0.78} header="PAGE 1 OF 412" lines={["May 14.", "The trees burned."]} progress={ramp(t, 0.05, 0.9)} />
          </group>
        </>
      ),
    },
    {
      cue: "2.fire",
      subjects: [fireSub],
      ...cam.push({
        on: on(PLACE.memory, 0, 1.0, -0.4),
        dist: 5.8,
        to: 5.0,
        yaw: -10,
        pitch: 8,
        fov: 48,
        ease: "inOutSine",
      }),
      zone: "memory",
      look: "overworld-night",
      hud: { filter: "sepia" },
      note: "Flashback: orange flames tear through charred tree trunks in Finn's starter forest.",
      stage: (t) => (
        <>
          <BurntTree position={on(PLACE.memory, -0.8, 0, -0.8)} sway={Math.sin(t * 2) * 0.02} />
          <BurntTree position={on(PLACE.memory, 0.85, 0, -0.9)} sway={-Math.sin(t * 2) * 0.02} />
          <group key="fire" position={on(PLACE.memory, 0, Math.sin(t * 8) * 0.02, -0.4)}>
            <FireCluster position={[0, 0, 0]} t={t} />
          </group>
        </>
      ),
    },
    {
      cue: "2.promise",
      subjects: [faceBox, SAPLING],
      ...cam.push({
        on: on(PLACE.memory, 0.0, 0.95, 0.45),
        dist: 4.6,
        to: 3.9,
        yaw: -14,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "memory",
      look: "overworld-sunset",
      hud: { filter: "sepia" },
      note: "Close-up: Finn holds up a single sapling beside the last burnt stump, promising to replace every tree.",
      stage: (t) => (
        <>
          <BurntTree position={on(PLACE.memory, -0.9, 0, -0.5)} />
          <Finn key="finn" position={on(PLACE.memory, -0.32, 0, 0.35)} rotationY={0.4} animation="reach" face="neutral" time={t} />
          <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.memory, 0.28, 0, 0.65)} growth={0.5 + 0.5 * ease(ramp(t, 0.1, wordAt("2.promise", "replace")))} />
        </>
      ),
    },
  ],
});
