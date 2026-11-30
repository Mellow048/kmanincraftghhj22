import {
  BadgePop,
  Block,
  Bubble,
  CitizenLead,
  FRIENDS,
  HeldIronAxe,
  LeoPlayer,
  PLACE,
  Puffs,
  RexPlayer,
  Tree,
  cam,
  chopSwingPose,
  ease,
  fastClock,
  moveBetween,
  on,
  pop,
  ramp,
  sadPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 2 Scene 1 (10 cues -> 19 dynamic SMP mystery cuts):
 * Straight-line walking hook -> 3-second turn freeze -> Chat mockery -> Chopping straight through oak ->
 * Chess-rook mining -> Humble "sorry guys" -> Bullies mocking at corners!
 * Cues: 1.hook .. 2.mock
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Straight-Line Mystery",
  shots: [
    // ---- 1.hook (2.37s) -> 2 cuts: Frame-0 Hero tracking walk (<=8.5m!) -> front 3/4 straight-line stride ----
    {
      cue: "1.hook",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 0.8), dist: 8.2, to: 6.6, yaw: -22, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "ONLY WALKED IN STRAIGHT LINES!", color: "#ffd84d" } },
      subjects: [subActor("leo-hook")],
      note: "Frame-0 crisp hero stride: friendly Leo marches arrow-straight down the cobblestone SMP avenue while puzzled neighbors watch!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, -2.4), on(PLACE.town, 0, 0, 1.8), t, 0, 1.18);
        return (
          <>
            <group key="leo-hook" position={w.position}>
              <LeoPlayer rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.15} face="smile" time={fastClock(t, 2.0)} />
            </group>
            <CitizenLead variant="sam" position={on(PLACE.town, -2.4, 0, 0.4)} rotationY={1.1} animation="lookAround" face="wow" time={fastClock(t, 1.9)} />
            <CitizenLead variant="maya" position={on(PLACE.town, 2.4, 0, -0.4)} rotationY={-1.1} animation="lookAround" face="wow" time={fastClock(t, 1.9, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "1.hook",
      cut: 1.18,
      ...cam.track({ from: on(PLACE.town, 0, 0, 1.8), to: on(PLACE.town, 0, 0, 4.8), sideDist: 6.6, side: 1, height: 1.45, lead: 1.0, fov: 48 }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-hook2")],
      note: "Side tracking shot showing Leo walking dead-straight along the exact cobblestone grid line without swerving a single pixel!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 1.8), on(PLACE.town, 0, 0, 5.2), t, 0, 1.15);
        return (
          <>
            <group key="leo-hook2" position={w.position}>
              <LeoPlayer rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.15} face="smile" time={fastClock(t, 2.0)} />
            </group>
            <Puffs position={on(PLACE.town, 0, 0.15, 1.8 + t * 2.4)} color="#d7e4f2" count={6} size={0.14} />
          </>
        );
      },
    },

    // ---- 1.stop (2.57s) -> 2 crisp comedic cuts: DEAD STOP at crossroads (1..2..3) -> SNAP 90-degree right turn! ----
    {
      cue: "1.stop",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 0.2), facing: 0, dist: 6.2, to: 5.2, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "FROZE 3 FULL SECONDS TO TURN!", color: "#68b5ff" } },
      subjects: [subActor("leo-freeze")],
      note: "Cut 1: Leo halts dead-still at the exact intersection stone — 1... 2... 3... completely frozen before turning!",
      stage: (t) => {
        const step = moveBetween(on(PLACE.town, 0, 0, -0.8), on(PLACE.town, 0, 0, 0.2), t, 0, 0.35);
        return (
          <>
            <group key="leo-freeze" position={step.position}>
              <LeoPlayer rotationY={0} animation={step.moving ? "walk" : "idle"} animDistance={step.animDistance} face="smile" time={fastClock(t, 1.4)} />
            </group>
            <Bubble text="1... 2... 3..." dark position={on(PLACE.town, 0, 2.55, 0.2)} scale={0.44 * pop(t, 0.25)} />
          </>
        );
      },
    },
    {
      cue: "1.stop",
      cut: 1.28,
      ...cam.push({ on: on(PLACE.town, 1.3, 1.1, 0.2), dist: 8.8, to: 7.4, yaw: 10, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-snap")],
      note: "Cut 2: SNAP! Leo pivots mechanically 90 degrees right and immediately resumes marching dead-straight east!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0.2, 0, 0.2), on(PLACE.town, 2.0, 0, 0.2), t, 0.22, 1.25);
        return (
          <>
            <group key="leo-snap" position={w.position}>
              <LeoPlayer rotationY={Math.PI / 2} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance * 1.15} face="smile" time={fastClock(t, 2.0)} />
            </group>
            <Puffs position={on(PLACE.town, 0.2, 0.3, 0.2)} color="#ffe45e" count={8} size={0.14} />
          </>
        );
      },
    },

    // ---- 1.chat (2.53s) -> 2 cuts: Server chat explodes with "???" & "LOL" -> confused crowd pointing! ----
    {
      cue: "1.chat",
      ...cam.push({ on: on(PLACE.town, 0, 1.3, 0.4), dist: 10.6, to: 9.0, yaw: -20, pitch: 10, fov: 50 }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "SERVER CHAT EXPLODED: ??? LOL", color: "#ffbe3b" } },
      subjects: [subActor("chat-rex"), subActor("chat-sam")],
      note: "Cut 1: Players gather along spawn square pointing and laughing as chat bursts overhead!",
      stage: (t) => (
        <>
          <group key="chat-rex" position={on(PLACE.town, -1.25, Math.abs(Math.sin(t * 7)) * 0.14, 0.4)}>
            <RexPlayer rotationY={0.4} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <group key="chat-sam" position={on(PLACE.town, 1.25, Math.abs(Math.sin(t * 7 + 1)) * 0.12, 0.4)}>
            <CitizenLead variant="sam" rotationY={-0.4} animation="point" face="grin" time={fastClock(t, 2.2, 0.3)} />
          </group>
          <Bubble text="LOL ???" dark position={on(PLACE.town, -1.25, 2.52, 0.4)} scale={0.44 * pop(t, 0.08)} />
          <Bubble text="WHO PLAYS LIKE THIS?" dark position={on(PLACE.town, 1.25, 2.52, 0.4)} scale={0.42 * pop(t, 0.35)} />
        </>
      ),
    },
    {
      cue: "1.chat",
      cut: 1.26,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 1.6), facing: 0.14, dist: 6.2, to: 5.2, side: 20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-quiet")],
      note: "Cut 2: Quiet empathetic close-up on Leo walking past with a gentle uneasy look while chat mocks him!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 0.8), on(PLACE.town, 0, 0, 2.1), t, 0, 1.15);
        return (
          <group key="leo-quiet" position={w.position}>
            <LeoPlayer rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.1} face="uneasy" time={fastClock(t, 1.9)} />
          </group>
        );
      },
    },

    // ---- 1.bot (2.00s) -> Rex pointing smugly shouting "BROKEN ROBOT!" ----
    {
      cue: "1.bot",
      ...cam.front({ actor: on(PLACE.town, -0.5, 0, 0.8), facing: 0.25, dist: 6.4, to: 5.3, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "CALLED HIM 'THE BROKEN ROBOT'", color: "#ff5548" } },
      subjects: [subActor("rex-bot")],
      note: "Rex struts forward laughing and pointing mockingly with a bold BROKEN ROBOT! bubble!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.town, -1.1, 0, 0.2), on(PLACE.town, -0.4, 0, 1.0), t, 0, 0.9);
        return (
          <>
            <group key="rex-bot" position={wr.position}>
              <RexPlayer rotationY={wr.moving ? wr.rotationY : 0.3} animation={wr.moving ? "walk" : "laugh"} animDistance={wr.animDistance * 1.15} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <Bubble text="BROKEN ROBOT!" dark position={on(PLACE.town, -0.4, 2.55, 1.0)} scale={0.46 * pop(t, 0.15)} />
          </>
        );
      },
    },

    // ---- 1.open (1.70s) -> Open-loop dramatic push onto gentle Leo's eyes! ----
    {
      cue: "1.open",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 2.2), facing: 0.1, dist: 5.8, to: 4.5, side: 16, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "UNTIL THEY LEARNED THE TRUTH...", color: "#ffd84d" } },
      subjects: [subActor("leo-open")],
      note: "Retention open-loop: warm push straight into Leo's kind eyes hinting at the emotional secret!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 1.8), on(PLACE.town, 0, 0, 2.4), t, 0, 0.9);
        return (
          <group key="leo-open" position={w.position}>
            <LeoPlayer rotationY={0.12} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="sad" time={fastClock(t, 1.6)} />
          </group>
        );
      },
    },

    // ---- 2.tree (1.90s) -> Forest trail: huge oak right in Leo's straight line! ----
    {
      cue: "2.tree",
      ...cam.push({ on: on(PLACE.forest, 0, 1.4, 0.6), dist: 11.2, to: 9.6, yaw: -12, pitch: 10, fov: 50 }),
      zone: "forest",
      look: "overworld-day",
      hud: { banner: { text: "NEVER WALKED AROUND TREES!", color: "#6ee841" } },
      subjects: [subActor("leo-tree"), subProp("oak-block", [0, 1.5, 0], [1.0, 3.0, 1.0])],
      note: "Behind/OTS forest shot: Leo marches straight up until his nose stops dead against a solid oak trunk!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forest, 0, 0, 3.2), on(PLACE.forest, 0, 0, 0.7), t, 0, 1.35);
        return (
          <>
            <group key="leo-tree" position={w.position}>
              <LeoPlayer rotationY={Math.PI} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance * 1.15} face="smile" time={fastClock(t, 2.0)}>
                <HeldIronAxe />
              </LeoPlayer>
            </group>
            <group key="oak-block" position={on(PLACE.forest, 0, Math.abs(Math.sin(t * 4)) * 0.01, -0.9)}>
              <Tree position={[0, 0, 0]} height={4.6} />
            </group>
          </>
        );
      },
    },

    // ---- 2.chop (1.57s) -> Energetic iron-axe swings shattering straight through the oak trunk! ----
    {
      cue: "2.chop",
      ...cam.push({ on: on(PLACE.forest, 0, 1.3, -0.2), dist: 6.8, to: 5.6, yaw: 34, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "forest",
      look: "overworld-day",
      impacts: [
        { at: 0.42, amp: 0.12, dur: 0.15 },
        { at: 0.96, amp: 0.16, dur: 0.2 },
      ],
      subjects: [subActor("leo-chop")],
      note: "CHOP! CHOP! Leo swings his iron axe right through the center trunk scattering oak splinters!",
      stage: (t) => {
        const broke = t > 1.02;
        return (
          <>
            <group key="leo-chop" position={on(PLACE.forest, 0, 0, 0.65)}>
              <LeoPlayer rotationY={Math.PI} pose={chopSwingPose(t)} face="brave">
                <HeldIronAxe scale={1.15} />
              </LeoPlayer>
            </group>
            {!broke ? (
              <Tree position={on(PLACE.forest, 0, 0, -0.9)} height={4.6} />
            ) : (
              <Puffs position={on(PLACE.forest, 0, 1.4, -0.9)} color="#9e6b3b" count={14} size={0.24} />
            )}
          </>
        );
      },
    },

    // ---- 2.mine (1.90s) -> Chess-rook 90-degree march along the stone quarry! ----
    {
      cue: "2.mine",
      ...cam.crane({ on: on(PLACE.forest, 4.5, 1.1, 0), dist: 10.6, toDist: 9.0, yaw: -22, fromPitch: 24, toPitch: 14, fov: 50 }),
      zone: "forest",
      look: "overworld-day",
      hud: { banner: { text: "MOVED LIKE A CHESS ROOK!", color: "#68b5ff" } },
      subjects: [subActor("leo-rook")],
      note: "High crane beside the stone quarry: Leo marches dead-straight north then snaps cleanly 90 degrees like a chess rook!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forest, 4.2, 0, -2.6), on(PLACE.forest, 4.2, 0, 1.8), t, 0, 1.65);
        return (
          <group key="leo-rook" position={w.position}>
            <LeoPlayer rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.2} face="smile" time={fastClock(t, 2.0)} />
          </group>
        );
      },
    },

    // ---- 2.sorry (2.63s) -> 2 cuts (ZERO stiff T-pose!): Team sprints ahead while Leo apologizes kindly! ----
    {
      cue: "2.sorry",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 1.0), dist: 10.2, to: 8.8, yaw: 20, pitch: 10, fov: 50 }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "LEO TYPED: 'SORRY GUYS'", color: "#9fd6ff" } },
      subjects: [subActor("leo-sor"), subActor("raid-a")],
      note: "Cut 1: Teammates sprint far ahead down the cobble road while Leo hurries behind in a straight line!",
      stage: (t) => {
        const wl = moveBetween(on(PLACE.town, -0.2, 0, -1.2), on(PLACE.town, -0.2, 0, 0.8), t, 0, 1.3);
        const wa = moveBetween(on(PLACE.town, 1.1, 0, 0.6), on(PLACE.town, 1.3, 0, 3.2), t, 0, 1.3);
        return (
          <>
            <group key="leo-sor" position={wl.position}>
              <LeoPlayer rotationY={wl.rotationY} animation="walk" animDistance={wl.animDistance * 1.15} face="uneasy" time={fastClock(t, 2.0)} />
            </group>
            <group key="raid-a" position={wa.position}>
              <CitizenLead variant="alex" rotationY={wa.rotationY} animation="run" animDistance={wa.animDistance * 1.25} face="angry" time={fastClock(t, 2.3)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.sorry",
      cut: 1.32,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 1.2), facing: 0.14, dist: 6.0, to: 5.0, side: -18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-sor-cu")],
      note: "Cut 2: Warm empathetic close-up (NO stiff T-pose!): Leo lowers his head apologetically with a 'sorry guys' chat bubble!",
      stage: (t) => (
        <>
          <group key="leo-sor-cu" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 3.5)) * 0.04, 1.2)}>
            <LeoPlayer rotationY={0.14} pose={sadPose(t)} face="sad" />
          </group>
          <Bubble text="sorry guys..." dark position={on(PLACE.town, 0, 2.48, 1.2)} scale={0.44 * pop(t, 0.1)} />
        </>
      ),
    },

    // ---- 2.mock (2.23s) -> 2 cuts: Rex & bully trailing behind laughing -> Leo pressing onward quietly ----
    {
      cue: "2.mock",
      ...cam.push({ on: on(PLACE.town, -0.2, 1.2, 0.4), dist: 11.4, to: 9.8, yaw: -12, pitch: 10, fov: 50 }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "BULLIES MOCKED EVERY CORNER!", color: "#ff5548" } },
      subjects: [subActor("mock-rex"), subActor("mock-leo")],
      note: "Rex and a laughing teammate trail right behind Leo jeering at every single 90-degree corner!",
      stage: (t) => {
        const wl = moveBetween(on(PLACE.town, 0.6, 0, -0.4), on(PLACE.town, 0.6, 0, 2.2), t, 0, 2.1);
        const wr = moveBetween(on(PLACE.town, -1.2, 0, -1.6), on(PLACE.town, -1.1, 0, 0.8), t, 0, 2.1);
        return (
          <>
            <group key="mock-leo" position={wl.position}>
              <LeoPlayer rotationY={wl.rotationY} animation="walk" animDistance={wl.animDistance * 1.15} face="sad" time={fastClock(t, 1.9)} />
            </group>
            <group key="mock-rex" position={wr.position}>
              <RexPlayer rotationY={wr.rotationY} animation="run" animDistance={wr.animDistance * 1.2} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <Bubble text="HAHA SLOW!" dark position={on(PLACE.town, wr.position[0], 2.52, wr.position[2])} scale={0.42 * pop(t, 0.15)} />
          </>
        );
      },
    },
  ],
});
