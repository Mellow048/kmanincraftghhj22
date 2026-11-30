import type React from "react";
import {
  Arrow,
  Balance,
  BarChart,
  BreadLoafProp,
  CitizenLead,
  EliteLead,
  EmeraldStack,
  Felint,
  GoldPyramid,
  HeldBreadLoaf,
  HeldIronSword,
  IronSwordProp,
  PLACE,
  Puffs,
  VARIANTS,
  VoxelPlanet,
  cam,
  ease,
  fastClock,
  moveBetween,
  on,
  ramp,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Film 3 Scene 2 (13 cues -> 23 jaw-dropping exponential math & real-value comparison sub-cuts!):
 * - High Colosseum overhead math crane (`1 -> 5 -> 25 -> 125 -> 15,625 -> SERVER LIMIT!`)
 * - Cosmic Observatory multi-block VoxelPlanet (`6 BILLION — ALMOST EVERY HUMAN ON EARTH!`)
 * - Physical Workshop comparison (`HeldIronSword` & `HeldBreadLoaf` vs Sterling's cobwebbed zero-product shelf!)
 * Cues: 2.level1 .. 3.up
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Exponential Trap",
  shots: [
    // ---- 2.level1 (2.20s) -> 2 sweeping Colosseum math crane cuts! ----
    {
      cue: "2.level1",
      ...cam.crane({ on: on(PLACE.colosseum, 0, 1.3, 0), onTo: on(PLACE.colosseum, 0, 1.3, 0), dist: 12.2, toDist: 10.6, yaw: -18, fromPitch: 36, toPitch: 22, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "MATH NEVER LIES!", color: "#ffd84d" } },
      subjects: [subProp("math-pyr", [0, 1.0, 0], [3.1, 2.2, 3.1])],
      note: "Epic sweeping crane down into the sunlit Colosseum revealing the 4-tier gleaming Gold Pyramid!",
      stage: (t) => (
        <>
          <group key="math-pyr" position={on(PLACE.colosseum, 0, Math.sin(t * 4) * 0.04, 0)} scale={0.94 + ease(ramp(t, 0, 0.7)) * 0.08}>
            <GoldPyramid tiers={4} highlightTier={3} />
          </group>
          <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.colosseum, 0, 2.08, 0)} rotationY={0.12} animation="cheer" face="laugh" time={fastClock(t, 2.1)} />
        </>
      ),
    },
    {
      cue: "2.level1",
      cut: 1.1,
      ...cam.push({ on: on(PLACE.colosseum, 0, 1.4, 0), dist: 12.6, to: 10.8, yaw: 12, pitch: 24, fov: 50, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      subjects: [subProp("math-pyr-b", [0, 1.0, 0], [3.1, 2.2, 3.1])],
      note: "Tighter angled Colosseum push locking onto the gleaming apex as math tiers prepare to multiply!",
      stage: (t) => (
        <>
          <group key="math-pyr-b" position={on(PLACE.colosseum, 0, Math.sin(t * 5) * 0.04, 0)}>
            <GoldPyramid tiers={4} highlightTier={2} />
          </group>
          <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.colosseum, 0, 2.08, 0)} rotationY={-0.14} animation="point" face="grin" time={fastClock(t, 2.2)} />
        </>
      ),
    },

    // ---- 2.five (2.73s) -> 2 snappy tier-build cuts: Level 1 = Sterling (1) -> Level 2 = 5 citizens march briskly forward! ----
    {
      cue: "2.five",
      ...cam.front({ actor: on(PLACE.colosseum, 0, 1.5, 0), facing: 0.1, dist: 7.4, to: 6.2, side: -16, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 1: STERLING (1)", color: "#ffd84d" } },
      subjects: [subActor("lvl1-sterling")],
      note: "Cut 1: Level 1 lights up brightly beneath crowned Sterling smiling smugly alone at the apex!",
      stage: (t) => (
        <>
          <GoldPyramid position={on(PLACE.colosseum, 0, 0, 0)} tiers={3} highlightTier={2} scale={0.95} />
          <group key="lvl1-sterling" position={on(PLACE.colosseum, 0, 1.52 + Math.abs(Math.sin(t * 6.5)) * 0.16, 0)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
        </>
      ),
    },
    {
      cue: "2.five",
      cut: 1.36,
      ...cam.push({ on: on(PLACE.colosseum, 0, 1.15, 1.2), dist: 12.6, to: 10.8, yaw: 14, pitch: 14, fov: 50, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 2: NEEDS 5!", color: "#4ce87a" } },
      impacts: [{ at: 0.14, amp: 0.12, dur: 0.18 }],
      subjects: [subActor("lvl2-a"), subActor("lvl2-b")],
      note: "Cut 2: Five distinct citizens march briskly forward into Level 2 formation with emerald bursts!",
      stage: (t) => {
        const xs = [-1.8, -0.9, 0, 0.9, 1.8];
        return (
          <>
            <GoldPyramid position={on(PLACE.colosseum, 0, 0, -1.2)} tiers={3} highlightTier={1} scale={0.95} />
            {xs.map((x, i) => {
              const wm = moveBetween(on(PLACE.colosseum, x, 0, 0.6), on(PLACE.colosseum, x, 0, 1.9), t, 0, 0.82);
              return (
                <group key={i === 0 ? "lvl2-a" : i === 4 ? "lvl2-b" : `l2_${i}`} position={wm.position}>
                  <CitizenLead variant={VARIANTS[i % VARIANTS.length]} rotationY={wm.moving ? wm.rotationY : 0} animation={wm.moving ? "run" : "wave"} animDistance={wm.animDistance * 1.2} face="smile" time={fastClock(t, 2.1, i * 0.3)} />
                </group>
              );
            })}
            <Puffs position={on(PLACE.colosseum, 0, 1.0, 1.6)} color="#1fe066" count={12} size={0.18} />
          </>
        );
      },
    },

    // ---- 2.twenty5 (1.80s) -> Level 3 surges to 25! ----
    {
      cue: "2.twenty5",
      ...cam.push({ on: on(PLACE.colosseum, 0, 1.45, 0.4), dist: 13.0, to: 11.4, yaw: -16, pitch: 16, fov: 50, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 3: 25 PAYERS!", color: "#ffbe3b" } },
      impacts: [{ at: 0.14, amp: 0.14, dur: 0.2 }],
      subjects: [subProp("chart-25", [0, 1.2, 0], [2.4, 2.4, 1.0]), subActor("felint-25")],
      note: "Exponential math leaps up! Felint steps forward pointing amazed as BarChart rockets to 25!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.colosseum, -1.7, 0, 0.6), on(PLACE.colosseum, -1.5, 0, 1.8), t, 0, 0.72);
        return (
          <>
            <group key="chart-25" position={on(PLACE.colosseum, 0.65, Math.sin(t * 5) * 0.04, -0.4)}>
              <BarChart values={[0.25, 0.85, 2.2]} labels={["1", "5", "25"]} colors={["#ffd84d", "#4ce87a", "#ffbe3b"]} grow={ease(ramp(t, 0, 0.6))} />
            </group>
            <group key="felint-25" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.45} animation={wf.moving ? "run" : "point"} animDistance={wf.animDistance * 1.15} face="wow" time={fastClock(t, 2.2)} />
            </group>
          </>
        );
      },
    },

    // ---- 2.hundred (1.70s) -> Level 4 slams to 125! ----
    {
      cue: "2.hundred",
      ...cam.push({ on: on(PLACE.colosseum, 0, 1.55, 0.2), dist: 13.4, to: 11.6, yaw: 18, pitch: 15, fov: 50, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 4: 125 BUYERS!", color: "#ff8c38" } },
      impacts: [{ at: 0.14, amp: 0.16, dur: 0.22 }],
      subjects: [subProp("chart-125", [0, 1.3, 0], [2.8, 2.6, 1.0])],
      note: "BOOM! Level 4 spikes straight to 125 buyers as a dense ring of citizens fills the Colosseum floor!",
      stage: (t) => (
        <>
          <group key="chart-125" position={on(PLACE.colosseum, 0, Math.sin(t * 6) * 0.04, -0.6)}>
            <BarChart values={[0.25, 0.7, 1.45, 2.65]} labels={["1", "5", "25", "125"]} colors={["#ffd84d", "#4ce87a", "#ffbe3b", "#ff7838"]} grow={ease(ramp(t, 0, 0.55))} />
          </group>
          {[-2.2, -1.1, 0, 1.1, 2.2].map((x, i) => (
            <CitizenLead key={i} variant={VARIANTS[i % VARIANTS.length]} position={on(PLACE.colosseum, x, 0, 1.8)} rotationY={0} animation="panic" face="wow" time={fastClock(t, 2.2, i * 0.3)} />
          ))}
        </>
      ),
    },

    // ---- 2.six (1.90s) -> explosive crimson Level 6 spike (15,625!) ----
    {
      cue: "2.six",
      ...cam.push({ on: on(PLACE.colosseum, 0, 1.75, 0), dist: 14.0, to: 12.2, yaw: -16, pitch: 12, fov: 52, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "LEVEL 6: 15,625 NEEDED!!", color: "#ff443a" } },
      impacts: [{ at: 0.16, amp: 0.2, dur: 0.28 }],
      subjects: [subProp("chart-15k", [0, 1.4, 0], [3.0, 2.8, 1.0])],
      note: "SHOCKWAVE!! Crimson bar rockets sky-high to 15,625 while Felint recoils stunned on the Colosseum steps!",
      stage: (t) => (
        <>
          <group key="chart-15k" position={on(PLACE.colosseum, 0, Math.sin(t * 14) * 0.04, -0.6)}>
            <BarChart values={[0.3, 0.7, 1.3, 3.2]} labels={["5", "25", "125", "15K"]} colors={["#4ce87a", "#ffbe3b", "#ff7838", "#ff3630"]} grow={ease(ramp(t, 0, 0.55))} />
          </group>
          <Felint showNameTag position={on(PLACE.colosseum, -1.9, 0, 1.8)} rotationY={0.5} pose={shockRecoilPose(t * 1.8)} face="fear" />
          <Puffs position={on(PLACE.colosseum, 0.8, 2.8, -0.6)} color="#ff443a" count={14} size={0.24} />
        </>
      ),
    },

    // ---- 2.server (2.40s) -> 2 urgent cuts: massive Colosseum overflow -> Felint shock close-up! ----
    {
      cue: "2.server",
      ...cam.crane({ on: on(PLACE.colosseum, 0, 1.2, 0.8), dist: 14.2, toDist: 12.4, yaw: 16, fromPitch: 24, toPitch: 12, fov: 52 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "BEATS THE ENTIRE SERVER!", color: "#ff443a" } },
      subjects: [subActor("srv-a"), subActor("srv-b")],
      note: "Packed Colosseum floor: distinct citizens wave frantically proving the scheme already outgrew the whole Minecraft server!",
      stage: (t) => {
        const rows: [number, number][] = [[-2.0, 0.2], [-1.0, 0.2], [0, 0.2], [1.0, 0.2], [2.0, 0.2], [-1.5, 1.6], [0, 1.6], [1.5, 1.6]];
        return (
          <>
            {rows.map(([x, z], i) => (
              <group key={i === 0 ? "srv-a" : i === 4 ? "srv-b" : `sv_${i}`} position={on(PLACE.colosseum, x, Math.abs(Math.sin(t * 7 + i)) * 0.16, z)}>
                <CitizenLead variant={VARIANTS[i % VARIANTS.length]} rotationY={0} animation="panic" face="wow" time={fastClock(t, 2.2, i * 0.25)} />
              </group>
            ))}
          </>
        );
      },
    },
    {
      cue: "2.server",
      cut: 1.2,
      ...cam.front({ actor: on(PLACE.colosseum, 0, 0, 2.2), facing: 0.1, dist: 6.0, to: 5.1, side: -16, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "colosseum",
      look: "overworld-day",
      subjects: [subActor("felint-srv-cu")],
      note: "Close-up realization: Felint staggers back wide-eyed grasping the impossible server math!",
      stage: (t) => (
        <group key="felint-srv-cu" position={on(PLACE.colosseum, 0, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.14, 2.2 + t * 0.2)}>
          <Felint showNameTag rotationY={0.14} pose={shockRecoilPose(t * 1.8)} face="fear" />
        </group>
      ),
    },

    // ---- 3.world (2.00s) -> 2 dramatic Observatory cosmic cuts! ----
    {
      cue: "3.world",
      ...cam.push({ on: on(PLACE.observatory, 0, 1.75, 0), dist: 9.6, to: 8.0, yaw: -16, pitch: 8, fov: 48 }),
      zone: "observatory",
      look: "overworld-night",
      hud: { clock: "REAL-WORLD MATH" },
      subjects: [subProp("planet-a", [0, 0, 0], [2.6, 2.6, 2.6])],
      note: "Dramatic cosmic shift: rotating multi-block VoxelPlanet Earth glows inside the starry Observatory!",
      stage: (t) => (
        <group key="planet-a" position={on(PLACE.observatory, 0, 1.75 + Math.sin(t * 3.5) * 0.08, 0)}>
          <VoxelPlanet scale={1.08} spin={t * 0.85} />
        </group>
      ),
    },
    {
      cue: "3.world",
      cut: 1.0,
      ...cam.push({ on: on(PLACE.observatory, 0.1, 1.6, 0.4), dist: 11.4, to: 9.8, yaw: 14, pitch: 8, fov: 50, ease: "outExpo" }),
      zone: "observatory",
      look: "overworld-night",
      subjects: [subActor("felint-obs"), subProp("planet-b", [0, 0, 0], [2.4, 2.4, 2.4])],
      note: "Felint walks forward pointing amazed up at the rotating blocky Earth as exponential numbers race skyward!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.observatory, -1.1, 0, 0.6), on(PLACE.observatory, -0.95, 0, 1.7), t, 0, 0.62);
        return (
          <>
            <group key="planet-b" position={on(PLACE.observatory, 0.55, 2.1 + Math.sin(t * 4) * 0.08, -0.6)}>
              <VoxelPlanet scale={0.9} spin={t * 1.1} />
            </group>
            <group key="felint-obs" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.45} animation={wf.moving ? "walk" : "point"} animDistance={wf.animDistance * 1.15} face="wow" time={fastClock(t, 2.0)} />
            </group>
          </>
        );
      },
    },

    // ---- 3.planet (2.03s) -> 2 rapid 6-BILLION planet cuts! ----
    {
      cue: "3.planet",
      ...cam.orbit({ on: on(PLACE.observatory, 0, 1.8, 0), dist: 9.2, yaw: -22, yawTo: 22, pitch: 10, fov: 48 }),
      zone: "observatory",
      look: "overworld-night",
      hud: { banner: { text: "LEVEL 14: 6 BILLION PEOPLE!!", color: "#ff443a" } },
      impacts: [{ at: 0.35, amp: 0.14, dur: 0.2 }],
      subjects: [subProp("planet-6b", [0, 0, 0], [2.6, 2.6, 2.6])],
      note: "Orbiting fast around glowing VoxelPlanet Earth flanked by pulsing red warning bursts — 6 BILLION new recruits required at Level 14!",
      stage: (t) => (
        <>
          <group key="planet-6b" position={on(PLACE.observatory, 0, 1.8 + Math.sin(t * 4) * 0.1, 0)} scale={1.0 + ease(ramp(t, 0, 0.8)) * 0.12}>
            <VoxelPlanet scale={1.05} spin={t * 1.4} />
          </group>
          <Puffs position={on(PLACE.observatory, 0, 2.4, 0)} color="#ff443a" count={14} size={0.22} />
        </>
      ),
    },

    // ---- 3.earth (1.97s) -> breathtaking wide cosmic pull! ----
    {
      cue: "3.earth",
      ...cam.push({ on: on(PLACE.observatory, 0, 1.75, 0), dist: 8.6, to: 10.6, yaw: 16, pitch: 10, fov: 50 }),
      zone: "observatory",
      look: "overworld-night",
      hud: { banner: { text: "ALMOST EVERY HUMAN ON EARTH!", color: "#ffd84d" } },
      subjects: [subProp("planet-earth", [0, 0, 0], [2.6, 2.6, 2.6])],
      note: "Sweeping cosmic pullback showing the entire textured Minecraft Earth orbited by chunky white clouds — mathematically impossible!",
      stage: (t) => (
        <>
          <group key="planet-earth" position={on(PLACE.observatory, 0, 1.75 + Math.sin(t * 3.5) * 0.08, 0)}>
            <VoxelPlanet scale={1.12} spin={t * 1.1} />
          </group>
          <GoldPyramid position={on(PLACE.observatory, 0, 0.0, 2.2)} tiers={4} highlightTier={0} scale={0.55} />
        </>
      ),
    },

    // ---- 3.zero (1.47s) -> brisk workshop investigation stride! ----
    {
      cue: "3.zero",
      ...cam.push({ on: on(PLACE.workshop, 0, 1.1, 0.2), dist: 9.2, to: 7.8, yaw: -16, pitch: 9, fov: 48 }),
      zone: "workshop",
      look: "overworld-night",
      hud: { clock: "THE BIGGEST SECRET" },
      subjects: [subActor("felint-sec")],
      note: "Detective reveal: Felint strides briskly forward inside the Workshop comparing real crafts vs Sterling's vault!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.workshop, -0.4, 0, -1.6), on(PLACE.workshop, 0.0, 0, 1.2), t, 0, 1.35);
        return (
          <group key="felint-sec" position={w.position}>
            <Felint showNameTag rotationY={w.rotationY} animation={w.moving ? "run" : "point"} animDistance={w.animDistance * 1.2} face="brave" time={fastClock(t, 2.1)} />
          </group>
        );
      },
    },

    // ---- 3.nothing (2.67s) -> 2 physical real-value vs cobweb comparison cuts! ----
    {
      cue: "3.nothing",
      ...cam.push({ on: on(PLACE.workshop, -1.4, 1.15, -1.4), dist: 8.0, to: 6.8, yaw: 18, pitch: 9, fov: 48 }),
      zone: "workshop",
      look: "overworld-day",
      hud: { banner: { text: "ZERO SWORDS · ZERO BREAD!", color: "#ff5548" } },
      subjects: [subActor("felint-craft")],
      note: "Cut 1: Felint walks forward lifting a gleaming Iron Sword in his right hand showing real tangible value!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.workshop, -1.6, 0, -2.1), on(PLACE.workshop, -1.2, 0, -0.9), t, 0, 0.78);
        return (
          <>
            <group key="felint-craft" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.28} animation={wf.moving ? "walk" : "cheer"} animDistance={wf.animDistance * 1.15} face="smile" time={fastClock(t, 2.0)}>
                <HeldIronSword scale={1.2} />
              </Felint>
            </group>
            <BreadLoafProp position={on(PLACE.workshop, -2.5, 0.98, -2.6)} scale={1.3} />
            <IronSwordProp position={on(PLACE.workshop, -0.4, 0.98, -2.6)} rotation={[0, 0.3, 0.15]} scale={1.15} />
          </>
        );
      },
    },
    {
      cue: "3.nothing",
      cut: 1.34,
      ...cam.push({ on: on(PLACE.workshop, 1.6, 1.15, -1.6), dist: 7.4, to: 6.2, yaw: -18, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "workshop",
      look: "overworld-night",
      subjects: [subActor("sterling-empty")],
      note: "Cut 2: Cut right to Sterling's dark empty side — cobwebs & grey puffs while Sterling shrugs shamelessly!",
      stage: (t) => (
        <>
          <group key="sterling-empty" position={on(PLACE.workshop, 1.6, Math.abs(Math.sin(t * 5)) * 0.08, -1.6)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={-0.25} animation="shrug" face="grin" time={fastClock(t, 2.0)} />
          </group>
          <Puffs position={on(PLACE.workshop, 2.4, 1.35, -2.4)} color="#9aa4b2" count={10} size={0.22} />
        </>
      ),
    },

    // ---- 3.move (2.40s) -> 2 dynamic emerald-flow visual-math cuts! ----
    {
      cue: "3.move",
      ...cam.push({ on: on(PLACE.workshop, 0, 1.35, 0), dist: 10.6, to: 9.0, yaw: 14, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "overworld-night",
      hud: { banner: { text: "ZERO REAL VALUE CREATED!", color: "#ff5548" } },
      subjects: [subProp("value-scale", [0, 1.0, 0], [2.6, 2.0, 1.0])],
      note: "Cut 1: Giant golden Balance scale tips drastically down on Sterling's emerald side while Product side stays bone-empty!",
      stage: (t) => (
        <group key="value-scale" position={on(PLACE.workshop, 0, Math.sin(t * 4) * 0.04, 0)}>
          <Balance tilt={ease(ramp(t, 0.05, 0.9)) * 0.85} right={<EmeraldStack count={5} scale={0.7} />} />
        </group>
      ),
    },
    {
      cue: "3.move",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.workshop, 0, 1.35, -0.2), dist: 9.2, to: 7.8, yaw: -16, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "workshop",
      look: "overworld-night",
      subjects: [subActor("felint-move"), subProp("flow-arrow", [0, 1.2, 0], [0.8, 1.6, 0.8])],
      note: "Cut 2: Felint points shocked as gleaming emerald arrows flow ONLY one way — straight up to Sterling!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.workshop, -1.4, 0, -0.6), on(PLACE.workshop, -1.1, 0, 0.6), t, 0, 0.65);
        return (
          <>
            <group key="felint-move" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.45} animation={wf.moving ? "walk" : "point"} animDistance={wf.animDistance * 1.15} face="wow" time={fastClock(t, 2.0)} />
            </group>
            <group key="flow-arrow" position={on(PLACE.workshop, 0.55, 0.4 + ease(ramp(t, 0, 1.1)) * 0.5, -0.4)}>
              <Arrow dir="up" length={1.6} grow={ease(ramp(t, 0, 0.85))} color="#1fe066" />
            </group>
            <EmeraldStack position={on(PLACE.workshop, 0.55, 1.8, -0.4)} count={6} scale={0.9} />
          </>
        );
      },
    },

    // ---- 3.up (1.70s) -> high-contrast low angle watching emeralds shoot straight to Sterling! ----
    {
      cue: "3.up",
      ...cam.push({ on: on(PLACE.city, 0, 1.65, 0.6), dist: 9.8, to: 8.2, yaw: -16, pitch: -4, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "ALL MONEY FLOWS TO TOP ↑", color: "#ffd84d" } },
      subjects: [subActor("sterling-up"), subProp("up-pyr", [0, 1.0, 0], [2.5, 2.0, 2.5])],
      note: "Low dramatic angle: glowing emerald piles stream straight upward to laughing Sterling at the apex!",
      stage: (t) => (
        <>
          <group key="up-pyr" position={on(PLACE.city, 0, Math.sin(t * 4) * 0.03, 0.6)}>
            <GoldPyramid tiers={4} highlightTier={3} scale={0.82} />
          </group>
          <group key="sterling-up" position={on(PLACE.city, 0, 1.7 + Math.abs(Math.sin(t * 7)) * 0.18, 0.6)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <Arrow position={on(PLACE.city, -1.5, 0.5, 1.2)} dir="up" length={1.8} grow={ease(ramp(t, 0, 0.9))} color="#1fe066" />
          <Arrow position={on(PLACE.city, 1.5, 0.5, 1.2)} dir="up" length={1.8} grow={ease(ramp(t, 0.1, 1.0))} color="#1fe066" />
          <Puffs position={on(PLACE.city, 0, 2.5, 0.6)} color="#1fe066" count={10} size={0.18} />
        </>
      ),
    },
  ],
});
