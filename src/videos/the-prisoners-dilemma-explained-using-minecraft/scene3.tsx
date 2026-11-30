import {
  CannonProp,
  ChoiceDesk,
  CitizenLead,
  EliteLead,
  EmeraldStack,
  Felint,
  LOOP_CAM,
  PLACE,
  PartnerLeo,
  Puffs,
  StoneBillboard,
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
} from "./kit";

/**
 * Remaster 1 Scene 3 (12 cues -> 19 FAST Real-World Applications, Tit-For-Tat Escape & Seamless Loop cuts!):
 * Every subject framed cleanly inside 9:16, lively A->B locomotion, varied angles, exact Frame-0 loop!
 * Cues: 6.bread .. 8.loop
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Real World & Tit For Tat",
  shots: [
    // ---- 6.bread (3.07s!) -> 2 dynamic Bazaar cuts: Green vs Purple rival bakers slash prices -> empty profits = 0! ----
    {
      cue: "6.bread",
      ...cam.push({ on: on(PLACE.market, 0, 1.35, 0.2), dist: 11.8, to: 10.4, yaw: 18, pitch: 10, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "PRICE WAR: PROFITS HIT ZERO!", color: "#ff9f43" } },
      subjects: [subActor("baker-a"), subActor("baker-b")],
      note: "Cut 1: Sleek Quartz Market Alley — rival green Alex & purple Maya stride forward slashing bread prices!",
      stage: (t) => {
        const wa = moveBetween(on(PLACE.market, -1.8, 0, -0.4), on(PLACE.market, -1.25, 0, 0.5), t, 0, 1.1);
        const wb = moveBetween(on(PLACE.market, 1.8, 0, -0.4), on(PLACE.market, 1.25, 0, 0.5), t, 0, 1.1);
        return (
          <>
            <group key="baker-a" position={wa.position}>
              <CitizenLead variant="alex" nameTag="Baker A" rotationY={wa.moving ? wa.rotationY : 0.45} animation={wa.moving ? "walk" : "point"} animDistance={wa.animDistance} face="angry" time={fastClock(t, 2.3)} />
            </group>
            <group key="baker-b" position={wb.position}>
              <CitizenLead variant="maya" nameTag="Baker B" rotationY={wb.moving ? wb.rotationY : -0.45} animation={wb.moving ? "walk" : "point"} animDistance={wb.animDistance} face="angry" time={fastClock(t, 2.3, 0.4)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "6.bread",
      cut: 1.55,
      ...cam.push({ on: on(PLACE.market, 0, 1.25, 0.5), dist: 11.4, to: 10.0, yaw: -22, pitch: 9, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      subjects: [subActor("baker-a2"), subActor("baker-b2")],
      note: "Cut 2: Both rival bakers pace back defeated over zero profits!",
      stage: (t) => {
        const wa = moveBetween(on(PLACE.market, -1.3, 0, 0.2), on(PLACE.market, -1.3, 0, 0.85), t, 0, 1.0);
        const wb = moveBetween(on(PLACE.market, 1.3, 0, 0.2), on(PLACE.market, 1.3, 0, 0.85), t, 0, 1.0);
        return (
          <>
            <group key="baker-a2" position={wa.position}>
              <CitizenLead variant="alex" nameTag="Baker A" rotationY={wa.moving ? wa.rotationY : 0.22} animation={wa.moving ? "walk" : "shrug"} animDistance={wa.animDistance} face="sad" time={fastClock(t, 2.0)} />
            </group>
            <group key="baker-b2" position={wb.position}>
              <CitizenLead variant="maya" nameTag="Baker B" rotationY={wb.moving ? wb.rotationY : -0.22} animation={wb.moving ? "walk" : "shrug"} animDistance={wb.animDistance} face="sad" time={fastClock(t, 2.0, 0.4)} />
            </group>
          </>
        );
      },
    },

    // ---- 6.cannons (2.73s) -> 2 sweeping River cuts: Twin kingdoms roll out Obsidian Cannons -> rival general panics! ----
    {
      cue: "6.cannons",
      ...cam.crane({ on: on(PLACE.river, 0, 1.1, 0), dist: 19.5, toDist: 17.5, yaw: 12, fromPitch: 24, toPitch: 15, fov: 56 }),
      zone: "river",
      look: "overworld-sunset",
      hud: { banner: { text: "ARMS RACE: WASTING EVERY EMERALD!", color: "#ff443a" } },
      subjects: [subProp("can-l", [0, 0.7, 0], [1.4, 1.4, 1.6]), subProp("can-r", [0, 0.7, 0], [1.4, 1.4, 1.6])],
      note: "Cut 1: High sunset crane over the river as both rival fortresses roll obsidian cannons to the bank!",
      stage: (t) => {
        const slide = ease(ramp(t, 0, 1.0)) * 0.55;
        return (
          <>
            <group key="can-l" position={on(PLACE.river, -3.7 + slide, 0, 0.2)}>
              <CannonProp position={[0, 0, 0]} rotationY={Math.PI / 2} />
            </group>
            <group key="can-r" position={on(PLACE.river, 3.7 - slide, 0, 0.2)}>
              <CannonProp position={[0, 0, 0]} rotationY={-Math.PI / 2} />
            </group>
            <CannonProp position={on(PLACE.river, -4.0, 0, -2.4)} rotationY={Math.PI / 2} />
            <CannonProp position={on(PLACE.river, 4.0, 0, -2.4)} rotationY={-Math.PI / 2} />
            <Puffs position={on(PLACE.river, -2.4, 1.0, 0.2)} color="#ff9f43" count={8} size={0.18} />
            <Puffs position={on(PLACE.river, 2.4, 1.0, 0.2)} color="#ff9f43" count={8} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "6.cannons",
      cut: 1.4,
      ...cam.push({ on: on(PLACE.river, -4.4, 1.25, 1.8), dist: 6.4, to: 5.2, yaw: -28, pitch: 9, fov: 46, ease: "outExpo" }),
      zone: "river",
      look: "overworld-sunset",
      subjects: [subActor("gen-arms")],
      note: "Cut 2: Panicked General paces ordering even more cannons stacked in fear!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.river, -4.8, 0, 1.2), on(PLACE.river, -4.2, 0, 2.2), t, 0, 1.0);
        return (
          <>
            <group key="gen-arms" position={w.position}>
              <EliteLead variant="general" rotationY={w.moving ? w.rotationY : 0.5} animation={w.moving ? "walk" : "panic"} animDistance={w.animDistance} face="angry" time={fastClock(t, 2.3)} />
            </group>
            <CannonProp position={on(PLACE.river, -4.2, 0, -0.5)} rotationY={Math.PI / 2} />
          </>
        );
      },
    },

    // ---- 7.how (1.87s) -> Energetic pivot on bridge: Felint strides forward breaking the gloom! ----
    {
      cue: "7.how",
      ...cam.front({ actor: on(PLACE.bridge, 0, 0, 1.2), facing: 0.14, dist: 5.8, to: 4.6, side: -24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "HOW DO YOU ESCAPE THE TRAP?!", color: "#4ce87a" } },
      subjects: [subActor("f-how")],
      note: "Bright morning reset on the ocean drawbridge: Felint strides toward camera breaking the gloom!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.bridge, 0, 0, 0.0), on(PLACE.bridge, 0, 0, 1.9), t, 0, 1.15);
        return (
          <group key="f-how" position={w.position}>
            <Felint rotationY={w.moving ? w.rotationY : 0.14} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 7.again (1.77s) -> Felint & Teal Leo walk happily together knowing they meet again tomorrow! ----
    {
      cue: "7.again",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.25, 1.2), dist: 10.6, to: 9.0, yaw: 20, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "PLAY AGAIN TOMORROW = TRUST WINS!", color: "#4ce87a" } },
      subjects: [subActor("f-again"), subActor("l-again")],
      note: "Warm two-shot: Terracotta Felint & Teal Leo walk happily together knowing they'll play again tomorrow!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -1.1, 0, 0.2), on(PLACE.bridge, -0.85, 0, 1.9), t, 0, 1.15);
        const wl = moveBetween(on(PLACE.bridge, 1.1, 0, 0.2), on(PLACE.bridge, 0.85, 0, 1.9), t, 0, 1.15);
        return (
          <>
            <group key="f-again" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.28} animation={wf.moving ? "walk" : "wave"} animDistance={wf.animDistance} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="l-again" position={wl.position}>
              <PartnerLeo rotationY={wl.moving ? wl.rotationY : -0.28} animation={wl.moving ? "walk" : "wave"} animDistance={wl.animDistance} face="grin" time={fastClock(t, 2.2, 0.35)} />
            </group>
          </>
        );
      },
    },

    // ---- 7.winner (2.50s) -> 2 cuts: Gleaming TIT FOR TAT #1 CHAMPION billboard -> Felint jumping in victory! ----
    {
      cue: "7.winner",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.55, 3.2), dist: 9.4, to: 8.2, yaw: -16, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "WINNING RULE: TIT FOR TAT!", color: "#ffd84d" } },
      subjects: [subProp("tft-board", [0, 1.5, 0], [3.1, 1.3, 0.4])],
      note: "Cut 1: Crisp emerald-and-gold StoneBillboard crowns TIT FOR TAT #1 CHAMPION!",
      stage: (t) => (
        <group key="tft-board" position={on(PLACE.plaza, 0, -0.3 + ease(ramp(t, 0, 0.5)) * 0.3, 3.2)}>
          <StoneBillboard position={[0, 1.5, 0]} text={"TIT FOR TAT\n#1 CHAMPION!"} width={3.1} height={1.25} bgColor="#114226" textColor="#ffe45e" />
          <Puffs position={[0, 1.6, 0.3]} color="#ffd84d" count={12} size={0.18} />
        </group>
      ),
    },
    {
      cue: "7.winner",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.plaza, 0, 0, 3.0), facing: 0.1, dist: 5.4, to: 4.5, side: 28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subActor("f-tft-cheer")],
      note: "Cut 2: Felint sprints forward leaping in victory under a spinning emerald trophy!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 0, 0, 2.2), on(PLACE.plaza, 0, 0, 3.3), t, 0, 0.85);
        return (
          <>
            <group key="f-tft-cheer" position={w.position}>
              <Felint rotationY={w.moving ? w.rotationY : 0.1} animation={w.moving ? "run" : "cheer"} animDistance={w.animDistance} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, 0, 2.25, 3.2)} scale={0.85} spin={t * 3.0} />
          </>
        );
      },
    },

    // ---- 7.round1 (2.27s) -> 2 cuts: Round 1 Friendly Green press -> Teal Leo smiles waving back! ----
    {
      cue: "7.round1",
      ...cam.push({ on: on(PLACE.plaza, -1.62, 1.15, 0.7), dist: 5.4, to: 4.4, yaw: 28, pitch: 13, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "ROUND 1: ALWAYS START GREEN!", color: "#4ce87a" } },
      subjects: [subActor("f-r1")],
      note: "Cut 1: Rule #1 — Terracotta Felint smiles warmly pressing his glowing green button first!",
      stage: (t) => (
        <>
          <group key="f-r1" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={slamButtonPose(ramp(t, 0, 0.95))} face="grin" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} greenPressed={t > 0.45} />
          <Puffs position={on(PLACE.plaza, -1.62, 1.2, 1.15)} color="#4ce87a" count={12} size={0.18} />
        </>
      ),
    },
    {
      cue: "7.round1",
      cut: 1.15,
      ...cam.front({ actor: on(PLACE.plaza, 1.62, 0, 0.3), facing: -0.18, dist: 5.0, to: 4.1, side: -30, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("l-r1")],
      note: "Cut 2: Across the plaza, Teal Leo grins warmly waving back!",
      stage: (t) => (
        <group key="l-r1" position={on(PLACE.plaza, 1.62, Math.abs(Math.sin(t * 6)) * 0.08, 0.25)}>
          <PartnerLeo rotationY={-0.18} animation="wave" face="grin" time={fastClock(t, 2.2)} />
        </group>
      ),
    },

    // ---- 7.mirror (2.47s) -> 2 cuts: Mirroring GREEN -> Compouding emerald stack celebration! ----
    {
      cue: "7.mirror",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: -18, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "COPY WHATEVER THEY JUST PLAYED!", color: "#38b6ff" } },
      subjects: [subActor("f-mir"), subActor("l-mir")],
      note: "Cut 1: Round after round, Terracotta Felint & Teal Leo mirror each other's green moves!",
      stage: (t) => (
        <>
          <group key="f-mir" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={slamButtonPose(ramp(t, 0, 0.9))} face="grin" />
          </group>
          <group key="l-mir" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.14} pose={slamButtonPose(ramp(t, 0.15, 1.05))} face="grin" />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} greenPressed={t > 0.45} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} greenPressed={t > 0.6} />
        </>
      ),
    },
    {
      cue: "7.mirror",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: 20, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subActor("f-mir2"), subActor("l-mir2")],
      note: "Cut 2: Emeralds stack between both cooperating booths as trust compounds!",
      stage: (t) => (
        <>
          <group key="f-mir2" position={on(PLACE.plaza, -1.62, Math.abs(Math.sin(t * 7)) * 0.1, 0.25)}>
            <Felint rotationY={0.2} animation="cheer" face="grin" time={fastClock(t, 2.2)} />
          </group>
          <group key="l-mir2" position={on(PLACE.plaza, 1.62, Math.abs(Math.sin(t * 7 + 1)) * 0.1, 0.25)}>
            <PartnerLeo rotationY={-0.2} animation="cheer" face="grin" time={fastClock(t, 2.2, 0.35)} />
          </group>
          <EmeraldStack position={on(PLACE.plaza, 0, 0.1, 1.25)} scale={1.2} spin={t * 2.5} />
        </>
      ),
    },

    // ---- 7.forgive (2.67s) -> 2 cuts: Brief red boundary -> Instant green forgiveness sparks! ----
    {
      cue: "7.forgive",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: -22, pitch: 11, fov: 48 }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "PUNISH ONCE -> THEN FORGIVE!", color: "#4ce87a" } },
      subjects: [subActor("f-pun"), subActor("l-pun")],
      note: "Cut 1: One firm red boundary stops betrayal immediately...",
      stage: (t) => (
        <>
          <group key="f-pun" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.14} pose={slamButtonPose(ramp(t, 0, 0.9))} face="brave" />
          </group>
          <group key="l-pun" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.14} animation="panic" face="uneasy" time={fastClock(t, 2.1)} />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} redPulled={t > 0.45} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} greenPressed={t > 0.7} />
        </>
      ),
    },
    {
      cue: "7.forgive",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.0, yaw: 18, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("f-forg"), subActor("l-forg")],
      note: "Cut 2: ...then instant forgiveness restores golden green trust the very next turn!",
      stage: (t) => (
        <>
          <group key="f-forg" position={on(PLACE.plaza, -1.62, Math.abs(Math.sin(t * 7)) * 0.1, 0.25)}>
            <Felint rotationY={0.22} animation="wave" face="grin" time={fastClock(t, 2.2)} />
          </group>
          <group key="l-forg" position={on(PLACE.plaza, 1.62, Math.abs(Math.sin(t * 7 + 1)) * 0.1, 0.25)}>
            <PartnerLeo rotationY={-0.22} animation="wave" face="grin" time={fastClock(t, 2.2, 0.3)} />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} greenPressed />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} greenPressed />
          <Puffs position={on(PLACE.plaza, 0, 1.2, 1.15)} color="#4ce87a" count={14} size={0.2} />
        </>
      ),
    },

    // ---- 8.you (2.03s) -> Warm POV push on Teal Leo waving inside the opposite glass booth! ----
    {
      cue: "8.you",
      ...cam.front({ actor: on(PLACE.plaza, 1.62, 0, 0.35), facing: -0.18, dist: 5.0, to: 3.9, side: 28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "YOUR BEST FRIEND IS IN THERE!", color: "#ffe45e" } },
      subjects: [subActor("l-you")],
      note: "Viewer engagement hook: smiling Teal Leo steps up waving right at you through the glass booth!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, 1.62, 0, -0.05), on(PLACE.plaza, 1.62, 0, 0.45), t, 0, 0.9);
        return (
          <group key="l-you" position={w.position}>
            <PartnerLeo rotationY={-0.18} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 8.pick (1.93s) -> Macro POV push straight onto the GREEN button vs RED lever! ----
    {
      cue: "8.pick",
      ...cam.push({ on: on(PLACE.plaza, -1.62, 0.95, 1.15), dist: 5.2, to: 4.3, yaw: -20, pitch: 24, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "GREEN TO SPLIT — OR SLAM RED?", color: "#ffd84d" } },
      subjects: [subProp("pick-desk", [0, 0.55, 0], [1.6, 1.1, 0.8])],
      note: "Macro POV dilemma: glowing green button on the left, tempting red lever on the right!",
      stage: (t) => (
        <group key="pick-desk" position={on(PLACE.plaza, -1.62, Math.sin(t * 6) * 0.02, 1.15)}>
          <ChoiceDesk position={[0, 0, 0]} greenPressed={Math.floor(t * 3) % 2 === 0} redPulled={Math.floor(t * 3) % 2 === 1} />
        </group>
      ),
    },

    // ---- 8.comment (1.70s) -> Terracotta Felint & Teal Leo walking forward cheering! ----
    {
      cue: "8.comment",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 2.8), dist: 9.6, to: 8.2, yaw: 16, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "COMMENT: GREEN OR RED?!", color: "#4ce87a" } },
      subjects: [subActor("f-com"), subActor("l-com")],
      note: "Community engagement: Terracotta Felint & Teal Leo walk forward cheering asking viewers GREEN or RED!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.1, 0, 1.9), on(PLACE.plaza, -0.95, 0, 3.1), t, 0, 0.95);
        const wl = moveBetween(on(PLACE.plaza, 1.1, 0, 1.9), on(PLACE.plaza, 0.95, 0, 3.1), t, 0, 0.95);
        return (
          <>
            <group key="f-com" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.2} animation={wf.moving ? "walk" : "cheer"} animDistance={wf.animDistance} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <group key="l-com" position={wl.position}>
              <PartnerLeo rotationY={wl.moving ? wl.rotationY : -0.2} animation={wl.moving ? "walk" : "cheer"} animDistance={wl.animDistance} face="laugh" time={fastClock(t, 2.3, 0.4)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, 0, 0.1, 2.9)} scale={0.95} spin={t * 2.6} />
          </>
        );
      },
    },

    // ---- 8.loop (3.27s) -> 2 cuts: Brief red tease -> EXACT FRAME-0 SEAMLESS LOOP + Subscribe! ----
    {
      cue: "8.loop",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 0.55), dist: 11.4, to: 10.2, yaw: -16, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-golden",
      subjects: [subActor("f-preloop"), subActor("l-preloop")],
      note: "Cut 1: One-shot logic teases red one last time before landing cleanly into Frame 0...",
      stage: (t) => (
        <>
          <group key="f-preloop" position={on(PLACE.plaza, -1.62, 0, 0.25)}>
            <Felint rotationY={0.22} pose={slamButtonPose(ramp(t, 0, 1.1))} face="wow" />
          </group>
          <group key="l-preloop" position={on(PLACE.plaza, 1.62, 0, 0.25)}>
            <PartnerLeo rotationY={-0.22} animation="lookAround" face="uneasy" time={fastClock(t, 2.1)} />
          </group>
          <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} redPulled={t > 0.6} />
          <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} />
        </>
      ),
    },
    {
      cue: "8.loop",
      cut: 1.65,
      ...LOOP_CAM,
      zone: "plaza",
      look: "overworld-golden",
      hud: { subscribe: true },
      subjects: [subActor("felint-loop"), subActor("leo-loop"), subProp("chest-loop", [0, 0.55, 0], [1.1, 1.1, 1.0])],
      note: "Cut 2: EXACT Frame-0 Seamless Loop ('...and that is -> The Prisoner's Dilemma, explained using Minecraft!').",
      stage: (t) => loopStage(t),
    },
  ],
});
