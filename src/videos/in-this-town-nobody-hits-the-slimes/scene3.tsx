import type React from "react";
import {
  BlacksmithHolt,
  Block,
  Bubble,
  HayWagon,
  HeldWoodenSword,
  IronBucket,
  MayorOak,
  OrangeCarrot,
  PLACE,
  Player,
  Puffs,
  Sam,
  SlimeCube,
  SubscribeSign,
  WoodenSword,
  cam,
  chopPose,
  clamp01,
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
  tossPose,
} from "./kit";

/**
 * Film 1 Scene 3 (16 cues -> 32 blazing-fast multi-angle sub-cuts!):
 * - Physical 3-cut Wall-Rack Sword Grab (ZERO teleporting!)
 * - 3-cut Heroic VERTICAL Overhead King Slime Smash (ZERO sideways swings, ZERO well-roof clip!)
 * - 2-cut VERTICAL Left & Right Medium Slime Combo Smashes (3/4 front-side action angles!)
 * - 8-Tiny-Slime Burst + Full Water Rescue + Holt Carrot Toss + Iconic 3D Subscribe!
 * Cues: 4.clue .. 5.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Breaking The Bad Rule",
  shots: [
    // ---- 4.clue (2.23s) -> 2 cuts: whip flashback to wall sword -> macro close-up on glowing green scuffs! ----
    {
      cue: "4.clue",
      ...cam.push({ on: on(PLACE.forge, -0.6, 1.72, -4.15), dist: 5.2, to: 3.6, yaw: 18, pitch: 4, fov: 44, ease: "outExpo" }),
      zone: "forge",
      look: "warm-room",
      hud: { banner: { text: "THE GREEN SCUFFS!", color: "#6ee841" } },
      subjects: [subProp("clue-sword", [0, 0.3, 0], [0.55, 1.15, 0.3])],
      note: "Flashback whip-push straight into Holt's green-scuffed wooden sword mounted on the stonebrick smithy wall!",
      stage: (t) => (
        <group key="clue-sword" position={on(PLACE.forge, -0.6, 1.75 + Math.sin(t * 5) * 0.04, -4.22)} rotation={[0, 0, 0.22]}>
          <WoodenSword scale={1.65} scuffed />
        </group>
      ),
    },
    {
      cue: "4.clue",
      cut: 1.1,
      ...cam.push({ on: on(PLACE.forge, -0.6, 1.92, -4.2), dist: 3.6, to: 2.8, yaw: -12, pitch: 3, fov: 44, ease: "outExpo" }),
      zone: "forge",
      look: "warm-room",
      subjects: [subProp("clue-sword-cu", [0, 0.3, 0], [0.55, 1.15, 0.3])],
      note: "Macro detail push straight onto the glowing green slime scuffs gleaming along the oak blade!",
      stage: (t) => (
        <group key="clue-sword-cu" position={on(PLACE.forge, -0.6, 1.75 + Math.sin(t * 6) * 0.03, -4.22)} rotation={[0, 0, 0.22 + Math.sin(t * 4) * 0.04]}>
          <WoodenSword scale={1.65} scuffed />
          <Puffs position={[0, 0.55, 0.12]} color="#7dff4d" count={6} size={0.09} />
        </group>
      ),
    },

    // ---- 4.real (2.03s) -> 2 warm flashback cuts: Holt kneeling gently with tiny slime -> Holt smiling close-up! ----
    {
      cue: "4.real",
      ...cam.push({ on: on(PLACE.forge, -0.3, 0.9, -1.5), dist: 8.2, to: 7.0, yaw: -16, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "warm-room",
      hud: { banner: { text: "HOLT SHRANK THEM ON PURPOSE!", color: "#ffd84d" } },
      subjects: [subActor("holt"), subProp("shrunk-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Flashback reveal: Holt drops swiftly in quickCrouchPose smiling warmly as a harmless baby slime bounces happily!",
      stage: (t) => {
        const holtPos = on(PLACE.forge, -0.9, 0, -1.5);
        const slimePos = on(PLACE.forge, 0.35, 0, -1.4);
        return (
          <>
            <group key="holt" position={holtPos}>
              <BlacksmithHolt rotationY={faceTo(holtPos, slimePos)} pose={quickCrouchPose(ramp(t, 0, 0.28), false)} face="smile">
                <HeldWoodenSword scale={1.08} scuffed />
              </BlacksmithHolt>
            </group>
            <group key="shrunk-slime" position={on(PLACE.forge, 0.35, Math.abs(Math.sin(t * 6.4)) * 0.36, -1.4)}>
              <SlimeCube size={0.54} rotationY={faceTo(slimePos, holtPos)} hopHeight={0.12} hopSpeed={6.4} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.real",
      cut: 1.0,
      ...cam.front({ actor: on(PLACE.forge, -0.9, 0, -1.5), facing: 0.3, dist: 6.0, to: 5.1, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "warm-room",
      subjects: [subActor("holt-smile-cu")],
      note: "Warm close-up on Holt grinning proudly lifting his green-scuffed wooden sword!",
      stage: (t) => (
        <>
          <group key="holt-smile-cu" position={on(PLACE.forge, -0.9, Math.abs(Math.sin(t * 5)) * 0.1, -1.5)}>
            <BlacksmithHolt rotationY={0.35} animation="cheer" face="grin" time={fastClock(t, 1.9)}>
              <HeldWoodenSword scale={1.1} scuffed />
            </BlacksmithHolt>
          </group>
          <SlimeCube position={on(PLACE.forge, 0.35, 0, -1.4)} size={0.54} hopHeight={0.42} hopSpeed={6.4} time={t} mood="happy" />
        </>
      ),
    },

    // ---- 4.rule2 (2.33s) -> 2 determined hero cuts: Sam stands tall -> launch sprint toward forge! ----
    {
      cue: "4.rule2",
      ...cam.push({ on: on(PLACE.square, 0.0, 0.95, 2.25), dist: 7.4, to: 6.2, yaw: 16, pitch: 8, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "TINY SLIMES = ZERO DAMAGE!", color: "#4ce87a" } },
      subjects: [subActor("sam"), subProp("rule-tiny", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Eureka hero moment: Sam snaps upright pointing confidently while his tiny slime cheers beside his sneakers!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.square, -0.45, Math.abs(Math.sin(t * 5.5)) * 0.08, 2.2)}>
            <Sam rotationY={0.18} animation="point" face="brave" time={fastClock(t, 2.2)} />
          </group>
          <group key="rule-tiny" position={on(PLACE.square, 0.48, Math.abs(Math.sin(t * 6.8)) * 0.4, 2.35)}>
            <SlimeCube size={0.54} hopHeight={0.12} hopSpeed={6.8} time={t} mood="happy" />
          </group>
        </>
      ),
    },
    {
      cue: "4.rule2",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.square, -0.45, 1.05, 3.3), dist: 7.2, to: 6.0, yaw: -28, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("sam-launch")],
      note: "Hero sprint launch: Sam pivots fast and blasts off sprinting toward Holt's forge!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, -0.45, 0, 2.2), on(PLACE.square, -0.45, 0, 4.4), t, 0.1, 1.12);
        return (
          <group key="sam-launch" position={w.position}>
            <Sam rotationY={w.moving ? w.rotationY : 0.1} animation={w.moving ? "run" : "cheer"} animDistance={w.animDistance * 1.25} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 4.grab (2.20s!) -> 3 PHYSICAL MICRO-STORY SUB-CUTS! (ZERO TELEPORTING SWORD!!) ----
    // Cut 1 (0.00..0.72): OTS sprint straight to forge wall rack (camera in open yard clear of fence & furnace)!
    {
      cue: "4.grab",
      ...cam.push({ on: on(PLACE.forge, -0.6, 1.25, -2.5), dist: 8.6, to: 7.2, yaw: 24, pitch: 10, fov: 50 }),
      zone: "forge",
      look: "overworld-sunset",
      subjects: [subActor("sam-sprint-wall"), subProp("wall-rack-sword", [0, 0.3, 0], [0.55, 1.15, 0.3])],
      note: "Cut 1 (OTS behind action sprint): Sam sprints full-speed across the forge yard straight up to Holt's wall-mounted wooden sword!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, -0.6, 0, -0.4), on(PLACE.forge, -0.6, 0, -3.55), t, 0, 0.7);
        return (
          <>
            <group key="sam-sprint-wall" position={w.position}>
              <Sam rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.25} face="brave" time={fastClock(t, 2.3)} />
            </group>
            <group key="wall-rack-sword" position={on(PLACE.forge, -0.6, 1.72, -4.22)} rotation={[0, 0, 0.22]}>
              <WoodenSword scale={1.45} scuffed />
            </group>
          </>
        );
      },
    },
    // Cut 2 (0.72..1.45): Tight 3/4 side close-up from open +X yard — Sam physically reaches up onto wall hilt, grips at p=0.48, pulls off wall cleanly!
    {
      cue: "4.grab",
      cut: 0.72,
      ...cam.push({ on: on(PLACE.forge, -0.6, 1.15, -3.75), dist: 6.2, to: 5.2, yaw: 32, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-sunset",
      impacts: [{ at: 0.36, amp: 0.08, dur: 0.14 }],
      subjects: [subActor("sam-reach-wall")],
      note: "Cut 2 (OTS 3/4 side close-up, ZERO teleport!): Sam steps in reaching up with reachGrabPose, wraps his right fist directly around the wall hilt, and pulls it cleanly into his hand!",
      stage: (t) => {
        const p = ramp(t, 0.0, 0.70);
        const gripped = p >= 0.48;
        const step = moveBetween(on(PLACE.forge, -0.6, 0, -3.35), on(PLACE.forge, -0.6, 0, -3.62), t, 0, 0.22);
        const wallPos = on(PLACE.forge, -0.6, 1.72, -4.22);
        return (
          <>
            <group key="sam-reach-wall" position={step.position}>
              <Sam rotationY={faceTo(step.position, wallPos)} pose={reachGrabPose(p, true)} face="brave">
                {gripped ? <HeldWoodenSword scale={1.18} scuffed /> : null}
              </Sam>
            </group>
            {!gripped ? (
              <group position={wallPos} rotation={[0, 0, 0.22]}>
                <WoodenSword scale={1.42} scuffed />
              </group>
            ) : (
              <Puffs position={wallPos} color="#7dff4d" count={6} size={0.12} />
            )}
          </>
        );
      },
    },
    // Cut 3 (1.45..2.20): Hero spin & sprint charge holding vertical sword!
    {
      cue: "4.grab",
      cut: 1.45,
      ...cam.push({ on: on(PLACE.forge, -0.55, 1.05, -2.0), dist: 7.4, to: 6.2, yaw: -22, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-sunset",
      subjects: [subActor("sam-charge-out")],
      note: "Cut 3: Hero charge! Sam spins around gripping the scuffed wooden sword firmly and sprints back toward the square!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, -0.6, 0, -3.5), on(PLACE.forge, -0.5, 0, -0.8), t, 0, 0.72);
        return (
          <group key="sam-charge-out" position={w.position}>
            <Sam rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.25} face="brave" time={fastClock(t, 2.3)}>
              <HeldWoodenSword scale={1.18} scuffed />
            </Sam>
          </group>
        );
      },
    },

    // ---- 4.swing (2.17s!) -> 3 EPIC SUB-CUTS! (Mayor yelling STOP -> Sam overhead leap FACING King Slime -> VERTICAL OVERHEAD SMASH!!) ----
    // Cut 1 (0.00..0.68): Tight shocked close-up on Mayor Oak screaming STOP!
    {
      cue: "4.swing",
      ...cam.front({ actor: on(PLACE.square, -1.45, 0, 0.9), facing: 0.35, dist: 6.0, to: 5.1, side: -16, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("mayor-stop")],
      note: "Cut 1: Shocked cut on Mayor Oak lunging forward screaming STOP! while the giant King Slime looms behind!",
      stage: (t) => (
        <>
          <group key="mayor-stop" position={on(PLACE.square, -1.45, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.16, 0.9 + t * 0.25)}>
            <MayorOak rotationY={0.4} pose={shockRecoilPose(t * 1.8)} face="fear" />
          </group>
          <Bubble text="SAM, STOP!!" dark position={on(PLACE.square, -1.45, 2.55, 0.9)} scale={0.45 * pop(t, 0.04)} />
          <SlimeCube position={on(PLACE.square, 0, 0.85, -2.5)} size={2.65} hopHeight={0} time={t} mood="angry" crown />
        </>
      ),
    },
    // Cut 2 (0.68..1.38): Dynamic 3/4 side-front leap — Sam FACES King Slime (`faceTo`), stays clear of well roof (`z >= -0.65`), winds right arm HIGH OVERHEAD!
    {
      cue: "4.swing",
      cut: 0.68,
      ...cam.push({ on: on(PLACE.square, 0.35, 1.95, -1.85), dist: 13.0, to: 11.4, yaw: 58, pitch: 6, fov: 52 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("sam-leap"), subProp("king-leap-target", [0, 1.45, 0], [2.65, 3.0, 2.65])],
      note: "Cut 2 (ZERO sideways swing!): 3/4 side-front action leap — Sam faces crowned King Slime dead-on (`faceTo`) and launches skyward winding right arm HIGH OVERHEAD (`chopPose`)!",
      stage: (t) => {
        const leap = ease(ramp(t, 0, 0.68));
        const kingPos = on(PLACE.square, 0, 0.85, -2.5);
        // Path stays cleanly outside the well roof box (`z >= -0.65` and `x >= 1.25`)
        const samPos = on(PLACE.square, 1.9 - leap * 0.45, Math.sin(leap * Math.PI * 0.72) * 1.35, 0.35 - leap * 0.95);
        return (
          <>
            <group key="king-leap-target" position={kingPos}>
              <SlimeCube size={2.65} hopHeight={0} time={t} mood="angry" crown />
            </group>
            <group key="sam-leap" position={samPos}>
              <Sam rotationY={faceTo(samPos, kingPos)} pose={chopPose(leap * 0.36, true)} face="brave">
                <HeldWoodenSword scale={1.25} scuffed />
              </Sam>
            </group>
          </>
        );
      },
    },
    // Cut 3 (1.38..2.17): HEAVY VERTICAL OVERHEAD CLEAVE right down into King Slime + huge camera shake + green spark explosion!
    {
      cue: "4.swing",
      cut: 1.38,
      ...cam.push({ on: on(PLACE.square, 0.35, 1.95, -1.85), dist: 12.6, to: 11.0, yaw: 56, pitch: 8, fov: 52, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [{ at: 0.24, amp: 0.22, dur: 0.3 }],
      subjects: [subActor("sam-smash"), subProp("king-hit-target", [0, 1.45, 0], [2.65, 3.0, 2.65])],
      note: "Cut 3 (FULL VERTICAL CHOP!): Sam's right arm & torso SLAM STRAIGHT DOWN vertically (`armR: -2.92 -> -0.40`), cleaving cleanly into the crowned King Slime!",
      stage: (t) => {
        const swingP = 0.34 + ramp(t, 0, 0.58) * 0.66;
        const hit = ease(ramp(t, 0.18, 0.38));
        const kingPos = on(PLACE.square, 0, 0.85, -2.5);
        const samPos = on(PLACE.square, 1.48, Math.max(0.15, 1.15 - ease(ramp(t, 0, 0.65)) * 1.0), -0.62);
        return (
          <>
            <group key="king-hit-target" position={kingPos}>
              <SlimeCube size={2.65} hopHeight={0} squish={hit * 0.72} time={t} mood="angry" crown />
            </group>
            <group key="sam-smash" position={samPos}>
              <Sam rotationY={faceTo(samPos, kingPos)} pose={chopPose(swingP, true)} face="brave">
                <HeldWoodenSword scale={1.28} scuffed />
              </Sam>
            </group>
            {hit > 0.25 ? <Puffs position={on(PLACE.square, 0.4, 2.0, -2.1)} color="#7dff4d" count={16} size={0.3} /> : null}
          </>
        );
      },
    },

    // ---- 4.two (2.77s!) -> 2 cuts: explosive 1->2 split with shake -> Sam heroic combat landing! ----
    {
      cue: "4.two",
      ...cam.push({ on: on(PLACE.square, 0, 1.2, -0.2), dist: 12.2, to: 10.6, yaw: 24, pitch: 14, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "POP! 1 → 2 MEDIUM SLIMES!", color: "#6ee841" } },
      impacts: [{ at: 0.12, amp: 0.2, dur: 0.28 }],
      subjects: [subProp("med-l", [0, 0.7, 0], [1.35, 1.35, 1.35]), subProp("med-r", [0, 0.7, 0], [1.35, 1.35, 1.35]), subActor("sam")],
      note: "POP!! Giant King Slime explodes cleanly into TWO angry medium slimes flying left and right off the Stone Well!",
      stage: (t) => {
        const sp = ease(ramp(t, 0.04, 0.85));
        const arc = Math.sin(sp * Math.PI) * 1.4;
        return (
          <>
            <group key="med-l" position={on(PLACE.square, -0.35 - sp * 0.9, 0.75 * (1 - sp) + arc, -1.2 + sp * 1.1)}>
              <SlimeCube size={1.38} hopHeight={0.22} hopSpeed={4.8} phase={0.1} time={t} mood="angry" />
            </group>
            <group key="med-r" position={on(PLACE.square, 0.35 + sp * 0.9, 0.75 * (1 - sp) + arc, -1.2 + sp * 1.1)}>
              <SlimeCube size={1.38} hopHeight={0.22} hopSpeed={5.0} phase={1.3} time={t} mood="angry" />
            </group>
            <group key="sam" position={on(PLACE.square, 0, 0, 1.6)}>
              <Sam rotationY={0.2} pose={quickCrouchPose(1 - ease(ramp(t, 0.2, 0.8)), false)} face="brave">
                <HeldWoodenSword scale={1.18} scuffed />
              </Sam>
            </group>
            <Puffs position={on(PLACE.square, 0, 1.6, -1.5)} color="#7dff4d" count={18} size={0.32} />
          </>
        );
      },
    },
    {
      cue: "4.two",
      cut: 1.38,
      ...cam.front({ actor: on(PLACE.square, 0, 0, 1.6), facing: 0.15, dist: 6.0, to: 5.1, side: -18, pitch: 4, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("sam-ready-cu")],
      note: "Hero combat ready-stance: Sam steps forward fearless gripping his vertical scuffed sword while both medium slimes bounce behind!",
      stage: (t) => {
        const st = moveBetween(on(PLACE.square, 0, 0, 1.45), on(PLACE.square, 0, 0, 1.85), t, 0, 0.55);
        return (
          <>
            <group key="sam-ready-cu" position={st.position}>
              <Sam rotationY={0.12} animation={st.moving ? "walk" : "cheer"} animDistance={st.animDistance} face="brave" time={fastClock(t, 2.0)}>
                <HeldWoodenSword scale={1.2} scuffed />
              </Sam>
            </group>
            <SlimeCube position={on(PLACE.square, -1.5, 0, -0.2)} size={1.38} hopHeight={0.48} hopSpeed={5.2} time={t} mood="angry" />
            <SlimeCube position={on(PLACE.square, 1.5, 0, -0.2)} size={1.38} hopHeight={0.48} hopSpeed={5.4} phase={1.5} time={t} mood="angry" />
          </>
        );
      },
    },

    // ---- 4.worse (2.70s!) -> 2 panic reaction cuts! ----
    {
      cue: "4.worse",
      ...cam.push({ on: on(PLACE.square, 0, 1.15, 2.4), dist: 9.8, to: 8.4, yaw: -16, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "SAM, YOU MADE IT WORSE!", color: "#ff4b3e" } },
      subjects: [subActor("c1"), subActor("c2")],
      note: "Panicked townsfolk bolt forward throwing hands up screaming at Sam!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.55, 0, 1.7), on(PLACE.square, -0.95, 0, 2.8), t, 0, 0.85);
        const w2 = moveBetween(on(PLACE.square, 1.55, 0, 1.7), on(PLACE.square, 0.95, 0, 2.8), t, 0, 0.85);
        return (
          <>
            <group key="c1" position={w1.position}>
              <Player who={2} rotationY={w1.moving ? w1.rotationY : 0.35} animation={w1.moving ? "run" : "panic"} animDistance={w1.animDistance * 1.2} face="fear" time={fastClock(t, 2.4)} />
            </group>
            <group key="c2" position={w2.position}>
              <Player who={7} rotationY={w2.moving ? w2.rotationY : -0.35} animation={w2.moving ? "run" : "panic"} animDistance={w2.animDistance * 1.2} face="wow" time={fastClock(t, 2.4, 0.5)} />
            </group>
            <SlimeCube position={on(PLACE.square, -1.8, 0, -0.3)} size={1.38} hopHeight={0.55} hopSpeed={5.2} time={t} mood="angry" />
            <SlimeCube position={on(PLACE.square, 1.8, 0, -0.3)} size={1.38} hopHeight={0.55} hopSpeed={5.4} phase={1.5} time={t} mood="angry" />
          </>
        );
      },
    },
    {
      cue: "4.worse",
      cut: 1.35,
      ...cam.front({ actor: on(PLACE.square, -0.95, 0, 2.8), facing: 0.25, dist: 6.0, to: 5.1, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("mayor-worse-cu")],
      note: "Close-up panic on Mayor Oak recoiling as the two angry medium slimes loom behind!",
      stage: (t) => (
        <>
          <group key="mayor-worse-cu" position={on(PLACE.square, -0.95, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.16, 2.8 + t * 0.2)}>
            <MayorOak rotationY={0.28} pose={shockRecoilPose(t * 1.6)} face="fear" />
          </group>
          <Bubble text="YOU MADE IT WORSE!!" dark position={on(PLACE.square, -0.95, 2.55, 2.8)} scale={0.44 * pop(t, 0.05)} />
          <SlimeCube position={on(PLACE.square, 0.6, 0, 0.2)} size={1.38} hopHeight={0.5} hopSpeed={5.4} time={t} mood="angry" />
        </>
      ),
    },

    // ---- 4.four (2.47s!) -> 2 CRISP 3/4 SIDE-FRONT COMBO SUB-CUTS! (LEFT TARGET VERTICAL CHOP -> RIGHT TARGET VERTICAL CHOP!!) ----
    // Cut 1 (0.00..1.22): Camera stands at yaw=-72 (LEFT-FRONT side angle!) so we see Sam's FACE + VERTICAL OVERHEAD CHOP + LEFT SLIME!
    {
      cue: "4.four",
      ...cam.push({ on: on(PLACE.square, -1.2, 1.05, 0.0), dist: 8.6, to: 7.4, yaw: -78, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [{ at: 0.78, amp: 0.18, dur: 0.24 }],
      subjects: [subActor("sam-left-chop"), subProp("med-left", [0, 0.65, 0], [1.3, 1.3, 1.3])],
      note: "Cut 1 (LEFT VERTICAL SMASH — 3/4 side-front!): Sam sprints directly at LEFT medium slime, faces it dead-on, and cleaves STRAIGHT DOWN vertically!",
      stage: (t) => {
        const targetPos = on(PLACE.square, -1.65, 0, -0.45);
        const ws = moveBetween(on(PLACE.square, -0.35, 0, 0.85), on(PLACE.square, -0.95, 0, 0.25), t, 0, 0.44);
        const swingP = ramp(t, 0.42, 1.15);
        const hit = ease(ramp(t, 0.72, 0.92));
        return (
          <>
            <group key="sam-left-chop" position={ws.position}>
              <Sam
                rotationY={ws.moving ? ws.rotationY : faceTo(ws.position, targetPos)}
                animation={ws.moving ? "run" : "idle"}
                animDistance={ws.animDistance * 1.25}
                pose={ws.moving ? undefined : chopPose(swingP)}
                face="brave"
                time={fastClock(t, 2.3)}
              >
                <HeldWoodenSword scale={1.25} scuffed />
              </Sam>
            </group>
            <group key="med-left" position={targetPos}>
              <SlimeCube size={1.34} rotationY={faceTo(targetPos, ws.position)} hopHeight={0.18 * (1 - hit)} squish={hit * 0.78} time={t} mood="angry" />
            </group>
            {hit > 0.2 ? <Puffs position={on(PLACE.square, -1.65, 0.9, -0.45)} color="#7dff4d" count={14} size={0.26} /> : null}
            <SlimeCube position={on(PLACE.square, 1.65, 0, -0.45)} size={1.34} hopHeight={0.45} hopSpeed={5.0} time={t} mood="angry" />
          </>
        );
      },
    },
    // Cut 2 (1.22..2.47): Reverse 3/4 side-front angle (yaw=+78 RIGHT-FRONT side!) seeing Sam's FACE + VERTICAL OVERHEAD CHOP + RIGHT SLIME!
    {
      cue: "4.four",
      cut: 1.22,
      ...cam.push({ on: on(PLACE.square, 1.2, 1.05, 0.0), dist: 8.6, to: 7.4, yaw: 78, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [{ at: 0.80, amp: 0.2, dur: 0.26 }],
      subjects: [subActor("sam-right-chop"), subProp("med-right", [0, 0.65, 0], [1.3, 1.3, 1.3])],
      note: "Cut 2 (RIGHT VERTICAL SMASH — 3/4 side-front!): Sam sprints across to RIGHT medium slime, faces it dead-on, and cleaves straight down vertically!",
      stage: (t) => {
        const targetPos = on(PLACE.square, 1.65, 0, -0.45);
        const ws = moveBetween(on(PLACE.square, 0.25, 0, 0.75), on(PLACE.square, 0.95, 0, 0.25), t, 0, 0.45);
        const swingP = ramp(t, 0.42, 1.18);
        const hit = ease(ramp(t, 0.74, 0.94));
        return (
          <>
            <group key="sam-right-chop" position={ws.position}>
              <Sam
                rotationY={ws.moving ? ws.rotationY : faceTo(ws.position, targetPos)}
                animation={ws.moving ? "run" : "idle"}
                animDistance={ws.animDistance * 1.25}
                pose={ws.moving ? undefined : chopPose(swingP)}
                face="brave"
                time={fastClock(t, 2.3)}
              >
                <HeldWoodenSword scale={1.25} scuffed />
              </Sam>
            </group>
            <group key="med-right" position={targetPos}>
              <SlimeCube size={1.34} rotationY={faceTo(targetPos, ws.position)} hopHeight={0.18 * (1 - hit)} squish={hit * 0.82} time={t} mood="angry" />
            </group>
            {hit > 0.2 ? <Puffs position={on(PLACE.square, 1.65, 0.9, -0.45)} color="#7dff4d" count={14} size={0.26} /> : null}
          </>
        );
      },
    },

    // ---- 4.eight (3.33s!) -> 2 jubilant cuts: explosive 8-baby-slime shower -> delighted low close-up! ----
    {
      cue: "4.eight",
      ...cam.crane({ on: on(PLACE.square, 0, 0.9, 0.4), dist: 11.8, toDist: 10.2, yaw: -22, fromPitch: 32, toPitch: 18, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "POP! 8 HARMLESS BABY SLIMES!", color: "#4ce87a" } },
      impacts: [{ at: 0.14, amp: 0.16, dur: 0.24 }],
      subjects: [subProp("mini-1", [0, 0.28, 0], [0.55, 0.55, 0.55]), subProp("mini-2", [0, 0.28, 0], [0.55, 0.55, 0.55]), subActor("sam")],
      note: "POP, POP!! Eight tiny gleaming green baby slimes burst across the cobbles bouncing like happy marbles!",
      stage: (t) => {
        const out = ease(ramp(t, 0.04, 0.85));
        const spots: [number, number][] = [
          [-1.4, -0.3], [-0.9, 1.2], [0.0, 1.7], [0.9, 1.2],
          [1.4, -0.3], [-1.1, -0.9], [1.1, -0.9], [0.4, 0.5],
        ];
        return (
          <>
            <group key="sam" position={on(PLACE.square, -0.15, 0, 0.1)}>
              <Sam rotationY={0.15} animation="cheer" face="grin" time={fastClock(t, 2.2)}>
                <HeldWoodenSword scale={1.1} scuffed />
              </Sam>
            </group>
            {spots.map(([dx, dz], i) => (
              <group key={i === 0 ? "mini-1" : i === 4 ? "mini-2" : `m_${i}`} position={on(PLACE.square, dx * out, Math.sin(out * Math.PI) * 0.65, dz * out)}>
                <SlimeCube size={0.52} hopHeight={0.38} hopSpeed={6.4 + (i % 3) * 0.6} phase={i * 0.8} time={t} mood="happy" />
              </group>
            ))}
            <Puffs position={on(PLACE.square, 0, 0.8, 0.2)} color="#7dff4d" count={18} size={0.26} />
          </>
        );
      },
    },
    {
      cue: "4.eight",
      cut: 1.65,
      ...cam.push({ on: on(PLACE.square, 0.05, 0.9, 0.9), dist: 7.4, to: 6.2, yaw: 18, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("sam-marbles-cu"), subProp("mini-cu", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Heartwarming close-up as Sam beams laughing while baby slimes bounce playfully around his sneakers!",
      stage: (t) => (
        <>
          <group key="sam-marbles-cu" position={on(PLACE.square, -0.4, Math.abs(Math.sin(t * 6)) * 0.14, 0.7)}>
            <Sam rotationY={0.22} animation="laugh" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <group key="mini-cu" position={on(PLACE.square, 0.55, Math.abs(Math.sin(t * 6.8)) * 0.4, 1.1)}>
            <SlimeCube size={0.52} hopHeight={0.12} hopSpeed={6.8} time={t} mood="happy" />
          </group>
          <SlimeCube position={on(PLACE.square, -1.1, 0, 1.35)} size={0.48} hopHeight={0.42} hopSpeed={6.2} phase={1.2} time={t} mood="happy" />
          <SlimeCube position={on(PLACE.square, 1.2, 0, 0.4)} size={0.5} hopHeight={0.48} hopSpeed={7.0} phase={2.1} time={t} mood="happy" />
        </>
      ),
    },

    // ---- 4.free (1.90s) -> blazing victory sprint scooping brimming blue water buckets! ----
    {
      cue: "4.free",
      ...cam.push({ on: on(PLACE.square, 0, 1.15, 0.8), dist: 11.8, to: 10.2, yaw: -16, pitch: 12, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "WATER WELL WIDE OPEN!", color: "#52c8ff" } },
      subjects: [subActor("v1"), subActor("v2")],
      note: "Victory dash! Three villagers sprint full-speed away from the sparkling open Stone Well carrying brimming blue water buckets!",
      stage: (t) => {
        const r1 = moveBetween(on(PLACE.square, -1.55, 0, -0.65), on(PLACE.square, -0.85, 0, 2.3), t, 0, 1.8);
        const r2 = moveBetween(on(PLACE.square, 1.55, 0, -0.65), on(PLACE.square, 0.85, 0, 2.3), t, 0.04, 1.82);
        const r3 = moveBetween(on(PLACE.square, 0.0, 0, -0.65), on(PLACE.square, 0.0, 0, 1.8), t, 0.08, 1.85);
        return (
          <>
            <group key="v1" position={r1.position}>
              <Player who={1} rotationY={r1.rotationY} animation={r1.moving ? "run" : "idle"} animDistance={r1.animDistance * 1.25} arms="hold" face="grin" time={fastClock(t, 2.2)} />
              <IronBucket position={[0.35, 0.9, 0.35]} full />
            </group>
            <group key="v2" position={r2.position}>
              <Player who={4} rotationY={r2.rotationY} animation={r2.moving ? "run" : "idle"} animDistance={r2.animDistance * 1.25} arms="hold" face="grin" time={fastClock(t, 2.2, 0.4)} />
              <IronBucket position={[-0.35, 0.9, 0.35]} full />
            </group>
            <Player who={6} position={r3.position} rotationY={r3.rotationY} animation={r3.moving ? "run" : "idle"} animDistance={r3.animDistance * 1.25} arms="hold" face="brave" time={fastClock(t, 2.2, 0.8)} />
          </>
        );
      },
    },

    // ---- 5.splash (2.17s) -> 2 action cuts: bucket hurl wind-up (3/4 front-side!) -> massive blue water splash! ----
    {
      cue: "5.splash",
      ...cam.push({ on: on(PLACE.square, 0.7, 1.2, 0.45), dist: 13.6, to: 12.0, yaw: 16, pitch: 12, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("v1-toss"), subProp("douse-wagon-a", [0, 1.0, 0], [2.4, 2.0, 1.5])],
      note: "Villagers step in with full-body tossPose hurling glistening blue water cubes straight toward the roaring wagon!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.25, 0, 1.0), on(PLACE.square, -0.55, 0, 0.65), t, 0, 0.52);
        const tp = ramp(t, 0.45, 1.05);
        const wagonPos = on(PLACE.square, 1.65, 0, 0.2);
        return (
          <>
            <group key="douse-wagon-a" position={wagonPos}>
              <HayWagon rotationY={-0.35} fire={1.0} time={t} />
            </group>
            <group key="v1-toss" position={w1.position}>
              <Player who={1} rotationY={w1.moving ? w1.rotationY : faceTo(w1.position, wagonPos)} animation={w1.moving ? "run" : "idle"} animDistance={w1.animDistance * 1.2} pose={w1.moving ? undefined : tossPose(tp)} face="brave" time={fastClock(t, 2.2)} />
              <IronBucket position={[0.35, 0.95, 0.35]} full={tp < 0.75} />
            </group>
            {tp > 0.45 ? (
              <group position={on(PLACE.square, -0.1 + (tp - 0.45) * 3.0, 1.25 + Math.sin((tp - 0.45) * Math.PI * 1.6) * 0.95, 0.5 - (tp - 0.45) * 0.5)}>
                <Block position={[0, 0, 0]} size={[0.42, 0.42, 0.42]} color="#3bb8ff" emissive="#1c88e0" emissiveIntensity={0.5} />
                <Block position={[0.25, 0.2, 0.15]} size={[0.28, 0.28, 0.28]} color="#7ad4ff" />
              </group>
            ) : null}
          </>
        );
      },
    },
    {
      cue: "5.splash",
      cut: 1.06,
      ...cam.push({ on: on(PLACE.square, 1.65, 1.25, 0.2), dist: 9.2, to: 7.8, yaw: -20, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [{ at: 0.16, amp: 0.14, dur: 0.22 }],
      subjects: [subProp("douse-wagon-b", [0, 1.0, 0], [2.4, 2.0, 1.5])],
      note: "SPLASH!! Blue water slams across the hay bales snuffing every orange flame into billowing white steam!",
      stage: (t) => {
        const sp = ease(ramp(t, 0.0, 0.65));
        return (
          <>
            <group key="douse-wagon-b" position={on(PLACE.square, 1.65, Math.sin(t * 10) * 0.03, 0.2)}>
              <HayWagon rotationY={-0.35} fire={Math.max(0, 1 - sp)} time={t} />
            </group>
            <Puffs position={on(PLACE.square, 1.65, 1.85, 0.2)} color="#dceaff" count={16} size={0.32} />
            <Puffs position={on(PLACE.square, 1.45, 1.3, 0.5)} color="#45c4ff" count={10} size={0.22} />
          </>
        );
      },
    },

    // ---- 5.safe (1.80s) -> golden dawn hero cheer! ----
    {
      cue: "5.safe",
      ...cam.orbit({ on: on(PLACE.square, 0, 1.2, 1.8), dist: 10.6, yaw: 20, yawTo: -16, pitch: 9, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "TOWN SAVED!", color: "#4ce87a" } },
      subjects: [subActor("sam"), subActor("mayor"), subActor("v2")],
      note: "Radiant golden dawn orbit: Mayor Oak and four neighbors jump cheering around Sam!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 7.5)) * 0.34, 2.0)}>
            <Sam rotationY={0} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <group key="mayor" position={on(PLACE.square, -1.2, 0, 1.7)}>
            <MayorOak rotationY={0.45} animation="cheer" face="grin" time={fastClock(t, 2.1, 0.3)} />
          </group>
          <group key="v2" position={on(PLACE.square, 1.2, 0, 1.7)}>
            <Player who={4} rotationY={-0.45} animation="jump" face="laugh" time={fastClock(t, 2.3, 0.6)} />
          </group>
          <Player who={1} position={on(PLACE.square, -2.2, 0, 0.8)} rotationY={0.6} animation="wave" face="grin" time={fastClock(t, 2.1, 0.9)} />
          <Player who={6} position={on(PLACE.square, 2.2, 0, 0.8)} rotationY={-0.6} animation="cheer" face="laugh" time={fastClock(t, 2.1, 1.2)} />
        </>
      ),
    },

    // ---- 5.pets (3.33s!) -> 2 joyful cuts: Main Street sprint parade (clean inside street bounds!) -> adorable low close-up! ----
    {
      cue: "5.pets",
      ...cam.push({ on: on(PLACE.street, 0, 1.05, 4.4), dist: 10.2, to: 8.8, yaw: -12, pitch: 11, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("k1"), subActor("k2"), subProp("pet-a", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Joyous sunlit parade: laughing kids sprint briskly down Main Street followed by a whole pack of bouncing baby slimes!",
      stage: (t) => {
        const k1 = moveBetween(on(PLACE.street, -0.95, 0, 1.8), on(PLACE.street, -0.95, 0, 5.8), t, 0, 1.62);
        const k2 = moveBetween(on(PLACE.street, 0.95, 0, 2.1), on(PLACE.street, 0.95, 0, 6.1), t, 0, 1.62);
        const p1 = moveBetween(on(PLACE.street, -0.35, 0, 1.1), on(PLACE.street, -0.35, 0, 5.1), t, 0.04, 1.64);
        const p2 = moveBetween(on(PLACE.street, 0.35, 0, 0.9), on(PLACE.street, 0.35, 0, 4.9), t, 0.04, 1.64);
        const p3 = moveBetween(on(PLACE.street, 0.0, 0, 2.0), on(PLACE.street, 0.0, 0, 6.0), t, 0.04, 1.64);
        return (
          <>
            <group key="k1" position={k1.position}>
              <Player who={8} rotationY={k1.rotationY} animation={k1.moving ? "run" : "jump"} animDistance={k1.animDistance * 1.2} face="laugh" time={fastClock(t, 2.2)} />
            </group>
            <group key="k2" position={k2.position}>
              <Player who={6} rotationY={k2.rotationY} animation={k2.moving ? "run" : "jump"} animDistance={k2.animDistance * 1.2} face="grin" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <group key="pet-a" position={[p1.position[0], Math.abs(Math.sin(t * 6.8)) * 0.4, p1.position[2]]}>
              <SlimeCube size={0.52} hopHeight={0.12} hopSpeed={6.8} phase={0.2} time={t} mood="happy" />
            </group>
            <SlimeCube position={p2.position} size={0.5} hopHeight={0.52} hopSpeed={7.2} phase={1.3} time={t} mood="happy" />
            <SlimeCube position={p3.position} size={0.52} hopHeight={0.44} hopSpeed={6.4} phase={2.4} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "5.pets",
      cut: 1.65,
      ...cam.push({ on: on(PLACE.street, -0.05, 0.85, 5.7), dist: 7.4, to: 6.2, yaw: 16, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("k-cu"), subProp("pet-cu", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Adorable low close-up: laughing kid drops in quickCrouchPose surrounded by four cheerful jumping baby slimes!",
      stage: (t) => (
        <>
          <group key="k-cu" position={on(PLACE.street, -0.5, 0, 5.6)}>
            <Player who={8} rotationY={0.45} pose={quickCrouchPose(ramp(t, 0, 0.25), true)} face="laugh" />
          </group>
          <group key="pet-cu" position={on(PLACE.street, 0.45, Math.abs(Math.sin(t * 7.0)) * 0.4, 5.8)}>
            <SlimeCube size={0.54} rotationY={-0.6} hopHeight={0.12} hopSpeed={7.0} time={t} mood="happy" />
          </group>
          <SlimeCube position={on(PLACE.street, 1.1, 0, 5.2)} size={0.48} hopHeight={0.42} hopSpeed={6.2} phase={1.0} time={t} mood="happy" />
          <SlimeCube position={on(PLACE.street, -1.2, 0, 6.0)} size={0.5} hopHeight={0.45} hopSpeed={6.6} phase={2.2} time={t} mood="happy" />
        </>
      ),
    },

    // ---- 5.holt2 (2.57s!) -> 2 heartwarming cuts: Holt tosses carrot with full tossPose -> tiny slime leaps catching it! ----
    {
      cue: "5.holt2",
      ...cam.push({ on: on(PLACE.forge, -0.15, 1.0, -1.45), dist: 8.6, to: 7.4, yaw: -16, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("holt"), subProp("holt-pet", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Heartwarming payoff: Blacksmith Holt cracks a giant grin and whips an orange carrot smoothly through the air using tossPose!",
      stage: (t) => {
        const holtPos = on(PLACE.forge, -0.9, 0, -1.5);
        const petPos = on(PLACE.forge, 0.68, 0, -1.35);
        const tp = ramp(t, 0.15, 1.05);
        const fly = ease(ramp(t, 0.52, 1.25));
        return (
          <>
            <group key="holt" position={holtPos}>
              <BlacksmithHolt rotationY={faceTo(holtPos, petPos)} pose={tossPose(tp)} face="grin" />
            </group>
            <group key="holt-pet" position={on(PLACE.forge, 0.68, Math.abs(Math.sin(t * 6.6)) * 0.36, -1.35)}>
              <SlimeCube size={0.54} rotationY={faceTo(petPos, holtPos)} hopHeight={0.12} hopSpeed={6.6} time={t} mood="happy" />
            </group>
            {tp >= 0.45 ? (
              <OrangeCarrot
                position={on(PLACE.forge, -0.45 + fly * 1.15, 1.18 + Math.sin(fly * Math.PI) * 0.8 - fly * 0.65, -1.42)}
                rotation={[0, fly * 7, 0.4]}
                scale={1.3}
              />
            ) : null}
          </>
        );
      },
    },
    {
      cue: "5.holt2",
      cut: 1.28,
      ...cam.push({ on: on(PLACE.forge, 0.68, 0.65, -1.35), dist: 4.4, to: 3.4, yaw: 20, pitch: 10, fov: 44, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subProp("holt-pet-catch", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Adorable catch close-up: tiny slime springs mid-air chomping the orange carrot in a burst of green sparkles!",
      stage: (t) => {
        const leap = Math.sin(clamp01(t * 2.2) * Math.PI);
        return (
          <>
            <group key="holt-pet-catch" position={on(PLACE.forge, 0.68, leap * 0.52, -1.35)}>
              <SlimeCube size={0.56} rotationY={-0.9} hopHeight={0} time={t} mood="happy" />
              <OrangeCarrot position={[0, 0.25, 0.3]} rotation={[0, 0.5, 0.2]} scale={1.15} />
            </group>
            <Puffs position={on(PLACE.forge, 0.68, 0.65, -1.35)} color="#7dff4d" count={8} size={0.14} />
          </>
        );
      },
    },

    // ---- 5.end (2.40s) -> 2 triumph cuts: brisk walkout (clean inside street bounds!) -> warm hero cheer! ----
    {
      cue: "5.end",
      ...cam.push({ on: on(PLACE.street, 0, 1.05, 4.0), dist: 8.8, to: 7.4, yaw: 14, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("sam"), subProp("end-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Bright sunlit triumph walkout: Sam jogs down the flower-lined street as neighbors wave and tiny slimes hop right beside him!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.street, -0.45, 0, 2.0), on(PLACE.street, -0.45, 0, 5.2), t, 0, 1.18);
        const s = moveBetween(on(PLACE.street, 0.45, 0, 2.2), on(PLACE.street, 0.45, 0, 5.4), t, 0.04, 1.2);
        return (
          <>
            <group key="sam" position={w.position}>
              <Sam rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.15} face="grin" time={fastClock(t)} />
            </group>
            <group key="end-slime" position={[s.position[0], Math.abs(Math.sin(t * 6.8)) * 0.4, s.position[2]]}>
              <SlimeCube size={0.54} hopHeight={0.12} hopSpeed={6.8} time={t} mood="happy" />
            </group>
            <MayorOak position={on(PLACE.street, -2.0, 0, 3.6)} rotationY={0.75} animation="wave" face="grin" time={fastClock(t, 2.0)} />
            <Player who={3} position={on(PLACE.street, 2.0, 0, 4.2)} rotationY={-0.75} animation="cheer" face="laugh" time={fastClock(t, 2.1, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "5.end",
      cut: 1.2,
      ...cam.front({ actor: on(PLACE.street, -0.45, 0, 5.2), facing: 0.1, dist: 6.0, to: 5.1, side: -16, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("sam-end-cu")],
      note: "Hero portrait smile on Sam cheering proudly with his tiny slime jumping up in foreground!",
      stage: (t) => (
        <>
          <group key="sam-end-cu" position={on(PLACE.street, -0.45, Math.abs(Math.sin(t * 7)) * 0.18, 5.2)}>
            <Sam rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <SlimeCube position={on(PLACE.street, 0.45, 0, 5.4)} size={0.54} hopHeight={0.48} hopSpeed={7.0} time={t} mood="happy" />
        </>
      ),
    },

    // ---- 5.cta (2.17s) -> iconic lively 3D Subscribe finale with full cast! ----
    {
      cue: "5.cta",
      ...cam.orbit({ on: on(PLACE.street, 0, 1.55, 3.6), dist: 9.8, yaw: -16, yawTo: 16, pitch: 8, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subActor("sam"), subProp("cta-sign", [0, 2.35, 0], [1.8, 1.2, 0.4]), subProp("cta-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Iconic high-energy Subscribe finale: Sam, Holt, Mayor Oak, and bouncing baby slimes celebrate beneath the gleaming 3D red SUBSCRIBE sign!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.street, -0.75, Math.abs(Math.sin(t * 6.5)) * 0.16, 4.0)}>
            <Sam rotationY={0.18} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <BlacksmithHolt position={on(PLACE.street, 1.65, 0, 3.6)} rotationY={-0.3} animation="wave" face="grin" time={fastClock(t, 2.1, 0.3)} />
          <MayorOak position={on(PLACE.street, -1.9, 0, 3.5)} rotationY={0.35} animation="cheer" face="grin" time={fastClock(t, 2.1, 0.7)} />
          <group key="cta-slime" position={on(PLACE.street, 0.72, Math.abs(Math.sin(t * 6.8)) * 0.4, 4.2)}>
            <SlimeCube size={0.56} hopHeight={0.12} hopSpeed={6.8} time={t} mood="happy" />
          </group>
          <SlimeCube position={on(PLACE.street, 0.0, 0, 4.6)} size={0.48} hopHeight={0.44} hopSpeed={6.4} phase={1.2} time={t} mood="happy" />
          <group key="cta-sign" position={on(PLACE.street, 0, 0, 2.2)}>
            <SubscribeSign position={[0, 2.35, 0]} scale={1.15 * Math.max(0.5, pop(t, 0.12))} />
          </group>
        </>
      ),
    },
  ],
});
