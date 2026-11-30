import type React from "react";
import {
  Arrow,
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
 * Film 3 Scene 1 (14 shots): Seamless Colosseum Gold Pyramid Hook + Sterling's Gold Booth + Felint Buys In + Recruits 5 Distinct Friends!
 * Cues: 1.hook .. 2.join
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Easy Emerald Shortcut",
  shots: [
    {
      cue: "1.hook",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.75, 0.4), dist: 8.4, distTo: 7.6, fromYaw: -14, toYaw: 12, pitch: 12, fov: 54 }),
      zone: "colosseum",
      look: "overworld-day",
      hud: { banner: { text: "PYRAMID SCHEMES IN MINECRAFT", color: "#ffd84d" } },
      subjects: [subProp("hook-pyramid", [0, 1.05, 0], [3.1, 2.1, 3.1]), subActor("sterling"), subActor("felint")],
      note: "Iconic Frame-0 loop opener inside the sunlit Stonebrick Colosseum: Sterling stands crowned atop the gleaming 4-tier Gold Pyramid collecting emeralds passed upward by Felint and friends!",
      stage: (t) => {
        const rise = (t * 0.85) % 1;
        return (
          <>
            <group key="hook-pyramid" position={on(PLACE.colosseum, 0, 0, 0)}>
              <GoldPyramid tiers={4} highlightTier={3} />
            </group>
            <group key="sterling" position={on(PLACE.colosseum, 0, 2.08, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.1} animation="wave" face="grin" time={t}>
                <Emerald position={[0, 0.08, 0.14]} scale={0.95} spin={t * 3} />
              </EliteLead>
            </group>
            <group key="felint" position={on(PLACE.colosseum, -0.85, 0, 2.15)}>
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
    {
      cue: "1.top",
      ...cam.sweep({ on: on(PLACE.colosseum, 0, 1.75, 0.6), dist: 10.6, distTo: 9.4, fromYaw: 24, toYaw: -12, pitch: 14, fov: 50 }),
      zone: "colosseum",
      look: "overworld-day",
      subjects: [subActor("top-sterling"), subActor("low-a"), subActor("low-b")],
      note: "Clear visual contrast: Sterling cheers showered in glowing green emeralds atop the golden steps while citizens below hold empty hands!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.colosseum, -0.95, 0, 2.0), on(PLACE.colosseum, -0.75, 0, 2.45), t, 0, 1.4);
        const w2 = moveBetween(on(PLACE.colosseum, 0.95, 0, 2.0), on(PLACE.colosseum, 0.75, 0, 2.45), t, 0, 1.4);
        return (
          <>
            <GoldPyramid position={on(PLACE.colosseum, 0, 0, 0)} tiers={4} highlightTier={3} />
            <group key="top-sterling" position={on(PLACE.colosseum, 0, 2.08, 0)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.15} animation="jump" face="laugh" time={t} />
              <EmeraldStack position={[0.6, 0, 0.15]} count={6} scale={0.85} />
            </group>
            <group key="low-a" position={w1.position}>
              <CitizenLead variant="alex" rotationY={w1.moving ? w1.rotationY : 0.3} animation={w1.moving ? "walk" : "cower"} animDistance={w1.animDistance} face="sad" time={t} />
            </group>
            <group key="low-b" position={w2.position}>
              <CitizenLead variant="builder" rotationY={w2.moving ? w2.rotationY : -0.3} animation={w2.moving ? "walk" : "cower"} animDistance={w2.animDistance} face="frown" time={t} phase={0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.booth",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.5, -4.4), dist: 9.8, distTo: 8.2, fromYaw: -20, toYaw: 16, pitch: 9, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { clock: "SPAWN BOULEVARD" },
      subjects: [subActor("sterling-booth")],
      note: "Cut to the sunlit Emerald City Boulevard: Sterling strides proudly forward beside his gleaming gold booth gesturing to his stacks of emeralds!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, -0.5, 0, -4.2), on(PLACE.city, 0, 0, -3.4), t, 0, 1.4);
        return (
          <group key="sterling-booth" position={w.position}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={w.moving ? w.rotationY : 0.15} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={t} />
          </group>
        );
      },
    },
    {
      cue: "1.offer",
      ...cam.sweep({ on: on(PLACE.city, 0, 2.35, -4.5), dist: 6.4, distTo: 5.2, fromYaw: 24, toYaw: -12, pitch: -4, fov: 46 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "PAY 10 → WIN 50 EMERALDS!", color: "#4ce87a" } },
      subjects: [subProp("offer-gems", [0, 0.35, 0], [1.4, 0.9, 0.7])],
      note: "Dynamic upward push past Sterling's gleaming emerald stacks up to his dazzling gold awning promising fifty emeralds for ten down!",
      stage: (t) => (
        <group key="offer-gems" position={on(PLACE.city, 0, 1.38 + Math.sin(t * 4) * 0.08, -5.2)}>
          <EmeraldStack position={[0, 0, 0]} count={8} scale={1.1} />
        </group>
      ),
    },
    {
      cue: "1.felint",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.15, 2.2), dist: 8.6, distTo: 7.4, fromYaw: -22, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("felint-walk")],
      note: "Meet Felint walking briskly forward down the sunny cottage-lined boulevard holding a green emerald after a long week of mining!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, -0.8, 0, 0.4), on(PLACE.city, 0.1, 0, 3.2), t, 0, 1.85);
        return (
          <group key="felint-walk" position={w.position}>
            <Felint rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="smile" time={t}>
              <Emerald position={[0, 0.05, 0.14]} scale={0.75} spin={t * 2} />
            </Felint>
          </group>
        );
      },
    },
    {
      cue: "1.pay",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.1, -3.2), dist: 9.0, distTo: 7.6, fromYaw: 28, toYaw: -14, pitch: 12, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "-10 EMERALDS PAID IN", color: "#ff9f43" } },
      subjects: [subActor("felint-pay"), subProp("pay-chest", [0, 0.45, 0], [0.95, 0.95, 0.95])],
      note: "Felint steps up tossing his ten hard-earned green emeralds smoothly into Sterling's open wooden booth chest!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.city, -1.1, 0, -3.6), on(PLACE.city, -0.75, 0, -2.8), t, 0, 1.15);
        const drop = ease(ramp(t, wordAt("1.pay", "drops") - 0.1, wordAt("1.pay", "chest") + 0.2));
        return (
          <>
            <group key="felint-pay" position={wf.position}>
              <Felint rotationY={wf.moving ? wf.rotationY : 0.75} animation={wf.moving ? "walk" : "reach"} animDistance={wf.animDistance} face="smile" time={t} />
            </group>
            <group key="pay-chest" position={on(PLACE.city, 0.65, 0, -3.1)}>
              <OpeningChest rotationY={-0.35} open={0.9} contents="gold" />
            </group>
            <Emerald position={on(PLACE.city, -0.35 + drop * 1.0, 1.2 + Math.sin(drop * Math.PI) * 0.65 - drop * 0.55, -2.95)} scale={0.95} spin={t * 6} />
          </>
        );
      },
    },
    {
      cue: "1.catch",
      ...cam.sweep({ on: on(PLACE.workshop, -0.2, 1.2, -1.8), dist: 9.8, distTo: 8.6, fromYaw: -20, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "warm-room",
      hud: { banner: { text: "ZERO SWORDS · ZERO BREAD!", color: "#ff5548" } },
      subjects: [subActor("felint-catch"), subProp("catch-items", [0, 0.5, 0], [1.6, 1.0, 0.8])],
      note: "Sharp visual contrast in the workshop: Felint looks baffled as a real Iron Sword & warm Bread Loaf shrink away to nothing!",
      stage: (t) => {
        const shrink = 1 - ease(ramp(t, wordAt("1.catch", "zero") - 0.1, wordAt("1.catch", "bread") + 0.2)) * 0.52;
        return (
          <>
            <group key="felint-catch" position={on(PLACE.workshop, -1.1, Math.sin(t * 2.5) * 0.015, -1.6)}>
              <Felint rotationY={0.45} animation="lookAround" face="wow" time={t} />
            </group>
            <group key="catch-items" position={on(PLACE.workshop, 0.95, 0.85, -1.8)} scale={shrink}>
              <IronSwordProp position={[-0.45, 0, 0]} rotation={[0, t * 2, 0.2]} scale={1.15} />
              <BreadLoafProp position={[0.45, 0.25, 0]} rotation={[0, -t * 2, 0]} scale={1.25} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.recruit",
      ...cam.front({ actor: on(PLACE.city, 0, 0, -2.8), facing: 0, dist: 6.4, to: 5.2, side: 26, pitch: 8, fov: 46 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "RECRUIT 5 FRIENDS PAYING 10!", color: "#ffd84d" } },
      subjects: [subActor("sterling-pitch")],
      note: "Slick promoter pitch: Sterling steps forward flashing a wide grin and pointing confidently with his golden pitch!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, 0.3, 0, -3.6), on(PLACE.city, 0, 0, -2.7), t, 0, 1.3);
        return (
          <group key="sterling-pitch" position={w.position}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.12} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="grin" time={t} />
          </group>
        );
      },
    },
    {
      cue: "2.invite",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.15, 2.8), dist: 11.4, distTo: 9.8, fromYaw: -20, toYaw: 16, pitch: 11, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("felint-run"), subActor("f1"), subActor("f2")],
      note: "Energetic recruitment sprint down the boulevard: Felint runs ahead eagerly waving five distinct citizens (sam, alex, maya, builder) right behind him!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.city, 0, 0, 0.4), on(PLACE.city, 0, 0, 3.8), t, 0, 1.9);
        const w1 = moveBetween(on(PLACE.city, -1.2, 0, -0.4), on(PLACE.city, -1.0, 0, 3.0), t, 0.08, 1.9);
        const w2 = moveBetween(on(PLACE.city, 1.2, 0, -0.4), on(PLACE.city, 1.0, 0, 3.0), t, 0.1, 1.9);
        const w3 = moveBetween(on(PLACE.city, -1.8, 0, -1.4), on(PLACE.city, -1.5, 0, 2.0), t, 0.12, 1.95);
        const w4 = moveBetween(on(PLACE.city, 1.8, 0, -1.4), on(PLACE.city, 1.5, 0, 2.0), t, 0.14, 1.95);
        return (
          <>
            <group key="felint-run" position={wf.position}>
              <Felint rotationY={wf.rotationY} animation={wf.moving ? "run" : "wave"} animDistance={wf.animDistance} face="grin" time={t} />
            </group>
            <group key="f1" position={w1.position}>
              <CitizenLead variant="sam" rotationY={w1.rotationY} animation={w1.moving ? "run" : "idle"} animDistance={w1.animDistance} face="smile" time={t} phase={0.2} />
            </group>
            <group key="f2" position={w2.position}>
              <CitizenLead variant="maya" rotationY={w2.rotationY} animation={w2.moving ? "run" : "idle"} animDistance={w2.animDistance} face="grin" time={t} phase={0.5} />
            </group>
            <CitizenLead variant="alex" position={w3.position} rotationY={w3.rotationY} animation={w3.moving ? "run" : "idle"} animDistance={w3.animDistance} face="smile" time={t} phase={0.8} />
            <CitizenLead variant="builder" position={w4.position} rotationY={w4.rotationY} animation={w4.moving ? "run" : "idle"} animDistance={w4.animDistance} face="smile" time={t} phase={1.1} />
          </>
        );
      },
    },
    {
      cue: "2.fifty",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.2, -3.2), dist: 10.6, distTo: 9.0, fromYaw: 28, toYaw: -14, pitch: 12, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "5 FRIENDS × 10 = 50 EMERALDS!", color: "#4ce87a" } },
      subjects: [subProp("fifty-stack", [0, 0.45, 0], [1.4, 1.0, 1.0]), subActor("p-a"), subActor("p-b")],
      note: "Five distinct friends step up to Sterling's booth stacking fifty shining green emeralds onto the counter!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.city, -1.4, 0, -3.8), on(PLACE.city, -1.1, 0, -2.8), t, 0, 1.35);
        const w2 = moveBetween(on(PLACE.city, 1.4, 0, -3.8), on(PLACE.city, 1.1, 0, -2.8), t, 0, 1.35);
        const grow = 0.4 + 0.7 * ease(ramp(t, 0.1, 1.3));
        return (
          <>
            <group key="fifty-stack" position={on(PLACE.city, 0, 0.1, -3.2)} scale={grow}>
              <EmeraldStack count={10} scale={1.15} />
            </group>
            <group key="p-a" position={w1.position}>
              <CitizenLead variant="sam" rotationY={w1.moving ? w1.rotationY : 0.6} animation={w1.moving ? "walk" : "reach"} animDistance={w1.animDistance} face="smile" time={t} />
            </group>
            <group key="p-b" position={w2.position}>
              <CitizenLead variant="maya" rotationY={w2.moving ? w2.rotationY : -0.6} animation={w2.moving ? "walk" : "reach"} animDistance={w2.animDistance} face="smile" time={t} phase={0.5} />
            </group>
            <CitizenLead variant="alex" position={on(PLACE.city, -2.0, 0, -1.9)} rotationY={0.7} animation="idle" face="smile" time={t} />
            <CitizenLead variant="builder" position={on(PLACE.city, 2.0, 0, -1.9)} rotationY={-0.7} animation="idle" face="smile" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.split",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.2, -2.4), dist: 9.8, distTo: 8.4, fromYaw: -26, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "STERLING: 25 · FELINT: 25", color: "#ffd84d" } },
      subjects: [subActor("st-split"), subActor("fl-split")],
      note: "The 50-emerald pot splits clean down the middle: Sterling slides 25 to himself and tosses 25 smiling to Felint!",
      stage: (t) => {
        const sp = ease(ramp(t, wordAt("2.split", "keeps") - 0.1, wordAt("2.split", "gives") + 0.35));
        return (
          <>
            <group key="st-split" position={on(PLACE.city, -1.1, Math.sin(t * 3) * 0.02, -2.4)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.55} animation="reach" face="grin" time={t} />
            </group>
            <group key="fl-split" position={on(PLACE.city, 1.1, Math.sin(t * 3 + 1) * 0.02, -2.4)}>
              <Felint rotationY={-0.55} animation="wave" face="grin" time={t} />
            </group>
            <EmeraldStack position={on(PLACE.city, -0.25 - sp * 0.7, 1.1, -1.9)} count={5} scale={0.95} />
            <EmeraldStack position={on(PLACE.city, 0.25 + sp * 0.7, 1.1, -1.9)} count={5} scale={0.95} />
          </>
        );
      },
    },
    {
      cue: "2.win",
      ...cam.front({ actor: on(PLACE.city, 0, 0, 1.4), facing: 0, dist: 6.2, to: 5.0, side: -22, pitch: 8, fov: 46 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "10 → 25 EMERALDS! (+150%)", color: "#4ce87a" } },
      subjects: [subActor("felint-win")],
      note: "Felint jumps high cheering in triumph as a rising bright green 3D Arrow shoots up right beside his stack of 25 emeralds!",
      stage: (t) => {
        const k = ease(ramp(t, 0.1, 1.1));
        return (
          <>
            <group key="felint-win" position={on(PLACE.city, -0.35, Math.abs(Math.sin(t * 6)) * 0.32, 1.4)}>
              <Felint rotationY={0.18} animation="jump" face="laugh" time={t}>
                <Emerald position={[0, 0.08, 0.14]} scale={0.85} spin={t * 4} />
              </Felint>
            </group>
            <Arrow position={on(PLACE.city, 0.85, 0.2, 1.4)} dir="up" length={2.2} grow={k} color="#4ce87a" />
          </>
        );
      },
    },
    {
      cue: "2.real",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.2, 3.4), dist: 11.0, distTo: 9.4, fromYaw: 24, toYaw: -16, pitch: 11, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("t1"), subActor("t2"), subActor("t3")],
      note: "Word spreads fast across the sunny street: distinct townspeople perk up pointing eagerly at Felint's apparent easy profit!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.city, -1.3, 0, 2.2), on(PLACE.city, -1.0, 0, 3.8), t, 0, 1.5);
        const w2 = moveBetween(on(PLACE.city, 0, 0, 2.0), on(PLACE.city, 0, 0, 3.6), t, 0.08, 1.55);
        const w3 = moveBetween(on(PLACE.city, 1.3, 0, 2.2), on(PLACE.city, 1.0, 0, 3.8), t, 0.12, 1.6);
        return (
          <>
            <group key="t1" position={w1.position}>
              <CitizenLead variant="alex" rotationY={w1.rotationY} animation={w1.moving ? "walk" : "point"} animDistance={w1.animDistance} face="wow" time={t} />
            </group>
            <group key="t2" position={w2.position}>
              <CitizenLead variant="maya" rotationY={w2.rotationY} animation={w2.moving ? "walk" : "wave"} animDistance={w2.animDistance} face="grin" time={t} phase={0.4} />
            </group>
            <group key="t3" position={w3.position}>
              <CitizenLead variant="builder" rotationY={w3.rotationY} animation={w3.moving ? "walk" : "jump"} animDistance={w3.animDistance} face="grin" time={t} phase={0.8} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.join",
      ...cam.sweep({ on: on(PLACE.city, 0, 1.2, 3.0), dist: 11.4, distTo: 9.8, fromYaw: -22, toYaw: 16, pitch: 12, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("j1"), subActor("j2"), subActor("j3")],
      note: "Gold-rush stampede! The next wave of distinct citizens sprints forward down the boulevard waving emeralds hoping to copy Felint!",
      stage: (t) => {
        const positions = [
          [-1.2, 0.6, -1.0, 4.0],
          [0, 0.2, 0, 3.6],
          [1.2, 0.8, 1.0, 4.2],
          [-2.0, -0.6, -1.7, 2.6],
          [2.0, -0.4, 1.7, 2.8],
        ];
        return (
          <>
            {positions.map(([x0, z0, x1, z1], i) => {
              const w = moveBetween(on(PLACE.city, x0!, 0, z0!), on(PLACE.city, x1!, 0, z1!), t, i * 0.05, 1.85);
              return (
                <group key={i === 0 ? "j1" : i === 1 ? "j2" : i === 2 ? "j3" : `jr_${i}`} position={w.position}>
                  <CitizenLead variant={VARIANTS[i % VARIANTS.length]} rotationY={w.rotationY} animation={w.moving ? "run" : "wave"} animDistance={w.animDistance} face="grin" time={t} phase={i * 0.4} />
                </group>
              );
            })}
          </>
        );
      },
    },
  ],
});
