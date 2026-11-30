import type React from "react";
import {
  FramedGrandpaPhoto,
  GrandpaActor,
  NameTag3D,
  OpenBookPage,
  OpeningChest,
  PLACE,
  ServerPlayer,
  WolfPet,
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
 * Film 2 Scene 2 (12 shots): IRL Bedroom Reveal + Framed Grandpa Photo + Memory Flashback + Mom Comfort + Owner Discovers Signed Book!
 * Cues: 3.desk .. 4.note
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Behind The Screen",
  shots: [
    {
      cue: "3.desk",
      ...cam.sweep({ on: on(PLACE.bedroom, 0.2, 1.15, -1.1), dist: 6.4, distTo: 5.2, fromYaw: -22, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "bedroom",
      look: "warm-room",
      hud: { clock: "REAL LIFE · OWEN'S ROOM" },
      subjects: [subActor("owen-irl")],
      note: "Intimate IRL bedroom cutaway inside the enclosed ComputerRoomMap: Owen stands quietly beside his softly glowing Minecraft gaming desk.",
      stage: (t) => (
        <group key="owen-irl" position={on(PLACE.bedroom, 0.85, Math.sin(t * 2.2) * 0.015, -0.7)}>
          <ServerPlayer role="hero" rotationY={-0.35} animation="idle" face="sad" tears={0.55} time={t} />
        </group>
      ),
    },
    {
      cue: "3.photo",
      ...cam.sweep({ on: on(PLACE.bedroom, 0.56, 1.05, -2.52), dist: 3.1, distTo: 2.3, fromYaw: 28, toYaw: -10, pitch: 6, fov: 44 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subProp("desk-photo", [0, 0.26, 0], [0.55, 0.58, 0.15])],
      note: "Tender close-up push straight into the warm gold-framed photo sitting beside Owen's PC monitor — Grandpa, young Owen, and a yellow-collared wolf!",
      stage: (t) => (
        <group key="desk-photo" position={on(PLACE.bedroom, 0.56, 0.8 + Math.sin(t * 2.5) * 0.008, -2.52)}>
          <FramedGrandpaPhoto rotationY={-0.32} scale={0.95} />
        </group>
      ),
    },
    {
      cue: "3.grandpa",
      ...cam.sweep({ on: on(PLACE.bedroom, 0.1, 1.15, -0.5), dist: 6.8, distTo: 5.6, fromYaw: -38, toYaw: -12, pitch: 12, fov: 48 }),
      zone: "bedroom",
      look: "warm-room",
      hud: { clock: "ONE MONTH AGO" },
      subjects: [subActor("owen-sad")],
      note: "Quiet emotional portrait: Owen steps gently near his desk holding the framed photo of Grandpa close to his heart.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.bedroom, -0.5, 0, -0.7), on(PLACE.bedroom, 0.1, 0, -0.2), t, 0, 1.4);
        return (
          <group key="owen-sad" position={w.position}>
            <ServerPlayer role="hero" rotationY={w.moving ? w.rotationY : 0.28} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="sad" tears={0.8} time={t}>
              <FramedGrandpaPhoto position={[0, -0.1, 0.18]} scale={0.62} />
            </ServerPlayer>
          </group>
        );
      },
    },
    {
      cue: "3.teach",
      ...cam.sweep({ on: on(PLACE.bedroom, 0, 1.15, -0.6), dist: 7.4, distTo: 6.2, fromYaw: 24, toYaw: -18, pitch: 10, fov: 48 }),
      zone: "bedroom",
      look: "overworld-golden",
      hud: { clock: "MEMORY · WITH GRANDPA" },
      subjects: [subActor("grandpa"), subActor("young-owen")],
      note: "Warm golden memory flashback: silver-haired Grandpa stands smiling right beside Owen teaching him how to tame wolves together!",
      stage: (t) => (
        <>
          <group key="grandpa" position={on(PLACE.bedroom, -0.85, Math.sin(t * 2.2) * 0.015, -0.65)}>
            <GrandpaActor rotationY={0.45} animation="talk" time={t} />
          </group>
          <group key="young-owen" position={on(PLACE.bedroom, 0.75, Math.sin(t * 2.6 + 1) * 0.015, -0.6)}>
            <ServerPlayer role="hero" scale={0.92} rotationY={-0.35} animation="wave" face="laugh" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "3.mom",
      ...cam.sweep({ on: on(PLACE.bedroom, 0, 1.15, -0.4), dist: 8.2, distTo: 7.0, fromYaw: -20, toYaw: 16, pitch: 9, fov: 48 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("mom"), subActor("owen-mom")],
      note: "Back to present: Owen's Mom walks softly across the bedroom resting a comforting hand on Owen's shoulder.",
      stage: (t) => {
        const wm = moveBetween(on(PLACE.bedroom, -1.05, 0, -0.5), on(PLACE.bedroom, -0.45, 0, -0.35), t, 0, 1.45);
        return (
          <>
            <group key="mom" position={wm.position}>
              <ServerPlayer role="mom" rotationY={wm.moving ? wm.rotationY : 0.65} animation={wm.moving ? "walk" : "reach"} animDistance={wm.animDistance} face="sad" time={t} />
            </group>
            <group key="owen-mom" position={on(PLACE.bedroom, 0.65, 0, -0.45)}>
              <ServerPlayer role="hero" rotationY={-0.25} animation="idle" face="sad" tears={0.75} time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.fear",
      ...cam.front({ actor: on(PLACE.bedroom, 0.3, 0, -0.4), facing: 0, dist: 5.4, to: 4.4, side: 38, pitch: 8, fov: 46 }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("owen-fear")],
      note: "Quiet diagonal close-up on Owen's tearful expression as he holds a glowing paper Name Tag.",
      stage: (t) => (
        <group key="owen-fear" position={on(PLACE.bedroom, 0.3, Math.sin(t * 2) * 0.015, -0.4)}>
          <ServerPlayer role="hero" rotationY={0.22} animation="cower" face="sad" tears={0.9} time={t}>
            <NameTag3D position={[0, 0, 0.14]} scale={0.75} glow={0.35} />
          </ServerPlayer>
        </group>
      ),
    },
    {
      cue: "3.why",
      ...cam.sweep({ on: on(PLACE.meadow, -0.6, 1.0, 0.8), dist: 8.6, distTo: 7.4, fromYaw: -22, toYaw: 18, pitch: 12, fov: 48 }),
      zone: "meadow",
      look: "overworld-golden",
      hud: { banner: { text: "NAME TAGS = NEVER DESPAWN", color: "#ffd84a" } },
      subjects: [subProp("why-tag", [0, 0.25, 0], [0.6, 0.4, 0.25]), subProp("why-wolf", [0, 0.45, 0], [0.7, 0.8, 0.9])],
      note: "Warm golden Minecraft mechanic reveal: a gleaming Name Tag floats softly down onto Grandpa the wolf sealing his permanent place in the world!",
      stage: (t) => {
        const drop = ease(ramp(t, 0.1, wordAt("3.why", "stop") + 0.2));
        return (
          <>
            <group key="why-wolf" position={on(PLACE.meadow, -0.6, 0, 0.8)}>
              <WolfPet rotationY={0.25} sit collar="#ffd84a" nameTag="Grandpa" scale={1.15} time={t} />
            </group>
            <group key="why-tag" position={on(PLACE.meadow, -0.6, 2.35 - drop * 0.72, 1.05)}>
              <NameTag3D rotation={[0.08, Math.sin(t * 2.5) * 0.3, 0.08]} scale={1.4} glow={0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.keep",
      ...cam.sweep({ on: on(PLACE.meadow, -0.6, 1.1, 0.8), dist: 9.2, distTo: 8.0, fromYaw: 28, toYaw: -14, pitch: 10, fov: 48 }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subActor("owen-keep"), subProp("keep-wolf", [0, 0.45, 0], [0.7, 0.8, 0.9])],
      note: "Golden-hour promise: Owen walks peacefully through the cherry blossoms with Grandpa trotting loyally right by his side.",
      stage: (t) => {
        const wo = moveBetween(on(PLACE.meadow, -1.1, 0, -0.4), on(PLACE.meadow, -0.9, 0, 1.6), t, 0, 1.85);
        const ww = moveBetween(on(PLACE.meadow, 0.1, 0, -0.2), on(PLACE.meadow, 0.2, 0, 1.8), t, 0.08, 1.9);
        return (
          <>
            <group key="owen-keep" position={wo.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={wo.rotationY} animation={wo.moving ? "walk" : "idle"} animDistance={wo.animDistance} face="smile" time={t} />
            </group>
            <group key="keep-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance} collar="#ffd84a" nameTag="Grandpa" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.check",
      ...cam.sweep({ on: on(PLACE.cabin, 0.1, 1.15, 0.2), dist: 8.4, distTo: 7.2, fromYaw: -20, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "cabin",
      look: "warm-room",
      hud: { clock: "NEXT MORNING · OWEN'S CABIN" },
      subjects: [subActor("owner"), subProp("cabin-chest", [0, 0.45, 0], [0.95, 0.9, 0.95])],
      note: "Next morning inside Owen's warm oak cabin: the gold-crowned Server Owner walks forward across the red rug spotting a lone wooden chest.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.cabin, -0.8, 0, -1.4), on(PLACE.cabin, -0.5, 0, 0.1), t, 0, 1.5);
        return (
          <>
            <group key="owner" position={w.position}>
              <ServerPlayer role="owner" nameTag="Owner" crown rotationY={w.moving ? w.rotationY : 0.45} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="uneasy" time={t} />
            </group>
            <group key="cabin-chest" position={on(PLACE.cabin, 0.75, 0, 0.35)}>
              <OpeningChest rotationY={-0.45} open={0} contents="book" />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.chest",
      ...cam.sweep({ on: on(PLACE.cabin, 0.75, 0.85, 0.35), dist: 4.8, distTo: 3.6, fromYaw: 28, toYaw: -10, pitch: 16, fov: 46 }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subProp("open-chest", [0, 0.45, 0], [0.95, 0.95, 0.95])],
      note: "The oak chest lid hinges smoothly open revealing a single warm glowing signed leather Book & Quill resting inside!",
      stage: (t) => {
        const open = ease(ramp(t, 0.1, wordAt("4.chest", "book") + 0.2));
        return (
          <group key="open-chest" position={on(PLACE.cabin, 0.75, open * 0.02, 0.35)}>
            <OpeningChest rotationY={-0.45} open={open} contents="book" scale={1.15} />
          </group>
        );
      },
    },
    {
      cue: "4.read",
      ...cam.front({ actor: on(PLACE.cabin, -0.1, 0, 0.1), facing: 0, dist: 5.4, to: 4.2, side: -22, pitch: 8, fov: 46 }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-read")],
      note: "The Server Owner steps up reading the signed book and freezes in stunned realization!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.cabin, -0.5, 0, -0.4), on(PLACE.cabin, -0.1, 0, 0.2), t, 0, 1.15);
        return (
          <group key="owner-read" position={w.position}>
            <ServerPlayer role="owner" nameTag="Owner" crown badge="!" badgePopStart={wordAt("4.read", "froze")} rotationY={0.18} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="wow" time={t} />
          </group>
        );
      },
    },
    {
      cue: "4.note",
      ...cam.sweep({ on: on(PLACE.cabin, 0, 1.55, -0.4), dist: 5.8, distTo: 5.0, fromYaw: -8, toYaw: 8, pitch: 4, fov: 48 }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subProp("book-page", [0, 0, 0], [1.75, 2.05, 0.15])],
      note: "Hero emotional beat: the huge parchment Book Page fills the frame typing Owen's heartfelt message line by line!",
      stage: (t) => {
        const prog = ease(ramp(t, 0.08, 1.9));
        return (
          <group key="book-page" position={on(PLACE.cabin, 0, 1.55 + Math.sin(t * 2) * 0.02, -0.4)}>
            <OpenBookPage
              position={[0, 0, 0]}
              header="Owen's Journal"
              lines={["If I name them,", "they stay.", "", "No more goodbyes."]}
              progress={prog}
              scale={1.08}
            />
          </group>
        );
      },
    },
  ],
});
