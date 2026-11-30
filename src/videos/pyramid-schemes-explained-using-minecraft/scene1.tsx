import type React from "react";
import {
  Chest,
  EmeraldFountain,
  EmeraldGem,
  EliteLead,
  Felint,
  FloatingNumber,
  Glow,
  GoldPyramid,
  LOOP_CAM,
  LOOP_SUBJECTS,
  Official,
  PLACE,
  Pickaxe,
  Puffs,
  ShopStall,
  cam,
  ease,
  loopClimaxStage,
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
 * Scene 1 (14 shots): Seamless Frame-0 Gold Pyramid Hook + Sterling's Booth + Felint's 5-Friend Recruit Bait.
 * Cues: 1.hook .. 2.join
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Sterling's Gold Booth",
  shots: [
    {
      cue: "1.hook",
      ...LOOP_CAM,
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "PYRAMID SCHEMES", color: "#ffd84d", sub: "EXPLAINED IN MINECRAFT" } },
      subjects: LOOP_SUBJECTS,
      note: "Exact Frame-0 seamless loop climax: towering Gold Pyramid in Spawn Plaza as Sterling showers in emeralds while Felint and bottom players feed emeralds upward!",
      stage: (t) => loopClimaxStage(t),
    },
    {
      cue: "1.top",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.45, -1.2), dist: 11.4, distTo: 10.0, fromYaw: 20, toYaw: -16, pitch: 12, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "TOP WINS · BOTTOM LOSES", color: "#ff5548" } },
      subjects: [subProp("gold-pyramid", [0, 1.0, 0], [2.7, 2.0, 2.7]), subActor("sterling", false), subActor("felint")],
      note: "Sterling cheers wildly at the glittering summit while Felint below slumps empty-handed.",
      stage: (t) => (
        <>
          <group key="gold-pyramid" position={on(PLACE.plaza, 0, 0, -2.0)}>
            <GoldPyramid tiers={4} collapse={0} />
          </group>
          <group key="sterling" position={on(PLACE.plaza, 0, 2.0, -2.0)} rotation={[0, Math.sin(t * 4) * 0.25, 0]}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="jump" face="laugh" time={t} />
          </group>
          <group key="felint" position={on(PLACE.plaza, -0.7, 0, 1.3)} rotation={[0, 0.35, 0]}>
            <Felint animation="cower" face="frown" time={t} />
          </group>
          <Official position={on(PLACE.plaza, 0.9, 0, 1.3)} rotationY={-0.35} animation="cower" face="uneasy" time={t} />
        </>
      ),
    },
    {
      cue: "1.booth",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.25, -1.2), dist: 9.6, distTo: 8.2, fromYaw: -28, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("sterling"), subProp("gold-stall", [0, 1.2, 0], [2.4, 2.4, 1.8])],
      note: "Meet Sterling in his flashy tycoon suit and gold crown striding out to unveil a glittering emerald booth in Spawn!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -0.9, 0, -0.7), on(PLACE.plaza, 0.2, 0, -0.4), t, 0, 1.5);
        return (
          <>
            <group key="gold-stall" position={on(PLACE.plaza, 0, 0, -2.6)}>
              <ShopStall price="50" t={t} showPickaxe={false} />
            </group>
            <group key="sterling" position={w.position} rotation={[0, w.moving ? w.rotationY : 0, 0]}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={t} />
            </group>
            <Glow position={on(PLACE.plaza, 0, 2.0, -2.2)} size={2.6} color="#ffe066" opacity={0.34} />
          </>
        );
      },
    },
    {
      cue: "1.offer",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.35, -1.6), dist: 9.4, distTo: 8.2, fromYaw: 18, toYaw: -16, pitch: 8, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "PAY 10 → WIN 50 EMERALDS!", color: "#4ce87a" } },
      subjects: [subActor("sterling"), subProp("offer-num", [0, 0, 0], [1.2, 0.8, 0.2])],
      note: "Sterling points enthusiastically at a giant glowing '10 → 50' emerald promise above his booth!",
      stage: (t) => (
        <>
          <ShopStall price="50" position={on(PLACE.plaza, 0, 0, -2.6)} t={t} showPickaxe={false} />
          <group key="sterling" position={on(PLACE.plaza, -0.75, 0, -0.7)} rotation={[0, 0.45, 0]}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="point" face="grin" time={t} />
          </group>
          <group key="offer-num" position={on(PLACE.plaza, 0.45, 1.85 + Math.sin(t * 5) * 0.12, -0.9)} scale={Math.max(0.4, pop(t, wordAt("1.offer", "fifty")))}>
            <FloatingNumber text="+50" color="#4ce87a" height={0.8} />
          </group>
        </>
      ),
    },
    {
      cue: "1.felint",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.05, 1.6), dist: 7.4, distTo: 6.2, fromYaw: -34, toYaw: -10, pitch: 8, fov: 46 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("felint")],
      note: "Meet Felint trudging up with his mining pickaxe, eyes lighting up at Sterling's easy-emerald pitch!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.plaza, -1.1, 0, 2.2), on(PLACE.plaza, 0.3, 0, 1.4), t, 0, 1.5);
        return (
          <group key="felint" position={w.position} rotation={[0, w.rotationY, 0]}>
            <Felint animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="smile" time={t} />
            <Pickaxe position={[0.42, 0.9, 0.3]} rotation={[0.4, 0, -0.25]} />
          </group>
        );
      },
    },
    {
      cue: "1.pay",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.05, -0.4), dist: 8.6, distTo: 7.4, fromYaw: 28, toYaw: -16, pitch: 12, fov: 46 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { counter: { from: 0, to: 10, prefix: "PAID: ", suffix: " EMERALDS", color: "#4ce87a", startAt: 0.15, dur: 1.0 } },
      subjects: [subActor("felint"), subProp("pay-chest", [0, 0.45, 0], [1.0, 0.9, 1.0])],
      note: "Felint drops 10 gleaming green emeralds straight into Sterling's open wooden chest!",
      stage: (t) => {
        const drop = ease(ramp(t, wordAt("1.pay", "drops") - 0.1, wordAt("1.pay", "chest") + 0.2));
        return (
          <>
            <group key="felint" position={on(PLACE.plaza, -0.95, 0, 0.1)} rotation={[0, 0.85, 0]}>
              <Felint animation="reach" face="grin" time={t} />
            </group>
            <group key="pay-chest" position={on(PLACE.plaza, 0.55, 0, -0.5)}>
              <Chest open={0.85} gold={drop} kind="emerald" />
            </group>
            <EmeraldGem position={on(PLACE.plaza, -0.3 + drop * 0.85, 1.25 + Math.sin(drop * Math.PI) * 0.55 - drop * 0.6, -0.2 - drop * 0.3)} rotationY={t * 5} />
          </>
        );
      },
    },
    {
      cue: "1.catch",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.0, -0.6), dist: 8.4, distTo: 7.2, fromYaw: -22, toYaw: 18, pitch: 10, fov: 46 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "ZERO SWORDS · ZERO BREAD!", color: "#ff5548" } },
      subjects: [subActor("sterling"), subActor("felint")],
      note: "The catch: Sterling shrugs casually with an empty chest — giving Felint zero swords, zero bread, zero items!",
      stage: (t) => (
        <>
          <group key="sterling" position={on(PLACE.plaza, 0.9, 0, -0.9)} rotation={[0, -0.65, 0]}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="lookAround" face="grin" time={t} />
          </group>
          <group key="felint" position={on(PLACE.plaza, -0.9, 0, -0.4)} rotation={[0, 0.65 + Math.sin(t * 3) * 0.14, 0]}>
            <Felint animation="lookAround" face="wow" time={t} />
          </group>
          <Chest position={on(PLACE.plaza, 0, 0, -1.6)} open={0.9} gold={0} />
        </>
      ),
    },
    {
      cue: "1.recruit",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.15, -0.8), dist: 8.2, distTo: 7.0, fromYaw: 20, toYaw: -20, pitch: 8, fov: 46 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "RECRUIT 5 FRIENDS (10 EACH)", color: "#ffd84d" } },
      subjects: [subActor("sterling"), subActor("felint")],
      note: "Sterling leans forward pointing eagerly: 'Just recruit 5 friends paying 10 emeralds each!'",
      stage: (t) => (
        <>
          <group key="sterling" position={on(PLACE.plaza, 0.85, 0, -1.0)} rotation={[0, -0.7 + Math.sin(t * 3) * 0.14, 0]}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" animation="point" face="grin" time={t} />
          </group>
          <group key="felint" position={on(PLACE.plaza, -0.85, 0, -0.5)} rotation={[0, 0.7, 0]}>
            <Felint animation="wave" face="smile" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "2.invite",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.05, 1.6), dist: 12.2, distTo: 10.6, fromYaw: -30, toYaw: 16, pitch: 14, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("felint"), subActor("fr1"), subActor("fr2")],
      note: "Felint sprints across Spawn Plaza recruiting five excited friends to follow him back to Sterling's booth!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.2, 0, 2.2), on(PLACE.plaza, 0.4, 0, 1.2), t, 0, 1.7);
        const w1 = moveBetween(on(PLACE.plaza, -2.0, 0, 3.0), on(PLACE.plaza, -0.6, 0, 2.0), t, 0.1, 1.75);
        const w2 = moveBetween(on(PLACE.plaza, -0.4, 0, 3.3), on(PLACE.plaza, 1.1, 0, 2.3), t, 0.1, 1.75);
        return (
          <>
            <group key="felint" position={wf.position} rotation={[0, wf.rotationY, 0]}>
              <Felint animation={wf.moving ? "run" : "wave"} animDistance={wf.animDistance} face="grin" time={t} />
            </group>
            <group key="fr1" position={w1.position} rotation={[0, w1.rotationY, 0]}>
              <Official animation={w1.moving ? "run" : "wave"} animDistance={w1.animDistance} face="smile" time={t} />
            </group>
            <group key="fr2" position={w2.position} rotation={[0, w2.rotationY, 0]}>
              <Official animation={w2.moving ? "run" : "wave"} animDistance={w2.animDistance} face="smile" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.fifty",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.1, -0.8), dist: 11.2, distTo: 9.8, fromYaw: 24, toYaw: -18, pitch: 12, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { counter: { from: 0, to: 50, suffix: " EMERALDS IN", color: "#4ce87a", startAt: 0.1, dur: 1.2 } },
      subjects: [subActor("sterling"), subActor("fr1"), subActor("fr2")],
      note: "All five friends step up to Sterling's booth tossing 50 sparkling emeralds straight into his hands!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.plaza, -1.0, 0, 1.0), on(PLACE.plaza, -0.75, 0, 0.1), t, 0, 1.3);
        const w2 = moveBetween(on(PLACE.plaza, 1.0, 0, 1.0), on(PLACE.plaza, 0.75, 0, 0.1), t, 0, 1.3);
        return (
          <>
            <group key="sterling" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 6)) * 0.22, -2.0)} rotation={[0, 0, 0]}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" animation="jump" face="laugh" time={t} />
            </group>
            <group key="fr1" position={w1.position} rotation={[0, w1.rotationY, 0]}>
              <Official animation={w1.moving ? "walk" : "reach"} animDistance={w1.animDistance} face="smile" time={t} />
            </group>
            <group key="fr2" position={w2.position} rotation={[0, w2.rotationY, 0]}>
              <Official animation={w2.moving ? "walk" : "reach"} animDistance={w2.animDistance} face="smile" time={t} />
            </group>
            <EmeraldFountain position={on(PLACE.plaza, 0, 1.1, -1.2)} t={t} count={16} spread={1.8} height={1.8} />
          </>
        );
      },
    },
    {
      cue: "2.split",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.05, -0.6), dist: 9.2, distTo: 8.0, fromYaw: -20, toYaw: 20, pitch: 10, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "STERLING: 25 · FELINT: 25", color: "#ffd84d" } },
      subjects: [subActor("sterling"), subActor("felint")],
      note: "Sterling steps across to slide 25 sparkling emeralds into Felint's hands!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.plaza, 1.1, 0, -1.1), on(PLACE.plaza, 0.7, 0, -0.6), t, 0, 1.1);
        const give = ease(ramp(t, wordAt("2.split", "gives") - 0.1, wordAt("2.split", "twenty") + 0.3));
        return (
          <>
            <group key="sterling" position={ws.position} rotation={[0, ws.moving ? ws.rotationY : -0.8, 0]}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" animation={ws.moving ? "walk" : "reach"} animDistance={ws.animDistance} face="grin" time={t} />
            </group>
            <group key="felint" position={on(PLACE.plaza, -0.95, 0, -0.5)} rotation={[0, 0.8, 0]}>
              <Felint animation="reach" face="grin" time={t} />
            </group>
            <EmeraldGem position={on(PLACE.plaza, 0.45 - give * 1.0, 1.25 + Math.sin(give * Math.PI) * 0.4, -0.6)} rotationY={t * 4} scale={1.3} />
          </>
        );
      },
    },
    {
      cue: "2.win",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.15, 0.6), dist: 7.4, distTo: 6.2, fromYaw: 24, toYaw: -18, pitch: 8, fov: 46 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { counter: { from: 10, to: 25, prefix: "FELINT: ", suffix: " EMERALDS!", color: "#4ce87a", startAt: 0.1, dur: 1.0 } },
      subjects: [subActor("felint")],
      note: "Felint jumps for joy under an emerald sparkle shower — 10 emeralds just became 25!",
      stage: (t) => (
        <>
          <group key="felint" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 7)) * 0.35, 0.6)} rotation={[0, Math.sin(t * 3) * 0.2, 0]}>
            <Felint animation="jump" face="laugh" time={t} />
          </group>
          <EmeraldFountain position={on(PLACE.plaza, 0, 1.6, 0.6)} t={t} count={14} spread={1.6} height={1.8} />
        </>
      ),
    },
    {
      cue: "2.real",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.1, 1.2), dist: 11.4, distTo: 10.0, fromYaw: -28, toYaw: 16, pitch: 12, fov: 48 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("felint"), subActor("t1"), subActor("t2")],
      note: "Word spreads fast — townsfolk crowd around cheering Felint thinking this shortcut actually works!",
      stage: (t) => (
        <>
          <group key="felint" position={on(PLACE.plaza, 0, 0, 1.0)} rotation={[0, Math.sin(t * 3) * 0.2, 0]}>
            <Felint animation="wave" face="grin" time={t} />
          </group>
          <group key="t1" position={on(PLACE.plaza, -1.3, 0, 1.5)} rotation={[0, 0.6, 0]}>
            <Official animation="jump" face="wow" time={t} />
          </group>
          <group key="t2" position={on(PLACE.plaza, 1.3, 0, 1.5)} rotation={[0, -0.6, 0]}>
            <Official animation="jump" face="grin" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "2.join",
      ...cam.sweep({ on: on(PLACE.plaza, 0, 1.1, 1.4), dist: 11.8, distTo: 10.2, fromYaw: 32, toYaw: -18, pitch: 14, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("r1"), subActor("r2"), subActor("r3")],
      note: "A whole fresh row of hopeful players sprints forward waving emeralds to copy Felint!",
      stage: (t) => {
        const m1 = moveBetween(on(PLACE.plaza, -1.35, 0, 3.0), on(PLACE.plaza, -1.2, 0, 0.2), t, 0, 1.6);
        const m2 = moveBetween(on(PLACE.plaza, 0.0, 0, 3.3), on(PLACE.plaza, 0.0, 0, 0.5), t, 0.05, 1.65);
        const m3 = moveBetween(on(PLACE.plaza, 1.35, 0, 3.0), on(PLACE.plaza, 1.2, 0, 0.2), t, 0.1, 1.7);
        return (
          <>
            <group key="r1" position={m1.position} rotation={[0, m1.rotationY, 0]}>
              <Official animation={m1.moving ? "run" : "reach"} animDistance={m1.animDistance} face="grin" time={t} />
            </group>
            <group key="r2" position={m2.position} rotation={[0, m2.rotationY, 0]}>
              <Official animation={m2.moving ? "run" : "reach"} animDistance={m2.animDistance} face="grin" time={t} />
            </group>
            <group key="r3" position={m3.position} rotation={[0, m3.rotationY, 0]}>
              <Official animation={m3.moving ? "run" : "reach"} animDistance={m3.animDistance} face="grin" time={t} />
            </group>
          </>
        );
      },
    },
  ],
});
