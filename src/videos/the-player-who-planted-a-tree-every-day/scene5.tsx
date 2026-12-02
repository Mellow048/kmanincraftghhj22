import {
  BOOK,
  Finn,
  ForestBackdrop,
  OpenBookPage,
  PLACE,
  Player,
  SAPLING,
  Sapling,
  Sign,
  SubscribeSign,
  Tree,
  actor,
  cam,
  ease,
  moveBetween,
  on,
  pop,
  ramp,
  signSubject,
  storyScene,
  timing,
} from "./kit";

const faceBox = { key: "finn", center: [0, 1.25, 0] as [number, number, number], size: [0.55, 0.65, 0.50] as [number, number, number] };
const treeCore = { key: "tree", center: [0, 1.6, 0] as [number, number, number], size: [1.4, 2.5, 1.4] as [number, number, number] };
const subBox = { key: "subscribe", center: [0, -0.15, 0] as [number, number, number], size: [1.5, 1.0, 0.18] as [number, number, number] };

export const scene5 = storyScene(timing, {
  id: "scene5",
  title: "A Forest Started By Finn",
  shots: [
    {
      cue: "5.days",
      subjects: [SAPLING, faceBox],
      ...cam.push({
        on: on(PLACE.spawn, 0, 0.9, 0.4),
        dist: 4.8,
        to: 4.1,
        yaw: -20,
        pitch: 18,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Saplings sprout up across the tiles as Finn watches in disbelief.",
      stage: (t) => {
        const g = 0.25 + 0.75 * ease(ramp(t, 0.1, 1.2));
        return (
          <>
            <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.3, 0, 0.6)} growth={g} />
            <Sapling position={on(PLACE.spawn, -0.75, 0, -0.1)} growth={g} />
            <Sapling position={on(PLACE.spawn, 0.85, 0, -0.3)} growth={g} />
            <Finn key="finn" position={on(PLACE.spawn, -0.3, 0, 0.35)} rotationY={0.4} animation="talk" face="smile" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.trees",
      subjects: [treeCore, faceBox],
      ...cam.push({
        on: on(PLACE.spawn, 0.05, 1.65, 0.1),
        dist: 6.4,
        to: 5.6,
        yaw: 14,
        pitch: 6,
        fov: 48,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Full sunlit oak forest rises around Finn in the spawn plaza.",
      stage: (t) => {
        const grow = ease(ramp(t, 0.05, 1.3));
        return (
          <>
            <group key="tree" position={on(PLACE.spawn, 0.45, 0, -0.35)} scale={0.55 + 0.45 * grow}>
              <Tree position={[0, 0, 0]} height={3.5} spread={0.75} leaf="#4c9a3f" />
            </group>
            <ForestBackdrop position={PLACE.spawn} growth={grow} />
            <Finn key="finn" position={on(PLACE.spawn, -0.45, 0, 0.55)} rotationY={0.25} animation="cheer" face="grin" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.book2",
      subjects: [faceBox, BOOK],
      ...cam.push({
        on: on(PLACE.spawn, 0.0, 1.32, 0.55),
        dist: 4.8,
        to: 4.1,
        yaw: -10,
        pitch: 6,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Finn smiles beside Page 413 of 413 inside the shaded grove.",
      stage: (t) => (
        <>
          <ForestBackdrop position={on(PLACE.spawn, 0, 0, -2.0)} growth={1} />
          <Finn key="finn" position={on(PLACE.spawn, -0.38, 0, 0.45)} rotationY={0.45} animation="hold" face="grin" time={t} />
          <OpenBookPage key="book" position={on(PLACE.spawn, 0.22, 1.35, 0.6)} scale={0.62} header="PAGE 413 OF 413" lines={["413 trees.", "Home again."]} progress={0.6 + 0.4 * ramp(t, 0.05, 0.9)} />
        </>
      ),
    },
    {
      cue: "5.sign",
      subjects: [signSubject(1.65, 0.9), faceBox],
      ...cam.push({
        on: on(PLACE.spawn, 0.0, 1.3, 0.3),
        dist: 5.4,
        to: 4.7,
        yaw: 10,
        pitch: 6,
        fov: 48,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Owner's wooden sign reads STARTED BY FINN beneath the new canopy.",
      stage: (t) => (
        <>
          <ForestBackdrop position={on(PLACE.spawn, 0, 0, -2.0)} growth={1} />
          <Sign key="sign" position={on(PLACE.spawn, 0.1, 1.45, -0.35)} width={1.65} height={0.9} title="STARTED BY FINN" subtitle="SPAWN GROVE" bg="#7c5636" fg="#fff2d6" accent="#5ca647" />
          <Finn key="finn" position={on(PLACE.spawn, -0.45, 0, 0.55)} rotationY={0.35} animation="talk" face="smile" time={t} />
        </>
      ),
    },
    {
      cue: "5.end",
      subjects: [faceBox],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.25, -0.2),
        onTo: on(PLACE.spawn, 0, 1.25, 0.7),
        dist: 3.6,
        to: 2.9,
        yaw: -14,
        pitch: 6,
        fov: 44,
        ease: "linear",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Finn walks happily into the sunlit grove at 6 AM.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, 0, 0, -0.3), on(PLACE.spawn, 0, 0, 0.7), t, 0, 1.4);
        return (
          <>
            <ForestBackdrop position={on(PLACE.spawn, 0, 0, -2.0)} growth={1} />
            <Finn key="finn" position={w.position} rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="grin" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.now",
      subjects: [actor("finn"), actor("owner")],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.2, 0.4),
        dist: 5.2,
        to: 4.5,
        yaw: 16,
        pitch: 8,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Finn and the Owner plant together surrounded by the server.",
      stage: (t) => (
        <>
          <ForestBackdrop position={on(PLACE.spawn, 0, 0, -2.0)} growth={1} />
          <Finn key="finn" position={on(PLACE.spawn, -0.38, 0, 0.4)} rotationY={0.35} animation="reach" face="grin" time={t} />
          <Player key="owner" role="owner" crown position={on(PLACE.spawn, 0.38, 0, 0.45)} rotationY={-0.35} animation="reach" face="happy" time={t} />
        </>
      ),
    },
    {
      cue: "5.cta",
      subjects: [faceBox, subBox],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.3, 0.4),
        dist: 4.6,
        to: 3.9,
        yaw: -8,
        pitch: 6,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Finn waves warmly beside the Subscribe sign in the oak grove.",
      stage: (t) => (
        <>
          <ForestBackdrop position={on(PLACE.spawn, 0, 0, -2.0)} growth={1} />
          <Finn key="finn" position={on(PLACE.spawn, -0.4, 0, 0.45)} rotationY={0.2} animation="wave" face="grin" time={t} />
          <SubscribeSign key="subscribe" position={on(PLACE.spawn, 0.12, 1.45, -0.25)} rotationY={-0.1} scale={0.72 * (0.4 + 0.6 * pop(t, 0.0))} />
        </>
      ),
    },
  ],
});
