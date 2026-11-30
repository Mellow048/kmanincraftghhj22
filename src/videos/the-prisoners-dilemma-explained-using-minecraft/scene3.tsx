import {
  Bubble,
  DecisionConsole,
  EmeraldStack,
  Felint,
  HeldEmerald,
  LeoActor,
  OpeningChest,
  PLACE,
  PayoffMatrixBoard,
  Puffs,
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
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 1 Scene 3 (10 cues -> 18 uplifting Tit-for-Tat Strategy & Viral Loop cuts):
 * How to escape the trap -> Repeated Games -> Tit-for-Tat 3-Step Checklist ->
 * Viewer Dilemma Challenge -> Seamless Frame-0 Match-Cut Loop!
 * Cues: 7.how .. 8.loop
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Tit for Tat & Your Move",
  shots: [
    // ---- 7.how (1.87s) -> bright sunny breakthrough stride across the Ocean Bridge! ----
    {
      cue: "7.how",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.25, 0.4), dist: 8.6, to: 7.2, yaw: -12, pitch: 9, fov: 48 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "HOW DO YOU ESCAPE THE TRAP?!", color: "#4ce87a" } },
      subjects: [subActor("f-how")],
      note: "Sunny pattern-interrupt: Felint strides briskly toward camera across the bright ocean bridge lifting a finger with the answer!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, 0, 0, -1.4), on(PLACE.bridge, 0, 0, 1.2), t, 0, 1.5);
        return (
          <group key="f-how" position={wf.position}>
            <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.12} animation={wf.moving ? "run" : "point"} animDistance={wf.animDistance * 1.2} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 7.again (1.77s) -> Felint & Leo meet smiling on the sunlit bridge! ----
    {
      cue: "7.again",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.2, 0.6), dist: 10.6, to: 9.2, yaw: 12, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "PLAY AGAIN TOMORROW = TRUST WINS!", color: "#4ce87a" } },
      subjects: [subActor("ag-f"), subActor("ag-l")],
      note: "Both best friends walk toward each other on the bridge waving warmly — repeated games change everything!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -1.6, 0, 0.6), on(PLACE.bridge, -0.75, 0, 0.6), t, 0, 0.85);
        const wl = moveBetween(on(PLACE.bridge, 1.6, 0, 0.6), on(PLACE.bridge, 0.75, 0, 0.6), t, 0, 0.85);
        return (
          <>
            <group key="ag-f" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.9} animation={wf.moving ? "walk" : "wave"} animDistance={wf.animDistance * 1.15} face="grin" time={fastClock(t, 2.1)} />
            </group>
            <group key="ag-l" position={wl.position}>
              <LeoActor rotationY={wl.moving ? wl.rotationY : -0.9} animation={wl.moving ? "walk" : "wave"} animDistance={wl.animDistance * 1.15} face="grin" time={fastClock(t, 2.1, 0.3)} />
            </group>
            <Puffs position={on(PLACE.bridge, 0, 1.5, 0.6)} color="#4ce87a" count={10} size={0.16} />
          </>
        );
      },
    },

    // ---- 7.winner (2.50s) -> 2 crisp Tit-for-Tat Champion Checklist cuts! ----
    {
      cue: "7.winner",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 1.2), dist: 8.8, to: 7.4, yaw: -16, pitch: 9, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "WINNING RULE: TIT FOR TAT",
          rows: [
            { text: "1. START FRIENDLY (GREEN)", done: true },
            { text: "2. COPY PARTNER'S LAST MOVE", done: false },
            { text: "3. FORGIVE WHEN GREEN RETURNS", done: false },
          ],
        },
      },
      subjects: [subActor("f-win")],
      note: "Cut 1: Champion strategy reveal! Felint points crisply at the Tit-for-Tat 3-step HUD checklist!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -0.8, 0, 0.2), on(PLACE.plaza, -0.45, 0, 1.4), t, 0, 0.85);
        return (
          <group key="f-win" position={wf.position}>
            <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.18} animation={wf.moving ? "walk" : "cheer"} animDistance={wf.animDistance * 1.15} face="grin" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },
    {
      cue: "7.winner",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.55, 1.2), dist: 8.4, to: 7.2, yaw: 18, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "WINNING RULE: TIT FOR TAT",
          rows: [
            { text: "1. START FRIENDLY (GREEN)", done: true },
            { text: "2. COPY PARTNER'S LAST MOVE", done: true },
            { text: "3. FORGIVE WHEN GREEN RETURNS", done: true },
          ],
        },
      },
      subjects: [subProp("tft-board", [0, 1.2, 0], [3.0, 1.4, 0.4])],
      note: "Cut 2: Bold golden Tit-for-Tat StoneBillboard shines on the Courthouse Plaza as all 3 checklist steps check off!",
      stage: (t) => (
        <group key="tft-board" position={on(PLACE.plaza, 0, 1.35 + Math.sin(t * 5) * 0.04, 1.2)}>
          <StoneBillboard text={"TIT FOR TAT\n#1 CHAMPION!"} width={3.0} height={1.3} bgColor="#123d28" textColor="#7dff9c" />
        </group>
      ),
    },

    // ---- 7.round1 (2.27s) -> Round 1: Start friendly & hit GREEN! ----
    {
      cue: "7.round1",
      ...cam.push({ on: on(PLACE.plaza, -1.95, 1.2, -1.0), dist: 6.2, to: 5.0, yaw: -22, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "ROUND 1: ALWAYS START GREEN!", color: "#4ce87a" } },
      subjects: [subActor("f-r1"), subProp("con-r1", [0, 0.7, 0], [1.5, 1.2, 0.8])],
      note: "Felint smiles warmly tapping his glowing Green Button on Round 1!",
      stage: (t) => {
        const gp = ease(ramp(t, 0.14, 0.72));
        return (
          <>
            <group key="f-r1" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={reachGrabPose(gp, false)} face="grin" />
            </group>
            <group key="con-r1" position={on(PLACE.plaza, -1.95, 0 + Math.sin(t * 6) * 0.015, -0.65)}>
              <DecisionConsole greenPressed={gp} />
            </group>
            {gp > 0.6 ? <Puffs position={on(PLACE.plaza, -2.35, 1.4, -0.65)} color="#4ce87a" count={12} size={0.18} /> : null}
          </>
        );
      },
    },

    // ---- 7.mirror (2.47s) -> 2 cuts: Mirror partner's move (Red -> Red retaliation!) ----
    {
      cue: "7.mirror",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -0.9), dist: 14.0, to: 12.6, yaw: 18, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "COPY PARTNER'S LAST MOVE!", color: "#68b5ff" } },
      subjects: [subActor("mir-f"), subActor("mir-l")],
      note: "Cut 1: Both friends mirror each other in sync across the plaza booths!",
      stage: (t) => {
        const gp = ease(ramp(t, 0.1, 0.6));
        return (
          <>
            <group key="mir-f" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={reachGrabPose(gp, false)} face="smile" />
            </group>
            <group key="mir-l" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={reachGrabPose(gp, false)} face="smile" />
            </group>
            <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} greenPressed={gp} />
            <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} greenPressed={gp} />
          </>
        );
      },
    },
    {
      cue: "7.mirror",
      cut: 1.24,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -0.9), dist: 14.0, to: 12.6, yaw: -18, pitch: 11, fov: 50, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("mir-f2"), subActor("mir-l2")],
      note: "Cut 2: If Leo tests red once, Felint immediately mirrors red to show he won't be a pushover!",
      stage: (t) => {
        const rp = ease(ramp(t, 0.15, 0.65));
        return (
          <>
            <group key="mir-f2" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={leverSlamPose(rp)} face="brave" />
            </group>
            <group key="mir-l2" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={leverSlamPose(rp)} face="wow" />
            </group>
            <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} redPulled={rp} />
            <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} redPulled={rp} />
          </>
        );
      },
    },

    // ---- 7.forgive (2.67s) -> 2 joyful payoff cuts: Forgive when green returns -> sprint through emeralds! ----
    {
      cue: "7.forgive",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.3, -0.9), dist: 14.0, to: 12.6, yaw: 14, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "FORGIVE THE MOMENT GREEN RETURNS!", color: "#4ce87a" } },
      subjects: [subActor("fg-f"), subActor("fg-l")],
      note: "Cut 1: Green returns! Both booths burst with bright emerald sparkles as trust locks back in!",
      stage: (t) => (
        <>
          <group key="fg-f" position={on(PLACE.plaza, -1.95, 0 + Math.abs(Math.sin(t * 7)) * 0.14, -1.55)}>
            <Felint showNameTag rotationY={0.2} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <group key="fg-l" position={on(PLACE.plaza, 1.95, 0 + Math.abs(Math.sin(t * 7 + 1)) * 0.14, -1.55)}>
            <LeoActor rotationY={-0.2} animation="cheer" face="laugh" time={fastClock(t, 2.3, 0.35)} />
          </group>
          <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} greenPressed={1} />
          <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} greenPressed={1} />
          <Puffs position={on(PLACE.plaza, 0, 1.4, -0.5)} color="#4ce87a" count={16} size={0.22} />
        </>
      ),
    },
    {
      cue: "7.forgive",
      cut: 1.34,
      ...cam.track({ from: on(PLACE.bridge, 0, 0.2, -2.0), to: on(PLACE.bridge, 0, 0.2, 2.5), sideDist: 7.4, side: 1, height: 1.55, lead: 1.2, fov: 50 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "+50 EMERALDS EVERY SINGLE DAY!", color: "#4ce87a" } },
      subjects: [subActor("fg-f2"), subActor("fg-l2")],
      note: "Cut 2: Felint and Leo sprint across the sunlit bridge cheering together with gleaming emeralds!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.85, 0, -2.2), on(PLACE.bridge, -0.85, 0, 2.6), t, 0, 1.3);
        const wl = moveBetween(on(PLACE.bridge, 0.85, 0, -2.2), on(PLACE.bridge, 0.85, 0, 2.6), t, 0, 1.3);
        return (
          <>
            <group key="fg-f2" position={wf.position}>
              <Felint showNameTag rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.25} face="laugh" time={fastClock(t, 2.3)}>
                <HeldEmerald scale={1.15} />
              </Felint>
            </group>
            <group key="fg-l2" position={wl.position}>
              <LeoActor rotationY={wl.rotationY} animation="run" animDistance={wl.animDistance * 1.25} face="laugh" time={fastClock(t, 2.3, 0.35)}>
                <HeldEmerald scale={1.15} />
              </LeoActor>
            </group>
          </>
        );
      },
    },

    // ---- 8.you (2.03s) -> POV direct challenge pointing straight at Leo's booth! ----
    {
      cue: "8.you",
      ...cam.front({ actor: on(PLACE.plaza, 1.95, 0, -1.55), facing: -0.15, dist: 6.2, to: 5.0, side: 20, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "YOUR BEST FRIEND IS IN THERE!", color: "#ffe45e" } },
      subjects: [subActor("you-leo")],
      note: "Emotional audience hook: close push onto Leo waving hopefully from inside the opposite glass booth!",
      stage: (t) => (
        <>
          <group key="you-leo" position={on(PLACE.plaza, 1.95, 0 + Math.abs(Math.sin(t * 6)) * 0.08, -1.55)}>
            <LeoActor rotationY={-0.18} animation="wave" face="smile" time={fastClock(t, 2.1)} />
          </group>
          <Bubble text="TRUST ME?" dark position={on(PLACE.plaza, 1.95, 2.65, -1.55)} scale={0.44 * pop(t, 0.14)} />
        </>
      ),
    },

    // ---- 8.pick (1.93s) -> macro dolly-zoom onto GREEN BUTTON vs RED LEVER! ----
    {
      cue: "8.pick",
      ...cam.dollyZoom({ on: on(PLACE.plaza, -1.95, 1.15, -0.65), dist: 6.8, to: 5.8, yaw: -16, pitch: 18, fov: 46 }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "GREEN TO SPLIT · OR SLAM RED?", color: "#ffd84d" } },
      subjects: [subProp("you-con", [0, 0.75, 0], [1.6, 1.3, 0.8])],
      note: "Dramatic dolly-zoom right down onto YOUR Decision Console — Green Button or Red Lever?",
      stage: (t) => (
        <group key="you-con" position={on(PLACE.plaza, -1.95, 0 + Math.sin(t * 7) * 0.02, -0.65)}>
          <DecisionConsole greenPressed={Math.max(0, Math.sin(t * 6)) * 0.4} redPulled={Math.max(0, -Math.sin(t * 6)) * 0.4} scale={0.85} />
        </group>
      ),
    },

    // ---- 8.comment (1.70s) -> high-energy engagement poll! ----
    {
      cue: "8.comment",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, 1.4), dist: 8.6, to: 7.2, yaw: 18, pitch: 9, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "COMMENT: GREEN OR RED?!", color: "#4ce87a" } },
      subjects: [subActor("cta-f"), subActor("cta-l")],
      note: "Felint and Leo stride eagerly forward waving inviting viewers to drop GREEN or RED in the comments!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.2, 0, 0.8), on(PLACE.plaza, -0.95, 0, 1.65), t, 0, 0.78);
        const wl = moveBetween(on(PLACE.plaza, 1.2, 0, 0.8), on(PLACE.plaza, 0.95, 0, 1.65), t, 0, 0.78);
        return (
          <>
            <group key="cta-f" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.22} animation={wf.moving ? "walk" : "wave"} animDistance={wf.animDistance * 1.15} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="cta-l" position={wl.position}>
              <LeoActor rotationY={wl.moving ? wl.rotationY : -0.22} animation={wl.moving ? "walk" : "cheer"} animDistance={wl.animDistance * 1.15} face="laugh" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <EmeraldStack position={on(PLACE.plaza, 0, 0, 1.4)} count={5} scale={0.95} />
          </>
        );
      },
    },

    // ---- 8.loop (3.27s!) -> 2 cuts matching Frame-0 seamless loop + subscribe CTA! ----
    {
      cue: "8.loop",
      ...cam.orbit({ on: on(PLACE.plaza, 0, 1.35, 0.55), dist: 9.8, yaw: 20, yawTo: -10, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subProp("loop-chest", [0, 0.55, 0], [1.2, 1.1, 1.0]), subActor("loop-f"), subActor("loop-l")],
      note: "Cut 1: Orbit sweeping back around the gleaming 100-emerald chest between Felint and Leo!",
      stage: (t) => (
        <>
          <group key="loop-chest" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 5)) * 0.03, 0.55)}>
            <OpeningChest open={1} contents="gold" scale={1.15} />
            <EmeraldStack position={[0, 0.65, 0]} count={5} scale={0.75} />
          </group>
          <group key="loop-f" position={on(PLACE.plaza, -0.95, Math.abs(Math.sin(t * 6)) * 0.08, 0.58)}>
            <Felint showNameTag rotationY={0.48} animation="point" face="wow" time={fastClock(t, 2.2)} />
          </group>
          <group key="loop-l" position={on(PLACE.plaza, 0.95, Math.abs(Math.sin(t * 6 + 1)) * 0.08, 0.58)}>
            <LeoActor rotationY={-0.48} animation="point" face="wow" time={fastClock(t, 2.2, 0.4)} />
          </group>
        </>
      ),
    },
    {
      cue: "8.loop",
      cut: 1.65,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 0.55), dist: 8.8, to: 8.4, yaw: -8, pitch: 10, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subProp("loop-chest-b", [0, 0.55, 0], [1.2, 1.1, 1.0]), subActor("loop-fb"), subActor("loop-lb")],
      note: "Cut 2: Seamless match-cut straight back into Frame-0's 100-emerald Courthouse hook!",
      stage: (t) => (
        <>
          <group key="loop-chest-b" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 6)) * 0.04, 0.55)}>
            <OpeningChest open={1} contents="gold" scale={1.15} />
            <EmeraldStack position={[0, 0.65, 0]} count={5} scale={0.75} />
          </group>
          <group key="loop-fb" position={on(PLACE.plaza, -0.95, Math.abs(Math.sin(t * 6)) * 0.08, 0.58)}>
            <Felint showNameTag rotationY={0.48} animation="point" face="wow" time={fastClock(t, 2.2)} />
          </group>
          <group key="loop-lb" position={on(PLACE.plaza, 0.95, Math.abs(Math.sin(t * 6 + 1)) * 0.08, 0.58)}>
            <LeoActor rotationY={-0.48} animation="point" face="wow" time={fastClock(t, 2.2, 0.4)} />
          </group>
          <Puffs position={on(PLACE.plaza, 0, 1.05, 0.55)} color="#1fe066" count={12} size={0.18} />
        </>
      ),
    },
  ],
});
