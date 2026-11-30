import type React from "react";
import {
  BlacksmithHolt,
  Bubble,
  HeldBroom,
  MayorOak,
  MelonStack,
  NoSlimeSign,
  PLACE,
  Player,
  Puffs,
  ROBE,
  Sam,
  SchoolBench,
  SlimeCube,
  Villager,
  WoodenSword,
  cam,
  chopPose,
  ease,
  faceTo,
  fastClock,
  moveBetween,
  on,
  pop,
  quickCrouchPose,
  ramp,
  reachGrabPose,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
  tiptoeBackPose,
} from "./kit";

/**
 * Film 1 Scene 1 (15 cues -> 29 fast, high-retention multi-angle sub-cuts!):
 * 100% 9:16 safe-framed, 3/4 front-facing, ZERO clipped walls, ZERO slow-motion, FULL VERTICAL BROOM CHOP!
 * Cues: 1.hook .. 2.warn
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Nobody Hits The Slimes",
  shots: [
    // ---- 1.hook (2.07s) -> 2 cuts: chaotic Main Street chase -> tight Sam recoil reaction! ----
    {
      cue: "1.hook",
      ...cam.push({ on: on(PLACE.street, 0.0, 1.15, 3.3), dist: 8.4, to: 7.4, yaw: -10, pitch: 10, fov: 52 }),
      zone: "street",
      look: "overworld-day",
      hud: { clock: "NO SLIME HITTING" },
      impacts: [{ at: 0.48, amp: 0.11, dur: 0.18 }],
      subjects: [subProp("hook-slime", [0, 0.95, 0], [1.85, 1.85, 1.85]), subActor("sam")],
      note: "High-energy Frame-0 hook: giant glossy squash-and-stretch Slime bounds straight down sunlit Main Street while Sam & fleeing villagers sprint forward!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.street, -0.78, 0, 2.5), on(PLACE.street, -0.68, 0, 4.4), t, 0, 1.02);
        const f1 = moveBetween(on(PLACE.street, 1.35, 0, 2.2), on(PLACE.street, 1.85, 0, 5.4), t, 0, 1.02);
        const f2 = moveBetween(on(PLACE.street, -1.7, 0, -0.6), on(PLACE.street, -1.8, 0, 2.8), t, 0, 1.02);
        return (
          <>
            <group key="hook-slime" position={on(PLACE.street, 0.32, 0, 1.2 + t * 1.45)}>
              <SlimeCube size={1.8} hopHeight={0.7} hopSpeed={5.4} time={t} mood="happy" />
            </group>
            <group key="sam" position={ws.position}>
              <Sam rotationY={ws.rotationY} animation={ws.moving ? "run" : "idle"} animDistance={ws.animDistance * 1.15} face="wow" time={fastClock(t)} />
            </group>
            <Player who={3} position={f1.position} rotationY={f1.rotationY} animation={f1.moving ? "run" : "idle"} animDistance={f1.animDistance * 1.15} face="fear" time={fastClock(t, 2.0, 0.3)} />
            <Player who={6} position={f2.position} rotationY={f2.rotationY} animation={f2.moving ? "run" : "idle"} animDistance={f2.animDistance * 1.15} face="scared" time={fastClock(t, 2.0, 0.8)} />
            <Villager robe={ROBE.blue} position={on(PLACE.street, 2.1, 0, -1.8)} rotationY={-0.6} lean={0.28} />
          </>
        );
      },
    },
    {
      cue: "1.hook",
      cut: 1.05,
      ...cam.front({ actor: on(PLACE.street, -0.55, 0, 4.6), facing: 0.1, dist: 6.2, to: 5.4, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      hud: { banner: { text: "RULE #1: NEVER HIT A SLIME!", color: "#ff5548" } },
      subjects: [subActor("sam-hook-cu")],
      note: "Snappy reaction close-up: Sam jumps back in shockRecoilPose as the giant slime leaps right behind him!",
      stage: (t) => (
        <>
          <group key="sam-hook-cu" position={on(PLACE.street, -0.55, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.16, 4.6 + t * 0.35)}>
            <Sam rotationY={0.18} pose={shockRecoilPose(t * 1.5)} face="wow" />
          </group>
          <SlimeCube position={on(PLACE.street, 0.55, 0, 2.4 + t * 1.2)} size={1.8} hopHeight={0.62} hopSpeed={5.2} time={t} mood="happy" />
          <Player who={1} position={on(PLACE.street, 1.8, 0, 3.2 + t * 2.2)} rotationY={0.1} animation="run" animDistance={t * 2.4} face="fear" time={fastClock(t)} />
        </>
      ),
    },

    // ---- 1.block (2.23s) -> 2 cuts: REAL brick Bakery + wooden Door blocked by giant slime -> angry Baker close-up! ----
    {
      cue: "1.block",
      ...cam.push({ on: on(PLACE.street, -2.2, 1.45, 2.4), dist: 9.8, to: 8.6, yaw: 18, pitch: 8, fov: 52 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subProp("bakery-slime", [0, 0.95, 0], [1.8, 1.8, 1.8]), subActor("baker")],
      note: "Giant sleepy green slime squashes flush RIGHT IN FRONT of the real oak Bakery Door beneath the BAKERY sign & striped awning while the Baker jogs up furiously!",
      stage: (t) => {
        const slimePos = on(PLACE.street, -3.15, 0, 2.4);
        const wb = moveBetween(on(PLACE.street, -0.75, 0, 1.35), on(PLACE.street, -1.25, 0, 2.4), t, 0, 0.72);
        const passer = moveBetween(on(PLACE.street, 1.5, 0, -1.0), on(PLACE.street, 1.5, 0, 4.2), t, 0, 1.1);
        return (
          <>
            <group key="bakery-slime" position={on(PLACE.street, -3.15, Math.abs(Math.sin(t * 4)) * 0.08, 2.4)}>
              <SlimeCube size={1.8} rotationY={Math.PI / 2} hopHeight={0.18} hopSpeed={3.2} time={t} mood="sleepy" />
            </group>
            <group key="baker" position={wb.position}>
              <Player who={5} rotationY={wb.moving ? wb.rotationY : faceTo(wb.position, slimePos)} animation={wb.moving ? "run" : "panic"} animDistance={wb.animDistance * 1.15} face="angry" time={fastClock(t)} />
            </group>
            <Player who={8} position={passer.position} rotationY={passer.rotationY} animation={passer.moving ? "walk" : "idle"} animDistance={passer.animDistance * 1.1} face="wow" time={fastClock(t, 1.8, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "1.block",
      cut: 1.12,
      ...cam.push({ on: on(PLACE.street, -2.4, 1.45, 2.4), dist: 9.5, to: 8.4, yaw: 20, pitch: 8, fov: 50, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("baker-cu"), subProp("bakery-slime-cu", [0, 0.95, 0], [1.8, 1.8, 1.8])],
      note: "Close-up comedy beat right by the wooden Bakery Door: Baker jumps shouting MY BAKERY while the giant sleepy slime plugs the doorway!",
      stage: (t) => (
        <>
          <group key="baker-cu" position={on(PLACE.street, -1.25, Math.abs(Math.sin(t * 7)) * 0.16, 2.55)}>
            <Player who={5} rotationY={0.42} animation="panic" face="angry" time={fastClock(t, 2.2)} />
          </group>
          <group key="bakery-slime-cu" position={on(PLACE.street, -3.15, Math.abs(Math.sin(t * 5)) * 0.12, 2.4)}>
            <SlimeCube size={1.8} rotationY={Math.PI / 2} hopHeight={0.2} hopSpeed={4.0} time={t} mood="sleepy" />
          </group>
          <Bubble text="MY BAKERY!!" dark position={on(PLACE.street, -1.25, 2.4, 2.55)} scale={0.42 * pop(t, 0.08)} />
        </>
      ),
    },

    // ---- 1.freeze (2.23s) -> 2 LOGICAL cuts: 3 villagers spot slime AHEAD -> tiptoe BACKWARDS into completely CLEAR open street behind them! ----
    {
      cue: "1.freeze",
      ...cam.push({ on: on(PLACE.street, 0, 1.1, 4.0), dist: 9.8, to: 8.5, yaw: -14, pitch: 9, fov: 50, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("v1"), subActor("v2"), subActor("v3")],
      note: "Cut 1: Three villagers walk forward (+Z) toward a bouncing slime directly AHEAD of them (z = 6.3), then slam on the brakes into synchronized shockRecoilPose staring at it!",
      stage: (t) => {
        const freeze = t >= 0.44;
        const slimePos = on(PLACE.street, 0.35, 0, 6.2);
        const p1 = moveBetween(on(PLACE.street, -0.95, 0, 2.3), on(PLACE.street, -0.95, 0, 3.5), t, 0, 0.44);
        const p2 = moveBetween(on(PLACE.street, 0.0, 0, 2.0), on(PLACE.street, 0.0, 0, 3.2), t, 0, 0.44);
        const p3 = moveBetween(on(PLACE.street, 0.95, 0, 2.4), on(PLACE.street, 0.95, 0, 3.6), t, 0, 0.44);
        const rec = freeze ? shockRecoilPose((t - 0.44) * 2.3) : undefined;
        return (
          <>
            <group key="v1" position={p1.position}>
              <Player who={1} rotationY={0.1} animation={p1.moving ? "walk" : "idle"} animDistance={p1.animDistance} pose={rec} face={freeze ? "scared" : "smile"} time={fastClock(t)} />
            </group>
            <group key="v2" position={p2.position}>
              <Player who={4} rotationY={0.05} animation={p2.moving ? "walk" : "idle"} animDistance={p2.animDistance} pose={rec} face={freeze ? "fear" : "smile"} time={fastClock(t, 2, 0.3)} />
            </group>
            <group key="v3" position={p3.position}>
              <Player who={7} rotationY={-0.08} animation={p3.moving ? "walk" : "idle"} animDistance={p3.animDistance} pose={rec} face={freeze ? "wow" : "smile"} time={fastClock(t, 2, 0.6)} />
            </group>
            <SlimeCube position={slimePos} size={1.65} rotationY={Math.PI} hopHeight={0.42} hopSpeed={4.2} time={t} mood="curious" />
          </>
        );
      },
    },
    {
      cue: "1.freeze",
      cut: 1.1,
      ...cam.push({ on: on(PLACE.street, 0, 1.1, 2.2), dist: 9.8, to: 11.0, yaw: 14, pitch: 9, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("v1-b"), subActor("v2-b")],
      note: "Cut 2: Eyes locked FORWARD on the slime ahead at z = 6.2, all three villagers TIPTOE BACKWARDS (-Z) into the wide-open empty road behind them (ZERO slime behind)!",
      stage: (t) => {
        const slimePos = on(PLACE.street, 0.35, 0, 6.2);
        const u = ease(ramp(t, 0, 1.08));
        const p1 = on(PLACE.street, -0.95, 0, 3.5 - u * 2.45);
        const p2 = on(PLACE.street, 0.0, 0, 3.2 - u * 2.45);
        const p3 = on(PLACE.street, 0.95, 0, 3.6 - u * 2.45);
        return (
          <>
            <group key="v1-b" position={p1}>
              <Player who={1} rotationY={faceTo(p1, slimePos)} pose={tiptoeBackPose(t, 0)} face="scared" />
            </group>
            <group key="v2-b" position={p2}>
              <Player who={4} rotationY={faceTo(p2, slimePos)} pose={tiptoeBackPose(t, 1.1)} face="fear" />
            </group>
            <group position={p3}>
              <Player who={7} rotationY={faceTo(p3, slimePos)} pose={tiptoeBackPose(t, 2.2)} face="wow" />
            </group>
            <SlimeCube position={slimePos} size={1.65} rotationY={Math.PI} hopHeight={0.36} hopSpeed={4.0} time={t} mood="curious" />
          </>
        );
      },
    },

    // ---- 1.rule (2.00s) -> 2 cuts: Mayor Oak slams sign into ground -> tight stern law close-up ----
    {
      cue: "1.rule",
      ...cam.push({ on: on(PLACE.street, 0.2, 1.1, 2.2), dist: 8.6, to: 7.4, yaw: -14, pitch: 9, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      hud: { banner: { text: "MAYOR OAK'S LAW: DO NOT HIT!", color: "#ff5548" } },
      impacts: [{ at: 0.56, amp: 0.14, dur: 0.2 }],
      subjects: [subActor("mayor"), subProp("rule-sign", [0, 1.0, 0], [1.2, 1.7, 0.4])],
      note: "Mayor Oak marches fast up beside the road and plants a crimson NO-SLIME sign straight into the cobbles with dust burst!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.street, -0.95, 0, 1.0), on(PLACE.street, -0.25, 0, 2.2), t, 0, 0.52);
        const slam = ease(ramp(t, 0.42, 0.62));
        return (
          <>
            <group key="mayor" position={w.position}>
              <MayorOak
                rotationY={w.moving ? w.rotationY : 0.45}
                animation={w.moving ? "run" : "idle"}
                animDistance={w.animDistance * 1.15}
                pose={w.moving ? undefined : reachGrabPose(ramp(t, 0.48, 0.95), false)}
                face="angry"
                time={fastClock(t)}
              />
            </group>
            <group key="rule-sign" position={on(PLACE.street, 0.9, (1 - slam) * 0.95, 2.15)}>
              <NoSlimeSign rotationY={-0.25} scale={1.15} />
            </group>
            {slam > 0.7 ? <Puffs position={on(PLACE.street, 0.9, 0.15, 2.15)} color="#d8d4c8" count={8} size={0.16} /> : null}
            <Player who={2} position={on(PLACE.street, -2.0, 0, 0.5 + t * 1.2)} rotationY={0.4} animation="walk" animDistance={t * 1.4} face="uneasy" time={fastClock(t)} />
          </>
        );
      },
    },
    {
      cue: "1.rule",
      cut: 1.0,
      ...cam.front({ actor: on(PLACE.street, -0.2, 0, 2.2), facing: 0.15, dist: 6.0, to: 5.2, side: -16, pitch: 4, fov: 46, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("mayor-cu")],
      note: "Low-angle authoritative push on Mayor Oak stepping forward jabbing his finger toward camera beneath his oak top hat!",
      stage: (t) => {
        const step = moveBetween(on(PLACE.street, -0.25, 0, 2.0), on(PLACE.street, -0.15, 0, 2.4), t, 0, 0.45);
        return (
          <>
            <group key="mayor-cu" position={step.position}>
              <MayorOak rotationY={0.18} animation={step.moving ? "walk" : "point"} animDistance={step.animDistance} face="angry" time={fastClock(t, 2.2)} />
            </group>
            <NoSlimeSign position={on(PLACE.street, 0.95, 0, 2.15)} rotationY={-0.25} scale={1.15} />
            <Bubble text="NO HITTING!" dark position={on(PLACE.street, -0.15, 2.55, 2.4)} scale={0.44 * pop(t, 0.05)} />
          </>
        );
      },
    },

    // ---- 1.broom (2.07s) -> 2 cuts: Holt sprints in winding broom HIGH overhead -> VERTICAL downward swat smash! ----
    {
      cue: "1.broom",
      ...cam.push({ on: on(PLACE.forge, -0.35, 1.05, -1.4), dist: 9.6, to: 8.2, yaw: 14, pitch: 10, fov: 50 }),
      zone: "forge",
      look: "warm-room",
      hud: { clock: "LAST YEAR · FLASHBACK" },
      subjects: [subActor("holt-charge"), subProp("flash-slime-a", [0, 0.7, 0], [1.4, 1.4, 1.4])],
      note: "Flashback sprint: Blacksmith Holt charges briskly straight at the intruding slime winding his wooden broom high overhead!",
      stage: (t) => {
        const slimePos = on(PLACE.forge, 0.55, 0, -1.4);
        const wh = moveBetween(on(PLACE.forge, -1.65, 0, -1.4), on(PLACE.forge, -0.65, 0, -1.4), t, 0, 0.65);
        const wind = ramp(t, 0.62, 1.02) * 0.34;
        return (
          <>
            <group key="holt-charge" position={wh.position}>
              <BlacksmithHolt
                rotationY={wh.moving ? wh.rotationY : faceTo(wh.position, slimePos)}
                animation={wh.moving ? "run" : "idle"}
                animDistance={wh.animDistance * 1.2}
                pose={wh.moving ? undefined : chopPose(wind)}
                face="angry"
                time={fastClock(t)}
              >
                <HeldBroom scale={1.08} />
              </BlacksmithHolt>
            </group>
            <group key="flash-slime-a" position={slimePos}>
              <SlimeCube size={1.38} rotationY={-Math.PI / 2} hopHeight={0.35} hopSpeed={4.6} time={t} mood="curious" />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.broom",
      cut: 1.02,
      ...cam.push({ on: on(PLACE.forge, 0.05, 1.0, -1.4), dist: 9.8, to: 8.6, yaw: -16, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "forge",
      look: "warm-room",
      impacts: [{ at: 0.34, amp: 0.16, dur: 0.24 }],
      subjects: [subActor("holt-swat"), subProp("flash-slime-b", [0, 0.7, 0], [1.4, 1.4, 1.4])],
      note: "FULL-BODY VERTICAL BROOM SWAT: Holt drives arm & torso straight down in the vertical Y-Z plane flattening the slime with green puffs!",
      stage: (t) => {
        const holtPos = on(PLACE.forge, -0.65, 0, -1.4);
        const slimePos = on(PLACE.forge, 0.55, 0, -1.4);
        const swingP = 0.30 + ramp(t, 0, 0.72) * 0.70;
        const hit = ease(ramp(t, 0.28, 0.48));
        return (
          <>
            <group key="holt-swat" position={holtPos}>
              <BlacksmithHolt rotationY={faceTo(holtPos, slimePos)} pose={chopPose(swingP)} face="angry">
                <HeldBroom scale={1.08} />
              </BlacksmithHolt>
            </group>
            <group key="flash-slime-b" position={on(PLACE.forge, 0.55 + hit * 0.25, 0, -1.4)}>
              <SlimeCube size={1.38} rotationY={-Math.PI / 2} hopHeight={0} squish={hit * 0.85} time={t} mood="angry" />
            </group>
            {hit > 0.3 ? <Puffs position={on(PLACE.forge, 0.55, 0.9, -1.4)} color="#7dff4d" count={10} size={0.22} /> : null}
          </>
        );
      },
    },

    // ---- 1.split (2.60s) -> 2 cuts: explosive 1->4 pop with shake -> close-up Holt recoiling as 4 cubes bounce! ----
    {
      cue: "1.split",
      ...cam.push({ on: on(PLACE.forge, 0.1, 1.0, -1.4), dist: 10.6, to: 9.2, yaw: 18, pitch: 12, fov: 50 }),
      zone: "forge",
      look: "warm-room",
      hud: { banner: { text: "POP! 1 → 4 CUBES!", color: "#6ee841" } },
      impacts: [{ at: 0.14, amp: 0.18, dur: 0.28 }],
      subjects: [subProp("s1", [0, 0.5, 0], [0.95, 0.95, 0.95]), subProp("s2", [0, 0.5, 0], [0.95, 0.95, 0.95]), subActor("holt")],
      note: "BOOM! One squashed slime rockets apart into four wildly bouncing green cubes inside Holt's forge!",
      stage: (t) => {
        const burst = ease(ramp(t, 0.04, 0.65));
        const arc = Math.sin(burst * Math.PI) * 1.1;
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -0.95 - burst * 0.45, 0, -1.1)}>
              <BlacksmithHolt rotationY={0.85} pose={shockRecoilPose(t * 1.2)} face="wow" />
            </group>
            <group key="s1" position={on(PLACE.forge, 0.35 + burst * 0.5, arc, -2.0 - burst * 0.3)}>
              <SlimeCube size={0.94} hopHeight={0.55} hopSpeed={6.2} phase={0.1} time={t} mood="angry" />
            </group>
            <group key="s2" position={on(PLACE.forge, 0.45 + burst * 0.75, arc, -0.6 + burst * 0.4)}>
              <SlimeCube size={0.94} hopHeight={0.62} hopSpeed={6.6} phase={1.4} time={t} mood="happy" />
            </group>
            <SlimeCube position={on(PLACE.forge, 1.25 + burst * 0.5, arc * 0.8, -1.9)} size={0.9} hopHeight={0.58} hopSpeed={6.0} phase={2.6} time={t} mood="curious" />
            <SlimeCube position={on(PLACE.forge, 1.45 + burst * 0.4, arc * 0.9, -1.1)} size={0.9} hopHeight={0.65} hopSpeed={6.8} phase={3.8} time={t} mood="angry" />
            <Puffs position={on(PLACE.forge, 0.6, 0.95, -1.4)} color="#7dff4d" count={14} size={0.24} />
          </>
        );
      },
    },
    {
      cue: "1.split",
      cut: 1.3,
      ...cam.front({ actor: on(PLACE.forge, -1.2, 0, -0.8), facing: 0.4, dist: 6.2, to: 5.2, side: -18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "warm-room",
      subjects: [subActor("holt-split-cu")],
      note: "Close-up reaction: Holt staggers back panicking as glowing green cubes bounce wildly across the forge foreground!",
      stage: (t) => {
        const back = moveBetween(on(PLACE.forge, -1.0, 0, -1.0), on(PLACE.forge, -1.35, 0, -0.45), t, 0, 0.8);
        return (
          <>
            <group key="holt-split-cu" position={back.position}>
              <BlacksmithHolt rotationY={0.55} animation="panic" face="wow" time={fastClock(t, 2.3)} />
            </group>
            <SlimeCube position={on(PLACE.forge, 0.1, 0, -0.3 + t * 0.7)} size={0.92} hopHeight={0.75} hopSpeed={6.8} phase={0.4} time={t} mood="happy" />
            <SlimeCube position={on(PLACE.forge, 0.85, 0, -1.5)} size={0.92} hopHeight={0.68} hopSpeed={6.2} phase={2.0} time={t} mood="angry" />
          </>
        );
      },
    },

    // ---- 1.own (2.33s) -> 2 cuts: high boulevard crane -> low hero street angle of giant slimes owning town ----
    {
      cue: "1.own",
      ...cam.streetOverview({
        from: on(PLACE.street, 0, 0, 12.2),
        to: on(PLACE.street, 0, 0, 9.6),
        on: on(PLACE.street, 0, 1.0, 0.8),
        onTo: on(PLACE.street, 0, 1.0, 2.0),
        height: 4.4,
        fov: 50,
      }),
      zone: "street",
      look: "overworld-day",
      subjects: [subProp("boss-a", [0, 0.92, 0], [1.8, 1.8, 1.8]), subProp("boss-b", [0, 0.8, 0], [1.55, 1.55, 1.55])],
      note: "Dynamic boulevard crane: giant slimes bounce confidently down the center road while townspeople hug cottage walls!",
      stage: (t) => {
        const flee = moveBetween(on(PLACE.street, -2.2, 0, 4.0), on(PLACE.street, -2.3, 0, 0.6), t, 0, 1.15);
        return (
          <>
            <group key="boss-a" position={on(PLACE.street, -0.55, 0, 3.0 - t * 1.2)}>
              <SlimeCube size={1.8} hopHeight={0.72} hopSpeed={4.2} phase={0.2} time={t} mood="happy" />
            </group>
            <group key="boss-b" position={on(PLACE.street, 0.85, 0, -1.4 + t * 1.3)}>
              <SlimeCube size={1.55} hopHeight={0.62} hopSpeed={4.6} phase={1.9} time={t} mood="curious" />
            </group>
            <Player who={2} position={flee.position} rotationY={flee.rotationY} animation={flee.moving ? "run" : "idle"} animDistance={flee.animDistance * 1.15} face="uneasy" time={fastClock(t)} />
            <Player who={7} position={on(PLACE.street, 2.3, 0, 0.5)} rotationY={-1.0} animation="cower" face="fear" time={fastClock(t, 2.0, 0.5)} />
          </>
        );
      },
    },
    {
      cue: "1.own",
      cut: 1.16,
      ...cam.push({ on: on(PLACE.street, 0.0, 1.1, 1.2), dist: 8.0, to: 6.6, yaw: -14, pitch: -4, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      impacts: [{ at: 0.45, amp: 0.1, dur: 0.16 }],
      subjects: [subProp("boss-low", [0, 0.95, 0], [1.85, 1.85, 1.85])],
      note: "Low imposing upward angle as a huge green slime hops straight down the street while villagers cower on both curbs!",
      stage: (t) => (
        <>
          <group key="boss-low" position={on(PLACE.street, 0.0, 0, 0.3 + t * 1.2)}>
            <SlimeCube size={1.85} hopHeight={0.68} hopSpeed={4.6} time={t} mood="happy" />
          </group>
          <Player who={6} position={on(PLACE.street, -2.0, 0, 1.8)} rotationY={0.85} animation="cower" face="fear" time={fastClock(t, 2.1)} />
          <Player who={9} position={on(PLACE.street, 2.0, 0, 1.4)} rotationY={-0.85} animation="scared" face="wow" time={fastClock(t, 2.1, 0.4)} />
        </>
      ),
    },

    // ---- 1.bench (2.10s) -> 2 cuts: kid jogs briskly to bench -> comedy reveal of fat sleepy slime hogging bench! ----
    {
      cue: "1.bench",
      ...cam.push({ on: on(PLACE.street, -0.1, 1.0, -6.3), dist: 9.6, to: 8.2, yaw: -14, pitch: 10, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("kid-run"), subProp("bench-slime-a", [0, 0.8, 0], [1.55, 1.55, 1.55])],
      note: "Kid sprints briskly up to the morning school bench and skids to a stop staring at the sleepy slime!",
      stage: (t) => {
        const wk = moveBetween(on(PLACE.street, -1.7, 0, -5.6), on(PLACE.street, -0.8, 0, -6.0), t, 0, 0.65);
        return (
          <>
            <SchoolBench position={on(PLACE.street, 0.55, 0, -6.9)} />
            <group key="bench-slime-a" position={on(PLACE.street, 0.55, 0.56, -6.85)}>
              <SlimeCube size={1.55} hopHeight={0.08} hopSpeed={2.2} squish={0.22} time={t} mood="sleepy" />
            </group>
            <group key="kid-run" position={wk.position}>
              <Player who={8} rotationY={wk.moving ? wk.rotationY : 0.4} animation={wk.moving ? "run" : "shrug"} animDistance={wk.animDistance * 1.15} face="frown" time={fastClock(t)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.bench",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.street, -0.05, 1.0, -6.3), dist: 8.2, to: 6.9, yaw: 16, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("kid-cu"), subProp("bench-slime-b", [0, 0.8, 0], [1.55, 1.55, 1.55])],
      note: "Tight comedic beat: kid hops annoyed beside the snoring wobbly slime sprawled across the entire bench!",
      stage: (t) => (
        <>
          <SchoolBench position={on(PLACE.street, 0.55, 0, -6.9)} />
          <group key="bench-slime-b" position={on(PLACE.street, 0.55, 0.56 + Math.sin(t * 5) * 0.06, -6.85)}>
            <SlimeCube size={1.55} hopHeight={0.06} hopSpeed={2.0} squish={0.24} time={t} mood="sleepy" />
          </group>
          <group key="kid-cu" position={on(PLACE.street, -0.8, Math.abs(Math.sin(t * 6)) * 0.14, -6.0)}>
            <Player who={8} rotationY={0.35} animation="shrug" face="frown" time={fastClock(t, 2.2)} />
          </group>
          <Bubble text="EVERY MORNING!" dark position={on(PLACE.street, -0.8, 2.35, -6.0)} scale={0.38 * pop(t, 0.06)} />
        </>
      ),
    },

    // ---- 1.market (2.10s) -> 2 cuts: mid-air slime dive -> SPLAT impact shake squashing 6 melons flat! ----
    {
      cue: "1.market",
      ...cam.push({ on: on(PLACE.street, -0.3, 1.35, 5.2), dist: 8.6, to: 7.4, yaw: 18, pitch: 12, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subProp("melon-slime-air", [0, 0.78, 0], [1.55, 1.55, 1.55]), subProp("melons-pre", [0, 0.4, 0], [1.5, 0.85, 1.0])],
      note: "Mid-air comic anticipation: heavy green slime arches high overhead straight above six pristine striped melons as the farmer gasps!",
      stage: (t) => {
        const drop = ease(ramp(t, 0.0, 1.0));
        const yAir = 2.0 - drop * 1.15;
        return (
          <>
            <group key="melons-pre" position={on(PLACE.street, -0.3, 0, 5.2)}>
              <MelonStack squashed={0} />
            </group>
            <group key="melon-slime-air" position={on(PLACE.street, -0.3, yAir, 5.2)}>
              <SlimeCube size={1.55} hopHeight={0} time={t} mood="happy" />
            </group>
            <Player who={5} position={on(PLACE.street, -1.9, 0, 4.8)} rotationY={1.1} pose={shockRecoilPose(t * 1.3)} face="wow" />
            <Villager robe={ROBE.farmer} position={on(PLACE.street, 1.6, 0, 4.5)} rotationY={-0.9} lean={0.32} />
          </>
        );
      },
    },
    {
      cue: "1.market",
      cut: 1.02,
      ...cam.push({ on: on(PLACE.street, -0.3, 0.95, 5.2), dist: 7.4, to: 6.2, yaw: -18, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      hud: { banner: { text: "6 MELONS SQUASHED!", color: "#ff5548" } },
      impacts: [{ at: 0.12, amp: 0.18, dur: 0.25 }],
      subjects: [subProp("melon-slime-hit", [0, 0.78, 0], [1.55, 1.55, 1.55]), subProp("melons-flat", [0, 0.4, 0], [1.5, 0.85, 1.0])],
      note: "SPLAT!! Heavy impact shake as slime pancakes all 6 melons into red juice puffs while farmer panics!",
      stage: (t) => {
        const land = ease(ramp(t, 0.0, 0.24));
        return (
          <>
            <group key="melons-flat" position={on(PLACE.street, -0.3, 0, 5.2)}>
              <MelonStack squashed={land} />
            </group>
            <group key="melon-slime-hit" position={on(PLACE.street, -0.3, (1 - land) * 0.85 + 0.1, 5.2)}>
              <SlimeCube size={1.55} hopHeight={0} squish={0.42 * land} time={t} mood="happy" />
            </group>
            <Puffs position={on(PLACE.street, -0.3, 0.4, 5.2)} color="#e84855" count={12} size={0.22} />
            <Player who={5} position={on(PLACE.street, -1.9, 0, 4.8)} rotationY={1.1} animation="panic" face="angry" time={fastClock(t, 2.2)} />
          </>
        );
      },
    },

    // ---- 1.wait (1.73s) -> crisp snappy street crossing cut ----
    {
      cue: "1.wait",
      ...cam.push({ on: on(PLACE.street, 0, 1.0, 0.4), dist: 10.6, to: 9.2, yaw: -14, pitch: 10, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("w1"), subActor("w2"), subProp("cross-slime", [0, 0.7, 0], [1.35, 1.35, 1.35])],
      note: "Impatient villagers shrug & watch an unbothered green slime bounce straight across the plank road!",
      stage: (t) => {
        const cross = ease(ramp(t, 0, 1.65));
        const sx = -1.0 + cross * 2.0;
        return (
          <>
            <group key="w1" position={on(PLACE.street, -1.35, 0, 0.8)}>
              <Player who={6} rotationY={0.7} animation="shrug" lookAt={on(PLACE.street, sx, 0.7, -0.2)} face="uneasy" time={fastClock(t, 1.8)} />
            </group>
            <group key="w2" position={on(PLACE.street, 1.35, 0, 0.8)}>
              <Player who={9} rotationY={-0.7} animation="lookAround" lookAt={on(PLACE.street, sx, 0.7, -0.2)} face="frown" time={fastClock(t, 1.9, 0.4)} />
            </group>
            <group key="cross-slime" position={on(PLACE.street, sx, 0, -0.2)}>
              <SlimeCube size={1.38} rotationY={Math.PI / 2} hopHeight={0.55} hopSpeed={4.8} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },

    // ---- 2.sam (2.57s) -> 2 cuts: energetic tracking jog past forge -> 3/4 front close-up spotting the tiny slime! ----
    {
      cue: "2.sam",
      ...cam.track({ from: on(PLACE.forge, -2.0, 0, 0.6), to: on(PLACE.forge, 0.2, 0, 2.8), sideDist: 5.2, side: 1, height: 1.55, lead: 1.4, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      hud: { clock: "HOLT'S FORGE · EVERY DAY" },
      subjects: [subActor("sam")],
      note: "Brisk tracking shot: Sam jogs energetically past Blacksmith Holt's stonebrick forge yard while Holt hammers near the furnace!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, -2.0, 0, 0.6), on(PLACE.forge, 0.2, 0, 2.8), t, 0, 1.22);
        return (
          <>
            <group key="sam" position={w.position}>
              <Sam rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.15} face="smile" time={fastClock(t)} />
            </group>
            <BlacksmithHolt position={on(PLACE.forge, 1.0, 0, -1.8)} rotationY={-0.4} animation="idle" face="frown" time={fastClock(t, 1.6)} />
            <SlimeCube position={on(PLACE.forge, -2.4, 0, -1.7)} size={0.52} hopHeight={0.34} hopSpeed={5.8} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "2.sam",
      cut: 1.28,
      ...cam.front({ actor: on(PLACE.forge, 0.2, 0, 2.8), facing: 0.2, dist: 6.2, to: 5.3, side: -18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("sam-intro-cu")],
      note: "Hero intro close-up: Sam spots movement by Holt's fence and whips his head left with a curious '?' pop!",
      stage: (t) => {
        const st = moveBetween(on(PLACE.forge, 0.2, 0, 2.6), on(PLACE.forge, 0.05, 0, 3.0), t, 0, 0.5);
        return (
          <>
            <group key="sam-intro-cu" position={st.position}>
              <Sam rotationY={0.2} animation={st.moving ? "walk" : "lookAround"} animDistance={st.animDistance} lookAt={on(PLACE.forge, -2.3, 0.35, -1.7)} face="wow" time={fastClock(t, 2.0)} />
            </group>
            <Bubble text="HUH?!" dark position={on(PLACE.forge, 0.05, 2.38, 3.0)} scale={0.44 * pop(t, 0.18)} />
            <BlacksmithHolt position={on(PLACE.forge, 1.0, 0, -1.8)} rotationY={-0.3} animation="idle" face="frown" time={fastClock(t)} />
          </>
        );
      },
    },

    // ---- 2.tiny (2.43s) -> 2 cuts: HERO CLOSE-UP on adorable shoebox slime by fence -> front-3/4 Sam crouching face-visible! ----
    {
      cue: "2.tiny",
      ...cam.push({ on: on(PLACE.forge, -2.0, 0.45, -1.55), dist: 5.4, to: 4.3, yaw: 18, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "TINY SHOEBOX SLIME!", color: "#6ee841" } },
      subjects: [subProp("tiny-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Unmistakable low close-up on the adorable tiny shoebox-sized green slime bouncing happily right beside Holt's oak fence!",
      stage: (t) => (
        <>
          <group key="tiny-slime" position={on(PLACE.forge, -2.15, Math.abs(Math.sin(t * 7.2)) * 0.42, -1.65)}>
            <SlimeCube size={0.54} rotationY={0.35} hopHeight={0.1} hopSpeed={7.2} time={t} mood="happy" />
          </group>
          <Puffs position={on(PLACE.forge, -2.15, 0.15, -1.65)} color="#9dff75" count={6} size={0.14} />
          <Sam position={on(PLACE.forge, -0.5, 0, -0.5)} rotationY={-0.7} animation="lookAround" face="smile" time={fastClock(t)} />
        </>
      ),
    },
    {
      cue: "2.tiny",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.forge, -1.65, 0.85, -1.25), dist: 7.0, to: 5.9, yaw: -24, pitch: 9, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("sam-crouch"), subProp("tiny-slime-cu", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Front-3/4 heartwarming crouch: Sam's smiling face clearly visible as he kneels down reaching gently toward the tiny slime!",
      stage: (t) => {
        const samPos = on(PLACE.forge, -1.2, 0, -1.35);
        const tinyPos = on(PLACE.forge, -2.15, 0, -1.15);
        return (
          <>
            <group key="sam-crouch" position={samPos}>
              <Sam rotationY={faceTo(samPos, tinyPos)} pose={quickCrouchPose(ramp(t, 0, 0.28), true)} face="grin" />
            </group>
            <group key="tiny-slime-cu" position={on(PLACE.forge, -2.15, Math.abs(Math.sin(t * 6.8)) * 0.36, -1.15)}>
              <SlimeCube size={0.54} rotationY={faceTo(tinyPos, samPos)} hopHeight={0.12} hopSpeed={6.8} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },

    // ---- 2.holt (2.07s) -> 2 cuts: Holt charges out guarding fence -> intimidating glare + STAY BACK! bubble! ----
    {
      cue: "2.holt",
      ...cam.push({ on: on(PLACE.forge, 0.1, 1.1, -1.2), dist: 7.6, to: 6.4, yaw: -36, pitch: 9, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "HOLT GUARDS THE FENCE!", color: "#ff9f43" } },
      subjects: [subActor("holt-march")],
      note: "Blacksmith Holt strides briskly out from his smithy waving onlookers off his fence yard!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, 0.75, 0, -2.2), on(PLACE.forge, -0.1, 0, -0.6), t, 0, 0.92);
        return (
          <>
            <group key="holt-march" position={w.position}>
              <BlacksmithHolt rotationY={w.rotationY} animation={w.moving ? "run" : "point"} animDistance={w.animDistance * 1.15} face="angry" time={fastClock(t, 2.2)} />
            </group>
            <SlimeCube position={on(PLACE.forge, -2.3, 0, -1.7)} size={0.54} hopHeight={0.32} hopSpeed={5.8} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "2.holt",
      cut: 1.02,
      ...cam.front({ actor: on(PLACE.forge, -0.1, 0, -0.6), facing: 0.15, dist: 6.0, to: 5.1, side: -18, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("holt-glare")],
      note: "Intimidating push-in: Holt scowls under heavy brows jabbing his finger with a bold STAY BACK! warning!",
      stage: (t) => {
        const st = moveBetween(on(PLACE.forge, -0.1, 0, -0.75), on(PLACE.forge, -0.1, 0, -0.35), t, 0, 0.45);
        return (
          <>
            <group key="holt-glare" position={st.position}>
              <BlacksmithHolt rotationY={0.18} animation={st.moving ? "walk" : "point"} animDistance={st.animDistance} face="angry" time={fastClock(t, 2.2)} />
            </group>
            <Bubble text="STAY BACK!" dark position={on(PLACE.forge, -0.1, 2.48, -0.35)} scale={0.46 * pop(t, 0.08)} />
          </>
        );
      },
    },

    // ---- 2.sword (1.73s) -> 2 LASER-FOCUSED CLUE CUTS: MACRO HERO INSERT ON GREEN-SCUFFED SWORD -> Sam wide-eyed "?" reaction! ----
    {
      cue: "2.sword",
      ...cam.push({ on: on(PLACE.forge, -0.55, 1.9, -4.22), dist: 3.6, to: 2.75, yaw: 24, pitch: 3, fov: 44, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "CLUE: GREEN SLIME SCUFFS!", color: "#6ee841" } },
      subjects: [subProp("wall-sword", [0, 0.3, 0], [0.55, 1.15, 0.3])],
      note: "EXACT MACRO HERO INSERT: fills the phone screen with Holt's wooden sword covered in bright glowing neon-green slime scuffs!",
      stage: (t) => (
        <>
          <group key="wall-sword" position={on(PLACE.forge, -0.55, 1.78 + Math.sin(t * 6) * 0.03, -4.22)} rotation={[0, 0, 0.14]}>
            <WoodenSword scale={1.95} scuffed />
          </group>
          <Puffs position={on(PLACE.forge, -0.55, 2.15, -4.1)} color="#7dff4d" count={8} size={0.14} />
        </>
      ),
    },
    {
      cue: "2.sword",
      cut: 0.88,
      ...cam.front({ actor: on(PLACE.forge, 0.45, 0, -2.0), facing: 0.12, dist: 5.8, to: 5.0, side: 18, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "WHY DOES HOLT HAVE SLIME ON IT?!", color: "#ffe45e" } },
      subjects: [subActor("sam-clue")],
      note: "Whip-cut onto Sam stepping back wide-eyed with a popping 'WAIT... WHY?!' bubble connecting the mystery!",
      stage: (t) => (
        <>
          <group key="sam-clue" position={on(PLACE.forge, 0.45, Math.abs(Math.sin(t * 5)) * 0.06, -2.0)}>
            <Sam rotationY={0.14} animation="lookAround" face="wow" time={fastClock(t, 2.2)} />
          </group>
          <Bubble text="WAIT... WHY?!" dark position={on(PLACE.forge, 0.45, 2.42, -2.0)} scale={0.44 * pop(t, 0.05)} />
          <group position={on(PLACE.forge, -0.55, 1.78, -4.22)} rotation={[0, 0, 0.14]}>
            <WoodenSword scale={1.65} scuffed />
          </group>
        </>
      ),
    },

    // ---- 2.warn (3.53s!) -> 3 CRISP SUB-CUTS! (Kai sprint -> Kai yell close-up -> Tiny slime hopping straight for Sam's sneaker!) ----
    {
      cue: "2.warn",
      ...cam.push({ on: on(PLACE.forge, 0.1, 1.05, 1.3), dist: 9.2, to: 7.8, yaw: 18, pitch: 10, fov: 50 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("kai-sprint"), subActor("sam-wait")],
      note: "Cut 1: Kai sprints full-speed across the forge yard waving frantically straight toward Sam!",
      stage: (t) => {
        const wk = moveBetween(on(PLACE.forge, 1.7, 0, 1.8), on(PLACE.forge, 0.55, 0, 1.2), t, 0, 0.95);
        return (
          <>
            <group key="sam-wait" position={on(PLACE.forge, -0.85, 0, 1.2)}>
              <Sam rotationY={0.75} animation="idle" lookAt={wk.position} face="wow" time={fastClock(t)} />
            </group>
            <group key="kai-sprint" position={wk.position}>
              <Player who={2} rotationY={wk.moving ? wk.rotationY : -0.75} animation={wk.moving ? "run" : "point"} animDistance={wk.animDistance * 1.25} face="fear" time={fastClock(t, 2.2)} />
            </group>
            <SlimeCube position={on(PLACE.forge, -2.3, 0, -1.7)} size={0.54} hopHeight={0.35} hopSpeed={6.0} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "2.warn",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.forge, -0.15, 1.1, 1.2), dist: 7.6, to: 6.4, yaw: -16, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("kai-yell"), subActor("sam-grabbed")],
      note: "Cut 2: Tight reaction angle as Kai waves frantically shouting BACK OFF SAM while Sam recoils!",
      stage: (t) => (
        <>
          <group key="kai-yell" position={on(PLACE.forge, 0.55, Math.abs(Math.sin(t * 7)) * 0.14, 1.2)}>
            <Player who={2} rotationY={-0.55} animation="panic" face="fear" time={fastClock(t, 2.4)} />
          </group>
          <group key="sam-grabbed" position={on(PLACE.forge, -0.85, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.14, 1.2)}>
            <Sam rotationY={0.65} pose={shockRecoilPose(t * 1.2)} face="wow" />
          </group>
          <Bubble text="DON'T TOUCH IT!" dark position={on(PLACE.forge, 0.55, 2.45, 1.2)} scale={0.44 * pop(t, 0.05)} />
        </>
      ),
    },
    {
      cue: "2.warn",
      cut: 2.32,
      ...cam.push({ on: on(PLACE.forge, 0.05, 0.85, 1.4), dist: 8.2, to: 6.8, yaw: 24, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "TINY SLIME INCOMING!", color: "#ffe45e" } },
      subjects: [subActor("sam-stepback"), subProp("incoming-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Cut 3 tension lead-in: the tiny green slime hops straight across the yard right toward Sam's sneakers!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.forge, -0.85, 0, 1.2), on(PLACE.forge, -0.55, 0, 1.45), t, 0, 0.9);
        const hop = ease(ramp(t, 0, 1.1));
        return (
          <>
            <group key="sam-stepback" position={ws.position}>
              <Sam rotationY={0.55} animation={ws.moving ? "walk" : "idle"} animDistance={ws.animDistance * 1.15} face="wow" time={fastClock(t, 2.0)} />
            </group>
            <group key="incoming-slime" position={on(PLACE.forge, 0.95 - hop * 0.65, Math.abs(Math.sin(t * 7.4)) * 0.45, 1.48)}>
              <SlimeCube size={0.54} rotationY={-Math.PI / 2} hopHeight={0.1} hopSpeed={7.4} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },
  ],
});
