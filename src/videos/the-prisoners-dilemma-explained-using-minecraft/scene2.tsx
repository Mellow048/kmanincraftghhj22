import {
  Balance,
  BoothConsole,
  Bubble,
  CompareChestPair,
  EliteLead,
  EmeraldFountain,
  EmeraldTrapPedestal,
  ExplainerCrowd,
  Felint,
  GoldMinecart,
  IronDropCage,
  PLACE,
  PartnerLeo,
  actorSub,
  cam,
  clamp01,
  ease,
  on,
  pop,
  propSub,
  ramp,
  storyScene,
  timing,
  travel,
  wordAt,
} from "./kit";

const wSlam = wordAt("5.slam", "slam");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Why Red Always Wins & The Double-Betrayal Climax",
  shots: [
    // 4.wait (2.37s -> split at 1.20s: Village Street pacing Felint -> Plaza duo)
    {
      cue: "4.wait",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.05, 2.2),
        dist: 5.4,
        distTo: 4.3,
        fromYaw: -28,
        toYaw: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { banner: { text: "WHY NOT JUST PRESS GREEN?", color: "#ffd84d" } },
      note: "Record-scratch sweep on Felint pacing down the bright village street scratching his head.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.shops, 0, 0, 1.4), on(PLACE.shops, 0, 0, 2.8), p);
        return (
          <Felint key="felint" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="wow" time={t} />
        );
      },
    },
    {
      cue: "4.wait",
      cut: 1.2,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 26,
        toYaw: -18,
        pitch: 12,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      note: "Wide sunlit sweep across both booths as Felint calculates his best move.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.1 + ease(p) * 0.35} animation="shrug" face="uneasy" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.1 - ease(p) * 0.35} animation="shrug" face="uneasy" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} />
          <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} />
        </>
      ),
    },

    // 4.ifgreen (2.20s) — Case 1: Loyal Leo presses GREEN!
    {
      cue: "4.ifgreen",
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0.82, 1.05, 0.35),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -26,
        toYaw: 24,
        pitch: 9,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "CASE 1: LEO PRESSES GREEN", color: "#4ce87a" } },
      note: "50-degree sweep onto loyal Leo smiling and pressing his emerald GREEN button.",
      stage: (t, { p }) => {
        const gp = ease(clamp01(p * 1.8));
        return (
          <>
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.35 - gp * 0.25} animation="push" face="smile" time={t} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} greenPress={gp} />
            <Bubble text="TRUST!" position={on(PLACE.plaza, 0.82, 2.35, 0.35)} scale={0.44 * pop(t, 0.2)} />
          </>
        );
      },
    },

    // 4.jump100 (3.20s -> split at 1.60s: CompareChestPair 50 vs 100 -> Felint sprints across bridge with 100!)
    {
      cue: "4.jump100",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.05, 1.4),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -24,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { banner: { text: "RED UPGRADES 50 → 100!", color: "#ffd84d" } },
      note: "Bright Village Street chest comparison: Felint walks from the GREEN=50 chest to the overflowing RED=100 chest!",
      stage: (t, { p }) => {
        const k = Math.min(10, 4 + Math.floor(ease(p) * 6.5));
        const w = travel(on(PLACE.shops, -0.75, 0, 1.8), on(PLACE.shops, 0.75, 0, 1.8), p);
        return (
          <>
            <CompareChestPair position={on(PLACE.shops, 0, 0, 0.4)} leftLabel="GREEN: 50" rightLabel="RED: 100!" leftCount={4} rightCount={k} />
            <Felint key="felint" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={t} />
          </>
        );
      },
    },
    {
      cue: "4.jump100",
      cut: 1.6,
      subjects: [actorSub("felint")],
      ...cam.track({
        from: on(PLACE.bridge, 0, 0, -2.0),
        to: on(PLACE.bridge, 0, 0, 2.6),
        sideDist: 5.8,
        side: -1,
        lead: 1.0,
        height: 1.75,
        fov: 44,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { stamp: { text: "+100 EMERALDS!", color: "#4ce87a", at: 0.08 } },
      note: "Fast ocean-bridge tracking run as Felint sprints away celebrating double the emeralds!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.bridge, 0, 0, -2.0), on(PLACE.bridge, 0, 0, 2.6), p);
        return (
          <>
            <Felint key="felint" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance} face="grin" time={t} />
            <EmeraldFountain position={w.position} t={t} count={14} spread={1.2} height={2.0} />
          </>
        );
      },
    },

    // 4.ifred (2.10s) — Case 2: Panicked Leo pulls RED!
    {
      cue: "4.ifred",
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0.82, 1.05, 0.35),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: 30,
        toYaw: -22,
        pitch: 9,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "CASE 2: LEO PULLS RED!", color: "#ff5548" } },
      note: "Opposite 52-degree sweep onto panicked Leo yanking his crimson RED lever.",
      stage: (t, { p }) => {
        const rp = ease(clamp01(p * 1.8));
        return (
          <>
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.4 - rp * 0.3} animation="push" face="wow" time={t} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} redPull={rp} />
          </>
        );
      },
    },

    // 4.sucker (2.33s -> split at 1.18s: Cage slams on Felint -> Leo sprints across bridge!)
    {
      cue: "4.sucker",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.05, 0.35),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: -30,
        toYaw: 18,
        pitch: 10,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        counter: { from: 1, to: 10, suffix: " DAYS TRAPPED!", label: "IF FELINT STAYS GREEN", color: "#ff5548", dur: 0.95 },
      },
      note: "Heavy iron cage slams down on broke Felint if he stayed on green!",
      stage: (t, { p }) => {
        const drop = ease(clamp01(p * 2.2));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.2 + ease(p) * 0.4} animation="panic" face="sad" time={t} />
            <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={drop} dustAt={1} />
          </>
        );
      },
    },
    {
      cue: "4.sucker",
      cut: 1.18,
      subjects: [actorSub("leo")],
      ...cam.track({
        from: on(PLACE.bridge, 0, 0, -1.8),
        to: on(PLACE.bridge, 0, 0, 2.4),
        sideDist: 5.8,
        side: 1,
        lead: 1.0,
        height: 1.75,
        fov: 44,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "FELINT GETS ZERO LOOT!", color: "#ff5548" } },
      note: "Cut to ocean bridge as Leo runs off with the emeralds while Felint gets nothing.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.bridge, 0, 0, -1.8), on(PLACE.bridge, 0, 0, 2.4), p);
        return (
          <PartnerLeo key="leo" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance} face="grin" time={t} />
        );
      },
    },

    // 4.save5 (1.93s) — Pulling RED cuts Felint's cage sentence in half 10 -> 5!
    {
      cue: "4.save5",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.05, 0.35),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: 26,
        toYaw: -22,
        pitch: 9,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        counter: { from: 10, to: 5, suffix: " DAYS (CUT IN HALF!)", label: "PULLING RED SAVES 5 DAYS", color: "#ffd84d", dur: 1.0 },
      },
      note: "Felint yanks RED back, cutting his penalty in half from 10 days down to 5!",
      stage: (t, { p }) => {
        const rp = ease(clamp01(p * 1.8));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.35 + rp * 0.3} animation="cheer" face="grin" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={rp} />
          </>
        );
      },
    },

    // 4.always (2.23s) — 3D Balance Scale tipping decisively toward RED on sunlit Village Street!
    {
      cue: "4.always",
      subjects: [propSub("scale", [1.5, 1.5, 0.7], 0.9), actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.02, 1.2),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -22,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { stamp: { text: "RED BEATS GREEN!", color: "#ff3b30", at: 0.14 } },
      note: "Sunlit Village Street: giant 3D Balance scale tips hard toward RED while Felint points.",
      stage: (t, { p }) => {
        const tilt = ease(p) * 0.45;
        return (
          <>
            <group key="scale" position={on(PLACE.shops, 0.42, 0, 1.2)} rotation={[0, tilt * 0.35, 0]}>
              <Balance
                position={[0, 0, 0]}
                tilt={tilt}
                left={<EmeraldFountain position={[0, 0, 0]} t={t} count={4} spread={0.2} height={0.3} />}
                right={<EmeraldFountain position={[0, 0, 0]} t={t} count={9} spread={0.25} height={0.5} />}
              />
            </group>
            <Felint key="felint" position={on(PLACE.shops, -0.82, 0, 1.35)} rotationY={0.3 + tilt * 0.4} animation="point" face="wow" time={t} />
          </>
        );
      },
    },

    // 5.leo (2.47s -> split at 1.25s: Leo nods smartly -> Golden-hour crane!)
    {
      cue: "5.leo",
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0.82, 1.05, 0.35),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -28,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "LEO RUNS THE SAME MATH!", color: "#52a8ff" } },
      note: "Fast sweep onto smart Leo across the plaza reaching the exact same conclusion.",
      stage: (t, { p }) => (
        <>
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.35 + ease(p) * 0.35} animation="point" face="smug" time={t} />
          <Bubble text="RED WINS!" dark position={on(PLACE.plaza, 0.82, 2.35, 0.35)} scale={0.44 * pop(t, 0.15)} />
        </>
      ),
    },
    {
      cue: "5.leo",
      cut: 1.25,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.plaza, -2.0, 0, 7.6),
        to: on(PLACE.plaza, 2.0, 0, 6.4),
        on: on(PLACE.plaza, 0, 1.05, 0.2),
        height: 4.0,
        fov: 48,
      }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { clock: "DECISION TIME" },
      note: "Golden-hour aerial sweep across the plaza as both friends lean toward their red levers.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.15 - ease(p) * 0.28} animation="reach" face="uneasy" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.15 + ease(p) * 0.28} animation="reach" face="uneasy" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} />
          <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} />
          <EmeraldTrapPedestal position={on(PLACE.plaza, 0, 0, -0.55)} drop={0} t={t} />
        </>
      ),
    },

    // 5.slam (2.53s -> split at 1.25s: 3-2-1 SLAM RED -> Twin Iron Cages CRASH DOWN!)
    {
      cue: "5.slam",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -26,
        toYaw: 16,
        pitch: 10,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { stamp: { text: "3 · 2 · 1 · SLAM!", color: "#ff3b30", at: 0.25 } },
      note: "Golden sunset sweep as BOTH friends slam their crimson levers down simultaneously!",
      stage: (t) => {
        const pull = ease(ramp(t, 0.15, Math.max(0.65, wSlam)));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.4 + pull * 0.3} animation="push" face="angry" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.4 - pull * 0.3} animation="push" face="angry" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={pull} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} redPull={pull} />
            <EmeraldTrapPedestal position={on(PLACE.plaza, 0, 0, -0.55)} drop={0} t={t} />
          </>
        );
      },
    },
    {
      cue: "5.slam",
      cut: 1.25,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.08, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 26,
        toYaw: -20,
        pitch: 14,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "DOUBLE BETRAYAL!", color: "#ff5548" } },
      note: "Opposite angle smash-cut as BOTH iron cages crash down around the two best friends!",
      stage: (t, { p }) => {
        const drop = ease(clamp01(p * 2.2));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.1 + ease(p) * 0.3} animation="panic" face="wow" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.1 - ease(p) * 0.3} animation="panic" face="wow" time={t} />
            <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={drop} dustAt={1} />
            <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={drop} dustAt={1} />
          </>
        );
      },
    },

    // 5.chute (2.07s) — Trapdoor swings open & Sterling walks beside his GoldMinecart packed with all 100 emeralds!
    {
      cue: "5.chute",
      subjects: [actorSub("sterling")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.48, -2.05),
        dist: 5.8,
        distTo: 4.6,
        fromYaw: -26,
        toYaw: 24,
        pitch: 10,
        fov: 45,
      }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "100 EMERALDS → STERLING!", color: "#ffd84d" } },
      note: "Trapdoor swings open dropping emeralds as Sterling strides beside his overflowing gold minecart.",
      stage: (t, { p }) => {
        const drop = ease(clamp01(p * 2.0));
        const st = travel(on(PLACE.plaza, -0.38, 0.58, -2.28), on(PLACE.plaza, 0.38, 0.58, -1.82), p);
        return (
          <>
            <EliteLead key="sterling" variant="tycoon" nameTag="Sterling" position={st.position} rotationY={st.rotationY} animation="walk" animDistance={st.animDistance} face="grin" time={t} />
            <EmeraldTrapPedestal position={on(PLACE.plaza, 0, 0, -0.55)} drop={drop} t={t} />
            <GoldMinecart position={on(PLACE.plaza, -0.6 + ease(p) * 1.2, 0.58, -1.25)} rotationY={0} loot={1} />
          </>
        );
      },
    },

    // 5.name (2.07s) — Back to bright sunlit Plaza hero title shot with reacting crowd!
    {
      cue: "5.name",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 20,
        pitch: 6,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "THE PRISONER'S DILEMMA", color: "#ffd84d", sub: "GAME THEORY'S FAMOUS TRAP" } },
      note: "Signature sunlit title shot: caged Felint & Leo flank Sterling while townsfolk watch.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.1 + ease(p) * 0.3} animation="shrug" face="sad" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.1 - ease(p) * 0.3} animation="shrug" face="sad" time={t} />
          <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={1} />
          <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={1} />
          <EliteLead variant="tycoon" position={on(PLACE.plaza, 0, 0.58, -2.05)} rotationY={0} animation="wave" face="smug" time={t} />
          <ExplainerCrowd
            positions={[
              on(PLACE.plaza, -2.4, 0, -4.6),
              on(PLACE.plaza, -0.8, 0, -4.8),
              on(PLACE.plaza, 0.8, 0, -4.8),
              on(PLACE.plaza, 2.4, 0, -4.6),
            ]}
            animation="wave"
            time={t}
          />
        </>
      ),
    },

    // 5.meaning (2.13s) — Village Street CompareChestPair: TOGETHER (100) vs SOLO (0)!
    {
      cue: "5.meaning",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.05, 1.8),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 24,
        toYaw: -20,
        pitch: 11,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { banner: { text: "SOLO GREED = BOTH LOSE!", color: "#ff5548" } },
      note: "Sunlit Village Street comparison: full TEAMWORK chest vs empty BETRAYAL chest as both friends walk away sighing.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.shops, -0.82, 0, 1.3), on(PLACE.shops, -0.82, 0, 2.2), p);
        const b = travel(on(PLACE.shops, 0.82, 0, 1.3), on(PLACE.shops, 0.82, 0, 2.2), p);
        return (
          <>
            <CompareChestPair position={on(PLACE.shops, 0, 0, 0.2)} leftLabel="TEAM: 100" rightLabel="SOLO: 0" leftCount={9} rightCount={0} />
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="sad" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="sad" time={t} />
          </>
        );
      },
    },
  ],
});
