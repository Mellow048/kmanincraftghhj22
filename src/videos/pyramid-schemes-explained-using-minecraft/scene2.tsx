import type React from "react";
import {
  Arrow,
  BarChart,
  BreadLoafProp,
  CitizenLead,
  EliteLead,
  Emerald,
  EmeraldStack,
  Felint,
  GoldPyramid,
  IronSwordProp,
  OpeningChest,
  PLACE,
  StoneBillboard,
  VARIANTS,
  VoxelPlanet,
  cam,
  ease,
  moveBetween,
  on,
  pop,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Film 3 Scene 2 (13 shots): Colosseum Exponential Math Climb (1 -> 5 -> 25 -> 125 -> 15,625!) + Starlit Observatory Voxel Earth (6 BILLION!) + Zero Real Value Reveal!
 * Cues: 2.level1 .. 3.up
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Why The Math Always Breaks",
  shots: [
    {
      cue: "2.level1",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.6, 0), dist: 11.2, distTo: 9.8, fromYaw: -20, toYaw: 16, pitch: 26, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { clock: "MATH COLOSSEUM · TOP VIEW" },
      subjects: [subProp("math-pyr", [0, 1.05, 0], [3.1, 2.1, 3.1]), subActor("m-st")],
      note: "Sweeping high-angle crane over the enclosed Stonebrick Colosseum revealing the crisp stepped Gold Pyramid from above!",
      stage: (t) => {
        const rise = ease(ramp(t, 0, 1.2));
        return (
          <>
            <group key="math-pyr" position={on(PLACE.colosseum, 0, rise * 0.12, 0)}>
              <GoldPyramid tiers={4} />
            </group>
            <group key="m-st" position={on(PLACE.colosseum, 0, 2.08 + rise * 0.12, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" animation="wave" face="grin" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.five",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.75, 0.4), dist: 11.4, distTo: 10.0, fromYaw: 24, toYaw: -10, pitch: 14, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 1: 1 · LEVEL 2: 5", color: "#ffd84d" } },
      subjects: [subActor("l1-st"), subProp("l2-pyr", [0, 1.05, 0], [3.1, 2.1, 3.1]), subActor("l2-mid")],
      note: "Level 1 lights up with Sterling at the golden apex while 5 distinct citizens step forward into place on Level 2 right below!",
      stage: (t) => {
        const wm = moveBetween(on(PLACE.colosseum, 0, 0, 1.6), on(PLACE.colosseum, 0, 0, 2.4), t, 0, 1.4);
        return (
          <>
            <group key="l2-pyr" position={on(PLACE.colosseum, 0, 0, 0)}>
              <GoldPyramid tiers={4} highlightTier={2} />
            </group>
            <group key="l1-st" position={on(PLACE.colosseum, 0, 2.08, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.1} animation="point" face="grin" time={t} />
            </group>
            <group key="l2-mid" position={wm.position}>
              <CitizenLead variant="maya" rotationY={wm.rotationY} animation={wm.moving ? "walk" : "idle"} animDistance={wm.animDistance} face="smile" time={t} />
            </group>
            {[-1.2, -0.6, 0.6, 1.2].map((x, i) => (
              <CitizenLead
                key={i}
                variant={VARIANTS[i % VARIANTS.length]}
                position={on(PLACE.colosseum, x, 0, 2.2)}
                rotationY={0}
                animation="idle"
                face="smile"
                scale={0.88}
                time={t}
                phase={i * 0.4}
              />
            ))}
          </>
        );
      },
    },
    {
      cue: "2.twenty5",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.9, -0.5), dist: 11.4, distTo: 9.8, fromYaw: -26, toYaw: 12, pitch: 12, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 3 = 25 BUYERS!", color: "#ff9f43" } },
      subjects: [subProp("chart-25", [0, 1.3, 0], [3.6, 2.8, 1.0])],
      note: "Explosive 3D BarChart inside the Stonebrick Colosseum shoots upward from 1 → 5 → 25 as distinct citizens gather stunned!",
      stage: (t) => {
        const k = ease(ramp(t, 0.1, 1.1));
        return (
          <>
            <group key="chart-25" position={on(PLACE.colosseum, 0, 0, -0.8)}>
              <BarChart
                values={[0.6, 1.3, 2.6]}
                labels={["1", "5", "25"]}
                colors={["#ffd84d", "#58d66a", "#ff9f43"]}
                grow={[1, 1, k]}
                width={0.82}
                gap={0.42}
              />
            </group>
            <CitizenLead variant="sam" position={on(PLACE.colosseum, -2.0, 0, 2.4)} rotationY={0.4} animation="lookAround" face="wow" time={t} />
            <CitizenLead variant="maya" position={on(PLACE.colosseum, 2.0, 0, 2.4)} rotationY={-0.4} animation="lookAround" face="wow" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.hundred",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 2.2, -0.8), dist: 12.6, distTo: 11.0, fromYaw: 28, toYaw: -14, pitch: 14, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 4 = 125 BUYERS!", color: "#ff6b4a" } },
      subjects: [subProp("chart-125", [0, 1.8, 0], [4.6, 3.7, 1.0])],
      note: "Fourth blazing orange column rockets overhead to 125 as the Colosseum bars dwarf everyone standing below!",
      stage: (t) => {
        const k = ease(ramp(t, 0.1, 1.2));
        return (
          <>
            <group key="chart-125" position={on(PLACE.colosseum, 0, 0, -0.8)}>
              <BarChart
                values={[0.5, 1.1, 2.1, 3.6]}
                labels={["1", "5", "25", "125"]}
                colors={["#ffd84d", "#58d66a", "#ff9f43", "#ff5247"]}
                grow={[1, 1, 1, k]}
                width={0.78}
                gap={0.38}
              />
            </group>
            <Felint position={on(PLACE.colosseum, -2.2, 0, 2.6)} rotationY={0.4} animation="cower" face="wow" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.six",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 2.8, -0.8), dist: 14.2, distTo: 12.2, fromYaw: -22, toYaw: 16, pitch: 10, fov: 52 }),
      zone: "colosseum",
      look: "overworld-sunset",
      hud: { banner: { text: "LEVEL 6 = 15,625 NEEDED!!", color: "#ff3d3d" } },
      subjects: [subProp("chart-15k", [0, 2.4, 0], [5.4, 4.8, 1.0])],
      note: "Sky-piercing crimson column shoots past the Colosseum rim hitting 15,625 while golden sunset hits the stone arches!",
      stage: (t) => {
        const k = ease(ramp(t, 0.1, 1.25));
        return (
          <group key="chart-15k" position={on(PLACE.colosseum, 0, 0, -0.8)}>
            <BarChart
              values={[0.45, 0.9, 1.7, 2.9, 4.7]}
              labels={["1", "5", "25", "125", "15K"]}
              colors={["#ffd84d", "#58d66a", "#ff9f43", "#ff5247", "#d91e36"]}
              grow={[1, 1, 1, 1, k]}
              width={0.72}
              gap={0.32}
            />
          </group>
        );
      },
    },
    {
      cue: "2.server",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.6, -0.8), dist: 11.4, distTo: 10.0, fromYaw: 20, toYaw: -14, pitch: 8, fov: 50 }),
      zone: "colosseum",
      look: "overworld-sunset",
      subjects: [subProp("server-board", [0, 0, 0], [2.8, 1.3, 0.4]), subActor("fl-srv")],
      note: "Massive carved StoneBillboard in the Colosseum slams into frame: '15,625 > SERVER' while Felint steps back shocked!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.colosseum, -0.95, 0, 1.2), on(PLACE.colosseum, -0.75, 0, 2.0), t, 0, 1.4);
        return (
          <>
            <group key="server-board" position={on(PLACE.colosseum, 0.3, 1.8, -2.4)} scale={Math.max(0.5, pop(t, 0.15))}>
              <StoneBillboard text="15,625 > SERVER" width={2.8} height={1.25} bgColor="#2a1618" textColor="#ff6b5e" />
            </group>
            <group key="fl-srv" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.35} animation={wf.moving ? "walk" : "panic"} animDistance={wf.animDistance} face="wow" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.world",
      ...cam.sweep({ on: on(PLACE.observatory, 0, 2.1, 0), dist: 9.8, distTo: 8.6, fromYaw: -22, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "observatory",
      look: "overworld-night",
      hud: { clock: "REAL WORLD · OBSERVATORY" },
      subjects: [subProp("planet-intro", [0, 0, 0], [2.3, 2.3, 2.3])],
      note: "Grand cut to the Starlit Marble Observatory: our multi-block textured Voxel Minecraft Earth spins majestically with orbiting white voxel clouds!",
      stage: (t) => (
        <group key="planet-intro" position={on(PLACE.observatory, 0, 2.15 + Math.sin(t * 2) * 0.08, 0)}>
          <VoxelPlanet scale={1.08} spin={t * 0.65} />
        </group>
      ),
    },
    {
      cue: "3.planet",
      ...cam.sweep({ on: on(PLACE.observatory, 0.1, 2.1, 0), dist: 11.4, distTo: 10.0, fromYaw: 24, toYaw: -14, pitch: 12, fov: 50 }),
      zone: "observatory",
      look: "overworld-night",
      hud: { banner: { text: "LEVEL 14 = 6 BILLION PEOPLE!", color: "#ff4b3e" } },
      subjects: [subProp("planet-6b", [0, 0, 0], [2.2, 2.2, 2.2]), subProp("bill-arrow", [0, 1.2, 0], [0.7, 2.4, 0.7])],
      note: "Crimson 3D upward Arrow blasts sky-high beside our rotating textured Voxel Earth showing Level 14 demanding 6 BILLION new recruits!",
      stage: (t) => {
        const k = ease(ramp(t, 0.1, 1.2));
        return (
          <>
            <group key="planet-6b" position={on(PLACE.observatory, -0.45, 2.15, 0)}>
              <VoxelPlanet scale={0.98} spin={t * 0.9} />
            </group>
            <group key="bill-arrow" position={on(PLACE.observatory, 1.05, 0.5, 0.25)}>
              <Arrow dir="up" length={3.0} grow={k} thick={0.26} color="#ff4238" />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.earth",
      ...cam.sweep({ on: on(PLACE.observatory, 0, 2.2, -0.4), dist: 10.8, distTo: 9.4, fromYaw: -20, toYaw: 14, pitch: 8, fov: 48 }),
      zone: "observatory",
      look: "overworld-night",
      subjects: [subProp("planet-full", [0, 0, 0], [2.3, 2.3, 2.3])],
      note: "Dramatic Observatory orbit framing the entire spinning Voxel Minecraft Globe surrounded by glowing golden starlight!",
      stage: (t) => (
        <>
          <group key="planet-full" position={on(PLACE.observatory, 0, 2.25 + Math.sin(t * 2.4) * 0.08, 0)}>
            <VoxelPlanet scale={1.08} spin={t * 1.1} />
          </group>
          <StoneBillboard position={on(PLACE.observatory, 0, 4.3, -3.6)} text="6 BILLION NEEDED" width={3.6} height={1.2} bgColor="#121e33" textColor="#6ee0ff" />
        </>
      ),
    },
    {
      cue: "3.zero",
      ...cam.sweep({ on: on(PLACE.workshop, 3.5, 1.1, -1.4), dist: 8.8, distTo: 7.6, fromYaw: -18, toYaw: 14, pitch: 12, fov: 48 }),
      zone: "workshop",
      look: "warm-room",
      hud: { clock: "INSIDE STERLING'S VAULT" },
      subjects: [subActor("fl-vault"), subProp("empty-ch", [0, 0.45, 0], [0.95, 0.95, 0.95])],
      note: "Inside the dusty cobwebbed Vault bay: Felint steps forward peering into an open wooden chest that is completely empty!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.workshop, 2.7, 0, -2.0), on(PLACE.workshop, 2.95, 0, -1.1), t, 0, 1.3);
        const op = ease(ramp(t, 0.1, 0.9));
        return (
          <>
            <group key="fl-vault" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.7} animation={wf.moving ? "walk" : "crouch"} animDistance={wf.animDistance} face="wow" time={t} />
            </group>
            <group key="empty-ch" position={on(PLACE.workshop, 4.1, 0, -1.4)}>
              <OpeningChest rotationY={-0.35} open={op} contents="empty" scale={1.1} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.nothing",
      ...cam.sweep({ on: on(PLACE.workshop, -4.0, 1.2, -2.4), dist: 7.8, distTo: 6.4, fromYaw: 28, toYaw: -12, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "warm-room",
      hud: { banner: { text: "0 SWORDS FORGED · 0 LOAVES BAKED", color: "#ff5548" } },
      subjects: [subProp("real-sword", [0, 0.4, 0], [0.6, 1.1, 0.4]), subProp("real-bread", [0, 0.2, 0], [0.6, 0.4, 0.4])],
      note: "Warm timber craft bay highlight: gleaming Iron Sword and fresh golden Bread loaf float over the real craft bench to contrast what Sterling NEVER made!",
      stage: (t) => (
        <>
          <group key="real-sword" position={on(PLACE.workshop, -4.6, 1.35 + Math.sin(t * 4) * 0.1, -2.2)}>
            <IronSwordProp rotation={[0, t * 2.2, 0.18]} scale={1.35} />
          </group>
          <group key="real-bread" position={on(PLACE.workshop, -3.4, 1.45 + Math.sin(t * 4 + 1.5) * 0.1, -2.2)}>
            <BreadLoafProp rotation={[0, -t * 2, 0]} scale={1.45} />
          </group>
        </>
      ),
    },
    {
      cue: "3.move",
      ...cam.sweep({ on: on(PLACE.workshop, 3.8, 1.5, -2.0), dist: 9.8, distTo: 8.6, fromYaw: -18, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "warm-room",
      subjects: [subProp("zero-board", [0, 0, 0], [2.7, 1.25, 0.4])],
      note: "Dusty empty vault billboard inside Sterling's side bay: 'REAL VALUE: ZERO!'",
      stage: (t) => (
        <group key="zero-board" position={on(PLACE.workshop, 3.8, 1.5 + Math.sin(t * 2.4) * 0.04, -2.2)}>
          <StoneBillboard text="REAL VALUE: ZERO" width={2.7} height={1.2} bgColor="#2b1616" textColor="#ff5e52" />
        </group>
      ),
    },
    {
      cue: "3.up",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.75, 0.2), dist: 11.4, distTo: 10.0, fromYaw: -20, toYaw: 14, pitch: 12, fov: 50 }),
      zone: "colosseum",
      look: "overworld-sunset",
      hud: { banner: { text: "EMERALDS ONLY FLOW UPWARD ↑", color: "#4ce87a" } },
      subjects: [subProp("flow-pyr", [0, 1.05, 0], [3.1, 2.1, 3.1]), subActor("flow-st"), subProp("flow-gem", [0, 0, 0], [0.5, 0.5, 0.5])],
      note: "Crystal-clear visual metaphor: glowing green emeralds and green 3D Arrows stream straight UP the Gold Pyramid tiers into Sterling's waiting hands!",
      stage: (t) => {
        const p = (t * 0.9) % 1;
        return (
          <>
            <group key="flow-pyr" position={on(PLACE.colosseum, 0, 0, 0)}>
              <GoldPyramid tiers={4} highlightTier={3} />
            </group>
            <group key="flow-st" position={on(PLACE.colosseum, 0, 2.08 + Math.abs(Math.sin(t * 5)) * 0.18, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.15} animation="jump" face="laugh" time={t} />
              <EmeraldStack position={[0.6, 0, 0.15]} count={8} scale={0.85} />
            </group>
            <Arrow position={on(PLACE.colosseum, -1.8, 0.4, 1.4)} dir="up" length={2.4} grow={ease(ramp(t, 0.1, 1.0))} color="#4ce87a" />
            <Arrow position={on(PLACE.colosseum, 1.8, 0.4, 1.4)} dir="up" length={2.4} grow={ease(ramp(t, 0.1, 1.0))} color="#4ce87a" />
            <group key="flow-gem" position={on(PLACE.colosseum, -0.9 * (1 - p), 0.7 + p * 2.1, 1.8 * (1 - p))}>
              <Emerald scale={0.95} spin={t * 6} />
            </group>
            <Emerald position={on(PLACE.colosseum, 0.9 * (1 - p), 0.7 + p * 2.1, 1.8 * (1 - p))} scale={0.95} spin={-t * 6} />
          </>
        );
      },
    },
  ],
});
