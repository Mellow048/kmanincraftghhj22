import {
  Balance,
  BarChart,
  ChoiceDesk,
  EliteLead,
  EmeraldStack,
  Felint,
  GoldLootCart,
  IronCage,
  PLACE,
  PartnerLeo,
  PayoffMatrixBoard,
  Puffs,
  cam,
  ease,
  fastClock,
  moveBetween,
  on,
  ramp,
  slamButtonPose,
  storyScene,
  subActor,
  subProp,
  timing,
  trappedPose,
} from "./kit";

/**
 * Remaster 1 Scene 2 (12 cues -> 22 FAST Dominant-Strategy Proof & Betrayal Climax cuts!):
 * Every shot varies angle/scale, keeps every subject safely inside 9:16, and drives lively locomotion!
 * Cues: 4.wait .. 5.meaning
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Why Red Always Wins",
  shots: [
    // ---- 4.wait (2.37s) -> 2 cuts: Confused Felint paces forward -> Payoff Matrix BOTH GREEN highlight! ----
    {
      cue: "4.wait",
      ...cam.front({ actor: on(PLACE.plaza, -1.62, 0, 0.35), facing: 0.2, dist: 5.0, to: 4.1, side: -30, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "WHY NOT JUST PRESS GREEN?", color: "#ffe45e" } },
      subjects: [subActor("f-wait")],
      note: "Cut 1: Felint steps forward scratching his head — why not just cooperate?!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.62, 0, -0.15), on(PLACE.plaza, -1.62, 0, 0.45), t, 0, 0.85);
        return (
          <group key="f-wait" position={w.position}>
            <Felint rotationY={0.2} animation={w.moving ? "walk" : "shrug"} animDistance={w.animDistance} face="wow" time={fastClock(t, 2.0)} />
          </group>
        );
      },
    },
    {
      cue: "4.wait",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.plaza, 0, 2.2, 3.6), dist: 9.8, to: 8.8, yaw: 14, pitch: 5, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subProp("matrix-wait", [0, 2.1, 0], [3.1, 1.9, 0.4])],
      note: "Cut 2: Payoff Matrix highlights BOTH GREEN (+50 EACH) — looks so simple, right?!",
      stage: (t) => (
        <group key="matrix-wait" position={on(PLACE.plaza, 0, -0.35 + ease(ramp(t, 0, 0.5)) * 0.35, 3.6)}>
          <PayoffMatrixBoard position={[0, 0, 0]} highlight="bothGreen" scale={0.85} />
        </group>
      ),
    },

    // ---- 4.ifgreen (2.20s) -> 2 cuts: Loyal Teal Leo pressing GREEN -> Felint eyeing his red lever! ----
    {
      cue: "4.ifgreen",
      ...cam.push({ on: on(PLACE.plaza, 1.62, 1.2, 0.65), dist: 5.4, to: 4.5, yaw: -28, pitch: 14, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "CASE 1: SUPPOSE LEO PRESSES GREEN", color: "#4ce87a" } },
      subjects: [subActor("l-case1")],
      note: "Cut 1: Case 1 — loyal Teal Leo presses the glowing green button trusting his best friend!",
      stage: (t) => (
        <>
          <group key="l-case1" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.15} pose={slamButtonPose(ramp(t, 0, 0.95))} face="grin" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} greenPressed={t > 0.45} />
          <Puffs position={on(PLACE.plaza, 1.62, 1.2, 1.15)} color="#4ce87a" count={10} size={0.16} />
        </>
      ),
    },
    {
      cue: "4.ifgreen",
      cut: 1.15,
      ...cam.front({ actor: on(PLACE.plaza, -1.62, 0, 0.35), facing: 0.25, dist: 4.8, to: 4.0, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("f-tempt1")],
      note: "Cut 2: Felint steps closer eyeing that tempting red lever!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.62, 0, -0.1), on(PLACE.plaza, -1.62, 0, 0.42), t, 0, 0.85);
        return (
          <group key="f-tempt1" position={w.position}>
            <Felint rotationY={0.25} animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="wow" time={fastClock(t, 2.1)} />
          </group>
        );
      },
    },

    // ---- 4.jump100 (3.20s!) -> 2 punchy cuts: Payoff Matrix FELINT RED (+100!) -> 3D BarChart 50 -> 100! ----
    {
      cue: "4.jump100",
      ...cam.push({ on: on(PLACE.plaza, 0, 2.2, 3.6), dist: 9.8, to: 8.8, yaw: -14, pitch: 5, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "RED BEATS GREEN (+100 > +50)!", color: "#ff9f43" } },
      subjects: [subProp("matrix-100", [0, 2.1, 0], [3.1, 1.9, 0.4])],
      note: "Cut 1: Payoff Matrix flashes bright gold on FELINT RED = +100 EMERALDS!",
      stage: (t) => (
        <group key="matrix-100" position={on(PLACE.plaza, 0, -0.35 + ease(ramp(t, 0, 0.5)) * 0.35, 3.6)}>
          <PayoffMatrixBoard position={[0, 0, 0]} highlight="felintSteals" scale={0.85} />
        </group>
      ),
    },
    {
      cue: "4.jump100",
      cut: 1.6,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 3.2), dist: 10.6, to: 9.4, yaw: 20, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subActor("f-jump100"), subProp("bar-50-100", [0, 1.2, 0], [2.2, 2.4, 0.9])],
      note: "Cut 2: 3D Emerald Bar Chart rockets from 50 to 100 as Felint marches up cheering!",
      stage: (t) => {
        const g = ease(ramp(t, 0.1, 1.1));
        const w = moveBetween(on(PLACE.plaza, -1.65, 0, 2.7), on(PLACE.plaza, -1.25, 0, 3.4), t, 0, 0.9);
        return (
          <>
            <group key="f-jump100" position={w.position}>
              <Felint rotationY={w.moving ? w.rotationY : 0.3} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.3)} />
            </group>
            <group key="bar-50-100" position={on(PLACE.plaza, 0.85, 0, 3.2)}>
              <BarChart
                position={[0, 0, 0]}
                values={[1.2, 2.6]}
                grow={[1, g]}
                labels={["50", "100!"]}
                colors={["#2ee86c", "#ff5548"]}
              />
            </group>
          </>
        );
      },
    },

    // ---- 4.ifred (2.10s) -> 2 cuts: Panicked Teal Leo pulls RED lever -> Payoff Matrix LEO RED lit! ----
    {
      cue: "4.ifred",
      ...cam.push({ on: on(PLACE.plaza, 1.62, 1.2, 0.65), dist: 5.4, to: 4.5, yaw: 28, pitch: 14, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "CASE 2: SUPPOSE LEO PULLS RED!", color: "#ff443a" } },
      subjects: [subActor("l-case2")],
      note: "Cut 1: Case 2 — panicked Teal Leo pulls his glowing red betray lever!",
      stage: (t) => (
        <>
          <group key="l-case2" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.15} pose={slamButtonPose(ramp(t, 0, 0.9))} face="angry" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} redPulled={t > 0.4} />
          <Puffs position={on(PLACE.plaza, 1.62, 1.2, 1.15)} color="#ff443a" count={10} size={0.16} />
        </>
      ),
    },
    {
      cue: "4.ifred",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.plaza, 0, 2.2, 3.6), dist: 9.8, to: 8.8, yaw: -16, pitch: 5, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subProp("matrix-case2", [0, 2.1, 0], [3.1, 1.9, 0.4])],
      note: "Cut 2: Payoff Matrix highlights bottom-left — if Felint stays green, he's trapped 10 days!",
      stage: (t) => (
        <group key="matrix-case2" position={on(PLACE.plaza, 0, -0.35 + ease(ramp(t, 0, 0.5)) * 0.35, 3.6)}>
          <PayoffMatrixBoard position={[0, 0, 0]} highlight="leoSteals" scale={0.85} />
        </group>
      ),
    },

    // ---- 4.sucker (2.33s) -> 2 cuts: Iron cage slams on Felint -> sad close-up behind bars! ----
    {
      cue: "4.sucker",
      ...cam.push({ on: on(PLACE.plaza, -1.62, 1.3, 0.25), dist: 6.2, to: 5.0, yaw: 28, pitch: 9, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "GREEN = TRAPPED 10 DAYS BROKE!", color: "#ff443a" } },
      impacts: [{ at: 0.3, amp: 0.22, dur: 0.24 }],
      subjects: [subActor("f-sucker")],
      note: "Cut 1: Iron cage drops hard trapping Felint broke for 10 miserable days!",
      stage: (t) => (
        <>
          <group key="f-sucker" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.18} pose={trappedPose(t)} face="fear" />
          </group>
          <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={ease(ramp(t, 0, 0.35))} />
        </>
      ),
    },
    {
      cue: "4.sucker",
      cut: 1.15,
      ...cam.front({ actor: on(PLACE.plaza, -1.62, 0, 0.25), facing: 0.18, dist: 4.8, to: 3.9, side: -32, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("f-sucker2")],
      note: "Cut 2: Close reaction of broke, trapped Felint staring helplessly out through the bars!",
      stage: (t) => (
        <>
          <group key="f-sucker2" position={on(PLACE.plaza, -1.62, Math.abs(Math.sin(t * 4)) * 0.03, 0.25)}>
            <Felint rotationY={0.18} animation="cower" face="sad" time={fastClock(t, 1.8)} />
          </group>
          <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={1} />
        </>
      ),
    },

    // ---- 4.save5 (1.93s) -> 3D BarChart cuts sentence in half: 10 DAYS -> 5 DAYS! ----
    {
      cue: "4.save5",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 3.2), dist: 10.6, to: 9.2, yaw: -22, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "PULL RED = CUTS JAIL IN HALF!", color: "#ffe45e" } },
      subjects: [subActor("f-save5"), subProp("bars-5", [0, 1.2, 0], [2.2, 2.4, 0.9])],
      note: "Visual proof: 3D BarChart compares 10 DAYS (tall red) vs 5 DAYS (half-height gold)!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.65, 0, 2.6), on(PLACE.plaza, -1.2, 0, 3.35), t, 0, 0.95);
        return (
          <>
            <group key="f-save5" position={w.position}>
              <Felint rotationY={w.moving ? w.rotationY : 0.35} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.2)} />
            </group>
            <group key="bars-5" position={on(PLACE.plaza, 0.85, 0, 3.2)}>
              <BarChart
                position={[0, 0, 0]}
                values={[2.4, 1.2]}
                grow={[1, ease(ramp(t, 0.1, 1.1))]}
                labels={["10D", "5D!"]}
                colors={["#ff443a", "#ffd84d"]}
              />
            </group>
          </>
        );
      },
    },

    // ---- 4.always (2.23s) -> 2 cuts: Tipping Balance slams heavily toward RED -> Felint nods convinced! ----
    {
      cue: "4.always",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.15, 3.2), dist: 6.8, to: 5.6, yaw: 24, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "RED BEATS GREEN EVERY TIME!!", color: "#ff443a" } },
      subjects: [subProp("bal-red", [0, 1.0, 0], [2.0, 1.8, 0.9])],
      note: "Cut 1: 3D Wooden Balance Scale tips hard toward RED — dominant strategy locked in!",
      stage: (t) => (
        <group key="bal-red" position={on(PLACE.plaza, 0, 0, 3.2)}>
          <Balance
            position={[0, 0, 0]}
            tilt={-0.42 * ease(ramp(t, 0, 0.9))}
            left={<EmeraldStack position={[0, 0, 0]} scale={0.95} />}
            right={<EmeraldStack position={[0, 0, 0]} scale={0.5} />}
          />
        </group>
      ),
    },
    {
      cue: "4.always",
      cut: 1.15,
      ...cam.front({ actor: on(PLACE.plaza, -1.62, 0, 0.35), facing: 0.22, dist: 4.8, to: 4.0, side: -30, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subActor("f-convinced")],
      note: "Cut 2: Felint's mind is made up — mathematically he MUST pull red!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.62, 0, -0.05), on(PLACE.plaza, -1.62, 0, 0.42), t, 0, 0.85);
        return (
          <group key="f-convinced" position={w.position}>
            <Felint rotationY={0.22} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 5.leo (2.47s) -> 2 cuts: Whip across plaza to smart Teal Leo -> Leo stepping to his red lever! ----
    {
      cue: "5.leo",
      ...cam.front({ actor: on(PLACE.plaza, 1.62, 0, 0.35), facing: -0.22, dist: 5.0, to: 4.1, side: 32, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "LEO RUNS THE EXACT SAME MATH!", color: "#38b6ff" } },
      subjects: [subActor("l-math")],
      note: "Cut 1: Across the plaza, smart Teal Leo paces thoughtfully running the identical proof!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 1.62, 0, -0.05), on(PLACE.plaza, 1.62, 0, 0.42), t, 0, 0.95);
        return (
          <group key="l-math" position={w.position}>
            <PartnerLeo rotationY={-0.22} animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },
    {
      cue: "5.leo",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.plaza, 1.62, 1.0, 0.85), dist: 6.4, to: 5.4, yaw: -26, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("l-math2"), subProp("l-desk-m", [0, 0.55, 0], [1.6, 1.1, 0.8])],
      note: "Cut 2: Tight push onto Teal Leo aiming straight for his glowing red lever!",
      stage: (t) => (
        <>
          <group key="l-math2" position={on(PLACE.plaza, 1.62, Math.abs(Math.sin(t * 6)) * 0.04, 0.25)}>
            <PartnerLeo rotationY={-0.12} animation="point" face="angry" time={fastClock(t, 2.2)} />
          </group>
          <group key="l-desk-m" position={on(PLACE.plaza, 1.62, 0, 1.15)}>
            <ChoiceDesk position={[0, 0, 0]} />
          </group>
        </>
      ),
    },

    // ---- 5.slam (2.53s) -> 2 CLIMAX CUTS: Dolly-zoom double RED slam -> twin iron cages crash down! ----
    {
      cue: "5.slam",
      ...cam.dollyZoom({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.6, to: 10.0, yaw: -16, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "3... 2... 1... BOTH SLAM RED!!", color: "#ff443a" } },
      impacts: [{ at: 0.85, amp: 0.26, dur: 0.3 }],
      subjects: [subActor("f-slam-c"), subActor("l-slam-c")],
      note: "Cut 1: Dolly-zoom climax! Both Terracotta Felint & Teal Leo slam their red levers together!",
      stage: (t) => (
        <>
          <group key="f-slam-c" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={slamButtonPose(ramp(t, 0.1, 1.05))} face="angry" />
          </group>
          <group key="l-slam-c" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.14} pose={slamButtonPose(ramp(t, 0.1, 1.05))} face="angry" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} redPulled={t > 0.6} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} redPulled={t > 0.6} />
          <Puffs position={on(PLACE.plaza, -1.62, 1.2, 1.15)} color="#ff3b30" count={12} size={0.2} />
          <Puffs position={on(PLACE.plaza, 1.62, 1.2, 1.15)} color="#ff3b30" count={12} size={0.2} />
        </>
      ),
    },
    {
      cue: "5.slam",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 0.3), dist: 11.8, to: 10.4, yaw: 22, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      impacts: [{ at: 0.2, amp: 0.24, dur: 0.28 }],
      subjects: [subActor("f-slam-cage"), subActor("l-slam-cage")],
      note: "Cut 2: Twin iron cages slam down simultaneously trapping BOTH best friends!",
      stage: (t) => (
        <>
          <group key="f-slam-cage" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={trappedPose(t)} face="fear" />
          </group>
          <group key="l-slam-cage" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.14} pose={trappedPose(t + 0.4)} face="fear" />
          </group>
          <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={ease(ramp(t, 0, 0.32))} />
          <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={ease(ramp(t, 0, 0.32))} />
        </>
      ),
    },

    // ---- 5.chute (2.07s) -> 2 cuts: 100 Emeralds drop into Sterling's Gold Cart -> Sterling walks it off (facing travel!) ----
    {
      cue: "5.chute",
      ...cam.push({ on: on(PLACE.plaza, 0.2, 1.15, 2.4), dist: 9.8, to: 8.6, yaw: -20, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "STERLING TAKES ALL 100 EMERALDS!", color: "#ffd84d" } },
      subjects: [subActor("sterling-cart"), subProp("gold-cart", [0, 0.65, 0], [1.5, 1.3, 1.1])],
      note: "Cut 1: Sparkling emerald loot showers straight into Mayor Sterling's gleaming Gold Cart!",
      stage: (t) => (
        <>
          <group key="gold-cart" position={on(PLACE.plaza, -0.65, 0, 2.4)}>
            <GoldLootCart position={[0, 0, 0]} filled={ease(ramp(t, 0.1, 0.9))} />
          </group>
          <EmeraldStack position={on(PLACE.plaza, -0.65, 2.2 - ease(ramp(t, 0, 0.85)) * 1.1, 2.4)} scale={0.9} spin={t * 3.5} />
          <group key="sterling-cart" position={on(PLACE.plaza, 0.95, Math.abs(Math.sin(t * 7)) * 0.1, 2.4)}>
            <EliteLead variant="pres" nameTag="Sterling" rotationY={-0.35} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
          </group>
        </>
      ),
    },
    {
      cue: "5.chute",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.plaza, 0.3, 1.15, 2.5), dist: 9.6, to: 8.4, yaw: 20, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("sterling-roll"), subProp("gold-cart2", [0, 0.65, 0], [1.5, 1.3, 1.1])],
      note: "Cut 2: Smug Sterling walks forward pulling his packed emerald cart right past the cages!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 0.3, 0, 2.1), on(PLACE.plaza, 1.1, 0, 3.1), t, 0, 0.95);
        return (
          <>
            <group key="gold-cart2" position={on(PLACE.plaza, w.position[0] - 1.1, 0, w.position[2] - 0.3)}>
              <GoldLootCart position={[0, 0, 0]} filled={1} />
            </group>
            <group key="sterling-roll" position={w.position}>
              <EliteLead variant="pres" nameTag="Sterling" rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="grin" time={fastClock(t, 2.2)} />
            </group>
          </>
        );
      },
    },

    // ---- 5.name (2.07s) -> Dramatic Matrix hero card naming "THE PRISONER'S DILEMMA"! ----
    {
      cue: "5.name",
      ...cam.push({ on: on(PLACE.plaza, 0, 2.2, 3.6), dist: 9.8, to: 8.6, yaw: 12, pitch: 5, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "GAME THEORY: PRISONER'S DILEMMA", color: "#ffd84d" } },
      subjects: [subProp("matrix-name", [0, 2.1, 0], [3.1, 1.9, 0.4])],
      note: "Iconic textbook moment: the full 4-quadrant Prisoner's Dilemma Matrix fills the frame!",
      stage: (t) => (
        <group key="matrix-name" position={on(PLACE.plaza, 0, -0.35 + ease(ramp(t, 0, 0.5)) * 0.35, 3.6)}>
          <PayoffMatrixBoard position={[0, 0, 0]} highlight="bothRed" scale={0.85} />
          <Puffs position={[0, 2.1, 0.3]} color="#ffd84d" count={10} size={0.16} />
        </group>
      ),
    },

    // ---- 5.meaning (2.13s) -> 2 cuts: Wide lonely court crane -> tight sad look between caged friends! ----
    {
      cue: "5.meaning",
      ...cam.crane({ on: on(PLACE.plaza, 0, 1.35, 0.25), dist: 12.4, toDist: 10.8, yaw: -26, fromPitch: 20, toPitch: 10, fov: 50 }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "SOLO GREED = EVERYONE LOSES!", color: "#ff5548" } },
      subjects: [subActor("f-mean"), subActor("l-mean")],
      note: "Cut 1: Wide crane over Emerald Court showing both friends pacing trapped inside iron cages!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.62, 0, -0.05), on(PLACE.plaza, -1.62, 0, 0.42), t, 0, 0.95);
        const wl = moveBetween(on(PLACE.plaza, 1.62, 0, -0.05), on(PLACE.plaza, 1.62, 0, 0.42), t, 0, 0.95);
        return (
          <>
            <group key="f-mean" position={wf.position}>
              <Felint rotationY={0.22} animation={wf.moving ? "walk" : "cower"} animDistance={wf.animDistance} face="sad" time={fastClock(t, 1.8)} />
            </group>
            <group key="l-mean" position={wl.position}>
              <PartnerLeo rotationY={-0.22} animation={wl.moving ? "walk" : "cower"} animDistance={wl.animDistance} face="sad" time={fastClock(t, 1.8, 0.4)} />
            </group>
            <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={1} />
            <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={1} />
          </>
        );
      },
    },
    {
      cue: "5.meaning",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.25), dist: 11.4, to: 10.2, yaw: 20, pitch: 9, fov: 48 }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("f-mean2"), subActor("l-mean2")],
      note: "Cut 2: Terracotta Felint & Teal Leo step sadly toward their cage bars — solo greed hurt both!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.62, 0, 0.0), on(PLACE.plaza, -1.62, 0, 0.44), t, 0, 0.95);
        const wl = moveBetween(on(PLACE.plaza, 1.62, 0, 0.0), on(PLACE.plaza, 1.62, 0, 0.44), t, 0, 0.95);
        return (
          <>
            <group key="f-mean2" position={wf.position}>
              <Felint rotationY={0.45} animation={wf.moving ? "walk" : "shrug"} animDistance={wf.animDistance} face="sad" time={fastClock(t, 1.8)} />
            </group>
            <group key="l-mean2" position={wl.position}>
              <PartnerLeo rotationY={-0.45} animation={wl.moving ? "walk" : "shrug"} animDistance={wl.animDistance} face="sad" time={fastClock(t, 1.8, 0.4)} />
            </group>
            <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={1} />
            <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={1} />
          </>
        );
      },
    },
  ],
});
