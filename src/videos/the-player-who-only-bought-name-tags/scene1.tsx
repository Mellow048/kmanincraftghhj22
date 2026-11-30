import type React from "react";
import {
  FenceGateProp,
  FoxPet,
  Glow,
  IronAxeProp,
  NameTagProp,
  Owen,
  PLACE,
  Puffs,
  Rico,
  ServerPlayer,
  SheepPet,
  Villager,
  WolfPet,
  cam,
  ease,
  moveBetween,
  on,
  pop,
  ramp,
  storyScene,
  subPet,
  subPlayer,
  subProp,
  timing,
  wordAt,
} from "./kit";

/**
 * Scene 1 (15 shots): Spawn Market Hook + Cherry Meadow Pets + Rico's Grief & Owen Logging Off.
 * Cues: 1.hook .. 2.quit
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Name Tag Player",
  shots: [
    {
      cue: "1.hook",
      ...cam.sweep({ on: on(PLACE.spawn, 0, 1.15, -1.6), dist: 9.2, distTo: 7.8, fromYaw: -26, toYaw: 18, pitch: 10, fov: 48 }),
      zone: "spawn",
      look: "overworld-day",
      hud: { clock: "SMP SPAWN · DAY 1" },
      subjects: [subPlayer("owen"), subProp("tag-float", [0, 0, 0], [0.6, 0.4, 0.2])],
      note: "Bright daylight SMP hook: Owen in humble leather races up to the emerald stall holding a gleaming Minecraft Name Tag!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, -1.0, 0, 0.2), on(PLACE.spawn, 0.0, 0, -2.0), t, 0, 1.5);
        return (
          <>
            <group key="owen" position={w.position} rotation={[0, Math.PI, 0]}>
              <Owen nameTag="Owen" animation={w.moving ? "run" : "reach"} animDistance={w.animDistance} face="smile" time={t} />
            </group>
            <group key="tag-float" position={on(PLACE.spawn, 0, 2.35 + Math.sin(t * 5) * 0.14, -2.2)} rotation={[0, t * 2.2, 0]}>
              <NameTagProp scale={1.45} />
            </group>
            <Villager position={on(PLACE.spawn, 0, 0, -4.5)} rotationY={0} />
          </>
        );
      },
    },
    {
      cue: "1.armor",
      ...cam.sweep({ on: on(PLACE.spawn, 0, 1.1, 1.6), dist: 10.6, distTo: 9.4, fromYaw: 34, toYaw: 10, pitch: 10, fov: 48 }),
      zone: "spawn",
      look: "overworld-day",
      hud: { banner: { text: "DIAMOND vs LEATHER", color: "#52d6ff" } },
      subjects: [subPlayer("owen"), subPlayer("f1"), subPlayer("f2")],
      note: "Two sparkling cyan-armored friends flex beside Owen in plain brown leather holding a fresh stack of name tags.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, -0.3, 0, 2.1), on(PLACE.spawn, 0.2, 0, 1.8), t, 0.1, 1.4);
        return (
          <>
            <group key="f1" position={on(PLACE.spawn, -1.3, 0, 1.1)} rotation={[0, 0.35, 0]}>
              <ServerPlayer role="friendA" shirtColor="#45d9e8" animation="wave" face="grin" time={t} />
            </group>
            <group key="owen" position={w.position} rotation={[0, 0, 0]}>
              <Owen nameTag="Owen" animation={w.moving ? "walk" : "hold"} animDistance={w.animDistance} face="smile" time={t} />
              <NameTagProp position={[0.42, 0.95, 0.35]} scale={1.1} />
            </group>
            <group key="f2" position={on(PLACE.spawn, 1.3, 0, 1.1)} rotation={[0, -0.35, 0]}>
              <ServerPlayer role="friendB" shirtColor="#45d9e8" animation="jump" face="laugh" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.stall",
      ...cam.sweep({ on: on(PLACE.spawn, 0.2, 1.15, -2.2), dist: 9.8, distTo: 8.6, fromYaw: -22, toYaw: 14, pitch: 10, fov: 48 }),
      zone: "spawn",
      look: "overworld-day",
      subjects: [subPlayer("owen"), subProp("tag-pop", [0, 0, 0], [0.95, 0.75, 0.35])],
      note: "Owen dashes to the market stall trading shiny diamonds for yet another armful of paper name tags.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, 0.85, 0, -1.2), on(PLACE.spawn, 0.1, 0, -2.6), t, 0, 1.2);
        const s = 0.65 + 0.35 * pop(t, wordAt("1.stall", "tags"));
        return (
          <>
            <group key="owen" position={w.position} rotation={[0, w.rotationY, 0]}>
              <Owen animation={w.moving ? "run" : "reach"} animDistance={w.animDistance} face="grin" time={t} />
            </group>
            <group key="tag-pop" position={on(PLACE.spawn, -0.4, 2.15 + Math.sin(t * 6) * 0.12, -2.7)} scale={s}>
              <NameTagProp scale={1.45} />
            </group>
            <Villager position={on(PLACE.spawn, 0, 0, -4.5)} rotationY={0} />
          </>
        );
      },
    },
    {
      cue: "1.name",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.85, 0), dist: 10.6, distTo: 9.2, fromYaw: -22, toYaw: 20, pitch: 14, fov: 48 }),
      zone: "meadow",
      look: "overworld-day",
      subjects: [subPlayer("owen"), subPet("sheep"), subPet("wolf"), subPet("fox")],
      note: "Owen leans happily naming a fluffy sheep, a yellow-collared wolf, and an orange fox with crisp floating tags!",
      stage: (t) => (
        <>
          <group key="owen" position={on(PLACE.meadow, 0, 0, -1.2)} rotation={[0, Math.sin(t * 2.5) * 0.25, 0]}>
            <Owen animation="wave" face="grin" time={t} />
          </group>
          <group key="sheep" position={on(PLACE.meadow, -1.35, Math.abs(Math.sin(t * 4)) * 0.12, 0.5)}>
            <SheepPet rotationY={0.4} nameTag="Cloud" time={t} />
          </group>
          <group key="wolf" position={on(PLACE.meadow, 0, Math.abs(Math.sin(t * 5 + 1)) * 0.15, 0.9)}>
            <WolfPet rotationY={0} nameTag="Grandpa" time={t} />
          </group>
          <group key="fox" position={on(PLACE.meadow, 1.35, 0, 0.5)}>
            <FoxPet rotationY={-0.4} nameTag="Rusty" time={t} />
          </group>
        </>
      ),
    },
    {
      cue: "1.chat",
      ...cam.sweep({ on: on(PLACE.spawn, 0, 1.1, 1.2), dist: 10.4, distTo: 9.0, fromYaw: 46, toYaw: 18, pitch: 10, fov: 48 }),
      zone: "spawn",
      look: "overworld-day",
      hud: {
        chat: [
          { sender: "Rico", text: "buying name tags AGAIN lol", color: "#ff5c5c" },
          { sender: "Zed", text: "zero diamond armor 💀", color: "#ffdd57" },
        ],
      },
      subjects: [subPlayer("owen"), subPlayer("l1"), subPlayer("l2")],
      note: "Players point and burst out laughing in spawn while red chat taunts flood the lower corner; Owen lowers his head.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.spawn, 0, 0, 1.0), on(PLACE.spawn, 0, 0, 2.0), t, 0.2, 1.6);
        return (
          <>
            <group key="owen" position={w.position} rotation={[0, 0, 0]}>
              <Owen animation={w.moving ? "walk" : "cower"} animDistance={w.animDistance} face="uneasy" time={t} />
            </group>
            <group key="l1" position={on(PLACE.spawn, -1.3, 0, 0.5)} rotation={[0, 0.6, 0]}>
              <ServerPlayer role="friendA" animation="point" face="laugh" time={t} />
            </group>
            <group key="l2" position={on(PLACE.spawn, 1.3, 0, 0.5)} rotation={[0, -0.6, 0]}>
              <ServerPlayer role="friendC" animation="jump" face="laugh" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.loop",
      ...cam.sweep({ on: on(PLACE.spawn, 0, 1.15, 1.6), dist: 7.2, distTo: 6.0, fromYaw: -18, toYaw: 18, pitch: 8, fov: 44 }),
      zone: "spawn",
      look: "overworld-golden",
      subjects: [subPlayer("owen")],
      note: "Golden-hour close-in on Owen clutching one warm name tag close to his chest — silent mystery hook.",
      stage: (t) => (
        <>
          <group key="owen" position={on(PLACE.spawn, 0, 0, 1.6)} rotation={[0, Math.sin(t * 1.8) * 0.14, 0]}>
            <Owen nameTag="Owen" animation="hold" face="brave" time={t} />
            <NameTagProp position={[0.38, 1.05, 0.42]} scale={1.25} />
          </group>
          <Glow position={on(PLACE.spawn, 0.35, 1.15, 2.0)} size={1.1} color="#ffe085" opacity={0.32} />
        </>
      ),
    },
    {
      cue: "2.meadow",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 1.1, 0), dist: 11.4, distTo: 9.8, fromYaw: -38, toYaw: -12, pitch: 18, fov: 50 }),
      zone: "meadow",
      look: "overworld-day",
      subjects: [subPlayer("owen"), subPet("wolf")],
      note: "Peaceful aerial sweep over Owen's blooming pink cherry blossom meadow enclosed behind his wooden cabin.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, -1.2, 0, 0.6), on(PLACE.meadow, -0.2, 0, 0.0), t, 0, 1.7);
        return (
          <>
            <group key="owen" position={w.position} rotation={[0, w.rotationY, 0]}>
              <Owen animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="smile" time={t} />
            </group>
            <group key="wolf" position={on(PLACE.meadow, 1.05, 0, -0.2)}>
              <WolfPet rotationY={-0.8} nameTag="Grandpa" time={t} />
            </group>
            <FenceGateProp position={on(PLACE.meadow, 0, 0, 3.2)} />
            <SheepPet position={on(PLACE.meadow, -2.5, 0, -1.6)} rotationY={0.6} nameTag="Cloud" time={t} />
            <FoxPet position={on(PLACE.meadow, 2.6, 0, -1.5)} rotationY={-0.7} nameTag="Rusty" sleeping time={t} />
          </>
        );
      },
    },
    {
      cue: "2.pets",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.72, 0), dist: 5.8, distTo: 4.8, fromYaw: 24, toYaw: -18, pitch: 12, fov: 44 }),
      zone: "meadow",
      look: "overworld-day",
      hud: { banner: { text: "WOLF: GRANDPA", color: "#ffe052" } },
      subjects: [subPet("wolf")],
      note: "Warm tender close-up on Owen's loyal white wolf wearing a bright yellow collar with floating 'Grandpa' name tag!",
      stage: (t) => (
        <group key="wolf" position={on(PLACE.meadow, 0, 0, 0)} rotation={[0, Math.sin(t * 2.5) * 0.16, 0]}>
          <WolfPet nameTag="Grandpa" collar="#f5d442" time={t} />
        </group>
      ),
    },
    {
      cue: "2.more",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.72, 0.2), dist: 8.8, distTo: 7.6, fromYaw: -20, toYaw: 16, pitch: 14, fov: 48 }),
      zone: "meadow",
      look: "overworld-day",
      subjects: [subPet("sheep"), subPet("fox")],
      note: "Beside Grandpa sit Owen's fluffy named sheep Cloud and curled orange sleepy fox Rusty in the sun.",
      stage: (t) => (
        <>
          <group key="sheep" position={on(PLACE.meadow, -0.85, 0, 0.2)} rotation={[0, 0.4 + Math.sin(t * 2) * 0.1, 0]}>
            <SheepPet nameTag="Cloud" time={t} />
          </group>
          <group key="fox" position={on(PLACE.meadow, 0.85, 0, 0.35)} rotation={[0, -0.5, 0]}>
            <FoxPet nameTag="Rusty" sleeping time={t} />
          </group>
          <FenceGateProp position={on(PLACE.meadow, 0, 0, 3.2)} />
        </>
      ),
    },
    {
      cue: "2.bully",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 1.05, 4.4), dist: 8.6, distTo: 7.4, fromYaw: 42, toYaw: 14, pitch: 10, fov: 46 }),
      zone: "meadow",
      look: "overworld-golden",
      subjects: [subPlayer("rico"), subPlayer("owen")],
      note: "Bully Rico sneaks outside the oak meadow fence eyeing Owen's pets with a smug smirk.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, 1.6, 0, 4.8), on(PLACE.meadow, 0.6, 0, 4.2), t, 0, 1.5);
        return (
          <>
            <group key="rico" position={w.position} rotation={[0, w.rotationY, 0]}>
              <Rico nameTag="Rico" animation={w.moving ? "creep" : "point"} animDistance={w.animDistance} face="grin" time={t} />
            </group>
            <group key="owen" position={on(PLACE.meadow, -0.9, 0, 1.4)} rotation={[0, 0.45, 0]}>
              <Owen animation="lookAround" face="uneasy" time={t} />
            </group>
            <FenceGateProp position={on(PLACE.meadow, 0, 0, 3.2)} />
          </>
        );
      },
    },
    {
      cue: "2.laugh",
      ...cam.sweep({ on: on(PLACE.meadow, 0.1, 1.15, 4.2), dist: 6.4, distTo: 5.2, fromYaw: -22, toYaw: 18, pitch: 8, fov: 44 }),
      zone: "meadow",
      look: "overworld-golden",
      hud: { chat: [{ sender: "Rico", text: "haha nametag noob!", color: "#ff5c5c" }] },
      subjects: [subPlayer("rico")],
      note: "Rico mocks Owen right at the wooden fence gate waving his shiny iron axe.",
      stage: (t) => (
        <>
          <group key="rico" position={on(PLACE.meadow, 0.1, 0, 4.2)} rotation={[0, Math.sin(t * 4) * 0.14, 0]}>
            <Rico nameTag="Rico" animation="point" face="laugh" time={t} />
            <IronAxeProp position={[0.42, 0.95, 0.35]} rotation={[0.4, 0, -0.25]} />
          </group>
          <FenceGateProp position={on(PLACE.meadow, 0, 0, 3.2)} />
        </>
      ),
    },
    {
      cue: "2.chop",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 1.0, 3.3), dist: 8.2, distTo: 7.0, fromYaw: -34, toYaw: 18, pitch: 10, fov: 46 }),
      zone: "meadow",
      look: "overworld-night",
      subjects: [subPlayer("rico"), subProp("gate", [0, 0.55, 0], [1.9, 1.1, 0.4])],
      note: "Moonlit night: Rico swings his iron axe and smashes Owen's oak fence gate straight into splinters!",
      stage: (t) => {
        const hitAt = wordAt("2.chop", "chopped");
        const broken = t >= hitAt;
        const swing = ease(ramp(t, hitAt - 0.25, hitAt + 0.15));
        return (
          <>
            <group key="rico" position={on(PLACE.meadow, -0.5, 0, 4.35)} rotation={[0, Math.PI, 0]}>
              <Rico animation="reach" face="angry" time={t} />
              <IronAxeProp position={[0.42, 1.0, 0.35]} rotation={[0.3 + swing * 1.4, 0, -0.2]} />
            </group>
            <group key="gate" position={on(PLACE.meadow, 0, 0, 3.2)}>
              <FenceGateProp broken={broken} />
            </group>
            {broken ? <Puffs position={on(PLACE.meadow, 0, 0.65, 3.2)} color="#a67c4a" count={10} size={0.24} /> : null}
          </>
        );
      },
    },
    {
      cue: "2.chase",
      ...cam.sweep({ on: on(PLACE.pines, -0.1, 0.95, -0.6), dist: 12.6, distTo: 11.0, fromYaw: 18, toYaw: -16, pitch: 14, fov: 50 }),
      zone: "pines",
      look: "overworld-night",
      subjects: [subPlayer("rico"), subPet("wolf"), subPet("fox")],
      note: "Waving his iron axe, Rico chases frightened Grandpa the wolf and little fox Rusty deep into the dark pine forest!",
      stage: (t) => {
        const r = moveBetween(on(PLACE.pines, -0.9, 0, 1.6), on(PLACE.pines, -0.4, 0, -1.0), t, 0, 1.8);
        const w = moveBetween(on(PLACE.pines, 0.2, 0, 0.1), on(PLACE.pines, 0.75, 0, -2.5), t, 0, 1.8);
        const f = moveBetween(on(PLACE.pines, -0.7, 0, -0.5), on(PLACE.pines, -1.1, 0, -2.8), t, 0, 1.8);
        return (
          <>
            <group key="rico" position={r.position} rotation={[0, r.rotationY, 0]}>
              <Rico animation={r.moving ? "run" : "reach"} animDistance={r.animDistance} face="angry" time={t} />
              <IronAxeProp position={[0.42, 1.0, 0.35]} rotation={[0.5, 0, -0.2]} />
            </group>
            <group key="wolf" position={w.position} rotation={[0, w.rotationY, 0]}>
              <WolfPet nameTag="Grandpa" running time={t} />
            </group>
            <group key="fox" position={f.position} rotation={[0, f.rotationY, 0]}>
              <FoxPet nameTag="Rusty" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.msg",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 1.0, 2.0), dist: 10.6, distTo: 9.2, fromYaw: -16, toYaw: 16, pitch: 14, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      subjects: [subPlayer("owen"), subProp("gate", [0, 0.55, 0], [1.9, 1.1, 0.4])],
      note: "Owen stands heartbroken inside his empty moonlit meadow staring at the smashed fence gate.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, -0.4, 0, 0.6), on(PLACE.meadow, 0, 0, 1.5), t, 0, 1.4);
        return (
          <>
            <group key="owen" position={w.position} rotation={[0, 0, 0]}>
              <Owen animation={w.moving ? "walk" : "cower"} animDistance={w.animDistance} face="uneasy" tears={0.9} time={t} />
            </group>
            <group key="gate" position={on(PLACE.meadow, 0, 0, 3.2)}>
              <FenceGateProp broken />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.quit",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.9, 2.4), dist: 9.2, distTo: 8.0, fromYaw: 14, toYaw: -14, pitch: 12, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      hud: {
        chat: [
          { sender: "Owen", text: "Please don't let them despawn...", color: "#ffffff" },
          { sender: "Server", text: "Owen left the game", color: "#ffd84d" },
        ],
      },
      subjects: [subProp("gate", [0, 0.55, 0], [1.9, 1.1, 0.4])],
      stillReason: "camera-reveal",
      note: "Owen types one heartbreaking plea and vanishes in a puff of grey smoke — leaving the empty meadow behind.",
      stage: (t) => {
        const leftAt = wordAt("2.quit", "left");
        const gone = t >= leftAt;
        return (
          <>
            {!gone ? (
              <group position={on(PLACE.meadow, 0, 0, 1.3)}>
                <Owen animation="cower" face="uneasy" tears={1.0} time={t} />
              </group>
            ) : (
              <Puffs position={on(PLACE.meadow, 0, 1.0, 1.3)} color="#c8d4e6" count={10} size={0.28} />
            )}
            <group key="gate" position={on(PLACE.meadow, 0, 0, 3.2)}>
              <FenceGateProp broken />
            </group>
          </>
        );
      },
    },
  ],
});
