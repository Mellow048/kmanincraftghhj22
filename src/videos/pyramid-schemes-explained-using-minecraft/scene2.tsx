import type React from "react";
import {
  Arrow,
  Bread,
  Chest,
  DiamondSwordProp,
  EliteLead,
  EmeraldFountain,
  EmeraldGem,
  Felint,
  Glow,
  GoldPyramid,
  Official,
  PLACE,
  VoxelEarth,
  cam,
  ease,
  moveBetween,
  on,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Scene 2 (13 shots): Aerial Exponential Math Breakdown (1 -> 5 -> 25 -> 125 -> 15,625 -> 6B!) + Zero Real Value Secret!
 * Cues: 2.level1 .. 3.up
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Why The Math Always Breaks",
  shots: [
    {
      cue: "2.level1",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.2, 0), dist: 11.4, distTo: 10.0, fromYaw: -20, toYaw: 18, pitch: 26, fov: 50 }),
      zone: "overhead",
      look: "overworld-day",
      hud: { banner: { text: "LOOK FROM ABOVE", color: "#ffd84d" } },
      subjects: [subProp("math-pyr", [0, 1.0, 0], [2.7, 2.0, 2.7]), subActor("sterling", false)],
      note: "Crisp high crane over the Quartz Math Arena revealing the rising Gold Pyramid geometry!",
      stage: (t) => {
        const rise = ease(ramp(t, 0, 0.9));
        return (
          <>
            <group key="math-pyr" position={on(PLACE.overhead, 0, (rise - 1) * 0.35, 0)} rotation={[0, Math.sin(t * 1.6) * 0.16, 0]}>
              <GoldPyramid tiers={4} collapse={0} />
            </group>
            <group key="sterling" position={on(PLACE.overhead, 0, 2.0 + Math.abs(Math.sin(t * 5)) * 0.18, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" animation="wave" face="grin" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.five",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.4, 0), dist: 10.6, distTo: 9.4, fromYaw: 22, toYaw: -16, pitch: 24, fov: 48 }),
      zone: "overhead",
      look: "overworld-day",
      hud: { counter: { from: 1, to: 5, prefix: "LEVEL 2: ", suffix: " RECRUITS", color: "#ffd84d", startAt: 0.35, dur: 0.85 } },
      subjects: [subProp("math-pyr", [0, 1.5, 0], [1.6, 1.1, 1.6]), subActor("sterling", false)],
      note: "Level 1 is Sterling on top; Level 2 lights up needing 5 recruits!",
      stage: (t) => {
        const lv2 = t >= wordAt("2.five", "five") - 0.15;
        return (
          <>
            <group key="math-pyr" position={on(PLACE.overhead, 0, 0, 0)} rotation={[0, t * 0.45, 0]}>
              <GoldPyramid tiers={lv2 ? 2 : 1} />
            </group>
            <group key="sterling" position={on(PLACE.overhead, 0, 2.0 + Math.abs(Math.sin(t * 5)) * 0.14, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" animation="point" face="grin" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.twenty5",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.25, 0), dist: 11.4, distTo: 10.2, fromYaw: -20, toYaw: 18, pitch: 24, fov: 50 }),
      zone: "overhead",
      look: "overworld-day",
      hud: { counter: { from: 5, to: 25, prefix: "LEVEL 3: ", suffix: " RECRUITS", color: "#ffd84d", startAt: 0.1, dur: 1.0 } },
      subjects: [subProp("math-pyr", [0, 1.2, 0], [2.2, 1.6, 2.2]), subActor("sterling", false)],
      note: "Level 3 snaps into place below — already needing 25 paying players!",
      stage: (t) => (
        <>
          <group key="math-pyr" position={on(PLACE.overhead, 0, 0, 0)} rotation={[0, -t * 0.45, 0]}>
            <GoldPyramid tiers={3} />
          </group>
          <group key="sterling" position={on(PLACE.overhead, 0, 2.0 + Math.abs(Math.sin(t * 6)) * 0.2, 0)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="jump" face="laugh" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "2.hundred",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.2, 0), dist: 11.8, distTo: 10.6, fromYaw: 22, toYaw: -18, pitch: 26, fov: 50 }),
      zone: "overhead",
      look: "overworld-day",
      hud: { counter: { from: 25, to: 125, prefix: "LEVEL 4: ", suffix: " BUYERS", color: "#ff9f43", startAt: 0.1, dur: 1.1 } },
      subjects: [subProp("math-pyr", [0, 1.0, 0], [2.7, 2.0, 2.7]), subActor("sterling", false)],
      note: "Level 4 explodes wider — needing 125 brand-new buyers just to pay the row above!",
      stage: (t) => (
        <>
          <group key="math-pyr" position={on(PLACE.overhead, 0, 0, 0)} rotation={[0, t * 0.45, 0]}>
            <GoldPyramid tiers={4} />
          </group>
          <group key="sterling" position={on(PLACE.overhead, 0, 2.0 + Math.abs(Math.sin(t * 5)) * 0.16, 0)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="wave" face="grin" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "2.six",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.25, 0.2), dist: 12.6, distTo: 11.2, fromYaw: -22, toYaw: 18, pitch: 26, fov: 52 }),
      zone: "overhead",
      look: "overworld-golden",
      hud: { counter: { from: 125, to: 15625, prefix: "LEVEL 6: ", suffix: " RECRUITS!", color: "#ff5548", startAt: 0.1, dur: 1.3 } },
      subjects: [subProp("math-pyr", [0, 1.0, 0], [2.8, 2.1, 2.8]), subActor("felint")],
      note: "Golden warning glow: Level 6 demands 15,625 players as the giant pyramid towers over tiny Felint!",
      stage: (t) => (
        <>
          <group key="math-pyr" position={on(PLACE.overhead, 0, 0, -0.6)} rotation={[0, -t * 0.5, 0]}>
            <GoldPyramid tiers={4} scale={1.04} />
          </group>
          <group key="felint" position={on(PLACE.overhead, 0, 0, 2.6)} rotation={[0, Math.PI, 0]}>
            <Felint animation="panic" face="wow" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "2.server",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.2, 0.8), dist: 10.6, distTo: 9.2, fromYaw: 24, toYaw: -20, pitch: 12, fov: 48 }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "SERVER LIMIT EXCEEDED!", color: "#ff4b3e" } },
      subjects: [subActor("felint"), subActor("o1"), subActor("o2")],
      note: "Back in Spawn Plaza: Felint and villagers stare around realizing there aren't even that many players on the server!",
      stage: (t) => (
        <>
          <group key="felint" position={on(PLACE.plaza, 0, 0, 0.9)} rotation={[0, Math.sin(t * 4) * 0.35, 0]}>
            <Felint animation="panic" face="wow" time={t} />
          </group>
          <group key="o1" position={on(PLACE.plaza, -1.25, 0, 0.5)} rotation={[0, 0.4, 0]}>
            <Official animation="lookAround" face="uneasy" time={t} />
          </group>
          <group key="o2" position={on(PLACE.plaza, 1.25, 0, 0.5)} rotation={[0, -0.4, 0]}>
            <Official animation="lookAround" face="fear" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "3.world",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.9, 0), dist: 8.6, distTo: 7.2, fromYaw: -22, toYaw: 20, pitch: 10, fov: 46 }),
      zone: "overhead",
      look: "overworld-golden",
      hud: { banner: { text: "IN REAL LIFE...", color: "#52d6ff" } },
      subjects: [subProp("earth", [0, 0, 0], [1.9, 1.9, 1.9])],
      note: "A glowing blocky Minecraft Planet Earth rises and spins cleanly over the emerald arena!",
      stage: (t) => {
        const rise = ease(ramp(t, 0, 1.1));
        return (
          <>
            <group key="earth" position={on(PLACE.overhead, 0, 1.45 + rise * 0.55, 0)} rotation={[0, t * 0.7, 0]}>
              <VoxelEarth time={t} scale={1.15} />
            </group>
            <Glow position={on(PLACE.overhead, 0, 1.9, 0)} size={3.2} color="#52b8ff" opacity={0.28} />
          </>
        );
      },
    },
    {
      cue: "3.planet",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.9, 0), dist: 8.2, distTo: 6.8, fromYaw: 26, toYaw: -18, pitch: 10, fov: 46 }),
      zone: "overhead",
      look: "overworld-golden",
      hud: { counter: { from: 15625, to: 6000000000, prefix: "LVL 14: ", color: "#ff4b3e", startAt: 0.1, dur: 1.4 } },
      subjects: [subProp("earth", [0, 0, 0], [1.9, 1.9, 1.9])],
      note: "LIVE COUNTER ROCKETS TO 6,000,000,000 as the spinning Voxel Earth glows red-hot!",
      stage: (t) => (
        <>
          <group key="earth" position={on(PLACE.overhead, 0, 1.9 + Math.sin(t * 5) * 0.14, 0)} rotation={[0, t * 1.1, 0]}>
            <VoxelEarth time={t * 1.8} scale={1.2} />
          </group>
          <Glow position={on(PLACE.overhead, 0, 1.9, 0)} size={3.6} color="#ff5c4d" opacity={0.34} />
        </>
      ),
    },
    {
      cue: "3.earth",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.7, 0), dist: 9.8, distTo: 8.4, fromYaw: -20, toYaw: 20, pitch: 12, fov: 48 }),
      zone: "overhead",
      look: "overworld-day",
      hud: { banner: { text: "ALMOST EVERY HUMAN ON EARTH!", color: "#ff5548" } },
      subjects: [subProp("earth", [0, 0, 0], [1.9, 1.9, 1.9]), subActor("felint")],
      note: "Felint backs up in total disbelief beside the spinning voxel planet Earth!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.overhead, -0.45, 0, 0.9), on(PLACE.overhead, -0.85, 0, 1.2), t, 0, 1.3);
        return (
          <>
            <group key="earth" position={on(PLACE.overhead, 0.45, 2.1 + Math.sin(t * 4) * 0.12, -0.5)} rotation={[0, t * 0.8, 0]}>
              <VoxelEarth time={t} scale={1.1} />
            </group>
            <group key="felint" position={w.position} rotation={[0, 0.65, 0]}>
              <Felint animation={w.moving ? "walk" : "panic"} animDistance={w.animDistance} face="wow" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.zero",
      ...cam.sweep({ on: on(PLACE.vault, 0, 1.0, -0.8), dist: 8.6, distTo: 7.2, fromYaw: 24, toYaw: -18, pitch: 12, fov: 46 }),
      zone: "vault",
      look: "lantern-night",
      hud: { banner: { text: "THE BIGGEST SECRET", color: "#ffd84d" } },
      subjects: [subActor("felint"), subProp("empty-chest", [0, 0.45, 0], [1.0, 0.9, 1.0])],
      note: "Inside the workshop: Felint lifts open a chest revealing pitch-black emptiness inside!",
      stage: (t) => {
        const open = ease(ramp(t, 0.1, wordAt("3.zero", "chests") + 0.3));
        return (
          <>
            <group key="felint" position={on(PLACE.vault, -0.95, 0, -0.5)} rotation={[0, 0.75, 0]}>
              <Felint animation="reach" face="uneasy" time={t} />
            </group>
            <group key="empty-chest" position={on(PLACE.vault, 0.55, 0, -1.1)}>
              <Chest open={open} gold={0} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.nothing",
      ...cam.sweep({ on: on(PLACE.vault, 0, 1.05, -0.8), dist: 9.0, distTo: 7.8, fromYaw: -22, toYaw: 18, pitch: 10, fov: 46 }),
      zone: "vault",
      look: "lantern-night",
      hud: { banner: { text: "0 SWORDS · 0 LOAVES", color: "#ff5548" } },
      subjects: [subProp("sword-ghost", [0, 0.3, 0], [0.6, 1.1, 0.3]), subProp("bread-ghost", [0, 0.2, 0], [0.7, 0.5, 0.5])],
      note: "A floating sword and loaf of bread shrink away to nothing — nobody forged a sword or baked a single loaf!",
      stage: (t) => {
        const shrink = 1 - ease(ramp(t, 0.25, 1.55)) * 0.65;
        return (
          <>
            <group key="sword-ghost" position={on(PLACE.vault, -0.9, 1.15, -0.8)} rotation={[0, t * 2.2, 0]} scale={shrink}>
              <DiamondSwordProp scale={1.25} />
            </group>
            <group key="bread-ghost" position={on(PLACE.vault, 0.9, 1.05, -0.8)} rotation={[0, -t * 2.2, 0]} scale={shrink * 1.4}>
              <Bread />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.move",
      ...cam.sweep({ on: on(PLACE.vault, 0, 1.05, -0.8), dist: 8.6, distTo: 7.4, fromYaw: 22, toYaw: -18, pitch: 10, fov: 46 }),
      zone: "vault",
      look: "lantern-night",
      hud: { banner: { text: "ZERO REAL VALUE CREATED", color: "#ff5548" } },
      subjects: [subActor("felint"), subProp("empty-chest", [0, 0.45, 0], [1.0, 0.9, 1.0])],
      note: "Felint shakes his head beside the hollow chests — zero real value was ever built inside Sterling's booth.",
      stage: (t) => (
        <>
          <group key="felint" position={on(PLACE.vault, -0.9, 0, -0.6)} rotation={[0, 0.6 + Math.sin(t * 4) * 0.16, 0]}>
            <Felint animation="lookAround" face="frown" time={t} />
          </group>
          <group key="empty-chest" position={on(PLACE.vault, 0.65, 0, -1.0)}>
            <Chest open={0.95} gold={0} />
          </group>
        </>
      ),
    },
    {
      cue: "3.up",
      ...cam.sweep({ on: on(PLACE.overhead, 0, 1.35, 0), dist: 11.4, distTo: 10.2, fromYaw: -18, toYaw: 18, pitch: 14, fov: 50 }),
      zone: "overhead",
      look: "overworld-day",
      hud: { banner: { text: "EMERALDS ONLY FLOW UP!", color: "#4ce87a" } },
      subjects: [subProp("math-pyr", [0, 1.0, 0], [2.7, 2.0, 2.7]), subActor("sterling", false)],
      note: "Green emeralds stream straight up the stepped pyramid right into Sterling's hands at the summit!",
      stage: (t) => (
        <>
          <group key="math-pyr" position={on(PLACE.overhead, 0, 0, 0)}>
            <GoldPyramid tiers={4} />
          </group>
          <group key="sterling" position={on(PLACE.overhead, 0, 2.0 + Math.abs(Math.sin(t * 6)) * 0.2, 0)} rotation={[0, Math.sin(t * 3) * 0.18, 0]}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="jump" face="laugh" time={t} />
          </group>
          <EmeraldFountain position={on(PLACE.overhead, 0, 2.6, 0)} t={t} count={18} spread={1.5} height={1.9} />
          <EmeraldGem position={on(PLACE.overhead, 0, 0.6 + ((t * 1.4) % 2.0), 1.8)} rotationY={t * 4} scale={1.3} />
          <Arrow position={on(PLACE.overhead, -1.5, 1.2, 1.6)} dir="up" length={1.6} color="#4ce87a" glow={0.35} />
          <Arrow position={on(PLACE.overhead, 1.5, 1.2, 1.6)} dir="up" length={1.6} color="#4ce87a" glow={0.35} />
        </>
      ),
    },
  ],
});
