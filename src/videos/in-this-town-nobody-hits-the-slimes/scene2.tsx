import type React from "react";
import {
  Glow,
  HayWagon,
  IronBucketProp,
  Kai,
  MayorOak,
  PLACE,
  Player,
  Puffs,
  ROBE,
  Sam,
  Slime,
  Villager,
  cam,
  ease,
  moveBetween,
  on,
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
 * Scene 2 (15 shots): Zero-Damage Discovery + Harvest Fair Sunset + Colossal King Slime & Hay Wagon Fire!
 * Cues: 2.bump .. 4.look
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Zero Damage & Harvest Crisis",
  shots: [
    {
      cue: "2.bump",
      ...cam.sweep({ on: on(PLACE.forge, 0.15, 0.72, 1.4), dist: 7.4, distTo: 6.2, fromYaw: -14, toYaw: 14, pitch: 12, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subKid("sam"), subSlime("tiny-slime", 0.52)],
      note: "The tiny shoebox slime boings cheerfully right into Sam's boot!",
      stage: (t) => {
        const hitAt = wordAt("2.bump", "bumped");
        const approach = ease(ramp(t, 0, hitAt + 0.15));
        const sx = 1.05 - approach * 0.75;
        const h = slimeHop(t, 0.42, 6.6, 0.2);
        return (
          <>
            <group key="sam" position={on(PLACE.forge, -0.55, 0, 1.4)} rotation={[0, 0.9, 0]}>
              <Sam animation={t > hitAt ? "panic" : "idle"} face={t > hitAt ? "wow" : "uneasy"} time={t} />
            </group>
            <group key="tiny-slime" position={on(PLACE.forge, sx, h.y, 1.45)}>
              <Slime size={0.52} squash={t > hitAt ? 0.55 : h.squash} rotationY={-Math.PI / 2} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.zero",
      ...cam.sweep({ on: on(PLACE.forge, -0.05, 0.85, 1.35), dist: 7.0, distTo: 6.0, fromYaw: 14, toYaw: -14, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "ZERO HEARTS LOST!", color: "#4ce87a", sub: "10/10 FULL HEARTS" } },
      subjects: [subKid("sam"), subSlime("tiny-slime", 0.52)],
      note: "Sam braces, opens his eyes wide in amazement — ZERO hearts lost as the tiny slime grins up at him!",
      stage: (t) => {
        const h = slimeHop(t, 0.36, 6.2, 0.9);
        const wow = t >= wordAt("2.zero", "zero");
        return (
          <>
            <group key="sam" position={on(PLACE.forge, -0.55, 0, 1.3)} rotation={[0, 0.75, 0]}>
              <Sam animation={wow ? "jump" : "cower"} face={wow ? "grin" : "ouch"} time={t} />
            </group>
            <group key="tiny-slime" position={on(PLACE.forge, 0.45, h.y, 1.4)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.8} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.weird",
      ...cam.sweep({ on: on(PLACE.village, -0.2, 0.85, 4.5), dist: 9.8, distTo: 8.6, fromYaw: -44, toYaw: -18, pitch: 12, fov: 48 }),
      zone: "village",
      look: "overworld-day",
      subjects: [subKid("sam"), subSlime("tiny-slime", 0.52)],
      note: "Sam trots happily down Main Street with the tiny slime bouncing right behind his heels like an excited puppy.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.village, -0.6, 0, 4.5), on(PLACE.village, 1.15, 0, 4.5), t, 0, 1.85);
        const h = slimeHop(t, 0.44, 7.2, 0.4);
        return (
          <>
            <group key="sam" position={w.position} rotation={[0, Math.PI / 2, 0]}>
              <Sam animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="laugh" time={t} />
            </group>
            <group key="tiny-slime" position={[w.position[0] - 0.95, h.y, w.position[2] + 0.1]}>
              <Slime size={0.52} squash={h.squash} rotationY={Math.PI / 2} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.fair",
      ...cam.sweep({ on: on(PLACE.village, 0.9, 1.25, 1.8), dist: 12.8, distTo: 11.4, fromYaw: -14, toYaw: 14, pitch: 14, fov: 50 }),
      zone: "village",
      look: "overworld-golden",
      hud: { clock: "HARVEST FAIR" },
      subjects: [subKid("sam"), subAdult("mayor"), subProp("wagon", [0, 1.1, 0], [1.8, 2.0, 2.2])],
      note: "Golden evening Harvest Fair: villagers gather around the golden hay wagon in warm sunset light.",
      stage: (t) => {
        const step = moveBetween(on(PLACE.village, -1.25, 0, 2.4), on(PLACE.village, -0.55, 0, 2.0), t, 0, 1.65);
        return (
          <>
            <group key="sam" position={step.position} rotation={[0, 0.6, 0]}>
              <Sam animation={step.moving ? "walk" : "wave"} animDistance={step.animDistance} face="grin" time={t} />
            </group>
            <group key="mayor" position={on(PLACE.village, 0.4, 0, 0.8)} rotation={[0, -0.2, 0]}>
              <MayorOak animation="wave" face="smile" time={t} />
            </group>
            <group key="wagon" position={on(PLACE.village, 2.35, 0, 2.1)}>
              <HayWagon rotationY={-0.25} fire={0} />
            </group>
            <Villager robe={ROBE.farmer} position={on(PLACE.village, -3.3, 0, 0.4)} rotationY={0.6} />
            <Villager robe={ROBE.brown} position={on(PLACE.village, 2.2, 0, -1.2)} rotationY={-0.4} />
          </>
        );
      },
    },
    {
      cue: "3.sunset",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.15, 2.0), dist: 8.8, distTo: 7.6, fromYaw: 14, toYaw: -14, pitch: 10, fov: 48 }),
      zone: "village",
      look: "overworld-golden",
      subjects: [subKid("sam"), subKid("kai"), subSlime("tiny-slime", 0.52)],
      note: "Orange sunset washes over the glowing square as Sam, Kai, and the tiny slime laugh together.",
      stage: (t) => {
        const h = slimeHop(t, 0.38, 6.2, 0.2);
        return (
          <>
            <group key="sam" position={on(PLACE.village, -0.9, 0, 2.0)} rotation={[0, 0.3, 0]}>
              <Sam animation="wave" face="grin" time={t} />
            </group>
            <group key="kai" position={on(PLACE.village, 0.9, 0, 2.0)} rotation={[0, -0.3, 0]}>
              <Kai animation="jump" face="laugh" time={t} />
            </group>
            <group key="tiny-slime" position={on(PLACE.village, 0.0, h.y, 2.65)}>
              <Slime size={0.52} squash={h.squash} mood="happy" />
            </group>
            <Glow position={on(PLACE.village, 0, 2.8, 0)} size={3.6} color="#ffaa4d" opacity={0.22 + 0.08 * Math.sin(t * 4)} />
          </>
        );
      },
    },
    {
      cue: "3.rumble",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.1, 2.0), dist: 10.6, distTo: 9.4, fromYaw: -12, toYaw: 12, pitch: 8, fov: 48 }),
      zone: "village",
      look: "overworld-golden",
      subjects: [subKid("sam"), subAdult("v-shake"), subAdult("mayor")],
      note: "Deep booming tremors rattle the cobblestone square — everyone jolts upward looking toward the hills!",
      stage: (t) => {
        const jitter = Math.sin(t * 28) * 0.08;
        return (
          <>
            <group key="sam" position={on(PLACE.village, -1.25 + jitter, 0, 2.2)} rotation={[0, 2.8, 0]}>
              <Sam animation="panic" face="wow" time={t} />
            </group>
            <group key="v-shake" position={on(PLACE.village, 0.0 - jitter, 0, 1.7)} rotation={[0, 3.0, 0]}>
              <Player who={4} animation="panic" face="fear" time={t} />
            </group>
            <group key="mayor" position={on(PLACE.village, 1.3 + jitter, 0, 2.2)} rotation={[0, -2.8, 0]}>
              <MayorOak animation="panic" face="wow" time={t} />
            </group>
            <Puffs position={on(PLACE.village, 0, 0.12, 2.0)} color="#d4c7ad" count={8} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "3.king",
      ...cam.sweep({ on: on(PLACE.hills, 0, 2.3, -8.6), dist: 17.5, distTo: 14.5, fromYaw: -14, toYaw: 14, pitch: 12, fov: 52 }),
      zone: "hills",
      look: "overworld-golden",
      hud: { banner: { text: "3-BLOCK KING SLIME!", color: "#6ee84d" } },
      subjects: [subSlime("king-hill", 2.8, false)],
      note: "A colossal 3-block King Slime bounds straight down the terraced green hillside toward town!",
      stage: (t) => {
        const p = ease(ramp(t, 0, 2.0));
        const z = -11.2 + p * 5.8;
        const baseY = 2.6 - p * 2.2;
        const hop = Math.abs(Math.sin(t * 4.5)) * 0.95;
        return (
          <group key="king-hill" position={on(PLACE.hills, 0, Math.max(0.2, baseY) + hop, z)}>
            <Slime size={2.8} squash={hop < 0.2 ? 0.55 : -0.15} mood="angry" />
          </group>
        );
      },
    },
    {
      cue: "3.well",
      ...cam.sweep({ on: on(PLACE.village, -0.5, 2.2, -5.2), dist: 12.2, distTo: 10.6, fromYaw: 42, toYaw: 14, pitch: 12, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subSlime("well-slime", 2.7, false), subKid("sam")],
      note: "SPLAT! The massive 3-block King Slime slams down straight on top of the village water well!",
      stage: (t) => {
        const splatAt = wordAt("3.well", "splat");
        const fall = ease(ramp(t, 0, splatAt + 0.1));
        const y = 0.95 + (1 - fall) * 2.8;
        return (
          <>
            <group key="well-slime" position={on(PLACE.village, 0, y, -6.2)}>
              <Slime size={2.7} squash={fall > 0.92 ? 0.6 : -0.2} mood="angry" />
            </group>
            <group key="sam" position={on(PLACE.village, -1.5, 0, -2.8)} rotation={[0, 2.6, 0]}>
              <Sam animation="panic" face="wow" time={t} />
            </group>
            {fall > 0.9 ? <Puffs position={on(PLACE.village, 0, 1.1, -6.0)} color="#7df25a" count={10} size={0.34} /> : null}
          </>
        );
      },
    },
    {
      cue: "3.spark",
      ...cam.sweep({ on: on(PLACE.village, 2.6, 1.45, 2.2), dist: 8.8, distTo: 7.4, fromYaw: -56, toYaw: -32, pitch: 14, fov: 48 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subProp("wagon", [0, 1.1, 0], [1.9, 2.1, 2.4])],
      note: "A knocked golden lantern tumbles onto the dry harvest hay wagon — sparks flare instantly!",
      stage: (t) => {
        const hitAt = wordAt("3.spark", "hit");
        const fall = ease(ramp(t, 0.05, hitAt + 0.1));
        const ignite = t >= hitAt;
        return (
          <group key="wagon" position={on(PLACE.village, 2.6, 0, 2.2)}>
            <HayWagon rotationY={-0.3} fire={ignite ? 0.45 : 0} />
            {!ignite ? (
              <Glow position={[0.2, 3.4 - fall * 1.4, 0]} size={0.9} color="#ffaa2b" opacity={0.85} />
            ) : null}
          </group>
        );
      },
    },
    {
      cue: "3.smoke",
      ...cam.sweep({ on: on(PLACE.village, 1.8, 1.75, 2.4), dist: 11.4, distTo: 9.8, fromYaw: 14, toYaw: -14, pitch: 8, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      hud: { banner: { text: "HAY WAGON ON FIRE!", color: "#ff5524" } },
      subjects: [subProp("wagon", [0, 1.35, 0], [2.0, 2.6, 2.4]), subKid("kai")],
      note: "Bright orange flames rocket up from the hay wagon into the dark evening sky as Kai stumbles back!",
      stage: (t) => {
        const grow = 0.55 + ease(ramp(t, 0, 1.7)) * 0.75;
        return (
          <>
            <group key="wagon" position={on(PLACE.village, 2.6, 0, 2.2)}>
              <HayWagon rotationY={-0.3} fire={grow} />
            </group>
            <group key="kai" position={on(PLACE.village, 0.1, 0, 2.8)} rotation={[0, 1.2, 0]}>
              <Kai animation="panic" face="fear" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.bucket",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.05, 0.8), dist: 11.2, distTo: 9.8, fromYaw: -14, toYaw: 14, pitch: 12, fov: 48 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subAdult("b1"), subAdult("b2"), subAdult("b3")],
      note: "Three villagers sprint across the lantern-lit cobbles waving empty iron buckets toward the water well!",
      stage: (t) => {
        const r1 = moveBetween(on(PLACE.village, -1.3, 0, 2.8), on(PLACE.village, -1.2, 0, -1.1), t, 0, 1.65);
        const r2 = moveBetween(on(PLACE.village, 0.0, 0, 3.2), on(PLACE.village, 0.0, 0, -0.8), t, 0.05, 1.7);
        const r3 = moveBetween(on(PLACE.village, 1.3, 0, 2.8), on(PLACE.village, 1.2, 0, -1.1), t, 0.1, 1.75);
        return (
          <>
            {[
              { k: "b1", w: r1, who: 1 },
              { k: "b2", w: r2, who: 3 },
              { k: "b3", w: r3, who: 5 },
            ].map((v) => (
              <group key={v.k} position={v.w.position} rotation={[0, v.w.rotationY, 0]}>
                <Player who={v.who} animation={v.w.moving ? "run" : "panic"} animDistance={v.w.animDistance} face="fear" time={t} />
                <IronBucketProp position={[0.42, 0.85, 0.32]} filled={false} />
              </group>
            ))}
          </>
        );
      },
    },
    {
      cue: "3.stuck",
      ...cam.sweep({ on: on(PLACE.village, 0, 1.75, -4.6), dist: 12.2, distTo: 10.8, fromYaw: 14, toYaw: -14, pitch: 10, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subSlime("well-slime", 2.7, false), subAdult("v-left"), subAdult("v-right")],
      note: "Villagers with empty buckets bounce helplessly off the giant slime smothering the entire water well!",
      stage: (t) => {
        const sq = 0.25 + 0.16 * Math.sin(t * 5.2);
        return (
          <>
            <group key="well-slime" position={on(PLACE.village, 0, 0.95, -6.2)}>
              <Slime size={2.7} squash={sq} mood="angry" />
            </group>
            <group key="v-left" position={on(PLACE.village, -1.6, 0, -3.2)} rotation={[0, 2.6, 0]}>
              <Player who={2} animation="panic" face="fear" time={t} />
              <IronBucketProp position={[0.38, 0.85, 0.28]} />
            </group>
            <group key="v-right" position={on(PLACE.village, 1.6, 0, -3.2)} rotation={[0, -2.6, 0]}>
              <Player who={4} animation="panic" face="wow" time={t} />
              <IronBucketProp position={[-0.38, 0.85, 0.28]} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.yell",
      ...cam.sweep({ on: on(PLACE.village, 0.15, 1.1, 0.5), dist: 8.8, distTo: 7.4, fromYaw: 46, toYaw: 20, pitch: 8, fov: 48 }),
      zone: "village",
      look: "lantern-night",
      hud: { banner: { text: "DROP YOUR SWORDS!", color: "#ff4b3e" } },
      subjects: [subAdult("mayor"), subAdult("v-stop")],
      note: "Mayor Oak blocks the road screaming at everyone to drop their swords before the giant slime doubles!",
      stage: (t) => {
        const back = moveBetween(on(PLACE.village, 0.9, 0, 0.7), on(PLACE.village, 1.35, 0, 1.1), t, 0.25, 1.3);
        return (
          <>
            <group key="mayor" position={on(PLACE.village, -0.75, 0, 0.5)} rotation={[0, 0.2, 0]}>
              <MayorOak animation="panic" face="angry" time={t} />
            </group>
            <group key="v-stop" position={back.position} rotation={[0, -0.5, 0]}>
              <Player who={6} animation={back.moving ? "creep" : "cower"} animDistance={back.animDistance} face="fear" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.fire",
      ...cam.sweep({ on: on(PLACE.village, 0.85, 1.5, 1.8), dist: 14.4, distTo: 13.0, fromYaw: -38, toYaw: -16, pitch: 14, fov: 50 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subProp("wagon", [0, 1.35, 0], [1.9, 2.5, 2.3]), subKid("sam"), subAdult("v-back")],
      note: "The hay wagon inferno climbs taller while villagers retreat in despair — Sam freezes watching.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.village, -0.1, 0, 2.4), on(PLACE.village, -0.85, 0, 2.4), t, 0.1, 1.7);
        return (
          <>
            <group key="wagon" position={on(PLACE.village, 2.2, 0, 2.1)}>
              <HayWagon rotationY={-0.3} fire={1.25} />
            </group>
            <group key="v-back" position={w.position} rotation={[0, 1.1, 0]}>
              <Player who={1} animation={w.moving ? "creep" : "cower"} animDistance={w.animDistance} face="fear" time={t} />
            </group>
            <group key="sam" position={on(PLACE.village, -1.1, 0, 0.5)} rotation={[0, 0.85, 0]}>
              <Sam animation="idle" face="uneasy" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.look",
      ...cam.sweep({ on: on(PLACE.village, -0.1, 0.72, 1.25), dist: 6.4, distTo: 5.4, fromYaw: 14, toYaw: -14, pitch: 16, fov: 46 }),
      zone: "village",
      look: "lantern-night",
      subjects: [subKid("sam"), subSlime("tiny-slime", 0.52)],
      note: "Quiet turning point: Sam looks straight down at his tiny green shoebox slime hopping gently beside his shoes.",
      stage: (t) => {
        const h = slimeHop(t, 0.32, 5.4, 0.3);
        return (
          <>
            <group key="sam" position={on(PLACE.village, -0.65, 0, 1.15)} rotation={[0, 0.8, 0]}>
              <Sam animation="lookAround" face="brave" time={t} />
            </group>
            <group key="tiny-slime" position={on(PLACE.village, 0.45, h.y, 1.35)}>
              <Slime size={0.52} squash={h.squash} rotationY={-0.7} mood="happy" />
            </group>
            <Glow position={on(PLACE.village, 0.45, 0.5, 1.35)} size={1.15} color="#74f252" opacity={0.26} />
          </>
        );
      },
    },
  ],
});
