import {
  BadgePop,
  ChatToast,
  HeldSignedBook,
  KeyboardMouseMacro,
  LeoWithCast,
  OpenBookPage,
  OpeningChest,
  PLACE,
  Puffs,
  ServerPlayer,
  cam,
  ease,
  fastClock,
  holdBookPose,
  moveBetween,
  on,
  openChestPose,
  ramp,
  sadPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 2 Scene 2 (11 cues -> 18 INTIMATE, FRONT-FACING IRL & CABIN CUTS!):
 * Every shot framed safely inside 9:16, ZERO back-of-head shots, crisp macro details!
 * Cues: 4.desk .. 5.rally
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Heavy White Cast",
  shots: [
    // ---- 4.desk (2.50s) -> 2 FRONT-FACING bedroom reveal cuts (NO back of head!!): wide room -> intimate push! ----
    {
      cue: "4.desk",
      ...cam.push({ on: on(PLACE.bedroom, 0.0, 1.05, -0.95), dist: 7.4, to: 6.2, yaw: -20, pitch: 9, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      hud: { clock: "REAL LIFE · LEO'S ROOM" },
      subjects: [subActor("leo-irl-desk")],
      note: "Cut 1: FRONT-SIDE IRL bedroom reveal — dim glowing room, Leo faces camera showing his heavy cast!",
      stage: (t) => (
        <group key="leo-irl-desk" position={on(PLACE.bedroom, -0.2, Math.abs(Math.sin(t * 2.5)) * 0.02, -0.95)}>
          <LeoWithCast rotationY={0.28} face="sad" tears={1} leftHandShift={0} />
        </group>
      ),
    },
    {
      cue: "4.desk",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.bedroom, -0.2, 0, -0.95), facing: 0.28, dist: 5.4, to: 4.6, side: 20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("leo-irl-face")],
      note: "Cut 2: Warm front close-up on Leo's sad face beside the glowing monitor — zero back of head!",
      stage: (t) => (
        <group key="leo-irl-face" position={on(PLACE.bedroom, -0.2, Math.abs(Math.sin(t * 2.5)) * 0.02, -0.95)}>
          <LeoWithCast rotationY={0.28} pose={sadPose(t)} face="sad" tears={1} />
        </group>
      ),
    },

    // ---- 4.cast (2.27s) -> 2 HEART-MELTING CAST REVEAL CUTS: close push on White Plaster Arm Cast & Sling! ----
    {
      cue: "4.cast",
      ...cam.front({ actor: on(PLACE.bedroom, -0.2, 0, -0.95), facing: -0.22, dist: 5.4, to: 4.5, side: -26, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "RIGHT ARM IN A HEAVY CAST!", color: "#9ec5e8" } },
      subjects: [subActor("leo-cast-reveal")],
      note: "Cut 1: Intimate push directly onto Leo's immobilized right arm wrapped in white plaster & blue sling!",
      stage: (t) => (
        <group key="leo-cast-reveal" position={on(PLACE.bedroom, -0.2, Math.abs(Math.sin(t * 2.8)) * 0.02, -0.95)}>
          <LeoWithCast rotationY={-0.22} face="sad" tears={1} leftHandShift={0} />
        </group>
      ),
    },
    {
      cue: "4.cast",
      cut: 1.15,
      ...cam.orbit({ on: on(PLACE.bedroom, -0.2, 1.05, -0.95), dist: 5.2, yaw: -22, yawTo: 18, pitch: 8, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("leo-cast-orbit")],
      note: "Cut 2: Gentle front orbital sweep showing the thick white plaster cast strapped across Leo's chest!",
      stage: (t) => (
        <group key="leo-cast-orbit" position={on(PLACE.bedroom, -0.2, Math.abs(Math.sin(t * 2.5)) * 0.02, -0.95)}>
          <LeoWithCast rotationY={0.18} face="sad" tears={1} leftHandShift={0} />
        </group>
      ),
    },

    // ---- 4.key (1.83s) -> MACRO INSERT: Left hand pressing W-key on glowing RGB Keyboard! ----
    {
      cue: "4.key",
      ...cam.push({ on: on(PLACE.bedroom, 0, 1.05, -0.7), dist: 5.6, to: 4.6, yaw: -14, pitch: 26, fov: 46, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "LEFT HAND PRESSES W FORWARD...", color: "#52d1ff" } },
      subjects: [subProp("kb-macro", [0, 0.2, 0], [1.5, 0.5, 0.8])],
      note: "Crystal-clear macro insert: Leo's left hand taps the glowing blue W-key on his keyboard!",
      stage: (t) => (
        <group key="kb-macro" position={on(PLACE.bedroom, 0, 0.95 + ease(ramp(t, 0, 0.6)) * 0.08, -0.7)}>
          <KeyboardMouseMacro position={[0, 0, 0]} handOnMouse={0.08 * Math.sin(t * 7)} scale={0.9} />
        </group>
      ),
    },

    // ---- 4.mouse (2.10s) -> MACRO INSERT: Same left hand slides all the way across to the Mouse! ----
    {
      cue: "4.mouse",
      ...cam.push({ on: on(PLACE.bedroom, 0, 1.05, -0.7), dist: 5.6, to: 4.6, yaw: 14, pitch: 26, fov: 46, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "...THEN MOVES TO THE MOUSE TO TURN!", color: "#4ce87a" } },
      subjects: [subProp("mouse-macro", [0, 0.2, 0], [1.5, 0.5, 0.8])],
      note: "The 'AHA!' revelation: the exact same left hand slides across the desk to turn his mouse!",
      stage: (t) => (
        <group key="mouse-macro" position={on(PLACE.bedroom, 0, 0.95 + ease(ramp(t, 0, 0.6)) * 0.08, -0.7)}>
          <KeyboardMouseMacro position={[0, 0, 0]} handOnMouse={ease(ramp(t, 0.15, 1.55))} scale={0.9} />
        </group>
      ),
    },

    // ---- 4.wish (1.80s) -> Tender front close-up: Leo smiles softly wishing to play beside his friends! ----
    {
      cue: "4.wish",
      ...cam.front({ actor: on(PLACE.bedroom, -0.2, 0, -0.95), facing: 0.22, dist: 5.2, to: 4.4, side: 18, pitch: 7, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("leo-wish")],
      note: "Heartwarming tear-jerker: Leo smiles bravely through tears — he just wanted to explore with his friends!",
      stage: (t) => (
        <group key="leo-wish" position={on(PLACE.bedroom, -0.2, Math.abs(Math.sin(t * 2.5)) * 0.02, -0.95)}>
          <LeoWithCast rotationY={0.22} face="grin" tears={0.5} leftHandShift={0.5} />
        </group>
      ),
    },

    // ---- 5.cabin (2.43s) -> 2 FRONT-FACING cuts: Golden-crowned Owner walks toward Leo's chest! ----
    {
      cue: "5.cabin",
      ...cam.push({ on: on(PLACE.cabin, 0.1, 1.1, -0.7), dist: 9.2, to: 7.8, yaw: -18, pitch: 10, fov: 48 }),
      zone: "cabin",
      look: "warm-room",
      hud: { clock: "THAT NIGHT · LEO'S CABIN" },
      subjects: [subActor("owner-enter"), subProp("cabin-chest0", [0, 0.45, 0], [1.0, 0.9, 0.9])],
      note: "Cut 1: Crowned Server Owner walks forward from the hearth toward Leo's oak chest!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.cabin, -1.2, 0, -2.0), on(PLACE.cabin, -0.25, 0, -0.75), t, 0, 1.15);
        return (
          <>
            <group key="owner-enter" position={w.position}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="uneasy" time={fastClock(t, 1.9)} />
            </group>
            <group key="cabin-chest0" position={on(PLACE.cabin, 0.85, 0, -0.75)}>
              <OpeningChest open={0} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.cabin",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.cabin, 0.3, 1.05, -0.75), dist: 7.6, to: 6.4, yaw: 18, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-step"), subProp("cabin-chest1", [0, 0.45, 0], [1.0, 0.9, 0.9])],
      note: "Cut 2: Owner steps right up to the wooden chest lit by warm fireplace embers!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.cabin, -0.45, 0, -0.75), on(PLACE.cabin, -0.05, 0, -0.75), t, 0, 0.85);
        return (
          <>
            <group key="owner-step" position={w.position}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={w.moving ? w.rotationY : 0.85} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="wow" time={fastClock(t, 1.8)} />
            </group>
            <group key="cabin-chest1" position={on(PLACE.cabin, 0.85, 0, -0.75)}>
              <OpeningChest open={0} />
            </group>
          </>
        );
      },
    },

    // ---- 5.chest (2.57s) -> 2 physical cuts: Owner physically opens chest -> macro signed book gleams inside! ----
    {
      cue: "5.chest",
      ...cam.push({ on: on(PLACE.cabin, 0.4, 1.05, -0.75), dist: 7.4, to: 6.2, yaw: -18, pitch: 14, fov: 48, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-open"), subProp("cabin-chest2", [0, 0.55, 0], [1.0, 1.0, 0.9])],
      note: "Cut 1: Physical two-handed reach — Owner lifts the heavy oak chest lid open!",
      stage: (t) => {
        const op = ease(ramp(t, 0.1, 1.0));
        return (
          <>
            <group key="owner-open" position={on(PLACE.cabin, -0.1, 0, -0.75)}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={Math.PI / 2} pose={openChestPose(op)} face="wow" />
            </group>
            <group key="cabin-chest2" position={on(PLACE.cabin, 0.85, 0, -0.75)}>
              <OpeningChest open={op} />
              {op > 0.35 ? <HeldSignedBook position={[0, 0.72, 0]} /> : null}
            </group>
          </>
        );
      },
    },
    {
      cue: "5.chest",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.cabin, 0.85, 0.75, -0.75), dist: 4.8, to: 3.8, yaw: 16, pitch: 22, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subProp("chest-book-cu", [0, 0.55, 0], [1.0, 1.0, 0.9])],
      note: "Cut 2: Macro push straight onto the lone glowing Signed Book resting inside Leo's chest!",
      stage: (t) => (
        <group key="chest-book-cu" position={on(PLACE.cabin, 0.85, 0, -0.75)}>
          <OpeningChest open={1} />
          <HeldSignedBook position={[0, 0.78 + Math.sin(t * 5) * 0.04, 0]} />
          <Puffs position={[0, 0.95, 0]} color="#ffd84d" count={8} size={0.14} />
        </group>
      ),
    },

    // ---- 5.read (2.53s) -> 2 cuts: Owner holds open book in both hands -> freezes stunned! ----
    {
      cue: "5.read",
      ...cam.front({ actor: on(PLACE.cabin, 0, 0, -0.4), facing: 0.15, dist: 5.4, to: 4.5, side: -24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-read")],
      note: "Cut 1: Owner physically holds the signed book open in both hands!",
      stage: (t) => (
        <>
          <group key="owner-read" position={on(PLACE.cabin, 0, Math.abs(Math.sin(t * 2.5)) * 0.02, -0.4)}>
            <ServerPlayer role="owner" nameTag="Owner" rotationY={0.15} pose={holdBookPose(t)} face="wow" />
          </group>
          <HeldSignedBook position={on(PLACE.cabin, 0.08, 1.15, 0.12)} />
        </>
      ),
    },
    {
      cue: "5.read",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.cabin, 0, 0, -0.4), facing: 0.15, dist: 5.2, to: 4.4, side: 20, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-stun")],
      note: "Cut 2: Tight reaction push — the Owner freezes completely reading Leo's quiet secret!",
      stage: (t) => (
        <>
          <group key="owner-stun" position={on(PLACE.cabin, 0, 0, -0.4)}>
            <ServerPlayer role="owner" nameTag="Owner" rotationY={0.15} pose={holdBookPose(t)} tears={0.5} face="sad" />
          </group>
          <HeldSignedBook position={on(PLACE.cabin, 0.08, 1.15, 0.12)} />
        </>
      ),
    },

    // ---- 5.note (2.20s) -> FULL READABLE 3D SIGNED BOOK PAGE MACRO! ----
    {
      cue: "5.note",
      ...cam.push({ on: on(PLACE.cabin, 0, 1.35, -0.4), dist: 7.4, to: 6.4, yaw: -8, pitch: 4, fov: 48, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      hud: { banner: { text: "ONE ARM IN A CAST. MUST STOP TO TURN.", color: "#ffe45e" } },
      subjects: [subProp("book-page", [0, 0.0, 0], [2.0, 1.4, 0.25])],
      note: "Hero emotional reveal: readable open book spreads across frame — 'ONE ARM IN A CAST. MUST STOP TO TURN.'",
      stage: (t) => (
        <group key="book-page" position={on(PLACE.cabin, 0, 1.35 - 0.25 + ease(ramp(t, 0, 0.55)) * 0.25, -0.4)}>
          <OpenBookPage position={[0, 0, 0]} scale={0.88} />
        </group>
      ),
    },

    // ---- 5.ping (2.23s) -> 2 cuts: Owner sprints onto moonlit street sending GOLD ALERT -> friends sprint in! ----
    {
      cue: "5.ping",
      ...cam.push({ on: on(PLACE.town, 0, 1.3, 1.4), dist: 7.4, to: 6.0, yaw: 24, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-night",
      hud: { banner: { text: "GOLD SERVER ALERT: EVERYONE HELP LEO!", color: "#ffd84d" } },
      impacts: [{ at: 0.35, amp: 0.16, dur: 0.2 }],
      subjects: [subActor("owner-ping")],
      note: "Cut 1: Crowned Owner dashes into Town Square firing a glowing golden server-wide alert!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, -0.2), on(PLACE.town, 0, 0, 2.2), t, 0, 0.95);
        return (
          <>
            <group key="owner-ping" position={w.position}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={w.moving ? w.rotationY : 0.1} animation={w.moving ? "run" : "cheer"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.3)} />
            </group>
            <BadgePop kind="!" position={on(PLACE.town, 0, 2.45, 2.0)} t={t} />
            <Puffs position={on(PLACE.town, 0, 2.2, 2.0)} color="#ffd84d" count={14} size={0.2} />
          </>
        );
      },
    },
    {
      cue: "5.ping",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.town, 0, 1.25, 2.2), dist: 10.2, to: 8.6, yaw: -16, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-night",
      subjects: [subActor("fA-ping"), subActor("fB-ping")],
      note: "Cut 2: Across the SMP, friends sprint straight in reading the Owner's golden broadcast!",
      stage: (t) => {
        const wa = moveBetween(on(PLACE.town, -1.6, 0, 0.8), on(PLACE.town, -1.0, 0, 2.3), t, 0, 0.95);
        const wb = moveBetween(on(PLACE.town, 1.6, 0, 0.8), on(PLACE.town, 1.0, 0, 2.3), t, 0, 0.95);
        return (
          <>
            <group key="fA-ping" position={wa.position}>
              <ServerPlayer role="friendA" rotationY={wa.rotationY} animation={wa.moving ? "run" : "idle"} animDistance={wa.animDistance} face="brave" time={fastClock(t, 2.4)} />
            </group>
            <group key="fB-ping" position={wb.position}>
              <ServerPlayer role="friendB" rotationY={wb.rotationY} animation={wb.moving ? "run" : "idle"} animDistance={wb.animDistance} face="brave" time={fastClock(t, 2.4, 0.3)} />
            </group>
            <ChatToast position={on(PLACE.town, 0, 2.55, 2.2)} sender="Owner" text="Bring ALL your gold blocks!" />
          </>
        );
      },
    },

    // ---- 5.rally (2.67s) -> 2 inspiring rally cuts: 20 players rush in with gold -> Rex joins in! ----
    {
      cue: "5.rally",
      ...cam.crane({ on: on(PLACE.town, 0, 1.25, 2.2), dist: 11.4, toDist: 9.4, yaw: 18, fromPitch: 20, toPitch: 11, fov: 50 }),
      zone: "town",
      look: "overworld-night",
      hud: { banner: { text: "20 PLAYERS JOINED IN 2 MINUTES!", color: "#ffd84d" } },
      subjects: [subActor("rally-own"), subActor("rally-f1"), subActor("rally-f2")],
      note: "Cut 1: Sweeping crane as the whole SMP community floods Town Square armed with gold!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, -1.7, 0, 0.2), on(PLACE.town, -1.3, 0, 2.6), t, 0, 1.25);
        const w2 = moveBetween(on(PLACE.town, 1.7, 0, 0.2), on(PLACE.town, 1.3, 0, 2.6), t, 0, 1.25);
        return (
          <>
            <group key="rally-own" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 6)) * 0.1, 2.2)}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={0.05} animation="cheer" face="grin" time={fastClock(t, 2.3)} />
            </group>
            <group key="rally-f1" position={w1.position}>
              <ServerPlayer role="friendA" rotationY={w1.rotationY} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance} face="grin" time={fastClock(t, 2.4)} />
            </group>
            <group key="rally-f2" position={w2.position}>
              <ServerPlayer role="friendC" rotationY={w2.rotationY} animation={w2.moving ? "run" : "cheer"} animDistance={w2.animDistance} face="grin" time={fastClock(t, 2.4, 0.4)} />
            </group>
            <Puffs position={on(PLACE.town, 0, 1.8, 2.2)} color="#ffd84d" count={14} size={0.2} />
          </>
        );
      },
    },
    {
      cue: "5.rally",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.town, 0, 1.25, 2.5), dist: 9.6, to: 8.2, yaw: -18, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-night",
      subjects: [subActor("rally-f3"), subActor("rally-rex")],
      note: "Cut 2: Even guilt-ridden Rex sprints up bringing gold ingots to help!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, -1.25, 0, 1.2), on(PLACE.town, -0.95, 0, 3.0), t, 0, 1.25);
        const w2 = moveBetween(on(PLACE.town, 1.25, 0, 1.2), on(PLACE.town, 0.95, 0, 3.0), t, 0, 1.25);
        return (
          <>
            <group key="rally-f3" position={w1.position}>
              <ServerPlayer role="friendB" rotationY={w1.rotationY} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance} face="grin" time={fastClock(t, 2.4)} />
            </group>
            <group key="rally-rex" position={w2.position}>
              <ServerPlayer role="bully" nameTag="Rex" rotationY={w2.rotationY} animation={w2.moving ? "run" : "cheer"} animDistance={w2.animDistance} face="brave" time={fastClock(t, 2.4, 0.35)} />
            </group>
          </>
        );
      },
    },
  ],
});
