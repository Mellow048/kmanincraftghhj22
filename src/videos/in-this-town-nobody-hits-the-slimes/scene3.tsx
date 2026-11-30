import type React from "react";
import {
  BlacksmithHolt,
  Block,
  HayWagon,
  IronBucket,
  MayorOak,
  OrangeCarrot,
  PLACE,
  Player,
  Puffs,
  Sam,
  SlimeCube,
  SubscribeSign,
  WoodenSword,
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
 * Scene 3 (16 shots): Eureka Realization + Sprint To Forge + 1->2->4->8 Slime Split Action + Water Rescue + Happy Slime Town + 3D Subscribe!
 * Cues: 4.clue .. 5.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Breaking The Bad Rule",
  shots: [
    {
      cue: "4.clue",
      ...cam.sweep({ on: on(PLACE.forge, -0.6, 1.65, -4.1), dist: 5.0, distTo: 3.8, fromYaw: 18, toYaw: -18, pitch: 4, fov: 44 }),
      zone: "forge",
      look: "warm-room",
      hud: { banner: { text: "THE GREEN SCUFFS!", color: "#6ee841" } },
      subjects: [subProp("clue-sword", [0, 0.3, 0], [0.55, 1.15, 0.3])],
      note: "Flashback realization push straight into Holt's green-scuffed wooden sword hanging on the brick wall!",
      stage: (t) => (
        <group key="clue-sword" position={on(PLACE.forge, -0.6, 1.75 + Math.sin(t * 4) * 0.05, -4.22)} rotation={[0, 0, 0.25]}>
          <WoodenSword scale={1.6} scuffed />
        </group>
      ),
    },
    {
      cue: "4.real",
      ...cam.sweep({ on: on(PLACE.forge, -0.3, 0.95, -1.5), dist: 7.8, distTo: 6.6, fromYaw: -18, toYaw: 16, pitch: 10, fov: 46 }),
      zone: "forge",
      look: "warm-room",
      hud: { banner: { text: "HOLT SHRANK THEM ON PURPOSE!", color: "#ffd84d" } },
      subjects: [subActor("holt"), subProp("shrunk-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Flashback reveal: Holt smiling gently beside his wooden sword watching a harmless shoebox baby slime hop safely!",
      stage: (t) => (
        <>
          <group key="holt" position={on(PLACE.forge, -0.95, 0, -1.6)}>
            <BlacksmithHolt rotationY={0.75} animation="crouch" lookAt={on(PLACE.forge, 0.25, 0.3, -1.4)} face="smile" time={t} carry={<WoodenSword rotation={[0.4, 0, -0.2]} scuffed />} />
          </group>
          <group key="shrunk-slime" position={on(PLACE.forge, 0.3, Math.abs(Math.sin(t * 5.2)) * 0.34, -1.4)}>
            <SlimeCube size={0.52} hopHeight={0.1} hopSpeed={5.2} time={t} mood="happy" />
          </group>
        </>
      ),
    },
    {
      cue: "4.rule2",
      ...cam.front({ actor: on(PLACE.square, 0, 0, 2.2), facing: 0, dist: 6.8, to: 5.6, side: 16, pitch: 8, fov: 46 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "TINY SLIMES = ZERO DAMAGE!", color: "#4ce87a" } },
      subjects: [subActor("sam"), subProp("rule-tiny", [0, 0.26, 0], [0.55, 0.55, 0.55])],
      note: "Sam snaps up determined with a bright smile as his tiny slime bounces enthusiastically beside his sneakers!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.square, -0.45, 0, 2.2)}>
            <Sam rotationY={0.15} animation="point" face="brave" time={t} />
          </group>
          <group key="rule-tiny" position={on(PLACE.square, 0.5, Math.abs(Math.sin(t * 5.6)) * 0.38, 2.35)}>
            <SlimeCube size={0.52} hopHeight={0.12} hopSpeed={5.6} time={t} mood="happy" />
          </group>
        </>
      ),
    },
    {
      cue: "4.grab",
      ...cam.sweep({ on: on(PLACE.forge, -0.7, 1.15, -1.6), dist: 9.4, distTo: 8.0, fromYaw: 24, toYaw: -14, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "lantern-night",
      subjects: [subActor("sam")],
      note: "Sam snatches the green-scuffed Wooden Sword right off Holt's brick wall and bursts forward sprinting toward the Town Square!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, -0.65, 0, -2.9), on(PLACE.forge, -0.45, 0, -0.2), t, 0.2, 1.45);
        const grabbed = t >= wordAt("4.grab", "grabbed") - 0.15;
        return (
          <>
            <group key="sam" position={w.position}>
              <Sam
                rotationY={w.moving ? w.rotationY : 0.25}
                animation={w.moving ? "run" : "reachUp"}
                animDistance={w.animDistance}
                face="brave"
                time={t}
                carry={grabbed ? <WoodenSword rotation={[0.5, 0, -0.2]} scale={1.15} scuffed /> : undefined}
              />
            </group>
            {!grabbed ? (
              <group position={on(PLACE.forge, -0.6, 1.75, -4.22)} rotation={[0, 0, 0.25]}>
                <WoodenSword scale={1.45} scuffed />
              </group>
            ) : null}
          </>
        );
      },
    },
    {
      cue: "4.swing",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.45, -1.2), dist: 12.6, distTo: 11.0, fromYaw: -22, toYaw: 12, pitch: 10, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subActor("sam"), subProp("king-target", [0, 1.35, 0], [2.65, 2.65, 2.65]), subActor("mayor")],
      note: "HEROIC ACTION LEAP: Mayor Oak yells STOP as Sam leaps across the side flank swinging Holt's Wooden Sword straight into the 3-block King Slime!",
      stage: (t) => {
        const leap = ease(ramp(t, 0.1, wordAt("4.swing", "hard") + 0.15));
        const jumpY = Math.sin(leap * Math.PI) * 1.15;
        const pos = on(PLACE.square, 1.25 - leap * 0.4, jumpY, 0.6 - leap * 1.4);
        return (
          <>
            <group key="king-target" position={on(PLACE.square, 0, 0.85, -2.5)}>
              <SlimeCube size={2.65} hopHeight={0} squish={leap > 0.7 ? 0.38 : 0} time={t} mood="angry" />
            </group>
            <group key="sam" position={pos}>
              <Sam
                rotationY={-0.75}
                animation="jump"
                face="brave"
                time={t}
                carry={<WoodenSword rotation={[-0.4 + leap * 1.9, 0, -0.15]} scale={1.25} scuffed />}
              />
            </group>
            <group key="mayor" position={on(PLACE.square, -1.05, 0, 0.9)}>
              <MayorOak rotationY={0.55} animation="panic" face="fear" time={t} />
            </group>
            {leap > 0.65 ? <Puffs position={on(PLACE.square, 0.4, 1.6, -1.5)} color="#7dff4d" count={12} size={0.28} /> : null}
          </>
        );
      },
    },
    {
      cue: "4.two",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.2, -0.3), dist: 12.6, distTo: 11.2, fromYaw: 46, toYaw: 20, pitch: 14, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "POP! 1 → 2 MEDIUM SLIMES!", color: "#6ee841" } },
      subjects: [subProp("med-l", [0, 0.7, 0], [1.35, 1.35, 1.35]), subProp("med-r", [0, 0.7, 0], [1.35, 1.35, 1.35]), subActor("sam")],
      note: "POP!! Diagonal action cut: the giant slime blasts cleanly apart into TWO medium slimes bouncing forward off both sides of the Stone Well!",
      stage: (t) => {
        const sp = ease(ramp(t, 0.05, 0.85));
        const arc = Math.sin(sp * Math.PI) * 1.25;
        return (
          <>
            <group key="med-l" position={on(PLACE.square, -0.35 - sp * 0.65, 0.6 * (1 - sp) + arc, -0.8 + sp * 1.2)}>
              <SlimeCube size={1.35} hopHeight={0.25} hopSpeed={4.0} phase={0.1} time={t} mood="angry" />
            </group>
            <group key="med-r" position={on(PLACE.square, 0.35 + sp * 0.65, 0.6 * (1 - sp) + arc, -0.8 + sp * 1.2)}>
              <SlimeCube size={1.35} hopHeight={0.25} hopSpeed={4.2} phase={1.3} time={t} mood="angry" />
            </group>
            <group key="sam" position={on(PLACE.square, 0, 0, 1.6)}>
              <Sam rotationY={0.2} animation="idle" face="brave" time={t} carry={<WoodenSword rotation={[0.4, 0, 0]} scale={1.15} scuffed />} />
            </group>
            <Puffs position={on(PLACE.square, 0, 1.4, -1.2)} color="#7dff4d" count={14} size={0.28} />
          </>
        );
      },
    },
    {
      cue: "4.worse",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.15, 2.2), dist: 9.8, distTo: 8.4, fromYaw: -18, toYaw: 18, pitch: 10, fov: 48 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "SAM, YOU MADE IT WORSE!", color: "#ff4b3e" } },
      subjects: [subActor("c1"), subActor("c2")],
      note: "Peak crowd panic: townsfolk rush forward throwing their hands up screaming at Sam thinking two medium slimes are twice as bad!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.5, 0, 2.0), on(PLACE.square, -1.0, 0, 2.5), t, 0, 1.15);
        const w2 = moveBetween(on(PLACE.square, 1.5, 0, 2.0), on(PLACE.square, 1.0, 0, 2.5), t, 0, 1.15);
        return (
          <>
            <group key="c1" position={w1.position}>
              <Player who={2} rotationY={w1.moving ? w1.rotationY : 0.35} animation={w1.moving ? "run" : "panic"} animDistance={w1.animDistance} face="fear" time={t} phase={0.1} />
            </group>
            <group key="c2" position={w2.position}>
              <Player who={7} rotationY={w2.moving ? w2.rotationY : -0.35} animation={w2.moving ? "run" : "panic"} animDistance={w2.animDistance} face="wow" time={t} phase={0.6} />
            </group>
            <SlimeCube position={on(PLACE.square, -1.8, 0, -0.3)} size={1.35} hopHeight={0.5} time={t} mood="angry" />
            <SlimeCube position={on(PLACE.square, 1.8, 0, -0.3)} size={1.35} hopHeight={0.5} phase={1.5} time={t} mood="angry" />
          </>
        );
      },
    },
    {
      cue: "4.four",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.15, 0.2), dist: 11.4, distTo: 10.0, fromYaw: 46, toYaw: 20, pitch: 12, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subActor("sam"), subProp("med-a", [0, 0.65, 0], [1.3, 1.3, 1.3]), subProp("med-b", [0, 0.65, 0], [1.3, 1.3, 1.3])],
      note: "Fearless combo: Sam dashes left, then pivots right delivering crisp wooden-sword swings straight into both medium slimes!",
      stage: (t) => {
        const dash = ease(ramp(t, 0.1, wordAt("4.four", "right") + 0.15));
        const ws = moveBetween(on(PLACE.square, -0.85, 0, 0.9), on(PLACE.square, 0.85, 0, 0.9), t, 0.15, 1.45);
        return (
          <>
            <group key="sam" position={ws.position}>
              <Sam
                rotationY={ws.moving ? ws.rotationY : 0.35}
                animation={ws.moving ? "run" : "reach"}
                animDistance={ws.animDistance}
                face="brave"
                time={t}
                carry={<WoodenSword rotation={[0.3 + Math.sin(t * 14) * 1.1, 0, -0.15]} scale={1.25} scuffed />}
              />
            </group>
            <group key="med-a" position={on(PLACE.square, -1.35, 0, -0.3)}>
              <SlimeCube size={1.28} hopHeight={0.2} squish={dash > 0.2 ? 0.5 : 0} time={t} mood="angry" />
            </group>
            <group key="med-b" position={on(PLACE.square, 1.35, 0, -0.3)}>
              <SlimeCube size={1.28} hopHeight={0.2} squish={dash > 0.75 ? 0.5 : 0} time={t} mood="angry" />
            </group>
            <Puffs position={on(PLACE.square, dash > 0.5 ? 1.2 : -1.2, 0.8, -0.2)} color="#7dff4d" count={10} size={0.22} />
          </>
        );
      },
    },
    {
      cue: "4.eight",
      ...cam.sweep({ on: on(PLACE.square, 0, 0.85, 0.5), dist: 11.8, distTo: 10.2, fromYaw: -40, toYaw: -12, pitch: 30, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "POP! 8 HARMLESS BABY SLIMES!", color: "#4ce87a" } },
      subjects: [subProp("mini-1", [0, 0.28, 0], [0.55, 0.55, 0.55]), subProp("mini-2", [0, 0.28, 0], [0.55, 0.55, 0.55]), subActor("sam")],
      note: "POP, POP!! Eight gleaming tiny green baby slimes burst outward scattering across the cobbles like happy green marbles!",
      stage: (t) => {
        const out = ease(ramp(t, 0.05, 0.95));
        const spots: [number, number][] = [
          [-1.5, -0.4], [-0.9, 1.3], [0.0, 1.8], [0.9, 1.3],
          [1.5, -0.4], [-1.2, -1.0], [1.2, -1.0], [0.4, 0.5],
        ];
        return (
          <>
            <group key="sam" position={on(PLACE.square, -0.15, 0, 0.1)}>
              <Sam rotationY={0.15} animation="wave" face="grin" time={t} carry={<WoodenSword rotation={[0.3, 0, -0.2]} scale={1.1} scuffed />} />
            </group>
            {spots.map(([dx, dz], i) => (
              <group key={i === 0 ? "mini-1" : i === 4 ? "mini-2" : `m_${i}`} position={on(PLACE.square, dx * out, Math.abs(Math.sin(t * 5.6 + i)) * 0.35, dz * out)}>
                <SlimeCube size={0.5} hopHeight={0.12} hopSpeed={5.2 + (i % 3) * 0.6} phase={i * 0.8} time={t} mood="happy" />
              </group>
            ))}
            <Puffs position={on(PLACE.square, 0, 0.7, 0.2)} color="#7dff4d" count={14} size={0.24} />
          </>
        );
      },
    },
    {
      cue: "4.free",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.25, -0.4), dist: 12.2, distTo: 10.6, fromYaw: -18, toYaw: 16, pitch: 14, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      hud: { banner: { text: "WATER WELL WIDE OPEN!", color: "#52c8ff" } },
      subjects: [subActor("v1"), subActor("v2")],
      note: "Victory rush: villagers scoop brimming blue water buckets right beside the newly opened Stone Water Well and dash forward toward the fire!",
      stage: (t) => {
        const r1 = moveBetween(on(PLACE.square, -1.55, 0, -0.8), on(PLACE.square, -0.95, 0, 1.4), t, 0, 1.35);
        const r2 = moveBetween(on(PLACE.square, 1.55, 0, -0.8), on(PLACE.square, 0.95, 0, 1.4), t, 0.05, 1.4);
        return (
          <>
            <group key="v1" position={r1.position}>
              <Player who={1} rotationY={r1.rotationY} animation={r1.moving ? "run" : "reach"} animDistance={r1.animDistance} arms="hold" face="grin" time={t} />
              <IronBucket position={[0.35, 0.9, 0.35]} full />
            </group>
            <group key="v2" position={r2.position}>
              <Player who={4} rotationY={r2.rotationY} animation={r2.moving ? "run" : "reach"} animDistance={r2.animDistance} arms="hold" face="grin" time={t} phase={0.4} />
              <IronBucket position={[-0.35, 0.9, 0.35]} full />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.splash",
      ...cam.sweep({ on: on(PLACE.square, 0.8, 1.25, 0.4), dist: 11.4, distTo: 9.8, fromYaw: -48, toYaw: -26, pitch: 12, fov: 50 }),
      zone: "square",
      look: "lantern-night",
      subjects: [subActor("v1"), subProp("douse-wagon", [0, 1.0, 0], [2.4, 2.0, 1.5])],
      note: "SPLASH!! Villagers step up hurling glistening arcs of blocky blue water cubes onto the burning Hay Wagon extinguishing the roaring flames!",
      stage: (t) => {
        const sp = ease(ramp(t, wordAt("5.splash", "splashed") - 0.15, wordAt("5.splash", "flame") + 0.25));
        const w1 = moveBetween(on(PLACE.square, -1.1, 0, 1.0), on(PLACE.square, -0.55, 0, 0.7), t, 0, 1.1);
        return (
          <>
            <group key="douse-wagon" position={on(PLACE.square, 1.6, 0, 0.2)}>
              <HayWagon rotationY={-0.35} fire={Math.max(0, 1 - sp)} time={t} />
            </group>
            <group key="v1" position={w1.position}>
              <Player who={1} rotationY={w1.moving ? w1.rotationY : 1.1} animation={w1.moving ? "run" : "reach"} animDistance={w1.animDistance} face="brave" time={t} />
              <IronBucket position={[0.35, 0.95, 0.35]} full={sp < 0.7} />
            </group>
            {sp > 0.05 && sp < 0.95 ? (
              <group position={on(PLACE.square, -0.1 + sp * 1.7, 1.2 + Math.sin(sp * Math.PI) * 1.1, 0.5 - sp * 0.3)}>
                <Block position={[0, 0, 0]} size={[0.35, 0.35, 0.35]} color="#3bb8ff" emissive="#1c88e0" emissiveIntensity={0.45} />
                <Block position={[0.25, 0.18, 0.15]} size={[0.24, 0.24, 0.24]} color="#7ad4ff" />
              </group>
            ) : null}
            {sp > 0.45 ? <Puffs position={on(PLACE.square, 1.6, 1.8, 0.2)} color="#d8e4f0" count={12} size={0.28} /> : null}
          </>
        );
      },
    },
    {
      cue: "5.safe",
      ...cam.sweep({ on: on(PLACE.square, 0, 1.25, 1.8), dist: 11.4, distTo: 9.8, fromYaw: 18, toYaw: -18, pitch: 10, fov: 50 }),
      zone: "square",
      look: "overworld-golden",
      hud: { banner: { text: "TOWN SAVED!", color: "#4ce87a" } },
      subjects: [subActor("sam"), subActor("mayor"), subActor("v2")],
      note: "Warm morning dawn breaks over the saved Town Square as Mayor Oak and neighbors gather cheering around Sam!",
      stage: (t) => {
        const wm = moveBetween(on(PLACE.square, -1.65, 0, 1.2), on(PLACE.square, -1.2, 0, 1.6), t, 0, 1.25);
        const w2 = moveBetween(on(PLACE.square, 1.65, 0, 1.2), on(PLACE.square, 1.2, 0, 1.6), t, 0, 1.25);
        return (
          <>
            <group key="sam" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 6)) * 0.28, 2.0)}>
              <Sam rotationY={0} animation="jump" face="laugh" time={t} />
            </group>
            <group key="mayor" position={wm.position}>
              <MayorOak rotationY={wm.moving ? wm.rotationY : 0.45} animation={wm.moving ? "walk" : "wave"} animDistance={wm.animDistance} face="grin" time={t} />
            </group>
            <group key="v2" position={w2.position}>
              <Player who={4} rotationY={w2.moving ? w2.rotationY : -0.45} animation={w2.moving ? "walk" : "jump"} animDistance={w2.animDistance} face="laugh" time={t} phase={0.4} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.pets",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.05, 4.6), dist: 10.6, distTo: 9.2, fromYaw: -18, toYaw: 16, pitch: 12, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("k1"), subActor("k2"), subProp("pet-a", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Joyous sunlit Main Street parade: laughing kids jog forward down the plank road with a whole pack of tiny bouncing green slimes hopping happily right beside them!",
      stage: (t) => {
        const k1 = moveBetween(on(PLACE.street, -0.95, 0, 2.2), on(PLACE.street, -0.95, 0, 5.6), t, 0, 1.9);
        const k2 = moveBetween(on(PLACE.street, 0.95, 0, 2.6), on(PLACE.street, 0.95, 0, 6.0), t, 0, 1.9);
        const p1 = moveBetween(on(PLACE.street, -0.35, 0, 1.6), on(PLACE.street, -0.35, 0, 5.0), t, 0.08, 1.95);
        const p2 = moveBetween(on(PLACE.street, 0.35, 0, 1.4), on(PLACE.street, 0.35, 0, 4.8), t, 0.08, 1.95);
        const p3 = moveBetween(on(PLACE.street, 0.0, 0, 2.8), on(PLACE.street, 0.0, 0, 6.2), t, 0.08, 1.95);
        return (
          <>
            <group key="k1" position={k1.position}>
              <Player who={8} rotationY={k1.rotationY} animation={k1.moving ? "run" : "jump"} animDistance={k1.animDistance} face="laugh" time={t} />
            </group>
            <group key="k2" position={k2.position}>
              <Player who={6} rotationY={k2.rotationY} animation={k2.moving ? "run" : "jump"} animDistance={k2.animDistance} face="grin" time={t} phase={0.4} />
            </group>
            <group key="pet-a" position={[p1.position[0], Math.abs(Math.sin(t * 5.8)) * 0.36, p1.position[2]]}>
              <SlimeCube size={0.5} hopHeight={0.12} hopSpeed={5.8} phase={0.2} time={t} mood="happy" />
            </group>
            <SlimeCube position={p2.position} size={0.48} hopHeight={0.52} hopSpeed={6.2} phase={1.3} time={t} mood="happy" />
            <SlimeCube position={p3.position} size={0.5} hopHeight={0.46} hopSpeed={5.5} phase={2.4} time={t} mood="happy" />
          </>
        );
      },
    },
    {
      cue: "5.holt2",
      ...cam.sweep({ on: on(PLACE.forge, -0.2, 1.0, -1.4), dist: 8.4, distTo: 7.2, fromYaw: -18, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("holt"), subProp("holt-pet", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Heartwarming payoff: grumpy Blacksmith Holt finally cracks a warm smile and tosses a bright orange Minecraft carrot in a smooth arc to his tiny slime!",
      stage: (t) => {
        const toss = ease(ramp(t, wordAt("5.holt2", "tossed") - 0.1, wordAt("5.holt2", "carrot") + 0.3));
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -0.9, 0, -1.5)}>
              <BlacksmithHolt rotationY={0.85} animation="reach" face="grin" time={t} />
            </group>
            <group key="holt-pet" position={on(PLACE.forge, 0.65, Math.abs(Math.sin(t * 5.8)) * 0.38, -1.3)}>
              <SlimeCube size={0.54} rotationY={-0.85} hopHeight={0.12} hopSpeed={5.8} time={t} mood="happy" />
            </group>
            <OrangeCarrot
              position={on(PLACE.forge, -0.45 + toss * 1.0, 1.15 + Math.sin(toss * Math.PI) * 0.75 - toss * 0.75, -1.4)}
              rotation={[0, toss * 6, 0.4]}
              scale={1.25}
            />
          </>
        );
      },
    },
    {
      cue: "5.end",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.1, 4.0), dist: 9.4, distTo: 8.2, fromYaw: 18, toYaw: -16, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("sam"), subProp("end-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Bright sunny Main Street walkout: Sam strolls proudly down the flower-lined boulevard with his tiny green slime bouncing right beside him!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.street, -0.45, 0, 2.4), on(PLACE.street, -0.45, 0, 5.0), t, 0, 1.9);
        const s = moveBetween(on(PLACE.street, 0.45, 0, 2.7), on(PLACE.street, 0.45, 0, 5.3), t, 0.05, 1.95);
        return (
          <>
            <group key="sam" position={w.position}>
              <Sam rotationY={w.rotationY} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={t} />
            </group>
            <group key="end-slime" position={[s.position[0], Math.abs(Math.sin(t * 5.6)) * 0.36, s.position[2]]}>
              <SlimeCube size={0.52} hopHeight={0.1} hopSpeed={5.6} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.cta",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.6, 3.6), dist: 9.8, distTo: 8.6, fromYaw: -16, toYaw: 16, pitch: 8, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subActor("sam"), subProp("cta-sign", [0, 2.35, 0], [1.8, 1.2, 0.4]), subProp("cta-slime", [0, 0.28, 0], [0.55, 0.55, 0.55])],
      note: "Iconic v8 Subscribe finale: Sam and his bouncing baby green slimes cheer right beneath the gleaming 3D red SUBSCRIBE sign on Main Street!",
      stage: (t) => (
        <>
          <group key="sam" position={on(PLACE.street, -0.8, 0, 4.0)}>
            <Sam rotationY={0.18} animation="wave" face="laugh" time={t} />
          </group>
          <group key="cta-slime" position={on(PLACE.street, 0.85, Math.abs(Math.sin(t * 6.0)) * 0.4, 4.2)}>
            <SlimeCube size={0.56} hopHeight={0.12} hopSpeed={6.0} time={t} mood="happy" />
          </group>
          <SlimeCube position={on(PLACE.street, 0.1, 0, 4.6)} size={0.46} hopHeight={0.42} hopSpeed={5.2} phase={1.2} time={t} mood="happy" />
          <group key="cta-sign" position={on(PLACE.street, 0, 0, 2.2)}>
            <SubscribeSign position={[0, 2.35, 0]} scale={1.12 * Math.max(0.5, pop(t, 0.15))} />
          </group>
        </>
      ),
    },
  ],
});
