import {
  ADULT,
  Block,
  BreadLoaf,
  Bubble,
  CHILD,
  Hero,
  PLACE,
  ROBE,
  SculkPulse,
  Villager,
  WoodenSwordProp,
  WoolChicken,
  cam,
  ease,
  heroSub,
  jolt,
  kidVillagerSub,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  travel,
  villagerSub,
  wordAt,
} from "./kit";

const wHop = wordAt("1.hop", "hop");
const wDrop = wordAt("1.baker", "dropped");
const wSneeze = wordAt("2.school", "sneeze");
const wDropped = wordAt("2.toy", "dropped");
const wTwitched = wordAt("3.sensor", "twitched");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Red Wool Carpet Rule",
  shots: [
    // 1.town (1.90s) — High-parallax sunlit Frame-0 tracking shot along the crimson wool runner!
    {
      cue: "1.town",
      subjects: [heroSub, villagerSub("v1")],
      grade: "vibrant-day",
      ...cam.track({
        from: on(PLACE.square, -0.35, 0, 0.8),
        to: on(PLACE.square, -0.35, 0, 3.2),
        sideDist: 7.0,
        side: 1,
        lead: 1.0,
        height: 1.9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "NOBODY STEPS OFF THE CARPET!", color: "#ff5548" } },
      note: "Bright sunlit Frame-0 hook tracking Leo walking smoothly in wool boots beside a nervous villager on the red wool runner.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.58, 0, 0.8), on(PLACE.square, -0.58, 0, 3.2), p);
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={t} />
            <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 0.45, 0, 2.0)} rotationY={-0.35} lean={Math.sin(t * 5.5) * 0.14} turn={-0.3 + Math.sin(t * 3.5) * 0.14} hmm={0.6} />
          </>
        );
      },
    },

    // 1.hop (2.50s -> split at 1.25s: Wide crane of hopping neighbors -> Close hop arc!)
    {
      cue: "1.hop",
      subjects: [villagerSub("hopperA"), villagerSub("hopperB")],
      ...cam.streetOverview({
        from: on(PLACE.square, -2.2, 0, 8.2),
        to: on(PLACE.square, 2.2, 0, 6.8),
        on: on(PLACE.square, 0, 0.9, 1.8),
        height: 4.2,
        fov: 48,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { stamp: { text: "FLOOR IS LAVA!", color: "#ff3b30", at: 0.12 } },
      note: "High crane sweep showing two villagers hopping from red wool pad to red wool pad across the plaza.",
      stage: (t, { p }) => {
        const hopA = ease(p);
        const arcA = Math.sin(hopA * Math.PI) * 0.44;
        const hopB = ease(ramp(t, Math.max(0.05, wHop * 0.4), 1.1));
        const arcB = Math.sin(hopB * Math.PI) * 0.38;
        return (
          <>
            <Villager key="hopperA" robe={ROBE.brown} scale={ADULT} position={on(PLACE.square, -0.85 + hopA * 0.75, arcA, 1.55)} rotationY={Math.PI / 2} walk={hopA * 0.75} lean={0.14 * Math.sin(t * 6)} />
            <Villager key="hopperB" robe={ROBE.blue} scale={ADULT} position={on(PLACE.square, 0.25 + hopB * 0.65, arcB, 2.15)} rotationY={Math.PI / 2} walk={hopB * 0.65} nod={-0.15 * Math.cos(t * 5)} />
          </>
        );
      },
    },
    {
      cue: "1.hop",
      cut: 1.25,
      subjects: [villagerSub("hopperA")],
      ...cam.sweep({
        on: on(PLACE.square, 0.2, 0.95, 1.8),
        dist: 5.2,
        distTo: 4.2,
        fromYaw: -32,
        toYaw: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Close 52-degree sweep as the villager lands wobbling on the red wool pad avoiding bare cobblestone.",
      stage: (t, { p }) => {
        const arc = Math.sin(ease(p) * Math.PI) * 0.36;
        return (
          <Villager key="hopperA" robe={ROBE.brown} scale={ADULT} position={on(PLACE.square, -0.1 + ease(p) * 0.6, arc, 1.8)} rotationY={Math.PI / 2} walk={ease(p) * 0.6} lean={0.18 * Math.sin(t * 7)} />
        );
      },
    },

    // 1.baker (2.77s -> split at 1.38s: Loaf hits cobble -> Baker faints dramatically!)
    {
      cue: "1.baker",
      subjects: [villagerSub("baker"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 2.5, 0.92, 2.0),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -26,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "DROPPED 1 LOAF ON STONE...", color: "#ffd84d" } },
      note: "46-degree sunlit sweep as the baker accidentally drops a warm loaf onto bare cobblestone!",
      stage: (t) => {
        const fall = ease(ramp(t, Math.min(wDrop, 0.35), Math.min(wDrop, 0.35) + 0.45));
        return (
          <>
            <Villager key="baker" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 3.05, 0, 1.9)} rotationY={-0.35} lean={-0.18 * fall} nod={0.25} />
            <BreadLoaf position={on(PLACE.square, 2.5, 0.92 * (1 - fall) + 0.02, 2.15)} rotationY={fall * 1.6} />
            <Hero key="hero" position={on(PLACE.square, 1.85, 0, 2.05)} rotationY={0.45} animation="scared" face="wow" time={t} />
          </>
        );
      },
    },
    {
      cue: "1.baker",
      cut: 1.38,
      subjects: [villagerSub("baker")],
      ...cam.sweep({
        on: on(PLACE.square, 3.05, 0.92, 1.9),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 28,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { stamp: { text: "FAINTED!", color: "#ff3b30", at: 0.08 } },
      note: "Reverse reaction sweep as the baker tips backward fainting in dramatic terror!",
      stage: (t, { p }) => (
        <>
          <Villager key="baker" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 3.05, 0, 1.9)} rotationY={-0.35} lean={-0.55 * ease(p)} tilt={0.22 * ease(p)} />
          <BreadLoaf position={on(PLACE.square, 2.5, 0.02, 2.15)} rotationY={1.6} />
        </>
      ),
    },

    // 1.boots (2.90s -> split at 1.45s: Tracking Leo across bare stone -> Close wool-boot flex!)
    {
      cue: "1.boots",
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.square, -0.9, 0, 1.2),
        to: on(PLACE.square, -0.9, 0, 3.8),
        sideDist: 5.4,
        side: -1,
        lead: 0.9,
        height: 1.65,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "GRANDPA'S WOOL BOOTS = SILENT!", color: "#4ce87a" } },
      note: "Side-front tracking run as Leo strides boldly across bare cobblestone in Grandpa's fluffy white wool boots!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.9, 0, 1.2), on(PLACE.square, -0.9, 0, 3.8), p);
        return (
          <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={t} />
        );
      },
    },
    {
      cue: "1.boots",
      cut: 1.45,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.9, 0.78, 3.8),
        dist: 4.6,
        distTo: 3.7,
        fromYaw: -30,
        toYaw: 22,
        pitch: 12,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { stamp: { text: "ZERO SOUND!", color: "#4ce87a", at: 0.1 } },
      note: "Low-angle 52-degree sweep highlighting Leo's fluffy white wool-wrapped shoes on bare stone.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, -0.9, 0, 3.8)} rotationY={-0.2 + ease(p) * 0.45} animation="cheer" face="grin" time={t} />
      ),
    },

    // 2.socks (3.10s -> split at 1.55s: Wool-sock chickens strutting -> Leo laughing!)
    {
      cue: "2.socks",
      subjects: [heroSub, { key: "chick1", center: [0, 0.28, 0], size: [0.38, 0.52, 0.42] }],
      ...cam.sweep({
        on: on(PLACE.school, -0.25, 0.68, 1.85),
        dist: 6.8,
        distTo: 5.7,
        fromYaw: -28,
        toYaw: 20,
        pitch: 13,
        fov: 45,
      }),
      zone: "school",
      look: "overworld-day",
      hud: { banner: { text: "EVEN CHICKENS WEAR WOOL SOCKS!", color: "#ffd84d" } },
      note: "Sunny schoolyard sight-gag: chickens strut across the lawn wearing tiny white wool socks!",
      stage: (t, { p }) => {
        const strut = ease(p) * 0.65;
        return (
          <>
            <Hero key="hero" position={on(PLACE.school, -0.78, 0, 1.6)} rotationY={0.45} animation="point" face="grin" time={t} />
            <WoolChicken key="chick1" position={on(PLACE.school, -0.25 + strut, 0, 2.08)} rotationY={Math.PI / 2} walk={strut * 2.4} peck={Math.sin(t * 6) * 0.4} />
            <WoolChicken position={on(PLACE.school, -0.55 + strut * 0.85, 0, 2.52)} rotationY={Math.PI / 2} walk={strut * 2.0} peck={Math.cos(t * 5) * 0.35} />
          </>
        );
      },
    },
    {
      cue: "2.socks",
      cut: 1.55,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.school, -0.5, 0.78, 1.8),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: 26,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Close reverse sweep on Leo laughing as the wool-sock chickens waddle past.",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.school, -0.65, 0, 1.7)} rotationY={0.25 + ease(p) * 0.35} animation="laugh" face="laugh" time={t} />
          <WoolChicken position={on(PLACE.school, 0.25 + ease(p) * 0.45, 0, 2.1)} rotationY={Math.PI / 2} walk={ease(p) * 1.8} peck={Math.sin(t * 6) * 0.35} />
        </>
      ),
    },

    // 2.school (2.73s -> split at 1.36s: Kid sneezes ACHOO -> Sent straight home!)
    {
      cue: "2.school",
      subjects: [villagerSub("teacher"), kidVillagerSub("sneaker")],
      ...cam.sweep({
        on: on(PLACE.school, 0, 0.88, -2.0),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 26,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Outside the schoolhouse, a kid villager sneezes ACHOO while the strict teacher glares!",
      stage: (t) => {
        const achoo = jolt(t, Math.min(wSneeze, 0.45), 0.35);
        return (
          <>
            <Villager key="teacher" robe={ROBE.elder} scale={ADULT} position={on(PLACE.school, -0.62, 0, -2.05)} rotationY={0.45} lean={0.18} nod={0.18 * Math.sin(t * 5)} />
            <Villager key="sneaker" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.school, 0.55, 0, -1.95)} rotationY={-0.35} nod={achoo * 0.85} />
            <Bubble text="ACHOO!" position={on(PLACE.school, 0.55, 1.72, -1.9)} scale={0.72 * pop(t, 0.15)} />
          </>
        );
      },
    },
    {
      cue: "2.school",
      cut: 1.36,
      subjects: [kidVillagerSub("sneaker")],
      ...cam.sweep({
        on: on(PLACE.school, 0.7, 0.78, -1.2),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -28,
        toYaw: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "school",
      look: "overworld-day",
      hud: { stamp: { text: "SENT HOME!", color: "#ff3b30", at: 0.08 } },
      note: "Reverse sweep as the sneezing student trudges straight home down the wool carpet.",
      stage: (t, { p }) => {
        const d = ease(p) * 1.2;
        return (
          <Villager key="sneaker" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.school, 0.65, 0, -1.8 + d)} rotationY={0} walk={d} lean={0.15} />
        );
      },
    },

    // 2.trip (2.13s) — Leo stumbles on the schoolyard while kids recoil calling him LOUD FEETS!
    {
      cue: "2.trip",
      subjects: [heroSub, kidVillagerSub("kidA")],
      ...cam.sweep({
        on: on(PLACE.school, 0, 0.82, 1.3),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 22,
        pitch: 10,
        fov: 46,
      }),
      zone: "school",
      look: "overworld-day",
      hud: { stamp: { text: "NICKNAME: LOUD FEETS!", color: "#ffd84d", at: 0.14 } },
      note: "Wide 48-degree schoolyard sweep as clumsy Leo stumbles forward and kids step back.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.school, -0.68, 0, 0.6), on(PLACE.school, -0.68, 0, 1.9), p);
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="ouch" time={t} />
            <Villager key="kidA" robe={ROBE.red} kid scale={CHILD} position={on(PLACE.school, 0.65, 0, 1.4)} rotationY={-0.45} lean={-0.2 * ease(p)} turn={-0.25 + Math.sin(t * 5) * 0.14} />
            <Bubble text="SHHH!" dark position={on(PLACE.school, 0.65, 1.72, 1.4)} scale={0.62} />
          </>
        );
      },
    },

    // 2.toy (2.27s) — Planted childhood clue: Leo's carved wooden sword slips over the stone well rim!
    {
      cue: "2.toy",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.85, 0.82, -3.35),
        dist: 5.6,
        distTo: 4.5,
        fromYaw: -34,
        toYaw: 18,
        pitch: 14,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { clock: "AGE 5 · THE WELL" },
      note: "52-degree sweep around the open village well as young Leo's carved wooden sword tumbles inside!",
      stage: (t) => {
        const drop = ease(ramp(t, Math.max(0.08, wDropped * 0.6), Math.max(0.55, wDropped + 0.55)));
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -1.15, 0, -3.2)} rotationY={0.85 - drop * 0.25} animation="reach" face="wow" time={t} />
            <WoodenSwordProp position={on(PLACE.square, -0.35, 1.32 - drop * 1.2, -4.15)} rotation={[drop * 2.1, 0.4, 0.6]} scale={0.95 * (1 - drop * 0.45)} />
          </>
        );
      },
    },

    // 2.left (1.27s) — Elder pulls sad Leo away from the well!
    {
      cue: "2.left",
      subjects: [heroSub, villagerSub("elder1")],
      ...cam.sweep({
        on: on(PLACE.square, -0.35, 0.88, -2.2),
        dist: 7.2,
        distTo: 6.1,
        fromYaw: 28,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "NEVER GO NEAR THE WELL!", color: "#ff5548" } },
      note: "Fast reverse sweep as an elder shakes his head and leads sad Leo back onto the red carpet.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.95, 0, -2.5), on(PLACE.square, -0.65, 0, -1.7), p);
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="frown" time={t} />
            <Villager key="elder1" robe={ROBE.elder} scale={ADULT} position={on(PLACE.square, 0.35, 0, -2.1)} rotationY={-0.55} turn={Math.sin(t * 7) * 0.28} lean={0.12} />
          </>
        );
      },
    },

    // 2.snow (3.30s -> split at 1.65s: Elders stacking snow trough -> Close cold snowballs!)
    {
      cue: "2.snow",
      subjects: [villagerSub("elderA"), villagerSub("elderB")],
      ...cam.sweep({
        on: on(PLACE.square, -3.55, 0.92, -1.75),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 42,
        toYaw: -4,
        pitch: 12,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "SNOW TROUGH BY THE SQUARE", color: "#52a8ff" } },
      note: "Planted setup sweep: two elders pack fresh white snow blocks into the oak trough beside the square.",
      stage: (t, { p }) => (
        <>
          <Villager key="elderA" robe={ROBE.smith} scale={ADULT} position={on(PLACE.square, -3.75, 0, -1.25)} rotationY={-0.65} lean={0.22 * ease(p)} nod={0.18 * Math.sin(t * 4)} />
          <Villager key="elderB" robe={ROBE.brown} scale={ADULT} position={on(PLACE.square, -3.25, 0, -2.25)} rotationY={-1.05} turn={0.18 * Math.cos(t * 4)} />
          <Block position={on(PLACE.square, -4.55, 1.3 - ease(p) * 0.35, -1.65)} size={[0.42, 0.42, 0.42]} color="#f8fbff" />
        </>
      ),
    },
    {
      cue: "2.snow",
      cut: 1.65,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -3.9, 0.82, -1.2),
        dist: 5.2,
        distTo: 4.2,
        fromYaw: -20,
        toYaw: 28,
        pitch: 11,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Close sweep as curious Leo inspects the cold white snow packed inside the oak trough.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, -3.9, 0, -1.1)} rotationY={-0.8 + ease(p) * 0.35} animation="reach" face="wow" time={t} />
      ),
    },

    // 3.rule (2.70s -> split at 1.35s: Whispering neighbors -> Crane toward dark well!)
    {
      cue: "3.rule",
      subjects: [villagerSub("w1"), villagerSub("w2"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.92, 2.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -26,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "TOWN SECRET: SLEEPING GIANT BELOW", color: "#ffd84d" } },
      note: "Wide 46-degree sweep across whispering neighbors and uneasy Leo on the crimson carpet.",
      stage: (t, { p }) => (
        <>
          <Villager key="w1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, -0.78, 0, 2.1)} rotationY={0.5} lean={0.14} turn={0.2 + Math.sin(t * 5) * 0.12} />
          <Villager key="w2" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 0.78, 0, 2.15)} rotationY={-0.5} lean={0.14} nod={Math.sin(t * 4.5) * 0.14} />
          <Hero key="hero" position={on(PLACE.square, 0, 0, 2.95)} rotationY={-0.15 + ease(p) * 0.3} animation="scared" face="uneasy" time={t} />
        </>
      ),
    },
    {
      cue: "3.rule",
      cut: 1.35,
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.square, -0.8, 0, 1.4),
        to: on(PLACE.square, -0.8, 0, -1.8),
        sideDist: 5.8,
        side: 1,
        lead: 0.9,
        height: 1.85,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Behind/OTS tracking shot as Leo creeps cautiously north toward the mysterious stone well.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.8, 0, 1.4), on(PLACE.square, -0.8, 0, -1.8), p);
        return (
          <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="creep" animDistance={w.animDistance} face="fear" time={t} />
        );
      },
    },

    // 3.sensor (3.10s -> split at 1.55s: High crane into glowing cyan well -> Close sculk twitch!)
    {
      cue: "3.sensor",
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }, heroSub],
      ...cam.crane({
        on: on(PLACE.square, -0.45, 0.72, -3.95),
        dist: 7.2,
        toDist: 6.0,
        yaw: 22,
        fromPitch: 28,
        toPitch: 13,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { stamp: { text: "SCULK TENDRILS!", color: "#4cf6ff", at: 0.14 } },
      note: "High crane descending onto the open stone well where glowing cyan sculk tendrils twitch!",
      stage: (t) => {
        const pulse = ease(ramp(t, Math.max(0.08, wTwitched * 0.4), wTwitched + 0.55));
        return (
          <>
            <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.36 + Math.sin(t * 5) * 0.02, -4.6)} active={0.45 + pulse * 0.55} rings={0.2 + pulse * 0.55} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.92, 0, -3.35)} rotationY={0.55} animation="cower" face="fear" time={t} />
          </>
        );
      },
    },
    {
      cue: "3.sensor",
      cut: 1.55,
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.65, -4.6),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -30,
        toYaw: 24,
        pitch: 18,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "HEARS EVERY VIBRATION!", color: "#4cf6ff" } },
      note: "Tight 54-degree sweep around the pulsing cyan sculk rings inside the well rim.",
      stage: (t, { p }) => (
        <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.38, -4.6)} active={1} rings={0.3 + ease(p) * 0.65} t={t} />
      ),
    },

    // 3.thought (2.57s -> split at 1.28s: Leo glances back -> Wide town square suspense!)
    {
      cue: "3.thought",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.78, 1.4),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -28,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Sweeping portrait around Leo glancing nervously toward the stone well behind him.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, 0, 0, 1.4)} rotationY={-0.2 + ease(p) * 0.4} animation="talk" face="uneasy" time={t} />
      ),
    },
    {
      cue: "3.thought",
      cut: 1.28,
      subjects: [heroSub, villagerSub("v1")],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.88, 1.8),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: 24,
        toYaw: -18,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "WE THOUGHT IT WAS EVIL...", color: "#ff5548" } },
      note: "Wide reverse sweep across the square framing the silent well behind Leo.",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.65, 0, 1.8)} rotationY={0.15 + ease(p) * 0.25} animation="lookAround" face="worried" time={t} />
          <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 0.75, 0, 1.8)} rotationY={-0.25} lean={-0.12} turn={Math.sin(t * 4) * 0.15} />
        </>
      ),
    },

    // 3.wrong (1.57s) — Punchy close sweep for the open-loop hook 'could not have been more wrong'!
    {
      cue: "3.wrong",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.78, 1.4),
        dist: 4.5,
        distTo: 3.6,
        fromYaw: 28,
        toYaw: -22,
        pitch: 6,
        fov: 43,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { stamp: { text: "WE WERE WRONG.", color: "#ffd84d", at: 0.1 } },
      note: "Fast 50-degree sweep onto Leo's determined eyes as the open-loop hook lands!",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, 0, 0, 1.4)} rotationY={0.2 - ease(p) * 0.4} animation="shrug" face="brave" time={t} />
      ),
    },
  ],
});
