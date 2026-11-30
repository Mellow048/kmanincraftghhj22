import type React from "react";
import {
  FloatingHearts,
  FramedGrandpaPhoto,
  GrandpaActor,
  HeldNameTag,
  HeldSignedBook,
  OpenBookPage,
  OpeningChest,
  PLACE,
  Puffs,
  ServerPlayer,
  WolfPet,
  cam,
  ease,
  faceTo,
  fastClock,
  holdBookPose,
  moveBetween,
  on,
  openChestPose,
  quickCrouchPose,
  ramp,
  restHandPose,
  sadPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Film 2 Scene 2 (12 cues -> 22 intimate, emotionally devastating sub-cuts!):
 * - Real-world bedroom reveal + macro push onto FramedGrandpaPhoto!
 * - Physical Mom hand-on-shoulder comfort (`restHandPose`)!
 * - Physical Owner walk-in (`4.check`) + physical two-handed chest opening (`4.chest`, ZERO magic lid!)
 *   + physical two-handed book reading (`4.read`, ZERO empty hands!) + full readable OpenBookPage (`4.note`)!
 * Cues: 3.desk .. 4.note
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Behind The Screen",
  shots: [
    // ---- 3.desk (1.90s) -> intimate quiet bedroom reveal! ----
    {
      cue: "3.desk",
      ...cam.push({ on: on(PLACE.bedroom, 0.0, 1.0, -0.9), dist: 7.4, to: 6.2, yaw: -22, pitch: 10, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      hud: { clock: "REAL LIFE · OWEN'S ROOM" },
      subjects: [subActor("owen-desk")],
      note: "Emotional reveal: dimly lit cozy bedroom where young Owen stands quietly beside his glowing Minecraft desk!",
      stage: (t) => (
        <group key="owen-desk" position={on(PLACE.bedroom, -0.35, Math.sin(t * 2.5) * 0.03, -0.85)}>
          <ServerPlayer role="hero" rotationY={-0.35} pose={sadPose(t)} face="sad" />
        </group>
      ),
    },

    // ---- 3.photo (2.07s) -> 2 tender cuts: Owen glancing right -> MACRO push onto FramedGrandpaPhoto! ----
    {
      cue: "3.photo",
      ...cam.push({ on: on(PLACE.bedroom, 0.05, 1.05, -1.6), dist: 8.2, to: 7.0, yaw: 16, pitch: 9, fov: 48 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("owen-glance"), subProp("desk-photo-a", [0, 0.28, 0], [0.55, 0.6, 0.2])],
      note: "Quiet emotional beat: Owen turns his head gently toward the golden-framed photo resting beside his monitor!",
      stage: (t) => (
        <>
          <group key="owen-glance" position={on(PLACE.bedroom, -0.45, Math.sin(t * 2.5) * 0.03, -0.85)}>
            <ServerPlayer role="hero" rotationY={0.45} animation="idle" lookAt={on(PLACE.bedroom, 0.56, 1.05, -2.52)} face="sad" time={fastClock(t, 1.4)} />
          </group>
          <group key="desk-photo-a" position={on(PLACE.bedroom, 0.56, 0.8 + Math.sin(t * 3) * 0.01, -2.42)}>
            <FramedGrandpaPhoto rotationY={-0.25} scale={1.15} />
          </group>
        </>
      ),
    },
    {
      cue: "3.photo",
      cut: 1.02,
      ...cam.push({ on: on(PLACE.bedroom, 0.56, 1.08, -2.42), dist: 2.4, to: 1.65, yaw: -14, pitch: 4, fov: 42, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subProp("desk-photo-cu", [0, 0.28, 0], [0.55, 0.6, 0.2])],
      note: "Macro push straight onto FramedGrandpaPhoto — silver-haired Grandpa smiling beside young Owen and a yellow-collared wolf!",
      stage: (t) => (
        <group key="desk-photo-cu" position={on(PLACE.bedroom, 0.56, 0.8 + Math.sin(t * 4) * 0.015, -2.42)}>
          <FramedGrandpaPhoto rotationY={-0.18} scale={1.25} />
        </group>
      ),
    },

    // ---- 3.grandpa (1.90s) -> quiet grief push beside glowing photo! ----
    {
      cue: "3.grandpa",
      ...cam.front({ actor: on(PLACE.bedroom, -0.4, 0, -0.85), facing: 0.25, dist: 6.0, to: 5.1, side: -16, pitch: 8, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "ONE MONTH AGO...", color: "#9ec5e8" } },
      subjects: [subActor("owen-grief")],
      note: "Gentle slow close-up: glistening tears fall down Owen's cheek beside the framed photo of his grandfather!",
      stage: (t) => (
        <group key="owen-grief" position={on(PLACE.bedroom, -0.4, Math.sin(t * 2.5) * 0.03, -0.85)}>
          <ServerPlayer role="hero" rotationY={0.25} pose={sadPose(t)} tears={1} face="sad" />
        </group>
      ),
    },

    // ---- 3.teach (2.03s) -> 2 golden nostalgic memory flashback cuts! ----
    {
      cue: "3.teach",
      ...cam.push({ on: on(PLACE.bedroom, 0.0, 1.05, -1.2), dist: 8.2, to: 7.0, yaw: 16, pitch: 9, fov: 48 }),
      zone: "bedroom",
      look: "overworld-golden",
      hud: { clock: "MEMORY · LAST SUMMER" },
      subjects: [subActor("grandpa-mem"), subActor("owen-mem")],
      note: "Warm golden memory: silver-haired Grandpa smiles and gestures cheerfully beside laughing young Owen!",
      stage: (t) => (
        <>
          <group key="grandpa-mem" position={on(PLACE.bedroom, -0.65, Math.abs(Math.sin(t * 4.5)) * 0.08, -1.3)}>
            <GrandpaActor rotationY={0.45} animation="talk" time={fastClock(t, 1.8)} />
          </group>
          <group key="owen-mem" position={on(PLACE.bedroom, 0.65, Math.abs(Math.sin(t * 5.2 + 1)) * 0.1, -1.2)}>
            <ServerPlayer role="hero" rotationY={-0.35} animation="laugh" face="laugh" time={fastClock(t, 2.0)} />
          </group>
        </>
      ),
    },
    {
      cue: "3.teach",
      cut: 1.0,
      ...cam.push({ on: on(PLACE.meadow, -0.2, 0.9, 0.6), dist: 8.2, to: 7.0, yaw: -16, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subActor("grandpa-wolf-mem"), subProp("mem-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Joyous flashback cut: Grandpa cheers beside Owen as a brand-new yellow-collared wolf pops floating hearts!",
      stage: (t) => (
        <>
          <group key="grandpa-wolf-mem" position={on(PLACE.meadow, -0.95, Math.abs(Math.sin(t * 5)) * 0.1, 0.55)}>
            <GrandpaActor rotationY={0.55} animation="cheer" time={fastClock(t, 2.0)} />
          </group>
          <group key="mem-wolf" position={on(PLACE.meadow, 0.45, Math.abs(Math.sin(t * 6)) * 0.12, 0.65)}>
            <WolfPet rotationY={-0.7} sit nameTag="Grandpa" time={t} />
          </group>
          <FloatingHearts position={on(PLACE.meadow, 0.45, 1.3, 0.65)} count={7} t={t} />
        </>
      ),
    },

    // ---- 3.mom (1.77s) -> tender physical walk-up + hand-on-shoulder (`restHandPose`)! ----
    {
      cue: "3.mom",
      ...cam.push({ on: on(PLACE.bedroom, -0.05, 1.1, -0.85), dist: 8.2, to: 7.0, yaw: -16, pitch: 8, fov: 48 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("mom"), subActor("owen-comfort")],
      note: "Tender physical beat: Mom walks softly up beside Owen and rests her right hand gently on his shoulder (`restHandPose`)!",
      stage: (t) => {
        const owenPos = on(PLACE.bedroom, -0.45, 0, -0.85);
        const wm = moveBetween(on(PLACE.bedroom, 1.15, 0, -0.7), on(PLACE.bedroom, 0.28, 0, -0.85), t, 0, 0.72);
        const reach = ramp(t, 0.68, 1.25);
        return (
          <>
            <group key="owen-comfort" position={owenPos}>
              <ServerPlayer role="hero" rotationY={0.25} pose={sadPose(t)} tears={1} face="sad" />
            </group>
            <group key="mom" position={wm.position}>
              <ServerPlayer
                role="mom"
                rotationY={wm.moving ? wm.rotationY : faceTo(wm.position, owenPos)}
                animation={wm.moving ? "walk" : "idle"}
                animDistance={wm.animDistance * 1.1}
                pose={wm.moving ? undefined : restHandPose(reach)}
                face="smile"
                time={fastClock(t, 1.6)}
              />
            </group>
          </>
        );
      },
    },

    // ---- 3.fear (1.77s) -> quiet intimate grief close-up ----
    {
      cue: "3.fear",
      ...cam.front({ actor: on(PLACE.bedroom, -0.45, 0, -0.85), facing: 0.15, dist: 6.0, to: 5.1, side: 18, pitch: 8, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("owen-fear")],
      note: "Emotional close-up on Owen's bowed head and glistening tears as Mom stands gently behind him!",
      stage: (t) => (
        <>
          <group key="owen-fear" position={on(PLACE.bedroom, -0.45, Math.sin(t * 2.5) * 0.03, -0.85)}>
            <ServerPlayer role="hero" rotationY={0.18} pose={sadPose(t)} tears={1} face="sad" />
          </group>
          <ServerPlayer role="mom" position={on(PLACE.bedroom, 0.35, 0, -0.9)} rotationY={-0.3} pose={restHandPose(1)} face="sad" />
        </>
      ),
    },

    // ---- 3.why (2.37s) -> 2 glowing mechanic reveal cuts: Owen lifting Name Tag -> Grandpa protected forever! ----
    {
      cue: "3.why",
      ...cam.push({ on: on(PLACE.meadow, -0.5, 1.0, 0.7), dist: 7.4, to: 6.2, yaw: 16, pitch: 9, fov: 48 }),
      zone: "meadow",
      look: "overworld-golden",
      hud: { banner: { text: "NAME TAG = NEVER DESPAWNS", color: "#ffe46b" } },
      subjects: [subActor("owen-why"), subProp("why-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Golden revelation: Owen kneels lovingly presenting a gleaming golden Name Tag beside Grandpa Wolf!",
      stage: (t) => {
        const owenPos = on(PLACE.meadow, -1.05, 0, 0.7);
        const wolfPos = on(PLACE.meadow, 0.15, 0, 0.65);
        return (
          <>
            <group key="owen-why" position={owenPos}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={faceTo(owenPos, wolfPos)} pose={quickCrouchPose(ramp(t, 0, 0.35), true)} face="smile">
                <HeldNameTag scale={1.25} glow={0.55} />
              </ServerPlayer>
            </group>
            <group key="why-wolf" position={on(PLACE.meadow, 0.15, Math.abs(Math.sin(t * 5)) * 0.08, 0.65)}>
              <WolfPet rotationY={faceTo(wolfPos, owenPos)} sit nameTag="Grandpa" time={t} />
            </group>
            <Puffs position={on(PLACE.meadow, 0.15, 1.25, 0.65)} color="#ffe46b" count={10} size={0.16} />
          </>
        );
      },
    },
    {
      cue: "3.why",
      cut: 1.18,
      ...cam.push({ on: on(PLACE.meadow, 0.15, 0.75, 0.65), dist: 5.0, to: 4.0, yaw: -18, pitch: 10, fov: 44, ease: "outExpo" }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subProp("why-wolf-cu", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Hero close-up on Grandpa Wolf sitting proudly beneath his glowing yellow nameplate & floating hearts!",
      stage: (t) => (
        <>
          <group key="why-wolf-cu" position={on(PLACE.meadow, 0.15, Math.abs(Math.sin(t * 5.5)) * 0.1, 0.65)}>
            <WolfPet rotationY={0.2} sit nameTag="Grandpa" time={t} />
          </group>
          <FloatingHearts position={on(PLACE.meadow, 0.15, 1.3, 0.65)} count={7} t={t} />
        </>
      ),
    },

    // ---- 3.keep (2.20s) -> 2 warm sunlit dream cuts: Owen smiling surrounded by forever friends! ----
    {
      cue: "3.keep",
      ...cam.orbit({ on: on(PLACE.meadow, 0, 1.0, 0.6), dist: 9.6, yaw: -18, yawTo: 18, pitch: 10, fov: 48 }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subActor("owen-keep"), subProp("keep-wolf", [0, 0.55, 0], [0.85, 1.1, 1.1])],
      note: "Radiant golden orbit: Owen beams warmly surrounded by Grandpa Wolf and rising pink cherry blossoms!",
      stage: (t) => (
        <>
          <group key="owen-keep" position={on(PLACE.meadow, -0.55, Math.abs(Math.sin(t * 4.5)) * 0.08, 0.6)}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.22} animation="cheer" face="grin" time={fastClock(t, 1.9)} />
          </group>
          <group key="keep-wolf" position={on(PLACE.meadow, 0.65, Math.abs(Math.sin(t * 5.2)) * 0.1, 0.65)}>
            <WolfPet rotationY={-0.35} sit nameTag="Grandpa" time={t} />
          </group>
          <FloatingHearts position={on(PLACE.meadow, 0, 1.5, 0.65)} count={8} t={t} />
        </>
      ),
    },

    // ---- 4.check (1.83s) -> PHYSICAL WALK-IN ACROSS CABIN FLOOR! (ZERO TELEPORTING OWNER!) ----
    {
      cue: "4.check",
      ...cam.push({ on: on(PLACE.cabin, 0.45, 1.1, -0.9), dist: 9.8, to: 8.4, yaw: -22, pitch: 9, fov: 48 }),
      zone: "cabin",
      look: "warm-room",
      hud: { clock: "NEXT MORNING · OWEN'S CABIN" },
      subjects: [subActor("owner-enter")],
      note: "Physical entrance (ZERO teleport!): Crowned Server Owner walks briskly in 3/4 front view across the cherry cabin floor straight to Owen's oak chest!",
      stage: (t) => {
        const wo = moveBetween(on(PLACE.cabin, 1.65, 0, -0.4), on(PLACE.cabin, 0.0, 0, -1.25), t, 0, 1.72);
        return (
          <>
            <group key="owner-enter" position={wo.position}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={wo.rotationY} animation={wo.moving ? "walk" : "idle"} animDistance={wo.animDistance * 1.15} face="uneasy" time={fastClock(t, 1.8)} />
            </group>
            <OpeningChest position={on(PLACE.cabin, 0.0, 0, -2.4)} open={0} />
          </>
        );
      },
    },

    // ---- 4.chest (1.97s) -> 2 PHYSICAL CHEST-OPENING CUTS! (ZERO SELF-OPENING CHEST!) ----
    {
      cue: "4.chest",
      ...cam.push({ on: on(PLACE.cabin, 0.0, 1.05, -1.8), dist: 7.8, to: 6.6, yaw: -38, pitch: 10, fov: 48 }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-lift"), subProp("owen-chest", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "Physical interaction (ZERO magic lid!): 3/4 side-front angle — Server Owner leans forward gripping the chest latch with BOTH hands (`openChestPose`) lifting the wooden lid open!",
      stage: (t) => {
        const chestPos = on(PLACE.cabin, 0.0, 0, -2.4);
        const ownerPos = on(PLACE.cabin, 0.0, 0, -1.35);
        const p = ramp(t, 0.05, 0.98);
        const openAmt = ease(ramp(p, 0.36, 0.95));
        return (
          <>
            <group key="owner-lift" position={ownerPos}>
              <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={faceTo(ownerPos, chestPos)} pose={openChestPose(p)} face="wow" />
            </group>
            <group key="owen-chest" position={chestPos}>
              <OpeningChest open={openAmt} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.chest",
      cut: 1.0,
      ...cam.push({ on: on(PLACE.cabin, 0.0, 0.9, -2.4), dist: 5.4, to: 4.4, yaw: 14, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subProp("chest-book-cu", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "Dramatic reveal close-up into the open oak chest: a single glowing signed leather book rests right inside!",
      stage: (t) => (
        <>
          <group key="chest-book-cu" position={on(PLACE.cabin, 0.0, Math.sin(t * 5) * 0.03, -2.4)} scale={0.96 + ease(ramp(t, 0, 0.5)) * 0.08}>
            <OpeningChest open={1} />
          </group>
          <group position={on(PLACE.cabin, 0.0, 0.72 + Math.sin(t * 5) * 0.06, -2.35)} rotation={[-0.4, 0.2, 0]}>
            <HeldSignedBook open={false} scale={1.35} />
          </group>
          <Puffs position={on(PLACE.cabin, 0.0, 0.95, -2.4)} color="#ffe488" count={6} size={0.12} />
        </>
      ),
    },

    // ---- 4.read (2.00s) -> 2 PHYSICAL BOOK-READING CUTS! (ZERO EMPTY HANDS!) ----
    {
      cue: "4.read",
      ...cam.push({ on: on(PLACE.cabin, 0.0, 1.15, -1.2), dist: 6.4, to: 5.4, yaw: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-book")],
      note: "Physical book reading (ZERO empty hands!): Server Owner lifts the open Signed Book in BOTH hands (`holdBookPose`) and freezes completely with glowing `!` badge!",
      stage: (t) => (
        <group key="owner-book" position={on(PLACE.cabin, 0.0, Math.sin(Math.min(1, t * 2) * Math.PI) * 0.06, -1.2)}>
          <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown badge="!" badgePopStart={0.35} rotationY={0.18} pose={holdBookPose(ramp(t, 0, 0.35))} face="wow">
            <HeldSignedBook open scale={1.25} />
          </ServerPlayer>
        </group>
      ),
    },
    {
      cue: "4.read",
      cut: 1.0,
      ...cam.front({ actor: on(PLACE.cabin, 0.0, 0, -1.2), facing: 0.12, dist: 5.8, to: 5.0, side: -16, pitch: 6, fov: 44, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-freeze")],
      note: "Frozen shock close-up: Server Owner stares wide-eyed down at the open book held firmly in his hands as tears form!",
      stage: (t) => (
        <group key="owner-freeze" position={on(PLACE.cabin, 0.0, Math.sin(t * 3) * 0.03, -1.2)}>
          <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown badge="!" badgePopStart={0} rotationY={0.14} pose={holdBookPose(1)} tears={0.7} face="wow">
            <HeldSignedBook open scale={1.3} />
          </ServerPlayer>
        </group>
      ),
    },

    // ---- 4.note (3.33s!) -> 2 devastating emotional cuts: readable giant OpenBookPage -> Owner's tearful vow! ----
    {
      cue: "4.note",
      ...cam.push({ on: on(PLACE.cabin, 0, 1.55, -1.3), dist: 5.8, to: 4.8, yaw: 6, pitch: 4, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subProp("open-note", [0, 0, 0], [1.9, 1.35, 0.3])],
      note: "Hero emotional close-up on Owen's handwritten parchment pages: IF I NAME THEM, THEY STAY. NO MORE GOODBYES.",
      stage: (t) => (
        <group key="open-note" position={on(PLACE.cabin, 0, 1.55 + Math.sin(t * 3.5) * 0.06, -1.3)} scale={0.94 + ease(ramp(t, 0, 0.8)) * 0.14}>
          <OpenBookPage lines={["IF I NAME THEM,", "THEY STAY.", "", "NO MORE GOODBYES."]} scale={1.05} />
        </group>
      ),
    },
    {
      cue: "4.note",
      cut: 1.75,
      ...cam.front({ actor: on(PLACE.cabin, 0, 0, -1.2), facing: 0.1, dist: 6.0, to: 5.1, side: 16, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-vow")],
      note: "Resolute turning point: Crowned Server Owner closes the book with tears in his eyes and steps forward determined!",
      stage: (t) => {
        const step = moveBetween(on(PLACE.cabin, 0, 0, -1.3), on(PLACE.cabin, 0, 0, -0.8), t, 0.4, 1.2);
        return (
          <group key="owner-vow" position={step.position}>
            <ServerPlayer role="owner" nameTag="Owner" nameTagColor="#ffd54f" crown rotationY={0.14} animation={step.moving ? "walk" : "point"} animDistance={step.animDistance} tears={1} face="brave" time={fastClock(t, 1.8)}>
              <HeldSignedBook open={false} scale={1.15} />
            </ServerPlayer>
          </group>
        );
      },
    },
  ],
});
