import {
  BOOK,
  Finn,
  OpenBookPage,
  PLACE,
  Player,
  SAPLING,
  Sapling,
  ServerChatBox,
  ServerCrowd,
  actor,
  cam,
  ease,
  moveBetween,
  on,
  ramp,
  seatedActor,
  storyScene,
  timing,
} from "./kit";

const ownerFace = { key: "owner", center: [0, 1.25, 0] as [number, number, number], size: [0.55, 0.65, 0.50] as [number, number, number] };
const chatSubject = { key: "chat", center: [0, 0, 0] as [number, number, number], size: [2.4, 0.85, 0.14] as [number, number, number] };

export const scene4 = storyScene(timing, {
  id: "scene4",
  title: "The Server Rallies",
  shots: [
    {
      cue: "4.post",
      subjects: [seatedActor("narrator"), BOOK],
      ...cam.push({
        on: on(PLACE.irl, 0.2, 1.35, -1.2),
        dist: 5.6,
        to: 4.9,
        yaw: 140,
        pitch: 7,
        fov: 48,
        ease: "inOutSine",
      }),
      zone: "irl",
      look: "overworld-night",
      note: "Front-side IRL desk cutaway: narrator posts Finn's book into server chat.",
      stage: (t) => (
        <>
          <Player key="narrator" role="narrator" position={on(PLACE.irl, 0, 0, -0.38)} rotationY={Math.PI} animation="press" face="worried" time={t} />
          <OpenBookPage key="book" position={on(PLACE.irl, 0.45, 1.35, -1.25)} scale={0.55} header="412 TREES" lines={["One sapling", "every morning."]} progress={ramp(t, 0.05, 0.9)} />
        </>
      ),
    },
    {
      cue: "4.owner",
      subjects: [ownerFace],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.25, 0.6),
        dist: 3.8,
        to: 3.1,
        yaw: -16,
        pitch: 6,
        fov: 42,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Server Owner spawns into the plaza with a golden crown and surprised face.",
      stage: (t) => (
        <Player key="owner" role="owner" crown badge="!" nameTag="Owner" position={on(PLACE.spawn, 0, 0, 0.6)} rotationY={0.15} animation="talk" face="wow" time={t} />
      ),
    },
    {
      cue: "4.sorry",
      subjects: [chatSubject, ownerFace],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.55, 0.4),
        dist: 5.6,
        to: 4.9,
        yaw: 10,
        pitch: 4,
        fov: 48,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Owner's chat message pops cleanly above the square.",
      stage: (t) => (
        <>
          <ServerChatBox key="chat" lines={[{ sender: "Owner", text: "We are fixing this." }]} typing={ramp(t, 0.05, 0.8)} position={on(PLACE.spawn, 0, 1.9, 0.4)} scale={0.78} />
          <Player key="owner" role="owner" crown nameTag="Owner" position={on(PLACE.spawn, 0, 0, 0.6)} rotationY={0} animation="talk" face="worried" time={t} />
        </>
      ),
    },
    {
      cue: "4.ping",
      subjects: [ownerFace, SAPLING],
      ...cam.push({
        on: on(PLACE.spawn, 0, 0.95, 0.45),
        dist: 4.8,
        to: 4.1,
        yaw: 18,
        pitch: 8,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Owner waves players in as saplings drop onto the stone tiles.",
      stage: (t) => (
        <>
          <Player key="owner" role="owner" crown nameTag="Owner" position={on(PLACE.spawn, -0.3, 0, 0.35)} rotationY={0.3} animation="wave" face="happy" time={t} />
          <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.3, 0, 0.65)} growth={ease(ramp(t, 0.1, 0.85))} />
        </>
      ),
    },
    {
      cue: "4.rally",
      subjects: [actor("owner"), actor("friend")],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.15, -0.8),
        onTo: on(PLACE.spawn, 0, 1.15, 0.8),
        dist: 5.8,
        to: 5.1,
        yaw: -10,
        pitch: 9,
        fov: 46,
        ease: "linear",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Owner and server players sprint toward the camera across spawn carrying saplings.",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.spawn, -0.35, 0, -1.0), on(PLACE.spawn, -0.35, 0, 0.8), t, 0, 2.5);
        const w2 = moveBetween(on(PLACE.spawn, 0.35, 0, -1.2), on(PLACE.spawn, 0.35, 0, 0.6), t, 0, 2.5);
        return (
          <>
            <Player key="owner" role="owner" crown position={w1.position} rotationY={w1.rotationY} animation={w1.moving ? "run" : "idle"} animDistance={w1.animDistance} face="happy" time={t} />
            <Player key="friend" role="friend" position={w2.position} rotationY={w2.rotationY} animation={w2.moving ? "run" : "idle"} animDistance={w2.animDistance} face="grin" time={t} />
            <ServerCrowd
              members={[
                { role: "narrator", position: on(PLACE.spawn, -1.3, 0, -0.8), rotationY: 0.2, animation: "run", animDistance: t * 2.5 },
                { role: "bully", position: on(PLACE.spawn, 1.3, 0, -0.9), rotationY: -0.2, animation: "run", animDistance: t * 2.5 },
              ]}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.grow",
      subjects: [actor("finn"), SAPLING],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.0, 0.4),
        dist: 5.0,
        to: 4.3,
        yaw: 22,
        pitch: 12,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Finn stands amazed as saplings fill the stone square all around him.",
      stage: (t) => (
        <>
          <Finn key="finn" position={on(PLACE.spawn, -0.35, 0, 0.3)} rotationY={0.35} animation="talk" face="wow" time={t} />
          <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.3, 0, 0.6)} growth={ease(ramp(t, 0.05, 0.9))} />
          <Sapling position={on(PLACE.spawn, -0.95, 0, -0.2)} growth={0.9} />
          <Sapling position={on(PLACE.spawn, 0.95, 0, -0.2)} growth={0.9} />
        </>
      ),
    },
  ],
});
