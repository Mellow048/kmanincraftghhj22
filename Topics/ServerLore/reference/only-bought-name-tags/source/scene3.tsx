import type React from "react";
import {
  Block,
  FloatingHearts,
  FoxPet,
  HeldNameTag,
  IronAnvil,
  IronGolem,
  NameTagVaultChest,
  PLACE,
  Puffs,
  ServerPlayer,
  SheepPet,
  Sign,
  SoundRings,
  SubscribeSign,
  WolfPet,
  cam,
  ease,
  faceTo,
  fastClock,
  moveBetween,
  on,
  openChestPose,
  pop,
  quickCrouchPose,
  ramp,
  reachGrabPose,
  sadPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Film 2 Scene 3 (13 cues -> 26 triumphant, joyful, physical payoff sub-cuts!):
 * - Golden Server-Wide Alert & 20-player Rescue Rally!
 * - High-speed pine forest rescue finding ALL 3 named pets alive!
 * - Cherry Sanctuary construction montage + Twin Iron Golems + Physical NameTagVaultChest Opening!
 * - Heartwarming Grandpa Wolf Sprint Reunion + Floating Hearts + Rico Physically Carrying & Dropping Iron Anvil!
 * - Iconic lively 3D Subscribe finale!
 * Cues: 5.ping .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Nobody Despawns Here",
  shots: [
    // ---- 5.ping (2.00s) -> 2 cuts: Owner sends golden alert -> expanding golden alert rings across SMP plaza! ----
    {
      cue: "5.ping",
      ...cam.push({ on: on(PLACE.market, 0, 1.25, 0.5), dist: 7.4, to: 6.2, yaw: -16, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "SERVER ALERT: FIND OWEN'S PETS!", color: "#ffd84d" } },
      impacts: [{ at: 0.28, amp: 0.12, dur: 0.2 }],
      subjects: [subActor("owner-ping")],
      note: "Server Owner leaps forward raising his arm broadcasting a shimmering golden server-wide alert!",
      stage: (t) => (
        <>
          <group key="owner-ping" position={on(PLACE.market, 0, Math.abs(Math.sin(t * 7)) * 0.2, 0.5)}>
            <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown badge="!" badgePopStart={0.1} rotationY={0.14} animation="cheer" face="brave" time={fastClock(t, 2.3)} />
          </group>
          <SoundRings position={on(PLACE.market, 0, 2.0, 0.5)} color="#ffd84d" t={t} />
        </>
      ),
    },
    {
      cue: "5.ping",
      cut: 1.0,
      ...cam.crane({ on: on(PLACE.market, 0, 1.3, 0.5), dist: 12.2, toDist: 10.6, yaw: 18, fromPitch: 24, toPitch: 12, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { chat: [{ sender: "OWNER", text: "EVERYONE ONLINE NOW! HELP OWEN!", color: "#ffd84d" }] },
      subjects: [subActor("owner-wide")],
      note: "Sweeping golden alert rings ripple outward across the sunlit SMP square as players begin spawning in!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.market, -3.2, 0, 1.5), on(PLACE.market, -1.6, 0, 0.8), t, 0, 0.95);
        const w2 = moveBetween(on(PLACE.market, 3.2, 0, 1.4), on(PLACE.market, 1.6, 0, 0.8), t, 0, 0.95);
        return (
          <>
            <group key="owner-wide" position={on(PLACE.market, 0, Math.abs(Math.sin(t * 6)) * 0.14, 0.5)}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={0} animation="point" face="brave" time={fastClock(t, 2.2)} />
            </group>
            <ServerPlayer role="friendA" nameTag="Jax" position={w1.position} rotationY={w1.rotationY} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance * 1.25} face="brave" time={fastClock(t, 2.2)} />
            <ServerPlayer role="friendB" nameTag="Kev" position={w2.position} rotationY={w2.rotationY} animation={w2.moving ? "run" : "cheer"} animDistance={w2.animDistance * 1.25} face="brave" time={fastClock(t, 2.2, 0.4)} />
            <SoundRings position={on(PLACE.market, 0, 1.9, 0.5)} color="#ffd84d" t={t} />
          </>
        );
      },
    },

    // ---- 5.rally (1.97s) -> 5-player rallying sprint burst! ----
    {
      cue: "5.rally",
      ...cam.push({ on: on(PLACE.market, 0, 1.15, 0.8), dist: 13.8, to: 12.0, yaw: -12, pitch: 11, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "20 PLAYERS ONLINE!", color: "#4ce87a" } },
      subjects: [subActor("r1"), subActor("r2"), subActor("r3")],
      note: "Heroic SMP rally: players burst in from every corner raising torches and cheering behind the Server Owner!",
      stage: (t) => {
        const p1 = moveBetween(on(PLACE.market, -1.9, 0, 2.0), on(PLACE.market, -1.1, 0, 1.0), t, 0, 1.1);
        const p2 = moveBetween(on(PLACE.market, 1.9, 0, 2.0), on(PLACE.market, 1.1, 0, 1.0), t, 0, 1.1);
        const p3 = moveBetween(on(PLACE.market, -1.4, 0, -2.2), on(PLACE.market, -0.6, 0, -0.2), t, 0.1, 1.2);
        const p4 = moveBetween(on(PLACE.market, 1.4, 0, -2.2), on(PLACE.market, 0.6, 0, -0.2), t, 0.1, 1.2);
        return (
          <>
            <group key="r1" position={p1.position}>
              <ServerPlayer role="friendA" nameTag="Jax" torch rotationY={p1.moving ? p1.rotationY : 0.2} animation={p1.moving ? "run" : "cheer"} animDistance={p1.animDistance * 1.2} face="brave" time={fastClock(t, 2.2)} />
            </group>
            <group key="r2" position={p2.position}>
              <ServerPlayer role="friendB" nameTag="Kev" torch rotationY={p2.moving ? p2.rotationY : -0.2} animation={p2.moving ? "run" : "cheer"} animDistance={p2.animDistance * 1.2} face="brave" time={fastClock(t, 2.2, 0.3)} />
            </group>
            <group key="r3" position={on(PLACE.market, 0, Math.abs(Math.sin(t * 7)) * 0.2, 0.4)}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={0} animation="cheer" face="grin" time={fastClock(t, 2.2)} />
            </group>
            <ServerPlayer role="friendC" nameTag="Maya" torch position={p3.position} rotationY={p3.moving ? p3.rotationY : 0.1} animation={p3.moving ? "run" : "cheer"} animDistance={p3.animDistance * 1.2} face="grin" time={fastClock(t, 2.2, 0.6)} />
            <ServerPlayer role="griefer" nameTag="Sam" position={p4.position} rotationY={p4.moving ? p4.rotationY : -0.1} animation={p4.moving ? "run" : "wave"} animDistance={p4.animDistance * 1.2} face="brave" time={fastClock(t, 2.2, 0.9)} />
          </>
        );
      },
    },

    // ---- 5.search (2.03s) -> 2 fast pine-forest search cuts with glowing torches! ----
    {
      cue: "5.search",
      ...cam.push({ on: on(PLACE.forest, 0, 1.15, 1.2), dist: 12.2, to: 10.4, yaw: 8, pitch: 10, fov: 50 }),
      zone: "forest",
      look: "lantern-night",
      subjects: [subActor("s1"), subActor("s2")],
      note: "Urgent rescue sprint down the open pine trail: torch-bearing SMP players race forward shouting GRANDPA! WOOLLY!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.forest, -0.85, 0, -2.0), on(PLACE.forest, -0.85, 0, 3.6), t, 0, 1.0);
        const w2 = moveBetween(on(PLACE.forest, 0.85, 0, -1.6), on(PLACE.forest, 0.85, 0, 4.0), t, 0, 1.0);
        return (
          <>
            <group key="s1" position={w1.position}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown torch light={1.4} rotationY={w1.rotationY} animation={w1.moving ? "run" : "idle"} animDistance={w1.animDistance * 1.25} face="brave" time={fastClock(t, 2.3)} />
            </group>
            <group key="s2" position={w2.position}>
              <ServerPlayer role="friendA" nameTag="Jax" torch light={1.2} rotationY={w2.rotationY} animation={w2.moving ? "run" : "idle"} animDistance={w2.animDistance * 1.25} face="wow" time={fastClock(t, 2.3, 0.4)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.search",
      cut: 1.02,
      ...cam.push({ on: on(PLACE.forest, 0.0, 1.15, 2.6), dist: 9.6, to: 8.2, yaw: -16, pitch: 10, fov: 50 }),
      zone: "forest",
      look: "lantern-night",
      hud: { chat: [{ sender: "Maya", text: "OVER HERE!! I SEE HIS TAG!!", color: "#4ce87a" }] },
      subjects: [subActor("maya-spot")],
      note: "Maya sprints forward waving her torch high shouting OVER HERE as golden glow flickers ahead!",
      stage: (t) => {
        const wm = moveBetween(on(PLACE.forest, -1.4, 0, 1.0), on(PLACE.forest, 0.0, 0, 2.8), t, 0, 0.72);
        return (
          <group key="maya-spot" position={wm.position}>
            <ServerPlayer role="friendC" nameTag="Maya" torch light={1.6} badge="!" badgePopStart={0.2} rotationY={wm.moving ? wm.rotationY : 0.15} animation={wm.moving ? "run" : "point"} animDistance={wm.animDistance * 1.2} face="grin" time={fastClock(t, 2.3)} />
          </group>
        );
      },
    },

    // ---- 5.found (2.60s) -> 2 jubilant discovery cuts: ALL 3 pets glowing alive -> joyful crouch hug! ----
    {
      cue: "5.found",
      ...cam.push({ on: on(PLACE.forest, 0, 0.9, 1.2), dist: 9.8, to: 8.2, yaw: 16, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "forest",
      look: "lantern-night",
      hud: { banner: { text: "0 PETS DESPAWNED! ALL ALIVE!", color: "#4ce87a" } },
      subjects: [subProp("found-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1]), subProp("found-sheep", [0, 0.65, 0], [0.95, 1.35, 1.1])],
      note: "Triumphant discovery! Grandpa Wolf, Woolly Sheep, and Maple Fox huddle safe & sound under glowing name tags!",
      stage: (t) => (
        <>
          <group key="found-wolf" position={on(PLACE.forest, -0.75, Math.abs(Math.sin(t * 6.5)) * 0.16, 1.2)}>
            <WolfPet rotationY={0.35} sit nameTag="Grandpa" time={t} />
          </group>
          <group key="found-sheep" position={on(PLACE.forest, 0.85, Math.abs(Math.sin(t * 6.0 + 1)) * 0.12, 1.1)}>
            <SheepPet rotationY={-0.35} nameTag="Woolly" time={t} />
          </group>
          <FoxPet position={on(PLACE.forest, 0.05, 0, 0.35)} rotationY={0.1} nameTag="Rusty" />
          <FloatingHearts position={on(PLACE.forest, 0, 1.4, 1.1)} count={8} t={t} />
        </>
      ),
    },
    {
      cue: "5.found",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.forest, -0.2, 0.9, 1.4), dist: 7.4, to: 6.2, yaw: -18, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "forest",
      look: "lantern-night",
      subjects: [subActor("owner-hug"), subProp("found-wolf-cu", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Joyful relief beat: Server Owner drops into quickCrouchPose grinning warmly beside Grandpa Wolf!",
      stage: (t) => {
        const ownerPos = on(PLACE.forest, -0.95, 0, 1.45);
        const wolfPos = on(PLACE.forest, 0.25, 0, 1.35);
        return (
          <>
            <group key="owner-hug" position={ownerPos}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={faceTo(ownerPos, wolfPos)} pose={quickCrouchPose(ramp(t, 0, 0.32), true)} face="grin" />
            </group>
            <group key="found-wolf-cu" position={on(PLACE.forest, 0.25, Math.abs(Math.sin(t * 7)) * 0.14, 1.35)}>
              <WolfPet rotationY={faceTo(wolfPos, ownerPos)} sit nameTag="Grandpa" time={t} />
            </group>
            <FloatingHearts position={on(PLACE.forest, 0.25, 1.35, 1.35)} count={7} t={t} />
          </>
        );
      },
    },

    // ---- 5.build (2.67s) -> 2 energetic construction montage cuts! ----
    {
      cue: "5.build",
      ...cam.crane({ on: on(PLACE.sanctuary, 0, 1.2, 0.6), onTo: on(PLACE.sanctuary, 0, 1.3, 0.6), dist: 12.6, toDist: 10.6, yaw: -20, fromPitch: 24, toPitch: 12, fov: 50 }),
      zone: "sanctuary",
      look: "overworld-day",
      hud: { clock: "CHERRY SANCTUARY · BUILDING!" },
      subjects: [subActor("b1"), subActor("b2")],
      note: "Energetic community building montage: five SMP players dash around placing pink cherry wood posts & blossoms with wood dust bursts!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.sanctuary, -1.7, 0, -1.4), on(PLACE.sanctuary, -1.0, 0, 0.8), t, 0, 1.25);
        const w2 = moveBetween(on(PLACE.sanctuary, 1.7, 0, -1.4), on(PLACE.sanctuary, 1.0, 0, 0.8), t, 0, 1.25);
        const w3 = moveBetween(on(PLACE.sanctuary, -0.2, 0, -1.8), on(PLACE.sanctuary, 0.2, 0, 0.6), t, 0, 1.25);
        return (
          <>
            <group key="b1" position={w1.position}>
              <ServerPlayer role="friendA" nameTag="Jax" rotationY={w1.rotationY} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance * 1.2} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="b2" position={w2.position}>
              <ServerPlayer role="friendB" nameTag="Kev" rotationY={w2.rotationY} animation={w2.moving ? "run" : "cheer"} animDistance={w2.animDistance * 1.2} face="laugh" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <ServerPlayer role="friendC" nameTag="Maya" position={w3.position} rotationY={w3.rotationY} animation={w3.moving ? "run" : "wave"} animDistance={w3.animDistance * 1.2} face="grin" time={fastClock(t, 2.2, 0.8)} />
            <Puffs position={on(PLACE.sanctuary, 0, 1.8, -1.6)} color="#ffb6d5" count={14} size={0.22} />
          </>
        );
      },
    },
    {
      cue: "5.build",
      cut: 1.32,
      ...cam.push({ on: on(PLACE.sanctuary, 0, 1.3, 0.4), dist: 10.6, to: 9.0, yaw: 18, pitch: 9, fov: 50, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-day",
      subjects: [subActor("owner-build"), subActor("maya-build")],
      note: "Builders cheer beneath falling pink blossoms as the gleaming Cherry Sanctuary completes!",
      stage: (t) => (
        <>
          <group key="owner-build" position={on(PLACE.sanctuary, -0.9, Math.abs(Math.sin(t * 7)) * 0.2, 0.6)}>
            <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={0.28} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <group key="maya-build" position={on(PLACE.sanctuary, 0.9, Math.abs(Math.sin(t * 7 + 1.2)) * 0.2, 0.6)}>
            <ServerPlayer role="friendC" nameTag="Maya" rotationY={-0.28} animation="jump" face="grin" time={fastClock(t, 2.2, 0.5)} />
          </group>
          <Puffs position={on(PLACE.sanctuary, 0, 2.2, 0.2)} color="#ff9ec8" count={12} size={0.18} />
        </>
      ),
    },

    // ---- 5.golem (2.43s) -> 2 heroic cuts: twin Iron Golems standing guard -> sweet poppy close-up! ----
    {
      cue: "5.golem",
      ...cam.push({ on: on(PLACE.sanctuary, 0, 1.5, -1.6), dist: 12.6, to: 10.8, yaw: -14, pitch: 9, fov: 50 }),
      zone: "sanctuary",
      look: "overworld-day",
      hud: { banner: { text: "IRON GOLEM PROTECTORS!", color: "#7cffaa" } },
      subjects: [subProp("golem-l", [0, 1.35, 0], [1.4, 2.6, 1.0]), subProp("golem-r", [0, 1.35, 0], [1.4, 2.6, 1.0])],
      note: "Heroic reveal: twin mighty Iron Golems step into place flanking the pink cherry sanctuary gate!",
      stage: (t) => (
        <>
          <group key="golem-l" position={on(PLACE.sanctuary, -1.65, Math.abs(Math.sin(t * 4)) * 0.08, -1.6)}>
            <IronGolem rotationY={0.22} />
          </group>
          <group key="golem-r" position={on(PLACE.sanctuary, 1.65, Math.abs(Math.sin(t * 4 + 1.4)) * 0.08, -1.6)}>
            <IronGolem rotationY={-0.22} />
          </group>
          <WolfPet position={on(PLACE.sanctuary, 0, 0, 0.4)} rotationY={0.1} sit nameTag="Grandpa" time={t} />
        </>
      ),
    },
    {
      cue: "5.golem",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.sanctuary, -1.65, 1.55, -1.5), dist: 7.4, to: 6.2, yaw: 18, pitch: 5, fov: 46, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-day",
      subjects: [subProp("golem-poppy", [0, 1.35, 0], [1.4, 2.6, 1.0])],
      note: "Heartwarming low close-up on the friendly Iron Golem gently holding a bright red poppy blossom!",
      stage: (t) => (
        <>
          <group key="golem-poppy" position={on(PLACE.sanctuary, -1.65, Math.sin(t * 4) * 0.05, -1.6)}>
            <IronGolem rotationY={0.24} />
            <group position={[0.42, 1.42 + Math.sin(t * 5) * 0.05, 0.72]}>
              <Block position={[0, -0.14, 0]} size={[0.05, 0.28, 0.05]} color="#3a9d3a" />
              <Block position={[0, 0.04, 0]} size={[0.18, 0.16, 0.18]} color="#ff3b4e" emissive="#d82032" emissiveIntensity={0.35} />
            </group>
          </group>
        </>
      ),
    },

    // ---- 5.chest2 (2.70s) -> 2 PHYSICAL PAYOFF CUTS: Owner opens wide vault chest -> gleaming overflowing Name Tags! ----
    {
      cue: "5.chest2",
      ...cam.push({ on: on(PLACE.sanctuary, 0, 1.0, 0.5), dist: 9.2, to: 7.8, yaw: -34, pitch: 11, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owner-vault"), subProp("vault-chest", [0, 0.6, 0], [2.0, 1.3, 1.1])],
      note: "Physical lid-lift (ZERO magic chest!): Server Owner leans over gripping the Double Chest lid (`openChestPose`) flinging it wide open!",
      stage: (t) => {
        const chestPos = on(PLACE.sanctuary, 0, 0, -0.2);
        const ownerPos = on(PLACE.sanctuary, 0, 0, 0.95);
        const p = ramp(t, 0.05, 1.25);
        const openAmt = ease(ramp(p, 0.35, 0.92));
        return (
          <>
            <group key="owner-vault" position={ownerPos}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={faceTo(ownerPos, chestPos)} pose={openChestPose(p)} face="grin" />
            </group>
            <group key="vault-chest" position={chestPos}>
              <NameTagVaultChest open={openAmt} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.chest2",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.sanctuary, 0, 0.95, -0.2), dist: 7.4, to: 6.2, yaw: 12, pitch: 20, fov: 48, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { banner: { text: "CHEST FULL OF NAME TAGS!", color: "#ffe46b" } },
      subjects: [subProp("vault-chest-cu", [0, 0.6, 0], [2.0, 1.3, 1.1])],
      note: "Dazzling golden close-up inside the wide oak chest overflowing with dozens of gleaming 3D golden-ringed Name Tags!",
      stage: (t) => (
        <>
          <group key="vault-chest-cu" position={on(PLACE.sanctuary, 0, Math.sin(t * 5) * 0.04, -0.2)} scale={0.94 + ease(ramp(t, 0, 0.6)) * 0.12}>
            <NameTagVaultChest open={1} />
          </group>
          <Puffs position={on(PLACE.sanctuary, 0, 1.2, -0.2)} color="#ffe46b" count={12} size={0.16} />
        </>
      ),
    },

    // ---- 5.sign (2.57s) -> 2 cuts: Owner physically hangs sign (`reachGrabPose`) -> proud sign reveal! ----
    {
      cue: "5.sign",
      ...cam.push({ on: on(PLACE.sanctuary, 0, 1.45, -1.6), dist: 8.6, to: 7.4, yaw: 24, pitch: 8, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owner-hang"), subProp("sanct-sign-a", [0, 2.0, 0], [1.9, 1.1, 0.3])],
      note: "Physical sign hanging: Server Owner reaches high (`reachGrabPose`) bolting the oak sanctuary sign cleanly onto the arch!",
      stage: (t) => {
        const p = ramp(t, 0.05, 1.1);
        const ownerPos = on(PLACE.sanctuary, -0.65, 0, -1.2);
        return (
          <>
            <group key="owner-hang" position={ownerPos}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={0.42} pose={reachGrabPose(p, true)} face="grin" />
            </group>
            <group key="sanct-sign-a" position={on(PLACE.sanctuary, 0.25, 0, -2.1)} scale={0.7 + ease(p) * 0.35}>
              <Sign title="NOBODY DESPAWNS" subtitle="HERE" position={[0, 2.0, 0]} />
            </group>
            {p > 0.5 ? <Puffs position={on(PLACE.sanctuary, 0.25, 2.1, -2.0)} color="#ffe46b" count={10} size={0.16} /> : null}
          </>
        );
      },
    },
    {
      cue: "5.sign",
      cut: 1.28,
      ...cam.push({ on: on(PLACE.sanctuary, 0.25, 1.95, -2.0), dist: 6.2, to: 5.0, yaw: -12, pitch: 4, fov: 46, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subProp("sanct-sign-cu", [0, 2.0, 0], [1.9, 1.1, 0.3])],
      note: "Hero sign close-up gleaming under sunset blossoms: NOBODY DESPAWNS HERE!",
      stage: (t) => (
        <group key="sanct-sign-cu" position={on(PLACE.sanctuary, 0.25, Math.sin(t * 4) * 0.04, -2.1)} scale={1.08}>
          <Sign title="NOBODY DESPAWNS" subtitle="HERE" position={[0, 2.0, 0]} />
        </group>
      ),
    },

    // ---- 6.join (2.47s) -> 2 golden reunion spawn cuts: Owen spawns expecting empty grass -> gasps amazed! ----
    {
      cue: "6.join",
      ...cam.front({ actor: on(PLACE.sanctuary, 0, 0, 3.2), facing: 0.1, dist: 6.6, to: 5.6, side: -16, pitch: 8, fov: 46 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { chat: [{ text: "Owen joined the game", color: "#4ce87a" }] },
      subjects: [subActor("owen-spawn")],
      note: "Golden sunset log-in: Owen materializes in warm sparkles head bowed expecting empty grass!",
      stage: (t) => {
        const sc = ease(ramp(t, 0, 0.38));
        return (
          <>
            <group key="owen-spawn" position={on(PLACE.sanctuary, 0, (1 - sc) * 0.35, 3.2)} scale={0.3 + sc * 0.7}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={0.14} pose={sadPose(t)} face="uneasy" />
            </group>
            <Puffs position={on(PLACE.sanctuary, 0, 1.0, 3.2)} color="#ffe46b" count={10} size={0.16} />
          </>
        );
      },
    },
    {
      cue: "6.join",
      cut: 1.24,
      ...cam.front({ actor: on(PLACE.sanctuary, 0, 0, 3.2), facing: 0.1, dist: 6.0, to: 5.0, side: 18, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owen-amazed")],
      note: "Heartwarming realization close-up: Owen lifts his head wide-eyed smiling with happy tears seeing the glowing Cherry Sanctuary!",
      stage: (t) => {
        const st = moveBetween(on(PLACE.sanctuary, 0, 0, 3.3), on(PLACE.sanctuary, 0, 0, 2.85), t, 0, 0.65);
        return (
          <group key="owen-amazed" position={st.position}>
            <ServerPlayer role="hero" nameTag="Owen" badge="!" badgePopStart={0.1} rotationY={0.15} animation={st.moving ? "walk" : "idle"} animDistance={st.animDistance} face="wow" time={fastClock(t, 1.8)} />
          </group>
        );
      },
    },

    // ---- 6.run (1.93s) -> blazing joyous reunion sprint of Grandpa Wolf straight into Owen's open crouching arms! ----
    {
      cue: "6.run",
      ...cam.push({ on: on(PLACE.sanctuary, 0, 0.85, 2.0), dist: 9.2, to: 7.6, yaw: 24, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owen-catch"), subProp("grandpa-sprint", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Pure joy! Grandpa Wolf sprints full-speed through blooming cherry flowers straight into Owen's crouching arms as hearts burst!",
      stage: (t) => {
        const owenPos = on(PLACE.sanctuary, -0.35, 0, 2.8);
        const ww = moveBetween(on(PLACE.sanctuary, 0.4, 0, -1.2), on(PLACE.sanctuary, 0.25, 0, 2.15), t, 0, 1.38);
        const reached = !ww.moving;
        return (
          <>
            <group key="owen-catch" position={owenPos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(owenPos, ww.position)} pose={quickCrouchPose(ramp(t, 0.4, 0.95), true)} face="laugh" />
            </group>
            <group key="grandpa-sprint" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance * 1.6} sit={reached} nameTag="Grandpa" time={t} />
            </group>
            {reached ? <FloatingHearts position={on(PLACE.sanctuary, 0, 1.35, 2.4)} count={10} t={t} /> : null}
          </>
        );
      },
    },

    // ---- 6.hearts (2.17s) -> 2 overflowing-hearts emotional payoff cuts! ----
    {
      cue: "6.hearts",
      ...cam.orbit({ on: on(PLACE.sanctuary, 0, 1.1, 2.2), dist: 9.6, yaw: -16, yawTo: 16, pitch: 10, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owen-hearts"), subProp("grandpa-h", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Golden sunset triumph: Owen beams quietly with happy tears surrounded by Grandpa, Woolly, Maple, and floating crimson hearts everywhere!",
      stage: (t) => (
        <>
          <group key="owen-hearts" position={on(PLACE.sanctuary, -0.25, Math.abs(Math.sin(t * 4.5)) * 0.08, 2.3)}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.14} animation="idle" face="grin" tears={0.6} time={fastClock(t, 1.6)} />
          </group>
          <group key="grandpa-h" position={on(PLACE.sanctuary, 0.75, Math.abs(Math.sin(t * 6)) * 0.14, 2.25)}>
            <WolfPet rotationY={-0.45} sit nameTag="Grandpa" time={t} />
          </group>
          <SheepPet position={on(PLACE.sanctuary, -1.45, 0, 1.9)} rotationY={0.45} nameTag="Woolly" time={t} />
          <FoxPet position={on(PLACE.sanctuary, 1.45, 0, 1.7)} rotationY={-0.6} nameTag="Rusty" />
          <FloatingHearts position={on(PLACE.sanctuary, 0, 1.5, 2.2)} count={14} spread={2.4} t={t} />
        </>
      ),
    },

    // ---- 6.sorry (2.77s!) -> 2 PHYSICAL REDEMPTION CUTS: Rico walks up carrying Iron Anvil & drops it gently -> bows typing "sorry Owen"! ----
    {
      cue: "6.sorry",
      ...cam.push({ on: on(PLACE.sanctuary, 0.1, 1.0, 2.1), dist: 9.4, to: 8.0, yaw: -18, pitch: 10, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      impacts: [{ at: 1.05, amp: 0.14, dur: 0.2 }],
      subjects: [subActor("rico-carry"), subActor("owen-forgive")],
      note: "Cut 1 (Physical redemption!): Bully Rico walks humbly up to Owen carrying a heavy Iron Anvil, kneels (`quickCrouchPose`) setting it gently onto the grass with dust puff!",
      stage: (t) => {
        const owenPos = on(PLACE.sanctuary, -1.05, 0, 2.15);
        const wr = moveBetween(on(PLACE.sanctuary, 1.85, 0, 1.7), on(PLACE.sanctuary, 0.65, 0, 2.15), t, 0, 0.85);
        const dropP = ease(ramp(t, 0.82, 1.18));
        const anvilPos: [number, number, number] = wr.moving
          ? [wr.position[0] - 0.35, 0.92, wr.position[2] + 0.12]
          : [0.05, (1 - dropP) * 0.92, 2.15];
        return (
          <>
            <group key="owen-forgive" position={owenPos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={0.75} animation="idle" lookAt={wr.position} face="wow" time={fastClock(t)} />
            </group>
            <group key="rico-carry" position={wr.position}>
              <ServerPlayer
                role="bully"
                nameTag="Rico"
                nameTagColor="#ffd84d"
                rotationY={wr.moving ? wr.rotationY : faceTo(wr.position, owenPos)}
                animation={wr.moving ? "walk" : "idle"}
                animDistance={wr.animDistance * 1.15}
                arms={wr.moving ? "hold" : undefined}
                pose={wr.moving ? undefined : quickCrouchPose(dropP, true)}
                face="sad"
                time={fastClock(t, 1.7)}
              />
            </group>
            <IronAnvil position={on(PLACE.sanctuary, anvilPos[0], anvilPos[1], anvilPos[2])} scale={0.85} />
            {dropP > 0.7 ? <Puffs position={on(PLACE.sanctuary, 0.05, 0.15, 2.15)} color="#d8d4c8" count={8} size={0.16} /> : null}
          </>
        );
      },
    },
    {
      cue: "6.sorry",
      cut: 1.38,
      ...cam.push({ on: on(PLACE.sanctuary, -0.1, 1.05, 2.15), dist: 8.0, to: 6.8, yaw: 16, pitch: 9, fov: 46, ease: "outExpo" }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { chat: [{ sender: "Rico", text: "sorry Owen. take this anvil.", color: "#ffd84d" }] },
      subjects: [subActor("rico-sorry-cu"), subActor("owen-smile-cu")],
      note: "Cut 2: Heartwarming reconciliation — Rico offers a golden Name Tag over the Iron Anvil as Owen breaks into a warm forgiving grin!",
      stage: (t) => (
        <>
          <group key="owen-smile-cu" position={on(PLACE.sanctuary, -1.0, Math.abs(Math.sin(t * 5)) * 0.08, 2.15)}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.75} animation="wave" face="grin" time={fastClock(t, 1.8)} />
          </group>
          <group key="rico-sorry-cu" position={on(PLACE.sanctuary, 0.75, 0, 2.15)}>
            <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ffd84d" rotationY={-0.75} pose={reachGrabPose(ramp(t, 0, 0.45), false)} face="smile">
              <HeldNameTag scale={1.15} glow={0.45} />
            </ServerPlayer>
          </group>
          <IronAnvil position={on(PLACE.sanctuary, -0.08, 0, 2.15)} scale={0.85} />
          <FloatingHearts position={on(PLACE.sanctuary, -0.08, 1.4, 2.15)} count={6} t={t} />
        </>
      ),
    },

    // ---- 6.cta (1.97s) -> iconic lively 3D Subscribe finale! ----
    {
      cue: "6.cta",
      ...cam.orbit({ on: on(PLACE.sanctuary, 0, 1.5, 1.6), dist: 10.6, yaw: -16, yawTo: 16, pitch: 8, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { subscribe: true },
      subjects: [subActor("owen-cta"), subProp("cta-sign", [0, 2.35, 0], [1.8, 1.2, 0.4]), subProp("cta-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Iconic emotional Subscribe finale: Owen, Grandpa Wolf, Server Owner, redeemed Rico, and builders jump cheering beneath the bright 3D red SUBSCRIBE sign!",
      stage: (t) => (
        <>
          <group key="owen-cta" position={on(PLACE.sanctuary, -0.55, Math.abs(Math.sin(t * 7)) * 0.2, 2.0)}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.16} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <group key="cta-wolf" position={on(PLACE.sanctuary, 0.55, Math.abs(Math.sin(t * 6.8)) * 0.16, 2.1)}>
            <WolfPet rotationY={-0.2} sit nameTag="Grandpa" time={t} />
          </group>
          <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown position={on(PLACE.sanctuary, -1.75, 0, 1.5)} rotationY={0.35} animation="cheer" face="grin" time={fastClock(t, 2.1, 0.3)} />
          <ServerPlayer role="bully" nameTag="Rico" nameTagColor="#ffd84d" position={on(PLACE.sanctuary, 1.75, 0, 1.5)} rotationY={-0.35} animation="wave" face="smile" time={fastClock(t, 2.1, 0.6)} />
          <FloatingHearts position={on(PLACE.sanctuary, 0, 1.6, 2.0)} count={10} spread={2.2} t={t} />
          <group key="cta-sign" position={on(PLACE.sanctuary, 0, 0, 0.4)}>
            <SubscribeSign position={[0, 2.35, 0]} scale={1.12 * Math.max(0.5, pop(t, 0.12))} />
          </group>
        </>
      ),
    },
  ],
});
