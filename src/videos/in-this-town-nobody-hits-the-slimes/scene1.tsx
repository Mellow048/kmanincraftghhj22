import type React from "react";
import {
  BlacksmithHolt,
  Bubble,
  MayorOak,
  MelonStack,
  NoSlimeSign,
  PLACE,
  Player,
  Puffs,
  ROBE,
  Sam,
  SchoolBench,
  SlimeCube,
  Villager,
  WoodenBroom,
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
 * Scene 1 (15 shots): Sunlit Main Street Hook + Bakery Blockade + Mayor Oak's Law + Forge Flashback + Tiny Slime Clue!
 * Cues: 1.hook .. 2.warn
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Nobody Hits The Slimes",
  shots: [
    {
      cue: "1.hook",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.15, 3.6), dist: 8.4, distTo: 7.8, fromYaw: -10, toYaw: 10, pitch: 12, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      hud: { clock: "NO SLIME HITTING" },
      subjects: [subProp("hook-slime", [0, 0.95, 0], [1.85, 1.85, 1.85]), subActor("sam")],
      note: "Bright daylight VillageStreet hook: giant glossy squash-and-stretch Slime bounces down Main Street while Sam sidesteps forward and villagers scatter!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.street, -0.82, 0, 3.8), on(PLACE.street, -0.68, 0, 5.1), t, 0, 1.8);
        const flee = moveBetween(on(PLACE.street, 1.45, 0, 3.4), on(PLACE.street, 2.2, 0, 6.2), t, 0.1, 1.6);
        const bounceZ = 2.0 + t * 0.45;
        return (
          <>
            <group key="hook-slime" position={on(PLACE.street, 0.48, 0, bounceZ)}>
              <SlimeCube size={1.8} hopHeight={0.55} hopSpeed={3.2} time={t} mood="happy" />
            </group>
            <group key="sam" position={ws.position}>
              <Sam rotationY={ws.rotationY} animation={ws.moving ? "walk" : "cower"} animDistance={ws.animDistance} face="wow" time={t} />
            </group>
            <Player who={3} position={flee.position} rotationY={flee.rotationY} animation={flee.moving ? "run" : "cower"} animDistance={flee.animDistance} face="fear" time={t} />
            <Villager robe={ROBE.blue} position={on(PLACE.street, -2.2, 0, -2.5)} rotationY={0.4} lean={0.2} />
          </>
        );
      },
    },
    {
      cue: "1.block",
      ...cam.sweep({ on: on(PLACE.street, -1.2, 1.1, 2.8), dist: 9.4, distTo: 8.2, fromYaw: 18, toYaw: 34, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subProp("bakery-slime", [0, 0.95, 0], [1.85, 1.85, 1.85]), subActor("baker")],
      note: "A giant bouncy green slime jams right outside the brick bakery doorway while the frustrated baker steps forward waving his hands toward camera.",
      stage: (t) => {
        const wb = moveBetween(on(PLACE.street, -0.45, 0, 2.6), on(PLACE.street, -0.1, 0, 3.8), t, 0, 1.3);
        return (
          <>
            <group key="bakery-slime" position={on(PLACE.street, -2.15, 0, 2.4)}>
              <SlimeCube size={1.85} rotationY={Math.PI / 2} hopHeight={0.25} hopSpeed={2.6} time={t} mood="sleepy" />
            </group>
            <group key="baker" position={wb.position}>
              <Player who={5} rotationY={wb.moving ? wb.rotationY : 0.35} animation={wb.moving ? "walk" : "panic"} animDistance={wb.animDistance} face="angry" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.freeze",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.05, 5.2), dist: 9.8, distTo: 8.4, fromYaw: -16, toYaw: 18, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("v1"), subActor("v2")],
      note: "Comedic Main Street beat: two townsfolk freeze and hurriedly retreat forward down the plank boulevard away from the approaching slime!",
      stage: (t) => {
        const b1 = moveBetween(on(PLACE.street, -0.9, 0, 3.8), on(PLACE.street, -0.9, 0, 6.2), t, 0.25, 1.85);
        const b2 = moveBetween(on(PLACE.street, 0.9, 0, 4.2), on(PLACE.street, 0.9, 0, 6.6), t, 0.3, 1.9);
        return (
          <>
            <group key="v1" position={b1.position}>
              <Player who={1} rotationY={b1.rotationY} animation={b1.moving ? "creep" : "cower"} animDistance={b1.animDistance} face="scared" time={t} phase={0.1} />
            </group>
            <group key="v2" position={b2.position}>
              <Player who={4} rotationY={b2.rotationY} animation={b2.moving ? "creep" : "cower"} animDistance={b2.animDistance} face="fear" time={t} phase={0.5} />
            </group>
            <SlimeCube position={on(PLACE.street, 0, 0, 1.2)} size={1.65} hopHeight={0.45} time={t} mood="curious" />
          </>
        );
      },
    },
    {
      cue: "1.rule",
      ...cam.sweep({ on: on(PLACE.street, 0.4, 1.15, 2.2), dist: 8.8, distTo: 7.4, fromYaw: -18, toYaw: 14, pitch: 9, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      hud: { banner: { text: "MAYOR OAK'S LAW: DO NOT HIT!", color: "#ff5548" } },
      subjects: [subActor("mayor"), subProp("rule-sign", [0, 1.0, 0], [1.2, 1.7, 0.4])],
      note: "Mayor Oak in his oak top hat & green coat steps forward beside a bold crimson NO-SLIME sign pointing sternly!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.street, -0.5, 0, 1.4), on(PLACE.street, -0.1, 0, 2.3), t, 0, 1.15);
        return (
          <>
            <group key="mayor" position={w.position}>
              <MayorOak rotationY={w.moving ? w.rotationY : 0.25} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="angry" time={t} />
            </group>
            <group key="rule-sign" position={on(PLACE.street, 1.15, 0, 2.1)}>
              <NoSlimeSign rotationY={-0.3} scale={1.15 * Math.max(0.5, pop(t, 0.2))} />
            </group>
            <Bubble text="NO HITTING!" dark position={on(PLACE.street, -0.1, 2.55, 2.3)} scale={0.42 * pop(t, wordAt("1.rule", "signs"))} />
          </>
        );
      },
    },
    {
      cue: "1.broom",
      ...cam.sweep({ on: on(PLACE.forge, -0.1, 1.1, -1.4), dist: 10.2, distTo: 8.8, fromYaw: 28, toYaw: -10, pitch: 12, fov: 48 }),
      zone: "forge",
      look: "warm-room",
      hud: { clock: "LAST YEAR · FLASHBACK" },
      subjects: [subActor("holt"), subProp("flash-slime", [0, 0.7, 0], [1.4, 1.4, 1.4])],
      note: "Warm flashback at Holt's stonebrick forge: Blacksmith Holt strides in swinging a wooden broom straight into a bouncing slime!",
      stage: (t) => {
        const swat = ease(ramp(t, wordAt("1.broom", "swatted") - 0.15, wordAt("1.broom", "broom") + 0.15));
        const wh = moveBetween(on(PLACE.forge, -1.15, 0, -1.6), on(PLACE.forge, -0.75, 0, -1.2), t, 0, 1.0);
        return (
          <>
            <group key="holt" position={wh.position}>
              <BlacksmithHolt
                rotationY={wh.moving ? wh.rotationY : 1.05}
                animation={wh.moving ? "walk" : "reach"}
                animDistance={wh.animDistance}
                face="angry"
                time={t}
                carry={<WoodenBroom rotation={[0.4 + swat * 1.1, 0, -0.25]} />}
              />
            </group>
            <group key="flash-slime" position={on(PLACE.forge, 0.45 + swat * 0.35, 0, -1.4)}>
              <SlimeCube size={1.35} hopHeight={0.2} squish={swat * 0.6} time={t} mood="angry" />
            </group>
            {swat > 0.35 ? <Puffs position={on(PLACE.forge, 0.4, 0.8, -1.4)} color="#7dff4d" count={6} size={0.18} /> : null}
          </>
        );
      },
    },
    {
      cue: "1.split",
      ...cam.sweep({ on: on(PLACE.forge, 0.1, 1.0, -1.3), dist: 10.6, distTo: 9.2, fromYaw: 20, toYaw: -16, pitch: 12, fov: 50 }),
      zone: "forge",
      look: "warm-room",
      hud: { banner: { text: "POP! 1 → 4 CUBES!", color: "#6ee841" } },
      subjects: [subProp("s1", [0, 0.5, 0], [0.95, 0.95, 0.95]), subProp("s2", [0, 0.5, 0], [0.95, 0.95, 0.95]), subActor("holt")],
      note: "Pop, pop! Four energetic medium slimes burst outward on parabolic bounce arcs across Holt's forge hearth as Holt staggers back!",
      stage: (t) => {
        const burst = ease(ramp(t, 0.05, 0.85));
        return (
          <>
            <group key="holt" position={on(PLACE.forge, -1.15, 0, -0.7)}>
              <BlacksmithHolt rotationY={0.75} animation="panic" face="wow" time={t} />
            </group>
            <group key="s1" position={on(PLACE.forge, 0.25 + burst * 0.55, 0, -2.0)}>
              <SlimeCube size={0.92} hopHeight={0.65} hopSpeed={4.6} phase={0.1} time={t} mood="angry" />
            </group>
            <group key="s2" position={on(PLACE.forge, 0.45 + burst * 0.75, 0, -0.6)}>
              <SlimeCube size={0.92} hopHeight={0.7} hopSpeed={5.0} phase={1.4} time={t} mood="happy" />
            </group>
            <SlimeCube position={on(PLACE.forge, 1.25, 0, -2.2)} size={0.88} hopHeight={0.6} hopSpeed={4.4} phase={2.6} time={t} mood="curious" />
            <SlimeCube position={on(PLACE.forge, 1.7, 0, -1.4)} size={0.88} hopHeight={0.55} hopSpeed={4.8} phase={3.8} time={t} mood="happy" />
            <Puffs position={on(PLACE.forge, 0.8, 0.9, -1.5)} color="#7dff4d" count={10} size={0.2} />
          </>
        );
      },
    },
    {
      cue: "1.own",
      ...cam.streetOverview({
        from: on(PLACE.street, 0, 0, 12.6),
        to: on(PLACE.street, 0, 0, 10.6),
        on: on(PLACE.street, 0, 1.0, 0.4),
        onTo: on(PLACE.street, 0, 1.0, 1.8),
        height: 4.4,
        fov: 50,
      }),
      zone: "street",
      look: "overworld-day",
      subjects: [subProp("boss-a", [0, 0.92, 0], [1.8, 1.8, 1.8]), subProp("boss-b", [0, 0.8, 0], [1.55, 1.55, 1.55])],
      note: "Wide sunlit Main Street crane: huge bouncy green slimes parade lazily down the boulevard while townspeople hug the cottage curbs.",
      stage: (t) => (
        <>
          <group key="boss-a" position={on(PLACE.street, -0.55, 0, 2.6 - t * 0.45)}>
            <SlimeCube size={1.75} hopHeight={0.65} hopSpeed={2.9} phase={0.2} time={t} mood="happy" />
          </group>
          <group key="boss-b" position={on(PLACE.street, 0.85, 0, -1.2 + t * 0.45)}>
            <SlimeCube size={1.5} hopHeight={0.55} hopSpeed={3.4} phase={1.9} time={t} mood="curious" />
          </group>
          <Player who={2} position={on(PLACE.street, -2.4, 0, 3.0)} rotationY={1.0} animation="cower" face="uneasy" time={t} />
          <Player who={7} position={on(PLACE.street, 2.4, 0, 0.5)} rotationY={-1.0} animation="cower" face="uneasy" time={t} />
        </>
      ),
    },
    {
      cue: "1.bench",
      ...cam.sweep({ on: on(PLACE.street, -0.1, 1.05, -6.2), dist: 9.4, distTo: 8.2, fromYaw: -20, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subProp("bench-slime", [0, 0.8, 0], [1.55, 1.55, 1.55]), subActor("kid")],
      note: "Comedic morning beat: a massive sleepy slime sprawls across the wooden school bench while a kid walks forward looking back annoyed.",
      stage: (t) => {
        const wk = moveBetween(on(PLACE.street, -1.1, 0, -6.7), on(PLACE.street, -0.85, 0, -5.6), t, 0, 1.35);
        return (
          <>
            <SchoolBench position={on(PLACE.street, 0.55, 0, -6.9)} />
            <group key="bench-slime" position={on(PLACE.street, 0.55, 0.55 + Math.sin(t * 4) * 0.04, -6.85)}>
              <SlimeCube size={1.5} hopHeight={0.08} hopSpeed={1.6} squish={0.18} time={t} mood="sleepy" />
            </group>
            <group key="kid" position={wk.position}>
              <Player who={8} rotationY={wk.moving ? wk.rotationY : 0.4} animation={wk.moving ? "walk" : "lookAround"} animDistance={wk.animDistance} face="frown" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.market",
      ...cam.sweep({ on: on(PLACE.street, -0.3, 1.3, 5.2), dist: 9.2, distTo: 7.8, fromYaw: 20, toYaw: -16, pitch: 14, fov: 48 }),
      zone: "street",
      look: "overworld-day",
      hud: { banner: { text: "6 MELONS SQUASHED!", color: "#ff5548" } },
      subjects: [subProp("melon-slime", [0, 0.78, 0], [1.55, 1.55, 1.55]), subProp("melons", [0, 0.4, 0], [1.5, 0.85, 1.0])],
      note: "SPLAT! A heavy green slime drops squarely onto six stacked striped melons on the market street, squashing them flat with red juice!",
      stage: (t) => {
        const hitAt = wordAt("1.market", "squashed");
        const land = ease(ramp(t, hitAt - 0.25, hitAt + 0.15));
        const yDrop = (1 - land) * 1.45 + 0.12 * land;
        return (
          <>
            <group key="melons" position={on(PLACE.street, -0.3, 0, 5.2)}>
              <MelonStack squashed={land} />
            </group>
            <group key="melon-slime" position={on(PLACE.street, -0.3, yDrop, 5.2)}>
              <SlimeCube size={1.5} hopHeight={0} squish={land > 0.7 ? 0.35 : 0} time={t} mood="happy" />
            </group>
            {land > 0.65 ? <Puffs position={on(PLACE.street, -0.3, 0.35, 5.2)} color="#e84855" count={8} size={0.18} /> : null}
            <Villager robe={ROBE.farmer} position={on(PLACE.street, -2.0, 0, 4.6)} rotationY={1.1} lean={0.3} />
          </>
        );
      },
    },
    {
      cue: "1.wait",
      ...cam.sweep({ on: on(PLACE.street, 0, 1.0, 0.4), dist: 10.6, distTo: 9.2, fromYaw: -16, toYaw: 18, pitch: 10, fov: 50 }),
      zone: "street",
      look: "overworld-day",
      subjects: [subActor("w1"), subActor("w2"), subProp("cross-slime", [0, 0.7, 0], [1.35, 1.35, 1.35])],
      note: "Pedestrians halt awkwardly on both sides of the plank road while one unbothered green slime leisurely hops straight across!",
      stage: (t) => {
        const cross = ease(ramp(t, 0, 2.0));
        return (
          <>
            <group key="w1" position={on(PLACE.street, -1.35, 0, 0.7)}>
              <Player who={6} rotationY={0.65} animation="idle" lookAt={on(PLACE.street, -1.2 + cross * 2.4, 0.7, -0.3)} face="uneasy" time={t} />
            </group>
            <group key="w2" position={on(PLACE.street, 1.35, 0, 0.7)}>
              <Player who={9} rotationY={-0.65} animation="idle" lookAt={on(PLACE.street, -1.2 + cross * 2.4, 0.7, -0.3)} face="frown" time={t} />
            </group>
            <group key="cross-slime" position={on(PLACE.street, -1.1 + cross * 2.2, 0, -0.3)}>
              <SlimeCube size={1.35} rotationY={Math.PI / 2} hopHeight={0.5} hopSpeed={3.8} time={t} mood="happy" />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.sam",
      ...cam.sweep({ on: on(PLACE.forge, -0.4, 1.05, 2.2), dist: 8.8, distTo: 7.6, fromYaw: -24, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("sam")],
      note: "Meet Sam walking forward naturally past Blacksmith Holt's stonebrick forge yard on his daily walk!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, -1.2, 0, 1.4), on(PLACE.forge, 0.3, 0, 2.7), t, 0, 1.8);
        return (
          <>
            <group key="sam" position={w.position}>
              <Sam rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="smile" time={t} />
            </group>
            <BlacksmithHolt position={on(PLACE.forge, 1.1, 0, -1.8)} rotationY={-0.3} animation="idle" face="frown" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.tiny",
      ...cam.sweep({ on: on(PLACE.forge, -1.8, 0.75, -1.2), dist: 8.8, distTo: 7.4, fromYaw: -20, toYaw: 14, pitch: 12, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subProp("tiny-slime", [0, 0.26, 0], [0.55, 0.55, 0.55]), subActor("sam")],
      note: "Close warm reveal: one adorable shoebox-sized tiny green slime bounces cheerfully beside Holt's wooden picket fence as Sam walks up!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.forge, -0.9, 0, -1.1), on(PLACE.forge, -1.35, 0, -0.5), t, 0, 1.35);
        return (
          <>
            <group key="tiny-slime" position={on(PLACE.forge, -2.3, Math.abs(Math.sin(t * 5.2)) * 0.28, -1.7)}>
              <SlimeCube size={0.52} rotationY={0.6} hopHeight={0.14} hopSpeed={5.2} time={t} mood="happy" />
            </group>
            <group key="sam" position={ws.position}>
              <Sam rotationY={ws.moving ? ws.rotationY : -0.35} animation={ws.moving ? "walk" : "crouch"} animDistance={ws.animDistance} face="wow" lookAt={on(PLACE.forge, -2.3, 0.3, -1.7)} time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.holt",
      ...cam.front({ actor: on(PLACE.forge, 0.1, 0, -1.2), facing: 0, dist: 6.2, to: 5.0, side: -42, pitch: 8, fov: 46 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("holt")],
      note: "Grumpy Blacksmith Holt steps forward in front of his glowing forge furnace glaring sternly toward anyone approaching his fence.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forge, 0.55, 0, -1.8), on(PLACE.forge, 0.0, 0, -1.0), t, 0, 1.3);
        return (
          <group key="holt" position={w.position}>
            <BlacksmithHolt rotationY={0.15} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="angry" time={t} />
          </group>
        );
      },
    },
    {
      cue: "2.sword",
      ...cam.sweep({ on: on(PLACE.forge, -0.5, 1.25, -2.6), dist: 8.2, distTo: 7.0, fromYaw: -22, toYaw: 16, pitch: 8, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      hud: { banner: { text: "GREEN SLIME SCUFFS?!", color: "#6ee841" } },
      subjects: [subProp("wall-sword", [0, 0.3, 0], [0.55, 1.15, 0.3]), subActor("sam")],
      note: "Key mystery clue: Holt's oak wooden sword mounted on the stonebrick smithy wall covered in bright glowing green slime scuffs as Sam steps up noticing!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.forge, -0.75, 0, -2.4), on(PLACE.forge, -0.45, 0, -1.5), t, 0, 1.3);
        return (
          <>
            <group key="wall-sword" position={on(PLACE.forge, -0.35, 1.75 + Math.sin(t * 4) * 0.04, -4.22)} rotation={[0, 0, 0.25]}>
              <WoodenSword scale={1.55} scuffed />
            </group>
            <group key="sam" position={ws.position}>
              <Sam rotationY={ws.moving ? ws.rotationY : 0.4} animation={ws.moving ? "walk" : "point"} animDistance={ws.animDistance} lookAt={on(PLACE.forge, -0.35, 1.8, -4.2)} face="wow" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.warn",
      ...cam.sweep({ on: on(PLACE.forge, 0, 1.1, 1.3), dist: 9.6, distTo: 8.2, fromYaw: 42, toYaw: 16, pitch: 9, fov: 48 }),
      zone: "forge",
      look: "overworld-day",
      subjects: [subActor("kai"), subActor("sam")],
      note: "Sam's friend Kai sprints over grabbing his arm and pointing frantically away from Holt's fence!",
      stage: (t) => {
        const wk = moveBetween(on(PLACE.forge, 1.05, 0, 1.8), on(PLACE.forge, 0.55, 0, 1.2), t, 0, 1.1);
        return (
          <>
            <group key="sam" position={on(PLACE.forge, -0.75, 0, 1.2)}>
              <Sam rotationY={0.6} animation="idle" lookAt={wk.position} face="wow" time={t} />
            </group>
            <group key="kai" position={wk.position}>
              <Player who={2} rotationY={wk.moving ? wk.rotationY : -0.75} animation={wk.moving ? "run" : "point"} animDistance={wk.animDistance} face="fear" time={t} />
            </group>
            <Bubble text="BACK OFF SAM!" dark position={on(PLACE.forge, 0.55, 2.4, 1.2)} scale={0.42 * pop(t, wordAt("2.warn", "back"))} />
          </>
        );
      },
    },
  ],
});
