import {
  Balance,
  BarChart,
  BreadLoafProp,
  Bubble,
  CitizenLead,
  CompareChestPair,
  DecisionConsole,
  EliteLead,
  EmeraldStack,
  Felint,
  GoldCart,
  HeldEmerald,
  IronCage,
  LeoActor,
  MinecraftFire,
  OpeningChest,
  PLACE,
  PayoffMatrixBoard,
  Puffs,
  SiegeCannon,
  StoneBillboard,
  cam,
  ease,
  fastClock,
  leverSlamPose,
  moveBetween,
  on,
  pop,
  ramp,
  reachGrabPose,
  sadPose,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 1 Scene 2 (14 cues -> 26 razor-sharp Game Theory Logic & Real-World Chaos cuts):
 * Dominant strategy proof (`PayoffMatrixBoard` + `CompareChestPair` + `Balance`) ->
 * Simultaneous 3-2-1 betrayal & Sterling's Gold Cart -> Rival Bakery Price War -> Twin Kingdom Siege Cannons!
 * Cues: 4.wait .. 6.cannons
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Why Red Always Wins",
  shots: [
    // ---- 4.wait (2.37s) -> 2 cuts: Felint walks forward questioning the paradox -> Payoff Matrix reveal! ----
    {
      cue: "4.wait",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.2, 2.4), dist: 7.4, to: 6.0, yaw: 20, pitch: 8, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "WAIT... WHY NOT JUST PRESS GREEN?!", color: "#ffe45e" } },
      subjects: [subActor("f-wait")],
      note: "Pattern interrupt: Felint walks briskly toward camera holding both hands out asking the #1 viewer question!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -0.5, 0, 0.8), on(PLACE.plaza, 0, 0, 2.6), t, 0, 1.05);
        return (
          <>
            <group key="f-wait" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.14} animation={wf.moving ? "walk" : "shrug"} animDistance={wf.animDistance * 1.15} face="wow" time={fastClock(t, 2.1)} />
            </group>
            <Bubble text="WHY NOT GREEN?!" dark position={on(PLACE.plaza, 0, 1.95, 2.6)} scale={0.44 * pop(t, 0.25)} />
          </>
        );
      },
    },
    {
      cue: "4.wait",
      cut: 1.18,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.75, 1.5), dist: 9.8, to: 8.6, yaw: -8, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subProp("matrix-wait", [0, 1.8, 0], [2.5, 2.0, 0.4])],
      note: "Full 2x2 Payoff Matrix slides into view ready to walk through Case 1 & Case 2!",
      stage: (t) => (
        <group key="matrix-wait" position={on(PLACE.plaza, 0, 0.28 * (1 - ease(ramp(t, 0, 0.45))) + Math.sin(t * 5) * 0.06, 1.5)}>
          <PayoffMatrixBoard activeCell={-1} scale={1.04} />
        </group>
      ),
    },

    // ---- 4.ifgreen (2.20s) -> 2 cuts: Case 1 banner + Leo cleanly pressing green (ZERO overlapping text!) ----
    {
      cue: "4.ifgreen",
      ...cam.front({ actor: on(PLACE.plaza, 1.95, 0, -1.55), facing: -0.15, dist: 7.4, to: 6.3, side: 22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "CASE 1: SUPPOSE LEO PRESSES GREEN", color: "#4ce87a" } },
      subjects: [subActor("leo-case1"), subProp("con-case1", [0, 0.7, 0], [1.5, 1.2, 0.8])],
      note: "Crystal-clear Case 1 framing: Leo smiles loyally pressing his glowing Green Button with clean overhead NameTag!",
      stage: (t) => {
        const gp = ease(ramp(t, 0.15, 0.65));
        return (
          <>
            <group key="leo-case1" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={reachGrabPose(gp, false)} face="smile" />
            </group>
            <group key="con-case1" position={on(PLACE.plaza, 1.95, 0 + Math.sin(t * 6) * 0.015, -0.65)}>
              <DecisionConsole greenPressed={gp} />
            </group>
            {gp > 0.6 ? <Puffs position={on(PLACE.plaza, 1.55, 1.4, -0.65)} color="#4ce87a" count={10} size={0.16} /> : null}
          </>
        );
      },
    },

    // ---- 4.jump100 (3.20s!) -> 2 cuts: Side-by-side 50 vs 100 chests -> Payoff Matrix Cell 2 (+100 WIN!) ----
    {
      cue: "4.jump100",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.2), dist: 9.6, to: 8.0, yaw: -20, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "GREEN = 50  VS  RED = ALL 100!", color: "#ffd84d" } },
      impacts: [{ at: 0.45, amp: 0.14, dur: 0.2 }],
      subjects: [subProp("cmp-50-100", [0, 0.75, 0], [3.2, 1.5, 1.2]), subActor("f-upgrade")],
      note: "Cut 1: Side-by-side chests compare +50 (GREEN) against +100 (RED) while Felint points right at the giant 100-emerald jackpot!",
      stage: (t) => (
        <>
          <group key="cmp-50-100" position={on(PLACE.plaza, 0, Math.sin(t * 5) * 0.03, 0.2)}>
            <CompareChestPair leftLabel="GREEN: 50" rightLabel="RED: 100!" leftCount={5} rightCount={12} />
          </group>
          <group key="f-upgrade" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 6)) * 0.1, -1.2)}>
            <Felint showNameTag rotationY={0.2} animation="point" face="grin" time={fastClock(t, 2.2)} />
          </group>
        </>
      ),
    },
    {
      cue: "4.jump100",
      cut: 1.6,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.75, 1.5), dist: 9.8, to: 8.6, yaw: 8, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "RED BEATS GREEN (+100 > +50)!", color: "#ffd84d" } },
      subjects: [subProp("matrix-2", [0, 1.8, 0], [2.5, 2.0, 0.4])],
      note: "Cut 2: Payoff Matrix illuminates bottom-left quadrant (FELINT +100 / LEO 10d CAGE)!",
      stage: (t) => (
        <group key="matrix-2" position={on(PLACE.plaza, 0, 0.28 * (1 - ease(ramp(t, 0, 0.45))) + Math.sin(t * 5) * 0.06, 1.5)}>
          <PayoffMatrixBoard activeCell={2} scale={1.04} />
        </group>
      ),
    },

    // ---- 4.ifred (2.10s) -> Case 2: panicked Leo yanks his RED lever! ----
    {
      cue: "4.ifred",
      ...cam.front({ actor: on(PLACE.plaza, 1.95, 0, -1.3), facing: -0.15, dist: 7.8, to: 6.8, side: -10, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "CASE 2: SUPPOSE LEO PULLS RED!", color: "#ff5548" } },
      subjects: [subActor("leo-case2"), subProp("con-case2", [0, 0.7, 0], [1.5, 1.2, 0.8])],
      note: "Case 2: Panicked Leo yanks his glowing Red Lever down in fear!",
      stage: (t) => {
        const rp = ease(ramp(t, 0.14, 0.68));
        return (
          <>
            <group key="leo-case2" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={leverSlamPose(ramp(t, 0, 0.85))} face="fear" />
            </group>
            <group key="con-case2" position={on(PLACE.plaza, 1.95, Math.abs(Math.sin(t * 14)) * 0.015 * rp, -0.65)}>
              <DecisionConsole redPulled={rp} />
            </group>
          </>
        );
      },
    },

    // ---- 4.sucker (2.33s) -> 2 cuts: Felint slams into 10-DAY SUCKER CAGE -> Payoff Matrix Cell 1! ----
    {
      cue: "4.sucker",
      ...cam.push({ on: on(PLACE.plaza, -1.95, 1.3, -1.4), dist: 6.8, to: 5.6, yaw: 24, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "GREEN = TRAPPED 10 DAYS BROKE!", color: "#ff443a" } },
      impacts: [{ at: 0.3, amp: 0.2, dur: 0.25 }],
      subjects: [subActor("f-sucker")],
      note: "Cut 1: If Felint stays green while Leo pulls red, iron bars trap Felint broke for 10 miserable days!",
      stage: (t) => (
        <>
          <group key="f-sucker" position={on(PLACE.plaza, -1.95, 0, -1.6)}>
            <Felint showNameTag rotationY={0.12} pose={sadPose(t)} face="sad" />
          </group>
          <IronCage position={on(PLACE.plaza, -1.95, 0, -1.6)} drop={ease(ramp(t, 0.04, 0.36))} width={2.35} />
          <Bubble text="10 DAYS?!" dark position={on(PLACE.plaza, -1.95, 2.85, -1.6)} scale={0.44 * pop(t, 0.35)} />
        </>
      ),
    },
    {
      cue: "4.sucker",
      cut: 1.18,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.75, 1.5), dist: 9.8, to: 8.6, yaw: -8, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subProp("matrix-1", [0, 1.8, 0], [2.5, 2.0, 0.4])],
      note: "Cut 2: Payoff Matrix highlights top-right quadrant (FELINT 10d / LEO +100)!",
      stage: (t) => (
        <group key="matrix-1" position={on(PLACE.plaza, 0, 0.28 * (1 - ease(ramp(t, 0, 0.45))) + Math.sin(t * 5) * 0.06, 1.5)}>
          <PayoffMatrixBoard activeCell={1} scale={1.04} />
        </group>
      ),
    },

    // ---- 4.save5 (1.93s) -> BarChart slashing cage time in half (10 DAYS -> 5 DAYS!) ----
    {
      cue: "4.save5",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.45, 0.6), dist: 12.6, to: 11.0, yaw: 10, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "PULL RED = CUTS JAIL TIME IN HALF!", color: "#ffbe3b" } },
      subjects: [subProp("bar-10-5", [0, 1.2, 0], [2.4, 2.5, 1.0]), subActor("f-save5")],
      note: "3D BarChart drops from 10 DAYS (GREEN) down to 5 DAYS (RED) as Felint strides up pointing!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.8, 0, 0.3), on(PLACE.plaza, -1.35, 0, 1.05), t, 0, 0.85);
        return (
          <>
            <group key="bar-10-5" position={on(PLACE.plaza, 0.75, Math.abs(Math.sin(t * 5)) * 0.04, 0.2)}>
              <BarChart values={[2.8, 1.4]} labels={["10 DAYS", "5 DAYS"]} colors={["#ff3630", "#ffbe3b"]} grow={ease(ramp(t, 0, 0.58))} />
            </group>
            <group key="f-save5" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.48} animation={wf.moving ? "walk" : "point"} animDistance={wf.animDistance * 1.15} face="wow" time={fastClock(t, 2.1)} />
            </group>
          </>
        );
      },
    },

    // ---- 4.always (2.23s) -> 2 cuts: Giant Balance Scale tips hard to RED -> dominant strategy reveal! ----
    {
      cue: "4.always",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.45, 0.4), dist: 10.2, to: 8.6, yaw: -18, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "RED BEATS GREEN EVERY TIME!!", color: "#ff443a" } },
      impacts: [{ at: 0.52, amp: 0.16, dur: 0.22 }],
      subjects: [subProp("bal-red", [0, 1.1, 0], [2.8, 2.2, 1.0])],
      note: "Giant 3D golden Balance scale slams heavily down onto the RED lever side!",
      stage: (t) => (
        <group key="bal-red" position={on(PLACE.plaza, 0, Math.sin(t * 4) * 0.03, 0.4)}>
          <Balance tilt={ease(ramp(t, 0.05, 0.78)) * 0.92} right={<EmeraldStack count={5} scale={0.75} />} />
        </group>
      ),
    },

    // ---- 5.leo (2.47s) -> 2 cuts: Cross-plaza whip onto smart Leo thinking -> same red lever logic! ----
    {
      cue: "5.leo",
      ...cam.front({ actor: on(PLACE.plaza, 1.95, 0, -1.55), facing: -0.2, dist: 5.8, to: 4.8, side: 22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "LEO RUNS THE EXACT SAME MATH!", color: "#ffe45e" } },
      subjects: [subActor("leo-math")],
      note: "Cut 1: Across the plaza, smart Leo narrows his eyes calculating the exact same dominant strategy!",
      stage: (t) => (
        <>
          <group key="leo-math" position={on(PLACE.plaza, 1.95, 0 + Math.abs(Math.sin(t * 5)) * 0.06, -1.55)}>
            <LeoActor rotationY={-0.2} animation="lookAround" face="uneasy" time={fastClock(t, 2.2)} />
          </group>
          <Bubble text="RED WINS!" dark position={on(PLACE.plaza, 1.95, 2.65, -1.55)} scale={0.44 * pop(t, 0.2)} />
        </>
      ),
    },
    {
      cue: "5.leo",
      cut: 1.24,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -1.2), dist: 14.0, to: 12.6, yaw: -14, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("both-hover-f"), subActor("both-hover-l")],
      note: "Cut 2: Symmetry shot — BOTH best friends raise their hands hovering dead-center over their RED levers!",
      stage: (t) => (
        <>
          <group key="both-hover-f" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
            <Felint showNameTag rotationY={0} pose={leverSlamPose(0.18 + Math.sin(t * 7) * 0.05)} face="brave" />
          </group>
          <group key="both-hover-l" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
            <LeoActor rotationY={0} pose={leverSlamPose(0.18 + Math.sin(t * 7) * 0.05)} face="brave" />
          </group>
          <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} />
          <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} />
        </>
      ),
    },

    // ---- 5.slam (2.53s) -> 2 cuts: 3-2-1 SLAM RED TOGETHER + DOUBLE CAGE CRASH! ----
    {
      cue: "5.slam",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -1.1), dist: 14.0, to: 12.6, yaw: 18, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "3... 2... 1... BOTH SLAM RED!!", color: "#ff443a" } },
      impacts: [{ at: 0.75, amp: 0.26, dur: 0.32 }],
      subjects: [subActor("slam2-f"), subActor("slam2-l")],
      note: "BOOM!! Both best friends slam their red levers simultaneously triggering crimson sparks and falling iron cages!",
      stage: (t) => {
        const p = ease(ramp(t, 0.25, 0.85));
        const drop = ease(ramp(t, 0.72, 1.18));
        return (
          <>
            <group key="slam2-f" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={leverSlamPose(p)} face="angry" />
            </group>
            <group key="slam2-l" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={leverSlamPose(p)} face="angry" />
            </group>
            <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} redPulled={p} />
            <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} redPulled={p} />
            {drop > 0.02 ? (
              <>
                <IronCage position={on(PLACE.plaza, -1.95, 0, -1.6)} drop={drop} width={2.35} />
                <IronCage position={on(PLACE.plaza, 1.95, 0, -1.6)} drop={drop} width={2.35} />
              </>
            ) : null}
          </>
        );
      },
    },

    // ---- 5.chute (2.07s) -> 100 emeralds drop right into Mayor Sterling's rolling Gold Cart! ----
    {
      cue: "5.chute",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.05, 0.9), dist: 11.8, to: 10.4, yaw: -12, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "STERLING TAKES ALL 100 EMERALDS!", color: "#ffd84d" } },
      subjects: [subProp("gold-cart", [0, 0.6, 0], [1.6, 1.2, 1.1]), subActor("sterling-cart")],
      note: "All 100 glowing emeralds tumble straight into Sterling's rolling Gold Minecart as Sterling marches alongside laughing!",
      stage: (t) => {
        const roll = moveBetween(on(PLACE.plaza, -1.4, 0, 0.9), on(PLACE.plaza, 0.5, 0, 0.9), t, 0, 1.7);
        const ws = moveBetween(on(PLACE.plaza, 1.35, 0, 0.35), on(PLACE.plaza, 1.85, 0, 1.15), t, 0, 1.4);
        return (
          <>
            <group key="gold-cart" position={roll.position}>
              <GoldCart emeralds scale={1.15} />
            </group>
            <group key="sterling-cart" position={ws.position}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={ws.moving ? ws.rotationY : -0.6} animation={ws.moving ? "walk" : "laugh"} animDistance={ws.animDistance * 1.15} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <Puffs position={roll.position} color="#1fe066" count={12} size={0.18} />
          </>
        );
      },
    },

    // ---- 5.name (2.07s) -> iconic Title Card shot with 2x2 Matrix + caged friends! ----
    {
      cue: "5.name",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.7, 1.5), dist: 9.8, to: 8.6, yaw: 8, pitch: 7, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "GAME THEORY: PRISONER'S DILEMMA", color: "#ffd84d" } },
      subjects: [subProp("matrix-name", [0, 1.8, 0], [2.5, 2.0, 0.4])],
      note: "Bold signature reveal of the full 2x2 Prisoner's Dilemma Payoff Matrix!",
      stage: (t) => (
        <group key="matrix-name" position={on(PLACE.plaza, 0, 0.28 * (1 - ease(ramp(t, 0, 0.45))) + Math.sin(t * 5) * 0.06, 1.5)}>
          <PayoffMatrixBoard activeCell={3} scale={1.06} />
        </group>
      ),
    },

    // ---- 5.meaning (2.13s) -> wide tragic zoom-out on both friends slumped inside twin cages ----
    {
      cue: "5.meaning",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -1.4), dist: 13.8, to: 15.2, yaw: -16, pitch: 12, fov: 50 }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "SOLO GREED = EVERYONE LOSES!", color: "#ff5548" } },
      subjects: [subActor("mean-f"), subActor("mean-l")],
      note: "Emotional pullback: Felint and Leo sit slumped behind iron bars proving chasing your best move alone leaves everyone worse off!",
      stage: (t) => (
        <>
          <group key="mean-f" position={on(PLACE.plaza, -1.95, Math.abs(Math.sin(t * 3)) * 0.03, -1.6)}>
            <Felint showNameTag rotationY={0.15} pose={sadPose(t)} face="sad" />
          </group>
          <group key="mean-l" position={on(PLACE.plaza, 1.95, Math.abs(Math.sin(t * 3 + 1)) * 0.03, -1.6)}>
            <LeoActor rotationY={-0.15} pose={sadPose(t + 0.5)} face="sad" />
          </group>
          <IronCage position={on(PLACE.plaza, -1.95, 0, -1.6)} drop={1} width={2.35} />
          <IronCage position={on(PLACE.plaza, 1.95, 0, -1.6)} drop={1} width={2.35} />
        </>
      ),
    },

    // ---- 6.bread (3.07s!) -> 2 vibrant cuts inside Rival Bakery Street! (Price War -> 0 Profit!) ----
    {
      cue: "6.bread",
      ...cam.push({ on: on(PLACE.market, 0, 1.3, -1.0), dist: 11.4, to: 9.8, yaw: -14, pitch: 10, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "REAL WORLD #1: BAKERY PRICE WAR!", color: "#ffbe3b" } },
      subjects: [subActor("baker-l"), subActor("baker-r")],
      note: "Cut 1: Rival Blue & Red Minecraft Bakers storm forward across the cobblestone market slashing bread prices!",
      stage: (t) => {
        const wl = moveBetween(on(PLACE.market, -2.0, 0, -1.6), on(PLACE.market, -1.35, 0, -0.8), t, 0, 0.85);
        const wr = moveBetween(on(PLACE.market, 2.0, 0, -1.6), on(PLACE.market, 1.35, 0, -0.8), t, 0, 0.85);
        return (
          <>
            <group key="baker-l" position={wl.position}>
              <CitizenLead variant="maya" rotationY={wl.moving ? wl.rotationY : 1.1} animation={wl.moving ? "run" : "point"} animDistance={wl.animDistance * 1.15} face="angry" time={fastClock(t, 2.3)} />
            </group>
            <group key="baker-r" position={wr.position}>
              <CitizenLead variant="sam" rotationY={wr.moving ? wr.rotationY : -1.1} animation={wr.moving ? "run" : "point"} animDistance={wr.animDistance * 1.15} face="angry" time={fastClock(t, 2.3, 0.4)} />
            </group>
            <BreadLoafProp position={on(PLACE.market, -2.1, 1.05, -1.5)} scale={1.3} />
            <BreadLoafProp position={on(PLACE.market, 2.1, 1.05, -1.5)} scale={1.3} />
            <Bubble text="2 EMERALDS!" dark position={on(PLACE.market, -1.35, 2.5, -0.8)} scale={0.42 * pop(t, 0.08)} />
            <Bubble text="1 EMERALD!" dark position={on(PLACE.market, 1.35, 2.5, -0.8)} scale={0.42 * pop(t, 0.42)} />
          </>
        );
      },
    },
    {
      cue: "6.bread",
      cut: 1.54,
      ...cam.push({ on: on(PLACE.market, 0, 1.4, -0.4), dist: 10.4, to: 9.0, yaw: 18, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "BOTH PROFITS DROP TO ZERO!", color: "#ff443a" } },
      subjects: [subProp("profit-bar", [0, 1.2, 0], [2.4, 2.4, 1.0])],
      note: "Cut 2: Profit bars crash to 0 while both bakers slump defeated behind stacks of bread!",
      stage: (t) => (
        <>
          <group key="profit-bar" position={on(PLACE.market, 0, Math.sin(t * 5) * 0.03, -0.6)}>
            <BarChart values={[2.4, 1.2, 0.22]} labels={["$10", "$5", "$0!"]} colors={["#4ce87a", "#ffbe3b", "#ff3630"]} grow={ease(ramp(t, 0, 0.58))} />
          </group>
          <CitizenLead variant="maya" position={on(PLACE.market, -2.0, 0, 0.6)} rotationY={0.4} pose={sadPose(t)} face="sad" />
          <CitizenLead variant="sam" position={on(PLACE.market, 2.0, 0, 0.6)} rotationY={-0.4} pose={sadPose(t + 0.5)} face="sad" />
        </>
      ),
    },

    // ---- 6.cannons (2.73s!) -> 2 epic Twin Kingdom Gorge Siege Cannon cuts! ----
    {
      cue: "6.cannons",
      ...cam.crane({ on: on(PLACE.gorge, 0, 1.6, -0.5), dist: 16.5, toDist: 14.8, yaw: -14, fromPitch: 22, toPitch: 12, fov: 54 }),
      zone: "gorge",
      look: "overworld-sunset",
      hud: { banner: { text: "REAL WORLD #2: ARMS RACE!", color: "#ff5548" } },
      impacts: [{ at: 0.45, amp: 0.16, dur: 0.24 }],
      subjects: [subProp("can-blue", [0, 0.8, 0], [1.6, 1.3, 1.6]), subProp("can-red", [0, 0.8, 0], [1.6, 1.3, 1.6])],
      note: "Cut 1: Sweeping sunset crane over the river gorge as Blue & Red Kingdoms roll giant Siege Cannons forward!",
      stage: (t) => {
        const push = ease(ramp(t, 0, 1.15)) * 1.1;
        return (
          <>
            <group key="can-blue" position={on(PLACE.gorge, -2.2 + push * 0.55, 0, -0.5)}>
              <SiegeCannon rotationY={Math.PI / 2} teamColor="#2b78e4" scale={0.85} />
            </group>
            <group key="can-red" position={on(PLACE.gorge, 2.2 - push * 0.55, 0, -0.5)}>
              <SiegeCannon rotationY={-Math.PI / 2} teamColor="#d94545" scale={0.85} />
            </group>
            <CitizenLead variant="builder" position={on(PLACE.gorge, -5.8, 0.45, 1.2)} rotationY={Math.PI / 2} animation="panic" face="angry" time={fastClock(t, 2.2)} />
            <CitizenLead variant="builder" position={on(PLACE.gorge, 5.8, 0.45, 1.2)} rotationY={-Math.PI / 2} animation="panic" face="angry" time={fastClock(t, 2.2, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "6.cannons",
      cut: 1.36,
      ...cam.push({ on: on(PLACE.gorge, 0, 1.4, -0.4), dist: 16.0, to: 14.4, yaw: 10, pitch: 10, fov: 52, ease: "outExpo" }),
      zone: "gorge",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH WASTE EVERY EMERALD!", color: "#ff443a" } },
      subjects: [subProp("can-blue2", [0, 0.8, 0], [1.6, 1.3, 1.6]), subProp("can-red2", [0, 0.8, 0], [1.6, 1.3, 1.6])],
      note: "Cut 2: Stacked twin cannons smoke across the gorge wasting every emerald in mutual fear!",
      stage: (t) => (
        <>
          <group key="can-blue2" position={on(PLACE.gorge, -1.75 + Math.sin(t * 10) * 0.14, 0, -0.5)}>
            <SiegeCannon rotationY={Math.PI / 2} teamColor="#2b78e4" scale={0.85} />
          </group>
          <group key="can-red2" position={on(PLACE.gorge, 1.75 - Math.sin(t * 10) * 0.14, 0, -0.5)}>
            <SiegeCannon rotationY={-Math.PI / 2} teamColor="#d94545" scale={0.85} />
          </group>
          <MinecraftFire position={on(PLACE.gorge, -2.0, 1.4, -0.5)} scale={0.75} t={t} />
          <MinecraftFire position={on(PLACE.gorge, 2.0, 1.4, -0.5)} scale={0.75} t={t + 0.3} />
          <Puffs position={on(PLACE.gorge, 0, 1.8, -0.5)} color="#ff9f43" count={12} size={0.24} />
        </>
      ),
    },
  ],
});
