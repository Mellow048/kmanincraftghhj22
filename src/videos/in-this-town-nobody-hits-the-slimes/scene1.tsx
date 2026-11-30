import type React from "react";
import {
  BroomProp,
  Bubble,
  Glow,
  Holt,
  Kai,
  MayorOak,
  MelonBlock,
  PLACE,
  Player,
  Puffs,
  ROBE,
  Sam,
  Slime,
  Villager,
  WarningPost,
  WoodenSwordProp,
  cam,
  ease,
  moveBetween,
  on,
  pop,
  ramp,
  slimeHop,
  storyScene,
  subAdult,
  subKid,
  subProp,
  subSlime,
  timing,
  wordAt,
} from "./kit";

/**
 * Scene 1 (15 shots): Bright Daylight Hook + Village Rules + Holt's Forge & Tiny Slime Clue.
 * Every shot is 9:16-safe (subjects staged in depth & tight horizontal spread inside phone safe frame).
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Nobody Hits The Slimes",
  shots: [
    {
      cue: "1.hook",
      ...cam.sweep({ on: on(PLACE.village, -0.4, 1.1, 1.7), dist: 9.8, distTo: 8.6, fromYaw: -16, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      hud: { clock: "NO SLIME HITTING" },
      subjects: [subSlime("king-slime", 2.0), subKid("sam")],
      note: "Bright Frame-1 daylight hook: huge neon-green slime hops right in the middle of the sunny square as Sam freezes in shock.",
      stage: (t) => {
        const hop = slimeHop(t, 0.52, 4.4, 0.4);
        const step = moveBetween(on(PLACE.village, -1.25, 0, 2.5), on(PLACE.village, -1.45, 0, 3.1), t, 0.15, 1.4);
        return (
          <>
            <group key="king-slime" position={on(PLACE.village, 0.55, hop.y, 0.7)}>
              <Slime size={2.0} squash={hop.squash} rotationY={-0.3} mood="happy" />
            </group>
            <group key="sam" position={step.position} rotation={[0, 0.55, 0]}>
              <Sam animation={step.moving ? "walk" : "panic"} animDistance={step.animDistance} face="wow" time={t} />
            </group>
            <Villager robe={ROBE.brown} position={on(PLACE.village, 3.2, 0, -1.0)} rotationY={-0.6} lean={0.18} />
            <Villager robe={ROBE.blue} position={on(PLACE.village, -3.5, 0, -1.4)} rotationY={0.5} lean={0.22} />
          </>
        );
      },
    },
    {
      cue: "1.block",
      ...cam.sweep({ on: on(PLACE.village, -4.8, 1.15, -2.0), dist: 9.2, distTo: 8.0, fromYaw: 52, toYaw: 28, pitch: 10, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subSlime("bakery-slime", 1.95), subAdult("baker")],
      note: "A giant 2-block slime bounces right in front of the red-roofed bakery door while the baker panics off to the side.",
      stage: (t) => {
        const hop = slimeHop(t, 0.42, 4.2, 1.0);
        return (
          <>
            <group key="bakery-slime" position={on(PLACE.village, -5.6, hop.y, -2.4)}>
              <Slime size={1.95} squash={hop.squash} rotationY={Math.PI / 2} mood="calm" />
            </group>
            <group key="baker" position={on(PLACE.village, -3.6, 0, -0.6)} rotation={[0, -0.95, 0]}>
              <Player who={2} animation="panic" face="fear" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.freeze",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.05, 1.9), dist: 10.6, distTo: 9.4, fromYaw: 14, toYaw: -14, pitch: 9, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subAdult("v1"), subAdult("v2"), subAdult("v3")],
      note: "Three villagers freeze mid-step and tiptoe backwards in unison away from the slime-filled square.",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.village, -1.25, 0, 1.4), on(PLACE.village, -1.25, 0, 2.6), t, wordAt("1.freeze", "tiptoed") - 0.1, wordAt("1.freeze", "backwards") + 0.35);
        const w2 = moveBetween(on(PLACE.village, 0, 0, 1.0), on(PLACE.village, 0, 0, 2.2), t, wordAt("1.freeze", "tiptoed") - 0.1, wordAt("1.freeze", "backwards") + 0.35);
        const w3 = moveBetween(on(PLACE.village, 1.25, 0, 1.4), on(PLACE.village, 1.25, 0, 2.6), t, wordAt("1.freeze", "tiptoed") - 0.1, wordAt("1.freeze", "backwards") + 0.35);
        return (
          <>
            <group key="v1" position={w1.position} rotation={[0, 0.15, 0]}>
              <Player who={1} animation={w1.moving ? "creep" : "cower"} animDistance={w1.animDistance} face="fear" time={t} />
            </group>
            <group key="v2" position={w2.position} rotation={[0, 0, 0]}>
              <Player who={4} animation={w2.moving ? "creep" : "cower"} animDistance={w2.animDistance} face="uneasy" time={t} />
            </group>
            <group key="v3" position={w3.position} rotation={[0, -0.15, 0]}>
              <Player who={6} animation={w3.moving ? "creep" : "cower"} animDistance={w3.animDistance} face="wow" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.rule",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.15, -3.0), dist: 9.8, distTo: 8.6, fromYaw: -14, toYaw: 14, pitch: 8, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      hud: { banner: { text: "DO NOT HIT SLIMES!", color: "#ff4b3e" } },
      subjects: [subAdult("mayor"), subProp("warn-sign", [0, 1.0, 0], [1.1, 1.9, 0.4])],
      note: "Mayor Oak slams a big red NO HIT sign into the square and shakes his finger sternly.",
      stage: (t) => {
        const s = pop(t, wordAt("1.rule", "red"));
        return (
          <>
            <group key="mayor" position={on(PLACE.village, -0.95, 0, -2.8)} rotation={[0, 0.3, 0]}>
              <MayorOak animation="point" face="angry" time={t} />
            </group>
            <group key="warn-sign" position={on(PLACE.village, 0.95, 0, -3.1)} scale={Math.max(0.35, s)}>
              <WarningPost rotationY={-0.15} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.broom",
      ...cam.sweep({ on: on(PLACE.forge, 0, 1.05, -0.9), dist: 9.8, distTo: 8.6, fromYaw: 14, toYaw: -14, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "overworld-golden",
      hud: { filter: "sepia", clock: "LAST YEAR" },
      subjects: [subAdult("holt"), subSlime("big-slime", 1.5)],
      note: "Flashback at the forge: Blacksmith Holt swings a wooden broom straight into a bouncing slime.",
      stage: (t) => {
        const swing = ease(ramp(t, wordAt("1.broom", "swatted") - 0.1, wordAt("1.broom", "broom") + 0.15));
        const hop = slimeHop(t, 0.32, 4.8, 0.2);
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -1.1, 0, -0.8)} rotation={[0, 0.9, 0]}>
              <Holt animation="reach" face="angry" time={t} />
              <BroomProp position={[0.45, 1.05, 0.35]} rotation={[0.4 + swing * 1.15, 0, -0.3]} />
            </group>
            <group key="big-slime" position={on(PLACE.forge, 0.85, hop.y, -1.0)}>
              <Slime size={1.5} squash={swing > 0.6 ? 0.6 : hop.squash} rotationY={-0.8} mood={swing > 0.5 ? "scared" : "calm"} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.split",
      ...cam.sweep({ on: on(PLACE.forge, 0, 0.95, -0.8), dist: 13.0, distTo: 11.4, fromYaw: -24, toYaw: 20, pitch: 18, fov: 50 }),
      zone: "forge",
      look: "overworld-golden",
      hud: { filter: "sepia", banner: { text: "1 SLIME → 4 SLIMES!", color: "#6be84d" } },
      subjects: [subAdult("holt"), subSlime("m1", 0.9), subSlime("m2", 0.9), subSlime("m3", 0.9), subSlime("m4", 0.9)],
      note: "Pop, pop! Four medium green slimes bounce wildly around a startled Blacksmith Holt near his furnace.",
      stage: (t) => {
        const burst = 0.55 + 0.45 * ease(ramp(t, 0.08, 0.75));
        return (
          <>
            <group key="holt" position={on(PLACE.forge, 0, 0, -2.1)} rotation={[0, 0, 0]}>
              <Holt animation="panic" face="wow" time={t} />
            </group>
            {[
              { k: "m1", x: -1.65 * burst, z: -0.65, ph: 0.2 },
              { k: "m2", x: -0.92 * burst, z: 1.05 * burst, ph: 1.5 },
              { k: "m3", x: 0.92 * burst, z: 1.05 * burst, ph: 2.7 },
              { k: "m4", x: 1.65 * burst, z: -0.65, ph: 4.1 },
            ].map((s) => {
              const h = slimeHop(t, 0.62, 5.5, s.ph);
              return (
                <group key={s.k} position={on(PLACE.forge, s.x, h.y, s.z)}>
                  <Slime size={0.9} squash={h.squash} mood="happy" />
                </group>
              );
            })}
            <Puffs position={on(PLACE.forge, 0, 0.8, -0.2)} color="#75eb52" count={8} size={0.22} />
          </>
        );
      },
    },
    {
      cue: "1.own",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.15, 0.8), dist: 12.2, distTo: 10.6, fromYaw: 46, toYaw: 22, pitch: 18, fov: 50 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subSlime("s-left", 1.75), subSlime("s-right", 1.8), subAdult("mayor")],
      note: "Two enormous slimes parade boldly down Main Street like kings while Mayor Oak shrinks back.",
      stage: (t) => {
        const h1 = slimeHop(t, 0.48, 4.0, 0.2);
        const h2 = slimeHop(t, 0.52, 4.4, 2.0);
        const walk = ease(ramp(t, 0, 2.1));
        return (
          <>
            <group key="s-left" position={on(PLACE.village, -1.25, h1.y, -0.2 + walk * 1.4)}>
              <Slime size={1.75} squash={h1.squash} mood="happy" />
            </group>
            <group key="s-right" position={on(PLACE.village, 1.35, h2.y, 0.6 + walk * 1.1)}>
              <Slime size={1.8} squash={h2.squash} mood="calm" />
            </group>
            <group key="mayor" position={on(PLACE.village, 0, 0, -2.5)} rotation={[0, 0, 0]}>
              <MayorOak animation="cower" face="uneasy" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.bench",
      ...cam.sweep({ on: on(PLACE.village, -5.2, 1.1, 4.4), dist: 8.4, distTo: 7.2, fromYaw: 78, toYaw: 102, pitch: 12, fov: 46 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subSlime("bench-slime", 1.4, false), subKid("kid-school")],
      note: "A chunky slime sprawls happily across the wooden school bench while a kid sighs with hands up.",
      stage: (t) => {
        const sq = 0.22 + 0.14 * Math.sin(t * 4.5);
        return (
          <>
            <group key="bench-slime" position={on(PLACE.village, -6.35, 0.62, 4.4)}>
              <Slime size={1.4} squash={sq} rotationY={Math.PI / 2} mood="happy" />
            </group>
            <group key="kid-school" position={on(PLACE.village, -4.3, 0, 4.5)} rotation={[0, -Math.PI / 2, 0]}>
              <Kai animation="lookAround" face="frown" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.market",
      ...cam.sweep({ on: on(PLACE.village, 5.4, 0.95, -1.3), dist: 9.8, distTo: 8.6, fromYaw: -82, toYaw: -102, pitch: 14, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subSlime("melon-slime", 1.55), subProp("melons", [0, 0.3, 0], [1.6, 0.7, 1.5])],
      note: "A heavy slime slams splat right over six bright green melons outside the market stall.",
      stage: (t) => {
        const hitAt = wordAt("1.market", "squashed");
        const squashed = t >= hitAt;
        const dropY = t < hitAt ? 0.9 * (1 - ease(ramp(t, 0, hitAt))) : 0;
        return (
          <>
            <group key="melon-slime" position={on(PLACE.village, 5.6, dropY, -2.1)}>
              <Slime size={1.55} squash={squashed ? 0.55 : -0.15} rotationY={-Math.PI / 2} mood="happy" />
            </group>
            <group key="melons" position={on(PLACE.village, 5.4, 0, -0.4)}>
              <MelonBlock position={[-0.52, 0, -0.3]} squashed={squashed} />
              <MelonBlock position={[0.0, 0, -0.3]} squashed={squashed} />
              <MelonBlock position={[0.52, 0, -0.3]} squashed={squashed} />
              <MelonBlock position={[-0.52, 0, 0.35]} squashed={squashed} />
              <MelonBlock position={[0.0, 0, 0.35]} squashed={squashed} />
              <MelonBlock position={[0.52, 0, 0.35]} squashed={squashed} />
            </group>
            {squashed ? <Puffs position={on(PLACE.village, 5.5, 0.25, -1.6)} color="#e84a4a" count={8} size={0.2} /> : null}
          </>
        );
      },
    },
    {
      cue: "1.wait",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.05, 1.7), dist: 11.4, distTo: 10.2, fromYaw: -12, toYaw: 12, pitch: 10, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subAdult("wait-a"), subAdult("wait-b"), subSlime("slow-slime", 1.5)],
      note: "Two exhausted villagers stand frozen as a smug slime slowly hops straight across the crosswalk.",
      stage: (t) => {
        const x = -1.4 + ease(ramp(t, 0, 2.2)) * 2.8;
        const h = slimeHop(t, 0.48, 4.4, 0.3);
        return (
          <>
            <group key="slow-slime" position={on(PLACE.village, x, h.y, 2.4)}>
              <Slime size={1.5} squash={h.squash} rotationY={Math.PI / 2} mood="calm" />
            </group>
            <group key="wait-a" position={on(PLACE.village, -1.15, 0, 0.2)} rotation={[0, 0.2, 0]}>
              <Player who={3} animation="lookAround" face="frown" time={t} />
            </group>
            <group key="wait-b" position={on(PLACE.village, 1.15, 0, 0.2)} rotation={[0, -0.2, 0]}>
              <Player who={5} animation="idle" face="uneasy" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.sam",
      ...cam.sweep({ on: on(PLACE.forge, -0.1, 0.9, 1.2), dist: 7.4, distTo: 6.2, fromYaw: -48, toYaw: -22, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subKid("sam")],
      note: "Warm close-in on Sam in his bright red hoodie walking past Holt's stone forge yard.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, -0.9, 0, 1.5), on(PLACE.forge, 0.65, 0, 1.0), t, 0, 1.7);
        return (
          <group key="sam" position={w.position} rotation={[0, 0.2, 0]}>
            <Sam animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="smile" time={t} />
          </group>
        );
      },
    },
    {
      cue: "2.tiny",
      ...cam.sweep({ on: on(PLACE.forge, 0.2, 0.65, 0.8), dist: 7.0, distTo: 6.0, fromYaw: 52, toYaw: 26, pitch: 12, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subSlime("tiny-slime", 0.52), subKid("sam")],
      note: "Low charming angle on one adorable shoebox-sized tiny slime hopping happily beside Holt's fence while Sam leans down.",
      stage: (t) => {
        const h = slimeHop(t, 0.42, 6.2, 0.1);
        return (
          <>
            <group key="tiny-slime" position={on(PLACE.forge, 0.85, h.y, 0.8)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.6} mood="happy" />
            </group>
            <group key="sam" position={on(PLACE.forge, -0.45, 0, 0.8)} rotation={[0, 0.9, 0]}>
              <Sam animation="lookAround" face="smile" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.holt",
      ...cam.sweep({ on: on(PLACE.forge, 0.15, 1.05, -1.5), dist: 7.4, distTo: 6.4, fromYaw: -14, toYaw: 14, pitch: 6, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subAdult("holt"), subSlime("tiny-slime", 0.52)],
      note: "Grumpy Blacksmith Holt glares suspiciously near his glowing anvil while his tiny slime hops at his boot.",
      stage: (t) => {
        const h = slimeHop(t, 0.38, 6.0, 0.8);
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -0.45, 0, -1.7)} rotation={[0, 0.12, 0]}>
              <Holt animation="point" face="angry" time={t} />
            </group>
            <group key="tiny-slime" position={on(PLACE.forge, 0.75, h.y, -1.3)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.3} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.sword",
      ...cam.sweep({ on: on(PLACE.forge, 2.2, 1.72, -4.55), dist: 4.0, distTo: 3.2, fromYaw: -12, toYaw: 12, pitch: 4, fov: 42 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "GREEN SLIME SCUFFS?!", color: "#6ee84d" } },
      subjects: [subProp("wall-sword", [0, 0.2, 0], [0.5, 1.1, 0.25])],
      note: "Close mystery insert on Holt's wooden sword hanging on the forge rack — gleaming with fresh neon-green slime scuffs!",
      stage: (t) => {
        const pulse = 0.24 + 0.14 * Math.sin(t * 6.5);
        return (
          <>
            <group key="wall-sword" position={on(PLACE.forge, 2.2, 1.55, -4.62)} rotation={[0, 0, -0.45 + Math.sin(t * 3.2) * 0.06]}>
              <WoodenSwordProp scale={1.15} scuffs />
            </group>
            <Glow position={on(PLACE.forge, 2.2, 1.8, -4.45)} size={1.15} color="#72f04d" opacity={pulse} />
          </>
        );
      },
    },
    {
      cue: "2.warn",
      ...cam.sweep({ on: on(PLACE.forge, 0.05, 0.95, 1.5), dist: 8.6, distTo: 7.4, fromYaw: 14, toYaw: -14, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subKid("sam"), subKid("kai"), subSlime("tiny-slime", 0.52)],
      note: "Kai waves frantically warning Sam to back away while the tiny slime hops closer.",
      stage: (t) => {
        const h = slimeHop(t, 0.36, 6.2, 0.5);
        return (
          <>
            <group key="sam" position={on(PLACE.forge, -0.95, 0, 1.4)} rotation={[0, 0.6, 0]}>
              <Sam animation="idle" face="uneasy" time={t} />
            </group>
            <group key="kai" position={on(PLACE.forge, 0.95, 0, 1.4)} rotation={[0, -0.7, 0]}>
              <Kai animation="panic" face="fear" time={t} />
            </group>
            <group key="tiny-slime" position={on(PLACE.forge, 0.0, h.y, 1.95)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.8} mood="happy" />
            </group>
            <Bubble text="DON'T TOUCH!" position={on(PLACE.forge, 0.95, 1.95, 1.4)} scale={pop(t, wordAt("2.warn", "back"))} />
          </>
        );
      },
    },
  ],
});
