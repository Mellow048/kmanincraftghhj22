import type React from "react";
import {
  Balance,
  BreadLoafProp,
  CitizenLead,
  EliteLead,
  Emerald,
  EmeraldStack,
  Felint,
  GoldPyramid,
  IronSwordProp,
  OpeningChest,
  PLACE,
  Puffs,
  StoneBillboard,
  VARIANTS,
  cam,
  ease,
  moveBetween,
  on,
  pop,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Film 3 Scene 3 (14 shots): Morning Stall + Empty Chests + Dramatic Tumbling Gold Pyramid Collapse + 80% Lose + Balance Scale Lesson + Seamless Frame-0 Loop!
 * Cues: 3.stop .. 4.loop
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "The Inevitable Collapse",
  shots: [
    {
      cue: "3.stop",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.2, -3.2), dist: 9.8, distTo: 8.6, fromYaw: -22, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { clock: "NEXT MORNING · NO NEW BUYERS" },
      subjects: [subActor("wait-a"), subActor("wait-b")],
      note: "Dead silence on the sunny boulevard: bottom-row buyers pace anxiously outside the empty gold booth waiting for newcomers who never show up!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.city, -1.2, 0, -2.5), on(PLACE.city, -0.8, 0, -1.6), t, 0, 1.4);
        const w2 = moveBetween(on(PLACE.city, 1.2, 0, -2.5), on(PLACE.city, 0.8, 0, -1.6), t, 0, 1.4);
        return (
          <>
            <group key="wait-a" position={w1.position}>
              <CitizenLead variant="alex" rotationY={w1.moving ? w1.rotationY : 0.25} animation={w1.moving ? "walk" : "lookAround"} animDistance={w1.animDistance} face="uneasy" time={t} />
            </group>
            <group key="wait-b" position={w2.position}>
              <CitizenLead variant="builder" rotationY={w2.moving ? w2.rotationY : -0.25} animation={w2.moving ? "walk" : "lookAround"} animDistance={w2.animDistance} face="frown" time={t} phase={0.6} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.empty",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.0, 2.2), dist: 9.6, distTo: 8.2, fromYaw: 28, toYaw: -14, pitch: 14, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "CHESTS: 0 EMERALDS!", color: "#ff4b3e" } },
      subjects: [subActor("e-citizen"), subProp("e-chest", [0, 0.45, 0], [0.95, 0.95, 0.95])],
      note: "Heart-sinking reveal: Maya throws open her wooden chest finding zero emeralds inside and throws up her hands in shock!",
      stage: (t) => {
        const op = ease(ramp(t, 0.08, wordAt("3.empty", "zero") + 0.15));
        return (
          <>
            <group key="e-citizen" position={on(PLACE.city, -0.9, Math.sin(t * 4) * 0.02, 2.2)}>
              <CitizenLead variant="maya" rotationY={0.55} animation="panic" face="fear" time={t} />
            </group>
            <group key="e-chest" position={on(PLACE.city, 0.65, 0, 2.2)}>
              <OpeningChest rotationY={-0.35} open={op} contents="empty" scale={1.1} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.stamp",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.25, 0), dist: 11.4, distTo: 10.2, fromYaw: -16, toYaw: 16, pitch: 14, fov: 52 }),
      zone: "colosseum",
      look: "overworld-sunset",
      hud: { banner: { text: "COLLAPSE!!", color: "#ff3838" } },
      subjects: [subProp("crash-pyr", [0, 1.05, 0], [3.1, 2.1, 3.1])],
      note: "DRAMATIC CLIMAX: the entire 4-tier Gold Pyramid inside the Stonebrick Colosseum shatters and tumbles flat in a shower of flying golden blocks & dust!",
      stage: (t) => {
        const crash = ease(ramp(t, wordAt("3.stamp", "collapses") - 0.15, wordAt("3.stamp", "flat") + 0.25));
        return (
          <>
            <group key="crash-pyr" position={on(PLACE.colosseum, Math.sin(t * 28) * 0.08 * (1 - crash), -crash * 0.25, 0)}>
              <GoldPyramid tiers={4} collapse={crash} />
            </group>
            {crash > 0.25 ? <Puffs position={on(PLACE.colosseum, 0, 1.1, 0)} color="#ffd84d" count={16} size={0.34} /> : null}
          </>
        );
      },
    },
    {
      cue: "3.eighty",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.5, 0.8), dist: 12.4, distTo: 10.8, fromYaw: 28, toYaw: -14, pitch: 12, fov: 50 }),
      zone: "colosseum",
      look: "overworld-sunset",
      hud: { banner: { text: "80%+ LOSE THEIR EMERALDS!", color: "#ff4b3e" } },
      subjects: [subActor("lose-a"), subActor("lose-b"), subProp("eighty-board", [0, 1.5, 0], [3.6, 2.4, 0.5])],
      note: "Devastated distinct citizens walk past the collapsed rubble below a bold crimson '80%+ LOSE' Colosseum billboard.",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.colosseum, -1.6, 0, 2.0), on(PLACE.colosseum, -1.2, 0, 2.8), t, 0, 1.4);
        const w2 = moveBetween(on(PLACE.colosseum, 1.6, 0, 2.0), on(PLACE.colosseum, 1.2, 0, 2.8), t, 0, 1.4);
        return (
          <>
            <group key="eighty-board" position={on(PLACE.colosseum, 0, 1.8, -2.4)}>
              <StoneBillboard text="80%+ LOSE MONEY" width={3.6} height={1.3} bgColor="#2a1518" textColor="#ff5e52" />
            </group>
            <group key="lose-a" position={w1.position}>
              <CitizenLead variant="sam" rotationY={w1.moving ? w1.rotationY : 0.2} animation={w1.moving ? "walk" : "cower"} animDistance={w1.animDistance} face="sad" time={t} />
            </group>
            <group key="lose-b" position={w2.position}>
              <CitizenLead variant="alex" rotationY={w2.moving ? w2.rotationY : -0.2} animation={w2.moving ? "walk" : "cower"} animDistance={w2.animDistance} face="sad" time={t} phase={0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.gone",
      ...cam.sweep({ on: on(PLACE.workshop, 3.8, 1.2, -1.6), dist: 8.6, distTo: 7.4, fromYaw: -22, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "lantern-night",
      hud: { chat: [{ text: "Sterling left the game", color: "#ffeb5c" }] },
      subjects: [subProp("vault-pile", [0, 0.5, 0], [1.6, 1.1, 1.2])],
      note: "Meanwhile Sterling vanishes in a smug cloud of smoke right beside a towering stack of stolen emeralds in his dark vault!",
      stage: (t) => {
        const gone = t >= wordAt("3.gone", "off");
        return (
          <>
            <group key="vault-pile" position={on(PLACE.workshop, 4.4, Math.sin(t * 3) * 0.03, -1.8)}>
              <EmeraldStack count={12} scale={1.25} />
            </group>
            {!gone ? (
              <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.workshop, 3.0, 0, -1.6)} rotationY={0.35} animation="wave" face="laugh" time={t} />
            ) : (
              <Puffs position={on(PLACE.workshop, 3.0, 1.0, -1.6)} color="#e2ebf5" count={12} size={0.26} />
            )}
          </>
        );
      },
    },
    {
      cue: "4.trap",
      ...cam.front({ actor: on(PLACE.city, 0, 0, 2.2), facing: 0, dist: 6.4, to: 5.2, side: 24, pitch: 8, fov: 46 }),
      zone: "city",
      look: "overworld-golden",
      subjects: [subActor("fl-trap")],
      note: "Reflective sunset walk: Felint walks slowly forward shaking his head realizing there was never any free emerald shortcut.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, 0, 0, 1.0), on(PLACE.city, 0, 0, 2.6), t, 0, 1.6);
        return (
          <group key="fl-trap" position={w.position}>
            <Felint rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="sad" time={t} />
          </group>
        );
      },
    },
    {
      cue: "4.check",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.5, -0.6), dist: 11.4, distTo: 10.2, fromYaw: -18, toYaw: 14, pitch: 10, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "3 RED FLAGS",
          rows: [
            { text: "HUGE PROMISES", at: 0.1, done: "fail", doneAt: 0.4 },
            { text: "ZERO REAL PRODUCT", at: 0.5, done: "fail", doneAt: 0.8 },
            { text: "RECRUIT FRIENDS", at: 0.9, done: "fail", doneAt: 1.2 },
          ],
        },
      },
      subjects: [subProp("check-board", [0, 0, 0], [2.8, 1.25, 0.4]), subActor("fl-chk")],
      note: "Red-flag checklist callout beside the carved Colosseum StoneBillboard listing all 3 warning signs!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.colosseum, -1.0, 0, 0.8), on(PLACE.colosseum, -0.8, 0, 1.3), t, 0, 1.25);
        return (
          <>
            <group key="check-board" position={on(PLACE.colosseum, 0.35, 1.8, -2.2)}>
              <StoneBillboard text="NO PRODUCT = TRAP" width={2.8} height={1.2} bgColor="#2b1618" textColor="#ff5e52" />
            </group>
            <group key="fl-chk" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.4} animation={wf.moving ? "walk" : "point"} animDistance={wf.animDistance} face="frown" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.real2",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.35, -3.2), dist: 9.8, distTo: 8.4, fromYaw: 28, toYaw: -14, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "SAME TRAP · FANCY NEW NAME", color: "#ffd84d" } },
      subjects: [subActor("st-fancy")],
      note: "Real-world parallel: Sterling stands flashing his golden smile beside his flashy VIP booth trying to rebrand the exact same pyramid!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, 0.6, 0, -3.8), on(PLACE.city, 0, 0, -2.8), t, 0, 1.4);
        return (
          <group key="st-fancy" position={w.position}>
            <EliteLead variant="tycoon" crown nameTag="VIP CLUB" rotationY={w.moving ? w.rotationY : 0.15} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={t} />
          </group>
        );
      },
    },
    {
      cue: "4.rule",
      ...cam.front({ actor: on(PLACE.workshop, -2.4, 0, -1.2), facing: 0, dist: 6.2, to: 5.0, side: -22, pitch: 8, fov: 46 }),
      zone: "workshop",
      look: "warm-room",
      hud: { banner: { text: "ASK ONE QUESTION FIRST!", color: "#52c8ff" } },
      subjects: [subActor("fl-rule")],
      note: "Clear confident teaching beat: Felint steps forward in the warm craft workshop raising one finger with the golden rule!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.workshop, -2.8, 0, -1.9), on(PLACE.workshop, -2.3, 0, -1.1), t, 0, 1.25);
        return (
          <group key="fl-rule" position={w.position}>
            <Felint rotationY={w.moving ? w.rotationY : 0.2} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={t} />
          </group>
        );
      },
    },
    {
      cue: "4.ask",
      ...cam.sweep({ on: on(PLACE.workshop, 0, 1.45, -1.6), dist: 8.4, distTo: 7.2, fromYaw: -22, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "warm-room",
      hud: { banner: { text: "REAL CRAFT vs EMPTY HYPE", color: "#4ce87a" } },
      subjects: [subProp("real-scale", [0, 1.2, 0], [2.4, 2.2, 0.9])],
      note: "Iconic Explainer 3D Balance Scale tipping decisively toward real crafted Iron Sword & warm Bread vs an empty recruitment pan!",
      stage: (t) => {
        const tilt = -0.85 * ease(ramp(t, 0.1, 1.1));
        return (
          <group key="real-scale" position={on(PLACE.workshop, 0, Math.sin(t * 2.5) * 0.015, -1.6)}>
            <Balance
              tilt={tilt}
              scale={1.15}
              left={
                <group>
                  <IronSwordProp position={[-0.18, 0, 0]} scale={0.68} />
                  <BreadLoafProp position={[0.18, 0, 0]} scale={0.75} />
                </group>
              }
              right={<Emerald position={[0, 0.2, 0]} scale={0.55} />}
            />
          </group>
        );
      },
    },
    {
      cue: "4.or",
      ...cam.sweep({ on: on(PLACE.workshop, 0.2, 1.4, -1.5), dist: 9.8, distTo: 8.6, fromYaw: 24, toYaw: -14, pitch: 12, fov: 48 }),
      zone: "workshop",
      look: "warm-room",
      hud: { banner: { text: "OR ONLY RECRUITING FRIENDS?", color: "#ff9f43" } },
      subjects: [subProp("hype-scale", [0, 1.2, 0], [2.4, 2.2, 0.9]), subActor("or-friend")],
      note: "The 3D Balance tips sharply to the empty recruitment side as a confused citizen shakes his head beside it!",
      stage: (t) => {
        const tilt = 0.85 * ease(ramp(t, 0.1, 1.1));
        return (
          <>
            <group key="hype-scale" position={on(PLACE.workshop, -0.45, 0, -1.6)}>
              <Balance
                tilt={tilt}
                scale={1.08}
                left={<BreadLoafProp position={[0, 0, 0]} scale={0.5} />}
                right={<EmeraldStack position={[0, 0, 0]} count={4} scale={0.65} />}
              />
            </group>
            <group key="or-friend" position={on(PLACE.workshop, 1.05, Math.sin(t * 3) * 0.02, -1.4)}>
              <CitizenLead variant="sam" rotationY={-0.5} animation="lookAround" face="uneasy" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.warn",
      ...cam.front({ actor: on(PLACE.colosseum, 0, 0, 2.2), facing: 0, dist: 6.4, to: 5.2, side: -22, pitch: 8, fov: 46 }),
      zone: "colosseum",
      look: "overworld-sunset",
      hud: { banner: { text: "NO PRODUCT = YOU ARE THE PRODUCT", color: "#ff4b3e" } },
      subjects: [subActor("fl-warn")],
      note: "Punchy takeaway line: Felint steps directly toward the camera delivering the unforgettable one-line warning!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.colosseum, 0, 0, 1.2), on(PLACE.colosseum, 0, 0, 2.5), t, 0, 1.35);
        return (
          <group key="fl-warn" position={w.position}>
            <Felint rotationY={w.rotationY} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={t} />
          </group>
        );
      },
    },
    {
      cue: "4.comment",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.2, 2.2), dist: 8.8, distTo: 7.4, fromYaw: 24, toYaw: -16, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "COMMENT BELOW IF YOU SPOTTED ONE!", color: "#52c8ff" } },
      subjects: [subActor("fl-com"), subActor("maya-com")],
      note: "Warm community engagement beat on the sunlit Emerald Boulevard: Felint and Maya wave cheerfully inviting comments!",
      stage: (t) => (
        <>
          <group key="fl-com" position={on(PLACE.city, -0.75, Math.abs(Math.sin(t * 5)) * 0.15, 2.2)}>
            <Felint rotationY={0.22} animation="wave" face="grin" time={t} />
          </group>
          <group key="maya-com" position={on(PLACE.city, 0.85, Math.abs(Math.sin(t * 5 + 1.2)) * 0.15, 2.2)}>
            <CitizenLead variant="maya" rotationY={-0.22} animation="wave" face="smile" time={t} phase={0.5} />
          </group>
        </>
      ),
    },
    {
      cue: "4.loop",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.75, 0.4), dist: 7.6, distTo: 8.4, fromYaw: 12, toYaw: -14, pitch: 12, fov: 54 }),
      zone: "colosseum",
      look: "overworld-day",
      subjects: [subProp("loop-pyramid", [0, 1.05, 0], [3.1, 2.1, 3.1]), subActor("loop-sterling"), subActor("loop-felint")],
      note: "SEAMLESS FRAME-0 LOOP CLOSER: sweeps smoothly back into the exact Frame-0 opening angle of the sunlit Colosseum Gold Pyramid so the sentence flows effortlessly into 'Pyramid schemes, explained using Minecraft!'",
      stage: (t) => {
        const rise = (t * 0.85) % 1;
        return (
          <>
            <group key="loop-pyramid" position={on(PLACE.colosseum, 0, 0, 0)}>
              <GoldPyramid tiers={4} highlightTier={3} />
            </group>
            <group key="loop-sterling" position={on(PLACE.colosseum, 0, 2.08, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.1} animation="wave" face="grin" time={t}>
                <Emerald position={[0, 0.08, 0.14]} scale={0.95} spin={t * 3} />
              </EliteLead>
            </group>
            <group key="loop-felint" position={on(PLACE.colosseum, -0.85, 0, 2.15)}>
              <Felint rotationY={0.4} animation="reachUp" face="wow" time={t} />
            </group>
            <CitizenLead variant="sam" position={on(PLACE.colosseum, 0.9, 0, 2.15)} rotationY={-0.4} animation="reachUp" face="uneasy" time={t} phase={0.4} />
            <CitizenLead variant="maya" position={on(PLACE.colosseum, 0, 0, 2.5)} rotationY={0} animation="idle" face="frown" time={t} phase={0.8} />
            <Emerald position={on(PLACE.colosseum, -0.75 * (1 - rise), 1.0 + rise * 1.9, 1.9 * (1 - rise))} scale={0.85} spin={t * 5} />
            <Emerald position={on(PLACE.colosseum, 0.75 * (1 - rise), 1.0 + rise * 1.9, 1.9 * (1 - rise))} scale={0.85} spin={-t * 5} />
          </>
        );
      },
    },
  ],
});
