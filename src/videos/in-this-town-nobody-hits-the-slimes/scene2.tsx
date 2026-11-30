import type React from "react";
import {
  Bubble,
  HayWagon,
  IronBucket,
  MayorOak,
  PLACE,
  Player,
  Puffs,
  ROBE,
  Sam,
  SlimeCube,
  Villager,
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
 * Scene 2 (15 shots): Tiny Slime Puppy Discovery + Harvest Fair Sunset + King Slime Well Siege + Hay Wagon Blaze!
 * Cues: 2.bump .. 4.look
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Harvest Fair Crisis",
  shots: [
    {
      cue: "2.bump",
      ...cam.sweep({ on: on(PLACE.forge, 0, 0.75, 1.4), dist: 7.4, distTo: 6.2, fromYaw: 20, toYaw: -16, pitch: 12, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("sam"), subProp("tiny-bump", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "The adorable shoebox-sized green slime hops straight up and boops gently against Sam's white sneaker!",
      stage: (t) => {
        const hop = ease(ramp(t, 0.05, wordAt("2.bump", "boot") + 0.1));
        return (
          <>
            <group key="sam" position={on(PLACE.forge, -0.55, 0, 1.4)}>
              <Sam rotationY={0.45} animation={hop > 0.75 ? "cower" : "idle"} lookAt={on(PLACE.forge, 0.1, 0.25, 1.5)} face="wow" time={t} />
            </group>
            <group key="tiny-bump" position={on(PLACE.forge, 0.9 - hop * 0.85, Math.sin(hop * Math.PI) * 0.35, 1.5)}>
              <SlimeCube size={0.52} rotationY={-Math.PI / 2} hopHeight={0.18} hopSpeed={5.4} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.zero",
      ...cam.front({ actor: on(PLACE.forge, 0, 0, 1.4), facing: 0, dist: 6.8, to: 5.6, side: 38, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "0 HEARTS LOST!", color: "#4ce87a" } },
      subjects: [subActor("sam"), subProp("tiny-zero", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Sam opens his eyes stunned — his heart bar stays completely full as the tiny slime hops cheerfully up beside him!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.forge, -0.45, 0, 1.4)}>
            <Sam rotationY={0.2} animation="lookAround" face="wow" time={t} />
          </group>
          <group key="tiny-zero" position={on(PLACE.forge, 0.45, Math.abs(Math.sin(t * 5.2)) * 0.32, 1.55)}>
            <SlimeCube size={0.52} hopHeight={0.12} hopSpeed={4.6} time={t} mood="happy" />
          </group>
        </>
      ),
    },
    {
      cue: "2.weird",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.05, 5.2), dist: 9.4, distTo: 8.0, fromYaw: -16, toYaw: 18, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("sam"), subProp("puppy-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Heartwarming Main Street walk: Sam strolls forward grinning while the tiny slime bounces loyally right beside his heels like a puppy!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.street, -0.45, 0, 3.2), on(PLACE.street, -0.45, 0, 6.2), t, 0, 2.0);
        const wp = moveBetween(on(PLACE.street, 0.45, 0, 2.4), on(PLACE.street, 0.45, 0, 5.4), t, 0.1, 2.05);
        return (
          <>
            <group key="sam" position={ws.position}>
              <Sam rotationY={ws.rotationY} animation={ws.moving ? "walk" : "wave"} animDistance={ws.animDistance} face="grin" time={t} />
            </group>
            <group key="puppy-slime" position={[wp.position[0], Math.abs(Math.sin(t * 5.8)) * 0.35, wp.position[2]]}>
              <SlimeCube size={0.52} hopHeight={0.14} hopSpeed={5.8} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.fair",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.2, 2.6), dist: 11.4, distTo: 9.8, fromYaw: -20, toYaw: 18, pitch: 12, fov: 50 }),
      zone: "square",
      look: "overworld-golden",
      hud: { clock: "HARVEST FAIR · EVENING" },
      subjects: [subActor("sam"), subActor("v1"), subActor("v2")],
      note: "Warm golden-hour sweep across the cottage-enclosed Town Square as villagers stroll and gather cheerfully for Harvest Fair!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.65, 0, 3.8), on(PLACE.square, -1.1, 0, 2.4), t, 0, 1.8);
        const w2 = moveBetween(on(PLACE.square, 1.65, 0, 3.4), on(PLACE.square, 1.1, 0, 2.4), t, 0, 1.8);
        return (
          <>
            <group key="sam" position={on(PLACE.square, 0, 0, 3.2)}>
              <Sam rotationY={0.1} animation="wave" face="grin" time={t} />
            </group>
            <group key="v1" position={w1.position}>
              <Player who={1} rotationY={w1.rotationY} animation={w1.moving ? "walk" : "talk"} animDistance={w1.animDistance} face="smile" time={t} phase={0.2} />
            </group>
            <group key="v2" position={w2.position}>
              <Player who={4} rotationY={w2.rotationY} animation={w2.moving ? "walk" : "talk"} animDistance={w2.animDistance} face="grin" time={t} phase={0.7} />
            </group>
            <HayWagon position={on(PLACE.square, 4.2, 0, 0.2)} rotationY={-0.35} fire={0} time={t} />
            <SlimeCube position={on(PLACE.square, -0.75, 0, 3.6)} size={0.5} hopHeight={0.32} hopSpeed={5.0} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "3.sunset",
      ...cam.sweep({ on: on(PLACE.square, 0.5, 1.3, 0.4), dist: 11.4, distTo: 9.8, fromYaw: 20, toYaw: -16, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("mayor"), subProp("dry-wagon", [0, 0.9, 0], [2.4, 1.8, 1.5])],
      note: "Rich orange sunset sky over the lantern-lit cottages, Stone Water Well, and dry golden Hay Wagon parked on the east cobbles.",
      stage: (t) => {
        const wm = moveBetween(on(PLACE.square, -1.2, 0, 1.4), on(PLACE.square, -0.5, 0, 1.1), t, 0, 1.6);
        return (
          <>
            <group key="mayor" position={wm.position}>
              <MayorOak rotationY={wm.rotationY} animation={wm.moving ? "walk" : "wave"} animDistance={wm.animDistance} face="grin" time={t} />
            </group>
            <group key="dry-wagon" position={on(PLACE.square, 1.6, 0, 0.2)}>
              <HayWagon rotationY={-0.35} fire={0} time={t} />
            </group>
            <Villager robe={ROBE.brown} position={on(PLACE.square, -2.4, 0, 0.6)} rotationY={0.6} lean={0.1} />
          </>
        );
      },
    },
    {
      cue: "3.rumble",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.1, 2.2), dist: 10.6, distTo: 9.2, fromYaw: -18, toYaw: 18, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "RUMBLE... RUMBLE!", color: "#ff9f43" } },
      subjects: [subActor("sam"), subActor("p1"), subActor("p2")],
      note: "Earthquake jolt! Villagers shudder and look wide-eyed as the cobbles quake under their feet!",
      stage: (t) => {
        const shake = Math.sin(t * 28) * 0.06;
        return (
          <>
            <group key="sam" position={on(PLACE.square, shake, 0, 2.5)}>
              <Sam rotationY={0.25} animation="scared" face="wow" time={t} />
            </group>
            <group key="p1" position={on(PLACE.square, -1.15 + shake, 0, 2.0)}>
              <Player who={3} rotationY={0.35} animation="scared" face="fear" time={t} phase={0.2} />
            </group>
            <group key="p2" position={on(PLACE.square, 1.15 - shake, 0, 2.0)}>
              <Player who={7} rotationY={-0.35} animation="scared" face="wow" time={t} phase={0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.king",
      ...cam.sweep({ on: on(PLACE.hills, 0, 2.2, -5.0), dist: 16.5, distTo: 14.5, fromYaw: -4, toYaw: 4, pitch: 12, fov: 54 }),
      zone: "hills",
      look: "overworld-sunset",
      hud: { banner: { text: "3-BLOCK KING SLIME!", color: "#6ee841" } },
      subjects: [subProp("king-slime", [0, 1.45, 0], [2.9, 2.9, 2.9])],
      note: "EPIC sweeping shot: a colossal 3-block angry green King Slime leaps step-by-step down the terraced green Minecraft hills straight toward town!",
      stage: (t) => {
        const p = ease(ramp(t, 0, 2.0));
        const yHill = 2.4 * (1 - p) + Math.abs(Math.sin(p * Math.PI * 3)) * 1.0;
        const zHill = -10.5 + p * 8.5;
        return (
          <>
            <group key="king-slime" position={on(PLACE.hills, 0, yHill, zHill)}>
              <SlimeCube size={2.85} hopHeight={0} squish={Math.sin(p * Math.PI * 3) < 0.15 ? 0.25 : 0} time={t} mood="angry" />
            </group>
            <Puffs position={on(PLACE.hills, 0, Math.max(0.2, yHill), zHill)} color="#6ee841" count={8} size={0.26} />
          </>
        );
      },
    },
    {
      cue: "3.well",
      ...cam.sweep({ on: on(PLACE.square, 0, 2.4, -2.5), dist: 12.0, distTo: 10.4, fromYaw: 18, toYaw: -16, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-night",
      hud: { banner: { text: "WELL COMPLETELY BLOCKED!", color: "#ff5548" } },
      subjects: [subProp("well-king", [0, 1.35, 0], [2.7, 2.7, 2.7])],
      note: "SPLAT! The massive 3-block King Slime drops squarely onto the Stone Water Well sealing off the village water supply!",
      stage: (t) => {
        const hit = ease(ramp(t, 0.08, wordAt("3.well", "splat") + 0.15));
        const yDrop = (1 - hit) * 2.8 + 0.85 * hit;
        return (
          <>
            <group key="well-king" position={on(PLACE.square, 0, yDrop, -2.5)}>
              <SlimeCube size={2.65} hopHeight={0} squish={hit > 0.7 ? 0.28 : 0} time={t} mood="angry" />
            </group>
            {hit > 0.65 ? <Puffs position={on(PLACE.square, 0, 1.1, -2.5)} color="#6ee841" count={14} size={0.3} /> : null}
          </>
        );
      },
    },
    {
      cue: "3.spark",
      ...cam.sweep({ on: on(PLACE.square, 2.2, 1.25, 0.2), dist: 8.6, distTo: 7.6, fromYaw: -44, toYaw: -22, pitch: 10, fov: 48 }),
      zone: "square",
      look: "overworld-night",
      subjects: [subProp("wagon-spark", [0, 1.0, 0], [2.4, 1.85, 1.5])],
      note: "Crisp night detail: a falling amber lantern strikes the dry golden Hay Wagon and real flickering blocky voxel flames erupt immediately!",
      stage: (t) => {
        const ignite = ease(ramp(t, wordAt("3.spark", "hit") - 0.1, wordAt("3.spark", "wagon") + 0.3));
        return (
          <group key="wagon-spark" position={on(PLACE.square, 2.2, Math.sin(t * 6) * 0.015 * ignite, 0.2)}>
            <HayWagon rotationY={-0.35} fire={ignite * 0.8} time={t} />
          </group>
        );
      },
    },
    {
      cue: "3.smoke",
      ...cam.sweep({ on: on(PLACE.square, 0.8, 1.4, 0.8), dist: 12.2, distTo: 10.6, fromYaw: 16, toYaw: -14, pitch: 10, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "FIRE IN THE SQUARE!", color: "#ff4b3e" } },
      subjects: [subProp("wagon-blaze", [0, 1.2, 0], [2.5, 2.3, 1.6]), subActor("v1")],
      note: "Dramatic night blaze: roaring blocky orange & gold flames and dark smoke billow into the night sky as villagers sprint clear!",
      stage: (t) => {
        const flee = moveBetween(on(PLACE.square, 0.1, 0, 1.2), on(PLACE.square, -0.8, 0, 2.0), t, 0, 1.5);
        return (
          <>
            <group key="wagon-blaze" position={on(PLACE.square, 1.8, 0, 0.2)}>
              <HayWagon rotationY={-0.35} fire={1.0} time={t} />
            </group>
            <group key="v1" position={flee.position}>
              <Player who={6} rotationY={flee.rotationY} animation={flee.moving ? "run" : "panic"} animDistance={flee.animDistance} face="fear" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.bucket",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.1, 6.2), dist: 6.4, distTo: 5.8, fromYaw: 168, toYaw: 188, pitch: 10, fov: 52 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subActor("b1"), subActor("b2")],
      note: "Reverse-angle sprint across the fire-lit cobbles: villagers dash head-on clutching gleaming empty Iron Buckets toward the Water Well!",
      stage: (t) => {
        const r1 = moveBetween(on(PLACE.square, -0.45, 0, 7.0), on(PLACE.square, -0.4, 0, 4.7), t, 0, 1.75);
        const r2 = moveBetween(on(PLACE.square, 0.45, 0, 7.2), on(PLACE.square, 0.4, 0, 4.9), t, 0.1, 1.8);
        return (
          <>
            <group key="b1" position={r1.position}>
              <Player who={1} rotationY={r1.rotationY} animation={r1.moving ? "run" : "panic"} animDistance={r1.animDistance} arms="hold" face="fear" time={t} />
              <IronBucket position={[0.35, 0.9, 0.35]} full={false} />
            </group>
            <group key="b2" position={r2.position}>
              <Player who={4} rotationY={r2.rotationY} animation={r2.moving ? "run" : "panic"} animDistance={r2.animDistance} arms="hold" face="fear" time={t} phase={0.4} />
              <IronBucket position={[0.35, 0.9, 0.35]} full={false} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.stuck",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.5, -1.2), dist: 12.6, distTo: 11.2, fromYaw: -26, toYaw: 14, pitch: 12, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subProp("well-block", [0, 1.35, 0], [2.65, 2.65, 2.65]), subActor("p1"), subActor("p2")],
      note: "Villagers turn back in despair holding empty buckets — nobody can reach the blue water under the hulking angry King Slime!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.2, 0, -0.4), on(PLACE.square, -0.95, 0, 0.8), t, 0, 1.2);
        const w2 = moveBetween(on(PLACE.square, 1.2, 0, -0.4), on(PLACE.square, 0.95, 0, 0.8), t, 0, 1.2);
        return (
          <>
            <group key="well-block" position={on(PLACE.square, 0, 0.85 + Math.abs(Math.sin(t * 2.5)) * 0.14, -2.5)}>
              <SlimeCube size={2.65} hopHeight={0} time={t} mood="angry" />
            </group>
            <group key="p1" position={w1.position}>
              <Player who={1} rotationY={w1.moving ? w1.rotationY : 0.4} animation={w1.moving ? "walk" : "panic"} animDistance={w1.animDistance} face="fear" time={t} />
              <IronBucket position={[0.35, 0.9, 0.35]} full={false} />
            </group>
            <group key="p2" position={w2.position}>
              <Player who={4} rotationY={w2.moving ? w2.rotationY : -0.4} animation={w2.moving ? "walk" : "panic"} animDistance={w2.animDistance} face="wow" time={t} phase={0.4} />
              <IronBucket position={[-0.35, 0.9, 0.35]} full={false} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.yell",
      ...cam.front({ actor: on(PLACE.square, -0.6, 0, 2.0), facing: 0, dist: 6.2, to: 5.0, side: 18, pitch: 8, fov: 46 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "DROP YOUR SWORDS!", color: "#ff4b3e" } },
      subjects: [subActor("mayor")],
      note: "Mayor Oak rushes forward waving frantically, terrified that swinging a sword will double the giant King Slime!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, -1.2, 0, 1.2), on(PLACE.square, -0.5, 0, 2.0), t, 0, 1.15);
        return (
          <>
            <group key="mayor" position={w.position}>
              <MayorOak rotationY={0.18} animation={w.moving ? "run" : "panic"} animDistance={w.animDistance} face="fear" time={t} />
            </group>
            <Bubble text="YOU'LL DOUBLE IT!" dark position={on(PLACE.square, -0.5, 2.5, 2.0)} scale={0.44 * pop(t, wordAt("3.yell", "double"))} />
          </>
        );
      },
    },
    {
      cue: "3.fire",
      ...cam.sweep({ on: on(PLACE.square, 0.4, 1.35, 1.2), dist: 12.6, distTo: 11.2, fromYaw: -26, toYaw: 14, pitch: 10, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subProp("tall-fire", [0, 1.2, 0], [2.5, 2.4, 1.6]), subActor("p1"), subActor("sam")],
      note: "The roaring voxel fire climbs higher above the wagon while panicked townsfolk retreat across the cobbles.",
      stage: (t) => {
        const back = moveBetween(on(PLACE.square, -0.2, 0, 1.8), on(PLACE.square, -0.85, 0, 2.5), t, 0, 1.6);
        return (
          <>
            <group key="tall-fire" position={on(PLACE.square, 1.5, 0, 0.3)}>
              <HayWagon rotationY={-0.35} fire={1.0} time={t} />
            </group>
            <group key="p1" position={back.position}>
              <Player who={9} rotationY={back.rotationY} animation={back.moving ? "walk" : "cower"} animDistance={back.animDistance} face="fear" time={t} />
            </group>
            <group key="sam" position={on(PLACE.square, -1.2, 0, 1.2)}>
              <Sam rotationY={0.75} animation="idle" lookAt={on(PLACE.square, 1.5, 1.8, 0.3)} face="uneasy" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.look",
      ...cam.sweep({ on: on(PLACE.square, -1.1, 0.72, 2.3), dist: 6.2, distTo: 5.0, fromYaw: -18, toYaw: 18, pitch: 14, fov: 46 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subActor("sam"), subProp("shoe-slime", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Hushed dramatic silence beat: Sam looks straight down at the harmless tiny green slime hopping gently beside his shoes!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.square, -1.45, 0, 2.2)}>
            <Sam rotationY={0.55} animation="crouch" lookAt={on(PLACE.square, -0.7, 0.28, 2.5)} face="wow" time={t} />
          </group>
          <group key="shoe-slime" position={on(PLACE.square, -0.7, Math.abs(Math.sin(t * 4.2)) * 0.26, 2.5)}>
            <SlimeCube size={0.52} hopHeight={0.08} hopSpeed={4.2} time={t} mood="happy" />
          </group>
        </>
      ),
    },
  ],
});
