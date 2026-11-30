import {
  ADULT,
  Block,
  Bubble,
  CHILD,
  Hero,
  PLACE,
  Puffs,
  ROBE,
  Raider,
  SculkPulse,
  SnowballOrb,
  Villager,
  WardenGiant,
  cam,
  clamp01,
  ease,
  heroSub,
  ironStompPose,
  jolt,
  kickCarpetPose,
  kidVillagerSub,
  on,
  physicalGrabPose,
  pop,
  raiderSub,
  ramp,
  storyScene,
  timing,
  travel,
  turnAngle,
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

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Iron Boots Wake the Deep Dark",
  shots: [
    // 4.dusk (2.40s -> split at 1.20s: Raiders march through gate with vertical Vindicator axes -> Villagers scatter!)
    {
      cue: "4.dusk",
      subjects: [raiderSub("r1"), raiderSub("r2")],
      grade: "warm-sunset",
      ...cam.streetOverview({
        from: on(PLACE.hill, -2.0, 0, 4.6),
        to: on(PLACE.hill, 2.0, 0, 3.6),
        on: on(PLACE.hill, 0, 0.95, -4.6),
        onTo: on(PLACE.hill, 0, 0.95, -1.2),
        height: 3.6,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      note: "Sunset crane looking north as four iron-armored Raiders carrying gleaming Vindicator axes march briskly toward camera!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.hill, -0.62, 0, -5.2), on(PLACE.hill, -0.62, 0, -1.2), p);
        const b = travel(on(PLACE.hill, 0.65, 0, -5.5), on(PLACE.hill, 0.65, 0, -1.5), p);
        const rear = ease(p) * 4.0;
        return (
          <>
            <Raider key="r1" chief axe position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance * 1.15} face="angry" time={t} />
            <Raider key="r2" axe position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance * 1.15} face="angry" time={t} />
            <Raider axe position={on(PLACE.hill, -1.38, 0, -6.6 + rear)} rotationY={0} animation="run" animDistance={rear * 1.15} face="smug" time={t} />
            <Raider axe position={on(PLACE.hill, 1.38, 0, -6.8 + rear)} rotationY={0} animation="run" animDistance={rear * 1.15} face="smug" time={t} />
          </>
        );
      },
    },
    {
      cue: "4.dusk",
      cut: 1.2,
      subjects: [raiderSub("r1"), villagerSub("fleeV")],
      grade: "warm-sunset",
      ...cam.track({
        from: on(PLACE.hill, 0, 0, 3.8),
        to: on(PLACE.hill, 0, 0, 6.2),
        sideDist: 4.81,
        side: 1,
        lead: 5.29,
        height: 1.85,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      note: "At the edge of the red carpet, a villager gasps and sprints back toward town as the Raider squad storms past!",
      stage: (t, { p }) => {
        const r = travel(on(PLACE.hill, -0.5, 0, 3.6), on(PLACE.hill, -0.5, 0, 6.0), p);
        const v = travel(on(PLACE.hill, 0.5, 0, 4.1), on(PLACE.hill, 0.5, 0, 6.5), p);
        return (
          <>
            <Raider key="r1" chief axe position={r.position} rotationY={r.rotationY} animation="walk" animDistance={r.animDistance * 1.3} face="smug" time={t} />
            <Villager key="fleeV" robe={ROBE.farmer} scale={ADULT} position={v.position} rotationY={v.rotationY} walk={v.animDistance * 1.5} lean={0.22} />
          </>
        );
      },
    },

    // 4.iron (2.50s) — Low 3/4-front boot-level tracking shot as heavy iron boots SLAM across bare stone!
    {
      cue: "4.iron",
      subjects: [raiderSub("r1"), raiderSub("r2")],
      ...cam.track({
        from: on(PLACE.hill, 0, 0, 3.4),
        to: on(PLACE.hill, 0, 0, 6.8),
        sideDist: 4.16,
        side: 1,
        lead: 4.58,
        height: 1.45,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      shake: 0.015,
      note: "Low front-3/4 tracking shot on gleaming iron boots slamming bare cobblestone with dust puffs on every step!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.hill, -0.55, 0, 3.4), on(PLACE.hill, -0.55, 0, 6.8), p);
        const b = travel(on(PLACE.hill, 0.55, 0, 3.1), on(PLACE.hill, 0.55, 0, 6.5), p);
        const thud = jolt(t, wSlam, 0.22);
        return (
          <>
            <Raider key="r1" chief axe position={[a.position[0], thud * 0.06, a.position[2]]} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance * 1.25} face="angry" time={t} />
            <Raider key="r2" axe position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance * 1.25} face="smug" time={t} />
            <Puffs position={[a.position[0], 0.05, a.position[2]]} color="#d6cfc2" count={6} spread={0.4} rise={0.25} size={0.11} speed={1.5} />
          </>
        );
      },
    },

    // 4.laugh (2.43s) — Raider Captain ACTUALLY kicks with his right iron boot sending a red wool square flying!
    {
      cue: "4.laugh",
      subjects: [raiderSub("chief"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.25, 0.9, 2.2),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 20,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Raider captain swings his right iron boot forward kicking a red wool carpet square tumbling across the stone!",
      stage: (t, { p }) => {
        const kickWindow = clamp01((t - Math.max(0.15, wKick * 0.5)) / 0.42);
        const kickLeg = Math.sin(kickWindow * Math.PI);
        const fly = ease(clamp01((t - Math.max(0.28, wKick * 0.5 + 0.12)) / 0.65));
        return (
          <>
            <Raider
              key="chief"
              chief
              axe
              position={on(PLACE.square, 0.35, 0, 2.15)}
              rotationY={-0.35 + ease(p) * 0.25}
              pose={kickWindow > 0 && kickWindow < 1 ? kickCarpetPose(kickLeg, t) : undefined}
              animation="laugh"
              face="smug"
              time={t}
            />
            <Block
              position={on(PLACE.square, 0.25 - fly * 1.85, 0.04 + Math.sin(fly * Math.PI) * 0.62, 2.85 + fly * 0.85)}
              rotation={[fly * 1.6, fly * 2.1, fly * 1.1]}
              size={[0.95, 0.06, 0.95]}
              color="#c92a2a"
            />
            <Hero key="hero" position={on(PLACE.square, -0.82, 0, 2.35)} rotationY={0.55} animation="scared" face="angry" time={t} />
          </>
        );
      },
    },

    // 4.mock (2.23s) — Raider Captain brandishes his vertical Vindicator axe jeering at huddled villagers!
    {
      cue: "4.mock",
      subjects: [raiderSub("chief"), villagerSub("v1")],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.92, 2.1),
        dist: 7.8,
        distTo: 6.5,
        fromYaw: 28,
        toYaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Wide reverse sweep as the Raider captain raises his iron axe vertically jeering COWARDS at huddled townsfolk.",
      stage: (t, { p }) => (
        <>
          <Raider key="chief" chief axe position={on(PLACE.square, -0.78, 0, 2.0)} rotationY={0.4 + ease(p) * 0.25} animation="reachUp" face="smug" time={t} />
          <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 0.78, 0, 2.2)} rotationY={-0.55} lean={-0.26} turn={Math.sin(t * 9) * 0.2} />
          <Villager robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 1.38, 0, 2.65)} rotationY={-0.65} lean={-0.22} nod={Math.cos(t * 8) * 0.16} />
          <Bubble text="COWARDS!" position={on(PLACE.square, -0.72, 2.32, 2.0)} scale={0.72 * pop(t, Math.max(0.05, wShout - 0.2))} />
        </>
      ),
    },

    // 4.stomp (2.67s -> split at 1.34s: Raider lifts knee high & STOMPS iron boot -> Cyan vibration rings overload well!)
    {
      cue: "4.stomp",
      subjects: [raiderSub("chief"), { key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.sweep({
        on: on(PLACE.square, -0.45, 0.78, -3.55),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -26,
        toYaw: 20,
        pitch: 15,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      shake: 0.018,
      note: "Raider captain lifts his iron knee high and slams his boot onto bare stone sending cyan shockwaves into the well!",
      stage: (t, { p }) => {
        const lift = Math.sin(clamp01(p * 1.8) * Math.PI);
        const slamHit = p > 0.52 ? ease(clamp01((p - 0.52) / 0.25)) : 0;
        return (
          <>
            <Raider key="chief" chief axe position={on(PLACE.square, -0.85, 0, -2.65)} rotationY={0.35} pose={ironStompPose(lift, slamHit)} face="smug" time={t} />
            <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.38, -4.6)} active={0.95} rings={slamHit * 0.85} t={t} />
          </>
        );
      },
    },
    {
      cue: "4.stomp",
      cut: 1.34,
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.6, -4.6),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: 32,
        toYaw: -24,
        pitch: 20,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Darkness falls instantly as glowing cyan sculk rings overload inside the stone well shaft!",
      stage: (t, { p }) => (
        <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.4, -4.6)} active={1} rings={0.3 + ease(p) * 0.7} t={t} />
      ),
    },

    // 4.shriek (2.40s -> split at 1.20s: Three cyan shrieks erupt -> Raiders stumble back startled!)
    {
      cue: "4.shriek",
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.65, 0.78, -3.75),
        dist: 7.8,
        distTo: 6.5,
        fromYaw: -24,
        toYaw: 20,
        pitch: 15,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.022,
      note: "Three blinding cyan sonic rings shriek upward out of the stone well while Leo claps his hands over his ears!",
      stage: (t) => (
        <>
          <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.42 + Math.sin(t * 9) * 0.04, -4.6)} active={1} rings={(t * 2.4) % 1} t={t} />
          <Hero key="hero" position={on(PLACE.square, -1.42, 0, -2.85)} rotationY={0.55} animation="cower" face="fear" time={t} />
        </>
      ),
    },
    {
      cue: "4.shriek",
      cut: 1.2,
      subjects: [raiderSub("r1"), raiderSub("r2")],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.95, -1.4),
        dist: 7.6,
        distTo: 6.4,
        fromYaw: 24,
        toYaw: -18,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.02,
      note: "Smug smiles vanish: the Raiders stumble back startled as the ground trembles under their iron boots!",
      stage: (t, { p }) => {
        const back = ease(p) * 0.75;
        return (
          <>
            <Raider key="r1" chief axe position={on(PLACE.square, -0.55, 0, -1.8 + back)} rotationY={0} animation="stagger" animDistance={back * 1.4} face="wow" time={t} />
            <Raider key="r2" axe position={on(PLACE.square, 0.55, 0, -1.7 + back)} rotationY={0} animation="stagger" animDistance={back * 1.4} face="fear" time={t} />
          </>
        );
      },
    },

    // 4.climb (2.37s) — Towering glowing cyan Warden uncoils & rises in front of the stone well!
    {
      cue: "4.climb",
      subjects: [wardenSub],
      ...cam.crane({
        on: on(PLACE.square, 0, 1.25, -2.35),
        dist: 7.4,
        toDist: 6.1,
        yaw: -22,
        fromPitch: 19,
        toPitch: 3,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.024,
      note: "Dramatic crane down to low worm's-eye as the blind giant uncoils and rises towering in front of the stone well!",
      stage: (t) => {
        const rise = ease(ramp(t, 0, Math.max(0.85, wHorns + 0.55)));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -2.55 + rise * 0.45)} rotationY={0} kneel={1 - rise} walk={rise * 0.8} roar={0.55 * rise} pulse={1.4} t={t} />
            <Puffs position={on(PLACE.square, 0, 0.25, -2.55)} color="#22d8e8" count={10} spread={0.9} rise={0.8} size={0.18} speed={1.6} />
          </>
        );
      },
    },

    // 4.warden (2.77s -> split at 1.38s: Towering Warden stalks forward -> Snap dolly-zoom on trembling Raider Captain!)
    {
      cue: "4.warden",
      subjects: [wardenSub, raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, -0.3, 1.15, -0.6),
        dist: 8.6,
        distTo: 7.3,
        fromYaw: 24,
        toYaw: -18,
        pitch: 6,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Towering 2.55m blind giant stalks onto the square dwarfing the Raider captain!",
      stage: (t, { p }) => {
        const step = ease(p) * 1.45;
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.15, 0, -2.1 + step)} rotationY={0} walk={step * 1.7} pulse={1.4} t={t} />
            <Raider key="chief" chief axe position={on(PLACE.square, -0.85, 0, 0.65)} rotationY={0.45} animation="scared" face="fear" time={t} />
          </>
        );
      },
    },
    {
      cue: "4.warden",
      cut: 1.38,
      subjects: [raiderSub("chief")],
      ...cam.dollyZoom({
        on: on(PLACE.square, -0.85, 0.96, 0.65),
        dist: 5.0,
        to: 3.9,
        fov: 38,
        yaw: -20,
        pitch: 7,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Snap dolly-zoom onto the Raider captain trembling violently in his heavy iron armor!",
      stage: (t, { p }) => (
        <Raider key="chief" chief axe position={on(PLACE.square, -0.85, 0, 0.65)} rotationY={0.25 + ease(p) * 0.25} animation="cower" face="fear" time={t} />
      ),
    },

    // 4.heart (2.63s -> split at 1.32s: Low close sweep on throbbing cyan ribcage -> Sniffing acoustic horns!)
    {
      cue: "4.heart",
      subjects: [wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 1.28, -1.0),
        dist: 6.8,
        distTo: 5.8,
        fromYaw: -26,
        toYaw: 22,
        pitch: 2,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Low-angle 48-degree sweep across the bone ribcage and throbbing cyan soul-heart!",
      stage: (t) => (
        <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -1.0)} rotationY={-0.15} roar={0.28 + 0.18 * Math.sin(t * 7)} hornSnap={Math.sin(t * 6) * 0.4} pulse={1.55} t={t} />
      ),
    },
    {
      cue: "4.heart",
      cut: 1.32,
      subjects: [wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 1.34, -1.0),
        dist: 6.6,
        distTo: 5.7,
        fromYaw: 24,
        toYaw: -18,
        pitch: 6,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Reverse close sweep as the blind giant tilts its head sniffing the silent square.",
      stage: (t, { p }) => (
        <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -1.0)} rotationY={turnAngle(-0.25, 0.35, p)} roar={0.22} hornSnap={0.45} pulse={1.6} t={t} />
      ),
    },

    // 4.freeze (2.30s) — Villagers & Leo hold their breath frozen motionless on the red wool carpet!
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
      note: "46-degree sweep around villagers and Leo frozen completely still on the crimson wool carpet.",
      stage: (t, { p }) => (
        <>
          <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, -0.78, 0, 3.7)} rotationY={0.15} lean={-0.18} turn={Math.sin(t * 4) * 0.06} />
          <Hero key="hero" position={on(PLACE.square, 0, 0, 4.15)} rotationY={turnAngle(-0.15, 0.2, p)} animation="cower" face="fear" time={t} />
          <Villager key="v2" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 0.78, 0, 3.65)} rotationY={-0.15} lean={-0.2} nod={Math.sin(t * 4.5) * 0.06} />
        </>
      ),
    },

    // 4.kid (2.07s -> split at 1.03s: Little kid stumbles off wool -> Close cyan ripple under his shoe!)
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
      note: "A tiny villager kid loses his balance and stumbles off the red wool carpet onto bare stone while Leo reaches out!",
      stage: (t, { p }) => {
        const slip = ease(p) * 0.65;
        return (
          <>
            <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.68 + slip * 0.4, 0, 2.75 + slip * 0.4)} rotationY={Math.atan2(0.4, 0.4)} walk={slip * 1.4} tilt={0.28 * ease(p)} lean={0.24 * ease(p)} />
            <Hero key="hero" position={on(PLACE.square, -0.15, 0, 3.15)} rotationY={0.55} animation="reach" face="fear" time={t} />
          </>
        );
      },
    },
    {
      cue: "4.kid",
      cut: 1.03,
      subjects: [kidVillagerSub("little")],
      ...cam.sweep({
        on: on(PLACE.square, 1.08, 0.68, 3.15),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 28,
        toYaw: -18,
        pitch: 14,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Close-up as a faint cyan vibration ring ripples outward beneath the terrified kid's shoe on bare stone!",
      stage: (t, { p }) => (
        <>
          <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 1.08, 0, 3.15)} rotationY={-0.35} lean={-0.24} turn={Math.sin(t * 16) * 0.18} />
          <Block position={on(PLACE.square, 1.08, 0.02, 3.15)} size={[0.5 + ease(p) * 1.3, 0.025, 0.5 + ease(p) * 1.3]} color="#36f3ff" emissive="#25e4f5" emissiveIntensity={1.2 * (1 - p * 0.5)} />
        </>
      ),
    },

    // 4.snap (2.73s -> split at 1.36s: Both cyan horns WHIP-SNAP onto kid -> Kid trembles!)
    {
      cue: "4.snap",
      subjects: [wardenSub, kidVillagerSub("little")],
      ...cam.sweep({
        on: on(PLACE.square, 0.45, 1.12, 0.9),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -22,
        toYaw: 18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      note: "CLICK! Both glowing cyan horns on the blind giant whip-snap straight toward the trembling kid!",
      stage: (t) => {
        const snap = ease(ramp(t, Math.max(0.04, wSnap * 0.35), wSnap + 0.25));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.05, 0, -0.45)} rotationY={0.52 * snap} hornSnap={snap} roar={0.4 * snap} pulse={1.55} t={t} />
            <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.88, 0, 2.25)} rotationY={-0.35} lean={-0.25} turn={Math.sin(t * 18) * 0.16} />
          </>
        );
      },
    },
    {
      cue: "4.snap",
      cut: 1.36,
      subjects: [kidVillagerSub("little")],
      ...cam.dollyZoom({
        on: on(PLACE.square, 0.88, 0.72, 2.25),
        dist: 4.8,
        to: 3.8,
        fov: 38,
        yaw: 18,
        pitch: 8,
      }),
      zone: "square",
      look: "overworld-night",
      note: "Vertigo dolly-zoom on the frozen villager kid as the blind giant looms behind him!",
      stage: (t) => (
        <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.88, 0, 2.25)} rotationY={-0.35} lean={-0.26} turn={Math.sin(t * 18) * 0.18} />
      ),
    },

    // 5.small (1.80s) — Leo checks his empty hands then glances toward the snow trough!
    {
      cue: "5.small",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.6, 0.78, 2.9),
        dist: 4.7,
        distTo: 3.9,
        fromYaw: 30,
        toYaw: -22,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Leo looks down at his empty hands, then whips his head toward the snow trough.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, -0.6, 0, 2.9)} rotationY={turnAngle(0.25, -0.55, p)} animation="shrug" headYaw={-0.35 * ease(p)} face={p > 0.6 ? "brave" : "uneasy"} time={t} />
      ),
    },

    // 5.fact (2.70s -> split at 1.35s: Eureka jump! -> Glance at Raiders' shiny iron helmets!)
    {
      cue: "5.fact",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.6, 0.78, 2.9),
        dist: 4.7,
        distTo: 3.9,
        fromYaw: -28,
        toYaw: 24,
        pitch: 6,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Eureka! Leo hops up realizing the blind giant chases whichever sound is LOUDEST!",
      stage: (t, { p }) => {
        const jumpArc = Math.sin(clamp01((t - wBlind * 0.4) / 0.45) * Math.PI) * 0.34;
        return (
          <Hero key="hero" position={on(PLACE.square, -0.6, Math.max(0, jumpArc), 2.9)} rotationY={turnAngle(-0.2, 0.25, p)} animation="cheer" face="grin" time={t} />
        );
      },
    },
    {
      cue: "5.fact",
      cut: 1.35,
      subjects: [raiderSub("chief"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.1, 0.92, 1.8),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: 26,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Leo locks eyes on the Raider captain's shiny iron helmet — a walking dinner bell!",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.78, 0, 2.25)} rotationY={0.45} animation="point" face="grin" time={t} />
          <Raider key="chief" chief axe position={on(PLACE.square, 0.65, 0, 1.35)} rotationY={-0.45 + ease(p) * 0.2} animation="cower" face="fear" time={t} />
        </>
      ),
    },

    // 5.silent (2.40s) — High-speed front-3/4 silent sprint in wool boots straight to the oak snow trough!
    {
      cue: "5.silent",
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.square, -0.8, 0, 2.0),
        to: on(PLACE.square, -3.55, 0, -1.45),
        sideDist: 3.38,
        side: -1,
        lead: 3.72,
        height: 1.55,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Fast front-3/4 tracking shot leading Leo sprinting silently in wool boots right up to the oak snow trough!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.8, 0, 2.0), on(PLACE.square, -3.55, 0, -1.45), p);
        return (
          <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.25} face="brave" time={t} />
        );
      },
    },

    // 5.grab (2.63s -> split at 1.32s: Physical crouch dipping hands toward snow trough -> Pivoting with snowball IN HAND!)
    {
      cue: "5.grab",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -3.55, 0.78, -1.65),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 34,
        toYaw: -14,
        pitch: 12,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "REAL CONTACT: Leo bends his knees reaching right to the snow trough rim, lifting out a packed snowball in his hand!",
      stage: (t, { p }) => {
        const dip = Math.sin(clamp01(p * 1.35) * Math.PI) * 0.65;
        const hasBall = p >= 0.45;
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -3.55, 0, -1.65)}
              rotationY={-1.15}
              pose={physicalGrabPose(dip, false)}
              face="grin"
              time={t}
            >
              {hasBall ? <SnowballOrb position={[0, 0, 0.1]} scale={0.95} /> : null}
            </Hero>
            {hasBall ? <Puffs position={on(PLACE.square, -4.55, 0.88, -1.65)} color="#ffffff" count={7} spread={0.28} rise={0.3} size={0.1} speed={1.5} /> : null}
          </>
        );
      },
    },
    {
      cue: "5.grab",
      cut: 1.32,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -3.45, 0.82, -0.85),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: -26,
        toYaw: 26,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Reverse sweep as Leo pivots smoothly toward the Raiders gripping the snowball in his right hand!",
      stage: (t, { p }) => {
        const step = travel(on(PLACE.square, -3.55, 0, -1.2), on(PLACE.square, -3.15, 0, -0.75), p);
        return (
          <Hero
            key="hero"
            position={step.position}
            rotationY={step.rotationY}
            animation="walk"
            arms="reachUp"
            animDistance={step.animDistance * 1.3}
            face="brave"
            time={t}
          >
            <SnowballOrb position={[0, 0, 0.1]} scale={1.0} />
          </Hero>
        );
      },
    },
  ],
});
