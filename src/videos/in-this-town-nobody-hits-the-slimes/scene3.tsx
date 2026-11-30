import type React from "react";
import {
  Bubble,
  CarrotProp,
  Glow,
  HayWagon,
  Holt,
  IronBucketProp,
  Kai,
  MayorOak,
  PLACE,
  Player,
  Puffs,
  Sam,
  Slime,
  SubscribeSign,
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
 * Scene 3 (16 shots): The Change-of-Mind Twist + 1 -> 2 -> 8 Split Climax + Rescue & Puppy Slime Finale!
 * Cues: 4.clue .. 5.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Tiny Slimes Save The Town",
  shots: [
    {
      cue: "4.clue",
      ...cam.sweep({ on: on(PLACE.forge, 2.2, 1.72, -4.55), dist: 4.0, distTo: 3.1, fromYaw: 12, toYaw: -12, pitch: 4, fov: 42 }),
      zone: "forge",
      look: "lantern-night",
      hud: { filter: "vintage", banner: { text: "HOLT'S WOODEN SWORD!", color: "#ffd84d" } },
      subjects: [subProp("wall-sword", [0, 0.2, 0], [0.5, 1.1, 0.25])],
      note: "Memory flash right onto Holt's green-scuffed wooden sword glowing on the forge rack!",
      stage: (t) => (
        <>
          <group key="wall-sword" position={on(PLACE.forge, 2.2, 1.55, -4.62)} rotation={[0, 0, -0.45 + Math.sin(t * 5) * 0.06]}>
            <WoodenSwordProp scale={1.15} scuffs />
          </group>
          <Glow position={on(PLACE.forge, 2.2, 1.8, -4.4)} size={1.4} color="#7ef55a" opacity={0.42 + 0.14 * Math.sin(t * 7)} />
        </>
      ),
    },
    {
      cue: "4.real",
      ...cam.sweep({ on: on(PLACE.forge, 0, 1.0, -0.9), dist: 8.4, distTo: 7.2, fromYaw: -14, toYaw: 14, pitch: 10, fov: 46 }),
      zone: "forge",
      look: "overworld-golden",
      hud: { filter: "vintage", banner: { text: "HE SHRANK THEM ON PURPOSE!", color: "#6ee84d" } },
      subjects: [subAdult("holt"), subSlime("tiny-holt", 0.52)],
      note: "Twist reveal: Holt didn't hate slimes — he gently tapped them down into a harmless tiny buddy!",
      stage: (t) => {
        const h = slimeHop(t, 0.42, 6.2, 0.4);
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -0.75, 0, -1.0)} rotation={[0, 0.85, 0]}>
              <Holt animation="wave" face="smile" time={t} />
              <WoodenSwordProp position={[0.45, 0.95, 0.35]} rotation={[0.3, 0, -0.3]} scuffs />
            </group>
            <group key="tiny-holt" position={on(PLACE.forge, 0.75, h.y, -0.8)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.85} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.rule2",
      ...cam.sweep({ on: on(PLACE.village, 0, 0.85, 1.5), dist: 8.6, distTo: 7.4, fromYaw: 14, toYaw: -14, pitch: 10, fov: 46 }),
      zone: "village",
      look: "lantern-night",
      hud: { banner: { text: "TINY SLIMES = 0 DAMAGE!", color: "#4ce87a" } },
      subjects: [subKid("sam"), subSlime("tiny-a", 0.52), subSlime("tiny-b", 0.52)],
      note: "Sam beams with determination as tiny slimes hop harmlessly right beside him — pure vanilla Minecraft truth!",
      stage: (t) => {
        const h1 = slimeHop(t, 0.38, 6.4, 0.1);
        const h2 = slimeHop(t, 0.4, 6.8, 1.9);
        return (
          <>
            <group key="sam" position={on(PLACE.village, 0, 0, 1.4)} rotation={[0, 0, 0]}>
              <Sam animation="jump" face="brave" time={t} />
            </group>
            <group key="tiny-a" position={on(PLACE.village, -0.95, h1.y, 1.65)}>
              <Slime size={0.52} squash={h1.squash} rotationY={0.5} mood="happy" />
            </group>
            <group key="tiny-b" position={on(PLACE.village, 0.95, h2.y, 1.65)}>
              <Slime size={0.52} squash={h2.squash} rotationY={-0.5} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.grab",
      ...cam.sweep({ on: on(PLACE.forge, 0.9, 1.05, -2.4), dist: 8.4, distTo: 7.2, fromYaw: -16, toYaw: 10, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "lantern-night",
      subjects: [subKid("sam")],
      note: "Sam sprints up to the forge rack and snatches Holt's green-scuffed wooden sword!",
      stage: (t) => {
        const grabAt = wordAt("4.grab", "grabbed");
        const w = moveBetween(on(PLACE.forge, -0.2, 0, -1.2), on(PLACE.forge, 1.65, 0, -3.5), t, 0, grabAt + 0.1);
        const hasSword = t >= grabAt;
        return (
          <>
            <group key="sam" position={w.position} rotation={[0, w.rotationY, 0]}>
              <Sam animation={w.moving ? "run" : "reach"} animDistance={w.animDistance} face="brave" time={t} />
              {hasSword ? <WoodenSwordProp position={[0.42, 0.85, 0.32]} rotation={[0.5, 0, -0.25]} scuffs /> : null}
            </group>
            {!hasSword ? (
              <group position={on(PLACE.forge, 2.2, 1.55, -4.62)} rotation={[0, 0, -0.45]}>
                <WoodenSwordProp scale={1.15} scuffs />
              </group>
            ) : null}
          </>
        );
      },
    },
    {
      cue: "4.swing",
      ...cam.sweep({ on: on(PLACE.village, -0.4, 2.1, -4.6), dist: 12.6, distTo: 11.0, fromYaw: -18, toYaw: 16, pitch: 24, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subKid("sam"), subSlime("king-well", 2.7, false), subAdult("mayor")],
      note: "Mayor Oak screams STOP as Sam leaps high into the air swinging Holt's wooden sword down onto the King Slime!",
      stage: (t) => {
        const jumpAt = wordAt("4.swing", "jumped");
        const p = ease(ramp(t, jumpAt - 0.1, wordAt("4.swing", "hard") + 0.2));
        const jumpY = Math.sin(p * Math.PI) * 1.45;
        return (
          <>
            <group key="king-well" position={on(PLACE.village, 0, 0.95, -6.2)}>
              <Slime size={2.7} squash={p > 0.75 ? 0.6 : 0.1} mood="angry" />
            </group>
            <group key="sam" position={on(PLACE.village, 0.2, jumpY, -3.5)} rotation={[0, Math.PI, 0]}>
              <Sam animation={p > 0.05 && p < 0.95 ? "jump" : "reach"} face="brave" time={t} />
              <WoodenSwordProp position={[0.42, 0.95, 0.35]} rotation={[0.4 + p * 1.2, 0, -0.2]} scuffs />
            </group>
            <group key="mayor" position={on(PLACE.village, -1.65, 0, -2.6)} rotation={[0, 2.4, 0]}>
              <MayorOak animation="panic" face="fear" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.two",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.2, -2.8), dist: 12.6, distTo: 11.0, fromYaw: 46, toYaw: 20, pitch: 16, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      hud: { banner: { text: "POP! 1 → 2 MEDIUM SLIMES!", color: "#72f051" } },
      subjects: [subSlime("med-l", 1.45), subSlime("med-r", 1.45), subKid("sam")],
      note: "POP! The giant King Slime blasts apart into two bouncing medium green slimes off both sides of the well!",
      stage: (t) => {
        const sp = ease(ramp(t, 0.08, 0.85));
        const h1 = slimeHop(t, 0.6, 5.2, 0.2);
        const h2 = slimeHop(t, 0.6, 5.2, 1.4);
        return (
          <>
            <group key="med-l" position={on(PLACE.village, -0.9 - sp * 0.85, h1.y, -3.2 + sp * 0.6)}>
              <Slime size={1.45} squash={h1.squash} rotationY={0.4} mood="scared" />
            </group>
            <group key="med-r" position={on(PLACE.village, 0.9 + sp * 0.85, h2.y, -3.2 + sp * 0.6)}>
              <Slime size={1.45} squash={h2.squash} rotationY={-0.4} mood="scared" />
            </group>
            <group key="sam" position={on(PLACE.village, 0, 0, -1.3)} rotation={[0, Math.PI, 0]}>
              <Sam animation="hold" face="brave" time={t} />
              <WoodenSwordProp position={[0.42, 0.85, 0.3]} rotation={[0.5, 0, -0.2]} scuffs />
            </group>
            <Puffs position={on(PLACE.village, 0, 1.4, -3.8)} color="#7ff25c" count={12} size={0.34} />
          </>
        );
      },
    },
    {
      cue: "4.worse",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.15, 1.4), dist: 10.6, distTo: 9.4, fromYaw: -14, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subKid("kai"), subAdult("mayor"), subAdult("v-gasp")],
      stillReason: "camera-reveal",
      note: "The panicked crowd clutches their heads yelling that Sam just made the crisis twice as bad!",
      stage: (t) => (
        <>
          <group key="kai" position={on(PLACE.village, -1.25, 0, 1.5)} rotation={[0, 0.3, 0]}>
            <Kai animation="panic" face="fear" time={t} />
          </group>
          <group key="mayor" position={on(PLACE.village, 0, 0, 1.1)} rotation={[0, 0, 0]}>
            <MayorOak animation="panic" face="wow" time={t} />
          </group>
          <group key="v-gasp" position={on(PLACE.village, 1.25, 0, 1.5)} rotation={[0, -0.3, 0]}>
            <Player who={3} animation="cower" face="fear" time={t} />
          </group>
          <Bubble text="MADE IT WORSE?!" position={on(PLACE.village, 0, 2.35, 1.1)} scale={pop(t, wordAt("4.worse", "worse"))} />
        </>
      ),
    },
    {
      cue: "4.four",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.05, -2.4), dist: 12.6, distTo: 11.2, fromYaw: -14, toYaw: 14, pitch: 10, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subKid("sam"), subSlime("med-l", 1.4), subSlime("med-r", 1.4)],
      note: "Unfazed, Sam pivots left then right, slicing cleanly through both medium slimes in a heroic combo!",
      stage: (t) => {
        const leftAt = wordAt("4.four", "left");
        const rightAt = wordAt("4.four", "right");
        const w = moveBetween(on(PLACE.village, -0.55, 0, -1.9), on(PLACE.village, 0.55, 0, -1.9), t, leftAt, rightAt + 0.2);
        const yaw = t < rightAt ? -1.4 : 1.4;
        return (
          <>
            <group key="sam" position={w.position} rotation={[0, yaw, 0]}>
              <Sam animation={w.moving ? "run" : "reach"} animDistance={w.animDistance} face="brave" time={t} />
              <WoodenSwordProp position={[0.45, 0.9, 0.35]} rotation={[0.9, 0, -0.35]} scuffs />
            </group>
            <group key="med-l" position={on(PLACE.village, -1.85, 0, -2.6)}>
              <Slime size={1.4} squash={t > leftAt ? 0.65 : 0.1} mood="scared" />
            </group>
            <group key="med-r" position={on(PLACE.village, 1.85, 0, -2.6)}>
              <Slime size={1.4} squash={t > rightAt ? 0.65 : 0.1} mood="scared" />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.eight",
      ...cam.sweep({ on: on(PLACE.village, 0, 0.95, -1.4), dist: 11.2, distTo: 9.8, fromYaw: 14, toYaw: -14, pitch: 16, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      hud: { banner: { text: "8 TINY BABY SLIMES!", color: "#6ef04d", sub: "ZERO DAMAGE!" } },
      subjects: [subKid("sam"), subSlime("b1", 0.52), subSlime("b2", 0.52), subSlime("b3", 0.52), subSlime("b4", 0.52)],
      note: "POP, POP! Eight adorable tiny baby slimes scatter out across the cobbles like bouncing neon-green marbles!",
      stage: (t) => {
        const burst = 0.55 + 0.45 * ease(ramp(t, 0.06, 0.9));
        const babies = [
          { k: "b1", x: -1.75, z: -2.4, ph: 0.1 },
          { k: "b2", x: -0.9, z: -2.6, ph: 1.0 },
          { k: "b3", x: 0.9, z: -2.6, ph: 2.1 },
          { k: "b4", x: 1.75, z: -2.4, ph: 3.2 },
          { k: "b5", x: -1.65, z: -0.3, ph: 0.7 },
          { k: "b6", x: -0.85, z: 0.3, ph: 1.8 },
          { k: "b7", x: 0.85, z: 0.3, ph: 2.8 },
          { k: "b8", x: 1.65, z: -0.3, ph: 4.0 },
        ];
        return (
          <>
            <group key="sam" position={on(PLACE.village, 0, 0, -1.2)} rotation={[0, 0, 0]}>
              <Sam animation="jump" face="grin" time={t} />
              <WoodenSwordProp position={[0.42, 0.9, 0.25]} rotation={[0.2, 0, -0.25]} scuffs />
            </group>
            {babies.map((b) => {
              const h = slimeHop(t, 0.55, 6.8, b.ph);
              return (
                <group key={b.k} position={on(PLACE.village, b.x * burst, h.y, -1.2 + (b.z + 1.2) * burst)}>
                  <Slime size={0.52} squash={h.squash} mood="happy" />
                </group>
              );
            })}
            <Puffs position={on(PLACE.village, 0, 0.8, -1.4)} color="#7ff25c" count={12} size={0.28} />
          </>
        );
      },
    },
    {
      cue: "4.free",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.15, -3.8), dist: 11.4, distTo: 10.0, fromYaw: -14, toYaw: 14, pitch: 14, fov: 48 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subAdult("scoop-l"), subAdult("scoop-r")],
      note: "The village water well stands completely clear and shimmering blue as villagers rush in scooping brimming water buckets!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.village, -1.55, 0, -2.4), on(PLACE.village, -1.45, 0, -4.3), t, 0, 1.25);
        const w2 = moveBetween(on(PLACE.village, 1.55, 0, -2.4), on(PLACE.village, 1.45, 0, -4.3), t, 0, 1.25);
        const filled = t > 0.8;
        return (
          <>
            <group key="scoop-l" position={w1.position} rotation={[0, w1.rotationY, 0]}>
              <Player who={1} animation={w1.moving ? "run" : "reach"} animDistance={w1.animDistance} face="brave" time={t} />
              <IronBucketProp position={[0.42, 0.85, 0.32]} filled={filled} />
            </group>
            <group key="scoop-r" position={w2.position} rotation={[0, w2.rotationY, 0]}>
              <Player who={4} animation={w2.moving ? "run" : "reach"} animDistance={w2.animDistance} face="brave" time={t} />
              <IronBucketProp position={[-0.42, 0.85, 0.32]} filled={filled} />
            </group>
            <Glow position={on(PLACE.village, 0, 1.1, -6.2)} size={2.2} color="#4ea8ff" opacity={0.35} />
          </>
        );
      },
    },
    {
      cue: "5.splash",
      ...cam.sweep({ on: on(PLACE.village, 1.5, 1.35, 2.2), dist: 12.0, distTo: 10.6, fromYaw: -48, toYaw: -22, pitch: 12, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subProp("wagon", [0, 1.2, 0], [2.0, 2.3, 2.4]), subAdult("douse-1"), subAdult("douse-2")],
      note: "WHOOSH! Villagers heave sparkling blue water buckets straight over the hay wagon, dousing every single flame into white steam!",
      stage: (t) => {
        const outAt = wordAt("5.splash", "splashed");
        const out = t >= outAt;
        const w1 = moveBetween(on(PLACE.village, 0.0, 0, 1.5), on(PLACE.village, 0.55, 0, 1.5), t, 0, outAt);
        return (
          <>
            <group key="wagon" position={on(PLACE.village, 2.5, 0, 2.2)}>
              <HayWagon rotationY={-0.3} fire={out ? 0 : 0.9} wet={out} />
            </group>
            <group key="douse-1" position={w1.position} rotation={[0, 1.2, 0]}>
              <Player who={2} animation={w1.moving ? "run" : "reach"} animDistance={w1.animDistance} face="brave" time={t} />
              <IronBucketProp position={[0.42, 1.0, 0.38]} rotation={[out ? 0.9 : 0, 0, 0]} filled={!out} />
            </group>
            <group key="douse-2" position={on(PLACE.village, 0.45, 0, 3.1)} rotation={[0, 1.8, 0]}>
              <Player who={5} animation="reach" face="brave" time={t} />
              <IronBucketProp position={[0.42, 1.0, 0.38]} rotation={[out ? 0.9 : 0, 0, 0]} filled={!out} />
            </group>
            {out ? <Puffs position={on(PLACE.village, 2.0, 1.8, 2.2)} color="#5cb8ff" count={10} size={0.3} /> : null}
          </>
        );
      },
    },
    {
      cue: "5.safe",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.15, 1.4), dist: 11.0, distTo: 9.6, fromYaw: 14, toYaw: -14, pitch: 10, fov: 48 }),
      zone: "village",
      look: "overworld-golden",
      subjects: [subKid("sam"), subAdult("mayor"), subAdult("c1"), subAdult("c2")],
      stillReason: "camera-reveal",
      note: "Smoke lifts over the lantern-lit square as Mayor Oak and the whole town erupt in cheers around Sam!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.village, 0, 0, 1.8)} rotation={[0, 0, 0]}>
            <Sam animation="jump" face="laugh" time={t} />
          </group>
          <group key="mayor" position={on(PLACE.village, -1.35, 0, 1.3)} rotation={[0, 0.4, 0]}>
            <MayorOak animation="jump" face="grin" time={t} />
          </group>
          <group key="c1" position={on(PLACE.village, 1.35, 0, 1.3)} rotation={[0, -0.4, 0]}>
            <Player who={1} animation="jump" face="laugh" time={t} />
          </group>
          <group key="c2" position={on(PLACE.village, 0, 0, 0.1)} rotation={[0, 0, 0]}>
            <Player who={3} animation="wave" face="grin" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "5.pets",
      ...cam.sweep({ on: on(PLACE.village, -0.1, 0.9, 2.7), dist: 11.6, distTo: 10.0, fromYaw: 48, toYaw: 24, pitch: 14, fov: 50 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subKid("sam"), subKid("kai"), subSlime("p1", 0.52), subSlime("p2", 0.52)],
      note: "Morning sunshine returns: all eight tiny slimes bounce cheerfully behind laughing Sam and Kai down the square!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.village, -0.6, 0, 2.2), on(PLACE.village, 0.9, 0, 2.2), t, 0, 1.75);
        const w2 = moveBetween(on(PLACE.village, -0.1, 0, 3.3), on(PLACE.village, 1.3, 0, 3.3), t, 0, 1.75);
        const h1 = slimeHop(t, 0.42, 6.8, 0.2);
        const h2 = slimeHop(t, 0.44, 7.2, 1.5);
        const h3 = slimeHop(t, 0.4, 6.4, 2.8);
        return (
          <>
            <group key="sam" position={w1.position} rotation={[0, Math.PI / 2, 0]}>
              <Sam animation={w1.moving ? "run" : "jump"} animDistance={w1.animDistance} face="laugh" time={t} />
            </group>
            <group key="kai" position={w2.position} rotation={[0, Math.PI / 2, 0]}>
              <Kai animation={w2.moving ? "run" : "wave"} animDistance={w2.animDistance} face="laugh" time={t} />
            </group>
            <group key="p1" position={[w1.position[0] - 0.95, h1.y, w1.position[2]]}>
              <Slime size={0.52} squash={h1.squash} rotationY={Math.PI / 2} mood="happy" />
            </group>
            <group key="p2" position={[w2.position[0] - 0.95, h2.y, w2.position[2]]}>
              <Slime size={0.52} squash={h2.squash} rotationY={Math.PI / 2} mood="happy" />
            </group>
            <group position={[w1.position[0] - 1.8, h3.y, w1.position[2] + 0.5]}>
              <Slime size={0.5} squash={h3.squash} rotationY={Math.PI / 2} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.holt2",
      ...cam.sweep({ on: on(PLACE.forge, 0, 1.0, -0.8), dist: 8.2, distTo: 7.0, fromYaw: 14, toYaw: -14, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subAdult("holt"), subSlime("holt-pet", 0.52)],
      note: "Heartwarming beat: Blacksmith Holt breaks into a huge smile and tosses a crisp orange carrot to his hopping tiny slime!",
      stage: (t) => {
        const toss = ease(ramp(t, wordAt("5.holt2", "tossed") - 0.1, wordAt("5.holt2", "carrot") + 0.25));
        const h = slimeHop(t, 0.44, 6.4, 0.3);
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -0.8, 0, -0.9)} rotation={[0, 0.85, 0]}>
              <Holt animation="wave" face="grin" time={t} />
            </group>
            <group key="holt-pet" position={on(PLACE.forge, 0.75, h.y, -0.7)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.85} mood="happy" />
            </group>
            <CarrotProp
              position={on(PLACE.forge, -0.35 + toss * 1.0, 1.05 + Math.sin(toss * Math.PI) * 0.65 - toss * 0.6, -0.8)}
              rotation={[toss * 3.5, 0, 0.5]}
            />
          </>
        );
      },
    },
    {
      cue: "5.end",
      ...cam.sweep({ on: on(PLACE.village, 0, 0.95, 2.7), dist: 8.4, distTo: 7.2, fromYaw: -14, toYaw: 14, pitch: 10, fov: 46 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subKid("sam"), subSlime("pet-l", 0.52), subSlime("pet-r", 0.52)],
      note: "Sam beams triumphantly in the bright sunny square flanked by happily bouncing tiny slimes.",
      stage: (t) => {
        const h1 = slimeHop(t, 0.42, 6.2, 0.1);
        const h2 = slimeHop(t, 0.42, 6.2, 1.7);
        return (
          <>
            <group key="sam" position={on(PLACE.village, 0, 0, 2.6)} rotation={[0, 0, 0]}>
              <Sam animation="jump" face="grin" time={t} />
            </group>
            <group key="pet-l" position={on(PLACE.village, -0.95, h1.y, 2.85)}>
              <Slime size={0.52} squash={h1.squash} rotationY={0.4} mood="happy" />
            </group>
            <group key="pet-r" position={on(PLACE.village, 0.95, h2.y, 2.85)}>
              <Slime size={0.52} squash={h2.squash} rotationY={-0.4} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.cta",
      ...cam.sweep({ on: on(PLACE.village, -0.05, 1.05, 2.8), dist: 7.8, distTo: 6.6, fromYaw: 12, toYaw: -12, pitch: 8, fov: 46 }),
      zone: "village",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subKid("sam"), subSlime("pet-cta", 0.52)],
      note: "Final CTA: Sam waves beside the red Subscribe Sign while his tiny slime hops into frame!",
      stage: (t) => {
        const h = slimeHop(t, 0.46, 6.8, 0.5);
        return (
          <>
            <group key="sam" position={on(PLACE.village, -0.65, 0, 2.8)} rotation={[0, 0.25, 0]}>
              <Sam animation="wave" face="laugh" time={t} />
            </group>
            <group key="pet-cta" position={on(PLACE.village, 0.6, h.y, 3.0)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.25} mood="happy" />
            </group>
            <SubscribeSign position={on(PLACE.village, 0, 0, 1.2)} />
          </>
        );
      },
    },
  ],
});
