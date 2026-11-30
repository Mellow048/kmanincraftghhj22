import {
  ADULT,
  Block,
  Bubble,
  CHILD,
  Hero,
  PLACE,
  ROBE,
  Raider,
  SculkPulse,
  SnowballOrb,
  Villager,
  WardenGiant,
  cam,
  ease,
  heroSub,
  jolt,
  kidVillagerSub,
  on,
  pop,
  raiderSub,
  ramp,
  storyScene,
  timing,
  travel,
  villagerSub,
  wardenSub,
  wordAt,
} from "./kit";

const wSlam = wordAt("4.iron", "slammed");
const wKick = wordAt("4.laugh", "kicked");
const wShout = wordAt("4.mock", "shouted");
const wHorns = wordAt("4.climb", "horns");
const wSnap = wordAt("4.snap", "snapped");
const wBlind = wordAt("5.fact", "blind");
const wScoop = wordAt("5.grab", "scooped");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Iron Boots Wake the Deep Dark",
  shots: [
    // 4.dusk (2.40s) — Dramatic golden-hour crane as 4 iron-armored Raiders march through the stone gate!
    {
      cue: "4.dusk",
      subjects: [raiderSub("r1"), raiderSub("r2")],
      grade: "warm-sunset",
      ...cam.streetOverview({
        from: on(PLACE.hill, -2.0, 0, 4.8),
        to: on(PLACE.hill, 2.0, 0, 3.8),
        on: on(PLACE.hill, 0, 0.95, -4.2),
        onTo: on(PLACE.hill, 0, 0.95, -1.6),
        height: 3.8,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      hud: { clock: "DUSK · IRON RAIDERS" },
      note: "Sweeping sunset crane as four armored raiders march south through the village gate!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.hill, -0.62, 0, -4.4), on(PLACE.hill, -0.62, 0, -1.6), p);
        const b = travel(on(PLACE.hill, 0.65, 0, -4.6), on(PLACE.hill, 0.65, 0, -1.8), p);
        return (
          <>
            <Raider key="r1" chief position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="angry" time={t} />
            <Raider key="r2" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="angry" time={t} />
            <Raider position={on(PLACE.hill, -1.35, 0, -5.6 + ease(p) * 2.8)} rotationY={0} animation="walk" animDistance={ease(p) * 2.8} face="smug" time={t} />
            <Raider position={on(PLACE.hill, 1.35, 0, -5.8 + ease(p) * 2.8)} rotationY={0} animation="walk" animDistance={ease(p) * 2.8} face="smug" time={t} />
          </>
        );
      },
    },

    // 4.iron (2.50s) — Low side-front tracking shot as heavy iron boots SLAM across bare cobblestone!
    {
      cue: "4.iron",
      subjects: [raiderSub("r1"), raiderSub("r2")],
      ...cam.track({
        from: on(PLACE.hill, 0, 0, 3.2),
        to: on(PLACE.hill, 0, 0, 5.8),
        sideDist: 6.4,
        side: 1,
        lead: 1.1,
        height: 1.55,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      shake: 0.014,
      hud: { stamp: { text: "IRON BOOTS ON STONE!", color: "#ff3b30", at: 0.14 } },
      note: "Low tracking shot on heavy iron greaves slamming across the bare cobblestone road!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.hill, -0.55, 0, 3.2), on(PLACE.hill, -0.55, 0, 5.8), p);
        const b = travel(on(PLACE.hill, 0.58, 0, 3.0), on(PLACE.hill, 0.58, 0, 5.6), p);
        const thud = jolt(t, wSlam, 0.22);
        return (
          <>
            <Raider key="r1" chief position={[a.position[0], thud * 0.06, a.position[2]]} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="angry" time={t} />
            <Raider key="r2" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="smug" time={t} />
          </>
        );
      },
    },

    // 4.laugh (2.43s) — 50-degree sweep as Raider Captain laughs & kicks a red wool square flying!
    {
      cue: "4.laugh",
      subjects: [raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, 0.2, 0.92, 2.2),
        dist: 5.2,
        distTo: 4.1,
        fromYaw: -30,
        toYaw: 22,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "KICKED THE CARPET AWAY!", color: "#ff5548" } },
      note: "52-degree sweep as the Raider captain laughs and kicks a red wool carpet square flying!",
      stage: (t, { p }) => {
        const kick = ease(ramp(t, wKick * 0.6, wKick + 0.55));
        return (
          <>
            <Raider key="chief" chief position={on(PLACE.square, 0.2, 0, 2.2)} rotationY={-0.15 + ease(p) * 0.35} animation={t < wKick ? "laugh" : "push"} face="smug" time={t} />
            <Block position={on(PLACE.square, 0.5 + kick * 1.45, 0.08 + Math.sin(kick * Math.PI) * 0.45, 3.0 + kick * 0.5)} rotation={[kick * 0.9, kick * 1.2, kick * 0.6]} size={[0.95, 0.06, 0.95]} color="#c92a2a" />
          </>
        );
      },
    },

    // 4.mock (2.23s) — Wide opposite sweep as Raider Captain jeers COWARDS at huddled villagers!
    {
      cue: "4.mock",
      subjects: [raiderSub("chief"), villagerSub("v1")],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.92, 2.1),
        dist: 8.0,
        distTo: 6.8,
        fromYaw: 26,
        toYaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Wide opposite sweep as the Raider captain mocks cowering villagers huddled on the wool runner.",
      stage: (t, { p }) => (
        <>
          <Raider key="chief" chief position={on(PLACE.square, -0.78, 0, 2.0)} rotationY={0.35 + ease(p) * 0.25} animation="point" face="smug" time={t} />
          <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 0.78, 0, 2.2)} rotationY={-0.55} lean={-0.22} turn={Math.sin(t * 6) * 0.16} />
          <Bubble text="COWARDS!" position={on(PLACE.square, -0.72, 2.28, 2.0)} scale={0.74 * pop(t, Math.max(0.05, wShout - 0.2))} />
        </>
      ),
    },

    // 4.stomp (2.67s -> split at 1.34s: Raider stomps iron boot -> Cyan vibration rings hit well!)
    {
      cue: "4.stomp",
      subjects: [raiderSub("chief"), { key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.sweep({
        on: on(PLACE.square, -0.45, 0.78, -3.55),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -28,
        toYaw: 18,
        pitch: 16,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      shake: 0.015,
      hud: { banner: { text: "SOUND RINGS HIT THE WELL!", color: "#4cf6ff" } },
      note: "Heavy iron boot stomps send glowing cyan vibration rings shooting straight into the open well!",
      stage: (t, { p }) => (
        <>
          <Raider key="chief" chief position={on(PLACE.square, -0.85, 0, -2.75)} rotationY={0.35} animation="jump" face="smug" time={t} />
          <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.38, -4.6)} active={0.95} rings={0.2 + ease(p) * 0.75} t={t} />
        </>
      ),
    },
    {
      cue: "4.stomp",
      cut: 1.34,
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.6, -4.6),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: 30,
        toYaw: -22,
        pitch: 20,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { stamp: { text: "TOO LOUD!", color: "#ff3b30", at: 0.08 } },
      note: "Sky darkens to twilight as cyan sculk rings overload inside the well shaft!",
      stage: (t, { p }) => (
        <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.4, -4.6)} active={1} rings={0.35 + ease(p) * 0.65} t={t} />
      ),
    },

    // 4.shriek (2.40s) — Three glowing cyan shockwaves shriek out of the well as Leo covers his ears!
    {
      cue: "4.shriek",
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.45, 0.78, -3.9),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 22,
        pitch: 15,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.02,
      hud: {
        counter: { from: 1, to: 3, suffix: " SHRIEKS!", label: "SCULK SHRIEKER", color: "#4cf6ff", dur: 1.0 },
      },
      note: "Three bright cyan shockwaves burst upward out of the stone well while Leo cowers!",
      stage: (t) => (
        <>
          <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.42 + Math.sin(t * 7) * 0.03, -4.6)} active={1} rings={(t * 1.8) % 1} t={t} />
          <Hero key="hero" position={on(PLACE.square, -0.88, 0, -3.25)} rotationY={0.55} animation="scared" face="fear" time={t} />
        </>
      ),
    },

    // 4.climb (2.37s) — Towering glowing cyan Warden climbs up out of the well!
    {
      cue: "4.climb",
      subjects: [wardenSub],
      ...cam.crane({
        on: on(PLACE.square, 0, 1.25, -2.9),
        dist: 7.4,
        toDist: 6.2,
        yaw: -22,
        fromPitch: 18,
        toPitch: 4,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.02,
      hud: { stamp: { text: "THE WARDEN RISES!", color: "#4cf6ff", at: 0.16 } },
      note: "Dramatic crane down as twin glowing cyan horns and shoulders of the blind giant rise up from the well!",
      stage: (t) => {
        const rise = ease(ramp(t, 0, Math.max(0.9, wHorns + 0.65)));
        return (
          <WardenGiant key="warden" position={on(PLACE.square, 0, -0.85 + rise * 0.85, -2.9)} rotationY={0} roar={0.3 * rise} pulse={1.3} t={t} />
        );
      },
    },

    // 4.warden (2.77s -> split at 1.38s: Towering Warden strides forward -> Raider Captain freezes!)
    {
      cue: "4.warden",
      subjects: [wardenSub, raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, -0.35, 1.15, -0.6),
        dist: 8.6,
        distTo: 7.4,
        fromYaw: 24,
        toYaw: -18,
        pitch: 7,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { banner: { text: "12 FEET OF SOLID SCULK!", color: "#4cf6ff" } },
      note: "Towering 2.55m blind giant strides onto the square dwarfing the terrified raider captain!",
      stage: (t, { p }) => {
        const step = ease(p) * 1.1;
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.15, 0, -2.0 + step)} rotationY={0} walk={step * 1.5} pulse={1.3} t={t} />
            <Raider key="chief" chief position={on(PLACE.square, -0.88, 0, 0.55)} rotationY={0.45} animation="scared" face="fear" time={t} />
          </>
        );
      },
    },
    {
      cue: "4.warden",
      cut: 1.38,
      subjects: [raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, -0.88, 0.95, 0.55),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: -28,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Close reaction sweep on the Raider captain trembling in his heavy iron boots.",
      stage: (t, { p }) => (
        <Raider key="chief" chief position={on(PLACE.square, -0.88, 0, 0.55)} rotationY={0.25 + ease(p) * 0.35} animation="cower" face="fear" time={t} />
      ),
    },

    // 4.heart (2.63s -> split at 1.32s: Low power sweep on glowing ribcage core -> Throbbing horns!)
    {
      cue: "4.heart",
      subjects: [wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 1.28, -1.1),
        dist: 6.8,
        distTo: 5.8,
        fromYaw: -26,
        toYaw: 22,
        pitch: 3,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { banner: { text: "GLOWING RIBCAGE HEARTBEAT...", color: "#4cf6ff" } },
      note: "Low-angle 48-degree sweep across the giant's bone ribcage and throbbing cyan chest core!",
      stage: (t) => (
        <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -1.1)} rotationY={-0.15} roar={0.25 + 0.15 * Math.sin(t * 5)} hornSnap={Math.sin(t * 4) * 0.35} pulse={1.45} t={t} />
      ),
    },
    {
      cue: "4.heart",
      cut: 1.32,
      subjects: [wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 1.32, -1.1),
        dist: 6.2,
        distTo: 5.4,
        fromYaw: 26,
        toYaw: -18,
        pitch: 6,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Reverse sweep as the giant sniffs the air searching for the next vibration.",
      stage: (t, { p }) => (
        <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -1.1)} rotationY={-0.2 + ease(p) * 0.45} roar={0.2} hornSnap={0.4} pulse={1.5} t={t} />
      ),
    },

    // 4.freeze (2.30s) — Villagers & Leo freeze motionless on the crimson wool carpet!
    {
      cue: "4.freeze",
      subjects: [villagerSub("v1"), villagerSub("v2"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.9, 3.85),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 26,
        toYaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { stamp: { text: "DON'T MOVE A MUSCLE!", color: "#ffd84d", at: 0.12 } },
      note: "46-degree sweep around villagers and Leo frozen completely still on the red wool runner.",
      stage: (t, { p }) => (
        <>
          <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, -0.78, 0, 3.7)} rotationY={0.15} lean={-0.14} turn={Math.sin(t * 2.5) * 0.06} />
          <Hero key="hero" position={on(PLACE.square, 0, 0, 4.15)} rotationY={-0.15 + ease(p) * 0.3} animation="cower" face="fear" time={t} />
          <Villager key="v2" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 0.78, 0, 3.65)} rotationY={-0.15} lean={-0.16} nod={Math.sin(t * 3) * 0.06} />
        </>
      ),
    },

    // 4.kid (2.07s) — Little villager kid slips off the edge of the red wool carpet onto bare stone!
    {
      cue: "4.kid",
      subjects: [kidVillagerSub("little"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0.45, 0.78, 3.0),
        dist: 6.8,
        distTo: 5.7,
        fromYaw: -26,
        toYaw: 20,
        pitch: 11,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { stamp: { text: "STEPPED ON STONE!", color: "#ff3b30", at: 0.14 } },
      note: "Little villager kid slips forward off the red wool carpet onto bare cobblestone while Leo gasps!",
      stage: (t, { p }) => {
        const slip = ease(p) * 0.55;
        return (
          <>
            <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.75 + slip * 0.4, 0, 2.75 + slip * 0.5)} rotationY={Math.atan2(0.4, 0.5)} walk={Math.hypot(slip * 0.4, slip * 0.5)} tilt={0.22 * ease(p)} lean={0.18 * ease(p)} />
            <Hero key="hero" position={on(PLACE.square, -0.15, 0, 3.15)} rotationY={0.45} animation="reach" face="fear" time={t} />
          </>
        );
      },
    },

    // 4.snap (2.73s -> split at 1.36s: Both cyan horns SNAP toward kid -> Trembling kid closeup!)
    {
      cue: "4.snap",
      subjects: [wardenSub, kidVillagerSub("little")],
      ...cam.sweep({
        on: on(PLACE.square, 0.5, 1.12, 0.9),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -22,
        toYaw: 18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { banner: { text: "HORNS LOCKED ON THE KID!", color: "#ff5548" } },
      note: "Click! Both cyan acoustic horns on the blind giant snap sharply toward the trembling kid!",
      stage: (t) => {
        const snap = ease(ramp(t, Math.max(0.05, wSnap * 0.4), wSnap + 0.3));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.05, 0, -0.45)} rotationY={0.48 * snap} hornSnap={snap} roar={0.35 * snap} pulse={1.45} t={t} />
            <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.95, 0, 2.25)} rotationY={-0.35} lean={-0.22} turn={Math.sin(t * 14) * 0.14} />
          </>
        );
      },
    },
    {
      cue: "4.snap",
      cut: 1.36,
      subjects: [kidVillagerSub("little")],
      ...cam.sweep({
        on: on(PLACE.square, 0.95, 0.72, 2.25),
        dist: 4.6,
        distTo: 3.7,
        fromYaw: 28,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Close sweep on the terrified villager kid frozen on the cobblestone.",
      stage: (t) => (
        <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.95, 0, 2.25)} rotationY={-0.35} lean={-0.24} turn={Math.sin(t * 16) * 0.16} />
      ),
    },

    // 5.small (1.80s) — Close sweep on Leo looking down at his empty hands!
    {
      cue: "5.small",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.6, 0.78, 2.9),
        dist: 4.7,
        distTo: 3.8,
        fromYaw: 28,
        toYaw: -22,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "NO ARMOR · NO SWORD...", color: "#ffd84d" } },
      note: "50-degree sweep on Leo looking down at his empty hands.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, -0.6, 0, 2.9)} rotationY={-0.2 + ease(p) * 0.4} animation="shrug" face="uneasy" time={t} />
      ),
    },

    // 5.fact (2.70s -> split at 1.35s: Eureka realization -> Checklist of Leo's clever plan!)
    {
      cue: "5.fact",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.6, 0.78, 2.9),
        dist: 4.6,
        distTo: 3.7,
        fromYaw: -28,
        toYaw: 22,
        pitch: 6,
        fov: 43,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { stamp: { text: "IT'S BLIND!", color: "#4ce87a", at: 0.12 } },
      note: "Eureka snap! Leo's eyes light up realizing the blind giant hunts whichever sound is LOUDEST!",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.6, 0, 2.9)} rotationY={0.2 - ease(p) * 0.35} animation={t >= wBlind * 0.6 ? "jump" : "talk"} face="brave" time={t} />
          <Bubble text="SOUND!" position={on(PLACE.square, -0.55, 1.85, 2.9)} scale={0.72 * pop(t, 0.25)} />
        </>
      ),
    },
    {
      cue: "5.fact",
      cut: 1.35,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.6, 0.82, 2.9),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 24,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: {
        checklist: {
          title: "LEO'S PLAN",
          rows: [
            { text: "1. Silent wool boots", done: true },
            { text: "2. Grab snowballs", done: true },
            { text: "3. CLANG iron helmets!", done: true },
          ],
        },
      },
      note: "Crisp Minecraft HUD checklist pops in showing Leo's 3-step sound-lure plan!",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, -0.6, 0, 2.9)} rotationY={-0.25 + ease(p) * 0.35} animation="point" face="grin" time={t} />
      ),
    },

    // 5.silent (2.40s) — High-speed silent tracking sprint in wool boots to the snow trough!
    {
      cue: "5.silent",
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.square, -1.2, 0, 1.2),
        to: on(PLACE.square, -3.8, 0, -0.8),
        sideDist: 5.6,
        side: -1,
        lead: 0.9,
        height: 1.75,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "SILENT SPRINT IN WOOL BOOTS!", color: "#4ce87a" } },
      note: "Dynamic tracking shot as Leo sprints silently across bare stone to the oak snow trough!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -1.2, 0, 1.2), on(PLACE.square, -3.8, 0, -0.8), p);
        return (
          <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance} face="brave" time={t} />
        );
      },
    },

    // 5.grab (2.63s -> split at 1.32s: Scooping snow at trough -> Aiming snowballs!)
    {
      cue: "5.grab",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -4.05, 0.78, -1.2),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 34,
        toYaw: -14,
        pitch: 11,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Planted-clue payoff at the snow trough: Leo scoops up two bright white snowballs!",
      stage: (t) => {
        const grab = ease(ramp(t, 0.05, Math.max(0.5, wScoop + 0.35)));
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -4.05, 0, -1.2)} rotationY={-0.65} animation="reach" face="grin" time={t} />
            <SnowballOrb position={on(PLACE.square, -4.35, 0.95 + grab * 0.25, -1.35)} scale={0.85 + 0.25 * grab} />
          </>
        );
      },
    },
    {
      cue: "5.grab",
      cut: 1.32,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -3.6, 0.82, -0.8),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -24,
        toYaw: 24,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { stamp: { text: "LOCKED & LOADED!", color: "#52a8ff", at: 0.08 } },
      note: "Reverse sweep as Leo spins toward the raiders holding two bright white snowballs high!",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -3.6, 0, -0.8)} rotationY={0.75 + ease(p) * 0.3} animation="reachUp" face="brave" time={t} />
          <SnowballOrb position={on(PLACE.square, -3.35, 1.32, -0.65)} scale={1.05} />
          <SnowballOrb position={on(PLACE.square, -3.78, 1.32, -0.62)} scale={1.05} />
        </>
      ),
    },
  ],
});
