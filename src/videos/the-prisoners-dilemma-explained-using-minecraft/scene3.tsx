import {
  BoothConsole,
  CoinPile,
  EmeraldFountain,
  ExplainerCrowd,
  Felint,
  FloatingNumber,
  LOOP_CLOSE_CAM,
  PLACE,
  PartnerLeo,
  PriceTag,
  VoxelCannon,
  actorSub,
  cam,
  clamp01,
  ease,
  loopPlazaStage,
  on,
  pop,
  storyScene,
  timing,
  travel,
} from "./kit";

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Bread Wars, Cannon Standoffs, Tit-for-Tat & Seamless Loop",
  shots: [
    // 6.bread (3.07s -> split at 1.55s: Rival ShopStand price war -> Both broke at 0!)
    {
      cue: "6.bread",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.08, -0.1),
        dist: 8.4,
        distTo: 7.0,
        fromYaw: -24,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { banner: { text: "REAL LIFE: PRICE WARS", color: "#ffd84d" } },
      note: "Sunlit market street: Felint and Leo undercut bread prices in front of their FELINT BREAD & LEO BREAD stalls.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.shops, -0.85, 0, -0.1)} rotationY={0.15 + ease(p) * 0.35} animation="point" face="angry" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.shops, 0.85, 0, -0.1)} rotationY={-0.15 - ease(p) * 0.35} animation="point" face="angry" time={t} />
          <PriceTag text="2 EM!" color="#ffd84d" position={on(PLACE.shops, -0.85, 2.28, -0.1)} scale={0.75} />
          <PriceTag text="1 EM!" color="#ff5548" position={on(PLACE.shops, 0.85, 2.28, -0.1)} scale={0.75 * pop(t, 0.2)} />
          <ExplainerCrowd
            positions={[
              on(PLACE.shops, -2.0, 0, 3.2),
              on(PLACE.shops, -0.7, 0, 3.4),
              on(PLACE.shops, 0.7, 0, 3.4),
              on(PLACE.shops, 2.0, 0, 3.2),
            ]}
            rotationY={Math.PI}
            animation="cheer"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "6.bread",
      cut: 1.55,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.05, 0.2),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 24,
        toYaw: -18,
        pitch: 9,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { stamp: { text: "PROFIT: 0 EMERALDS!", color: "#ff3b30", at: 0.1 } },
      note: "Reverse sweep as both rival bakers slump broke with zero emerald profit.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.shops, -0.82, 0, 0.2)} rotationY={-0.1 + ease(p) * 0.35} animation="ache" face="sad" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.shops, 0.82, 0, 0.2)} rotationY={0.1 - ease(p) * 0.35} animation="ache" face="sad" time={t} />
          <FloatingNumber text="0" color="#ff5548" position={on(PLACE.shops, 0, 1.9, 0.2)} height={0.62} />
        </>
      ),
    },

    // 6.cannons (2.73s -> split at 1.38s: Aerial river standoff -> Close cannon roll!)
    {
      cue: "6.cannons",
      subjects: [actorSub("felint")],
      ...cam.streetOverview({
        from: on(PLACE.kingdoms, -1.8, 0, 8.0),
        to: on(PLACE.kingdoms, 1.8, 0, 6.4),
        on: on(PLACE.kingdoms, -2.6, 1.05, 0.4),
        onTo: on(PLACE.kingdoms, -2.6, 1.05, 1.4),
        height: 4.4,
        fov: 48,
      }),
      zone: "kingdoms",
      look: "overworld-golden",
      hud: { banner: { text: "KINGDOM ARMS RACES", color: "#ff5548" } },
      note: "Dramatic golden-hour crane across the river gorge between Red Kingdom and Blue Kingdom with CastleKeep behind!",
      stage: (t, { p }) => {
        const push = ease(p) * 0.55;
        const w = travel(on(PLACE.kingdoms, -2.6, 0, 0.2), on(PLACE.kingdoms, -2.6, 0, 1.6), p);
        return (
          <>
            <Felint key="felint" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="angry" time={t} />
            <PartnerLeo position={on(PLACE.kingdoms, 2.8, 0, 0.8)} rotationY={-Math.PI / 2} animation="point" face="angry" time={t} />
            <VoxelCannon position={on(PLACE.kingdoms, -3.5 + push, 0.02, -0.5)} rotationY={Math.PI / 2} />
            <VoxelCannon position={on(PLACE.kingdoms, 3.5 - push, 0.02, -0.5)} rotationY={-Math.PI / 2} />
          </>
        );
      },
    },
    {
      cue: "6.cannons",
      cut: 1.38,
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.kingdoms, 3.0, 1.05, 0.6),
        dist: 5.2,
        distTo: 4.1,
        fromYaw: -34,
        toYaw: 18,
        pitch: 10,
        fov: 44,
      }),
      zone: "kingdoms",
      look: "overworld-golden",
      hud: { banner: { text: "AFRAID TO DISARM FIRST!", color: "#ffd84d" } },
      note: "Opposite tight parallax sweep on Blue Kingdom's siege cannon battery burning through gold.",
      stage: (t, { p }) => (
        <>
          <PartnerLeo key="leo" position={on(PLACE.kingdoms, 3.0, 0, 0.8)} rotationY={-1.1 + ease(p) * 0.35} animation="cower" face="worried" time={t} />
          <VoxelCannon position={on(PLACE.kingdoms, 3.0, 0.02, -0.5)} rotationY={-Math.PI / 2} recoil={Math.sin(t * 8) * 0.08} />
        </>
      ),
    },

    // 7.how (1.87s) — Pattern-interrupt cut to bright sunlit Bridge as Felint walks forward!
    {
      cue: "7.how",
      subjects: [actorSub("felint")],
      ...cam.track({
        from: on(PLACE.bridge, 0, 0, -2.0),
        to: on(PLACE.bridge, 0, 0, 2.0),
        sideDist: 5.4,
        side: 1,
        lead: 1.0,
        height: 1.7,
        fov: 44,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "HOW TO ESCAPE THE TRAP?", color: "#4ce87a" } },
      note: "Bright sunlit pattern interrupt: tracking Felint across the turquoise ocean bridge.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.bridge, 0, 0, -2.0), on(PLACE.bridge, 0, 0, 2.0), p);
        return (
          <Felint key="felint" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="wow" time={t} />
        );
      },
    },

    // 7.again (1.77s) — Both friends walk toward each other on the Village Street!
    {
      cue: "7.again",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.05, 2.4),
        dist: 8.4,
        distTo: 7.0,
        fromYaw: -24,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { clock: "ROUND 2 · TOMORROW" },
      note: "Felint and Leo stride toward each other on the village street to play again tomorrow!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.shops, -1.25, 0, 2.4), on(PLACE.shops, -0.58, 0, 2.4), p);
        const b = travel(on(PLACE.shops, 1.25, 0, 2.4), on(PLACE.shops, 0.58, 0, 2.4), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="grin" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="grin" time={t} />
          </>
        );
      },
    },

    // 7.winner (2.50s -> split at 1.25s: Crowd cheering tournament -> TIT FOR TAT checklist!)
    {
      cue: "7.winner",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 24,
        toYaw: -20,
        pitch: 6,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "TOURNAMENT WINNER:", color: "#ffd84d" } },
      note: "Heroic sweep on the sunlit plaza as cheering crowd celebrates the winning strategy.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.1 + ease(p) * 0.3} animation="cheer" face="grin" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.1 - ease(p) * 0.3} animation="cheer" face="grin" time={t} />
          <ExplainerCrowd
            positions={[
              on(PLACE.plaza, -2.6, 0, -3.8),
              on(PLACE.plaza, -1.3, 0, -4.0),
              on(PLACE.plaza, 0.0, 0, -4.1),
              on(PLACE.plaza, 1.3, 0, -4.0),
              on(PLACE.plaza, 2.6, 0, -3.8),
            ]}
            animation="cheer"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "7.winner",
      cut: 1.25,
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.05, 0.35),
        dist: 4.6,
        distTo: 3.7,
        fromYaw: -28,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "TIT FOR TAT",
          rows: [
            { text: "1. Start GREEN", done: true },
            { text: "2. Copy last move", done: true },
            { text: "3. Forgive fast", done: true },
          ],
        },
      },
      note: "Crisp Minecraft HUD checklist pops up with the 3 Tit-for-Tat rules while Felint waves.",
      stage: (t, { p }) => (
        <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.15 + ease(p) * 0.35} animation="wave" face="grin" time={t} />
      ),
    },

    // 7.round1 (2.27s) — Round 1: Both press GREEN & EmeraldFountain erupts!
    {
      cue: "7.round1",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 22,
        pitch: 11,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "STEP 1: START ON GREEN!", color: "#4ce87a" } },
      note: "Both friends press GREEN in Round 1 as emerald coins fountain upward between them!",
      stage: (t, { p }) => {
        const gp = ease(clamp01(p * 1.8));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.35 + gp * 0.25} animation="push" face="grin" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.35 - gp * 0.25} animation="push" face="grin" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} greenPress={gp} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} greenPress={gp} />
            <EmeraldFountain position={on(PLACE.plaza, 0, 0.2, -0.35)} t={t} count={14} spread={1.4} height={2.0} />
          </>
        );
      },
    },

    // 7.mirror (2.47s -> split at 1.25s: Leo plays move -> Felint mirrors instantly!)
    {
      cue: "7.mirror",
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0.82, 1.05, 0.35),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: 30,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "STEP 2: COPY PARTNER'S MOVE", color: "#52a8ff" } },
      note: "Close sweep on Leo pressing GREEN in Round 2.",
      stage: (t, { p }) => (
        <>
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.35 - ease(p) * 0.3} animation="push" face="grin" time={t} />
          <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} greenPress={1} />
        </>
      ),
    },
    {
      cue: "7.mirror",
      cut: 1.25,
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.05, 0.35),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -30,
        toYaw: 18,
        pitch: 9,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { stamp: { text: "COPIED!", color: "#4ce87a", at: 0.1 } },
      note: "Reverse sweep onto Felint immediately copying Leo's GREEN move!",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.35 + ease(p) * 0.3} animation="push" face="grin" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} greenPress={1} />
        </>
      ),
    },

    // 7.forgive (2.67s -> split at 1.35s: Punish once -> Forgive & sprint together across bridge!)
    {
      cue: "7.forgive",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 24,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "PUNISH ONCE → THEN FORGIVE!", color: "#ffd84d" } },
      note: "Quick retaliation check followed immediately by returning to green.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.1 + ease(p) * 0.3} animation="point" face="angry" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.1 - ease(p) * 0.3} animation="wave" face="smile" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} greenPress={1} />
          <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} greenPress={1} />
        </>
      ),
    },
    {
      cue: "7.forgive",
      cut: 1.35,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.track({
        from: on(PLACE.bridge, 0, 0, -2.2),
        to: on(PLACE.bridge, 0, 0, 2.6),
        sideDist: 7.4,
        side: -1,
        lead: 1.2,
        height: 1.85,
        fov: 46,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "TRUST STACKS EMERALDS!", color: "#4ce87a" } },
      note: "Tracking shot across the sunlit ocean bridge as Felint and Leo run together through an emerald shower!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.bridge, -0.45, 0, -2.2), on(PLACE.bridge, -0.45, 0, 2.6), p);
        const b = travel(on(PLACE.bridge, 0.45, 0, -2.2), on(PLACE.bridge, 0.45, 0, 2.6), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="grin" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="grin" time={t} />
            <EmeraldFountain position={on(PLACE.bridge, 0, 0.1, 0.2)} t={t} count={16} spread={1.6} height={2.2} />
          </>
        );
      },
    },

    // 8.you (2.03s) — Viewer challenge: back on the sunlit Plaza pointing across at best friend!
    {
      cue: "8.you",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "YOUR BEST FRIEND IS NEXT DOOR!", color: "#ffd84d" } },
      note: "Sweeping duo shot across the sunlit plaza with 100 emeralds gleaming between you and your best friend.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.15 + ease(p) * 0.3} animation="point" face="wow" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.15 - ease(p) * 0.3} animation="wave" face="smile" time={t} />
          <CoinPile position={on(PLACE.plaza, 0, 0.02, 0.35)} count={20} kind="emerald" spread={0.45} />
        </>
      ),
    },

    // 8.pick (1.93s) — Tight close sweep over Green Button vs Red Lever as Felint hesitates!
    {
      cue: "8.pick",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.95, 0.98, 0.55),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: 28,
        toYaw: -24,
        pitch: 12,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "GREEN (50) OR RED (100)?", color: "#4ce87a" } },
      note: "Close 52-degree sweep as Felint's hand hovers back and forth between GREEN and RED.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.5 + ease(p) * 0.45} animation="reach" face="uneasy" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} greenPress={0.35} redPull={0.25} />
        </>
      ),
    },

    // 8.comment (1.70s) — Direct viewer callout walking forward on Village Street with server chat poll!
    {
      cue: "8.comment",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.shops, 0, 1.05, 2.2),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -22,
        toYaw: 20,
        pitch: 9,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: {
        banner: { text: "COMMENT: GREEN OR RED?", color: "#ffd84d" },
        chat: [
          { sender: "Poll", text: "Vote below: [GREEN] or [RED]?", color: "#4ce87a" },
        ],
      },
      note: "Both characters stride forward waving straight at the viewer inviting honest comments.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.shops, -0.78, 0, 1.4), on(PLACE.shops, -0.78, 0, 2.8), p);
        const b = travel(on(PLACE.shops, 0.78, 0, 1.4), on(PLACE.shops, 0.78, 0, 2.8), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="grin" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="grin" time={t} />
          </>
        );
      },
    },

    // 8.loop (3.27s -> split at 1.55s: Tight betrayal reach -> Seamless LOOP_CLOSE_CAM landing on Frame 0!)
    {
      cue: "8.loop",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.05, 0.35),
        dist: 4.6,
        distTo: 3.7,
        fromYaw: -26,
        toYaw: 18,
        pitch: 8,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      note: "Tight sweep as Felint locks eyes on the crimson RED lever.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.45 + ease(p) * 0.35} animation="push" face="angry" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={ease(p) * 0.35} />
        </>
      ),
    },
    {
      cue: "8.loop",
      cut: 1.55,
      subjects: [actorSub("felint"), actorSub("leo"), actorSub("sterling")],
      ...LOOP_CLOSE_CAM,
      zone: "plaza",
      look: "overworld-day",
      note: "Seamless loop handoff: camera sweeps to exact LOOP_OPEN_CAM start pose at dist=8.2, yaw=-18, pitch=12 as cages begin dropping at progress=0.35!",
      stage: (t, { p }) => loopPlazaStage(t, 0.35 * ease(p)),
    },
  ],
});
