import {
  Bubble,
  DiamondArmorStand,
  FloatingHeart,
  GoldenRailSegment,
  LeoPlayer,
  MinecartProp,
  PLACE,
  Puffs,
  RailsBackgroundLife,
  ServerCrowd,
  ServerPlayer,
  SubscribeSign,
  cam,
  chestPickupPose,
  clamp01,
  ease,
  on,
  playerSub,
  pop,
  propSub,
  storyScene,
  timing,
  travel,
  turnAngle,
} from "./kit";

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Overnight Golden Rail Build, No-Mouse Minecart Ride & Subscribe",
  shots: [
    // 6.build (2.23s -> split at 1.12s: Kai & Rex laying golden rails -> Rex kneeling locking curve!)
    {
      cue: "6.build",
      subjects: [playerSub("kai"), playerSub("rex")],
      ...cam.track({
        from: on(PLACE.rails, -1.2, 0, 1.4),
        to: on(PLACE.rails, 1.4, 0, 1.4),
        sideDist: 4.81,
        side: 1,
        lead: 5.29,
        height: 1.9,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-golden",
      note: "Fast front-3/4 tracking shot as Kai and repentant Rex work side by side snapping golden powered rails onto the grass!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.rails, -1.5, 0, 1.15), on(PLACE.rails, 1.0, 0, 1.15), p);
        const b = travel(on(PLACE.rails, -1.0, 0, 1.75), on(PLACE.rails, 1.5, 0, 1.75), p);
        return (
          <>
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance * 1.35} face="grin" time={t}>
              <GoldenRailSegment position={[0, 0, 0.2]} length={0.65} />
            </ServerPlayer>
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance * 1.35} face="smile" time={t} />
            <Puffs position={on(PLACE.rails, 0, 0.25, 0.3)} count={8} spread={1.2} />
            <RailsBackgroundLife t={t} />
          </>
        );
      },
    },
    {
      cue: "6.build",
      cut: 1.12,
      subjects: [playerSub("rex"), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, 1.5, 0.95, 0.4),
        dist: 6.8,
        distTo: 5.6,
        fromYaw: -26,
        toYaw: 20,
        pitch: 12,
        fov: 45,
      }),
      zone: "rails",
      look: "overworld-golden",
      note: "Close physical beat: Rex kneels down locking a gleaming golden rail curve into place while Owner cheers him on!",
      stage: (t, { p }) => {
        const dip = Math.sin(clamp01(p * 1.4) * Math.PI) * 0.7;
        return (
          <>
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.rails, 2.0, 0, 0.4)} rotationY={-0.45} pose={chestPickupPose(dip, true)} face="smile" time={t} />
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, 0.85, 0, 0.5)} rotationY={0.35} animation="cheer" face="grin" time={t} />
            <Puffs position={on(PLACE.rails, 1.85, 0.15, 0.5)} color="#ffe89c" count={7} spread={0.6} />
          </>
        );
      },
    },

    // 6.rails (2.73s -> split at 1.36s: Glorious Dawn Crane over IslandBridge -> Plaza Golden S-Curve!)
    {
      cue: "6.rails",
      subjects: [playerSub("owner")],
      grade: "vibrant-day",
      ...cam.streetOverview({
        from: on(PLACE.rails, -2.6, 0, 7.6),
        to: on(PLACE.rails, 2.6, 0, 5.8),
        on: on(PLACE.rails, 0, 1.1, -1.0),
        height: 4.8,
        fov: 48,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Glorious sunrise crane revealing gleaming golden powered rails curving across the plaza and IslandBridge!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, -1.4, 0, 1.6), on(PLACE.rails, 1.4, 0, 1.6), p);
        return (
          <>
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="grin" time={t} />
            <RailsBackgroundLife t={t + 2} />
          </>
        );
      },
    },
    {
      cue: "6.rails",
      cut: 1.36,
      subjects: [playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, 2.2, 1.02, -0.8),
        dist: 6.4,
        distTo: 5.2,
        fromYaw: -32,
        toYaw: 20,
        pitch: 12,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Sweeping low parallax along the gleaming gold-and-redstone S-curve toward the mine entrance.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.rails, 2.2, 0, -0.8)} rotationY={turnAngle(-0.25, 0.25, p)} animation="cheer" face="grin" time={t} />
          <RailsBackgroundLife t={t + 3} />
        </>
      ),
    },

    // 6.lamps (2.30s -> split at 1.15s: Warm lanterns sweep -> Mine entrance spur!)
    {
      cue: "6.lamps",
      subjects: [playerSub("owner"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.02, -0.4),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 26,
        toYaw: -20,
        pitch: 11,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Wide sunlit sweep across the glowing Redstone Lamps and LampPosts lining every curve.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -0.82, 0, -0.4)} rotationY={0.15 + ease(p) * 0.25} animation="point" face="grin" time={t} />
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.rails, 0.82, 0, -0.4)} rotationY={-0.15 - ease(p) * 0.25} animation="wave" face="grin" time={t} />
          <RailsBackgroundLife t={t + 4} />
        </>
      ),
    },
    {
      cue: "6.lamps",
      cut: 1.15,
      subjects: [playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.rails, 3.8, 1.02, -2.0),
        dist: 5.4,
        distTo: 4.3,
        fromYaw: -28,
        toYaw: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Cut to Rex lighting the final lantern along the mine spur.",
      stage: (t, { p }) => (
        <ServerPlayer key="rex" role="bully" nameTag="Rex" torch position={on(PLACE.rails, 3.8, 0, -2.0)} rotationY={turnAngle(-0.3, 0.2, p)} animation="wave" face="smile" time={t} />
      ),
    },

    // 6.cart (2.17s) — Shiny beveled iron MinecartProp rolled onto golden rails outside Leo's cabin door!
    {
      cue: "6.cart",
      subjects: [propSub("cart", [1.0, 0.8, 1.1], 0.45), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, -1.9, 0.95, -2.7),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -24,
        toYaw: 22,
        pitch: 11,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Owner nudges the shiny beveled iron Minecart onto the powered golden rail right outside Leo's cabin door!",
      stage: (t, { p }) => {
        const roll = ease(clamp01(p * 1.4)) * 0.35;
        return (
          <>
            <group key="cart" position={on(PLACE.rails, -2.55 + roll * 0.45, 0, -3.05 + roll * 0.35)} rotation={[0, 0.65, 0]}>
              <MinecartProp />
            </group>
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -1.35, 0, -2.5)} rotationY={-0.45 + ease(p) * 0.3} animation="point" face="grin" time={t} />
          </>
        );
      },
    },

    // 6.sign (2.13s) — Hero sweep on the 3D 'NO MOUSE NEEDED' wooden sign above Leo's doorway!
    {
      cue: "6.sign",
      subjects: [playerSub("owner"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.0, 1.15, -3.4),
        dist: 7.6,
        distTo: 6.4,
        fromYaw: 46,
        toYaw: 76,
        pitch: 7,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Sunlit sweep framing the 3D 'NO MOUSE NEEDED' sign above Leo's cabin door as Owner and Kai step back smiling.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -1.65, 0, -2.75)} rotationY={1.15 - ease(p) * 0.2} animation="cheer" face="grin" time={t} />
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.rails, -1.65, 0, -4.05)} rotationY={1.3 - ease(p) * 0.2} animation="cheer" face="grin" time={t} />
        </>
      ),
    },

    // 6.join (2.53s -> split at 1.26s: Leo logs back in & gasps -> Walks straight into the minecart!)
    {
      cue: "6.join",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.4, 1.02, -2.6),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 28,
        toYaw: -20,
        pitch: 9,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: {
        chat: [{ text: "Leo joined the game", color: "#ffea59" }],
      },
      note: "Leo spawns back in outside his cabin door with empty hands and jumps in awe at the golden rail network!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" badge="!" badgePopStart={0.06} position={on(PLACE.rails, -2.4, 0, -2.6)} rotationY={turnAngle(-0.2, 0.35, p)} animation="jump" face="wow" time={t} />
          <Puffs position={on(PLACE.rails, -2.4, 0.5, -2.6)} count={7} spread={0.7} />
        </>
      ),
    },
    {
      cue: "6.join",
      cut: 1.26,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.0, 1.0, -2.1),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -22,
        toYaw: 22,
        pitch: 11,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Leo walks dead straight forward and taps the waiting iron minecart!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, -2.55, 0, -2.85), on(PLACE.rails, -1.9, 0, -2.0), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation={p > 0.78 ? "point" : "walk"} animDistance={w.animDistance * 1.35} face="grin" time={t} />
            <MinecartProp position={on(PLACE.rails, -1.48, 0, -1.48)} rotationY={0.78} />
          </>
        );
      },
    },

    // 6.ride (2.33s -> split at 1.16s: 3/4-Front minecart launch -> Front-leading S-curve whip into town square!)
    {
      cue: "6.ride",
      subjects: [propSub("ride", [1.0, 1.7, 1.1], 0.95)],
      ...cam.track({
        from: on(PLACE.rails, -2.2, 0, -2.5),
        to: on(PLACE.rails, 0.3, 0, 0.15),
        sideDist: 3.90,
        side: 1,
        lead: 4.29,
        height: 1.85,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "3/4-FRONT high-speed minecart chase seeing Leo's beaming face with BOTH hands cheering (no mouse needed!) gliding along golden rails!",
      stage: (t, { p }) => {
        const c = travel(on(PLACE.rails, -2.2, 0, -2.5), on(PLACE.rails, 0.3, 0, 0.15), p);
        return (
          <>
            <group key="ride" position={c.position} rotation={[0, c.rotationY, 0]}>
              <MinecartProp>
                <LeoPlayer nameTag="Leo" position={[0, 0.18, 0]} rotationY={0} animation="crouch" arms="cheer" face="grin" time={t} />
              </MinecartProp>
            </group>
            <RailsBackgroundLife t={t + 5} />
          </>
        );
      },
    },
    {
      cue: "6.ride",
      cut: 1.16,
      subjects: [propSub("ride", [1.0, 1.7, 1.1], 0.95)],
      ...cam.track({
        from: on(PLACE.rails, 0.3, 0, 0.15),
        to: on(PLACE.rails, 3.5, 0, -0.45),
        sideDist: 4.03,
        side: 1,
        lead: 4.43,
        height: 1.9,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "3/4-front chase leading Leo's minecart whipping effortlessly around the East S-curve past cheering friends!",
      stage: (t, { p }) => {
        const c = travel(on(PLACE.rails, 0.3, 0, 0.15), on(PLACE.rails, 3.5, 0, -0.45), p);
        return (
          <>
            <group key="ride" position={c.position} rotation={[0, c.rotationY, 0]}>
              <MinecartProp>
                <LeoPlayer nameTag="Leo" position={[0, 0.18, 0]} rotationY={-0.35} animation="crouch" arms="cheer" face="laugh" time={t} />
              </MinecartProp>
            </group>
            <ServerPlayer role="friendA" nameTag="Kai" position={on(PLACE.rails, 1.8, 0, -2.4)} rotationY={0.25} animation="cheer" face="grin" time={t} />
          </>
        );
      },
    },

    // 6.gear (2.30s -> split at 1.15s: Town square cheering -> Sparkling cyan DiamondArmorStand!)
    {
      cue: "6.gear",
      subjects: [playerSub("leo"), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.02, 1.4),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Cheering SMP friends surround Leo at town square presenting a sparkling cyan DiamondArmorStand!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.82, 0, 1.4)} rotationY={0.2 + ease(p) * 0.25} animation="cheer" face="grin" time={t} />
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, 0.82, 0, 1.4)} rotationY={-0.2 - ease(p) * 0.25} animation="cheer" face="grin" time={t} />
          <DiamondArmorStand position={on(PLACE.rails, 0, 0, 0.55)} rotationY={ease(p) * 0.5} />
          <ServerCrowd
            members={[
              { role: "friendA", position: on(PLACE.rails, -2.2, 0, -1.6), rotationY: 0.2, animation: "cheer" },
              { role: "friendB", position: on(PLACE.rails, -0.8, 0, -1.8), rotationY: 0.1, animation: "cheer" },
              { role: "friendC", position: on(PLACE.rails, 0.8, 0, -1.8), rotationY: -0.1, animation: "cheer" },
              { role: "mom", position: on(PLACE.rails, 2.2, 0, -1.6), rotationY: -0.2, animation: "cheer" },
            ]}
            time={t}
          />
        </>
      ),
    },
    {
      cue: "6.gear",
      cut: 1.15,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, -0.35, 1.02, 1.1),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 28,
        toYaw: -20,
        pitch: 9,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Close celebratory sweep on Leo jumping joyfully beside his gleaming cyan diamond armor stand.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.62, 0, 1.2)} rotationY={turnAngle(0.3, -0.15, p)} animation="jump" face="grin" time={t} />
          <DiamondArmorStand position={on(PLACE.rails, 0.25, 0, 0.85)} rotationY={-0.3 + ease(p) * 0.4} />
        </>
      ),
    },

    // 6.heart (2.00s) — Red 3D hearts float overhead as Leo smiles surrounded by friends!
    {
      cue: "6.heart",
      subjects: [playerSub("leo"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.06, 1.4),
        dist: 8.0,
        distTo: 6.8,
        fromYaw: -24,
        toYaw: 22,
        pitch: 9,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Warm sunlit sweep as red 3D FloatingHearts rise above smiling Leo and Kai.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" badge="heart" badgePopStart={0.08} position={on(PLACE.rails, -0.78, 0, 1.4)} rotationY={0.15 + ease(p) * 0.25} animation="wave" face="grin" time={t} />
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" badge="heart" badgePopStart={0.2} position={on(PLACE.rails, 0.78, 0, 1.4)} rotationY={-0.15 - ease(p) * 0.25} animation="wave" face="grin" time={t} />
          <FloatingHeart position={on(PLACE.rails, 0, 2.25, 1.4)} count={6} spread={1.4} t={t} />
          <RailsBackgroundLife t={t + 7} />
        </>
      ),
    },

    // 6.rex (1.90s) — Rex jogs up waving with heartfelt apology in server chat!
    {
      cue: "6.rex",
      subjects: [playerSub("rex"), playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.02, 1.4),
        dist: 8.0,
        distTo: 6.8,
        fromYaw: 24,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: {
        chat: [{ sender: "Rex", text: "ride with us bro ❤️", color: "#55ff55" }],
      },
      note: "Repentant Rex waves to Leo as '<Rex> ride with us bro' pops in chat!",
      stage: (t, { p }) => {
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.75, 0, 1.4)} rotationY={0.35} animation="wave" face="grin" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.rails, 0.85, 0, 1.4)} rotationY={-0.2 - 0.2 * ease(p)} animation="wave" face="smile" time={t} />
            <Bubble text="RIDE WITH US!" position={on(PLACE.rails, 0.75, 2.35, 1.4)} scale={0.44 * pop(t, 0.1)} />
          </>
        );
      },
    },

    // 6.cta (2.07s) — Joyful final front sweep + 3D SubscribeSign + HUD subscribe pill!
    {
      cue: "6.cta",
      subjects: [playerSub("leo"), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.06, 1.4),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -22,
        toYaw: 20,
        pitch: 8,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { subscribe: true },
      note: "Joyful sunlit finale sweep as Leo, Owner, Rex, and the server cheer beside a 3D SubscribeSign!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.82, 0, 1.4)} rotationY={0.1 + ease(p) * 0.2} animation="cheer" face="grin" time={t} />
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, 0.82, 0, 1.4)} rotationY={-0.1 - ease(p) * 0.2} animation="cheer" face="grin" time={t} />
          <SubscribeSign position={on(PLACE.rails, 0, 0, 2.25)} scale={0.85 + 0.18 * ease(p)} />
          <ServerCrowd
            members={[
              { role: "friendA", position: on(PLACE.rails, -2.2, 0, -1.5), rotationY: 0.2, animation: "cheer" },
              { role: "bully", position: on(PLACE.rails, -0.8, 0, -1.7), rotationY: 0.1, animation: "cheer" },
              { role: "friendB", position: on(PLACE.rails, 0.8, 0, -1.7), rotationY: -0.1, animation: "cheer" },
              { role: "mom", position: on(PLACE.rails, 2.2, 0, -1.5), rotationY: -0.2, animation: "cheer" },
            ]}
            time={t}
          />
        </>
      ),
    },
  ],
});
