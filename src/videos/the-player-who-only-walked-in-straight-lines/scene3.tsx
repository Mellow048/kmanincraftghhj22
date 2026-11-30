import {
  Bubble,
  DiamondArmorStand,
  FloatingHeart,
  LeoPlayer,
  MinecartProp,
  PLACE,
  Puffs,
  ServerCrowd,
  ServerPlayer,
  SubscribeSign,
  cam,
  ease,
  on,
  playerSub,
  pop,
  propSub,
  storyScene,
  timing,
  travel,
} from "./kit";

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Overnight Golden Rail Build, No-Mouse Minecart Ride & Subscribe",
  shots: [
    // 6.build (2.23s) — Fast tracking build montage: Kai & Rex laying golden rails together!
    {
      cue: "6.build",
      subjects: [playerSub("kai"), playerSub("rex")],
      ...cam.track({
        from: on(PLACE.rails, -2.0, 0, 1.4),
        to: on(PLACE.rails, 2.0, 0, 1.4),
        sideDist: 6.8,
        side: 1,
        lead: 0.9,
        height: 2.0,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-golden",
      hud: { banner: { text: "WHOLE SERVER BUILT ALL NIGHT!", color: "#ffd84d" } },
      note: "Tracking along the golden rail curve as Kai and repentant Rex work side by side placing rails!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.rails, -2.2, 0, 1.4), on(PLACE.rails, 0.8, 0, 1.4), p);
        const b = travel(on(PLACE.rails, -0.8, 0, 1.4), on(PLACE.rails, 2.2, 0, 1.4), p);
        return (
          <>
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="grin" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="smile" time={t} />
            <Puffs position={on(PLACE.rails, 0, 0.3, 0.2)} count={8} spread={1.4} />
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
      hud: {
        counter: { from: 100, to: 500, suffix: " GOLD RAILS!", label: "SUNRISE REVEAL", color: "#ffd84d", dur: 1.1 },
      },
      note: "Glorious sunlit crane revealing golden powered rails curving across the plaza and IslandBridge behind!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, -1.4, 0, 1.6), on(PLACE.rails, 1.4, 0, 1.6), p);
        return (
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={t} />
        );
      },
    },
    {
      cue: "6.rails",
      cut: 1.36,
      subjects: [playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, 2.2, 1.05, -0.8),
        dist: 6.4,
        distTo: 5.2,
        fromYaw: -34,
        toYaw: 20,
        pitch: 12,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "CURVED EVERY SINGLE TURN!", color: "#4ce87a" } },
      note: "Sweeping low parallax along the gleaming gold-and-redstone S-curve toward the mine entrance.",
      stage: (t, { p }) => (
        <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.rails, 2.2, 0, -0.8)} rotationY={-0.3 + ease(p) * 0.5} animation="cheer" face="grin" time={t} />
      ),
    },

    // 6.lamps (2.30s -> split at 1.15s: Warm lanterns sweep -> Mine entrance spur!)
    {
      cue: "6.lamps",
      subjects: [playerSub("owner"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.05, -0.4),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 26,
        toYaw: -20,
        pitch: 11,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "SPAWN → BRIDGE → MINES", color: "#ffd84d" } },
      note: "Wide sunlit sweep across the Redstone Lamps and LampPosts lining every curve.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -0.82, 0, -0.4)} rotationY={0.15 + ease(p) * 0.3} animation="point" face="grin" time={t} />
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.rails, 0.82, 0, -0.4)} rotationY={-0.15 - ease(p) * 0.3} animation="wave" face="grin" time={t} />
        </>
      ),
    },
    {
      cue: "6.lamps",
      cut: 1.15,
      subjects: [playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.rails, 3.8, 1.05, -2.0),
        dist: 5.4,
        distTo: 4.3,
        fromYaw: -28,
        toYaw: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Cut to Rex finishing the last lantern post along the mine spur.",
      stage: (t, { p }) => (
        <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.rails, 3.8, 0, -2.0)} rotationY={-0.4 + ease(p) * 0.45} animation="wave" face="smile" time={t} />
      ),
    },

    // 6.cart (2.17s) — Shiny beveled iron MinecartProp waiting right outside Leo's cabin door!
    {
      cue: "6.cart",
      subjects: [propSub("cart", [1.0, 0.8, 1.1], 0.45), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.0, 0.95, -2.7),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -24,
        toYaw: 22,
        pitch: 11,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "SHINY IRON MINECART WAITING!", color: "#52a8ff" } },
      note: "Sweeping showcase of the beveled iron Minecart waiting on golden rails outside Leo's door.",
      stage: (t, { p }) => (
        <>
          <group key="cart" position={on(PLACE.rails, -2.4, 0, -2.9)} rotation={[0, 0.62 + ease(p) * 0.18, 0]}>
            <MinecartProp />
          </group>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -1.35, 0, -2.5)} rotationY={-0.6 + ease(p) * 0.35} animation="point" face="grin" time={t} />
        </>
      ),
    },

    // 6.sign (2.13s) — Hero sweep on the 'NO MOUSE NEEDED' sign above Leo's doorway!
    {
      cue: "6.sign",
      subjects: [playerSub("owner"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.0, 1.15, -3.4),
        dist: 7.6,
        distTo: 6.4,
        fromYaw: 42,
        toYaw: 78,
        pitch: 7,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { stamp: { text: "NO MOUSE NEEDED!", color: "#4ce87a", at: 0.14 } },
      note: "Sunlit sweep framing the 'NO MOUSE NEEDED' sign above Leo's cabin door as friends step back smiling.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -1.65, 0, -2.8)} rotationY={1.1 - ease(p) * 0.25} animation="cheer" face="grin" time={t} />
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.rails, -1.65, 0, -4.0)} rotationY={1.3 - ease(p) * 0.25} animation="cheer" face="grin" time={t} />
        </>
      ),
    },

    // 6.join (2.53s -> split at 1.26s: Leo logs back in & gasps -> Steps up to the minecart!)
    {
      cue: "6.join",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.4, 1.05, -2.6),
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
      note: "Leo spawns back in outside his cabin door and gasps in awe at the golden rail network!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" badge="!" badgePopStart={0.08} position={on(PLACE.rails, -2.4, 0, -2.6)} rotationY={0.4 + ease(p) * 0.45} animation="jump" face="wow" time={t} />
          <Puffs position={on(PLACE.rails, -2.4, 0.5, -2.6)} count={6} spread={0.7} />
        </>
      ),
    },
    {
      cue: "6.join",
      cut: 1.26,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, -2.1, 1.02, -2.2),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -24,
        toYaw: 20,
        pitch: 11,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "JUST ONE BUTTON...", color: "#4ce87a" } },
      note: "Leo walks straight forward to the waiting iron minecart.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, -2.5, 0, -2.8), on(PLACE.rails, -1.9, 0, -2.0), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={t} />
            <MinecartProp position={on(PLACE.rails, -1.5, 0, -1.5)} rotationY={0.78} />
          </>
        );
      },
    },

    // 6.ride (2.33s -> split at 1.16s: Side tracking minecart glide -> Sweeping curve into town square!)
    {
      cue: "6.ride",
      subjects: [propSub("ride", [1.0, 1.7, 1.1], 0.95)],
      ...cam.track({
        from: on(PLACE.rails, -2.2, 0, -2.5),
        to: on(PLACE.rails, 0.2, 0, 0.1),
        sideDist: 6.2,
        side: 1,
        lead: 0.9,
        height: 1.9,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "GLIDING SMOOTHLY ROUND EVERY CURVE!", color: "#ffd84d" } },
      note: "High-speed tracking shot as Leo rides inside the moving MinecartProp along the golden powered rails!",
      stage: (t, { p }) => {
        const c = travel(on(PLACE.rails, -2.2, 0, -2.5), on(PLACE.rails, 0.2, 0, 0.1), p);
        return (
          <group key="ride" position={c.position} rotation={[0, c.rotationY, 0]}>
            <MinecartProp>
              <LeoPlayer nameTag="Leo" position={[0, 0.18, 0]} rotationY={0} animation="crouch" arms="cheer" face="grin" time={t} />
            </MinecartProp>
          </group>
        );
      },
    },
    {
      cue: "6.ride",
      cut: 1.16,
      subjects: [propSub("ride", [1.0, 1.7, 1.1], 0.95)],
      ...cam.track({
        from: on(PLACE.rails, 0.2, 0, 0.1),
        to: on(PLACE.rails, 3.4, 0, -0.5),
        sideDist: 6.4,
        side: 1,
        lead: 1.2,
        height: 2.0,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { stamp: { text: "HANDS-FREE CURVES!", color: "#4ce87a", at: 0.08 } },
      note: "Following tracking shot as Leo's minecart whips effortlessly around the East S-curve!",
      stage: (t, { p }) => {
        const c = travel(on(PLACE.rails, 0.2, 0, 0.1), on(PLACE.rails, 3.4, 0, -0.5), p);
        return (
          <group key="ride" position={c.position} rotation={[0, c.rotationY, 0]}>
            <MinecartProp>
              <LeoPlayer nameTag="Leo" position={[0, 0.18, 0]} rotationY={0} animation="crouch" arms="cheer" face="grin" time={t} />
            </MinecartProp>
          </group>
        );
      },
    },

    // 6.gear (2.30s -> split at 1.15s: Town square cheering -> Sparkling cyan DiamondArmorStand!)
    {
      cue: "6.gear",
      subjects: [playerSub("leo"), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.05, 1.4),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "FRESH DIAMOND ARMOR GIFT!", color: "#42f0ec" } },
      note: "Cheering SMP friends surround Leo at town square with a sparkling cyan DiamondArmorStand!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.82, 0, 1.4)} rotationY={0.2 + ease(p) * 0.3} animation="cheer" face="grin" time={t} />
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, 0.82, 0, 1.4)} rotationY={-0.2 - ease(p) * 0.3} animation="cheer" face="grin" time={t} />
          <DiamondArmorStand position={on(PLACE.rails, 0, 0, 0.55)} rotationY={ease(p) * 0.5} />
          <ServerCrowd
            members={[
              { role: "friendA", position: on(PLACE.rails, -2.2, 0, -1.6), animation: "cheer" },
              { role: "friendB", position: on(PLACE.rails, -0.8, 0, -1.8), animation: "cheer" },
              { role: "friendC", position: on(PLACE.rails, 0.8, 0, -1.8), animation: "cheer" },
              { role: "mom", position: on(PLACE.rails, 2.2, 0, -1.6), animation: "cheer" },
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
        on: on(PLACE.rails, -0.4, 1.05, 1.1),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 28,
        toYaw: -20,
        pitch: 9,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-day",
      hud: { stamp: { text: "UPGRADED TO DIAMOND!", color: "#42f0ec", at: 0.08 } },
      note: "Close celebratory sweep on Leo beside his gleaming cyan diamond armor stand.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.65, 0, 1.2)} rotationY={0.35 - ease(p) * 0.35} animation="jump" face="grin" time={t} />
          <DiamondArmorStand position={on(PLACE.rails, 0.25, 0, 0.85)} rotationY={-0.3 + ease(p) * 0.4} />
        </>
      ),
    },

    // 6.heart (2.00s) — Red 3D hearts float overhead as Leo smiles surrounded by friends!
    {
      cue: "6.heart",
      subjects: [playerSub("leo"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.08, 1.4),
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
          <LeoPlayer key="leo" nameTag="Leo" badge="heart" badgePopStart={0.08} position={on(PLACE.rails, -0.78, 0, 1.4)} rotationY={0.15 + ease(p) * 0.3} animation="wave" face="grin" time={t} />
          <ServerPlayer key="kai" role="friendA" nameTag="Kai" badge="heart" badgePopStart={0.2} position={on(PLACE.rails, 0.78, 0, 1.4)} rotationY={-0.15 - ease(p) * 0.3} animation="wave" face="grin" time={t} />
          <FloatingHeart position={on(PLACE.rails, 0, 2.25, 1.4)} count={6} spread={1.4} t={t} />
        </>
      ),
    },

    // 6.rex (1.90s) — Rex walks up waving with heartfelt apology in server chat!
    {
      cue: "6.rex",
      subjects: [playerSub("rex"), playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.05, 1.4),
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
      note: "Repentant Rex steps forward waving to Leo as '<Rex> ride with us bro' pops in chat!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, 1.25, 0, 1.4), on(PLACE.rails, 0.68, 0, 1.4), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.75, 0, 1.4)} rotationY={0.45} animation="wave" face="grin" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="smile" time={t} />
            <Bubble text="RIDE WITH US!" position={on(PLACE.rails, 0.75, 2.35, 1.4)} scale={0.42 * pop(t, 0.12)} />
          </>
        );
      },
    },

    // 6.cta (2.07s) — Joyful final front sweep + 3D SubscribeSign + HUD subscribe pill!
    {
      cue: "6.cta",
      subjects: [playerSub("leo"), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 1.08, 1.4),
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
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.rails, -0.82, 0, 1.4)} rotationY={0.1 + ease(p) * 0.25} animation="cheer" face="grin" time={t} />
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, 0.82, 0, 1.4)} rotationY={-0.1 - ease(p) * 0.25} animation="cheer" face="grin" time={t} />
          <SubscribeSign position={on(PLACE.rails, 0, 0, 2.25)} scale={0.85 + 0.18 * ease(p)} />
          <ServerCrowd
            members={[
              { role: "friendA", position: on(PLACE.rails, -2.2, 0, -1.5), animation: "cheer" },
              { role: "bully", position: on(PLACE.rails, -0.8, 0, -1.7), animation: "cheer" },
              { role: "friendB", position: on(PLACE.rails, 0.8, 0, -1.7), animation: "cheer" },
              { role: "mom", position: on(PLACE.rails, 2.2, 0, -1.5), animation: "cheer" },
            ]}
            time={t}
          />
        </>
      ),
    },
  ],
});
