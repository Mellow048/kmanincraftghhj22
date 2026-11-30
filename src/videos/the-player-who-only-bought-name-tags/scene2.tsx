import type React from "react";
import {
  Glow,
  GrandpaAvatar,
  GrandpaPhotoFrame,
  MomAvatar,
  NameTagProp,
  OpenBookPage,
  OpeningChest,
  Owen,
  PLACE,
  ServerPlayer,
  WolfPet,
  WritableBook,
  cam,
  ease,
  moveBetween,
  on,
  ramp,
  storyScene,
  subPet,
  subPlayer,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Scene 2 (12 shots): IRL Late-Night Bedroom + Grandpa Photo + Signed Book Silence!
 * Cues: 3.desk .. 4.note
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Behind The Screen",
  shots: [
    {
      cue: "3.desk",
      ...cam.sweep({ on: on(PLACE.irl, -0.3, 1.1, -1.2), dist: 6.4, distTo: 5.4, fromYaw: 28, toYaw: 8, pitch: 10, fov: 46 }),
      zone: "irl",
      look: "lantern-night",
      hud: { clock: "REAL LIFE · 10:15 PM" },
      subjects: [subPlayer("owen-irl", false)],
      note: "Emotional transition to IRL bedroom: Owen sits quietly at his glowing monitor in the dark blue bedroom.",
      stage: (t) => (
        <group key="owen-irl" position={on(PLACE.irl, -0.6, 0, -0.8)} rotation={[0, Math.PI + Math.sin(t * 2) * 0.08, 0]}>
          <Owen animation="sit" face="uneasy" tears={0.7} time={t} />
        </group>
      ),
    },
    {
      cue: "3.photo",
      ...cam.sweep({ on: on(PLACE.irl, 0.85, 1.18, -1.65), dist: 2.8, distTo: 2.15, fromYaw: -22, toYaw: 10, pitch: 4, fov: 40 }),
      zone: "irl",
      look: "lantern-night",
      subjects: [subProp("photo-focus", [0, 0.34, 0], [0.72, 0.68, 0.14])],
      note: "Intimate push-in onto the glowing wooden framed photo of Grandpa, young Owen, and a tiny wolf beside the monitor.",
      stage: (t) => (
        <>
          <group key="photo-focus" position={on(PLACE.irl, 0.85, 0.86, -1.65)} rotation={[0, -0.3 + Math.sin(t * 2.2) * 0.04, 0]} scale={0.82}>
            <GrandpaPhotoFrame />
          </group>
          <Glow position={on(PLACE.irl, 0.85, 1.2, -1.55)} size={1.1} color="#ffe09e" opacity={0.34 + 0.1 * Math.sin(t * 4)} />
        </>
      ),
    },
    {
      cue: "3.grandpa",
      ...cam.sweep({ on: on(PLACE.irl, 0.05, 1.15, -0.8), dist: 7.0, distTo: 6.0, fromYaw: -20, toYaw: 14, pitch: 8, fov: 46 }),
      zone: "irl",
      look: "overworld-golden",
      hud: { filter: "sepia", clock: "ONE MONTH AGO" },
      subjects: [subPlayer("grandpa", false), subPlayer("owen-young", false)],
      note: "Warm golden memory: silver-haired Grandpa smiling kindly beside young Owen at the desk.",
      stage: (t) => (
        <>
          <group key="grandpa" position={on(PLACE.irl, 0.65, 0, -0.85)} rotation={[0, -0.45 + Math.sin(t * 2) * 0.14, 0]}>
            <GrandpaAvatar animation="wave" face="smile" time={t} />
          </group>
          <group key="owen-young" position={on(PLACE.irl, -0.55, 0, -0.85)} rotation={[0, 0.35 - Math.sin(t * 2) * 0.12, 0]}>
            <Owen animation="wave" face="grin" time={t} />
          </group>
          <Glow position={on(PLACE.irl, 0.1, 1.5, -0.8)} size={2.4} color="#ffd88c" opacity={0.28} />
        </>
      ),
    },
    {
      cue: "3.teach",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.9, 0), dist: 9.2, distTo: 7.8, fromYaw: 24, toYaw: -16, pitch: 12, fov: 46 }),
      zone: "meadow",
      look: "overworld-golden",
      hud: { filter: "sepia" },
      subjects: [subPlayer("grandpa"), subPlayer("owen"), subPet("wolf")],
      note: "Golden memory inside Minecraft: Grandpa and Owen taming the bright yellow-collared wolf together in the flowers.",
      stage: (t) => (
        <>
          <group key="grandpa" position={on(PLACE.meadow, -1.0, 0, -0.4)} rotation={[0, 0.55 + Math.sin(t * 2.4) * 0.14, 0]}>
            <GrandpaAvatar animation="wave" face="grin" time={t} />
          </group>
          <group key="owen" position={on(PLACE.meadow, 1.0, 0, -0.4)} rotation={[0, -0.55, 0]}>
            <Owen animation="jump" face="laugh" time={t} />
          </group>
          <group key="wolf" position={on(PLACE.meadow, 0, Math.abs(Math.sin(t * 5)) * 0.16, 0.7)}>
            <WolfPet collar="#f5d442" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "3.mom",
      ...cam.sweep({ on: on(PLACE.irl, 0.15, 1.15, -0.65), dist: 7.8, distTo: 6.6, fromYaw: -16, toYaw: 14, pitch: 8, fov: 48 }),
      zone: "irl",
      look: "lantern-night",
      subjects: [subPlayer("owen-irl", false), subPlayer("mom", false)],
      note: "Back in the moonlit bedroom: Owen's Mom steps softly beside him, resting a comforting hand toward his shoulder.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.irl, 1.05, 0, -0.45), on(PLACE.irl, 0.45, 0, -0.75), t, 0, 1.3);
        return (
          <>
            <group key="owen-irl" position={on(PLACE.irl, -0.55, 0, -0.8)} rotation={[0, 0.25, 0]}>
              <Owen animation="sit" face="uneasy" tears={0.9} time={t} />
            </group>
            <group key="mom" position={w.position} rotation={[0, -0.8, 0]}>
              <MomAvatar animation={w.moving ? "walk" : "reach"} animDistance={w.animDistance} face="smile" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.fear",
      ...cam.sweep({ on: on(PLACE.irl, -0.4, 1.1, -0.8), dist: 5.8, distTo: 4.8, fromYaw: 24, toYaw: -10, pitch: 8, fov: 44 }),
      zone: "irl",
      look: "lantern-night",
      subjects: [subPlayer("owen-irl", false)],
      note: "Quiet close-in on Owen bowing his head gently as tears fall in the soft monitor glow.",
      stage: (t) => (
        <group key="owen-irl" position={on(PLACE.irl, -0.45, 0, -0.8)} rotation={[0, Math.sin(t * 1.6) * 0.1, 0]}>
          <Owen animation="cower" face="uneasy" tears={1.0} time={t} />
        </group>
      ),
    },
    {
      cue: "3.why",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.9, 0.2), dist: 7.8, distTo: 6.6, fromYaw: -26, toYaw: 20, pitch: 12, fov: 46 }),
      zone: "meadow",
      look: "overworld-day",
      hud: { banner: { text: "NAME TAG = NEVER DESPAWNS", color: "#ffe052" } },
      subjects: [subPet("wolf"), subProp("tag-glow", [0, 0, 0], [0.6, 0.4, 0.2])],
      note: "Bright golden aura radiates from a floating Name Tag over Grandpa the wolf — pure vanilla Minecraft truth!",
      stage: (t) => (
        <>
          <group key="wolf" position={on(PLACE.meadow, 0, 0, 0.2)}>
            <WolfPet nameTag="Grandpa" collar="#f5d442" time={t} />
          </group>
          <group key="tag-glow" position={on(PLACE.meadow, 0, 1.72 + Math.sin(t * 5) * 0.1, 0.2)} rotation={[0, t * 2.0, 0]}>
            <NameTagProp scale={1.4} />
          </group>
          <Glow position={on(PLACE.meadow, 0, 1.65, 0.2)} size={1.8} color="#ffe885" opacity={0.35} />
        </>
      ),
    },
    {
      cue: "3.keep",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 1.0, 0.1), dist: 8.8, distTo: 7.4, fromYaw: 24, toYaw: -18, pitch: 12, fov: 46 }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subPlayer("owen"), subPet("wolf")],
      note: "Owen beams softly in golden sunshine right beside Grandpa the wolf — one world where friends stay forever.",
      stage: (t) => (
        <>
          <group key="owen" position={on(PLACE.meadow, -0.75, 0, 0.1)} rotation={[0, 0.5 + Math.sin(t * 2) * 0.15, 0]}>
            <Owen animation="wave" face="smile" time={t} />
          </group>
          <group key="wolf" position={on(PLACE.meadow, 0.75, Math.abs(Math.sin(t * 4.5)) * 0.12, 0.2)}>
            <WolfPet rotationY={-0.5} nameTag="Grandpa" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "4.check",
      ...cam.sweep({ on: on(PLACE.cabin, 0, 1.1, -0.6), dist: 7.0, distTo: 5.8, fromYaw: -28, toYaw: 12, pitch: 10, fov: 46 }),
      zone: "cabin",
      look: "overworld-day",
      hud: { clock: "NEXT MORNING" },
      subjects: [subPlayer("owner")],
      note: "Next morning: the crowned Server Owner steps quietly inside Owen's wooden cabin looking around.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.cabin, -1.2, 0, 1.2), on(PLACE.cabin, -0.2, 0, -0.4), t, 0, 1.5);
        return (
          <>
            <group key="owner" position={w.position} rotation={[0, w.rotationY, 0]}>
              <ServerPlayer role="owner" crown nameTag="Owner" animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="uneasy" time={t} />
            </group>
            <OpeningChest position={on(PLACE.cabin, 0.2, 0, -1.8)} open={0} />
          </>
        );
      },
    },
    {
      cue: "4.chest",
      ...cam.sweep({ on: on(PLACE.cabin, -0.15, 1.0, -1.2), dist: 8.2, distTo: 7.0, fromYaw: 16, toYaw: -12, pitch: 12, fov: 46 }),
      zone: "cabin",
      look: "overworld-day",
      subjects: [subPlayer("owner"), subProp("book-rise", [0, 0.2, 0], [0.55, 0.4, 0.45])],
      note: "The Owner lifts the wooden chest lid — inside glows a single crimson-and-gold signed book!",
      stage: (t) => {
        const open = ease(ramp(t, 0.15, wordAt("4.chest", "signed") + 0.2));
        return (
          <>
            <group key="owner" position={on(PLACE.cabin, -0.8, 0, -0.8)} rotation={[0, 0.7, 0]}>
              <ServerPlayer role="owner" crown animation="reach" face="wow" time={t} />
            </group>
            <OpeningChest position={on(PLACE.cabin, 0.35, 0, -1.6)} open={open} />
            <group key="book-rise" position={on(PLACE.cabin, 0.35, 0.82 + open * 0.55, -1.55)}>
              <WritableBook />
            </group>
            <Glow position={on(PLACE.cabin, 0.35, 1.25, -1.55)} size={1.2} color="#ffdf8a" opacity={0.35 * open} />
          </>
        );
      },
    },
    {
      cue: "4.read",
      ...cam.sweep({ on: on(PLACE.cabin, -0.15, 1.3, -0.8), dist: 9.2, distTo: 8.0, fromYaw: -10, toYaw: 10, pitch: 6, fov: 48 }),
      zone: "cabin",
      look: "lantern-night",
      subjects: [subPlayer("owner"), subProp("book-page", [0, 0, 0], [1.35, 1.55, 0.2])],
      stillReason: "held-beat",
      note: "MUSIC STOPS DEAD SILENT: the Owner freezes wide-eyed as Owen's signed book opens wide in mid-air!",
      stage: (t) => {
        const prog = ease(ramp(t, 0.1, 1.6));
        return (
          <>
            <group key="owner" position={on(PLACE.cabin, -0.85, 0, -0.7)} rotation={[0, 0.6, 0]}>
              <ServerPlayer role="owner" crown animation="hold" face="wow" time={t} />
            </group>
            <group key="book-page" position={on(PLACE.cabin, 0.4, 1.5, -0.8)}>
              <OpenBookPage
                header="Owen's Book"
                lines={["If I name them,", "they stay."]}
                progress={prog}
                position={[0, 0, 0]}
                scale={0.85}
              />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.note",
      ...cam.sweep({ on: on(PLACE.cabin, 0, 1.55, -0.8), dist: 5.4, distTo: 4.5, fromYaw: 8, toYaw: -8, pitch: 4, fov: 44 }),
      zone: "cabin",
      look: "lantern-night",
      subjects: [subProp("book-page", [0, 0, 0], [1.4, 1.6, 0.2])],
      stillReason: "held-beat",
      note: "Still in pure hush: close emotional push onto the full handwritten page — 'If I name them, they stay. No more goodbyes.'",
      stage: (t) => {
        const prog = 0.45 + 0.55 * ease(ramp(t, 0, wordAt("4.note", "goodbyes") + 0.2));
        return (
          <group key="book-page" position={on(PLACE.cabin, 0, 1.55, -0.8)}>
            <OpenBookPage
              header="Page 1 of 1"
              lines={["If I name them,", "they stay.", "", "No more goodbyes."]}
              progress={prog}
              position={[0, 0, 0]}
              scale={1.0}
            />
          </group>
        );
      },
    },
  ],
});
