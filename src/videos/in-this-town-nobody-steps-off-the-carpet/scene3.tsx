import {
  Bits,
  BreadLoaf,
  Bubble,
  CHILD,
  DiamondTrio,
  Hero,
  PLACE,
  ROBE,
  Raider,
  SnowballOrb,
  SubscribeSign,
  Villager,
  WardenGiant,
  WoodenSwordProp,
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

const wThrow = wordAt("5.throw", "threw");
const wClang = wordAt("5.clang", "Clang");
const wSpun = wordAt("5.turn", "spun");
const wSniff = wordAt("6.stop", "sniffed");
const wKneel = wordAt("6.kneel", "knelt");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Snowball Clangs & The Quiet Guardian",
  shots: [
    // 5.throw (1.90s) — Dynamic wide sweep as Leo hurls a snowball arcing across the square!
    {
      cue: "5.throw",
      subjects: [heroSub, raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, -0.55, 0.92, 0.85),
        dist: 8.6,
        distTo: 7.3,
        fromYaw: -24,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "SNOWBALL → IRON HELMET!", color: "#52a8ff" } },
      note: "42-degree action sweep as Leo hurls a bright white snowball arcing toward the Raider captain's helmet!",
      stage: (t) => {
        const fly = ease(ramp(t, Math.max(0.05, wThrow * 0.5), wThrow + 0.65));
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -1.45, 0, 0.8)} rotationY={1.25} animation="push" face="brave" time={t} />
            <Raider key="chief" chief position={on(PLACE.square, 0.35, 0, 0.9)} rotationY={-0.35} animation="talk" face="smug" time={t} />
            <SnowballOrb position={on(PLACE.square, -1.25 + fly * 1.55, 1.18 + Math.sin(fly * Math.PI) * 0.65, 0.85)} />
          </>
        );
      },
    },

    // 5.clang (2.47s) — CLANG! Snowball splatters against the Raider Captain's iron helmet!
    {
      cue: "5.clang",
      subjects: [raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, 0.6, 0.96, 0.9),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 30,
        toYaw: -22,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      shake: 0.018,
      hud: { stamp: { text: "CLANG!! 🔔", color: "#ffd84d", at: 0.1 } },
      note: "CLANG! The snowball splatters on the Raider captain's iron helmet sending snow bits flying!",
      stage: (t, { p }) => {
        const hit = jolt(t, Math.max(0.05, wClang * 0.5), 0.35);
        return (
          <>
            <Raider key="chief" chief position={on(PLACE.square, 0.6, 0, 0.9)} rotationY={-0.2 + ease(p) * 0.4} animation="ache" face="ouch" headPitch={-0.32 * hit} time={t} />
            <Bits position={on(PLACE.square, 0.6, 1.72, 1.05)} t={Math.max(0, t - 0.05)} color="#ffffff" count={16} power={2.2} />
            <Bubble text="CLANG!" position={on(PLACE.square, 0.75, 2.35, 0.9)} scale={0.82 * pop(t, 0.05)} />
          </>
        );
      },
    },

    // 5.turn (1.87s) — Blind giant SPINS away from the villager kid toward the ringing metal helmet!
    {
      cue: "5.turn",
      subjects: [wardenSub, kidVillagerSub("little")],
      ...cam.sweep({
        on: on(PLACE.square, 0.45, 1.12, 0.85),
        dist: 8.4,
        distTo: 7.1,
        fromYaw: -22,
        toYaw: 20,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      hud: { banner: { text: "NEW LOUDEST TARGET ACQUIRED!", color: "#4cf6ff" } },
      note: "The blind giant spins away from the relieved villager kid straight toward the clanging helmet!",
      stage: (t) => {
        const spin = ease(ramp(t, Math.max(0.05, wSpun * 0.4), wSpun + 0.55));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.05, 0, -0.45)} rotationY={0.48 - spin * 0.95} hornSnap={1 - spin * 2} pulse={1.4} t={t} />
            <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.95, 0, 2.15)} rotationY={-0.3} nod={0.18 * Math.sin(t * 5)} />
          </>
        );
      },
    },

    // 5.pelt (2.57s -> split at 1.28s: Rapid-fire snowball barrage -> Panicking Raiders!)
    {
      cue: "5.pelt",
      subjects: [heroSub, raiderSub("r1")],
      ...cam.sweep({
        on: on(PLACE.square, -0.2, 0.92, 1.0),
        dist: 8.4,
        distTo: 7.1,
        fromYaw: -28,
        toYaw: 18,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: {
        counter: { from: 1, to: 4, suffix: " HELMETS CLANGING!", label: "SNOWBALL BARRAGE", color: "#52a8ff", dur: 1.0 },
      },
      note: "Wide action sweep as Leo rapid-fires snowballs ringing across all four raiders' iron helmets!",
      stage: (t) => {
        const f1 = (t * 2.2) % 1;
        const f2 = ((t + 0.45) * 2.2) % 1;
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -1.05, 0, 1.1)} rotationY={1.15} animation="push" face="grin" time={t} />
            <Raider key="r1" chief position={on(PLACE.square, 0.45, 0, 0.85)} rotationY={-0.5} animation="panic" face="ouch" time={t} />
            <Raider position={on(PLACE.square, 1.15, 0, 1.2)} rotationY={-0.65} animation="panic" face="fear" time={t} />
            <SnowballOrb position={on(PLACE.square, -0.85 + f1 * 1.3, 1.2 + Math.sin(f1 * Math.PI) * 0.5, 1.0)} />
            <SnowballOrb position={on(PLACE.square, -0.85 + f2 * 1.95, 1.2 + Math.sin(f2 * Math.PI) * 0.58, 1.1)} />
          </>
        );
      },
    },
    {
      cue: "5.pelt",
      cut: 1.28,
      subjects: [raiderSub("r1"), raiderSub("r2")],
      ...cam.sweep({
        on: on(PLACE.square, 0.75, 0.95, 1.0),
        dist: 6.8,
        distTo: 5.7,
        fromYaw: 28,
        toYaw: -18,
        pitch: 10,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { stamp: { text: "CLANG! CLANG! CLANG!", color: "#ffd84d", at: 0.08 } },
      note: "Close reverse sweep on the raiders flinching as snowballs ring their helmets like dinner bells!",
      stage: (t, { p }) => (
        <>
          <Raider key="r1" chief position={on(PLACE.square, 0.35, 0, 0.85)} rotationY={-0.4 + ease(p) * 0.4} animation="panic" face="fear" time={t} />
          <Raider key="r2" position={on(PLACE.square, 1.15, 0, 1.1)} rotationY={-0.5 - ease(p) * 0.4} animation="panic" face="ouch" time={t} />
          <Bits position={on(PLACE.square, 0.75, 1.7, 1.0)} t={t} color="#ffffff" count={14} power={1.8} />
        </>
      ),
    },

    // 5.roar (2.57s -> split at 1.28s: Thunderous Warden ROAR -> Charging after Raiders!)
    {
      cue: "5.roar",
      subjects: [wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 1.28, -0.2),
        dist: 6.8,
        distTo: 5.7,
        fromYaw: -26,
        toYaw: 22,
        pitch: 4,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.025,
      hud: { stamp: { text: "ROOOAAAR!!", color: "#4cf6ff", at: 0.1 } },
      note: "Low power sweep as the blind giant lunges forward throwing both arms high in a thunderous sonic roar!",
      stage: (t, { p }) => {
        const k = ease(p);
        return (
          <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -0.45 + k * 0.55)} rotationY={-0.15 + k * 0.4} walk={k * 0.8} roar={0.4 + 0.6 * k} pulse={1.6} t={t} />
        );
      },
    },
    {
      cue: "5.roar",
      cut: 1.28,
      subjects: [wardenSub, raiderSub("r1")],
      ...cam.track({
        from: on(PLACE.square, 0, 0, -0.2),
        to: on(PLACE.square, 0.8, 0, 1.4),
        sideDist: 7.4,
        side: 1,
        lead: 1.0,
        height: 1.9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "CHARGING THE RAIDERS!", color: "#4cf6ff" } },
      note: "Fast tracking shot as the giant charges straight after the clanging raiders!",
      stage: (t, { p }) => {
        const r = travel(on(PLACE.square, 0.55, 0, 0.6), on(PLACE.square, 1.25, 0, 2.2), p);
        const k = ease(p);
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, -0.25 + k * 0.75, 0, -0.45 + k * 1.5)} rotationY={Math.atan2(0.75, 1.5)} walk={k * 1.8} roar={0.6} pulse={1.5} t={t} />
            <Raider key="r1" chief position={r.position} rotationY={r.rotationY} animation="run" animDistance={r.animDistance} face="fear" time={t} />
          </>
        );
      },
    },

    // 5.flee (2.47s) — High-speed chase tracking shot up the hillside gate as all 4 Raiders flee!
    {
      cue: "5.flee",
      subjects: [raiderSub("r1"), raiderSub("r2"), wardenSub],
      ...cam.streetOverview({
        from: on(PLACE.hill, 1.8, 0, 10.6),
        to: on(PLACE.hill, 1.2, 0, 8.8),
        on: on(PLACE.hill, 0.1, 1.05, 2.2),
        onTo: on(PLACE.hill, 0.1, 1.05, -0.8),
        height: 4.8,
        fov: 48,
      }),
      zone: "hill",
      look: "overworld-golden",
      hud: { banner: { text: "RAIDERS FLEE FOR THE HILLS!", color: "#4ce87a" } },
      note: "From behind chase crane as all four raiders sprint away north up the cobblestone hill with the giant behind them!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.hill, 0.05, 0, 1.6), on(PLACE.hill, 0.05, 0, -1.6), p);
        const b = travel(on(PLACE.hill, 0.88, 0, 1.4), on(PLACE.hill, 0.88, 0, -1.8), p);
        const run = ease(p) * 3.2;
        return (
          <>
            <Raider key="r1" chief position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="fear" time={t} />
            <Raider key="r2" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="fear" time={t} />
            <WardenGiant key="warden" position={on(PLACE.hill, -0.55, 0, 4.2 - run)} rotationY={Math.PI} walk={run * 1.3} pulse={1.2} t={t} />
          </>
        );
      },
    },

    // 6.back (2.53s) — Glorious morning sunlight returns: the giant walks calmly back toward Leo!
    {
      cue: "6.back",
      subjects: [wardenSub, heroSub],
      grade: "vibrant-day",
      ...cam.sweep({
        on: on(PLACE.square, -0.15, 1.12, -0.2),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -26,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { clock: "DEAD SILENCE..." },
      note: "Sunlit square: the giant calmly walks back toward Leo standing alone in his white wool boots.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.1;
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.15, 0, -2.0 + w)} rotationY={0} walk={w * 1.1} pulse={0.6} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.55, 0, 1.25)} rotationY={-0.25} animation="scared" face="uneasy" time={t} />
          </>
        );
      },
    },

    // 6.stop (2.03s) — Two blocks apart, the blind giant leans down sniffing Leo's fluffy wool boots!
    {
      cue: "6.stop",
      subjects: [wardenSub, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.15, 1.1, 0.3),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: 26,
        toYaw: -18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "44-degree sweep as the towering blind giant leans down gently sniffing Leo's wool-wrapped boots.",
      stage: (t) => {
        const sniff = ease(ramp(t, Math.max(0.05, wSniff * 0.4), wSniff + 0.55));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.3, 0, -0.55)} rotationY={-0.25} kneel={0.25 * sniff} hornSnap={Math.sin(t * 5) * 0.25} pulse={0.5} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.65, 0, 1.15)} rotationY={0.35} animation="talk" face="wow" time={t} />
          </>
        );
      },
    },

    // 6.kneel (2.30s) — Emotional sweep as the giant kneels gently beside the stone well!
    {
      cue: "6.kneel",
      subjects: [wardenSub, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.2, 1.02, -1.35),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -24,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Emotional sweep as the huge blind giant kneels gently beside the stone well rim.",
      stage: (t) => {
        const kn = ease(ramp(t, Math.max(0.05, wKneel * 0.4), wKneel + 0.75));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.38, 0, -1.85)} rotationY={-0.25} kneel={0.22 + kn * 0.72} pulse={0.45} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.78, 0, -0.95)} rotationY={0.45} animation="reach" face="wow" time={t} />
          </>
        );
      },
    },

    // 6.gift (2.47s) — Three sparkling cyan diamonds placed gently onto the red wool carpet!
    {
      cue: "6.gift",
      subjects: [{ key: "diamonds", center: [0, 0.14, 0], size: [0.68, 0.38, 0.48] }, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.22, 0.68, 0.3),
        dist: 5.6,
        distTo: 4.6,
        fromYaw: 28,
        toYaw: -20,
        pitch: 14,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-day",
      hud: {
        counter: { from: 0, to: 3, suffix: " DIAMONDS!", label: "GUARDIAN'S GIFT", color: "#4cf6ff", dur: 1.0 },
      },
      note: "Close sunlit sweep as three sparkling blue diamonds shine on the red wool carpet in front of Leo!",
      stage: (t) => {
        const grow = 0.85 + 0.25 * ease(ramp(t, 0, 0.6));
        return (
          <>
            <DiamondTrio key="diamonds" position={on(PLACE.square, 0.18, 0.02, 0.2)} scale={grow} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.62, 0, 0.42)} rotationY={0.55} animation="reach" face="wow" time={t} />
          </>
        );
      },
    },

    // 6.sword (2.57s) — Planted-clue payoff: Leo's tiny carved wooden sword from age 5 rests atop the diamonds!
    {
      cue: "6.sword",
      subjects: [{ key: "sword", center: [0, 0.28, 0], size: [0.62, 0.55, 0.45] }, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.22, 0.68, 0.3),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -26,
        toYaw: 22,
        pitch: 13,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { stamp: { text: "HIS WOODEN SWORD! ❤️", color: "#ffd84d", at: 0.14 } },
      note: "Planted-clue payoff: resting atop the three diamonds sits Leo's carved wooden sword from age five!",
      stage: (t) => {
        const lift = ease(ramp(t, 0, 0.65));
        return (
          <>
            <DiamondTrio position={on(PLACE.square, 0.18, 0.02, 0.2)} scale={1.05} t={t} />
            <WoodenSwordProp key="sword" position={on(PLACE.square, 0.18, 0.18 + lift * 0.08, 0.25)} rotation={[0.2, 0.35 + lift * 0.25, 1.15]} scale={1.05} />
            <Hero key="hero" position={on(PLACE.square, -0.58, 0, 0.42)} rotationY={0.55} animation="hug" face="smile" time={t} />
          </>
        );
      },
    },

    // 6.truth (2.63s -> split at 1.32s: Guardian kneeling -> Villagers cheering!)
    {
      cue: "6.truth",
      subjects: [wardenSub, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.1, 1.05, -0.55),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: 24,
        toYaw: -18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "NEVER A MONSTER — OUR GUARDIAN!", color: "#4ce87a" } },
      note: "Warm sunlit sweep as Leo waves to the kneeling blind guardian who protected their quiet village.",
      stage: (t, { p }) => (
        <>
          <WardenGiant key="warden" position={on(PLACE.square, 0.38, 0, -1.25)} rotationY={-0.3} kneel={0.85} pulse={0.45} t={t} />
          <Hero key="hero" position={on(PLACE.square, -0.62, 0, 0.15)} rotationY={0.25 + ease(p) * 0.25} animation="wave" face="grin" time={t} />
        </>
      ),
    },
    {
      cue: "6.truth",
      cut: 1.32,
      subjects: [villagerSub("v1"), villagerSub("v2")],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.92, 2.8),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Cut to the villagers smiling in relief along the crimson carpet.",
      stage: (t, { p }) => (
        <>
          <Villager key="v1" robe={ROBE.farmer} position={on(PLACE.square, -0.75, 0, 2.8)} rotationY={0.15} nod={0.22 * Math.sin(t * 5)} lean={0.1 * ease(p)} />
          <Villager key="v2" robe={ROBE.white} position={on(PLACE.square, 0.75, 0, 2.8)} rotationY={-0.15} nod={0.22 * Math.cos(t * 5)} lean={0.1 * ease(p)} />
        </>
      ),
    },

    // 6.now (2.17s) — Cheerful tracking walk down the red wool carpet!
    {
      cue: "6.now",
      subjects: [heroSub, villagerSub("v1")],
      ...cam.track({
        from: on(PLACE.square, 0, 0, 0.4),
        to: on(PLACE.square, 0, 0, 2.6),
        sideDist: 7.0,
        side: -1,
        lead: 1.0,
        height: 1.85,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "FRESH WOOL CARPET TO THE WELL!", color: "#ffd84d" } },
      note: "Bright morning tracking shot as Leo and neighbors stroll cheerfully down the red wool carpet.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.52, 0, 0.4), on(PLACE.square, -0.52, 0, 2.6), p);
        const d = ease(p) * 2.2;
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={t} />
            <Villager key="v1" robe={ROBE.white} position={on(PLACE.square, 0.58, 0, 0.3 + d)} rotationY={0} walk={d} nod={0.14 * Math.sin(t * 4)} />
          </>
        );
      },
    },

    // 6.lunch (2.50s -> split at 1.25s: Sharing warm bread at the well -> Happy Guardian nod!)
    {
      cue: "6.lunch",
      subjects: [heroSub, wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.05, 1.02, -2.55),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -24,
        toYaw: 20,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Heartwarming sweep as Leo shares fresh warm loaves of bread beside the kneeling guardian at the well.",
      stage: (t) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.72, 0, -2.35)} rotationY={0.35} animation="reach" face="smile" time={t} />
          <BreadLoaf position={on(PLACE.square, -0.15, 0.92, -2.45)} rotationY={0.4} scale={1.15} />
          <WardenGiant key="warden" position={on(PLACE.square, 0.58, 0, -2.75)} rotationY={-0.35} kneel={0.9} pulse={0.5} t={t} />
        </>
      ),
    },
    {
      cue: "6.lunch",
      cut: 1.25,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.65, 0.78, -2.35),
        dist: 4.7,
        distTo: 3.8,
        fromYaw: 26,
        toYaw: -18,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "LUNCH WITH OUR QUIET GUARDIAN ❤️", color: "#4ce87a" } },
      note: "Close warm sweep on smiling Leo holding up warm bread in his wool boots.",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.65, 0, -2.35)} rotationY={0.25 - ease(p) * 0.35} animation="cheer" face="grin" time={t} />
          <BreadLoaf position={on(PLACE.square, -0.25, 0.92, -2.35)} rotationY={0.4} scale={1.15} />
        </>
      ),
    },

    // 6.cta (2.17s) — Joyful final front sweep + 3D SubscribeSign + HUD subscribe pill!
    {
      cue: "6.cta",
      subjects: [heroSub, wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.15, 1.02, -2.45),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -22,
        toYaw: 20,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { subscribe: true },
      note: "Final sunlit subscribe sweep: Leo cheers in his wool boots next to the gentle guardian and 3D SubscribeSign!",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.78, 0, -2.25)} rotationY={0.1 + ease(p) * 0.2} animation="cheer" face="grin" time={t} />
          <WardenGiant key="warden" position={on(PLACE.square, 0.45, 0, -2.65)} rotationY={-0.15} kneel={0.85} hornSnap={Math.sin(t * 5) * 0.2} pulse={0.6} t={t} />
          <SubscribeSign position={on(PLACE.square, -1.62, 1.15, -2.05)} rotationY={0.22} scale={0.85 + 0.15 * ease(p)} />
        </>
      ),
    },
  ],
});
