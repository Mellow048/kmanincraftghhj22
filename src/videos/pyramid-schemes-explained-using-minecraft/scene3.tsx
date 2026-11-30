import type React from "react";
import {
  BarChart,
  BreadLoafProp,
  CitizenLead,
  CoinPile,
  CompareChestPair,
  EliteLead,
  Felint,
  GoldPyramid,
  HeldBreadLoaf,
  HeldIronSword,
  IngotStack,
  IronSwordProp,
  OpeningChest,
  PLACE,
  Puffs,
  ShopStall,
  StoneBillboard,
  cam,
  ease,
  faceTo,
  fastClock,
  moveBetween,
  on,
  openChestPose,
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
 * Film 3 Scene 3 (14 cues -> 24 visceral collapse & real-world takeaway sub-cuts!):
 * - Physical two-handed empty-chest opening (`3.empty`, ZERO self-opening lid!)
 * - 2-CUT MASSIVE PYRAMID COLLAPSE WITH EARTHQUAKE TREMOR & FLYING GOLD DEBRIS (`3.stamp`)!
 * - 80% Loser stat punch + Smug Sterling poofing offline with gold vault + Real-product checklist + Seamless loop!
 * Cues: 3.stop .. 4.loop
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "The Collapse & The Rule",
  shots: [
    // ---- 3.stop (2.03s) -> 2 eerie quiet morning cuts: zero new recruits arrive! ----
    {
      cue: "3.stop",
      ...cam.push({ on: on(PLACE.city, 0, 1.1, -1.6), dist: 10.6, to: 9.0, yaw: 14, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-night",
      hud: { clock: "NEXT MORNING · ZERO NEWCOMERS" },
      subjects: [subActor("felint-wait-m")],
      note: "Eerie silence: Felint paces looking left and right across the deserted square — nobody new walks up to join!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, -0.9, 0, -1.8), on(PLACE.city, 0.3, 0, -1.4), t, 0, 0.95);
        return (
          <>
            <group key="felint-wait-m" position={w.position}>
              <Felint showNameTag rotationY={w.moving ? w.rotationY : 0.14} animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance * 1.1} face="uneasy" time={fastClock(t, 1.8)} />
            </group>
            <Puffs position={on(PLACE.city, -1.8 + t * 2.2, 0.25, -0.4)} color="#9aa4b2" count={6} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "3.stop",
      cut: 1.02,
      ...cam.front({ actor: on(PLACE.city, 0.3, 0, -1.4), facing: 0.14, dist: 6.0, to: 5.1, side: -16, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-night",
      subjects: [subActor("felint-dread")],
      note: "Tense close-up: Felint freezes with sinking dread realizing recruitment has hit a dead wall!",
      stage: (t) => (
        <group key="felint-dread" position={on(PLACE.city, 0.3, Math.sin(t * 3) * 0.03, -1.4)}>
          <Felint showNameTag rotationY={0.14} animation="lookAround" face="scared" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 3.empty (2.57s) -> 2 PHYSICAL EMPTY-CHEST CUTS (ZERO SELF-OPENING LID!) ----
    {
      cue: "3.empty",
      ...cam.push({ on: on(PLACE.city, 0, 1.05, 0.2), dist: 9.2, to: 7.8, yaw: -32, pitch: 11, fov: 48 }),
      zone: "city",
      look: "overworld-night",
      hud: { banner: { text: "0 EMERALDS INSIDE!!", color: "#ff443a" } },
      subjects: [subActor("open-a"), subProp("empty-chest-a", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "Cut 1 (Physical lid-lift!): Bottom-row citizens lean forward gripping oak chest latches (`openChestPose`) flinging them open!",
      stage: (t) => {
        const chestPos = on(PLACE.city, 0.0, 0, -0.4);
        const actorPos = on(PLACE.city, -0.1, 0, 0.72);
        const p = ramp(t, 0.05, 1.15);
        const openAmt = ease(ramp(p, 0.35, 0.92));
        return (
          <>
            <group key="open-a" position={actorPos}>
              <CitizenLead variant="sam" rotationY={faceTo(actorPos, chestPos)} pose={openChestPose(p)} face="wow" />
            </group>
            <group key="empty-chest-a" position={chestPos}>
              <OpeningChest open={openAmt} />
            </group>
            <CitizenLead variant="maya" position={on(PLACE.city, 1.5, 0, 0.6)} rotationY={-0.6} animation="panic" face="fear" time={fastClock(t, 2.2)} />
          </>
        );
      },
    },
    {
      cue: "3.empty",
      cut: 1.28,
      ...cam.push({ on: on(PLACE.city, 0, 1.0, 0.1), dist: 8.2, to: 7.0, yaw: 18, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "city",
      look: "overworld-night",
      subjects: [subActor("empty-recoil"), subProp("empty-chest-b", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "Cut 2: Grey cobweb dust puffs out of the bone-empty oak chest as citizens stagger back in shockRecoilPose!",
      stage: (t) => (
        <>
          <group key="empty-chest-b" position={on(PLACE.city, -0.5, Math.sin(t * 8) * 0.03, -0.4)}>
            <OpeningChest open={1} />
          </group>
          <group key="empty-recoil" position={on(PLACE.city, 0.7, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.14, 0.55)}>
            <CitizenLead variant="sam" rotationY={-0.55} pose={shockRecoilPose(t * 1.8)} face="fear" />
          </group>
          <Puffs position={on(PLACE.city, -0.5, 0.95, -0.4)} color="#9aa4b2" count={12} size={0.2} />
        </>
      ),
    },

    // ---- 3.stamp (2.63s!) -> 2 MASSIVE EARTHQUAKE PYRAMID COLLAPSE CUTS! ----
    {
      cue: "3.stamp",
      ...cam.push({ on: on(PLACE.city, 0, 1.35, 0.6), dist: 11.8, to: 10.2, yaw: -16, pitch: 10, fov: 50 }),
      zone: "city",
      look: "overworld-night",
      hud: { banner: { text: "CRACK... COLLAPSE!!", color: "#ff443a" } },
      impacts: [
        { at: 0.25, amp: 0.18, dur: 0.24 },
        { at: 0.85, amp: 0.22, dur: 0.28 },
      ],
      subjects: [subProp("pyr-crack", [0, 1.0, 0], [3.1, 2.2, 3.1]), subActor("flee-a")],
      note: "Cut 1: Violent tremor! Golden pyramid begins fracturing and sliding apart while terrified citizens sprint away!",
      stage: (t) => {
        const col = ease(ramp(t, 0.12, 1.25)) * 0.45;
        const f1 = moveBetween(on(PLACE.city, -1.6, 0, 1.6), on(PLACE.city, -2.2, 0, 3.4), t, 0, 1.25);
        const f2 = moveBetween(on(PLACE.city, 1.6, 0, 1.6), on(PLACE.city, 2.2, 0, 3.4), t, 0, 1.25);
        return (
          <>
            <group key="pyr-crack" position={on(PLACE.city, Math.sin(t * 36) * 0.08, 0, 0.4)}>
              <GoldPyramid tiers={4} collapse={col} />
            </group>
            <group key="flee-a" position={f1.position}>
              <CitizenLead variant="alex" rotationY={f1.rotationY} animation={f1.moving ? "run" : "cower"} animDistance={f1.animDistance * 1.3} face="fear" time={fastClock(t, 2.4)} />
            </group>
            <CitizenLead variant="maya" position={f2.position} rotationY={f2.rotationY} animation={f2.moving ? "run" : "cower"} animDistance={f2.animDistance * 1.3} face="scared" time={fastClock(t, 2.4, 0.4)} />
            <Puffs position={on(PLACE.city, 0, 1.4, 0.4)} color="#ffd24a" count={14} size={0.28} />
          </>
        );
      },
    },
    {
      cue: "3.stamp",
      cut: 1.32,
      ...cam.push({ on: on(PLACE.city, 0, 1.1, 0.5), dist: 11.4, to: 9.8, yaw: 18, pitch: 12, fov: 50, ease: "outExpo" }),
      zone: "city",
      look: "overworld-night",
      hud: { banner: { text: "SCHEME CRASHED FLAT!", color: "#ff443a" } },
      impacts: [{ at: 0.16, amp: 0.26, dur: 0.34 }],
      subjects: [subProp("pyr-crash", [0, 0.85, 0], [3.2, 1.8, 3.2])],
      note: "Cut 2: KABOOM!! Entire gold pyramid tumbles completely flat hurling golden debris cubes & huge dust shockwaves!",
      stage: (t) => {
        const col = 0.45 + ease(ramp(t, 0, 0.72)) * 0.55;
        return (
          <>
            <group key="pyr-crash" position={on(PLACE.city, 0, 0, 0.4)}>
              <GoldPyramid tiers={4} collapse={col} />
            </group>
            <Puffs position={on(PLACE.city, 0, 1.1, 0.4)} color="#ffd24a" count={20} size={0.32} />
            <Puffs position={on(PLACE.city, 0, 0.6, 0.8)} color="#c4ccd6" count={16} size={0.28} />
          </>
        );
      },
    },

    // ---- 3.eighty (1.57s) -> stark 80% LOSERS data punch! ----
    {
      cue: "3.eighty",
      ...cam.push({ on: on(PLACE.city, 0, 1.3, 0.4), dist: 12.2, to: 10.6, yaw: -14, pitch: 11, fov: 50, ease: "outExpo" }),
      zone: "city",
      look: "overworld-night",
      hud: { banner: { text: "80%+ LOSE THEIR MONEY!", color: "#ff443a" } },
      subjects: [subProp("chart-80", [0, 1.2, 0], [2.4, 2.4, 1.0]), subActor("slump-a")],
      note: "Stark visual stat: towering crimson 80% bar dwarfs the tiny winner slice while slumped citizens stand defeated!",
      stage: (t) => (
        <>
          <group key="chart-80" position={on(PLACE.city, 0.7, Math.sin(t * 5) * 0.04, -0.4)}>
            <BarChart values={[0.55, 2.9]} labels={["WIN", "80%+ LOSE"]} colors={["#4ce87a", "#ff3630"]} grow={ease(ramp(t, 0, 0.55))} />
          </group>
          <group key="slump-a" position={on(PLACE.city, -1.45, Math.sin(t * 2.5) * 0.03, 1.1)}>
            <CitizenLead variant="builder" rotationY={0.3} pose={sadPose(t)} face="sad" />
          </group>
          <CitizenLead variant="sam" position={on(PLACE.city, -2.35, 0, 0.5)} rotationY={0.5} pose={sadPose(t + 0.8)} face="sad" />
        </>
      ),
    },

    // ---- 3.gone (1.73s) -> smug Sterling poofing offline beside towering gold vault! ----
    {
      cue: "3.gone",
      ...cam.push({ on: on(PLACE.city, 0, 1.25, -4.2), dist: 8.6, to: 7.4, yaw: 18, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "city",
      look: "overworld-night",
      hud: { banner: { text: "STERLING LOGGED OFF!", color: "#ffd84d" } },
      subjects: [subProp("gold-vault", [0, 0.65, 0], [1.6, 1.3, 1.2])],
      note: "Villain escape: Sterling laughs waving beside gleaming stacks of gold ingots then poofs offline in golden smoke!",
      stage: (t) => {
        const gone = t >= 1.12;
        return (
          <>
            <group key="gold-vault" position={on(PLACE.city, -0.7, Math.sin(t * 4) * 0.03, -4.3)}>
              <IngotStack scale={1.3} />
              <CoinPile position={[0.75, 0, 0.35]} count={18} />
            </group>
            {!gone ? (
              <group position={on(PLACE.city, 0.8, Math.abs(Math.sin(t * 7)) * 0.14, -4.3)} scale={1 - ramp(t, 0.85, 1.12) * 0.35}>
                <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={-0.25} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
              </group>
            ) : null}
            {gone ? <Puffs position={on(PLACE.city, 0.8, 1.1, -4.3)} color="#ffd84d" count={16} size={0.26} /> : null}
          </>
        );
      },
    },

    // ---- 4.trap (1.67s) -> reflective walkout by Felint ----
    {
      cue: "4.trap",
      ...cam.push({ on: on(PLACE.workshop, 0, 1.1, 0.6), dist: 8.0, to: 6.8, yaw: -16, pitch: 9, fov: 48 }),
      zone: "workshop",
      look: "overworld-day",
      subjects: [subActor("felint-trap")],
      note: "Bright lesson transition: Felint strides forward across the workshop shaking his head over the shortcut trap!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.workshop, -0.5, 0, -1.2), on(PLACE.workshop, 0, 0, 1.6), t, 0, 1.55);
        return (
          <group key="felint-trap" position={w.position}>
            <Felint showNameTag rotationY={w.rotationY} animation={w.moving ? "walk" : "shrug"} animDistance={w.animDistance * 1.15} face="uneasy" time={fastClock(t, 1.9)} />
          </group>
        );
      },
    },

    // ---- 4.check (2.47s) -> 2 crisp red-flag checklist cuts! ----
    {
      cue: "4.check",
      ...cam.push({ on: on(PLACE.workshop, 0, 1.25, 0.2), dist: 8.6, to: 7.4, yaw: 16, pitch: 8, fov: 48 }),
      zone: "workshop",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "3 PYRAMID RED FLAGS",
          rows: [
            { text: "HUGE EASY PROMISES", done: true },
            { text: "ZERO REAL PRODUCT", done: true },
            { text: "RECRUIT YOUR FRIENDS", done: false },
          ],
        },
      },
      subjects: [subActor("felint-check-a")],
      note: "Cut 1: Felint steps in pointing crisply at the 3 Red Flags checklist!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.workshop, -1.1, 0, -0.4), on(PLACE.workshop, -0.5, 0, 0.6), t, 0, 0.72);
        return (
          <group key="felint-check-a" position={wf.position}>
            <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.22} animation={wf.moving ? "walk" : "point"} animDistance={wf.animDistance * 1.15} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },
    {
      cue: "4.check",
      cut: 1.24,
      ...cam.front({ actor: on(PLACE.workshop, -0.6, 0, 0.4), facing: 0.14, dist: 6.0, to: 5.1, side: -16, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "workshop",
      look: "overworld-day",
      hud: {
        checklist: {
          title: "3 PYRAMID RED FLAGS",
          rows: [
            { text: "HUGE EASY PROMISES", done: true },
            { text: "ZERO REAL PRODUCT", done: true },
            { text: "RECRUIT YOUR FRIENDS", done: true },
          ],
        },
      },
      subjects: [subActor("felint-check-b")],
      note: "Cut 2: All 3 red flags check off crisp and bold while Felint emphasizes RECRUIT YOUR FRIENDS!",
      stage: (t) => (
        <group key="felint-check-b" position={on(PLACE.workshop, -0.6, Math.abs(Math.sin(t * 7)) * 0.14, 0.4)}>
          <Felint showNameTag rotationY={0.14} animation="cheer" face="brave" time={fastClock(t, 2.2)} />
        </group>
      ),
    },

    // ---- 4.real2 (2.20s) -> 2 snappy VIP-Club satire cuts! ----
    {
      cue: "4.real2",
      ...cam.push({ on: on(PLACE.city, 0.35, 1.45, -3.5), dist: 10.8, to: 9.2, yaw: -14, pitch: 9, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "SAME SCAM · 'VIP CLUB' SIGN!", color: "#ff5548" } },
      subjects: [subActor("sterling-vip"), subProp("vip-sign", [0, 1.0, 0], [2.6, 1.3, 0.4])],
      note: "Cut 1: Satire reveal — Sterling puts a shiny VIP CLUB sign on the exact same hollow scam booth!",
      stage: (t) => (
        <>
          <group key="vip-sign" position={on(PLACE.city, -0.35, 1.55 + Math.sin(t * 5) * 0.04, -3.5)}>
            <StoneBillboard text={"VIP WEALTH CLUB\nJOIN TODAY!"} bgColor="#2a1b3d" textColor="#ffd84d" width={2.6} height={1.25} />
          </group>
          <group key="sterling-vip" position={on(PLACE.city, 1.55, Math.abs(Math.sin(t * 6)) * 0.12, -3.2)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={-0.3} animation="wave" face="grin" time={fastClock(t, 2.2)} />
          </group>
        </>
      ),
    },
    {
      cue: "4.real2",
      cut: 1.1,
      ...cam.push({ on: on(PLACE.city, -0.5, 1.1, -2.5), dist: 7.4, to: 6.2, yaw: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("felint-expose")],
      note: "Cut 2: Felint strides in exposing the disguised VIP Club pointing right at it!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, -1.6, 0, -2.6), on(PLACE.city, -0.55, 0, -2.2), t, 0, 0.65);
        return (
          <group key="felint-expose" position={w.position}>
            <Felint showNameTag rotationY={w.moving ? w.rotationY : 0.28} animation={w.moving ? "run" : "point"} animDistance={w.animDistance * 1.2} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 4.rule (1.63s) -> authoritative close-up ("ASK ONE QUESTION") ----
    {
      cue: "4.rule",
      ...cam.front({ actor: on(PLACE.workshop, 0, 0, 0.8), facing: 0.12, dist: 6.0, to: 5.1, side: 16, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "workshop",
      look: "overworld-day",
      hud: { banner: { text: "ASK THIS ONE QUESTION!", color: "#ffd84d" } },
      subjects: [subActor("felint-rule")],
      note: "Authoritative push-in: Felint steps toward the viewer lifting one finger for the golden scam test!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.workshop, 0, 0, 0.5), on(PLACE.workshop, 0, 0, 1.0), t, 0, 0.65);
        return (
          <group key="felint-rule" position={w.position}>
            <Felint showNameTag rotationY={0.14} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.1)} />
          </group>
        );
      },
    },

    // ---- 4.ask (1.53s) -> warm physical real-shop trade (real Sword & Bread!) ----
    {
      cue: "4.ask",
      ...cam.push({ on: on(PLACE.workshop, 0.1, 1.15, -1.2), dist: 10.6, to: 9.0, yaw: -10, pitch: 9, fov: 48 }),
      zone: "workshop",
      look: "overworld-day",
      hud: { banner: { text: "REAL ITEMS PEOPLE WANT?", color: "#4ce87a" } },
      subjects: [subActor("felint-shop"), subActor("buyer-shop")],
      note: "Warm real-value trade: Felint hands a real fresh bread loaf across a real craft stall while a smiling buyer trades fairly!",
      stage: (t) => {
        const wb = moveBetween(on(PLACE.workshop, 1.38, 0, -0.5), on(PLACE.workshop, 0.85, 0, -1.1), t, 0, 0.65);
        return (
          <>
            <ShopStall position={on(PLACE.workshop, 0, 0, -2.5)} />
            <group key="felint-shop" position={on(PLACE.workshop, -0.95, 0, -1.1)}>
              <Felint showNameTag rotationY={0.65} pose={reachGrabPose(ramp(t, 0, 1.1), false)} face="grin">
                <HeldBreadLoaf scale={1.15} />
              </Felint>
            </group>
            <group key="buyer-shop" position={wb.position}>
              <CitizenLead variant="alex" rotationY={wb.moving ? wb.rotationY : -0.65} animation={wb.moving ? "walk" : "idle"} animDistance={wb.animDistance * 1.15} pose={wb.moving ? undefined : reachGrabPose(ramp(t, 0.65, 1.4), false)} face="smile" time={fastClock(t, 2.0)}>
                <HeldIronSword scale={1.1} />
              </CitizenLead>
            </group>
            <BreadLoafProp position={on(PLACE.workshop, -0.35, 1.05, -2.1)} scale={1.15} />
            <IronSwordProp position={on(PLACE.workshop, 0.4, 1.05, -2.1)} scale={1.0} />
          </>
        );
      },
    },

    // ---- 4.or (1.63s) -> crisp CompareChestPair visual contrast ----
    {
      cue: "4.or",
      ...cam.push({ on: on(PLACE.workshop, 0, 1.15, -0.2), dist: 9.4, to: 8.0, yaw: 14, pitch: 10, fov: 48 }),
      zone: "workshop",
      look: "overworld-night",
      hud: { banner: { text: "OR ONLY RECRUITING?", color: "#ff5548" } },
      subjects: [subProp("cmp-chests", [0, 0.7, 0], [3.0, 1.5, 1.2])],
      note: "Side-by-side chest comparison: real goods vs empty recruitment hype!",
      stage: (t) => (
        <group key="cmp-chests" position={on(PLACE.workshop, 0, Math.sin(t * 5) * 0.04, -0.2)}>
          <CompareChestPair leftLabel="PRODUCT" rightLabel="RECRUIT" leftCount={12} rightCount={0} />
        </group>
      ),
    },

    // ---- 4.warn (1.87s) -> punchy viral takeaway push-in! ----
    {
      cue: "4.warn",
      ...cam.dollyZoom({ on: on(PLACE.workshop, 0, 1.2, 0.8), dist: 6.4, to: 5.2, yaw: -16, pitch: 6, fov: 46 }),
      zone: "workshop",
      look: "overworld-night",
      hud: { banner: { text: "YOU ARE THE PRODUCT!", color: "#ff443a" } },
      impacts: [{ at: 0.42, amp: 0.14, dur: 0.2 }],
      subjects: [subActor("felint-warn")],
      note: "Memorable viral punchline: dramatic dolly-zoom push straight onto Felint pointing dead-center!",
      stage: (t) => (
        <group key="felint-warn" position={on(PLACE.workshop, 0, Math.abs(Math.sin(t * 7)) * 0.12, 0.8)}>
          <Felint showNameTag rotationY={0.14} animation="point" face="brave" time={fastClock(t, 2.3)} />
        </group>
      ),
    },

    // ---- 4.comment (1.53s) -> bright community engagement wave! ----
    {
      cue: "4.comment",
      ...cam.push({ on: on(PLACE.workshop, 0, 1.15, 0.8), dist: 9.2, to: 7.8, yaw: 14, pitch: 9, fov: 48 }),
      zone: "workshop",
      look: "overworld-day",
      hud: { banner: { text: "COMMENT BELOW!", color: "#4ce87a" } },
      subjects: [subActor("felint-cta"), subActor("friend-cta")],
      note: "Friendly community callout: Felint waves energetically surrounded by smiling workshop friends!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.workshop, -0.85, 0, -0.1), on(PLACE.workshop, -0.6, 0, 1.0), t, 0, 0.72);
        return (
          <>
            <group key="felint-cta" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.18} animation={wf.moving ? "walk" : "wave"} animDistance={wf.animDistance * 1.15} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="friend-cta" position={on(PLACE.workshop, 0.85, Math.abs(Math.sin(t * 7 + 1)) * 0.18, 0.8)}>
              <CitizenLead variant="maya" rotationY={-0.18} animation="cheer" face="laugh" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <CitizenLead variant="sam" position={on(PLACE.workshop, -1.85, 0, 0.2)} rotationY={0.4} animation="wave" face="smile" time={fastClock(t, 2.1, 0.8)} />
          </>
        );
      },
    },

    // ---- 4.loop (2.77s!) -> 2 seamless loop-back cuts matching Frame-0! ----
    {
      cue: "4.loop",
      ...cam.orbit({ on: on(PLACE.city, 0, 1.5, 0.6), dist: 10.6, yaw: -20, yawTo: 18, pitch: 10, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subProp("loop-pyr-a", [0, 1.0, 0], [2.4, 2.0, 2.4]), subActor("loop-sterling-a")],
      note: "Cut 1: Sweeping orbit back onto the gleaming golden pyramid with bottom rows paying Sterling at the apex!",
      stage: (t) => (
        <>
          <group key="loop-pyr-a" position={on(PLACE.city, 0, Math.sin(t * 4) * 0.03, 0.6)}>
            <GoldPyramid tiers={4} highlightTier={3} scale={0.78} />
          </group>
          <group key="loop-sterling-a" position={on(PLACE.city, 0, 1.62 + Math.abs(Math.sin(t * 7)) * 0.16, 0.6)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <CitizenLead variant="sam" position={on(PLACE.city, -1.8, 0, 1.8)} rotationY={0.4} animation="panic" face="fear" time={fastClock(t, 2.1)} />
          <CitizenLead variant="maya" position={on(PLACE.city, 1.8, 0, 1.8)} rotationY={-0.4} animation="cower" face="wow" time={fastClock(t, 2.1, 0.5)} />
        </>
      ),
    },
    {
      cue: "4.loop",
      cut: 1.4,
      ...cam.push({ on: on(PLACE.city, 0, 1.6, 0.6), dist: 9.4, to: 8.4, yaw: -14, pitch: 8, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subProp("loop-pyr-b", [0, 1.0, 0], [2.4, 2.0, 2.4]), subActor("loop-sterling-b")],
      note: "Cut 2: Seamless loop match-cut straight back into Frame-0's golden pyramid hero framing!",
      stage: (t) => (
        <>
          <group key="loop-pyr-b" position={on(PLACE.city, 0, Math.sin(t * 4) * 0.03, 0.6)}>
            <GoldPyramid tiers={4} highlightTier={3} scale={0.78} />
          </group>
          <group key="loop-sterling-b" position={on(PLACE.city, 0, 1.62 + Math.abs(Math.sin(t * 7)) * 0.16, 0.6)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <Puffs position={on(PLACE.city, 0, 2.8, 0.6)} color="#1fe066" count={10} size={0.18} />
        </>
      ),
    },
  ],
});
