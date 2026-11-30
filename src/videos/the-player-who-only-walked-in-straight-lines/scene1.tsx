import {
  Bits,
  Block,
  BreakableOakTree,
  Bubble,
  IronAxeProp,
  LeoPlayer,
  ObsidianLavaPit,
  PLACE,
  PathBackgroundLife,
  Puffs,
  ServerCrowd,
  ServerPlayer,
  cam,
  chopTreePose,
  clamp01,
  ease,
  on,
  playerSub,
  pop,
  storyScene,
  timing,
  travel,
  turnAngle,
} from "./kit";

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Straight-Line Mystery & Sunset Lava Trap",
  shots: [
    // 1.hook (2.37s -> split at 1.18s: Frame-0 brisk march past bewildered Rex -> Low boot-level straight-line track!)
    {
      cue: "1.hook",
      subjects: [playerSub("leo"), playerSub("rex")],
      grade: "vibrant-day",
      ...cam.track({
        from: on(PLACE.path, 0.2, 0, -2.4),
        to: on(PLACE.path, 0.2, 0, 0.4),
        sideDist: 4.81,
        side: 1,
        lead: 5.29,
        height: 1.85,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Frame-0 hook: Leo marches dead straight down the cobblestone road past bewildered Rex as other SMP players move in the background.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, -0.25, 0, -2.4), on(PLACE.path, -0.25, 0, 0.4), p);
        const r = travel(on(PLACE.path, 0.65, 0, -2.2), on(PLACE.path, 0.65, 0, 0.3), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="neutral" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={r.position} rotationY={r.rotationY} animation="walk" arms="point" animDistance={r.animDistance * 1.35} face="smug" time={t} />
            <PathBackgroundLife t={t} />
          </>
        );
      },
    },
    {
      cue: "1.hook",
      cut: 1.18,
      subjects: [playerSub("leo")],
      grade: "vibrant-day",
      ...cam.track({
        from: on(PLACE.path, 0, 0, 0.4),
        to: on(PLACE.path, 0, 0, 2.8),
        sideDist: 3.38,
        side: -1,
        lead: 3.72,
        height: 1.38,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Low-angle opposite-side front track locking onto Leo's laser-straight march toward the intersection.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, 0.4), on(PLACE.path, 0, 0, 2.8), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="neutral" time={t} />
            <PathBackgroundLife t={t + 1.2} />
          </>
        );
      },
    },

    // 1.stop (2.57s -> split at 1.28s: Dead-still 3-second freeze -> Instant 90-degree snap East!)
    {
      cue: "1.stop",
      subjects: [playerSub("leo"), playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.path, 0.25, 1.0, 1.5),
        dist: 6.4,
        distTo: 5.2,
        fromYaw: -28,
        toYaw: 20,
        pitch: 10,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      note: "At the corner, Leo stops dead like a statue while Kai jogs up tilting his head in confusion.",
      stage: (t, { p }) => {
        const kaiWalk = travel(on(PLACE.path, 1.2, 0, 0.4), on(PLACE.path, 0.85, 0, 1.35), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" badge="?" badgePopStart={0.08} position={on(PLACE.path, -0.25, 0, 1.5)} rotationY={0} animation="idle" face="neutral" time={t} />
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={kaiWalk.position} rotationY={-0.55} animation="walk" animDistance={kaiWalk.animDistance * 1.3} face="wow" time={t} />
            <PathBackgroundLife t={t + 2.5} />
          </>
        );
      },
    },
    {
      cue: "1.stop",
      cut: 1.28,
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 0.2, 0, 1.5),
        to: on(PLACE.path, 3.6, 0, 1.5),
        sideDist: 3.64,
        side: 1,
        lead: 4.00,
        height: 1.75,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      note: "WHIP-SNAP 90 degrees East! Leo pivots in a single frame and marches dead straight down the spur road!",
      stage: (t, { p }) => {
        const snapDone = clamp01(p * 5);
        const w = travel(on(PLACE.path, 0.2, 0, 1.5), on(PLACE.path, 3.6, 0, 1.5), p);
        return (
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={w.position}
            rotationY={turnAngle(0, Math.PI / 2, snapDone)}
            animation="walk"
            animDistance={w.animDistance * 1.35}
            face="neutral"
            time={t}
          />
        );
      },
    },

    // 1.chat (2.53s -> split at 1.26s: Players pointing & laughing -> Server chat blowing up!)
    {
      cue: "1.chat",
      subjects: [playerSub("rex"), playerSub("p2")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.02, 0.5),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 26,
        toYaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      hud: {
        chat: [
          { sender: "Rex", text: "bro why did he freeze like that lmaooo", color: "#ff7b7b" },
          { sender: "Jax", text: "?????", color: "#ffd84d" },
        ],
      },
      note: "Rex and Jax double over laughing along the cobblestone path as server chat fills with question marks.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, -0.78, 0, 0.5)} rotationY={0.2 + ease(p) * 0.3} animation="laugh" face="laugh" time={t} />
          <ServerPlayer key="p2" role="bully" nameTag="Jax" badge="?" badgePopStart={0.1} position={on(PLACE.path, 0.78, 0, 0.5)} rotationY={-0.2 - ease(p) * 0.3} animation="point" face="grin" time={t} />
          <PathBackgroundLife t={t + 4} />
        </>
      ),
    },
    {
      cue: "1.chat",
      cut: 1.26,
      subjects: [playerSub("leo"), playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.path, 0.15, 1.0, 1.2),
        dist: 7.2,
        distTo: 6.0,
        fromYaw: -26,
        toYaw: 18,
        pitch: 11,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Leo marches past unbothered while Rex hops alongside mimicking a stiff robot.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, -0.45, 0, 0.4), on(PLACE.path, -0.45, 0, 2.0), p);
        const r = travel(on(PLACE.path, 0.65, 0, 0.2), on(PLACE.path, 0.65, 0, 1.8), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.3} face="neutral" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={r.position} rotationY={r.rotationY} animation="run" arms="reach" animDistance={r.animDistance * 1.3} face="grin" time={t} />
          </>
        );
      },
    },

    // 1.bot (1.97s) — Rex & Jax do stiff robot marches beside Leo!
    {
      cue: "1.bot",
      subjects: [playerSub("leo"), playerSub("rex")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, -1.6),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 4.42,
        side: -1,
        lead: 4.86,
        height: 1.8,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Front-3/4 tracking shot as Rex marches stiffly with robot arms beside Leo shouting BROKEN BOT!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.path, -0.45, 0, -1.6), on(PLACE.path, -0.45, 0, 1.8), p);
        const b = travel(on(PLACE.path, 0.55, 0, -1.8), on(PLACE.path, 0.55, 0, 1.6), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance * 1.3} face="sad" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={b.position} rotationY={b.rotationY} animation="walk" arms="reach" animDistance={b.animDistance * 1.3} face="smug" time={t} />
            <Bubble text="BROKEN BOT!" position={[b.position[0], 2.28, b.position[2]]} scale={0.62 * pop(t, 0.08)} />
          </>
        );
      },
    },

    // 1.open (2.00s) — Dolly-zoom punch-in onto Leo's quiet determined face!
    {
      cue: "1.open",
      subjects: [playerSub("leo")],
      ...cam.dollyZoom({
        on: on(PLACE.path, 0, 0.98, 1.8),
        dist: 5.2,
        to: 3.9,
        fov: 38,
        yaw: 18,
        pitch: 7,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Vertigo dolly-zoom into Leo's quiet eyes while bullies laugh behind him.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.path, 0, 0, 1.8)} rotationY={turnAngle(-0.15, 0.15, p)} animation="idle" face="sad" time={t} />
          <ServerCrowd
            members={[
              { role: "bully", position: on(PLACE.path, -1.4, 0, -0.8), rotationY: 0.35, animation: "laugh" },
              { role: "friendB", position: on(PLACE.path, 1.4, 0, -0.9), rotationY: -0.35, animation: "point" },
            ]}
            time={t}
          />
        </>
      ),
    },

    // 2.tree (2.17s) — Leo marches straight up to a towering Oak Tree blocking the road & draws his Iron Axe!
    {
      cue: "2.tree",
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, -0.25, 0, -3.4),
        to: on(PLACE.path, -0.25, 0, -1.55),
        sideDist: 3.90,
        side: -1,
        lead: 4.29,
        height: 1.75,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Leo walks dead straight right up to an oak trunk blocking the middle of the path and raises his vertical Iron Axe!",
      stage: (t, { p }) => {
        const walkP = clamp01(p * 1.3);
        const w = travel(on(PLACE.path, -0.28, 0, -3.4), on(PLACE.path, -0.28, 0, -1.55), walkP);
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={w.position}
              rotationY={0.12}
              animation={p > 0.78 ? "reachUp" : "walk"}
              animDistance={w.animDistance * 1.35}
              face="brave"
              time={t}
            >
              <IronAxeProp scale={0.95} />
            </LeoPlayer>
            <BreakableOakTree position={on(PLACE.path, 0.48, 0, -0.68)} />
            <PathBackgroundLife t={t + 5} />
          </>
        );
      },
    },

    // 2.chop (2.17s -> split at 1.08s: Overhead vertical axe strikes cleaving trunk -> Trunk topples & Leo walks straight over stump!)
    {
      cue: "2.chop",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, -0.1, 1.05, -1.1),
        dist: 5.4,
        distTo: 4.3,
        fromYaw: -38,
        toYaw: -18,
        pitch: 11,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-day",
      shake: 0.014,
      note: "3/4-front close angle: Leo swings his Iron Axe OVERHEAD in a clean vertical arc cleaving straight into the oak trunk!",
      stage: (t) => {
        const swingPhase = t * 2.4;
        const hitPulse = Math.sin(clamp01(((swingPhase % 1) - 0.5) / 0.25) * Math.PI);
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -0.28, 0, -1.52)}
              rotationY={0.22}
              pose={chopTreePose(swingPhase)}
              face="angry"
              time={t}
            >
              <IronAxeProp scale={0.95} />
            </LeoPlayer>
            <BreakableOakTree position={on(PLACE.path, 0.48, 0, -0.68)} chopHit={hitPulse} fallProgress={0} />
            <Bits position={on(PLACE.path, 0.40, 1.05, -0.78)} t={t * 1.6} count={14} color="#8c6238" power={1.6} />
          </>
        );
      },
    },
    {
      cue: "2.chop",
      cut: 1.08,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, -0.15, 1.02, -0.6),
        dist: 5.8,
        distTo: 4.7,
        fromYaw: 28,
        toYaw: -18,
        pitch: 12,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      note: "The oak trunk cracks and topples sideways in a burst of logs as Leo marches dead straight past the stump!",
      stage: (t, { p }) => {
        const fall = ease(clamp01(p * 1.55));
        const march = travel(on(PLACE.path, -0.35, 0, -1.45), on(PLACE.path, -0.35, 0, 0.15), clamp01((p - 0.2) / 0.8));
        return (
          <>
            <BreakableOakTree position={on(PLACE.path, 0.48, 0, -0.68)} fallProgress={fall} />
            <Bits position={on(PLACE.path, 0.45, 1.15, -0.68)} t={t} count={18} color="#8c6238" power={1.8} />
            <Puffs position={on(PLACE.path, 0.45, 0.85, -0.68)} count={8} spread={0.85} />
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={march.position}
              rotationY={0}
              animation="walk"
              animDistance={march.animDistance * 1.4}
              face="brave"
              time={t}
            >
              <IronAxeProp scale={0.95} />
            </LeoPlayer>
          </>
        );
      },
    },

    // 2.mine (1.90s) — Sunlit open stone quarry: Leo marches in a crisp 90-degree chess-rook line!
    {
      cue: "2.mine",
      subjects: [playerSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.mine, -1.6, 0, 9.0),
        to: on(PLACE.mine, 2.4, 0, 8.0),
        on: on(PLACE.mine, 0, 1.0, -1.6),
        onTo: on(PLACE.mine, 1.8, 1.0, 1.6),
        height: 4.8,
        fov: 48,
      }),
      zone: "mine",
      look: "overworld-golden",
      note: "High crane sweep over the open quarry showing Leo's exact right-angle chess-rook turn while Kai mines nearby.",
      stage: (t, { p }) => {
        const leg1 = clamp01(p * 2);
        const leg2 = clamp01((p - 0.5) * 2);
        const w =
          p < 0.5
            ? travel(on(PLACE.mine, 0, 0, -1.8), on(PLACE.mine, 0, 0, 1.6), leg1)
            : travel(on(PLACE.mine, 0, 0, 1.6), on(PLACE.mine, 2.2, 0, 1.6), leg2);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" torch position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="neutral" time={t} />
            <ServerPlayer role="friendA" nameTag="Kai" position={on(PLACE.mine, -2.6, 0, -1.8)} rotationY={-0.8} animation="wave" time={t} />
          </>
        );
      },
    },

    // 2.sorry (2.63s -> split at 1.32s: Raid teammates sprint ahead -> Leo types 'sorry guys')
    {
      cue: "2.sorry",
      subjects: [playerSub("leo"), playerSub("kai")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, -1.8),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 4.81,
        side: -1,
        lead: 5.29,
        height: 1.85,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Front-3/4 tracking shot along the forest road as Kai sprints ahead while Leo falls behind.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.path, -0.35, 0, -2.0), on(PLACE.path, -0.35, 0, 1.0), p);
        const b = travel(on(PLACE.path, 0.45, 0, -1.1), on(PLACE.path, 0.45, 0, 2.3), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance * 1.3} face="worried" time={t} />
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance * 1.3} face="neutral" time={t} />
            <PathBackgroundLife t={t + 6} />
          </>
        );
      },
    },
    {
      cue: "2.sorry",
      cut: 1.32,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, -0.35, 1.02, 0.8),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -28,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-day",
      hud: {
        chat: [{ sender: "Leo", text: "sorry guys", color: "#bfe3ff" }],
      },
      note: "Close front sweep on apologetic Leo shrugging as '<Leo> sorry guys' appears in server chat.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.path, -0.35, 0, 0.8)} rotationY={turnAngle(-0.18, 0.22, p)} animation="shrug" face="sad" time={t} />
      ),
    },

    // 2.mock (2.23s -> split at 1.12s: Bullies laughing -> Following Leo round corner)
    {
      cue: "2.mock",
      subjects: [playerSub("rex"), playerSub("b2")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.02, 1.2),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 26,
        toYaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Rex and Jax point and laugh at Leo's stiff corner pauses.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, -0.78, 0, 1.2)} rotationY={0.2 + ease(p) * 0.3} animation="laugh" face="smug" time={t} />
          <ServerPlayer key="b2" role="bully" nameTag="Jax" position={on(PLACE.path, 0.78, 0, 1.2)} rotationY={-0.2 - ease(p) * 0.3} animation="point" face="grin" time={t} />
        </>
      ),
    },
    {
      cue: "2.mock",
      cut: 1.12,
      subjects: [playerSub("leo"), playerSub("rex")],
      ...cam.track({
        from: on(PLACE.path, 1.0, 0, 1.5),
        to: on(PLACE.path, 4.2, 0, 1.5),
        sideDist: 4.42,
        side: 1,
        lead: 4.86,
        height: 1.85,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Front-3/4 tracking shot along the East spur as Rex follows mocking Leo.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.path, 1.8, 0, 1.5), on(PLACE.path, 4.6, 0, 1.5), p);
        const b = travel(on(PLACE.path, 0.4, 0, 1.5), on(PLACE.path, 3.2, 0, 1.5), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance * 1.3} face="sad" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance * 1.3} face="grin" time={t} />
          </>
        );
      },
    },

    // 3.night (2.00s) — Warm Golden-Hour Evening: Rex sprints ahead down the cobblestone road carrying a lava bucket!
    {
      cue: "3.night",
      subjects: [playerSub("rex")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, -3.2),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 3.77,
        side: 1,
        lead: 4.15,
        height: 1.75,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Golden sunset front-3/4 tracking run as Rex sprints ahead down Leo's straight cobblestone road holding a glowing lava bucket!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -3.2), on(PLACE.path, 0, 0, 1.8), p);
        return (
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.35} face="smug" time={t}>
            <Block position={[0, 0, 0.14]} size={[0.24, 0.24, 0.24]} color="#ff621f" emissive="#ff4500" emissiveIntensity={0.9} />
          </ServerPlayer>
        );
      },
    },

    // 3.dig (1.83s) — Rex pours molten lava into a wide ObsidianLavaPit across the cobblestone road!
    {
      cue: "3.dig",
      subjects: [playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.path, 1.35, 1.0, 1.8),
        dist: 6.2,
        distTo: 5.0,
        fromYaw: -30,
        toYaw: 20,
        pitch: 14,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Golden-hour reveal of Rex pouring lava into the wide ObsidianLavaPit dug straight across Leo's path!",
      stage: (t, { p }) => (
        <>
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
          <ServerPlayer
            key="rex"
            role="bully"
            nameTag="Rex"
            position={on(PLACE.path, 1.55, 0, 1.8)}
            rotationY={-0.65 + ease(p) * 0.35}
            animation="laugh"
            face="smug"
            time={t}
          />
          <Puffs position={on(PLACE.path, 0, 0.35, 1.8)} color="#ff7a29" count={8} spread={0.9} rise={0.5} />
        </>
      ),
    },

    // 3.march (2.33s -> split at 1.16s: Wide crane showing Leo marching toward lava -> Low boot-level brink!)
    {
      cue: "3.march",
      subjects: [playerSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.path, -1.6, 0, 6.2),
        to: on(PLACE.path, 1.6, 0, 5.2),
        on: on(PLACE.path, 0, 0.95, -1.2),
        onTo: on(PLACE.path, 0, 0.95, 0.4),
        height: 4.2,
        fov: 47,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "High front-facing crane looking North: Leo marches straight toward the glowing lava trench right in front of him!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -2.6), on(PLACE.path, 0, 0, -0.4), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="neutral" time={t} />
            <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
          </>
        );
      },
    },
    {
      cue: "3.march",
      cut: 1.16,
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, -0.4),
        to: on(PLACE.path, 0, 0, 0.55),
        sideDist: 3.38,
        side: -1,
        lead: 3.72,
        height: 1.55,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Tense low 3/4-front tracking shot as Leo's boots step inches from the molten lava rim!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -0.4), on(PLACE.path, 0, 0, 0.55), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="worried" time={t} />
            <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
          </>
        );
      },
    },

    // 3.late (1.67s) — Urgent dolly-zoom onto Leo's panicked eyes at the lava brink!
    {
      cue: "3.late",
      subjects: [playerSub("leo")],
      ...cam.dollyZoom({
        on: on(PLACE.path, 0, 1.0, 0.65),
        dist: 4.8,
        to: 3.6,
        fov: 38,
        yaw: -20,
        pitch: 9,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Urgent dolly-zoom as exclamation mark pops above Leo frozen at the lava brink unable to turn in time!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" badge="!" badgePopStart={0.04} position={on(PLACE.path, 0, 0, 0.65)} rotationY={turnAngle(-0.1, 0.15, p)} animation="panic" face="fear" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
        </>
      ),
    },

    // 3.burn (2.07s -> split at 1.04s: Leo tumbles in & iron gear scatters -> Rex's smile vanishes!)
    {
      cue: "3.burn",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 0.9, 1.45),
        dist: 5.4,
        distTo: 4.3,
        fromYaw: -28,
        toYaw: 22,
        pitch: 15,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-golden",
      shake: 0.018,
      note: "Impact sweep as Leo falls into the glowing lava pit and iron gear sparks burst upward!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.path, 0, 0, 1.15)} rotationY={ease(p) * 0.45} animation="collapse" face="ouch" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 2.25)} size={2.2} />
          <Bits position={on(PLACE.path, 0, 0.65, 1.6)} t={t} count={18} color="#dce3ec" power={1.6} />
        </>
      ),
    },
    {
      cue: "3.burn",
      cut: 1.04,
      subjects: [playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.path, 1.85, 1.02, 1.8),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: 28,
        toYaw: -18,
        pitch: 8,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: {
        chat: [{ sender: "Server", text: "Leo tried to swim in lava", color: "#ff6b6b" }],
      },
      note: "Reaction cut to Rex's smug grin vanishing into guilt as the server death message pops up.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, 1.85, 0, 1.8)} rotationY={turnAngle(-0.45, -0.1, p)} animation="cower" face="uneasy" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
        </>
      ),
    },

    // 3.chat2 (2.10s -> split at 1.05s: Empty-handed respawn -> Kai steps forward worried!)
    {
      cue: "3.chat2",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.02, -2.2),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -26,
        toYaw: 20,
        pitch: 9,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: {
        chat: [{ sender: "Leo", text: "sorry I am too slow", color: "#bfe3ff" }],
      },
      note: "Respawned empty-handed Leo hangs his head with tears as his quiet apology pops into chat.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" nameTag="Leo" tears={1} position={on(PLACE.path, 0, 0, -2.2)} rotationY={turnAngle(-0.15, 0.2, p)} animation="ache" face="sad" time={t} />
      ),
    },
    {
      cue: "3.chat2",
      cut: 1.05,
      subjects: [playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.path, -0.8, 1.02, -0.5),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 24,
        toYaw: -18,
        pitch: 8,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Friend Kai reaches out worriedly after reading Leo's message.",
      stage: (t, { p }) => (
        <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.path, -0.8, 0, -0.5)} rotationY={turnAngle(0.2, -0.2, p)} animation="reach" face="worried" time={t} />
      ),
    },

    // 3.quit (1.80s) — Leo vanishes in a white disconnect puff with yellow 'Leo left the game'!
    {
      cue: "3.quit",
      subjects: [playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.path, -0.25, 1.02, -1.2),
        dist: 6.4,
        distTo: 5.2,
        fromYaw: -26,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: {
        chat: [{ text: "Leo left the game", color: "#ffea59" }],
      },
      note: "Leo disappears in white disconnect puffs as Kai runs forward toward the empty spot.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, -0.55, 0, -1.9), on(PLACE.path, -0.35, 0, -0.5), p);
        return (
          <>
            {p < 0.26 ? (
              <LeoPlayer nameTag="Leo" position={on(PLACE.path, 0.45, 0, -1.8)} rotationY={0} animation="ache" face="sad" time={t} />
            ) : null}
            <Puffs position={on(PLACE.path, 0.45, 0.9, -1.8)} count={12} spread={0.85} />
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.35} face="sad" time={t} />
          </>
        );
      },
    },
  ],
});
