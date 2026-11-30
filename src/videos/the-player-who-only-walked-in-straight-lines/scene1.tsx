import {
  Bits,
  Bubble,
  IronAxeProp,
  LeoPlayer,
  ObsidianLavaPit,
  PLACE,
  Puffs,
  ServerCrowd,
  ServerPlayer,
  Tree,
  cam,
  clamp01,
  ease,
  on,
  playerSub,
  pop,
  storyScene,
  timing,
  travel,
} from "./kit";

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Straight-Line Mystery & Sunset Lava Trap",
  shots: [
    // 1.hook (2.37s) — High-parallax sunlit forest tracking run: Leo walks dead straight while Rex watches!
    {
      cue: "1.hook",
      subjects: [playerSub("leo")],
      grade: "vibrant-day",
      ...cam.track({
        from: on(PLACE.path, 0, 0, -2.6),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 6.8,
        side: 1,
        lead: 1.1,
        height: 1.9,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { banner: { text: "ONLY WALKED IN STRAIGHT LINES", color: "#ffd84d" } },
      note: "Bright sunlit Frame-0 hook tracking Leo marching dead straight down the cobblestone road past Rex.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -2.6), on(PLACE.path, 0, 0, 1.8), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="neutral" time={t} />
            <ServerPlayer role="bully" nameTag="Rex" position={on(PLACE.path, 1.35, 0, -0.2)} rotationY={-1.2 + ease(p) * 0.5} animation="point" face="smug" time={t} />
          </>
        );
      },
    },

    // 1.stop (2.57s -> split at 1.28s: Rigid 3-second freeze -> Crisp 90-degree snap East!)
    {
      cue: "1.stop",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.02, 1.5),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: -32,
        toYaw: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-day",
      hud: {
        counter: { from: 3, to: 1, suffix: "s FREEZE...", label: "TO TURN CORNERS", color: "#52a8ff", dur: 1.0 },
      },
      note: "52-degree parallax sweep around frozen Leo at the intersection with question badge.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" nameTag="Leo" badge="?" badgePopStart={0.05} position={on(PLACE.path, 0, 0, 1.5)} rotationY={-0.12 + ease(p) * 0.24} animation="idle" face="neutral" time={t} />
      ),
    },
    {
      cue: "1.stop",
      cut: 1.28,
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 0.2, 0, 1.5),
        to: on(PLACE.path, 3.4, 0, 1.5),
        sideDist: 5.6,
        side: -1,
        lead: 1.0,
        height: 1.8,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { stamp: { text: "90° SNAP!", color: "#ffd84d", at: 0.08 } },
      note: "Instant 90-degree snap onto the East cobblestone spur road as Leo marches straight again!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0.2, 0, 1.5), on(PLACE.path, 3.4, 0, 1.5), p);
        return (
          <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="neutral" time={t} />
        );
      },
    },

    // 1.chat (2.53s -> split at 1.26s: Crowd laughing -> Server chat spam!)
    {
      cue: "1.chat",
      subjects: [playerSub("rex"), playerSub("p2")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.05, 0.4),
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
          { sender: "Rex", text: "LMAO why did he freeze???", color: "#ff6b6b" },
          { sender: "Kai", text: "???????", color: "#ffd84d" },
        ],
      },
      note: "Wide sunlit sweep across Rex and Kai laughing as server chat explodes.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, -0.78, 0, 0.4)} rotationY={0.15 + ease(p) * 0.35} animation="laugh" face="grin" time={t} />
          <ServerPlayer key="p2" role="friendA" nameTag="Kai" badge="?" badgePopStart={0.1} position={on(PLACE.path, 0.78, 0, 0.4)} rotationY={-0.15 - ease(p) * 0.35} animation="laugh" face="wow" time={t} />
        </>
      ),
    },
    {
      cue: "1.chat",
      cut: 1.26,
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 3.4, 0, 1.5),
        to: on(PLACE.path, 5.4, 0, 1.5),
        sideDist: 5.4,
        side: 1,
        lead: 0.9,
        height: 1.75,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      hud: {
        chat: [
          { sender: "Zed", text: "bro plays on a toaster 😂", color: "#52a8ff" },
        ],
      },
      note: "Cut back to Leo continuing straight East without looking back.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 3.4, 0, 1.5), on(PLACE.path, 5.4, 0, 1.5), p);
        return (
          <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="sad" time={t} />
        );
      },
    },

    // 1.bot (2.00s) — Rex taunts Leo on the cobblestone road!
    {
      cue: "1.bot",
      subjects: [playerSub("rex"), playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.05, 0.2),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 22,
        pitch: 10,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { stamp: { text: "BROKEN ROBOT?!", color: "#ff3b30", at: 0.12 } },
      note: "Wide 46-degree sweep as Rex taunts Leo on the cobblestone road.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, -0.78, 0, -0.4), on(PLACE.path, -0.78, 0, 0.7), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="sad" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, 0.78, 0, 0.2)} rotationY={-0.4 - ease(p) * 0.4} animation="point" face="smug" time={t} />
            <Bubble text="ROBOT!" dark position={on(PLACE.path, 0.78, 2.32, 0.2)} scale={0.44 * pop(t, 0.1)} />
          </>
        );
      },
    },

    // 1.open (1.70s) — Dramatic close sweep on Leo's eyes for the open-loop hook!
    {
      cue: "1.open",
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, 0.6),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 4.8,
        side: -1,
        lead: 0.9,
        height: 1.65,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { banner: { text: "UNTIL THEY LEARNED THE TRUTH...", color: "#ffd84d" } },
      note: "Tight emotional tracking shot onto Leo's quiet determined face.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, 0.6), on(PLACE.path, 0, 0, 1.8), p);
        return (
          <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="worried" time={t} />
        );
      },
    },

    // 2.tree (1.90s) — Forest oak stands directly in Leo's straight line!
    {
      cue: "2.tree",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.15, -1.6),
        dist: 6.4,
        distTo: 5.2,
        fromYaw: -34,
        toYaw: 18,
        pitch: 12,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { banner: { text: "NEVER STEPPED AROUND TREES", color: "#4ce87a" } },
      note: "Leo walks straight up to an oak tree blocking the center of his path.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -3.4), on(PLACE.path, 0, 0, -1.8), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="neutral" time={t} />
            <Tree position={on(PLACE.path, 0, 0, -0.35)} height={4.4} />
          </>
        );
      },
    },

    // 2.chop (1.57s) — Leo swings IronAxeProp & shatters straight through the oak trunk!
    {
      cue: "2.chop",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.08, -1.2),
        dist: 5.2,
        distTo: 4.1,
        fromYaw: 32,
        toYaw: -22,
        pitch: 10,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { stamp: { text: "CHOP STRAIGHT THROUGH!", color: "#4ce87a", at: 0.1 } },
      note: "Fast opposite sweep as Leo swings his iron axe and wood chips burst outward!",
      stage: (t, { p }) => {
        const broken = p > 0.52;
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.path, 0, 0, -1.6)} rotationY={-0.2 + ease(p) * 0.4} animation="push" face="angry" time={t}>
              <IronAxeProp position={[-0.28, 0.85, 0.35]} rotation={[Math.sin(t * 14) * 0.6, 0, 0]} scale={0.9} />
            </LeoPlayer>
            {!broken ? <Tree position={on(PLACE.path, 0, 0, -0.35)} height={4.4} /> : null}
            <Bits position={on(PLACE.path, 0, 0.9, -0.45)} t={Math.max(0, t - 0.55)} count={14} color="#8c6238" power={1.2} />
            <Puffs position={on(PLACE.path, 0, 0.8, -0.45)} count={7} spread={0.9} />
          </>
        );
      },
    },

    // 2.mine (1.90s) — Sunlit open stone quarry: Leo marches in a crisp 90-degree chess-rook line!
    {
      cue: "2.mine",
      subjects: [playerSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.mine, -1.6, 0, 9.2),
        to: on(PLACE.mine, 2.4, 0, 8.2),
        on: on(PLACE.mine, 0, 1.0, -1.8),
        onTo: on(PLACE.mine, 1.8, 1.0, 1.6),
        height: 4.8,
        fov: 48,
      }),
      zone: "mine",
      look: "overworld-golden",
      hud: { banner: { text: "MOVED LIKE A CHESS ROOK ♜", color: "#ffd84d" } },
      note: "High crane sweep over the open sunlit quarry showing Leo's exact right-angle path.",
      stage: (t, { p }) => {
        const leg1 = clamp01(p * 2);
        const leg2 = clamp01((p - 0.5) * 2);
        const w =
          p < 0.5
            ? travel(on(PLACE.mine, 0, 0, -1.8), on(PLACE.mine, 0, 0, 1.6), leg1)
            : travel(on(PLACE.mine, 0, 0, 1.6), on(PLACE.mine, 2.0, 0, 1.6), leg2);
        return (
          <LeoPlayer key="leo" nameTag="Leo" torch position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="neutral" time={t} />
        );
      },
    },

    // 2.sorry (2.63s -> split at 1.32s: Raid teammates ahead -> Leo types 'sorry guys')
    {
      cue: "2.sorry",
      subjects: [playerSub("leo"), playerSub("kai")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, -1.8),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 7.4,
        side: -1,
        lead: 1.0,
        height: 1.9,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Tracking shot along the forest road as Kai runs ahead while Leo falls behind.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.path, -0.35, 0, -2.0), on(PLACE.path, -0.35, 0, 1.0), p);
        const b = travel(on(PLACE.path, 0.45, 0, -1.2), on(PLACE.path, 0.45, 0, 2.2), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="worried" time={t} />
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="neutral" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.sorry",
      cut: 1.32,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, -0.35, 1.05, 0.8),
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
      note: "Close sweep on apologetic Leo as '<Leo> sorry guys' appears in server chat.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.path, -0.35, 0, 0.8)} rotationY={-0.15 + ease(p) * 0.35} animation="shrug" face="sad" time={t} />
      ),
    },

    // 2.mock (2.23s -> split at 1.12s: Bullies laughing -> Following Leo round corner)
    {
      cue: "2.mock",
      subjects: [playerSub("rex"), playerSub("b2")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.05, 1.2),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 26,
        toYaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { banner: { text: "MOCKED AT EVERY CORNER", color: "#ff5548" } },
      note: "Bullies Rex and Jax point and laugh at Leo's stiff corner turns.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, -0.78, 0, 1.2)} rotationY={0.2 + ease(p) * 0.35} animation="laugh" face="smug" time={t} />
          <ServerPlayer key="b2" role="bully" nameTag="Jax" position={on(PLACE.path, 0.78, 0, 1.2)} rotationY={-0.2 - ease(p) * 0.35} animation="point" face="grin" time={t} />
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
        sideDist: 6.8,
        side: 1,
        lead: 0.8,
        height: 1.85,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Tracking shot along the East spur as Rex follows behind mocking Leo.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.path, 1.8, 0, 1.5), on(PLACE.path, 4.6, 0, 1.5), p);
        const b = travel(on(PLACE.path, 0.4, 0, 1.5), on(PLACE.path, 3.2, 0, 1.5), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="sad" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="grin" time={t} />
          </>
        );
      },
    },

    // 3.night (2.00s) — Warm Golden-Hour Evening: Rex sprints ahead down the cobblestone road!
    {
      cue: "3.night",
      subjects: [playerSub("rex")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, -3.2),
        to: on(PLACE.path, 0, 0, 1.8),
        sideDist: 5.8,
        side: 1,
        lead: 1.0,
        height: 1.8,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: { clock: "DUSK · THE TRAP" },
      note: "Golden sunset tracking run as Rex sprints ahead down Leo's straight cobblestone road.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -3.2), on(PLACE.path, 0, 0, 1.8), p);
        return (
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance} face="smug" time={t} />
        );
      },
    },

    // 3.dig (1.83s) — Rex digs a wide glowing ObsidianLavaPit straight across the cobblestone road!
    {
      cue: "3.dig",
      subjects: [playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.path, 1.35, 1.05, 1.8),
        dist: 6.2,
        distTo: 5.0,
        fromYaw: -34,
        toYaw: 20,
        pitch: 14,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: { stamp: { text: "LAVA TRAP!", color: "#ff3b30", at: 0.14 } },
      note: "Sweeping golden-hour reveal of the glowing ObsidianLavaPit dug across the path as Rex grins.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, 1.85, 0, 1.8)} rotationY={-0.8 + ease(p) * 0.4} animation="push" face="smug" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
        </>
      ),
    },

    // 3.march (2.33s -> split at 1.16s: Crane over straight march -> Tight side track toward lava!)
    {
      cue: "3.march",
      subjects: [playerSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.path, -2.0, 0, 7.6),
        to: on(PLACE.path, 2.0, 0, 6.2),
        on: on(PLACE.path, 0, 1.0, -2.2),
        onTo: on(PLACE.path, 0, 1.0, 0.2),
        height: 4.2,
        fov: 48,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: { banner: { text: "WALKING STRAIGHT INTO IT...", color: "#ff5548" } },
      note: "High sunset crane showing Leo marching straight down the road toward the glowing lava trench!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -2.6), on(PLACE.path, 0, 0, -0.4), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="neutral" time={t} />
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
        sideDist: 5.2,
        side: -1,
        lead: 0.7,
        height: 1.65,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Tense side-tracking shot as Leo's boots step inches from the molten lava rim.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, -0.4), on(PLACE.path, 0, 0, 0.55), p);
        return (
          <>
            <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="worried" time={t} />
            <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
          </>
        );
      },
    },

    // 3.late (1.67s) — Urgent close sweep: Leo freezes trying to reach for his mouse too late!
    {
      cue: "3.late",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.05, 0.65),
        dist: 4.5,
        distTo: 3.5,
        fromYaw: 32,
        toYaw: -22,
        pitch: 10,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: { stamp: { text: "CAN'T TURN IN TIME!", color: "#ff3b30", at: 0.1 } },
      note: "Fast close sweep as exclamation mark pops above Leo right at the lava brink!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" badge="!" badgePopStart={0.05} position={on(PLACE.path, 0, 0, 0.65)} rotationY={-0.15 + ease(p) * 0.3} animation="panic" face="wow" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
        </>
      ),
    },

    // 3.burn (2.07s -> split at 1.04s: Leo drops into glowing pit -> Iron gear scatters!)
    {
      cue: "3.burn",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 0.9, 1.6),
        dist: 5.4,
        distTo: 4.3,
        fromYaw: -28,
        toYaw: 22,
        pitch: 16,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-golden",
      shake: 0.015,
      hud: { banner: { text: "LOST ALL HIS IRON GEAR!", color: "#ff5548" } },
      note: "Impact sweep as Leo collapses into the glowing lava pit and sparks burst upward!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer key="leo" nameTag="Leo" position={on(PLACE.path, 0, 0, 1.15)} rotationY={ease(p) * 0.55} animation="collapse" face="scared" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 2.25)} size={2.2} />
          <Bits position={on(PLACE.path, 0, 0.6, 1.6)} t={t} count={16} color="#dce3ec" power={1.3} />
        </>
      ),
    },
    {
      cue: "3.burn",
      cut: 1.04,
      subjects: [playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.path, 1.85, 1.05, 1.8),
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
      note: "Reaction cut to Rex freezing as the server death message pops up.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.path, 1.85, 0, 1.8)} rotationY={-0.6 + ease(p) * 0.35} animation="cower" face="uneasy" time={t} />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0.02, 1.8)} size={2.2} />
        </>
      ),
    },

    // 3.chat2 (2.10s -> split at 1.05s: Empty-handed respawn -> Sad chat message)
    {
      cue: "3.chat2",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.path, 0, 1.05, -2.2),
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
      note: "Respawned empty-handed Leo hangs his head as his quiet apology pops into chat.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" nameTag="Leo" tears={1} position={on(PLACE.path, 0, 0, -2.2)} rotationY={-0.15 + ease(p) * 0.3} animation="ache" face="sad" time={t} />
      ),
    },
    {
      cue: "3.chat2",
      cut: 1.05,
      subjects: [playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.path, -0.8, 1.05, -0.5),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 24,
        toYaw: -18,
        pitch: 8,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "Friend Kai watches in worried silence after reading Leo's message.",
      stage: (t, { p }) => (
        <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={on(PLACE.path, -0.8, 0, -0.5)} rotationY={0.2 - ease(p) * 0.35} animation="shrug" face="worried" time={t} />
      ),
    },

    // 3.quit (1.80s) — Leo vanishes in a disconnect puff with yellow 'Leo left the game'!
    {
      cue: "3.quit",
      subjects: [playerSub("kai")],
      ...cam.sweep({
        on: on(PLACE.path, -0.4, 1.05, -1.2),
        dist: 6.2,
        distTo: 5.0,
        fromYaw: -28,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-golden",
      hud: {
        chat: [{ text: "Leo left the game", color: "#ffea59" }],
        stamp: { text: "DISCONNECTED", color: "#ffdd57", at: 0.14 },
      },
      note: "Behind/OTS reaction as Leo disappears in disconnect puffs and Kai steps forward toward camera.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, -0.5, 0, -1.8), on(PLACE.path, -0.5, 0, -0.4), p);
        return (
          <>
            {p < 0.28 ? (
              <LeoPlayer nameTag="Leo" position={on(PLACE.path, 0.4, 0, -2.2)} rotationY={0} animation="ache" face="sad" time={t} />
            ) : null}
            <Puffs position={on(PLACE.path, 0.4, 0.9, -2.2)} count={10} spread={0.9} />
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="sad" time={t} />
          </>
        );
      },
    },
  ],
});
