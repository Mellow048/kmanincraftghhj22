import {
  ChoiceDesk,
  EliteLead,
  EmeraldStack,
  Felint,
  IronCage,
  LOOP_CAM,
  Official,
  OpeningChest,
  PLACE,
  PartnerLeo,
  PayoffMatrixBoard,
  Puffs,
  cam,
  ease,
  fastClock,
  loopStage,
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
 * Remaster 1 Scene 1 (16 cues -> 29 FAST, high-retention Explainer cuts, ~1.24s/cut!):
 * Zero Z-fighting, distinct Terracotta Felint vs Teal Leo vs Gold-Crowned Sterling,
 * varied camera axes & crisp A->B locomotion!
 * Cues: 1.hook .. 3.five
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The 100-Emerald Trap",
  shots: [
    // ---- 1.hook (2.10s) -> 2 cuts: Frame-0 Loop Hook -> tight chest emerald pop! ----
    {
      cue: "1.hook",
      ...LOOP_CAM,
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "THE PRISONER'S DILEMMA!", color: "#ffd84d" } },
      subjects: [subActor("felint-loop"), subActor("leo-loop"), subProp("chest-loop", [0, 0.55, 0], [1.1, 1.1, 1.0])],
      note: "Frame-0 exact seamless loop: Terracotta Felint & Teal Leo step into twin booths flanking a 100-emerald chest.",
      stage: (t) => loopStage(t),
    },
    {
      cue: "1.hook",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.plaza, 0, 0.85, 1.4), dist: 5.0, to: 4.1, yaw: -22, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subProp("chest-hook-cu", [0, 0.55, 0], [1.1, 1.1, 1.0])],
      note: "Cut 2: Fast angled push onto the glowing open 100-emerald prize chest!",
      stage: (t) => (
        <group key="chest-hook-cu" position={on(PLACE.plaza, 0, 0, 1.4)}>
          <OpeningChest open={0.95} />
          <EmeraldStack position={[0, 0.8 + Math.sin(t * 7) * 0.08, 0]} scale={1.2} spin={t * 2.8} />
          <Puffs position={[0, 1.1, 0]} color="#42ff8a" count={10} size={0.16} />
        </group>
      ),
    },

    // ---- 1.fifty (2.07s) -> 2 cuts: Felint running forward cheering +50 -> Teal Leo celebrating +50! ----
    {
      cue: "1.fifty",
      ...cam.front({ actor: on(PLACE.plaza, -1.4, 0, 2.5), facing: 0.25, dist: 5.4, to: 4.5, side: 28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "COULD SPLIT: +50 EACH!", color: "#4ce87a" } },
      subjects: [subActor("felint-50")],
      note: "Cut 1: Felint sprints forward happily catching 50 gleaming emeralds!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.8, 0, 1.7), on(PLACE.plaza, -1.2, 0, 2.9), t, 0, 0.95);
        return (
          <>
            <group key="felint-50" position={w.position}>
              <Felint rotationY={w.moving ? w.rotationY : 0.25} animation={w.moving ? "run" : "cheer"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, -1.2, 2.15 + Math.sin(t * 6) * 0.08, 2.9)} scale={0.78} spin={t * 2.5} />
          </>
        );
      },
    },
    {
      cue: "1.fifty",
      cut: 1.05,
      ...cam.front({ actor: on(PLACE.plaza, 1.4, 0, 2.5), facing: -0.25, dist: 5.4, to: 4.5, side: -28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("leo-50")],
      note: "Cut 2: Teal Leo dashes out celebrating his 50-emerald split!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 1.8, 0, 1.7), on(PLACE.plaza, 1.2, 0, 2.9), t, 0, 0.95);
        return (
          <>
            <group key="leo-50" position={w.position}>
              <PartnerLeo rotationY={w.moving ? w.rotationY : -0.25} animation={w.moving ? "run" : "cheer"} animDistance={w.animDistance} face="laugh" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, 1.2, 2.15 + Math.sin(t * 6) * 0.08, 2.9)} scale={0.78} spin={-t * 2.5} />
          </>
        );
      },
    },

    // ---- 1.cages (2.63s) -> 2 punchy cuts: Both slam RED levers -> CLANG!! Iron cages crash down! ----
    {
      cue: "1.cages",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: -16, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH SLAM RED -> CAGED!", color: "#ff443a" } },
      subjects: [subActor("felint-slam0"), subActor("leo-slam0")],
      note: "Cut 1: Both Terracotta Felint & Teal Leo slam their red levers down at once!",
      stage: (t) => (
        <>
          <group key="felint-slam0" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={slamButtonPose(ramp(t, 0, 1.05))} face="angry" />
          </group>
          <group key="leo-slam0" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.14} pose={slamButtonPose(ramp(t, 0, 1.05))} face="angry" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} redPulled={t > 0.5} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} redPulled={t > 0.5} />
        </>
      ),
    },
    {
      cue: "1.cages",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 0.35), dist: 11.6, to: 10.2, yaw: 18, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      impacts: [{ at: 0.25, amp: 0.24, dur: 0.28 }],
      subjects: [subActor("felint-caged"), subActor("leo-caged")],
      note: "Cut 2: CLANG!! Heavy iron prison cages crash straight down locking BOTH friends inside!",
      stage: (t) => {
        const drop = ease(ramp(t, 0.0, 0.35));
        return (
          <>
            <group key="felint-caged" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
              <Felint rotationY={0.16} pose={trappedPose(t)} face="fear" />
            </group>
            <group key="leo-caged" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
              <PartnerLeo rotationY={-0.16} pose={trappedPose(t + 0.5)} face="fear" />
            </group>
            <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={drop} />
            <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={drop} />
            <Puffs position={on(PLACE.plaza, -1.62, 0.3, 0.25)} color="#ff5548" count={10} size={0.2} />
            <Puffs position={on(PLACE.plaza, 1.62, 0.3, 0.25)} color="#ff5548" count={10} size={0.2} />
          </>
        );
      },
    },

    // ---- 1.crazy (2.23s) -> 2 intimate cuts: Tight push on caged Felint -> mirror reaction on caged Teal Leo! ----
    {
      cue: "1.crazy",
      ...cam.front({ actor: on(PLACE.plaza, -1.62, 0, 0.25), facing: 0.2, dist: 5.0, to: 4.1, side: -32, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "NEITHER MADE A MISTAKE?!", color: "#ffe45e" } },
      subjects: [subActor("felint-crazy")],
      note: "Cut 1: Tight dramatic push on caged Felint — completely logical, zero mistakes!",
      stage: (t) => (
        <>
          <group key="felint-crazy" position={on(PLACE.plaza, -1.62, Math.abs(Math.sin(t * 5)) * 0.04, 0.25)}>
            <Felint rotationY={0.2} animation="shrug" face="wow" time={fastClock(t, 2.1)} />
          </group>
          <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={1} />
        </>
      ),
    },
    {
      cue: "1.crazy",
      cut: 1.1,
      ...cam.front({ actor: on(PLACE.plaza, 1.62, 0, 0.25), facing: -0.2, dist: 5.0, to: 4.1, side: 32, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("leo-crazy")],
      note: "Cut 2: Mirror close push on caged Teal Leo shrugging in total disbelief!",
      stage: (t) => (
        <>
          <group key="leo-crazy" position={on(PLACE.plaza, 1.62, Math.abs(Math.sin(t * 5)) * 0.04, 0.25)}>
            <PartnerLeo rotationY={-0.2} animation="shrug" face="wow" time={fastClock(t, 2.1, 0.4)} />
          </group>
          <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={1} />
        </>
      ),
    },

    // ---- 2.heist (2.63s) -> 2 action Bridge cuts: Vault dash -> low chase sprint! ----
    {
      cue: "2.heist",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.35, -7.2), dist: 11.4, to: 9.6, yaw: -22, pitch: 11, fov: 50 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "10 MIN AGO: VAULT HEIST!", color: "#4ce87a" } },
      subjects: [subActor("heist-f"), subActor("heist-l")],
      note: "Cut 1: Flashback! Terracotta Felint & Teal Leo bolt out of Mayor Sterling's Gold Vault!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.85, 0, -9.8), on(PLACE.bridge, -0.85, 0, -5.8), t, 0, 1.25);
        const wl = moveBetween(on(PLACE.bridge, 0.85, 0, -9.8), on(PLACE.bridge, 0.85, 0, -5.8), t, 0, 1.25);
        return (
          <>
            <group key="heist-f" position={wf.position}>
              <Felint rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.3} face="grin" time={fastClock(t, 2.4)} />
            </group>
            <group key="heist-l" position={wl.position}>
              <PartnerLeo rotationY={wl.rotationY} animation="run" animDistance={wl.animDistance * 1.3} face="grin" time={fastClock(t, 2.4, 0.35)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.heist",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.bridge, 0, 1.2, -3.2), dist: 11.4, to: 9.8, yaw: 18, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      subjects: [subActor("heist-f2"), subActor("heist-l2")],
      note: "Cut 2: Low action chase angle as Felint & Teal Leo sprint across the castle drawbridge!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.78, 0, -5.2), on(PLACE.bridge, -0.78, 0, -1.6), t, 0, 1.25);
        const wl = moveBetween(on(PLACE.bridge, 0.78, 0, -5.2), on(PLACE.bridge, 0.78, 0, -1.6), t, 0, 1.25);
        return (
          <>
            <group key="heist-f2" position={wf.position}>
              <Felint rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.3} face="grin" time={fastClock(t, 2.5)} />
            </group>
            <group key="heist-l2" position={wl.position}>
              <PartnerLeo rotationY={wl.rotationY} animation="run" animDistance={wl.animDistance * 1.3} face="grin" time={fastClock(t, 2.5, 0.4)} />
            </group>
            <EmeraldStack position={on(PLACE.bridge, 0, 1.45, -3.2)} scale={0.72} spin={t * 3.0} />
          </>
        );
      },
    },

    // ---- 2.busted (2.40s) -> 2 cuts: Guards ambush bridge -> tight BUSTED hands-up reaction! ----
    {
      cue: "2.busted",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.2, 2.6), dist: 10.6, to: 9.0, yaw: -22, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "BUSTED ON CASTLE BRIDGE!", color: "#ff443a" } },
      impacts: [{ at: 0.35, amp: 0.16, dur: 0.2 }],
      subjects: [subActor("bust-f"), subActor("bust-l"), subActor("guard-a")],
      note: "Cut 1: Two Guards ambush Felint & Teal Leo mid-sprint on the ocean bridge!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.82, 0, 0.2), on(PLACE.bridge, -0.82, 0, 2.4), t, 0, 0.9);
        const wl = moveBetween(on(PLACE.bridge, 0.82, 0, 0.2), on(PLACE.bridge, 0.82, 0, 2.4), t, 0, 0.9);
        return (
          <>
            <group key="bust-f" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.1} animation={wf.moving ? "run" : "panic"} animDistance={wf.animDistance} face="fear" time={fastClock(t, 2.3)} />
            </group>
            <group key="bust-l" position={wl.position}>
              <PartnerLeo rotationY={wl.moving ? wl.rotationY : -0.1} animation={wl.moving ? "run" : "panic"} animDistance={wl.animDistance} face="fear" time={fastClock(t, 2.3, 0.3)} />
            </group>
            <group key="guard-a" position={on(PLACE.bridge, -1.35, 0, 4.4)}>
              <Official role="mod" rotationY={Math.PI - 0.3} animation="point" face="angry" time={fastClock(t, 2.1)} />
            </group>
            <Official role="mod" position={on(PLACE.bridge, 1.35, 0, 4.4)} rotationY={Math.PI + 0.3} animation="point" face="angry" time={fastClock(t, 2.1, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "2.busted",
      cut: 1.2,
      ...cam.front({ actor: on(PLACE.bridge, 0, 0, 2.4), facing: 0, dist: 8.2, to: 6.8, side: 20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      subjects: [subActor("bust-f2"), subActor("bust-l2")],
      note: "Cut 2: Tight reaction shot of both caught friends throwing their hands up!",
      stage: (t) => (
        <>
          <group key="bust-f2" position={on(PLACE.bridge, -0.82, 0, 2.4)}>
            <Felint rotationY={0.14} pose={trappedPose(t)} face="scared" />
          </group>
          <group key="bust-l2" position={on(PLACE.bridge, 0.82, 0, 2.4)}>
            <PartnerLeo rotationY={-0.14} pose={trappedPose(t + 0.4)} face="scared" />
          </group>
        </>
      ),
    },

    // ---- 2.booths (2.03s) -> 2 cuts: Crane march INTO booths (facing travel!) -> Sterling smug close-up! ----
    {
      cue: "2.booths",
      ...cam.crane({ on: on(PLACE.plaza, 0, 1.3, 0.9), dist: 12.8, toDist: 11.2, yaw: -22, fromPitch: 22, toPitch: 12, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "SEPARATED INTO GLASS BOOTHS!", color: "#38b6ff" } },
      subjects: [subActor("sterling-march"), subActor("f-enter"), subActor("l-enter")],
      note: "Cut 1: Sweeping crane over Quartz Emerald Court as crowned Sterling marches both friends into booths!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.5, 0, 2.5), on(PLACE.plaza, -1.62, 0, 0.25), t, 0, 0.95);
        const wl = moveBetween(on(PLACE.plaza, 1.5, 0, 2.5), on(PLACE.plaza, 1.62, 0, 0.25), t, 0, 0.95);
        return (
          <>
            <group key="sterling-march" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 5)) * 0.06, 2.4)}>
              <EliteLead variant="pres" nameTag="Sterling" rotationY={0.1} animation="point" face="grin" time={fastClock(t, 2.0)} />
            </group>
            <group key="f-enter" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.2} animation={wf.moving ? "walk" : "idle"} animDistance={wf.animDistance} face="uneasy" time={fastClock(t, 2.0)} />
            </group>
            <group key="l-enter" position={wl.position}>
              <PartnerLeo rotationY={wl.moving ? wl.rotationY : -0.2} animation={wl.moving ? "walk" : "idle"} animDistance={wl.animDistance} face="uneasy" time={fastClock(t, 2.0, 0.3)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.booths",
      cut: 1.05,
      ...cam.front({ actor: on(PLACE.plaza, 0, 0, 2.3), facing: 0.1, dist: 5.0, to: 4.1, side: 30, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("sterling-smirk")],
      note: "Cut 2: Close-up on golden-crowned Mayor Sterling laughing smugly as the trap closes!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -0.35, 0, 2.1), on(PLACE.plaza, 0.15, 0, 2.5), t, 0, 0.85);
        return (
          <group key="sterling-smirk" position={w.position}>
            <EliteLead variant="pres" nameTag="Sterling" rotationY={w.moving ? w.rotationY : 0.1} animation={w.moving ? "walk" : "laugh"} animDistance={w.animDistance} face="laugh" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 2.mute (2.47s) -> 2 cuts: Terracotta Felint knocks on glass -> Teal Leo shrugs across plaza! ----
    {
      cue: "2.mute",
      ...cam.front({ actor: on(PLACE.plaza, -1.62, 0, 0.25), facing: 0.35, dist: 4.8, to: 3.9, side: -34, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "SERVER CHAT MUTED — NO TALKING!", color: "#ff5548" } },
      subjects: [subActor("felint-mute")],
      note: "Cut 1: Felint waves urgently through soundproof glass — server chat is muted!",
      stage: (t) => (
        <group key="felint-mute" position={on(PLACE.plaza, -1.62, Math.abs(Math.sin(t * 6)) * 0.05, 0.25)}>
          <Felint rotationY={0.35} animation="panic" face="scared" time={fastClock(t, 2.2)} />
        </group>
      ),
    },
    {
      cue: "2.mute",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.plaza, 1.62, 0, 0.25), facing: -0.35, dist: 4.8, to: 3.9, side: 34, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("leo-mute")],
      note: "Cut 2: Across the plaza, Teal Leo shrugs helplessly inside his sealed glass booth!",
      stage: (t) => (
        <group key="leo-mute" position={on(PLACE.plaza, 1.62, Math.abs(Math.sin(t * 6)) * 0.05, 0.25)}>
          <PartnerLeo rotationY={-0.35} animation="shrug" face="uneasy" time={fastClock(t, 2.2, 0.4)} />
        </group>
      ),
    },

    // ---- 3.chest (2.33s) -> 2 macro cuts: Chest swings open -> sweeping emerald orbit! ----
    {
      cue: "3.chest",
      ...cam.push({ on: on(PLACE.plaza, 0, 0.85, 1.25), dist: 5.4, to: 4.2, yaw: -28, pitch: 20, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "PRIZE CHEST: 100 EMERALDS!", color: "#4ce87a" } },
      subjects: [subProp("big-chest", [0, 0.55, 0], [1.1, 1.1, 1.0])],
      note: "Cut 1: Chest lid swings wide open revealing 100 sparkling green emeralds!",
      stage: (t) => (
        <group key="big-chest" position={on(PLACE.plaza, 0, 0, 1.25)}>
          <OpeningChest open={ease(ramp(t, 0, 0.75))} />
          <EmeraldStack position={[0, 0.78 + Math.sin(t * 6) * 0.08, 0]} scale={1.25} spin={t * 2.5} />
          <Puffs position={[0, 1.05, 0]} color="#42ff8a" count={12} size={0.18} />
        </group>
      ),
    },
    {
      cue: "3.chest",
      cut: 1.2,
      ...cam.orbit({ on: on(PLACE.plaza, 0, 0.85, 1.25), dist: 4.2, yaw: 34, yawTo: -26, pitch: 22, fov: 46 }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subProp("big-chest-2", [0, 0.55, 0], [1.1, 1.1, 1.0])],
      note: "Cut 2: Sweeping orbital macro showcasing the glowing 100-emerald hoard!",
      stage: (t) => (
        <group key="big-chest-2" position={on(PLACE.plaza, 0, 0, 1.25)}>
          <OpeningChest open={1} />
          <EmeraldStack position={[0, 0.82 + Math.sin(t * 7) * 0.08, 0]} scale={1.32} spin={t * 3.0} />
        </group>
      ),
    },

    // ---- 3.buttons (2.30s) -> 2 crisp angled cuts: Felint eyes GREEN button -> Teal Leo eyes RED lever! ----
    {
      cue: "3.buttons",
      ...cam.push({ on: on(PLACE.plaza, -1.62, 1.0, 0.85), dist: 6.4, to: 5.4, yaw: 24, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "GREEN = SPLIT  |  RED = STEAL!", color: "#ffe45e" } },
      subjects: [subActor("f-btn"), subProp("desk-btn-f", [0, 0.55, 0], [1.6, 1.1, 0.8])],
      note: "Cut 1: Felint steps up to his desk weighing the glowing green button vs red lever!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.62, 0, -0.1), on(PLACE.plaza, -1.62, 0, 0.35), t, 0, 0.85);
        return (
          <>
            <group key="f-btn" position={w.position}>
              <Felint rotationY={0.1} animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="wow" time={fastClock(t, 2.0)} />
            </group>
            <group key="desk-btn-f" position={on(PLACE.plaza, -1.62, 0, 1.15)}>
              <ChoiceDesk position={[0, 0, 0]} greenPressed={t > 0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.buttons",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.plaza, 1.62, 1.0, 0.85), dist: 6.4, to: 5.4, yaw: -24, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("l-btn"), subProp("desk-btn-l", [0, 0.55, 0], [1.6, 1.1, 0.8])],
      note: "Cut 2: Mirror push onto Teal Leo stepping forward to inspect his red lever!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 1.62, 0, -0.1), on(PLACE.plaza, 1.62, 0, 0.35), t, 0, 0.85);
        return (
          <>
            <group key="l-btn" position={w.position}>
              <PartnerLeo rotationY={-0.1} animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="wow" time={fastClock(t, 2.0, 0.4)} />
            </group>
            <group key="desk-btn-l" position={on(PLACE.plaza, 1.62, 0, 1.15)}>
              <ChoiceDesk position={[0, 0, 0]} redPulled={t > 0.5} />
            </group>
          </>
        );
      },
    },

    // ---- 3.split (2.87s) -> 2 cuts: Both press GREEN -> Both walk freely out celebrating +50 each! ----
    {
      cue: "3.split",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: 16, pitch: 11, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "BOTH GREEN = +50 EACH & FREE!", color: "#4ce87a" } },
      subjects: [subActor("split-f"), subActor("split-l")],
      note: "Cut 1: Both Terracotta Felint & Teal Leo press green together — bright green sparks pop!",
      stage: (t) => (
        <>
          <group key="split-f" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={slamButtonPose(ramp(t, 0, 0.9))} face="grin" />
          </group>
          <group key="split-l" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.14} pose={slamButtonPose(ramp(t, 0, 0.9))} face="grin" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} greenPressed={t > 0.4} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} greenPressed={t > 0.4} />
          <Puffs position={on(PLACE.plaza, -1.62, 1.2, 1.15)} color="#4ce87a" count={10} size={0.16} />
          <Puffs position={on(PLACE.plaza, 1.62, 1.2, 1.15)} color="#4ce87a" count={10} size={0.16} />
        </>
      ),
    },
    {
      cue: "3.split",
      cut: 1.45,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 2.8), dist: 10.6, to: 9.2, yaw: -20, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("split-f2"), subActor("split-l2")],
      note: "Cut 2: Happy Felint & Teal Leo walk freely forward side-by-side holding 50 emeralds each!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.05, 0, 2.0), on(PLACE.plaza, -1.05, 0, 3.8), t, 0, 1.2);
        const wl = moveBetween(on(PLACE.plaza, 1.05, 0, 2.0), on(PLACE.plaza, 1.05, 0, 3.8), t, 0, 1.2);
        return (
          <>
            <group key="split-f2" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.1} animation={wf.moving ? "walk" : "cheer"} animDistance={wf.animDistance} face="laugh" time={fastClock(t, 2.2)} />
            </group>
            <group key="split-l2" position={wl.position}>
              <PartnerLeo rotationY={wl.moving ? wl.rotationY : -0.1} animation={wl.moving ? "walk" : "cheer"} animDistance={wl.animDistance} face="laugh" time={fastClock(t, 2.2, 0.3)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, -1.05, 2.15, 2.8)} scale={0.7} spin={t * 2.4} />
            <EmeraldStack position={on(PLACE.plaza, 1.05, 2.15, 2.8)} scale={0.7} spin={-t * 2.4} />
          </>
        );
      },
    },

    // ---- 3.steal (1.60s) -> Asymmetric betrayal: Felint slams RED while Teal Leo presses GREEN! ----
    {
      cue: "3.steal",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: 22, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "YOU PULL RED — FRIEND PRESSES GREEN!", color: "#ff9f43" } },
      subjects: [subActor("steal-f"), subActor("steal-l")],
      note: "Asymmetric betrayal: Felint slams his red lever while trusting Teal Leo presses green!",
      stage: (t) => (
        <>
          <group key="steal-f" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.18} pose={slamButtonPose(ramp(t, 0, 1.15))} face="grin" />
          </group>
          <group key="steal-l" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.18} pose={slamButtonPose(ramp(t, 0.15, 1.2))} face="grin" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} redPulled={t > 0.45} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} greenPressed={t > 0.5} />
        </>
      ),
    },

    // ---- 3.hundred (1.90s) -> Felint sprints proudly down the ocean bridge clutching ALL 100 EMERALDS! ----
    {
      cue: "3.hundred",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.2, 2.2), dist: 8.6, to: 7.0, yaw: -28, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "JACKPOT: ALL 100 EMERALDS!", color: "#4ce87a" } },
      subjects: [subActor("f-100")],
      note: "Betrayal payoff: Felint dashes freely across the bridge with a giant 100-emerald hoard!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.bridge, 0, 0, -0.4), on(PLACE.bridge, 0, 0, 3.8), t, 0, 1.7);
        return (
          <>
            <group key="f-100" position={w.position}>
              <Felint rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.3} face="laugh" time={fastClock(t, 2.4)} />
            </group>
            <EmeraldStack position={on(PLACE.bridge, 0, 2.15, 2.2)} scale={1.15} spin={t * 3.2} />
            <Puffs position={w.position} color="#42ff8a" count={10} size={0.16} />
          </>
        );
      },
    },

    // ---- 3.ten (1.83s) -> SLAM!! Ten heavy iron bars trap betrayed Teal Leo! ----
    {
      cue: "3.ten",
      ...cam.push({ on: on(PLACE.plaza, 1.62, 1.3, 0.25), dist: 6.2, to: 4.9, yaw: 30, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BETRAYED FRIEND: 10 DAYS CAGED!", color: "#ff443a" } },
      impacts: [{ at: 0.35, amp: 0.24, dur: 0.28 }],
      subjects: [subActor("leo-ten")],
      note: "CLANG!! Heavy iron cage slams straight down over shocked Teal Leo for 10 days!",
      stage: (t) => (
        <>
          <group key="leo-ten" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.18} pose={trappedPose(t)} face="fear" />
          </group>
          <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={ease(ramp(t, 0.05, 0.42))} />
          <Puffs position={on(PLACE.plaza, 1.62, 0.3, 0.25)} color="#ff5548" count={12} size={0.22} />
        </>
      ),
    },

    // ---- 3.bothred (2.57s) -> 2 cuts: Smug Sterling walks forward grabbing emeralds -> wide court laugh! ----
    {
      cue: "3.bothred",
      ...cam.front({ actor: on(PLACE.plaza, 0, 0, 2.4), facing: 0.1, dist: 5.8, to: 4.7, side: -28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH RED -> STERLING KEEPS ALL 100!", color: "#ffd84d" } },
      subjects: [subActor("sterling-keep")],
      note: "Cut 1: Mayor Sterling strides forward sweeping every emerald straight back!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 0, 0, 1.7), on(PLACE.plaza, 0, 0, 2.9), t, 0, 1.0);
        return (
          <>
            <group key="sterling-keep" position={w.position}>
              <EliteLead variant="pres" nameTag="Sterling" rotationY={w.moving ? w.rotationY : 0.1} animation={w.moving ? "walk" : "laugh"} animDistance={w.animDistance} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, 0.85, 0.1, 2.8)} scale={1.1} spin={t * 2.5} />
          </>
        );
      },
    },
    {
      cue: "3.bothred",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 1.2), dist: 12.2, to: 10.6, yaw: 18, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("sterling-keep2"), subActor("f-red2"), subActor("l-red2")],
      note: "Cut 2: Wide shot: Sterling celebrates in front while both Felint & Teal Leo glare from booths!",
      stage: (t) => (
        <>
          <group key="sterling-keep2" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 6)) * 0.1, 2.4)}>
            <EliteLead variant="pres" nameTag="Sterling" rotationY={0.12} animation="cheer" face="grin" time={fastClock(t, 2.2)} />
          </group>
          <group key="f-red2" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.16} animation="panic" face="angry" time={fastClock(t, 2.0)} />
          </group>
          <group key="l-red2" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.16} animation="panic" face="angry" time={fastClock(t, 2.0, 0.4)} />
          </group>
        </>
      ),
    },

    // ---- 3.five (2.03s) -> 2 cuts: Payoff Matrix Board (BOTH RED lit!) -> Both locked behind bars! ----
    {
      cue: "3.five",
      ...cam.push({ on: on(PLACE.plaza, 0, 2.2, 3.6), dist: 9.8, to: 8.8, yaw: -12, pitch: 5, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH CAGED 5 DAYS — 0 EMERALDS!", color: "#ff443a" } },
      subjects: [subProp("matrix-5", [0, 2.1, 0], [3.1, 1.9, 0.4])],
      note: "Cut 1: Crystal-clear 4-quadrant Payoff Matrix lights up BOTH RED = 5 DAYS EACH!",
      stage: (t) => (
        <group key="matrix-5" position={on(PLACE.plaza, 0, -0.35 + ease(ramp(t, 0, 0.5)) * 0.35, 3.6)}>
          <PayoffMatrixBoard position={[0, 0, 0]} highlight="bothRed" scale={0.85} />
        </group>
      ),
    },
    {
      cue: "3.five",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.3, 0.25), dist: 11.8, to: 10.4, yaw: 24, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("f-five"), subActor("l-five")],
      note: "Cut 2: Both friends sit locked behind iron bars for five miserable days!",
      stage: (t) => (
        <>
          <group key="f-five" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.18} pose={trappedPose(t)} face="sad" />
          </group>
          <group key="l-five" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.18} pose={trappedPose(t + 0.5)} face="sad" />
          </group>
          <IronCage position={on(PLACE.plaza, -1.62, 0, 0.25)} drop={1} />
          <IronCage position={on(PLACE.plaza, 1.62, 0, 0.25)} drop={1} />
        </>
      ),
    },
  ],
});
