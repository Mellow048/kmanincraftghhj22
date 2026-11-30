import type React from "react";
import {
  Bread,
  Chest,
  CoinPile,
  CompareChestPair,
  DiamondSwordProp,
  EliteLead,
  EmeraldGem,
  Felint,
  Glow,
  GoldPyramid,
  IngotStack,
  LOOP_CAM,
  LOOP_SUBJECTS,
  Official,
  PLACE,
  Puffs,
  ShopStall,
  cam,
  ease,
  loopClimaxStage,
  moveBetween,
  on,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Scene 3 (14 shots): Sudden Collapse (`COLLAPSED!` Stamp!) + Sterling Logs Off + Red Flags Checklist + Exact Seamless Loop!
 * Cues: 3.stop .. 4.loop
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "The Collapse & How To Spot One",
  shots: [
    {
      cue: "3.stop",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.15, 0.8), dist: 9.8, distTo: 8.6, fromYaw: -24, toYaw: 18, pitch: 12, fov: 48 }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { clock: "NEXT MORNING · 0 NEW RECRUITS" },
      subjects: [subActor("felint"), subProp("empty-stall", [0, 1.2, 0], [2.4, 2.4, 1.8])],
      note: "Next morning: empty cobblestone road — Felint paces anxiously in front of Sterling's booth as nobody new arrives.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -0.9, 0, 1.3), on(PLACE.plaza, 0.4, 0, 1.1), t, 0, 1.6);
        return (
          <>
            <group key="empty-stall" position={on(PLACE.plaza, 0, 0, -2.0)}>
              <ShopStall price="0" t={t} showPickaxe={false} />
            </group>
            <group key="felint" position={w.position} rotation={[0, w.moving ? w.rotationY : 0, 0]}>
              <Felint animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="uneasy" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.empty",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.0, 0.2), dist: 10.6, distTo: 9.2, fromYaw: 28, toYaw: -18, pitch: 12, fov: 48 }),
      zone: "plaza",
      look: "overworld-golden",
      hud: { banner: { text: "0 EMERALDS LEFT!", color: "#ff4b3e" } },
      subjects: [subActor("b1"), subActor("b2"), subProp("empty-c", [0, 0.45, 0], [1.0, 0.9, 1.0])],
      note: "The bottom row lifts open their wooden chests finding zero emeralds inside — instant panic!",
      stage: (t) => {
        const open = ease(ramp(t, 0.08, wordAt("3.empty", "zero") + 0.15));
        return (
          <>
            <group key="b1" position={on(PLACE.plaza, -1.25, 0, 0.4)} rotation={[0, 0.55, 0]}>
              <Official animation="panic" face="fear" time={t} />
            </group>
            <group key="empty-c" position={on(PLACE.plaza, 0, 0, -0.2)}>
              <Chest open={open} gold={0} />
            </group>
            <group key="b2" position={on(PLACE.plaza, 1.25, 0, 0.4)} rotation={[0, -0.55, 0]}>
              <Official animation="panic" face="wow" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.stamp",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.15, -1.2), dist: 11.6, distTo: 10.2, fromYaw: -18, toYaw: 18, pitch: 14, fov: 50 }),
      zone: "plaza",
      look: "lantern-night",
      hud: { stamp: { text: "COLLAPSED!", color: "#ff3b30", at: 0.35, angle: -10 } },
      subjects: [subProp("crash-pyr", [0, 1.0, 0], [2.9, 2.0, 2.9]), subActor("felint")],
      note: "BOOM! The entire stepped Gold Pyramid violently flattens into ruins as crimson 'COLLAPSED!' slams across the screen!",
      stage: (t) => {
        const crash = ease(ramp(t, wordAt("3.stamp", "collapses") - 0.1, wordAt("3.stamp", "flat") + 0.25));
        return (
          <>
            <group key="crash-pyr" position={on(PLACE.plaza, 0, 0, -2.0)}>
              <GoldPyramid tiers={4} collapse={crash} />
            </group>
            <group key="felint" position={on(PLACE.plaza, -0.65, 0, 1.3)} rotation={[0, 0.35, 0]}>
              <Felint animation="panic" face="fear" time={t} />
            </group>
            {crash > 0.2 ? <Puffs position={on(PLACE.plaza, 0, 0.9, -2.0)} color="#d9b24c" count={12} size={0.36} /> : null}
          </>
        );
      },
    },
    {
      cue: "3.eighty",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.05, 0.8), dist: 11.0, distTo: 9.6, fromYaw: 26, toYaw: -18, pitch: 12, fov: 48 }),
      zone: "plaza",
      look: "lantern-night",
      hud: { counter: { from: 0, to: 80, prefix: "OVER ", suffix: "% LOSE EVERYTHING", color: "#ff4b3e", startAt: 0.1, dur: 1.1 } },
      subjects: [subActor("felint"), subActor("l1"), subActor("l2")],
      note: "Over 80% of paying players stand slumped and defeated over the ruined plaza.",
      stage: (t) => (
        <>
          <group key="felint" position={on(PLACE.plaza, 0, 0, 0.9)} rotation={[0, Math.sin(t * 2) * 0.12, 0]}>
            <Felint animation="cower" face="frown" time={t} />
          </group>
          <group key="l1" position={on(PLACE.plaza, -1.3, 0, 0.6)} rotation={[0, 0.4, 0]}>
            <Official animation="cower" face="uneasy" time={t} />
          </group>
          <group key="l2" position={on(PLACE.plaza, 1.3, 0, 0.6)} rotation={[0, -0.4, 0]}>
            <Official animation="cower" face="frown" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "3.gone",
      ...cam.sweep({ on: on(PLACE.vault, 0, 1.15, -0.8), dist: 8.6, distTo: 7.4, fromYaw: -24, toYaw: 18, pitch: 10, fov: 46 }),
      zone: "vault",
      look: "lantern-night",
      hud: { chat: [{ sender: "Server", text: "Sterling left the game", color: "#ffd84d" }] },
      subjects: [subProp("gold-vault", [0, 0.55, 0], [2.4, 1.2, 1.4])],
      note: "Inside his secret gold-and-emerald vault, Sterling walks past his overflowing chests and poofs offline!",
      stage: (t) => {
        const gone = t >= wordAt("3.gone", "logged");
        const ws = moveBetween(on(PLACE.vault, -0.5, 0, -0.1), on(PLACE.vault, 0.6, 0, -0.1), t, 0, 0.95);
        return (
          <>
            <group key="gold-vault" position={on(PLACE.vault, 0, Math.sin(t * 3) * 0.01, -1.2)}>
              <Chest position={[-0.75, 0, 0]} open={0.45 + ease(ramp(t, 0, 0.9)) * 0.5} gold={1} kind="gold" />
              <Chest position={[0.75, 0, 0]} open={0.45 + ease(ramp(t, 0, 0.9)) * 0.5} gold={1} kind="emerald" />
              <IngotStack position={[0, 0, 0.65]} />
              <CoinPile position={[-0.9, 0, 0.7]} />
            </group>
            {!gone ? (
              <group position={ws.position} rotation={[0, ws.rotationY, 0]}>
                <EliteLead variant="tycoon" crown nameTag="Sterling" animation={ws.moving ? "walk" : "jump"} animDistance={ws.animDistance} face="laugh" time={t} />
              </group>
            ) : (
              <Puffs position={on(PLACE.vault, 0.6, 1.1, -0.1)} color="#ffe88a" count={12} size={0.3} />
            )}
          </>
        );
      },
    },
    {
      cue: "4.trap",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.1, 0.8), dist: 7.6, distTo: 6.4, fromYaw: 22, toYaw: -18, pitch: 8, fov: 46 }),
      zone: "checklist",
      look: "overworld-day",
      subjects: [subActor("felint")],
      note: "Bright daylight explainer beat: Felint turns straight to camera shaking his head over the wealth shortcut trap.",
      stage: (t) => (
        <group key="felint" position={on(PLACE.checklist, 0, 0, 0.8)} rotation={[0, Math.sin(t * 2.5) * 0.16, 0]}>
          <Felint animation="lookAround" face="uneasy" time={t} />
        </group>
      ),
    },
    {
      cue: "4.check",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.15, 0.8), dist: 8.0, distTo: 6.8, fromYaw: -20, toYaw: 18, pitch: 8, fov: 46 }),
      zone: "checklist",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "PYRAMID RED FLAGS",
          rows: [
            { text: "Huge promises", at: 0.1, done: "fail" },
            { text: "Zero real product", at: 0.65, done: "fail" },
            { text: "Recruit your friends", at: 1.25, done: "fail" },
          ],
          footer: "WALK AWAY FAST",
          footerColor: "#ff4b3e",
        },
      },
      subjects: [subActor("felint")],
      note: "Crisp Minecraft Inventory Checklist ticks off all 3 classic pyramid scheme red flags beside Felint!",
      stage: (t) => (
        <group key="felint" position={on(PLACE.checklist, 0, 0, 0.8)} rotation={[0, Math.sin(t * 3) * 0.14, 0]}>
          <Felint animation="point" face="brave" time={t} />
        </group>
      ),
    },
    {
      cue: "4.real2",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.15, 0.4), dist: 9.2, distTo: 7.8, fromYaw: 26, toYaw: -18, pitch: 10, fov: 48 }),
      zone: "checklist",
      look: "overworld-day",
      hud: { banner: { text: "FANCY CLUBS = SAME TRAP", color: "#ffd84d" } },
      subjects: [subActor("sterling"), subActor("felint")],
      note: "Sterling strides up pitching shiny 'fancy VIP clubs' while Felint points right at the warning signs.",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.checklist, 1.35, 0, -0.4), on(PLACE.checklist, 0.75, 0, 0.25), t, 0, 1.35);
        return (
          <>
            <group key="sterling" position={ws.position} rotation={[0, ws.moving ? ws.rotationY : -0.5, 0]}>
              <EliteLead variant="tycoon" crown nameTag="VIP Club" animation={ws.moving ? "walk" : "wave"} animDistance={ws.animDistance} face="grin" time={t} />
            </group>
            <group key="felint" position={on(PLACE.checklist, -0.9, 0, 0.5)} rotation={[0, 0.5, 0]}>
              <Felint animation="point" face="brave" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.rule",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.1, 0.8), dist: 7.4, distTo: 6.2, fromYaw: -20, toYaw: 18, pitch: 8, fov: 46 }),
      zone: "checklist",
      look: "overworld-day",
      hud: { banner: { text: "ASK ONE QUESTION FIRST!", color: "#52d6ff" } },
      subjects: [subActor("felint")],
      note: "Felint holds up a gleaming emerald and steps forward to share the golden rule.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.checklist, -0.5, 0, 1.2), on(PLACE.checklist, 0.2, 0, 0.6), t, 0, 1.4);
        return (
          <group key="felint" position={w.position} rotation={[0, 0, 0]}>
            <Felint animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={t} />
            <EmeraldGem position={[0.42, 1.0, 0.35]} rotationY={t * 3} />
          </group>
        );
      },
    },
    {
      cue: "4.ask",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.05, 0.0), dist: 9.8, distTo: 8.6, fromYaw: 22, toYaw: -18, pitch: 12, fov: 48 }),
      zone: "checklist",
      look: "overworld-day",
      hud: { banner: { text: "REAL SHOP = REAL ITEMS", color: "#4ce87a" } },
      subjects: [subActor("felint"), subProp("real-goods", [0, 0.5, 0], [1.6, 1.1, 0.8])],
      note: "Contrast beat: Felint walks up to a legitimate Minecraft shop stocked with real diamond swords and fresh baked bread!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.checklist, -1.4, 0, 1.1), on(PLACE.checklist, -0.85, 0, 0.3), t, 0, 1.35);
        return (
          <>
            <group key="felint" position={wf.position} rotation={[0, wf.moving ? wf.rotationY : 0.55, 0]}>
              <Felint animation={wf.moving ? "walk" : "wave"} animDistance={wf.animDistance} face="grin" time={t} />
            </group>
            <group key="real-goods" position={on(PLACE.checklist, 0.75, 0.8 + Math.sin(t * 4) * 0.1, -0.3)}>
              <DiamondSwordProp position={[-0.45, 0.2, 0]} rotation={[0, t * 2, 0]} scale={1.1} />
              <Bread position={[0.45, 0.1, 0]} />
            </group>
            <CompareChestPair position={on(PLACE.checklist, 0, 0, -2.0)} leftLabel="REAL SHOP" rightLabel="SCHEME" leftCount={5} rightCount={0} />
          </>
        );
      },
    },
    {
      cue: "4.or",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.05, 0.4), dist: 10.6, distTo: 9.2, fromYaw: -24, toYaw: 18, pitch: 12, fov: 48 }),
      zone: "checklist",
      look: "overworld-day",
      hud: { banner: { text: "OR ONLY RECRUITING FRIENDS?", color: "#ff5548" } },
      subjects: [subActor("sterling"), subActor("f1"), subActor("f2")],
      note: "Or do you ONLY win by dragging your own friends into paying Sterling's empty booth?",
      stage: (t) => (
        <>
          <group key="sterling" position={on(PLACE.checklist, 0, 0, -0.5)} rotation={[0, Math.sin(t * 3) * 0.2, 0]}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="point" face="grin" time={t} />
          </group>
          <group key="f1" position={on(PLACE.checklist, -1.25, 0, 0.9)} rotation={[0, 0.5, 0]}>
            <Official animation="lookAround" face="uneasy" time={t} />
          </group>
          <group key="f2" position={on(PLACE.checklist, 1.25, 0, 0.9)} rotation={[0, -0.5, 0]}>
            <Official animation="lookAround" face="uneasy" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "4.warn",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.15, 0.8), dist: 7.2, distTo: 6.0, fromYaw: 20, toYaw: -18, pitch: 8, fov: 46 }),
      zone: "checklist",
      look: "overworld-golden",
      hud: { banner: { text: "NO PRODUCT = YOU'RE THE PRODUCT!", color: "#ff4b3e" } },
      subjects: [subActor("felint")],
      note: "Mic-drop takeaway: Felint points straight at the viewer — without a real product, YOU are the product!",
      stage: (t) => (
        <group key="felint" position={on(PLACE.checklist, 0, 0, 0.8)} rotation={[0, Math.sin(t * 3) * 0.14, 0]}>
          <Felint animation="point" face="brave" time={t} />
        </group>
      ),
    },
    {
      cue: "4.comment",
      ...cam.sweep({ on: on(PLACE.checklist, 0, 1.1, 0.8), dist: 7.4, distTo: 6.2, fromYaw: -16, toYaw: 16, pitch: 8, fov: 46 }),
      zone: "checklist",
      look: "overworld-day",
      hud: { banner: { text: "EVER SPOTTED ONE? COMMENT!", color: "#ffd84d" } },
      subjects: [subActor("felint")],
      note: "Community engagement beat: Felint waves happily inviting viewers to comment if they've ever spotted one.",
      stage: (t) => (
        <group key="felint" position={on(PLACE.checklist, 0, 0, 0.8)} rotation={[0, Math.sin(t * 2.8) * 0.16, 0]}>
          <Felint animation="wave" face="grin" time={t} />
        </group>
      ),
    },
    {
      cue: "4.loop",
      ...LOOP_CAM,
      zone: "plaza",
      look: "overworld-day",
      subjects: LOOP_SUBJECTS,
      note: "EXACT SEAMLESS LOOP CLOSER: returns pixel-for-pixel to LOOP_CAM & loopClimaxStage as voice says 'Because the bottom always pays the top, and that is' -> 'Pyramid schemes, explained using Minecraft!'",
      stage: (t) => loopClimaxStage(t),
    },
  ],
});
