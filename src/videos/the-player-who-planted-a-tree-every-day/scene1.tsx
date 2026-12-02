import {
  FineToken,
  Finn,
  LeafPile,
  PLACE,
  Player,
  SAPLING,
  Sapling,
  ServerChatBox,
  Sign,
  actor,
  cam,
  ease,
  moveBetween,
  on,
  ramp,
  signSubject,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const faceBox = { key: "finn", center: [0, 1.25, 0] as [number, number, number], size: [0.55, 0.65, 0.50] as [number, number, number] };
const chatSubject = { key: "chat", center: [0, 0, 0] as [number, number, number], size: [2.4, 0.85, 0.14] as [number, number, number] };
const tokenSubject = { key: "fine", center: [0, 0, 0] as [number, number, number], size: [0.46, 0.32, 0.46] as [number, number, number] };

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Fined At Spawn",
  shots: [
    {
      cue: "1.hook",
      subjects: [faceBox, SAPLING],
      ...cam.push({
        on: on(PLACE.spawn, -0.05, 0.9, 0.4),
        dist: 4.8,
        to: 4.1,
        yaw: -12,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Frame-0 hook: close on Finn pressing a bright green sapling into the grey spawn stone while a Mod fine-token pops.",
      stage: (t) => (
        <>
          <Finn key="finn" position={on(PLACE.spawn, -0.35, 0, 0.25)} rotationY={0.45} animation="reach" face="smile" time={t} />
          <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.22, 0, 0.6)} growth={ease(ramp(t, 0.15, wordAt("1.hook", "tree") + 0.2))} />
        </>
      ),
    },
    {
      cue: "1.hook",
      cut: 1.5,
      subjects: [faceBox, tokenSubject],
      ...cam.push({
        on: on(PLACE.spawn, 0.0, 1.25, 0.4),
        dist: 4.4,
        to: 3.7,
        yaw: 14,
        pitch: 8,
        fov: 45,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Cut 2: emerald fine token drops right beside Finn at spawn.",
      stage: (t) => (
        <>
          <Finn key="finn" position={on(PLACE.spawn, -0.28, 0, 0.3)} rotationY={0.3} animation="shrug" face="neutral" time={t} />
          <FineToken key="fine" subjectKey="fine" position={on(PLACE.spawn, 0.28, 1.25 - ease(ramp(t, 0, 0.5)) * 0.45, 0.55)} />
        </>
      ),
    },
    {
      cue: "1.spawn",
      subjects: [actor("finn"), signSubject(1.6, 0.85)],
      ...cam.push({
        on: on(PLACE.spawn, 0.0, 1.05, 0.25),
        onTo: on(PLACE.spawn, -0.05, 1.05, 0.65),
        dist: 6.2,
        to: 5.5,
        yaw: 16,
        pitch: 9,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Finn walks past the SERVER SPAWN sign across the grey stone square.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, -0.55, 0, -0.4), on(PLACE.spawn, -0.35, 0, 0.8), t, 0, 1.8);
        return (
          <>
            <Finn key="finn" position={w.position} rotationY={w.rotationY} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="neutral" time={t} />
            <Sign key="sign" position={on(PLACE.spawn, 0.15, 1.35, -0.55)} width={1.6} height={0.85} title="SERVER SPAWN" subtitle="PUBLIC SQUARE" bg="#b7bdba" fg="#29323a" accent="#58745a" />
          </>
        );
      },
    },
    {
      cue: "1.gone",
      subjects: [{ key: "leaves", center: [0, 0.1, 0], size: [0.7, 0.25, 0.7] }],
      ...cam.push({
        on: on(PLACE.spawn, 0.1, 0.22, 0.55),
        dist: 3.4,
        to: 2.7,
        yaw: -22,
        pitch: 24,
        fov: 44,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-night",
      note: "Night falls; only broken leaf litter remains where the sapling stood.",
      stage: (t) => (
        <group key="leaves" position={on(PLACE.spawn, 0.1, 0.02 + Math.sin(t * 3) * 0.015, 0.55)} rotation-y={t * 0.12}>
          <LeafPile position={[0, 0, 0]} />
        </group>
      ),
    },
    {
      cue: "1.again",
      subjects: [faceBox, SAPLING],
      ...cam.push({
        on: on(PLACE.spawn, -0.05, 0.9, 0.5),
        dist: 4.6,
        to: 3.9,
        yaw: 24,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-golden",
      note: "Morning light returns; Finn walks up and plants another sapling.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, -0.75, 0, 0.15), on(PLACE.spawn, -0.35, 0, 0.45), t, 0, 0.95);
        return (
          <>
            <Finn key="finn" position={w.position} rotationY={w.moving ? w.rotationY : 0.55} animation={w.moving ? "walk" : "reach"} animDistance={w.animDistance} face="smile" time={t} />
            <Sapling key="sapling" subjectKey="sapling" position={on(PLACE.spawn, 0.22, 0, 0.72)} growth={0.35 + 0.65 * ease(ramp(t, 0.15, 1.0))} />
          </>
        );
      },
    },
    {
      cue: "1.chat",
      subjects: [chatSubject, faceBox],
      ...cam.push({
        on: on(PLACE.spawn, 0, 1.6, 0.35),
        dist: 5.8,
        to: 5.1,
        yaw: -8,
        pitch: 4,
        fov: 48,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Live server chat mocks Finn for spamming spawn.",
      stage: (t) => (
        <>
          <ServerChatBox
            key="chat"
            lines={[{ sender: "Milo", text: "finn stop spamming spawn lol" }, { sender: "Mod_Kai", text: "fined 1 emerald" }]}
            typing={ramp(t, 0.05, 1.0)}
            position={on(PLACE.spawn, 0, 1.95, 0.3)}
            scale={0.75}
          />
          <Finn key="finn" position={on(PLACE.spawn, -0.25, 0, 0.75)} rotationY={0.1} animation="shrug" face="neutral" time={t} />
        </>
      ),
    },
    {
      cue: "1.fine",
      subjects: [faceBox, tokenSubject],
      ...cam.push({
        on: on(PLACE.spawn, 0.0, 1.2, 0.45),
        dist: 4.6,
        to: 3.9,
        yaw: -14,
        pitch: 8,
        fov: 45,
        ease: "inOutSine",
      }),
      zone: "spawn",
      look: "overworld-day",
      note: "Finn quietly hands over the emerald fine token to the Mod without arguing.",
      stage: (t) => {
        const give = ease(ramp(t, 0.1, 0.85));
        return (
          <>
            <Finn key="finn" position={on(PLACE.spawn, -0.35, 0, 0.4)} rotationY={0.9} animation="reach" face="neutral" time={t} />
            <FineToken key="fine" subjectKey="fine" position={on(PLACE.spawn, -0.1 + give * 0.45, 1.05, 0.45)} />
            <Player role="bully" position={on(PLACE.spawn, 0.55, 0, 0.4)} rotationY={-1.1} animation="idle" face="smug" time={t} />
          </>
        );
      },
    },
  ],
});
