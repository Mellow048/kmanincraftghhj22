import type React from "react";
import {
  Block,
  DiamondChest,
  DiamondHelmet,
  FloatingHearts,
  FoxPet,
  HeldDiamondAxe,
  HeldEmerald,
  HeldNameTag,
  NameTag3D,
  PLACE,
  Puffs,
  ServerPlayer,
  SheepPet,
  WolfPet,
  cam,
  chopPose,
  ease,
  faceTo,
  fastClock,
  moveBetween,
  on,
  quickCrouchPose,
  ramp,
  reachGrabPose,
  sadPose,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Film 2 Scene 1 (15 cues -> 30 dynamic multi-angle sub-cuts!):
 * - Physical hand-to-hand Emerald -> Name Tag trades (ZERO floating tags!)
 * - Physical crouch-tagging onto Sheep & Fox!
 * - 3-CUT VERTICAL OVERHEAD AXE CHOP (`2.chop`) — Rico faces gate dead-on (`faceTo`), chops STRAIGHT DOWN in vertical Y-Z plane!
 * Cues: 1.hook .. 2.quit
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Nametag Noob & The Broken Gate",
  shots: [
    // ---- 1.hook (2.70s) -> 2 cuts: Owen sprints up holding Emerald -> physical hand exchange pulling back glowing Name Tag! ----
    {
      cue: "1.hook",
      ...cam.push({ on: on(PLACE.market, -0.3, 1.15, -0.2), dist: 8.2, to: 7.0, yaw: -14, pitch: 9, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { clock: "SMP MARKET · DAY 1" },
      subjects: [subActor("owen")],
      note: "Frame-0 hook: Owen sprints forward down sunlit SMP Market clutching a glowing Emerald straight toward the Name Tag stall!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, -0.1, 0, -2.0), on(PLACE.market, -0.45, 0, 1.3), t, 0, 1.25);
        return (
          <>
            <group key="owen" position={w.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.2} face="smile" time={fastClock(t)}>
                <HeldEmerald scale={1.1} />
              </ServerPlayer>
            </group>
            <ServerPlayer role="friendA" nameTag="Jax" head={<DiamondHelmet />} torso={<DiamondChest />} position={on(PLACE.market, 2.4, 0, 0.6)} rotationY={-0.7} animation="cheer" face="grin" time={fastClock(t, 2.0)} />
            <ServerPlayer role="friendB" nameTag="Kev" head={<DiamondHelmet />} torso={<DiamondChest />} position={on(PLACE.market, 2.9, 0, -1.0)} rotationY={-0.8} animation="wave" face="laugh" time={fastClock(t, 2.0, 0.5)} />
          </>
        );
      },
    },
    {
      cue: "1.hook",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.market, -2.0, 1.1, -2.4), dist: 7.4, to: 6.2, yaw: 24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "BOUGHT: NAME TAG ×1", color: "#ffd84d" } },
      subjects: [subActor("owen-trade")],
      note: "Physical trade close-up: Owen reaches across the oak counter handing his Emerald and pulling back a gleaming Name Tag into his hand!",
      stage: (t) => {
        const p = ramp(t, 0.05, 1.2);
        const swapped = p >= 0.48;
        const pos = on(PLACE.market, -1.9, Math.sin(p * Math.PI) * 0.06, -2.4);
        const stallPos = on(PLACE.market, -3.5, 1.1, -4.1);
        return (
          <>
            <group key="owen-trade" position={pos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(pos, stallPos)} pose={reachGrabPose(p, false)} face="grin">
                {swapped ? <HeldNameTag scale={1.2} glow={0.45} /> : <HeldEmerald scale={1.15} />}
              </ServerPlayer>
            </group>
            {swapped ? <Puffs position={on(PLACE.market, -2.5, 1.25, -3.1)} color="#ffe46b" count={8} size={0.14} /> : null}
          </>
        );
      },
    },

    // ---- 1.armor (2.37s) -> 2 cuts: flexing diamond squad -> tight smiling close-up of Owen in humble leather! ----
    {
      cue: "1.armor",
      ...cam.push({ on: on(PLACE.market, 0.0, 1.15, 0.6), dist: 9.8, to: 8.4, yaw: -14, pitch: 9, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      subjects: [subActor("f1"), subActor("f2")],
      note: "Two SMP friends jump cheering flexing full glowing cyan Diamond Armor while Owen stands calmly aside!",
      stage: (t) => (
        <>
          <group key="f1" position={on(PLACE.market, -1.0, Math.abs(Math.sin(t * 7.2)) * 0.35, 0.5)}>
            <ServerPlayer role="friendA" nameTag="Jax" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={0.28} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <group key="f2" position={on(PLACE.market, 1.0, Math.abs(Math.sin(t * 7.2 + 1.4)) * 0.35, 0.5)}>
            <ServerPlayer role="friendB" nameTag="Kev" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={-0.28} animation="jump" face="grin" time={fastClock(t, 2.2, 0.5)} />
          </group>
          <ServerPlayer role="hero" nameTag="Owen" position={on(PLACE.market, 0, 0, 2.0)} rotationY={0.1} animation="idle" face="smile" time={fastClock(t)}>
            <HeldNameTag scale={1.1} />
          </ServerPlayer>
        </>
      ),
    },
    {
      cue: "1.armor",
      cut: 1.18,
      ...cam.front({ actor: on(PLACE.market, 0, 0, 2.0), facing: 0.1, dist: 6.2, to: 5.2, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "market",
      look: "overworld-day",
      subjects: [subActor("owen-leather")],
      note: "Hero contrast close-up: Owen walks forward smiling warmly in humble hoodie lifting his glowing Name Tag!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, 0, 0, 1.7), on(PLACE.market, 0, 0, 2.3), t, 0, 0.65);
        return (
          <group key="owen-leather" position={w.position}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.14} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance} face="smile" time={fastClock(t, 2.0)}>
              <HeldNameTag scale={1.2} glow={0.4} />
            </ServerPlayer>
          </group>
        );
      },
    },

    // ---- 1.stall (2.17s) -> 2 cuts: fast track sprint to stall -> crisp emerald-to-tag counter handoff! ----
    {
      cue: "1.stall",
      ...cam.track({ from: on(PLACE.market, 1.8, 0, 1.0), to: on(PLACE.market, -1.6, 0, -2.0), sideDist: 5.2, side: 1, height: 1.55, lead: 1.2, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      subjects: [subActor("owen-run")],
      note: "Energetic tracking sprint: Owen dashes across the busy market cobbles straight back to the Name Tag stall!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, 1.8, 0, 1.0), on(PLACE.market, -1.6, 0, -2.0), t, 0, 1.05);
        return (
          <>
            <group key="owen-run" position={w.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.25} face="grin" time={fastClock(t, 2.2)}>
                <HeldEmerald scale={1.1} />
              </ServerPlayer>
            </group>
            <ServerPlayer role="friendC" nameTag="Maya" position={on(PLACE.market, 0.6, 0, -3.0)} rotationY={0.4} animation="lookAround" face="wow" time={fastClock(t, 1.8)} />
          </>
        );
      },
    },
    {
      cue: "1.stall",
      cut: 1.08,
      ...cam.push({ on: on(PLACE.market, -2.2, 1.15, -2.8), dist: 7.2, to: 6.0, yaw: 26, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "NAME TAGS ×12!", color: "#ffd84d" } },
      subjects: [subActor("owen-swap")],
      note: "Fast rhythmic trade beat: Owen reaches across the wooden stall swapping sparkling currency straight into another golden Name Tag!",
      stage: (t) => {
        const p = ramp(t, 0, 1.0);
        const swapped = p >= 0.45;
        const pos = on(PLACE.market, -1.9, Math.sin(p * Math.PI) * 0.08, -2.35);
        return (
          <>
            <group key="owen-swap" position={pos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(pos, on(PLACE.market, -3.5, 1.1, -4.1))} pose={reachGrabPose(p, false)} face="grin">
                {swapped ? <HeldNameTag scale={1.25} glow={0.5} /> : <HeldEmerald scale={1.15} />}
              </ServerPlayer>
            </group>
            {swapped ? <Puffs position={on(PLACE.market, -2.4, 1.2, -3.1)} color="#ffe46b" count={10} size={0.14} /> : null}
          </>
        );
      },
    },

    // ---- 1.name (2.40s) -> 2 cuts: physical crouch-tag on Sheep ("Woolly") with Wolf alongside -> naming BOTH Wolf ("Grandpa") AND Fox ("Rusty") with camera-facing tags! ----
    {
      cue: "1.name",
      ...cam.push({ on: on(PLACE.meadow, -0.3, 0.9, 0.5), dist: 9.2, to: 7.8, yaw: -16, pitch: 11, fov: 48 }),
      zone: "meadow",
      look: "overworld-day",
      subjects: [subActor("owen-tag-a"), subProp("tag-sheep", [0, 0.7, 0], [0.95, 1.35, 1.1])],
      note: "Physical naming action: Owen drops smoothly into fixed quickCrouchPose tagging the fluffy Sheep (WOOLLY) while a friendly Wolf waits right beside them!",
      stage: (t) => {
        const owenPos = on(PLACE.meadow, -1.0, 0, 0.6);
        const sheepPos = on(PLACE.meadow, 0.35, 0, 0.45);
        const p = ramp(t, 0.05, 0.55);
        const tagged = t >= 0.48;
        return (
          <>
            <group key="owen-tag-a" position={owenPos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(owenPos, sheepPos)} pose={quickCrouchPose(p, true)} face="grin">
                <HeldNameTag scale={1.15} glow={0.45} />
              </ServerPlayer>
            </group>
            <group key="tag-sheep" position={on(PLACE.meadow, 0.35, tagged ? Math.abs(Math.sin(t * 9)) * 0.16 : 0, 0.45)}>
              <SheepPet rotationY={faceTo(sheepPos, owenPos)} nameTag={tagged ? "Woolly" : undefined} time={t} />
            </group>
            <WolfPet position={on(PLACE.meadow, 1.35, 0, 0.95)} rotationY={-0.6} sit nameTag="Grandpa" time={t} />
            {tagged ? <Puffs position={on(PLACE.meadow, 0.35, 1.15, 0.45)} color="#ffe46b" count={10} size={0.16} /> : null}
          </>
        );
      },
    },
    {
      cue: "1.name",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.meadow, 0.15, 0.9, 0.6), dist: 9.2, to: 7.8, yaw: 16, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-day",
      subjects: [subActor("owen-tag-b"), subProp("tag-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1]), subProp("tag-fox", [0, 0.45, 0], [0.85, 0.85, 1.0])],
      note: "Shows BOTH Wolf (Grandpa) AND Fox (Rusty) with crisp camera-facing Name Tags popping overhead as Owen kneels smoothly in fixed quickCrouchPose!",
      stage: (t) => {
        const owenPos = on(PLACE.meadow, -0.75, 0, 0.45);
        const wolfPos = on(PLACE.meadow, 0.35, 0, 0.65);
        const foxPos = on(PLACE.meadow, 0.85, 0, -0.2);
        const tagged = t >= 0.36;
        return (
          <>
            <group key="owen-tag-b" position={owenPos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(owenPos, wolfPos)} pose={quickCrouchPose(ramp(t, 0, 0.35), true)} face="grin">
                <HeldNameTag scale={1.15} glow={0.45} />
              </ServerPlayer>
            </group>
            <group key="tag-wolf" position={on(PLACE.meadow, 0.35, tagged ? Math.abs(Math.sin(t * 8.5)) * 0.16 : 0, 0.65)}>
              <WolfPet rotationY={faceTo(wolfPos, owenPos)} sit nameTag={tagged ? "Grandpa" : undefined} time={t} />
            </group>
            <group key="tag-fox" position={on(PLACE.meadow, 0.85, tagged ? Math.abs(Math.sin(t * 9 + 1)) * 0.16 : 0, -0.2)}>
              <FoxPet rotationY={faceTo(foxPos, owenPos)} nameTag={tagged ? "Rusty" : undefined} time={t} />
            </group>
            {tagged ? (
              <>
                <Puffs position={on(PLACE.meadow, 0.35, 1.15, 0.65)} color="#ffe46b" count={8} size={0.14} />
                <FloatingHearts position={on(PLACE.meadow, 0.85, 1.25, -0.2)} count={5} t={t} />
              </>
            ) : null}
          </>
        );
      },
    },

    // ---- 1.chat (2.27s) -> 2 cuts: bullies laughing & pointing -> hurt reaction close-up on Owen! ----
    {
      cue: "1.chat",
      ...cam.push({ on: on(PLACE.market, 0, 1.1, 0.9), dist: 9.8, to: 8.4, yaw: 14, pitch: 9, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: {
        chat: [
          { sender: "Rico", text: "LOL buying name tags?? 😂", color: "#ff5c5c" },
          { sender: "Jax", text: "biggest noob on the server", color: "#ffd84d" },
        ],
      },
      subjects: [subActor("rico-laugh"), subActor("jax-laugh")],
      note: "Server chat explodes as Rico & Jax point laughing hysterically across the sunlit plaza!",
      stage: (t) => (
        <>
          <group key="rico-laugh" position={on(PLACE.market, -1.0, Math.abs(Math.sin(t * 8)) * 0.18, 0.8)}>
            <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={0.28} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <group key="jax-laugh" position={on(PLACE.market, 1.0, Math.abs(Math.sin(t * 8 + 1)) * 0.18, 0.8)}>
            <ServerPlayer role="friendA" nameTag="Jax" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={-0.28} animation="point" face="laugh" time={fastClock(t, 2.2, 0.4)} />
          </group>
        </>
      ),
    },
    {
      cue: "1.chat",
      cut: 1.12,
      ...cam.front({ actor: on(PLACE.market, 0, 0, 2.2), facing: 0.1, dist: 6.0, to: 5.1, side: -16, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "market",
      look: "overworld-day",
      hud: {
        chat: [
          { sender: "Rico", text: "LOL buying name tags?? 😂", color: "#ff5c5c" },
          { sender: "Kev", text: "nametag noob alert!!", color: "#ff5c5c" },
        ],
      },
      subjects: [subActor("owen-hurt")],
      note: "Empathetic push-in: Owen shrinks slightly clutching his golden Name Tag as mocking red chat lines flash!",
      stage: (t) => {
        const back = moveBetween(on(PLACE.market, 0, 0, 2.0), on(PLACE.market, 0, 0, 2.45), t, 0, 0.8);
        return (
          <group key="owen-hurt" position={back.position}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.14} pose={sadPose(t)} face="sad">
              <HeldNameTag scale={1.15} glow={0.28} />
            </ServerPlayer>
          </group>
        );
      },
    },

    // ---- 1.loop (1.57s) -> crisp dramatic mystery push on Owen walking home! ----
    {
      cue: "1.loop",
      ...cam.push({ on: on(PLACE.market, 0, 1.15, 2.6), dist: 7.4, to: 6.0, yaw: 18, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "market",
      look: "overworld-golden",
      subjects: [subActor("owen-loop")],
      note: "Retention loop hook: Owen walks briskly past the mocking crowd holding his glowing Name Tag with quiet determination!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, -0.4, 0, 1.2), on(PLACE.market, 0.1, 0, 3.6), t, 0, 1.5);
        return (
          <>
            <group key="owen-loop" position={w.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance * 1.15} face="brave" time={fastClock(t)}>
                <HeldNameTag scale={1.15} glow={0.35} />
              </ServerPlayer>
            </group>
            <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" position={on(PLACE.market, -2.0, 0, 0.2)} rotationY={0.5} animation="laugh" face="laugh" time={fastClock(t, 2.0)} />
          </>
        );
      },
    },

    // ---- 2.meadow (1.97s) -> warm golden crane over cherry-blossom fenced meadow! ----
    {
      cue: "2.meadow",
      ...cam.crane({ on: on(PLACE.meadow, -0.6, 1.0, 0.4), onTo: on(PLACE.meadow, -0.6, 1.0, 0.6), dist: 12.6, toDist: 10.6, yaw: -16, fromPitch: 24, toPitch: 11, fov: 50 }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subActor("owen"), subProp("wolf-m", [0, 0.55, 0], [0.8, 1.0, 1.1])],
      note: "Sweeping golden crane down into Owen's peaceful fenced cherry-blossom meadow with Grandpa wolf, Woolly sheep, and Maple fox!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.meadow, -1.6, 0, 0.6), on(PLACE.meadow, -0.6, 0, 0.4), t, 0, 1.8);
        const ws = moveBetween(on(PLACE.meadow, 0.8, 0, -0.5), on(PLACE.meadow, 1.3, 0, 0.4), t, 0, 1.9);
        return (
          <>
            <group key="owen" position={on(PLACE.meadow, -0.2, Math.abs(Math.sin(t * 4)) * 0.06, 1.2)}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={-0.3} animation="wave" face="smile" time={fastClock(t, 1.8)} />
            </group>
            <group key="wolf-m" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance} nameTag="Grandpa" time={t} />
            </group>
            <SheepPet position={ws.position} rotationY={ws.rotationY} walkDist={ws.animDistance} nameTag="Woolly" time={t} />
            <FoxPet position={on(PLACE.meadow, -1.8, 0, -1.2)} rotationY={0.8} nameTag="Rusty" />
          </>
        );
      },
    },

    // ---- 2.pets (1.80s) -> heartwarming crouch petting Grandpa Wolf! ----
    {
      cue: "2.pets",
      ...cam.push({ on: on(PLACE.meadow, -0.65, 0.85, 0.7), dist: 7.4, to: 6.2, yaw: 16, pitch: 11, fov: 46, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-golden",
      hud: { banner: { text: "GRANDPA · YELLOW COLLAR", color: "#ffe46b" } },
      subjects: [subActor("owen"), subProp("grandpa-wolf", [0, 0.6, 0], [0.85, 1.1, 1.15])],
      note: "Tender hero beat: Owen drops into quickCrouchPose smiling brightly while Grandpa Wolf sits wagging his tail with rising hearts!",
      stage: (t) => {
        const owenPos = on(PLACE.meadow, -1.25, 0, 0.75);
        const wolfPos = on(PLACE.meadow, -0.1, 0, 0.65);
        return (
          <>
            <group key="owen" position={owenPos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(owenPos, wolfPos)} pose={quickCrouchPose(ramp(t, 0, 0.3), true)} face="grin" />
            </group>
            <group key="grandpa-wolf" position={on(PLACE.meadow, -0.1, Math.abs(Math.sin(t * 5)) * 0.08, 0.65)}>
              <WolfPet rotationY={faceTo(wolfPos, owenPos)} sit nameTag="Grandpa" time={t} />
            </group>
            <FloatingHearts position={on(PLACE.meadow, -0.1, 1.35, 0.65)} count={6} t={t} />
          </>
        );
      },
    },

    // ---- 2.more (2.00s) -> 2 adorable cuts: Woolly trotting happily -> sleepy Maple fox! ----
    {
      cue: "2.more",
      ...cam.push({ on: on(PLACE.meadow, 0.65, 0.85, 0.1), dist: 9.4, to: 8.0, yaw: -16, pitch: 12, fov: 48 }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subProp("woolly", [0, 0.7, 0], [0.95, 1.35, 1.1])],
      note: "Fluffy Woolly the sheep trots cheerfully across the sunlit cherry petals!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.meadow, 0.0, 0, -0.4), on(PLACE.meadow, 1.15, 0, 0.55), t, 0, 0.98);
        return (
          <>
            <group key="woolly" position={ws.position}>
              <SheepPet rotationY={ws.rotationY} walkDist={ws.animDistance} nameTag="Woolly" time={t} />
            </group>
            <WolfPet position={on(PLACE.meadow, -1.4, 0, 0.6)} rotationY={0.7} sit nameTag="Grandpa" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.more",
      cut: 1.0,
      ...cam.push({ on: on(PLACE.meadow, -1.65, 0.65, -0.9), dist: 5.4, to: 4.4, yaw: 20, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subProp("sleepy-fox", [0, 0.45, 0], [0.85, 0.85, 1.0])],
      note: "Adorable cozy close-up on the sleepy red Fox curling peacefully beneath his camera-facing Rusty name tag beside pink cherry blossoms!",
      stage: (t) => (
        <group key="sleepy-fox" position={on(PLACE.meadow, -1.65, Math.abs(Math.sin(t * 4)) * 0.06, -0.9)}>
          <FoxPet rotationY={0.55} nameTag="Rusty" />
          <FloatingHearts position={[0, 1.05, 0]} count={3} t={t} />
        </group>
      ),
    },

    // ---- 2.bully (1.80s) -> tense stalking track of Rico gripping vertical Diamond Axe! ----
    {
      cue: "2.bully",
      ...cam.track({ from: on(PLACE.meadow, 2.2, 0, 6.2), to: on(PLACE.meadow, -0.4, 0, 5.0), sideDist: 5.2, side: -1, height: 1.55, lead: 1.2, fov: 48 }),
      zone: "meadow",
      look: "overworld-sunset",
      subjects: [subActor("rico-stalk")],
      note: "Ominous sunset tracking shot: Rico stalks briskly along the outside of Owen's wooden paddock gripping his vertical cyan Diamond Axe!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.meadow, 2.2, 0, 6.2), on(PLACE.meadow, -0.4, 0, 5.0), t, 0, 1.75);
        return (
          <>
            <group key="rico-stalk" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={wr.rotationY} animation={wr.moving ? "run" : "idle"} animDistance={wr.animDistance * 1.15} face="angry" time={fastClock(t, 2.0)}>
                <HeldDiamondAxe scale={1.18} />
              </ServerPlayer>
            </group>
            <WolfPet position={on(PLACE.meadow, -0.9, 0, 1.2)} rotationY={0.3} sit nameTag="Grandpa" time={t} />
          </>
        );
      },
    },

    // ---- 2.laugh (2.47s) -> 2 cuts: Rico taunting Owen -> tight villain sneer vs Owen protecting Grandpa! ----
    {
      cue: "2.laugh",
      ...cam.push({ on: on(PLACE.meadow, -0.6, 1.1, 3.8), dist: 9.8, to: 8.4, yaw: -16, pitch: 9, fov: 50 }),
      zone: "meadow",
      look: "overworld-sunset",
      hud: { chat: [{ sender: "Rico", text: "Haha look at nametag noob!", color: "#ff5c5c" }] },
      subjects: [subActor("rico-taunt"), subActor("owen-defend")],
      note: "Rico strides right up to the fence gate pointing and laughing while Owen steps protectively beside Grandpa!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.meadow, 0.9, 0, 5.0), on(PLACE.meadow, 0.25, 0, 4.4), t, 0, 0.8);
        return (
          <>
            <group key="rico-taunt" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={wr.moving ? wr.rotationY : -0.65} animation={wr.moving ? "walk" : "laugh"} animDistance={wr.animDistance * 1.15} face="laugh" time={fastClock(t, 2.2)}>
                <HeldDiamondAxe scale={1.15} />
              </ServerPlayer>
            </group>
            <group key="owen-defend" position={on(PLACE.meadow, -1.35, 0, 2.6)}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={0.55} animation="idle" face="frown" time={fastClock(t)} />
            </group>
            <WolfPet position={on(PLACE.meadow, -2.0, 0, 2.0)} rotationY={0.5} sit nameTag="Grandpa" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.laugh",
      cut: 1.24,
      ...cam.front({ actor: on(PLACE.meadow, 0.25, 0, 4.4), facing: 0.15, dist: 6.0, to: 5.1, side: 18, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-sunset",
      subjects: [subActor("rico-sneer")],
      note: "Low villain close-up: Rico grins maliciously hefting his glowing vertical cyan Diamond Axe!",
      stage: (t) => (
        <group key="rico-sneer" position={on(PLACE.meadow, 0.25, Math.abs(Math.sin(t * 7)) * 0.12, 4.4)}>
          <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={0.18} animation="laugh" face="angry" time={fastClock(t, 2.2)}>
            <HeldDiamondAxe scale={1.22} />
          </ServerPlayer>
        </group>
      ),
    },

    // ---- 2.chop (2.03s!) -> 3 EPIC VERTICAL AXE-CHOP SUB-CUTS! (ZERO SIDEWAYS / BACKWARDS SWING!!) ----
    // Cut 1 (0.00..0.68): Nightfall — Rico steps squarely up to the oak gate FACING IT (`faceTo`) winding axe HIGH OVERHEAD!
    {
      cue: "2.chop",
      ...cam.push({ on: on(PLACE.meadow, -0.75, 1.05, 4.1), dist: 9.2, to: 7.8, yaw: -115, pitch: 9, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      subjects: [subActor("rico-windup"), subProp("gate-intact", [0, 0.65, 0], [1.7, 1.3, 0.35])],
      note: "Cut 1 (3/4 front-side angle): Under dark moonlight Rico marches straight to Owen's fence gate facing it dead-on (`faceTo`) and winds his vertical Diamond Axe HIGH OVERHEAD!",
      stage: (t) => {
        const gatePos = on(PLACE.meadow, -0.8, 0, 3.6);
        const wr = moveBetween(on(PLACE.meadow, -0.8, 0, 5.25), on(PLACE.meadow, -0.8, 0, 4.55), t, 0, 0.34);
        const wind = ramp(t, 0.32, 0.68) * 0.36;
        return (
          <>
            <group key="gate-intact" position={gatePos}>
              <Block position={[0, 0.55, 0]} size={[1.65, 1.05, 0.16]} color="#9a6b39" />
              <Block position={[0, 0.55, 0.1]} size={[0.18, 0.24, 0.08]} color="#424852" />
            </group>
            <group key="rico-windup" position={wr.position}>
              <ServerPlayer
                role="bully"
                nameTag="Rico"
                nameTagColor="#ff6b6b"
                head={<DiamondHelmet />}
                torso={<DiamondChest />}
                rotationY={wr.moving ? wr.rotationY : faceTo(wr.position, gatePos)}
                animation={wr.moving ? "run" : "idle"}
                animDistance={wr.animDistance * 1.2}
                pose={wr.moving ? undefined : chopPose(wind)}
                face="angry"
                time={fastClock(t, 2.2)}
              >
                <HeldDiamondAxe scale={1.25} />
              </ServerPlayer>
            </group>
          </>
        );
      },
    },
    // Cut 2 (0.68..1.36): FULL VERTICAL OVERHEAD AXE CLEAVE straight down splitting the oak gate + heavy shake + wood splinters!
    {
      cue: "2.chop",
      cut: 0.68,
      ...cam.push({ on: on(PLACE.meadow, -0.75, 1.0, 4.05), dist: 8.4, to: 7.2, yaw: 56, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-night",
      hud: { banner: { text: "CRASH! GATE DESTROYED!", color: "#ff4b3e" } },
      impacts: [{ at: 0.24, amp: 0.22, dur: 0.3 }],
      subjects: [subActor("rico-cleave"), subProp("gate-smash", [0, 0.65, 0], [1.7, 1.3, 0.35])],
      note: "Cut 2 (FULL VERTICAL OVERHEAD CHOP!): Reverse 3/4 side-front angle — Rico's right arm & torso SLAM STRAIGHT DOWN vertically (`chopPose`) shattering Owen's oak fence gate into splinters!",
      stage: (t) => {
        const gatePos = on(PLACE.meadow, -0.8, 0, 3.6);
        const ricoPos = on(PLACE.meadow, -0.8, 0, 4.55);
        const swingP = 0.34 + ramp(t, 0, 0.62) * 0.66;
        const hit = ease(ramp(t, 0.18, 0.42));
        return (
          <>
            <group key="gate-smash" position={gatePos}>
              <Block position={[-0.45 - hit * 0.65, 0.55 - hit * 0.35, -hit * 0.45]} rotation={[hit * 1.1, 0, hit * 1.3]} size={[0.78, 1.0, 0.16]} color="#9a6b39" />
              <Block position={[0.45 + hit * 0.65, 0.55 - hit * 0.35, -hit * 0.45]} rotation={[-hit * 0.9, 0, -hit * 1.4]} size={[0.78, 1.0, 0.16]} color="#8c5f30" />
            </group>
            <group key="rico-cleave" position={ricoPos}>
              <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={faceTo(ricoPos, gatePos)} pose={chopPose(swingP)} face="angry">
                <HeldDiamondAxe scale={1.28} />
              </ServerPlayer>
            </group>
            {hit > 0.2 ? <Puffs position={on(PLACE.meadow, -0.8, 0.8, 3.6)} color="#c99456" count={16} size={0.24} /> : null}
          </>
        );
      },
    },
    // Cut 3 (1.36..2.03): Panicked pets bolt right out through the shattered gate opening!
    {
      cue: "2.chop",
      cut: 1.36,
      ...cam.push({ on: on(PLACE.meadow, -0.2, 0.85, 3.6), dist: 11.2, to: 9.6, yaw: -16, pitch: 12, fov: 50 }),
      zone: "meadow",
      look: "overworld-night",
      subjects: [subProp("bolt-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1]), subProp("bolt-sheep", [0, 0.65, 0], [0.95, 1.35, 1.1])],
      note: "Cut 3: Startled Grandpa wolf and Woolly sheep sprint rapidly out through the shattered fence opening into the night!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.meadow, -1.2, 0, 1.6), on(PLACE.meadow, -0.8, 0, 5.2), t, 0, 0.65);
        const ws = moveBetween(on(PLACE.meadow, 0.2, 0, 1.4), on(PLACE.meadow, 0.4, 0, 4.9), t, 0, 0.65);
        return (
          <>
            <group key="bolt-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance * 1.4} nameTag="Grandpa" time={t} />
            </group>
            <group key="bolt-sheep" position={ws.position}>
              <SheepPet rotationY={ws.rotationY} walkDist={ws.animDistance * 1.4} nameTag="Woolly" time={t} />
            </group>
            <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} position={on(PLACE.meadow, -2.2, 0, 4.4)} rotationY={0.9} animation="laugh" face="laugh" time={fastClock(t, 2.2)}>
              <HeldDiamondAxe scale={1.18} />
            </ServerPlayer>
          </>
        );
      },
    },

    // ---- 2.chase (2.40s) -> 2 high-speed forest chase cuts! ----
    {
      cue: "2.chase",
      ...cam.push({ on: on(PLACE.forest, 0, 1.0, 2.5), dist: 10.6, to: 9.0, yaw: -16, pitch: 10, fov: 50 }),
      zone: "forest",
      look: "overworld-night",
      subjects: [subActor("rico-chase"), subProp("flee-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "High-speed midnight chase: Rico sprints through dark pines waving his glowing vertical axe behind fleeing Grandpa wolf & Woolly sheep!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.forest, 0.5, 0, -0.5), on(PLACE.forest, 0.6, 0, 4.2), t, 0, 1.18);
        const ws = moveBetween(on(PLACE.forest, -0.8, 0, -0.2), on(PLACE.forest, -1.0, 0, 4.4), t, 0, 1.18);
        const wr = moveBetween(on(PLACE.forest, 0.0, 0, -2.8), on(PLACE.forest, 0.0, 0, 1.8), t, 0, 1.18);
        return (
          <>
            <group key="flee-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance * 1.5} nameTag="Grandpa" time={t} />
            </group>
            <SheepPet position={ws.position} rotationY={ws.rotationY} walkDist={ws.animDistance * 1.5} nameTag="Woolly" time={t} />
            <group key="rico-chase" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ff6b6b" head={<DiamondHelmet />} torso={<DiamondChest />} rotationY={wr.rotationY} animation={wr.moving ? "run" : "idle"} animDistance={wr.animDistance * 1.3} face="angry" time={fastClock(t, 2.3)}>
                <HeldDiamondAxe scale={1.2} />
              </ServerPlayer>
            </group>
          </>
        );
      },
    },
    {
      cue: "2.chase",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.forest, 0.35, 0.85, 4.4), dist: 9.4, to: 8.0, yaw: 8, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "forest",
      look: "overworld-night",
      subjects: [subProp("flee-wolf-cu", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Dramatic low forest close-up as Grandpa's glowing gold nametag races deeper into the shadowy spruce pines!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.forest, 0.5, 0, 2.2), on(PLACE.forest, 0.2, 0, 6.2), t, 0, 1.18);
        return (
          <>
            <group key="flee-wolf-cu" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance * 1.6} nameTag="Grandpa" time={t} />
            </group>
            <FoxPet position={on(PLACE.forest, -1.1, 0, 3.6 + t * 2.5)} rotationY={0.1} nameTag="Rusty" />
          </>
        );
      },
    },

    // ---- 2.msg (2.10s) -> 2 heartbreaking cuts: Owen rushes into empty meadow -> stunned crouch typing message! ----
    {
      cue: "2.msg",
      ...cam.push({ on: on(PLACE.meadow, -0.5, 1.05, 2.2), dist: 9.6, to: 8.2, yaw: -16, pitch: 10, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      subjects: [subActor("owen-empty")],
      note: "Heartbreaking discovery: Owen sprints out into his moonlit meadow and freezes seeing broken planks and empty grass!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, -0.5, 0, -0.2), on(PLACE.meadow, -0.5, 0, 2.4), t, 0, 0.65);
        return (
          <group key="owen-empty" position={w.position}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={w.moving ? w.rotationY : 0.15} animation={w.moving ? "run" : "lookAround"} animDistance={w.animDistance * 1.2} face="scared" time={fastClock(t, 2.0)} />
          </group>
        );
      },
    },
    {
      cue: "2.msg",
      cut: 1.05,
      ...cam.front({ actor: on(PLACE.meadow, -0.5, 0, 2.4), facing: 0.1, dist: 6.2, to: 5.2, side: 16, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-night",
      hud: { chat: [{ sender: "Owen", text: "typing...", color: "#9ee2ff" }] },
      subjects: [subActor("owen-type")],
      note: "Intimate grief angle: Owen sinks slowly into quickCrouchPose over empty dark grass with tears welling!",
      stage: (t) => (
        <group key="owen-type" position={on(PLACE.meadow, -0.5, 0, 2.4 + t * 0.15)}>
          <ServerPlayer role="hero" nameTag="Owen" rotationY={0.14} pose={quickCrouchPose(ramp(t, 0, 0.45), false)} tears={1} face="sad" />
        </group>
      ),
    },

    // ---- 2.quit (2.80s) -> 2 deeply emotional cuts: heartbroken plea -> tragic disconnect poof! ----
    {
      cue: "2.quit",
      ...cam.front({ actor: on(PLACE.meadow, 0.35, 0, 1.8), facing: 0.1, dist: 6.0, to: 5.1, side: -14, pitch: 8, fov: 46 }),
      zone: "meadow",
      look: "overworld-night",
      hud: {
        chat: [
          { sender: "Owen", text: "Please do not let them despawn.", color: "#9ee2ff" },
        ],
      },
      subjects: [subActor("owen-plea")],
      note: "Emotional climax of Act 1: Owen gazes downward with glistening tears as his final plea appears in server chat!",
      stage: (t) => (
        <group key="owen-plea" position={on(PLACE.meadow, 0.35, Math.sin(t * 3) * 0.04, 1.8)}>
          <ServerPlayer role="hero" nameTag="Owen" rotationY={0.12} pose={sadPose(t)} tears={1} face="sad" />
        </group>
      ),
    },
    {
      cue: "2.quit",
      cut: 1.4,
      ...cam.push({ on: on(PLACE.meadow, 0.35, 1.0, 1.8), dist: 7.4, to: 8.8, yaw: 16, pitch: 12, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      hud: {
        chat: [
          { sender: "Owen", text: "Please do not let them despawn.", color: "#9ee2ff" },
          { text: "Owen left the game", color: "#ffd84d" },
        ],
      },
      subjects: [subProp("quit-puff", [0, 0.8, 0], [1.2, 1.5, 1.2])],
      note: "Tragic disconnect beat: Owen vanishes in soft white log-out puffs as camera pulls back over the empty moonlit grass!",
      stage: (t) => {
        const gone = t >= 0.45;
        return (
          <>
            {!gone ? (
              <group position={on(PLACE.meadow, 0.35, 0, 1.8)} scale={1 - ramp(t, 0.25, 0.45) * 0.3}>
                <ServerPlayer role="hero" nameTag="Owen" rotationY={0.12} pose={sadPose(t)} tears={1} face="sad" />
              </group>
            ) : null}
            <group key="quit-puff" position={on(PLACE.meadow, 0.35, 0.3 + t * 0.35, 1.8)}>
              <Puffs position={[0, 0.6, 0]} color="#c4d4ea" count={gone ? 14 : 4} size={0.22} />
            </group>
          </>
        );
      },
    },
  ],
});
