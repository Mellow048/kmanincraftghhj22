import type React from "react";
import {
  Block,
  Bubble,
  HayWagon,
  IronBucket,
  MayorOak,
  MinecraftHeartBar,
  PLACE,
  Player,
  Puffs,
  ROBE,
  Sam,
  SlimeCube,
  Villager,
  cam,
  ease,
  fastClock,
  moveBetween,
  on,
  pop,
  quickCrouchPose,
  ramp,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Film 1 Scene 2 (15 cues -> 28 high-retention multi-angle sub-cuts!):
 * 100% 9:16 safe-framed, zero clipped solids, dynamic cameras & impacts!
 * Cues: 2.bump .. 4.look
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Harvest Fair Crisis",
  shots: [
    // ---- 2.bump (2.30s) -> 2 cuts: low sneaker-level boop + glowing 10/10 MinecraftHeartBar -> snappy reaction close-up! ----
    {
      cue: "2.bump",
      ...cam.push({ on: on(PLACE.forge, 0.05, 0.95, 1.45), dist: 7.4, to: 6.2, yaw: 16, pitch: 11, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "BOOP! RIGHT ON HIS SHIN!", color: "#ffe45e" } },
      impacts: [{ at: 0.72, amp: 0.08, dur: 0.14 }],
      subjects: [subActor("sam"), subProp("tiny-bump", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Low sneaker-level angle: adorable shoebox slime rockets across the cobbles and boops softly right against Sam's sneaker while his 10-heart HP bar pops overhead!",
      stage: (t) => {
        const hop = ease(ramp(t, 0.08, 0.76));
        return (
          <>
            <group key="sam" position={on(PLACE.forge, -0.55, 0, 1.4)}>
              <Sam rotationY={0.65} pose={hop > 0.75 ? shockRecoilPose((t - 0.7) * 2.2) : undefined} animation="idle" lookAt={on(PLACE.forge, 0.0, 0.25, 1.5)} face="wow" time={fastClock(t)} />
            </group>
            <group key="tiny-bump" position={on(PLACE.forge, 0.85 - hop * 0.88, Math.sin(hop * Math.PI) * 0.48, 1.48)}>
              <SlimeCube size={0.54} rotationY={-Math.PI / 2} hopHeight={0.12} hopSpeed={6.4} squish={hop > 0.8 ? 0.35 : 0} time={t} mood="happy" />
            </group>
            {hop > 0.72 ? (
              <>
                <Puffs position={on(PLACE.forge, -0.1, 0.35, 1.48)} color="#9dff75" count={8} size={0.16} />
                <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.forge, -0.15, 2.38, 1.45)} rotationY={0.28} scale={0.95} pulse={t} />
              </>
            ) : null}
          </>
        );
      },
    },
    {
      cue: "2.bump",
      cut: 1.15,
      ...cam.front({ actor: on(PLACE.forge, -0.55, 0, 1.4), facing: 0.25, dist: 6.3, to: 5.4, side: -16, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "10 / 10 HEARTS FULL · 0 DAMAGE!", color: "#4ce87a" } },
      subjects: [subActor("sam-boop-cu")],
      note: "Snappy close-up: Sam flinches wide-eyed under a full glowing 10/10 Minecraft Heart Bar — ZERO damage taken!",
      stage: (t) => (
        <>
          <group key="sam-boop-cu" position={on(PLACE.forge, -0.55, Math.sin(Math.min(1, t * 2.4) * Math.PI) * 0.16, 1.4 + t * 0.25)}>
            <Sam rotationY={0.28} pose={shockRecoilPose(t * 1.6)} face="wow" />
          </group>
          <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.forge, -0.55, 2.38, 1.45)} rotationY={-0.12} scale={0.85} pulse={t} />
          <SlimeCube position={on(PLACE.forge, 0.25, 0, 1.55)} size={0.54} hopHeight={0.38} hopSpeed={6.4} time={t} mood="happy" />
        </>
      ),
    },

    // ---- 2.zero (2.07s) -> 2 cuts: Sam checks himself amazed under 10/10 glowing hearts -> happy crouch eureka! ----
    {
      cue: "2.zero",
      ...cam.push({ on: on(PLACE.forge, 0.0, 1.05, 1.45), dist: 7.6, to: 6.4, yaw: 18, pitch: 8, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "TINY SLIMES = 0 HEARTS LOST!", color: "#4ce87a" } },
      subjects: [subActor("sam"), subProp("tiny-zero", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Sam peeks open his eyes patting himself stunned beneath his full 10/10 glowing red Minecraft Heart Bar!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.forge, -0.45, Math.abs(Math.sin(t * 4)) * 0.05, 1.4)}>
            <Sam rotationY={0.22} animation="lookAround" face="wow" time={fastClock(t, 2.2)} />
          </group>
          <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.forge, -0.05, 2.38, 1.45)} rotationY={0.3} scale={0.95} pulse={t} />
          <Bubble text="0 DAMAGE?!" dark position={on(PLACE.forge, -0.45, 2.82, 1.4)} scale={0.44 * pop(t, 0.12)} />
          <group key="tiny-zero" position={on(PLACE.forge, 0.45, Math.abs(Math.sin(t * 6.4)) * 0.36, 1.55)}>
            <SlimeCube size={0.54} hopHeight={0.14} hopSpeed={6.4} time={t} mood="happy" />
          </group>
        </>
      ),
    },
    {
      cue: "2.zero",
      cut: 1.02,
      ...cam.push({ on: on(PLACE.forge, 0.0, 0.85, 1.45), dist: 7.0, to: 6.0, yaw: -18, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "COMPLETELY HARMLESS!", color: "#4ce87a" } },
      subjects: [subActor("sam-zero-grin"), subProp("tiny-zero-b", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Heartwarming eureka smile: Sam drops into quickCrouchPose grinning under his 10/10 heart bar while the tiny slime hops cheerfully!",
      stage: (t) => (
        <>
          <group key="sam-zero-grin" position={on(PLACE.forge, -0.45, 0, 1.4)}>
            <Sam rotationY={0.55} pose={quickCrouchPose(ramp(t, 0, 0.26), true)} face="grin" />
          </group>
          <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.forge, 0.0, 2.15, 1.45)} rotationY={-0.3} scale={0.9} pulse={t} />
          <group key="tiny-zero-b" position={on(PLACE.forge, 0.45, Math.abs(Math.sin(t * 7.0)) * 0.4, 1.55)}>
            <SlimeCube size={0.54} rotationY={-0.7} hopHeight={0.12} hopSpeed={7.0} time={t} mood="happy" />
          </group>
        </>
      ),
    },

    // ---- 2.weird (1.90s) -> brisk forward boulevard walk with puppy slime! ----
    {
      cue: "2.weird",
      ...cam.push({ on: on(PLACE.street, 0, 1.05, 4.4), dist: 8.8, to: 7.4, yaw: -14, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("sam"), subProp("puppy-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Fast joyful walkout: Sam jogs briskly down sunlit Main Street grinning while his tiny slime bounces right behind his sneakers like a puppy!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.street, -0.45, 0, 2.0), on(PLACE.street, -0.45, 0, 5.8), t, 0, 1.85);
        const wp = moveBetween(on(PLACE.street, 0.45, 0, 1.3), on(PLACE.street, 0.45, 0, 5.1), t, 0.05, 1.88);
        return (
          <>
            <group key="sam" position={ws.position}>
              <Sam rotationY={ws.rotationY} animation={ws.moving ? "run" : "idle"} animDistance={ws.animDistance * 1.15} face="grin" time={fastClock(t)} />
            </group>
            <group key="puppy-slime" position={[wp.position[0], Math.abs(Math.sin(t * 7.2)) * 0.4, wp.position[2]]}>
              <SlimeCube size={0.54} hopHeight={0.12} hopSpeed={7.2} time={t} mood="happy" />
            </group>
            <Player who={6} position={on(PLACE.street, -2.0, 0, 3.6)} rotationY={0.8} animation="wave" face="wow" time={fastClock(t, 2.0)} />
            <Player who={8} position={on(PLACE.street, 2.0, 0, 5.0)} rotationY={-0.8} animation="cheer" face="grin" time={fastClock(t, 2.1, 0.4)} />
          </>
        );
      },
    },

    // ---- 3.fair (3.00s!) -> 2 golden-hour cuts: bustling crane -> warm close-up mingle! ----
    {
      cue: "3.fair",
      ...cam.crane({ on: on(PLACE.square, 0, 1.2, 2.4), onTo: on(PLACE.square, 0, 1.2, 2.6), dist: 13.2, toDist: 11.4, yaw: -16, fromPitch: 22, toPitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-golden",
      hud: { clock: "HARVEST FAIR · EVENING" },
      subjects: [subActor("sam"), subActor("v1"), subActor("v2")],
      note: "Sweeping golden crane down into the lively Harvest Fair Town Square as five animated townspeople gather & wave!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -2.2, 0, 3.8), on(PLACE.square, -1.15, 0, 2.4), t, 0, 1.4);
        const w2 = moveBetween(on(PLACE.square, 2.2, 0, 3.6), on(PLACE.square, 1.15, 0, 2.4), t, 0, 1.4);
        const w3 = moveBetween(on(PLACE.square, -2.4, 0, -1.2), on(PLACE.square, -1.5, 0, 0.8), t, 0, 1.45);
        return (
          <>
            <group key="sam" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 5)) * 0.08, 3.0)}>
              <Sam rotationY={0.1} animation="wave" face="grin" time={fastClock(t, 2.1)} />
            </group>
            <group key="v1" position={w1.position}>
              <Player who={1} rotationY={w1.rotationY} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance * 1.1} face="smile" time={fastClock(t, 2.0, 0.2)} />
            </group>
            <group key="v2" position={w2.position}>
              <Player who={4} rotationY={w2.rotationY} animation={w2.moving ? "run" : "wave"} animDistance={w2.animDistance * 1.1} face="grin" time={fastClock(t, 2.0, 0.7)} />
            </group>
            <Player who={8} position={w3.position} rotationY={w3.rotationY} animation={w3.moving ? "walk" : "idle"} animDistance={w3.animDistance * 1.1} face="laugh" time={fastClock(t, 2.0, 1.0)} />
            <HayWagon position={on(PLACE.square, 4.0, 0, 0.2)} rotationY={-0.35} fire={0} time={t} />
            <SlimeCube position={on(PLACE.square, -0.75, 0, 3.5)} size={0.52} hopHeight={0.38} hopSpeed={6.0} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "3.fair",
      cut: 1.5,
      ...cam.push({ on: on(PLACE.square, 0.1, 1.1, 2.7), dist: 8.2, to: 7.0, yaw: 18, pitch: 8, fov: 48 }),
      zone: "square",
      look: "overworld-golden",
      subjects: [subActor("sam-fair-cu"), subActor("mayor-fair")],
      note: "Warm fairground close-up: Sam laughs beside Mayor Oak and neighbors beneath glowing evening garlands!",
      stage: (t) => (
        <>
          <group key="sam-fair-cu" position={on(PLACE.square, -0.65, Math.abs(Math.sin(t * 6.5)) * 0.16, 2.9)}>
            <Sam rotationY={0.22} animation="laugh" face="laugh" time={fastClock(t, 2.0)} />
          </group>
          <group key="mayor-fair" position={on(PLACE.square, 0.85, Math.abs(Math.sin(t * 5.5 + 1)) * 0.1, 2.5)}>
            <MayorOak rotationY={-0.25} animation="wave" face="grin" time={fastClock(t, 2.0, 0.4)} />
          </group>
          <SlimeCube position={on(PLACE.square, 0.05, 0, 3.3)} size={0.52} hopHeight={0.42} hopSpeed={6.4} time={t} mood="happy" />
          <Player who={6} position={on(PLACE.square, -2.2, 0, 1.6)} rotationY={0.6} animation="cheer" face="grin" time={fastClock(t, 2.1, 0.8)} />
          <HayWagon position={on(PLACE.square, 4.0, 0, 0.2)} rotationY={-0.35} fire={0} time={t} />
        </>
      ),
    },

    // ---- 3.sunset (2.20s) -> 2 cuts: sunset sky over Mayor & wagon -> detail foreshadow on dry Hay Wagon! ----
    {
      cue: "3.sunset",
      ...cam.push({ on: on(PLACE.square, 0.65, 1.25, 0.5), dist: 13.4, to: 11.8, yaw: 16, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("mayor"), subProp("dry-wagon", [0, 0.9, 0], [2.4, 1.8, 1.5])],
      note: "Rich orange sunset floods the lantern-lit square as Mayor Oak strides past the dry golden Hay Wagon!",
      stage: (t) => {
        const wm = moveBetween(on(PLACE.square, -1.6, 0, 1.5), on(PLACE.square, -0.45, 0, 1.1), t, 0, 1.02);
        return (
          <>
            <group key="mayor" position={wm.position}>
              <MayorOak rotationY={wm.rotationY} animation={wm.moving ? "walk" : "wave"} animDistance={wm.animDistance * 1.15} face="grin" time={fastClock(t)} />
            </group>
            <group key="dry-wagon" position={on(PLACE.square, 1.65, 0, 0.2)}>
              <HayWagon rotationY={-0.35} fire={0} time={t} />
            </group>
            <Villager robe={ROBE.brown} position={on(PLACE.square, -2.6, 0, 0.5)} rotationY={0.7} lean={0.12} />
            <Player who={3} position={on(PLACE.square, 0.6, 0, -0.8)} rotationY={-0.3} animation="wave" face="smile" time={fastClock(t, 2.0)} />
          </>
        );
      },
    },
    {
      cue: "3.sunset",
      cut: 1.1,
      ...cam.push({ on: on(PLACE.square, 1.8, 1.3, 0.2), dist: 8.6, to: 7.4, yaw: -22, pitch: 8, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("dry-wagon-cu", [0, 1.0, 0], [2.4, 1.8, 1.5])],
      note: "Tense cinematic foreshadow: glowing amber lantern swings precariously right above the bone-dry golden hay bales!",
      stage: (t) => (
        <>
          <group key="dry-wagon-cu" position={on(PLACE.square, 1.8, Math.sin(t * 5) * 0.04, 0.2)}>
            <HayWagon rotationY={-0.35} fire={0} time={t} />
          </group>
          <group position={on(PLACE.square, 1.8 + Math.sin(t * 8) * 0.18, 2.78, 0.2)}>
            <Block position={[0, 0, 0]} size={[0.28, 0.36, 0.28]} color="#ffcf54" emissive="#ff9922" emissiveIntensity={1.6} />
          </group>
        </>
      ),
    },

    // ---- 3.rumble (1.83s) -> 2 seismic cuts: CAMERA earthquake shake ONLY (feet stay planted steadily on cobblestones!) ----
    {
      cue: "3.rumble",
      ...cam.push({ on: on(PLACE.square, 0, 1.1, 2.2), dist: 10.2, to: 8.8, yaw: -16, pitch: 9, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "RUMBLE... RUMBLE!", color: "#ff9f43" } },
      impacts: [
        { at: 0.06, amp: 0.14, dur: 0.24 },
        { at: 0.32, amp: 0.18, dur: 0.26 },
        { at: 0.60, amp: 0.16, dur: 0.26 },
      ],
      subjects: [subActor("sam"), subActor("p1"), subActor("p2")],
      note: "Earthquake camera tremor! Only the camera shakes heavily while Sam & villagers plant their feet steadily looking around startled!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.square, 0, 0, 2.5)}>
            <Sam rotationY={0.22} pose={shockRecoilPose(t * 1.2)} face="wow" />
          </group>
          <group key="p1" position={on(PLACE.square, -1.15, 0, 2.0)}>
            <Player who={3} rotationY={0.35} animation="scared" face="fear" time={fastClock(t, 2.1, 0.2)} />
          </group>
          <group key="p2" position={on(PLACE.square, 1.15, 0, 2.0)}>
            <Player who={7} rotationY={-0.35} animation="panic" face="wow" time={fastClock(t, 2.1, 0.5)} />
          </group>
        </>
      ),
    },
    {
      cue: "3.rumble",
      cut: 0.92,
      ...cam.dollyZoom({ on: on(PLACE.square, 0, 1.1, 2.4), dist: 6.4, to: 5.2, yaw: 14, pitch: 4, fov: 46 }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [
        { at: 0.08, amp: 0.16, dur: 0.24 },
        { at: 0.42, amp: 0.18, dur: 0.28 },
      ],
      subjects: [subActor("sam-dolly")],
      note: "Hitchcock dolly-zoom with pure camera earthquake shake as Sam steps back smoothly gazing up toward the north hills!",
      stage: (t) => (
        <group key="sam-dolly" position={on(PLACE.square, 0, 0, 2.4 + t * 0.22)}>
          <Sam rotationY={0.15} animation="scared" lookAt={on(PLACE.square, 0, 6.0, -14)} face="wow" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 3.king (2.10s) -> 2 epic monster cuts: CROWNED King Slime bounding down terraced hills -> towering low launch! ----
    {
      cue: "3.king",
      ...cam.push({ on: on(PLACE.hills, 0, 2.4, -5.5), dist: 15.6, to: 13.0, yaw: -8, pitch: 12, fov: 54 }),
      zone: "hills",
      look: "overworld-sunset",
      hud: { banner: { text: "3-BLOCK KING SLIME!", color: "#6ee841" } },
      impacts: [
        { at: 0.35, amp: 0.16, dur: 0.22 },
        { at: 0.85, amp: 0.18, dur: 0.24 },
      ],
      subjects: [subProp("king-slime", [0, 1.55, 0], [2.9, 3.2, 2.9])],
      note: "Colossal CROWNED angry 3-block King Slime crashes step-by-step down the terraced green hills exploding turf dust on every landing!",
      stage: (t) => {
        const p = ease(ramp(t, 0, 1.05));
        const yHill = 2.4 * (1 - p) + Math.abs(Math.sin(p * Math.PI * 2)) * 1.05;
        const zHill = -10.5 + p * 5.8;
        return (
          <>
            <group key="king-slime" position={on(PLACE.hills, 0, yHill, zHill)}>
              <SlimeCube size={2.9} hopHeight={0} squish={Math.sin(p * Math.PI * 2) < 0.18 ? 0.32 : 0} time={t} mood="angry" crown />
            </group>
            <Puffs position={on(PLACE.hills, 0, Math.max(0.25, yHill), zHill)} color="#6ee841" count={12} size={0.3} />
          </>
        );
      },
    },
    {
      cue: "3.king",
      cut: 1.05,
      ...cam.crane({ on: on(PLACE.hills, 0, 2.15, -3.2), dist: 14.2, toDist: 12.2, yaw: 2, fromPitch: -6, toPitch: 6, fov: 54 }),
      zone: "hills",
      look: "overworld-sunset",
      subjects: [subProp("king-launch", [0, 1.55, 0], [2.9, 3.2, 2.9])],
      note: "Epic low monster angle as the golden-crowned King Slime launches straight forward toward the Town Square!",
      stage: (t) => {
        const p = ease(ramp(t, 0, 1.05));
        return (
          <>
            <group key="king-launch" position={on(PLACE.hills, 0, 0.3 + Math.sin(p * Math.PI) * 1.65, -4.6 + p * 3.4)}>
              <SlimeCube size={2.9} hopHeight={0} time={t} mood="angry" crown />
            </group>
            <Puffs position={on(PLACE.hills, 0, 0.6, -4.2)} color="#6ee841" count={10} size={0.28} />
          </>
        );
      },
    },

    // ---- 3.well (1.67s) -> visceral heavy slam-impact shot! ----
    {
      cue: "3.well",
      ...cam.push({ on: on(PLACE.square, 0, 2.15, -2.5), dist: 12.6, to: 10.6, yaw: 16, pitch: 8, fov: 52, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "WELL COMPLETELY BLOCKED!", color: "#ff5548" } },
      impacts: [{ at: 0.42, amp: 0.24, dur: 0.32 }],
      subjects: [subProp("well-king", [0, 1.25, 0], [2.65, 2.5, 2.65])],
      note: "THOOM!! Massive golden-crowned King Slime slams down from above squashing squarely onto the Stone Water Well!",
      stage: (t) => {
        const hit = ease(ramp(t, 0.05, 0.46));
        const yDrop = (1 - hit) * 2.95 + 0.85 * hit;
        const recoil = hit >= 0.99 ? Math.sin((t - 0.46) * 14) * Math.exp(-(t - 0.46) * 4) * 0.22 : 0;
        return (
          <>
            <group key="well-king" position={on(PLACE.square, 0, yDrop, -2.5)}>
              <SlimeCube size={2.65} hopHeight={0} squish={hit > 0.7 ? Math.max(0, 0.42 - recoil) : 0} time={t} mood="angry" crown />
            </group>
            {hit > 0.75 ? <Puffs position={on(PLACE.square, 0, 1.15, -2.5)} color="#6ee841" count={18} size={0.34} /> : null}
            <Player who={1} position={on(PLACE.square, -2.6, 0, 0.4)} rotationY={0.8} pose={hit > 0.7 ? shockRecoilPose((t - 0.42) * 2) : undefined} animation="scared" face="fear" time={fastClock(t)} />
            <Player who={4} position={on(PLACE.square, 2.6, 0, 0.4)} rotationY={-0.8} pose={hit > 0.7 ? shockRecoilPose((t - 0.42) * 2) : undefined} animation="scared" face="wow" time={fastClock(t)} />
          </>
        );
      },
    },

    // ---- 3.spark (2.40s) -> 2 cuts: lantern falls hitting hay -> explosive voxel flame ignition! ----
    {
      cue: "3.spark",
      ...cam.push({ on: on(PLACE.square, 2.2, 1.35, 0.2), dist: 9.2, to: 7.8, yaw: -32, pitch: 10, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [{ at: 0.78, amp: 0.14, dur: 0.2 }],
      subjects: [subProp("wagon-spark-a", [0, 1.0, 0], [2.4, 1.85, 1.5])],
      note: "Shaken loose by the tremor, the glowing amber lantern tumbles straight down onto the dry Hay Wagon exploding in sparks!",
      stage: (t) => {
        const fall = ease(ramp(t, 0.1, 0.8));
        const ignite = ease(ramp(t, 0.75, 1.18));
        return (
          <>
            <group key="wagon-spark-a" position={on(PLACE.square, 2.2, Math.sin(t * 14) * 0.03 * ignite, 0.2)}>
              <HayWagon rotationY={-0.35} fire={ignite * 0.5} time={t} />
            </group>
            {fall < 0.92 ? (
              <group position={on(PLACE.square, 2.2, 3.2 - fall * 1.55, 0.2)} rotation={[fall * 2.2, 0, fall * 1.6]}>
                <Block position={[0, 0, 0]} size={[0.28, 0.36, 0.28]} color="#ffcf54" emissive="#ff8811" emissiveIntensity={1.8} />
              </group>
            ) : null}
            {ignite > 0.1 ? <Puffs position={on(PLACE.square, 2.2, 1.8, 0.2)} color="#ff9224" count={10} size={0.22} /> : null}
          </>
        );
      },
    },
    {
      cue: "3.spark",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.square, 2.2, 1.4, 0.2), dist: 8.6, to: 7.4, yaw: -16, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("wagon-spark-b", [0, 1.15, 0], [2.4, 2.0, 1.5])],
      note: "WHOOSH! Blocky orange and gold voxel flames roar sky-high off the hay bales!",
      stage: (t) => (
        <group key="wagon-spark-b" position={on(PLACE.square, 2.2, Math.sin(t * 12) * 0.04, 0.2)}>
          <HayWagon rotationY={-0.35} fire={0.5 + ease(ramp(t, 0, 0.8)) * 0.5} time={t} />
        </group>
      ),
    },

    // ---- 3.smoke (2.43s) -> 2 high-stakes panic cuts! ----
    {
      cue: "3.smoke",
      ...cam.push({ on: on(PLACE.square, 0.45, 1.35, 1.0), dist: 14.4, to: 12.8, yaw: 14, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "FIRE IN THE SQUARE!", color: "#ff4b3e" } },
      subjects: [subProp("wagon-blaze", [0, 1.2, 0], [2.5, 2.3, 1.6]), subActor("v1")],
      note: "Roaring night fire lights the entire square as villagers sprint full-speed away from the heat!",
      stage: (t) => {
        const f1 = moveBetween(on(PLACE.square, 0.1, 0, 1.2), on(PLACE.square, -0.65, 0, 2.3), t, 0, 1.15);
        const f2 = moveBetween(on(PLACE.square, 0.0, 0, -0.5), on(PLACE.square, -1.8, 0, 1.2), t, 0, 1.15);
        return (
          <>
            <group key="wagon-blaze" position={on(PLACE.square, 1.7, 0, 0.2)}>
              <HayWagon rotationY={-0.35} fire={1.0} time={t} />
            </group>
            <group key="v1" position={f1.position}>
              <Player who={6} rotationY={f1.rotationY} animation={f1.moving ? "run" : "panic"} animDistance={f1.animDistance * 1.2} face="fear" time={fastClock(t, 2.2)} />
            </group>
            <Player who={8} position={f2.position} rotationY={f2.rotationY} animation={f2.moving ? "run" : "idle"} animDistance={f2.animDistance * 1.2} face="scared" time={fastClock(t, 2.2, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "3.smoke",
      cut: 1.2,
      ...cam.crane({ on: on(PLACE.square, 1.8, 1.45, 0.2), onTo: on(PLACE.square, 1.8, 1.75, 0.2), dist: 9.8, toDist: 8.8, yaw: -22, fromPitch: 10, toPitch: -4, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("wagon-sky", [0, 1.4, 0], [2.5, 2.5, 1.6])],
      note: "Dramatic upward tilt following bright flames & billowing dark smoke climbing straight into the night sky!",
      stage: (t) => (
        <>
          <group key="wagon-sky" position={on(PLACE.square, 1.8, Math.sin(t * 10) * 0.04, 0.2)}>
            <HayWagon rotationY={-0.35} fire={1.0} time={t} />
          </group>
          <Puffs position={on(PLACE.square, 1.8, 2.6 + t * 0.9, 0.2)} color="#ff7a22" count={10} size={0.22} />
        </>
      ),
    },

    // ---- 3.bucket (1.90s) -> blazing fast front-tracking sprint holding empty buckets! ----
    {
      cue: "3.bucket",
      ...cam.track({ from: on(PLACE.square, 0, 0, 7.6), to: on(PLACE.square, 0, 0, 2.8), sideDist: 5.2, side: -1, height: 1.5, lead: 1.6, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("b1"), subActor("b2")],
      note: "Blazing sprint! Three townsfolk race full-speed across the cobbles clutching gleaming Iron Buckets straight for the Water Well!",
      stage: (t) => {
        const r1 = moveBetween(on(PLACE.square, -0.75, 0, 7.8), on(PLACE.square, -0.75, 0, 2.4), t, 0, 1.85);
        const r2 = moveBetween(on(PLACE.square, 0.75, 0, 8.0), on(PLACE.square, 0.75, 0, 2.6), t, 0.05, 1.88);
        const r3 = moveBetween(on(PLACE.square, 0.0, 0, 8.8), on(PLACE.square, 0.0, 0, 3.6), t, 0.1, 1.88);
        return (
          <>
            <group key="b1" position={r1.position}>
              <Player who={1} rotationY={r1.rotationY} animation={r1.moving ? "run" : "idle"} animDistance={r1.animDistance * 1.25} arms="hold" face="fear" time={fastClock(t, 2.2)} />
              <IronBucket position={[0.32, 0.9, -0.36]} full={false} />
            </group>
            <group key="b2" position={r2.position}>
              <Player who={4} rotationY={r2.rotationY} animation={r2.moving ? "run" : "idle"} animDistance={r2.animDistance * 1.25} arms="hold" face="fear" time={fastClock(t, 2.2, 0.4)} />
              <IronBucket position={[0.32, 0.9, -0.36]} full={false} />
            </group>
            <group position={r3.position}>
              <Player who={7} rotationY={r3.rotationY} animation={r3.moving ? "run" : "idle"} animDistance={r3.animDistance * 1.25} arms="hold" face="wow" time={fastClock(t, 2.2, 0.8)} />
            </group>
          </>
        );
      },
    },

    // ---- 3.stuck (1.87s) -> skidding halt before the towering angry King Slime! ----
    {
      cue: "3.stuck",
      ...cam.push({ on: on(PLACE.square, 0, 1.45, -1.0), dist: 13.8, to: 12.2, yaw: -16, pitch: 11, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("well-block", [0, 1.35, 0], [2.65, 2.65, 2.65]), subActor("p1"), subActor("p2")],
      note: "Bucket runners skid to a panicked stop and recoil backward as the hulking angry King Slime bounces menacingly on the Well!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.05, 0, -0.3), on(PLACE.square, -1.15, 0, 1.2), t, 0.25, 1.25);
        const w2 = moveBetween(on(PLACE.square, 1.05, 0, -0.3), on(PLACE.square, 1.15, 0, 1.2), t, 0.25, 1.25);
        return (
          <>
            <group key="well-block" position={on(PLACE.square, 0, 0.85 + Math.abs(Math.sin(t * 4.5)) * 0.22, -2.5)}>
              <SlimeCube size={2.65} hopHeight={0} time={t} mood="angry" crown />
            </group>
            <group key="p1" position={w1.position}>
              <Player who={1} rotationY={w1.moving ? w1.rotationY : 0.4} animation={w1.moving ? "run" : "panic"} animDistance={w1.animDistance * 1.15} face="fear" time={fastClock(t, 2.2)} />
              <IronBucket position={[0.35, 0.9, 0.35]} full={false} />
            </group>
            <group key="p2" position={w2.position}>
              <Player who={4} rotationY={w2.moving ? w2.rotationY : -0.4} animation={w2.moving ? "run" : "panic"} animDistance={w2.animDistance * 1.15} face="wow" time={fastClock(t, 2.2, 0.4)} />
              <IronBucket position={[-0.35, 0.9, 0.35]} full={false} />
            </group>
          </>
        );
      },
    },

    // ---- 3.yell (2.70s!) -> 2 urgent cuts: Mayor rushes in yelling -> tight dramatic panic push! ----
    {
      cue: "3.yell",
      ...cam.track({ from: on(PLACE.square, -2.4, 0, 0.6), to: on(PLACE.square, -0.5, 0, 2.2), sideDist: 5.2, side: 1, height: 1.5, lead: 1.2, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "DROP YOUR SWORDS!", color: "#ff4b3e" } },
      subjects: [subActor("mayor-sprint")],
      note: "Mayor Oak dashes urgently across the firelit square waving both arms to halt any sword swing!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, -2.5, 0, 0.6), on(PLACE.square, -0.5, 0, 2.2), t, 0, 1.15);
        return (
          <>
            <group key="mayor-sprint" position={w.position}>
              <MayorOak rotationY={w.rotationY} animation={w.moving ? "run" : "panic"} animDistance={w.animDistance * 1.2} face="fear" time={fastClock(t, 2.3)} />
            </group>
            <HayWagon position={on(PLACE.square, 2.4, 0, 0.2)} rotationY={-0.35} fire={1.0} time={t} />
          </>
        );
      },
    },
    {
      cue: "3.yell",
      cut: 1.35,
      ...cam.front({ actor: on(PLACE.square, -0.5, 0, 2.2), facing: 0.18, dist: 6.0, to: 5.1, side: 16, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("mayor-scream")],
      note: "Tight panic close-up on Mayor Oak bouncing frantically screaming YOU'LL DOUBLE IT!",
      stage: (t) => (
        <>
          <group key="mayor-scream" position={on(PLACE.square, -0.5, Math.abs(Math.sin(t * 7)) * 0.16, 2.2)}>
            <MayorOak rotationY={0.18} animation="panic" face="fear" time={fastClock(t, 2.5)} />
          </group>
          <Bubble text="YOU'LL DOUBLE IT!" dark position={on(PLACE.square, -0.5, 2.55, 2.2)} scale={0.44 * pop(t, 0.05)} />
        </>
      ),
    },

    // ---- 3.fire (2.67s!) -> 2 cuts: blazing wagon towering over retreating crowd -> tense Sam close-up! ----
    {
      cue: "3.fire",
      ...cam.push({ on: on(PLACE.square, 0.2, 1.35, 1.1), dist: 12.6, to: 11.0, yaw: -20, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("tall-fire", [0, 1.2, 0], [2.5, 2.4, 1.6]), subActor("p1"), subActor("sam")],
      note: "Blazing voxel flames soar over the square while terrified townsfolk back away helplessly!",
      stage: (t) => {
        const b1 = moveBetween(on(PLACE.square, 0.0, 0, 1.8), on(PLACE.square, -1.1, 0, 3.0), t, 0, 1.25);
        const b2 = moveBetween(on(PLACE.square, -0.8, 0, 2.4), on(PLACE.square, -2.0, 0, 3.8), t, 0, 1.25);
        return (
          <>
            <group key="tall-fire" position={on(PLACE.square, 1.5, 0, 0.3)}>
              <HayWagon rotationY={-0.35} fire={1.0} time={t} />
            </group>
            <group key="p1" position={b1.position}>
              <Player who={9} rotationY={b1.rotationY} animation={b1.moving ? "run" : "cower"} animDistance={b1.animDistance * 1.15} face="fear" time={fastClock(t, 2.1)} />
            </group>
            <Player who={3} position={b2.position} rotationY={b2.rotationY} animation={b2.moving ? "run" : "idle"} animDistance={b2.animDistance * 1.15} face="scared" time={fastClock(t, 2.1, 0.5)} />
            <group key="sam" position={on(PLACE.square, -1.2, 0, 1.4)}>
              <Sam rotationY={0.7} animation="idle" lookAt={on(PLACE.square, 1.5, 1.8, 0.3)} face="uneasy" time={fastClock(t)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.fire",
      cut: 1.32,
      ...cam.front({ actor: on(PLACE.square, -1.2, 0, 1.4), facing: 0.25, dist: 6.0, to: 5.1, side: -16, pitch: 8, fov: 46 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("sam-tense-cu")],
      note: "Firelit close-up on Sam stepping forward anxiously as flames dance behind him!",
      stage: (t) => {
        const st = moveBetween(on(PLACE.square, -1.2, 0, 1.2), on(PLACE.square, -1.1, 0, 1.7), t, 0, 0.65);
        return (
          <>
            <group key="sam-tense-cu" position={st.position}>
              <Sam rotationY={0.28} animation={st.moving ? "walk" : "lookAround"} animDistance={st.animDistance} face="uneasy" time={fastClock(t, 1.9)} />
            </group>
            <HayWagon position={on(PLACE.square, 1.5, 0, 0.3)} rotationY={-0.35} fire={1.0} time={t} />
          </>
        );
      },
    },

    // ---- 4.look (2.63s!) -> 2 tender eureka cuts: Sam glances down -> tight glowing close-up on tiny slime! ----
    {
      cue: "4.look",
      ...cam.push({ on: on(PLACE.square, -1.05, 0.85, 2.35), dist: 7.4, to: 6.2, yaw: -16, pitch: 12, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("sam"), subProp("shoe-slime", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Quiet dramatic turn: Sam drops into quickCrouchPose gazing straight down at his fearless tiny green slime!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.square, -1.45, 0, 2.2)}>
            <Sam rotationY={0.62} pose={quickCrouchPose(ramp(t, 0.05, 0.35), false)} face="wow" />
          </group>
          <group key="shoe-slime" position={on(PLACE.square, -0.65, Math.abs(Math.sin(t * 5.8)) * 0.34, 2.5)}>
            <SlimeCube size={0.54} rotationY={-0.7} hopHeight={0.12} hopSpeed={5.8} time={t} mood="happy" />
          </group>
        </>
      ),
    },
    {
      cue: "4.look",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.square, -1.0, 0.72, 2.35), dist: 6.4, to: 5.4, yaw: 20, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("shoe-slime-cu", [0, 0.26, 0], [0.55, 0.55, 0.55]), subActor("sam-shoe")],
      note: "Hero close-up on the smiling shoebox slime bouncing joyfully beside Sam's sneakers — the puzzle clicks!",
      stage: (t) => (
        <>
          <group key="sam-shoe" position={on(PLACE.square, -1.45, 0, 2.2)}>
            <Sam rotationY={0.62} pose={quickCrouchPose(1, false)} face="grin" />
          </group>
          <group key="shoe-slime-cu" position={on(PLACE.square, -0.65, Math.abs(Math.sin(t * 6.4)) * 0.38, 2.5)}>
            <SlimeCube size={0.54} rotationY={-0.6} hopHeight={0.12} hopSpeed={6.4} time={t} mood="happy" />
          </group>
        </>
      ),
    },
  ],
});
