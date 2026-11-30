import type React from "react";
import {
  AnvilProp,
  ChestGridUI,
  FloatingHeart,
  FoxPet,
  Glow,
  IronGolem,
  NameTagProp,
  OpeningChest,
  Owen,
  PLACE,
  Poppy,
  Puffs,
  Rico,
  ServerPlayer,
  SheepPet,
  Sign,
  SubscribeSign,
  WolfPet,
  cam,
  ease,
  moveBetween,
  on,
  pop,
  ramp,
  storyScene,
  subPet,
  subPlayer,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Scene 3 (13 shots): Gold Alert Rally + 20-Player Pine Search + Cherry Sanctuary Build + Emotional Reunion & Subscribe!
 * Cues: 5.ping .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Nobody Despawns Here",
  shots: [
    {
      cue: "5.ping",
      ...cam.sweep({ on: on(PLACE.spawn, 0, 1.25, 0.8), dist: 7.4, distTo: 6.2, fromYaw: -24, toYaw: 20, pitch: 10, fov: 46 }),
      zone: "spawn",
      look: "overworld-day",
      hud: {
        banner: { text: "SERVER ALERT: FIND OWEN'S PETS!", color: "#ffd84d" },
        chat: [{ sender: "OWNER", text: "EVERYBODY LOG ON NOW!", color: "#ffd84d" }],
      },
      subjects: [subPlayer("owner")],
      note: "The crowned Server Owner raises a glowing hand in Spawn sending a bright golden alert across the whole server!",
      stage: (t) => (
        <>
          <group key="owner" position={on(PLACE.spawn, 0, 0, 0.8)} rotation={[0, Math.sin(t * 3) * 0.12, 0]}>
            <ServerPlayer role="owner" crown nameTag="Owner" animation="reachUp" face="brave" time={t} />
          </group>
          <Glow position={on(PLACE.spawn, 0, 2.2, 0.8)} size={2.6 * pop(t, 0.15)} color="#ffdf6b" opacity={0.45} />
        </>
      ),
    },
    {
      cue: "5.rally",
      ...cam.sweep({ on: on(PLACE.spawn, 0, 1.1, 1.0), dist: 11.4, distTo: 9.8, fromYaw: 32, toYaw: -18, pitch: 14, fov: 50 }),
      zone: "spawn",
      look: "overworld-day",
      hud: { counter: { from: 1, to: 20, suffix: " PLAYERS ONLINE", color: "#52e88a", startAt: 0.1, dur: 1.3 } },
      subjects: [subPlayer("p1"), subPlayer("p2"), subPlayer("p3")],
      note: "Within two minutes, twenty SMP players pop into Spawn square cheering and sprinting forward!",
      stage: (t) => {
        const r1 = moveBetween(on(PLACE.spawn, -1.25, 0, 2.5), on(PLACE.spawn, -1.1, 0, 0.6), t, 0.1, 1.4);
        const r2 = moveBetween(on(PLACE.spawn, 0.0, 0, 2.9), on(PLACE.spawn, 0.0, 0, 0.8), t, 0.15, 1.45);
        const r3 = moveBetween(on(PLACE.spawn, 1.25, 0, 2.5), on(PLACE.spawn, 1.1, 0, 0.6), t, 0.2, 1.5);
        return (
          <>
            <group key="p1" position={r1.position} rotation={[0, r1.rotationY, 0]}>
              <ServerPlayer role="friendA" animation={r1.moving ? "run" : "jump"} animDistance={r1.animDistance} face="brave" time={t} />
            </group>
            <group key="p2" position={r2.position} rotation={[0, r2.rotationY, 0]}>
              <ServerPlayer role="owner" crown animation={r2.moving ? "run" : "wave"} animDistance={r2.animDistance} face="brave" time={t} />
            </group>
            <group key="p3" position={r3.position} rotation={[0, r3.rotationY, 0]}>
              <ServerPlayer role="friendB" animation={r3.moving ? "run" : "jump"} animDistance={r3.animDistance} face="brave" time={t} />
            </group>
            <ServerPlayer role="friendC" position={on(PLACE.spawn, -2.5, 0, -0.5)} rotationY={0.3} animation="jump" face="grin" time={t} />
            <ServerPlayer role="friendA" position={on(PLACE.spawn, 2.5, 0, -0.5)} rotationY={-0.3} animation="wave" face="grin" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.search",
      ...cam.sweep({ on: on(PLACE.pines, 0, 1.1, 0.8), dist: 12.6, distTo: 11.2, fromYaw: -16, toYaw: 14, pitch: 14, fov: 50 }),
      zone: "pines",
      look: "lantern-night",
      subjects: [subPlayer("s1"), subPlayer("s2"), subPlayer("s3")],
      note: "Players sprint through the dark spruce pines holding warm glowing torches, calling out every pet's name!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.pines, -1.25, 0, 2.4), on(PLACE.pines, -1.1, 0, -1.2), t, 0, 1.8);
        const w2 = moveBetween(on(PLACE.pines, 0.0, 0, 2.8), on(PLACE.pines, 0.0, 0, -0.8), t, 0, 1.8);
        const w3 = moveBetween(on(PLACE.pines, 1.25, 0, 2.4), on(PLACE.pines, 1.1, 0, -1.2), t, 0, 1.8);
        return (
          <>
            <group key="s1" position={w1.position} rotation={[0, w1.rotationY, 0]}>
              <ServerPlayer role="friendA" torch animation={w1.moving ? "run" : "lookAround"} animDistance={w1.animDistance} face="brave" time={t} />
            </group>
            <group key="s2" position={w2.position} rotation={[0, w2.rotationY, 0]}>
              <ServerPlayer role="owner" crown torch animation={w2.moving ? "run" : "wave"} animDistance={w2.animDistance} face="brave" time={t} />
            </group>
            <group key="s3" position={w3.position} rotation={[0, w3.rotationY, 0]}>
              <ServerPlayer role="friendB" torch animation={w3.moving ? "run" : "lookAround"} animDistance={w3.animDistance} face="brave" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.found",
      ...cam.sweep({ on: on(PLACE.pines, 0, 0.85, 0), dist: 9.8, distTo: 8.4, fromYaw: 28, toYaw: -16, pitch: 14, fov: 48 }),
      zone: "pines",
      look: "overworld-golden",
      hud: { banner: { text: "ZERO PETS DESPAWNED!", color: "#52e88a" } },
      subjects: [subPet("wolf"), subPet("sheep"), subPet("fox")],
      note: "Miracle! Because every pet wore Owen's name tag, Grandpa, Cloud, and Rusty bound safely into the lantern glow!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.pines, 0, 0, -1.2), on(PLACE.pines, 0, 0, 0.6), t, 0, 1.4);
        return (
          <>
            <group key="wolf" position={w.position} rotation={[0, 0, 0]}>
              <WolfPet nameTag="Grandpa" running={w.moving} time={t} />
            </group>
            <group key="sheep" position={on(PLACE.pines, -1.25, 0, 0.2)}>
              <SheepPet rotationY={0.4} nameTag="Cloud" time={t} />
            </group>
            <group key="fox" position={on(PLACE.pines, 1.25, 0, 0.2)}>
              <FoxPet rotationY={-0.4} nameTag="Rusty" time={t} />
            </group>
            <Glow position={on(PLACE.pines, 0, 1.2, 0)} size={3.2} color="#ffe08a" opacity={0.35} />
          </>
        );
      },
    },
    {
      cue: "5.build",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.3, 0.6), dist: 11.8, distTo: 10.2, fromYaw: -32, toYaw: 20, pitch: 16, fov: 50 }),
      zone: "sanctuary",
      look: "overworld-day",
      hud: { clock: "BUILDING SANCTUARY" },
      subjects: [subPlayer("b1"), subPlayer("b2"), subPlayer("b3")],
      note: "All day, twenty SMP builders hustle under blooming pink cherry trees erecting Owen's Cherry Sanctuary!",
      stage: (t) => {
        const m1 = moveBetween(on(PLACE.sanctuary, -1.35, 0, 1.8), on(PLACE.sanctuary, -1.15, 0, -0.4), t, 0, 1.6);
        const m2 = moveBetween(on(PLACE.sanctuary, 1.35, 0, 1.8), on(PLACE.sanctuary, 1.15, 0, -0.4), t, 0, 1.6);
        return (
          <>
            <group key="b1" position={m1.position} rotation={[0, m1.rotationY, 0]}>
              <ServerPlayer role="friendA" animation={m1.moving ? "run" : "reach"} animDistance={m1.animDistance} face="grin" time={t} />
            </group>
            <group key="b2" position={on(PLACE.sanctuary, 0, 0, 0.5)} rotation={[0, 0, 0]}>
              <ServerPlayer role="owner" crown animation="wave" face="grin" time={t} />
            </group>
            <group key="b3" position={m2.position} rotation={[0, m2.rotationY, 0]}>
              <ServerPlayer role="friendB" animation={m2.moving ? "run" : "reach"} animDistance={m2.animDistance} face="grin" time={t} />
            </group>
            <Puffs position={on(PLACE.sanctuary, 0, 1.5, -1.2)} color="#ffc4db" count={10} size={0.28} />
          </>
        );
      },
    },
    {
      cue: "5.golem",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.4, -1.6), dist: 12.6, distTo: 11.0, fromYaw: 16, toYaw: -14, pitch: 10, fov: 50 }),
      zone: "sanctuary",
      look: "overworld-day",
      subjects: [subProp("golem-l", [0, 1.35, 0], [1.4, 2.7, 1.0]), subProp("golem-r", [0, 1.35, 0], [1.4, 2.7, 1.0])],
      note: "Two towering friendly Iron Golems stand guard by the Cherry Sanctuary gate holding out bright red poppies!",
      stage: (t) => (
        <>
          <group key="golem-l" position={on(PLACE.sanctuary, -1.35, 0, -1.7)} rotation={[0, 0.35 + Math.sin(t * 2) * 0.08, 0]}>
            <IronGolem position={[0, 0, 0]} />
            <Poppy position={[0.68, 1.35, 0.65]} />
          </group>
          <group key="golem-r" position={on(PLACE.sanctuary, 1.35, 0, -1.7)} rotation={[0, -0.35 - Math.sin(t * 2) * 0.08, 0]}>
            <IronGolem position={[0, 0, 0]} />
            <Poppy position={[-0.68, 1.35, 0.65]} />
          </group>
        </>
      ),
    },
    {
      cue: "5.chest2",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.3, 0.4), dist: 6.4, distTo: 5.4, fromYaw: -20, toYaw: 18, pitch: 10, fov: 46 }),
      zone: "sanctuary",
      look: "overworld-day",
      subjects: [subProp("tag-chest", [0, 0.5, 0], [1.1, 1.0, 1.0]), subProp("tag-ui", [0, 0, 0], [1.9, 1.3, 0.2])],
      note: "Inside the sanctuary, an opening chest reveals a 27-slot Minecraft Chest UI overflowing with fresh Name Tags!",
      stage: (t) => {
        const open = ease(ramp(t, 0.05, 0.6));
        const fill = Math.round(6 + ease(ramp(t, 0.15, 1.4)) * 21);
        return (
          <>
            <group key="tag-chest" position={on(PLACE.sanctuary, 0, 0, 0.5)}>
              <OpeningChest open={open} />
            </group>
            <group key="tag-ui" position={on(PLACE.sanctuary, 0, 1.95, 0.4)}>
              <ChestGridUI title="Fresh Name Tags" filled={fill} itemColor="#e8d29b" position={[0, 0, 0]} scale={0.9} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.sign",
      ...cam.sweep({ on: on(PLACE.sanctuary, -0.1, 1.25, -1.0), dist: 10.2, distTo: 9.0, fromYaw: 14, toYaw: -12, pitch: 8, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { banner: { text: "NOBODY DESPAWNS HERE", color: "#ffd84d" } },
      subjects: [subPlayer("owner"), subProp("sanc-sign", [0, 1.1, 0], [1.3, 1.5, 0.3])],
      note: "The Owner hangs a crisp oak sign at the sanctuary entrance: 'Nobody Despawns Here'.",
      stage: (t) => {
        const s = 0.55 + 0.45 * pop(t, wordAt("5.sign", "sign"));
        return (
          <>
            <group key="owner" position={on(PLACE.sanctuary, -0.95, 0, -0.85)} rotation={[0, 0.5, 0]}>
              <ServerPlayer role="owner" crown animation="point" face="smile" time={t} />
            </group>
            <group key="sanc-sign" position={on(PLACE.sanctuary, 0.75, 0, -1.05)} scale={s}>
              <Sign title="NOBODY" lines={["DESPAWNS", "HERE"]} />
            </group>
          </>
        );
      },
    },
    {
      cue: "6.join",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.15, 3.0), dist: 8.6, distTo: 7.4, fromYaw: -28, toYaw: 16, pitch: 10, fov: 46 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { chat: [{ sender: "Server", text: "Owen joined the game", color: "#52e88a" }] },
      subjects: [subPlayer("owen")],
      note: "Golden evening light: Owen rejoins the server, stopping in disbelief at the glowing pink sanctuary!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.sanctuary, 0, 0, 4.4), on(PLACE.sanctuary, 0, 0, 2.8), t, 0.1, 1.4);
        return (
          <group key="owen" position={w.position} rotation={[0, Math.PI, 0]}>
            <Owen nameTag="Owen" animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="wow" time={t} />
          </group>
        );
      },
    },
    {
      cue: "6.run",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 0.9, 1.4), dist: 9.2, distTo: 7.8, fromYaw: 34, toYaw: -16, pitch: 12, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subPlayer("owen"), subPet("wolf")],
      note: "Pure joy: Grandpa the yellow-collared wolf sprints straight through bright red poppies right into Owen's arms!",
      stage: (t) => {
        const run = moveBetween(on(PLACE.sanctuary, 0, 0, -1.2), on(PLACE.sanctuary, 0, 0, 1.7), t, 0, 1.45);
        return (
          <>
            <group key="owen" position={on(PLACE.sanctuary, 0, 0, 2.8)} rotation={[0, Math.PI, 0]}>
              <Owen animation="wave" face="laugh" time={t} />
            </group>
            <group key="wolf" position={run.position} rotation={[0, 0, 0]}>
              <WolfPet nameTag="Grandpa" running={run.moving} time={t} />
            </group>
            <SheepPet position={on(PLACE.sanctuary, -1.8, 0, 0.4)} rotationY={0.4} nameTag="Cloud" time={t} />
            <FoxPet position={on(PLACE.sanctuary, 1.8, 0, 0.4)} rotationY={-0.4} nameTag="Rusty" time={t} />
          </>
        );
      },
    },
    {
      cue: "6.hearts",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.05, 2.0), dist: 7.6, distTo: 6.4, fromYaw: -22, toYaw: 22, pitch: 10, fov: 46 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subPlayer("owen"), subPet("wolf")],
      note: "Owen stands smiling quietly beside Grandpa as warm crimson Minecraft hearts float upward across the cherry petals!",
      stage: (t) => (
        <>
          <group key="owen" position={on(PLACE.sanctuary, -0.55, 0, 2.0)} rotation={[0, 0.45 + Math.sin(t * 2) * 0.14, 0]}>
            <Owen animation="wave" face="smile" time={t} />
          </group>
          <group key="wolf" position={on(PLACE.sanctuary, 0.65, Math.abs(Math.sin(t * 5)) * 0.14, 2.15)}>
            <WolfPet rotationY={-0.45} nameTag="Grandpa" time={t} />
          </group>
          {[
            [-0.9, 1.5, 2.0],
            [0.0, 1.9, 1.9],
            [0.9, 1.4, 2.1],
            [-0.4, 2.2, 2.1],
            [0.45, 2.1, 2.0],
          ].map(([hx, hy, hz], i) => (
            <FloatingHeart key={`fh_${i}`} position={on(PLACE.sanctuary, hx, hy + ((t * 0.65 + i * 0.3) % 1.1), hz)} />
          ))}
        </>
      ),
    },
    {
      cue: "6.sorry",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.0, 1.8), dist: 8.6, distTo: 7.4, fromYaw: 26, toYaw: -16, pitch: 10, fov: 46 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { chat: [{ sender: "Rico", text: "sorry Owen. really.", color: "#a8f0c0" }] },
      subjects: [subPlayer("rico"), subPlayer("owen"), subProp("anvil", [0, 0.4, 0], [0.9, 0.8, 0.6])],
      note: "Even bully Rico bows his head, dropping a gleaming iron anvil & fresh name tag at Owen's feet typing 'sorry Owen'.",
      stage: (t) => {
        const dropAt = wordAt("6.sorry", "dropped");
        const drop = ease(ramp(t, dropAt - 0.1, dropAt + 0.25));
        return (
          <>
            <group key="rico" position={on(PLACE.sanctuary, 1.05, 0, 1.7)} rotation={[0, -0.8, 0]}>
              <Rico nameTag="Rico" animation="cower" face="uneasy" time={t} />
            </group>
            <group key="owen" position={on(PLACE.sanctuary, -1.05, 0, 1.7)} rotation={[0, 0.8, 0]}>
              <Owen animation="wave" face="smile" time={t} />
            </group>
            <group key="anvil" position={on(PLACE.sanctuary, 0, (1 - drop) * 1.1, 1.9)}>
              <AnvilProp />
              <NameTagProp position={[0, 0.88, 0]} rotation={[0, t * 2, 0]} />
            </group>
          </>
        );
      },
    },
    {
      cue: "6.cta",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.1, 2.2), dist: 8.2, distTo: 7.0, fromYaw: -14, toYaw: 14, pitch: 8, fov: 46 }),
      zone: "sanctuary",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subPlayer("owen"), subPet("wolf")],
      note: "Heartwarming finale CTA: Owen and Grandpa wave happily in the sunlit Cherry Sanctuary beside the Subscribe Sign!",
      stage: (t) => (
        <>
          <group key="owen" position={on(PLACE.sanctuary, -0.65, 0, 2.2)} rotation={[0, 0.25 + Math.sin(t * 2.5) * 0.14, 0]}>
            <Owen animation="wave" face="laugh" time={t} />
          </group>
          <group key="wolf" position={on(PLACE.sanctuary, 0.65, Math.abs(Math.sin(t * 5.2)) * 0.16, 2.35)}>
            <WolfPet rotationY={-0.25} nameTag="Grandpa" time={t} />
          </group>
          <SubscribeSign position={on(PLACE.sanctuary, 0, 0, 0.6)} />
        </>
      ),
    },
  ],
});
