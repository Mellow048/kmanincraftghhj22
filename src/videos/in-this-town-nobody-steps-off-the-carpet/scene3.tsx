import {
  ADULT,
  Bits,
  Block,
  BreadLoaf,
  Bubble,
  CHILD,
  DiamondTrio,
  HeldWoodenSword,
  Hero,
  PLACE,
  ROBE,
  Raider,
  SnowballOrb,
  SquareTownLife,
  SubscribeSign,
  Villager,
  WardenGiant,
  WoodenSwordProp,
  cam,
  clamp01,
  ease,
  heroSub,
  jolt,
  kidVillagerSub,
  on,
  physicalGrabPose,
  pitchSnowballPose,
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

const wClang = wordAt("5.clang", "Clang");
const wSpun = wordAt("5.turn", "spun");
const wSniff = wordAt("6.stop", "sniffed");
const wKneel = wordAt("6.kneel", "knelt");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Snowball Clangs & The Quiet Guardian",
  shots: [
    // 5.throw (1.90s) — Full 3-phase baseball windup & whip-release into arcing snowball!
    {
      cue: "5.throw",
      subjects: [heroSub, raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, -0.5, 0.92, 0.85),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -24,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Leo winds up overhead with the snowball in his right hand, whips forward at p=0.38, and launches it arcing toward the Raider captain's helmet!",
      stage: (t, { p }) => {
        const released = p >= 0.38;
        const fly = clamp01((p - 0.38) / 0.62);
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -1.35, 0, 0.8)} rotationY={1.35} pose={pitchSnowballPose(p)} face="brave" time={t}>
              {!released ? <SnowballOrb position={[0, 0, 0.1]} scale={0.95} /> : null}
            </Hero>
            <Raider key="chief" chief axe position={on(PLACE.square, 0.42, 0, 0.9)} rotationY={-0.45} animation="lookAround" face="fear" time={t} />
            {released ? (
              <SnowballOrb position={on(PLACE.square, -1.05 + fly * 1.45, 1.32 + Math.sin(fly * Math.PI) * 0.68, 0.86)} scale={1.0} />
            ) : null}
          </>
        );
      },
    },

    // 5.clang (2.47s -> split at 1.24s: CLANG impact on helmet -> Captain clutches ringing head!)
    {
      cue: "5.clang",
      subjects: [raiderSub("chief")],
      ...cam.sweep({
        on: on(PLACE.square, 0.55, 0.96, 0.9),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 30,
        toYaw: -22,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      shake: 0.02,
      note: "CLANG! The snowball explodes against the Raider captain's iron helmet sending snow shards and cyan sound rings outward!",
      stage: (t, { p }) => {
        const hit = jolt(t, Math.max(0.04, wClang * 0.4), 0.35);
        return (
          <>
            <Raider key="chief" chief axe position={on(PLACE.square, 0.55, 0, 0.9)} rotationY={-0.35 + ease(p) * 0.35} animation="ache" face="ouch" headPitch={-0.38 * hit} time={t} />
            <Bits position={on(PLACE.square, 0.55, 1.74, 1.02)} t={Math.max(0, t - 0.04)} color="#ffffff" count={18} power={2.4} />
            <Block position={on(PLACE.square, 0.55, 1.72, 0.9)} size={[0.5 + ease(p) * 1.8, 0.03, 0.5 + ease(p) * 1.8]} color="#36f3ff" emissive="#25e4f5" emissiveIntensity={1.2 * (1 - p * 0.6)} />
            <Bubble text="CLANG!" position={on(PLACE.square, 0.72, 2.38, 0.9)} scale={0.82 * pop(t, 0.04)} />
          </>
        );
      },
    },
    {
      cue: "5.clang",
      cut: 1.24,
      subjects: [raiderSub("chief"), raiderSub("r2")],
      ...cam.sweep({
        on: on(PLACE.square, 0.78, 0.95, 1.0),
        dist: 7.2,
        distTo: 6.0,
        fromYaw: -24,
        toYaw: 18,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "The ringing echo reverberates across the square as his squadmate stumbles back in horror!",
      stage: (t, { p }) => {
        const step = travel(on(PLACE.square, 1.15, 0, 1.05), on(PLACE.square, 1.38, 0, 1.35), p);
        return (
          <>
            <Raider key="chief" chief axe position={on(PLACE.square, 0.38, 0, 0.9)} rotationY={-0.2} animation="panic" face="dizzy" time={t} />
            <Raider key="r2" axe position={step.position} rotationY={-0.55} animation="cower" face="fear" time={t} />
          </>
        );
      },
    },

    // 5.turn (1.87s) — Blind giant WHIPS 180° away from the villager kid straight toward the ringing helmet!
    {
      cue: "5.turn",
      subjects: [wardenSub, kidVillagerSub("little")],
      ...cam.sweep({
        on: on(PLACE.square, 0.4, 1.12, 0.85),
        dist: 8.2,
        distTo: 7.0,
        fromYaw: 28,
        toYaw: -20,
        pitch: 13,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-night",
      note: "The blind giant whips around away from the relieved villager kid, locking its glowing horns onto the Raiders!",
      stage: (t) => {
        const spin = ease(ramp(t, Math.max(0.04, wSpun * 0.35), wSpun + 0.45));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.05, 0, -0.45)} rotationY={0.52 - spin * 1.05} hornSnap={1 - spin * 2} roar={0.35 * spin} pulse={1.5} t={t} />
            <Villager key="little" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.square, 0.88 - spin * 0.3, 0, 2.15 + spin * 0.3)} rotationY={-0.3} walk={spin * 0.8} />
          </>
        );
      },
    },

    // 5.pelt (2.57s -> split at 1.28s: Leo rapid-pitching snowballs -> Raiders flinching under barrage!)
    {
      cue: "5.pelt",
      subjects: [heroSub, raiderSub("r1")],
      ...cam.sweep({
        on: on(PLACE.square, -0.25, 0.92, 1.0),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -26,
        toYaw: 18,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Leo rapid-pitches snowballs across the square ringing helmet after helmet!",
      stage: (t) => {
        const pitchCycle = (t * 2.6) % 1;
        const f1 = (t * 2.6) % 1;
        const f2 = ((t + 0.5) * 2.6) % 1;
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -1.02, 0, 1.1)} rotationY={1.25} pose={pitchSnowballPose(pitchCycle)} face="grin" time={t} />
            <Raider key="r1" chief axe position={on(PLACE.square, 0.42, 0, 0.85)} rotationY={-0.5} animation="panic" face="ouch" time={t} />
            <Raider axe position={on(PLACE.square, 1.12, 0, 1.2)} rotationY={-0.65} animation="panic" face="fear" time={t} />
            <SnowballOrb position={on(PLACE.square, -0.82 + f1 * 1.25, 1.26 + Math.sin(f1 * Math.PI) * 0.52, 0.98)} />
            <SnowballOrb position={on(PLACE.square, -0.82 + f2 * 1.9, 1.26 + Math.sin(f2 * Math.PI) * 0.6, 1.15)} />
          </>
        );
      },
    },
    {
      cue: "5.pelt",
      cut: 1.28,
      subjects: [raiderSub("r1"), raiderSub("r2")],
      ...cam.sweep({
        on: on(PLACE.square, 0.72, 0.95, 1.0),
        dist: 7.2,
        distTo: 6.0,
        fromYaw: 28,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Close reverse sweep on the Raiders flinching as snowballs splatter across all four iron helmets!",
      stage: (t, { p }) => (
        <>
          <Raider key="r1" chief axe position={on(PLACE.square, 0.35, 0, 0.85)} rotationY={-0.4 + ease(p) * 0.5} animation="panic" face="ouch" time={t} />
          <Raider key="r2" axe position={on(PLACE.square, 1.08, 0, 1.1)} rotationY={-0.5 - ease(p) * 0.5} animation="panic" face="fear" time={t} />
          <Bits position={on(PLACE.square, 0.42, 1.72, 0.95)} t={t * 1.4} color="#ffffff" count={16} power={2.1} />
          <Bits position={on(PLACE.square, 1.08, 1.7, 1.1)} t={Math.max(0, t * 1.4 - 0.25)} color="#ffffff" count={14} power={2.0} />
        </>
      ),
    },

    // 5.roar (2.57s -> split at 1.28s: Thunderous Warden ROAR -> Front-3/4 charge at terrified Raiders!)
    {
      cue: "5.roar",
      subjects: [wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 1.28, -0.2),
        dist: 7.4,
        distTo: 6.3,
        fromYaw: -22,
        toYaw: 20,
        pitch: 3,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-night",
      shake: 0.026,
      note: "Low worm's-eye power sweep as the blind giant lunges forward throwing both huge sculk arms up in a sonic roar!",
      stage: (t, { p }) => {
        const k = ease(p);
        return (
          <WardenGiant key="warden" position={on(PLACE.square, 0, 0, -0.45 + k * 0.55)} rotationY={-0.15 + k * 0.38} walk={k * 1.1} roar={0.45 + 0.55 * k} pulse={1.7} t={t} />
        );
      },
    },
    {
      cue: "5.roar",
      cut: 1.28,
      subjects: [raiderSub("r1")],
      ...cam.track({
        from: on(PLACE.square, 0.55, 0, 0.6),
        to: on(PLACE.square, 1.35, 0, 3.0),
        sideDist: 4.42,
        side: 1,
        lead: 4.86,
        height: 1.75,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Front-3/4 chase tracking shot seeing the Raider captain's terrified face sprinting toward camera with the roaring Warden right behind him!",
      stage: (t, { p }) => {
        const r = travel(on(PLACE.square, 0.55, 0, 0.6), on(PLACE.square, 1.35, 0, 3.0), p);
        const k = ease(p);
        return (
          <>
            <WardenGiant position={on(PLACE.square, -0.1 + k * 0.85, 0, -0.5 + k * 2.1)} rotationY={Math.atan2(0.85, 2.1)} walk={k * 2.4} roar={0.65} pulse={1.55} t={t} />
            <Raider key="r1" chief position={r.position} rotationY={r.rotationY} animation="run" animDistance={r.animDistance * 1.3} face="fear" time={t} />
          </>
        );
      },
    },

    // 5.flee (2.47s) — FRONT-FACING CHASE! Camera sits on the north road leading IN FRONT of the 4 terrified Raiders sprinting toward us!
    {
      cue: "5.flee",
      subjects: [raiderSub("r1"), raiderSub("r2"), wardenSub],
      ...cam.streetOverview({
        from: on(PLACE.hill, 1.8, 0, -9.2),
        to: on(PLACE.hill, 1.2, 0, -11.4),
        on: on(PLACE.hill, 0.1, 1.05, -0.8),
        onTo: on(PLACE.hill, 0.1, 1.05, -4.6),
        height: 4.4,
        fov: 48,
      }),
      zone: "hill",
      look: "overworld-golden",
      note: "FRONT-FACING high-speed chase leading the four screaming Raiders sprinting straight toward us up the hill with the roaring Warden right behind them!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.hill, -0.35, 0, -0.8), on(PLACE.hill, -0.35, 0, -4.8), p);
        const b = travel(on(PLACE.hill, 0.58, 0, -1.0), on(PLACE.hill, 0.58, 0, -5.0), p);
        const run = ease(p) * 4.0;
        return (
          <>
            <Raider key="r1" chief position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance * 1.35} face="fear" time={t} />
            <Raider key="r2" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance * 1.35} face="fear" time={t} />
            <Raider position={on(PLACE.hill, -1.12, 0, -1.3 - run)} rotationY={Math.PI} animation="run" animDistance={run * 1.35} face="ouch" time={t} />
            <Raider position={on(PLACE.hill, 1.18, 0, -1.5 - run)} rotationY={Math.PI} animation="run" animDistance={run * 1.35} face="fear" time={t} />
            <WardenGiant key="warden" position={on(PLACE.hill, -0.45, 0, 1.8 - run)} rotationY={Math.PI} walk={run * 1.5} roar={0.45} pulse={1.3} t={t} />
          </>
        );
      },
    },

    // 6.back (2.53s -> split at 1.26s: Morning sunlight returns as Warden walks back -> Leo stands brave!)
    {
      cue: "6.back",
      subjects: [wardenSub, heroSub],
      grade: "vibrant-day",
      ...cam.sweep({
        on: on(PLACE.square, -0.15, 1.12, -0.2),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -24,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Warm morning sunlight returns: the towering giant walks calmly back down the square toward Leo.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.6;
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.15, 0, -2.4 + w)} rotationY={0} walk={w * 1.3} pulse={0.6} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.55, 0, 1.25)} rotationY={-0.25} animation="scared" face="uneasy" time={t} />
          </>
        );
      },
    },
    {
      cue: "6.back",
      cut: 1.26,
      subjects: [heroSub],
      grade: "vibrant-day",
      ...cam.sweep({
        on: on(PLACE.square, -0.55, 0.78, 1.25),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 28,
        toYaw: -18,
        pitch: 7,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Close front reaction on Leo swallowing hard and standing brave in his fluffy white wool boots.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, -0.55, 0, 1.25)} rotationY={turnAngle(-0.3, 0.15, p)} animation="talk" face={p > 0.5 ? "brave" : "uneasy"} time={t} />
      ),
    },

    // 6.stop (2.03s) — Two blocks apart, the blind giant leans down gently sniffing Leo's silent wool boots!
    {
      cue: "6.stop",
      subjects: [wardenSub, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.15, 1.08, 0.3),
        dist: 8.2,
        distTo: 7.0,
        fromYaw: 24,
        toYaw: -18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "42-degree sweep as the huge blind giant leans down sniffing Leo's silent wool-wrapped boots.",
      stage: (t) => {
        const sniff = ease(ramp(t, Math.max(0.04, wSniff * 0.35), wSniff + 0.5));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.25, 0, -0.55)} rotationY={-0.25} kneel={0.32 * sniff} hornSnap={Math.sin(t * 7) * 0.25} pulse={0.5} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.62, 0, 1.15)} rotationY={0.35} animation="lookAround" face="wow" time={t} />
          </>
        );
      },
    },

    // 6.kneel (2.30s) — Emotional sweep as the giant kneels beside the well and extends its huge sculk arm!
    {
      cue: "6.kneel",
      subjects: [wardenSub, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.1, 1.0, -0.4),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: -22,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "The giant kneels gently to one knee and extends its huge sculk arm toward the red wool carpet.",
      stage: (t) => {
        const kn = ease(ramp(t, Math.max(0.04, wKneel * 0.35), wKneel + 0.7));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.28, 0, -0.95)} rotationY={-0.28} kneel={0.25 + kn * 0.72} offer={kn} pulse={0.45} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.62, 0, 0.45)} rotationY={0.45} animation="lookAround" face="wow" time={t} />
          </>
        );
      },
    },

    // 6.gift (2.47s) — Warden's extended hand sets three sparkling cyan diamonds onto the red wool carpet!
    {
      cue: "6.gift",
      subjects: [{ key: "diamonds", center: [0, 0.14, 0], size: [0.68, 0.38, 0.48] }, heroSub, wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.1, 0.85, 0.05),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: 22,
        toYaw: -18,
        pitch: 12,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Kneeling beside the carpet, the giant places three sparkling cyan diamonds right in front of Leo!",
      stage: (t, { p }) => {
        const place = ease(clamp01(p * 1.6));
        return (
          <>
            <WardenGiant key="warden" position={on(PLACE.square, 0.28, 0, -0.65)} rotationY={-0.32} kneel={0.95} offer={1 - place * 0.35} pulse={0.42} t={t} />
            <DiamondTrio key="diamonds" position={on(PLACE.square, -0.05, 0.32 * (1 - place) + 0.02, 0.22)} scale={0.85 + 0.22 * place} t={t} />
            <Hero key="hero" position={on(PLACE.square, -0.62, 0, 0.48)} rotationY={0.55} animation="cheer" face="wow" time={t} />
          </>
        );
      },
    },

    // 6.sword (2.57s -> split at 1.28s: Childhood wooden sword rests on diamonds -> Leo KNEELS & physically picks it up!)
    {
      cue: "6.sword",
      subjects: [{ key: "sword", center: [0, 0.28, 0], size: [0.62, 0.55, 0.45] }, heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.25, 0.65, 0.3),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -26,
        toYaw: 22,
        pitch: 14,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Planted-clue payoff: Leo kneels all the way down so his hand physically touches his carved childhood wooden sword atop the diamonds!",
      stage: (t, { p }) => {
        const kneelK = ease(clamp01(p * 1.45));
        return (
          <>
            <DiamondTrio position={on(PLACE.square, -0.05, 0.02, 0.22)} scale={1.05} t={t} />
            <WoodenSwordProp key="sword" position={on(PLACE.square, -0.12, 0.16, 0.28)} rotation={[1.35, 0.45, 0]} scale={0.95} />
            <Hero key="hero" position={on(PLACE.square, -0.52, 0, 0.42)} rotationY={0.78} pose={physicalGrabPose(kneelK, true)} face="smile" time={t} />
          </>
        );
      },
    },
    {
      cue: "6.sword",
      cut: 1.28,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.45, 0.78, 0.42),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 26,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Leo stands back up holding his childhood wooden sword in his right hand, beaming up at the gentle giant!",
      stage: (t, { p }) => {
        const rise = 1 - ease(clamp01(p * 1.6));
        return (
          <>
            <DiamondTrio position={on(PLACE.square, -0.05, 0.02, 0.22)} scale={1.05} t={t} />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.52, 0, 0.42)}
              rotationY={turnAngle(0.75, 0.25, p)}
              pose={rise > 0.05 ? physicalGrabPose(rise, true) : undefined}
              animation="cheer"
              face="happy"
              time={t}
            >
              <HeldWoodenSword />
            </Hero>
          </>
        );
      },
    },

    // 6.truth (2.37s) — Townsfolk step out cheering softly around Leo and their gentle guardian!
    {
      cue: "6.truth",
      subjects: [villagerSub("v1"), villagerSub("v2"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.92, 1.9),
        dist: 8.4,
        distTo: 7.1,
        fromYaw: -26,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Wide sunlit square: smiling villagers gather along the red wool carpet waving softly at their guardian.",
      stage: (t, { p }) => {
        const vWalk = travel(on(PLACE.square, -1.15, 0, 2.3), on(PLACE.square, -0.78, 0, 1.95), p);
        return (
          <>
            <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={vWalk.position} rotationY={vWalk.rotationY} walk={vWalk.animDistance * 1.3} nod={0.22 * Math.sin(t * 7)} />
            <Hero key="hero" position={on(PLACE.square, 0, 0, 1.85)} rotationY={turnAngle(-0.2, 0.25, p)} animation="wave" face="happy" time={t}>
              <HeldWoodenSword />
            </Hero>
            <Villager key="v2" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 0.78, 0, 1.95)} rotationY={-0.35} turn={Math.sin(t * 6) * 0.18} nod={0.2 * Math.cos(t * 7)} />
            <SquareTownLife t={t + 10} />
          </>
        );
      },
    },

    // 6.now (2.73s -> split at 1.36s: Unrolling fresh wool carpet right to the well -> Cozy carpet ring!)
    {
      cue: "6.now",
      subjects: [heroSub, villagerSub("elder1")],
      ...cam.track({
        from: on(PLACE.square, 0, 0, -0.2),
        to: on(PLACE.square, 0, 0, -2.5),
        sideDist: 4.81,
        side: 1,
        lead: 5.29,
        height: 1.85,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Leo and the village elder briskly unroll fresh red wool carpet tiles right up to the stone well rim!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.45, 0, -0.2), on(PLACE.square, -0.45, 0, -2.5), p);
        const ew = travel(on(PLACE.square, 0.45, 0, -0.3), on(PLACE.square, 0.45, 0, -2.6), p);
        return (
          <>
            <Block position={on(PLACE.square, 0, -0.015, -1.2 - ease(p) * 0.9)} size={[2.2, 0.03, 1.2 + ease(p) * 1.8]} color="#d62828" />
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.25} face="grin" time={t} />
            <Villager key="elder1" robe={ROBE.elder} scale={ADULT} position={ew.position} rotationY={ew.rotationY} walk={ew.animDistance * 1.3} nod={0.2 * Math.sin(t * 8)} />
            <SquareTownLife t={t + 11} />
          </>
        );
      },
    },
    {
      cue: "6.now",
      cut: 1.36,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.68, 0.78, -2.8),
        dist: 5.2,
        distTo: 4.2,
        fromYaw: 28,
        toYaw: -20,
        pitch: 12,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Leo pats the soft crimson wool carpet laid snugly around the stone well rim.",
      stage: (t, { p }) => (
        <>
          <Block position={on(PLACE.square, 0, -0.015, -2.1)} size={[2.6, 0.03, 2.2]} color="#d62828" />
          <Hero key="hero" position={on(PLACE.square, -0.68, 0, -2.8)} rotationY={0.45} pose={physicalGrabPose(Math.sin(p * Math.PI) * 0.55, false)} face="happy" time={t} />
        </>
      ),
    },

    // 6.lunch (2.77s) — Heartwarming two-shot: Leo hands warm bread to the peaceful kneeling guardian!
    {
      cue: "6.lunch",
      subjects: [heroSub, wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.05, 0.95, -2.0),
        dist: 8.8,
        distTo: 7.6,
        fromYaw: -20,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Every afternoon on the soft wool carpet, Leo shares warm bread with the peaceful kneeling guardian!",
      stage: (t, { p }) => (
        <>
          <Block position={on(PLACE.square, 0, -0.015, -2.1)} size={[2.8, 0.03, 2.4]} color="#d62828" />
          <Hero key="hero" position={on(PLACE.square, -0.72 + ease(p) * 0.12, 0, -1.85)} rotationY={0.45} animation="walk" arms="reach" animDistance={ease(p) * 0.4} face="happy" time={t}>
            <BreadLoaf position={[0, 0, 0.14]} scale={0.95} />
          </Hero>
          <BreadLoaf position={on(PLACE.square, -0.1, 0.02, -1.75)} rotationY={0.4} />
          <WardenGiant key="warden" position={on(PLACE.square, 0.48, 0, -2.3)} rotationY={-0.38} kneel={0.92} offer={0.35} pulse={0.38} t={t} />
          <SquareTownLife t={t + 12} />
        </>
      ),
    },

    // 6.cta (1.97s) — Final warm subscribe shot (ONLY shot with HUD subscribe CTA!)
    {
      cue: "6.cta",
      subjects: [heroSub, wardenSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.05, 0.95, -2.0),
        dist: 8.8,
        distTo: 7.6,
        fromYaw: 20,
        toYaw: -18,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      hud: { subscribe: true },
      note: "Final sunlit subscribe shot: Leo waves holding his wooden sword beside the gentle kneeling guardian!",
      stage: (t, { p }) => (
        <>
          <Block position={on(PLACE.square, 0, -0.015, -2.1)} size={[2.8, 0.03, 2.4]} color="#d62828" />
          <Hero key="hero" position={on(PLACE.square, -0.68, 0, -1.85)} rotationY={turnAngle(0.25, -0.15, p)} animation="wave" face="grin" time={t}>
            <HeldWoodenSword />
          </Hero>
          <WardenGiant key="warden" position={on(PLACE.square, 0.48, 0, -2.3)} rotationY={-0.25} kneel={0.92} hornSnap={Math.sin(t * 7) * 0.22} pulse={0.38} t={t} />
          <SubscribeSign position={on(PLACE.square, -1.32, 0.42, -1.45)} rotationY={0.32} scale={0.76 * pop(t, 0.1)} tilt={-0.1 * ease(ramp(t, 0.55, 0.95))} />
          <SquareTownLife t={t + 13} />
        </>
      ),
    },
  ],
});
