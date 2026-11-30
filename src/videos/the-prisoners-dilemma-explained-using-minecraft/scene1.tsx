import {
  BoothConsole,
  Bubble,
  CoinPile,
  EliteLead,
  EmeraldFountain,
  EmeraldTrapPedestal,
  Felint,
  FloatingNumber,
  GoldMinecart,
  IronDropCage,
  LOOP_OPEN_CAM,
  Official,
  PLACE,
  PartnerLeo,
  actorSub,
  cam,
  clamp01,
  ease,
  loopPlazaStage,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  travel,
  wordAt,
} from "./kit";

const wSlam = wordAt("1.cages", "slam");
const wTen = wordAt("3.ten", "slam");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The 100-Emerald Paradox & Sunlit Booth Deal",
  shots: [
    // 1.hook (2.10s) — Seamless Frame-0 climax hook on sunlit Emerald Plaza
    {
      cue: "1.hook",
      subjects: [actorSub("felint"), actorSub("leo"), actorSub("sterling")],
      grade: "vibrant-day",
      ...LOOP_OPEN_CAM,
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "THE PRISONER'S DILEMMA", color: "#ffd84d" } },
      note: "Bright sunlit Frame-0 climax hook matching [8.loop]: twin iron cages slam over Felint & Leo as 100 emeralds drop to Sterling.",
      stage: (t) => loopPlazaStage(t, 0.35 + 0.65 * ease(ramp(t, 0.05, 0.9))),
    },

    // 1.fifty (2.07s) — Sunlit Bridge tracking run: both friends sprinting out cheering with 50 emeralds each!
    {
      cue: "1.fifty",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.track({
        from: on(PLACE.bridge, 0, 0, -2.8),
        to: on(PLACE.bridge, 0, 0, 2.8),
        sideDist: 7.4,
        side: 1,
        lead: 1.2,
        height: 1.9,
        fov: 46,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "COULD WIN +50 EMERALDS EACH!", color: "#4ce87a" } },
      note: "Dynamic tracking shot over sparkling ocean bridge as Felint and Leo run forward beside emerald piles.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.bridge, -0.48, 0, -2.8), on(PLACE.bridge, -0.48, 0, 2.8), p);
        const b = travel(on(PLACE.bridge, 0.48, 0, -2.8), on(PLACE.bridge, 0.48, 0, 2.8), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="grin" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="grin" time={t} />
            <EmeraldFountain position={on(PLACE.bridge, 0, 0.1, 0)} t={t} count={14} spread={1.8} height={2.2} />
          </>
        );
      },
    },

    // 1.cages (2.63s -> split at 1.32s into TWO fast punchy angles!)
    {
      cue: "1.cages",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.02, 0.35),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: 34,
        toYaw: -18,
        pitch: 9,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { stamp: { text: "BETRAY!", color: "#ff3b30", at: 0.12 } },
      note: "Fast 52-degree sweep onto Felint slamming the glowing red lever.",
      stage: (t) => {
        const pull = ease(ramp(t, 0.05, Math.max(0.45, wSlam + 0.15)));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.35 + pull * 0.28} animation="push" face="angry" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={pull} />
          </>
        );
      },
    },
    {
      cue: "1.cages",
      cut: 1.32,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -26,
        toYaw: 22,
        pitch: 14,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "BOTH LOCKED IN CAGES!", color: "#ff5548" } },
      note: "Reverse wide sweep as BOTH heavy iron cages slam down around Felint and Leo with dust clouds!",
      stage: (t, { p }) => {
        const drop = ease(clamp01(p * 2.2));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.15 + ease(p) * 0.25} animation="panic" face="wow" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.15 - ease(p) * 0.25} animation="panic" face="wow" time={t} />
            <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={drop} dustAt={1} />
            <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={drop} dustAt={1} />
          </>
        );
      },
    },

    // 1.crazy (2.23s) — Power low sweep on smiling Sterling pacing across his gold cart dais!
    {
      cue: "1.crazy",
      subjects: [actorSub("sterling")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.55, -2.05),
        dist: 5.2,
        distTo: 4.1,
        fromYaw: -28,
        toYaw: 24,
        pitch: -4,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "ZERO MISTAKES MADE?!", color: "#ffd84d" } },
      note: "Low-angle 52-degree sweep on Mayor Sterling pacing smugly beside his emerald-packed gold minecart.",
      stage: (t, { p }) => {
        const st = travel(on(PLACE.plaza, -0.38, 0.58, -2.28), on(PLACE.plaza, 0.38, 0.58, -1.82), p);
        return (
          <>
            <EliteLead key="sterling" variant="tycoon" nameTag="Sterling" position={st.position} rotationY={st.rotationY} animation="walk" animDistance={st.animDistance} face="smug" time={t} />
            <GoldMinecart position={on(PLACE.plaza, 1.25, 0.58, -1.95)} rotationY={-0.3} loot={1} />
          </>
        );
      },
    },

    // 2.heist (2.63s -> split at 1.35s: Vault door burst -> Furious Sterling reaction!)
    {
      cue: "2.heist",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.bridge, 0, 1.05, -7.8),
        dist: 8.2,
        distTo: 6.8,
        fromYaw: -24,
        toYaw: 20,
        pitch: 12,
        fov: 46,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { clock: "10 MIN EARLIER" },
      note: "Flashback at Sterling's open gold vault gate as Felint and Leo bolt out carrying emeralds.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.bridge, -0.48, 0, -9.0), on(PLACE.bridge, -0.48, 0, -6.6), p);
        const b = travel(on(PLACE.bridge, 0.48, 0, -9.0), on(PLACE.bridge, 0.48, 0, -6.6), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="grin" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="grin" time={t} />
            <CoinPile position={on(PLACE.bridge, 0, 0.02, -8.8)} count={16} kind="gold" spread={0.6} />
          </>
        );
      },
    },
    {
      cue: "2.heist",
      cut: 1.35,
      subjects: [actorSub("sterling")],
      ...cam.sweep({
        on: on(PLACE.bridge, 0, 1.05, -9.0),
        dist: 5.2,
        distTo: 4.1,
        fromYaw: 30,
        toYaw: -20,
        pitch: 8,
        fov: 44,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { stamp: { text: "VAULT RAIDED!", color: "#ff3b30", at: 0.08 } },
      note: "Fast reaction sweep onto furious Mayor Sterling pointing after the raiders outside his empty vault.",
      stage: (t, { p }) => (
        <>
          <EliteLead key="sterling" variant="tycoon" nameTag="Sterling" position={on(PLACE.bridge, 0, 0, -9.0)} rotationY={-0.25 + ease(p) * 0.45} animation="point" face="angry" time={t} />
          <Bubble text="STOP THEM!" dark position={on(PLACE.bridge, 0, 2.35, -9.0)} scale={0.44} />
        </>
      ),
    },

    // 2.busted (2.40s -> split at 1.25s: Aerial bridge sprint -> Guards block south end!)
    {
      cue: "2.busted",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.bridge, 2.2, 0, 6.4),
        to: on(PLACE.bridge, -1.8, 0, 4.8),
        on: on(PLACE.bridge, 0, 1.0, -2.0),
        onTo: on(PLACE.bridge, 0, 1.0, 0.8),
        height: 4.6,
        fov: 48,
      }),
      zone: "bridge",
      look: "overworld-day",
      note: "High crane sweep over sparkling blue moat water as Felint and Leo sprint across the oak bridge.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.bridge, -0.45, 0, -2.2), on(PLACE.bridge, -0.45, 0, 0.8), p);
        const b = travel(on(PLACE.bridge, 0.45, 0, -2.2), on(PLACE.bridge, 0.45, 0, 0.8), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="wow" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="wow" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.busted",
      cut: 1.25,
      subjects: [actorSub("felint"), actorSub("g1")],
      ...cam.sweep({
        on: on(PLACE.bridge, -0.1, 1.02, 2.5),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -62,
        toYaw: -24,
        pitch: 10,
        fov: 46,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: { stamp: { text: "BUSTED!", color: "#ff3b30", at: 0.1 } },
      note: "Side-front sweep as two castle guards step forward blocking the bridge while Felint & Leo recoil.",
      stage: (t, { p }) => {
        const g = travel(on(PLACE.bridge, -0.35, 0, 3.8), on(PLACE.bridge, -0.35, 0, 2.95), p);
        return (
          <>
            <Felint key="felint" position={on(PLACE.bridge, -0.45, 0, 1.85)} rotationY={-0.25 + ease(p) * 0.25} animation="cower" face="wow" time={t} />
            <PartnerLeo position={on(PLACE.bridge, 0.55, 0, 1.85)} rotationY={0} animation="cower" face="wow" time={t} />
            <Official key="g1" role="mod" position={g.position} rotationY={g.rotationY} animation="walk" animDistance={g.animDistance} face="angry" time={t} />
            <Official role="mod" position={on(PLACE.bridge, 0.65, 0, 3.15)} rotationY={Math.PI} animation="point" face="angry" time={t} />
          </>
        );
      },
    },

    // 2.booths (2.03s) — Front march forward onto sunlit Emerald Plaza booths!
    {
      cue: "2.booths",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.08, -0.2),
        dist: 8.4,
        distTo: 7.0,
        fromYaw: 24,
        toYaw: -20,
        pitch: 13,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "SEPARATE PLAZA BOOTHS", color: "#ffd84d" } },
      note: "Wide 44-degree front sweep across the sunlit plaza as Felint and Leo walk forward onto their booth pads.",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.plaza, -0.82, 0, -0.65), on(PLACE.plaza, -0.82, 0, 0.45), p);
        const b = travel(on(PLACE.plaza, 0.82, 0, -0.65), on(PLACE.plaza, 0.82, 0, 0.45), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="walk" animDistance={a.animDistance} face="worried" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="walk" animDistance={b.animDistance} face="worried" time={t} />
            <EliteLead variant="tycoon" position={on(PLACE.plaza, 0, 0.58, -2.05)} rotationY={0} animation="point" face="smug" time={t} />
            <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={0} />
            <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={0} />
          </>
        );
      },
    },

    // 2.mute (2.47s -> split at 1.25s: Felint tries to wave/talk -> Leo shrugs muted chat!)
    {
      cue: "2.mute",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.82, 1.05, 0.35),
        dist: 4.7,
        distTo: 3.8,
        fromYaw: -30,
        toYaw: 18,
        pitch: 7,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        chat: [{ sender: "Server", text: "[MUTED] Chat is disabled!", color: "#ff6b6b" }],
      },
      note: "Close front sweep on Felint trying to call across while server chat flashes MUTED.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={0.1 + ease(p) * 0.4} animation="wave" face="worried" time={t} />
          <Bubble text="MUTED!" dark position={on(PLACE.plaza, -0.82, 2.32, 0.35)} scale={0.44 * pop(t, 0.12)} />
        </>
      ),
    },
    {
      cue: "2.mute",
      cut: 1.25,
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0.82, 1.05, 0.35),
        dist: 4.7,
        distTo: 3.8,
        fromYaw: 32,
        toYaw: -16,
        pitch: 7,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "ZERO COMMUNICATION", color: "#ff5548" } },
      note: "Reverse close sweep on Leo shrugging helplessly from his separate booth.",
      stage: (t, { p }) => (
        <>
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.1 - ease(p) * 0.38} animation="shrug" face="uneasy" time={t} />
          <Bubble text="???" dark position={on(PLACE.plaza, 0.82, 2.32, 0.35)} scale={0.44} />
        </>
      ),
    },

    // 3.chest (2.33s) — Sweeping showcase of overflowing 100-Emerald Chest & Sterling pointing
    {
      cue: "3.chest",
      subjects: [actorSub("sterling")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.48, -2.05),
        dist: 5.8,
        distTo: 4.6,
        fromYaw: -28,
        toYaw: 24,
        pitch: 10,
        fov: 45,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        counter: { from: 0, to: 100, suffix: " EMERALDS", label: "PRIZE POOL", color: "#4ce87a", dur: 1.1 },
      },
      note: "52-degree sweep around the glittering 100-emerald chest pedestal as Sterling presents the prize.",
      stage: (t, { p }) => (
        <>
          <EliteLead key="sterling" variant="tycoon" nameTag="Sterling" position={on(PLACE.plaza, 0, 0.58, -2.05)} rotationY={-0.2 + ease(p) * 0.4} animation="talk" face="grin" time={t} />
          <EmeraldTrapPedestal position={on(PLACE.plaza, 0, 0, -0.55)} drop={0} t={t} />
          <EmeraldFountain position={on(PLACE.plaza, 0, 0.85, -0.55)} t={t} count={10} spread={0.9} height={1.4} />
        </>
      ),
    },

    // 3.buttons (2.30s) — Opposite sweep showing Felint inspecting Green Button & Red Lever
    {
      cue: "3.buttons",
      subjects: [actorSub("felint")],
      ...cam.sweep({
        on: on(PLACE.plaza, -0.95, 0.98, 0.55),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: 26,
        toYaw: -24,
        pitch: 13,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "GREEN = SHARE · RED = STEAL", color: "#ffd84d" } },
      note: "Crisp sweep across Felint and his glowing Green Button + Red Lever console.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.45 + ease(p) * 0.3} animation="point" face="wow" time={t} />
          <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} greenPress={0.3} redPull={0.2} />
        </>
      ),
    },

    // 3.split (2.87s -> split at 1.40s: Both press GREEN -> Both sprint down bright Village Street!)
    {
      cue: "3.split",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 22,
        pitch: 10,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "BOTH GREEN → 50 EACH!", color: "#4ce87a" } },
      note: "Both Felint and Leo press their glowing emerald GREEN buttons together!",
      stage: (t, { p }) => {
        const gp = ease(clamp01(p * 1.8));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.3 + ease(p) * 0.25} animation="cheer" face="grin" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.3 - ease(p) * 0.25} animation="cheer" face="grin" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} greenPress={gp} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} greenPress={gp} />
            <EmeraldFountain position={on(PLACE.plaza, 0, 0.85, -0.55)} t={t} count={14} spread={1.5} height={1.9} />
          </>
        );
      },
    },
    {
      cue: "3.split",
      cut: 1.4,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.streetOverview({
        from: on(PLACE.shops, -1.6, 0, 9.2),
        to: on(PLACE.shops, 1.4, 0, 8.6),
        on: on(PLACE.shops, 0, 1.0, 0.4),
        onTo: on(PLACE.shops, 0, 1.0, 2.6),
        height: 3.6,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      hud: { banner: { text: "BOTH WALK FREE RICH!", color: "#4ce87a" } },
      note: "Cut to bright Village Street as both friends sprint free side by side celebrating +50 emeralds each!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.shops, -0.42, 0, 0.4), on(PLACE.shops, -0.42, 0, 2.6), p);
        const b = travel(on(PLACE.shops, 0.42, 0, 0.4), on(PLACE.shops, 0.42, 0, 2.6), p);
        return (
          <>
            <Felint key="felint" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="grin" time={t} />
            <PartnerLeo key="leo" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="grin" time={t} />
            <FloatingNumber text="+50" color="#4ce87a" position={on(PLACE.shops, -0.48, 2.35, 2.1)} height={0.5} />
            <FloatingNumber text="+50" color="#4ce87a" position={on(PLACE.shops, 0.48, 2.35, 2.1)} height={0.5} />
          </>
        );
      },
    },

    // 3.steal (1.60s) — Felint pulls RED while loyal Leo presses GREEN!
    {
      cue: "3.steal",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: 26,
        toYaw: -20,
        pitch: 11,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "RED vs GREEN = BETRAYAL!", color: "#ffd84d" } },
      note: "Fast sweep as Felint yanks RED while trusting Leo presses GREEN.",
      stage: (t, { p }) => {
        const k = ease(clamp01(p * 1.6));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.35 + k * 0.25} animation="push" face="smug" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.35 - k * 0.25} animation="wave" face="smile" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={k} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} greenPress={k} />
          </>
        );
      },
    },

    // 3.hundred (1.90s) — Bridge sprint: Felint runs off carrying ALL 100 EMERALDS!
    {
      cue: "3.hundred",
      subjects: [actorSub("felint")],
      ...cam.track({
        from: on(PLACE.bridge, 0, 0, -2.5),
        to: on(PLACE.bridge, 0, 0, 2.8),
        sideDist: 5.8,
        side: 1,
        lead: 1.0,
        height: 1.75,
        fov: 44,
      }),
      zone: "bridge",
      look: "overworld-day",
      hud: {
        counter: { from: 50, to: 100, prefix: "+", suffix: " EMERALDS!", label: "SNITCH TAKES ALL", color: "#ffd84d", dur: 1.0 },
      },
      note: "Tracking shot over the ocean bridge as Felint sprints free surrounded by a giant 100-emerald fountain!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.bridge, 0, 0, -2.5), on(PLACE.bridge, 0, 0, 2.8), p);
        return (
          <>
            <Felint key="felint" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance} face="grin" time={t} />
            <EmeraldFountain position={w.position} t={t} count={16} spread={1.2} height={2.1} />
          </>
        );
      },
    },

    // 3.ten (1.83s) — Iron cage SLAMS down on betrayed Leo!
    {
      cue: "3.ten",
      subjects: [actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0.82, 1.02, 0.35),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: -30,
        toYaw: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { stamp: { text: "10 DAYS CAGED!", color: "#ff3b30", at: 0.15 } },
      note: "Dramatic sweep onto betrayed Leo as heavy iron bars slam down around him with dust puffs!",
      stage: (t, { p }) => {
        const drop = ease(ramp(t, 0.05, Math.max(0.45, wTen + 0.15)));
        return (
          <>
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={-0.25 + ease(p) * 0.45} animation="panic" face="sad" time={t} />
            <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={drop} dustAt={1} />
          </>
        );
      },
    },

    // 3.bothred (2.57s -> split at 1.30s: Both pull red -> Sterling cheers!)
    {
      cue: "3.bothred",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.05, 0.35),
        dist: 8.2,
        distTo: 6.9,
        fromYaw: -24,
        toYaw: 20,
        pitch: 12,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "BOTH PULL RED...", color: "#ff5548" } },
      note: "Wide sweep as both Felint and Leo yank their red levers at once.",
      stage: (t, { p }) => {
        const rp = ease(clamp01(p * 1.8));
        return (
          <>
            <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.35 + rp * 0.25} animation="push" face="angry" time={t} />
            <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.35 - rp * 0.25} animation="push" face="angry" time={t} />
            <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={rp} />
            <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} redPull={rp} />
            <EmeraldTrapPedestal position={on(PLACE.plaza, 0, 0, -0.55)} drop={0} t={t} />
          </>
        );
      },
    },
    {
      cue: "3.bothred",
      cut: 1.3,
      subjects: [actorSub("sterling")],
      ...cam.sweep({
        on: on(PLACE.plaza, 0, 1.52, -2.05),
        dist: 5.2,
        distTo: 4.1,
        fromYaw: 28,
        toYaw: -22,
        pitch: -3,
        fov: 44,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "STERLING KEEPS ALL 100!", color: "#ffd84d" } },
      note: "Low power sweep onto Mayor Sterling cheering as emeralds fill his gold minecart.",
      stage: (t, { p }) => (
        <>
          <EliteLead key="sterling" variant="tycoon" nameTag="Sterling" position={on(PLACE.plaza, 0, 0.58, -2.05)} rotationY={0.25 - ease(p) * 0.45} animation="cheer" face="grin" time={t} />
          <GoldMinecart position={on(PLACE.plaza, -1.2, 0.58, -1.95)} rotationY={0.25} loot={1} />
        </>
      ),
    },

    // 3.five (2.03s) — Aerial crane down onto BOTH iron cages locked for 5 days!
    {
      cue: "3.five",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.crane({
        on: on(PLACE.plaza, 0, 1.02, 0.35),
        dist: 8.2,
        toDist: 6.9,
        yaw: -18,
        fromPitch: 30,
        toPitch: 11,
        fov: 46,
      }),
      zone: "plaza",
      look: "overworld-day",
      hud: { stamp: { text: "5 DAYS EACH!", color: "#ff3b30", at: 0.14 } },
      note: "High crane sweep descending onto both locked iron cages as Felint and Leo turn in dismay.",
      stage: (t, { p }) => (
        <>
          <Felint key="felint" position={on(PLACE.plaza, -0.82, 0, 0.35)} rotationY={-0.1 + ease(p) * 0.45} animation="ache" face="sad" time={t} />
          <PartnerLeo key="leo" position={on(PLACE.plaza, 0.82, 0, 0.35)} rotationY={0.1 - ease(p) * 0.45} animation="ache" face="sad" time={t} />
          <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={1} />
          <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={1} />
        </>
      ),
    },
  ],
});
