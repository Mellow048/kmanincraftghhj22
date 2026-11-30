import type React from "react";
import {
  Block,
  DiamondAxe,
  DiamondChest,
  DiamondHelmet,
  EmeraldGem,
  Fox,
  NameTag3D,
  PLACE,
  Puffs,
  ServerPlayer,
  SheepPet,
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
 * Film 2 Scene 1 (15 shots): SMP Trading Hook + Pet Meadow + Bully Rico's Raid + Owen Leaves.
 * Cues: 1.hook .. 2.quit
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Name Tag Noob",
  shots: [
    {
      cue: "1.hook",
      ...cam.sweep({ on: on(PLACE.market, -0.3, 1.15, 2.2), dist: 8.2, distTo: 7.0, fromYaw: -16, toYaw: 14, pitch: 10, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { clock: "SMP TRADING STREET" },
      subjects: [subActor("owen"), subProp("hero-tag", [0, 0.2, 0], [0.5, 0.4, 0.2])],
      note: "Sunlit VillageStreet hook: Owen jogs forward down the trading boulevard clutching a glowing emerald & big 3D Name Tag!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, -0.7, 0, 0.6), on(PLACE.market, -0.2, 0, 3.4), t, 0, 1.85);
        return (
          <>
            <group key="owen" position={w.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance} face="smile" time={t}>
                <EmeraldGem position={[0, 0.02, 0.08]} scale={0.75} spin={t * 2} />
              </ServerPlayer>
            </group>
            <group key="hero-tag" position={on(PLACE.market, 0.95, 1.35 + Math.sin(t * 4) * 0.09, 2.5)}>
              <NameTag3D rotation={[0.1, Math.sin(t * 2.2) * 0.35, 0.12]} scale={1.45} glow={0.35} />
            </group>
            <ServerPlayer role="friendA" position={on(PLACE.market, -2.2, 0, -1.2)} rotationY={0.6} animation="talk" face="grin" time={t} />
            <ServerPlayer role="friendB" position={on(PLACE.market, 2.2, 0, -0.6)} rotationY={-0.7} animation="idle" face="smile" time={t} />
          </>
        );
      },
    },
    {
      cue: "1.armor",
      ...cam.sweep({ on: on(PLACE.market, 0, 1.15, 3.4), dist: 9.8, distTo: 8.6, fromYaw: 22, toYaw: -16, pitch: 10, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      subjects: [subActor("flex"), subActor("owen")],
      note: "Contrast beat: friends strut forward flexing shiny cyan Diamond Armor while humble Owen walks by in plain leather hoodie!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.market, -1.05, 0, 2.0), on(PLACE.market, -0.85, 0, 4.2), t, 0, 1.75);
        const wo = moveBetween(on(PLACE.market, 0.95, 0, 2.2), on(PLACE.market, 0.85, 0, 4.4), t, 0.1, 1.8);
        return (
          <>
            <group key="flex" position={wf.position}>
              <ServerPlayer role="friendA" nameTag="Jake" rotationY={wf.rotationY} animation={wf.moving ? "walk" : "wave"} animDistance={wf.animDistance} face="grin" head={<DiamondHelmet />} torso={<DiamondChest />} time={t} />
            </group>
            <group key="owen" position={wo.position}>
              <ServerPlayer role="hero" nameTag="Owen" shirtColor="#8b5a34" rotationY={wo.rotationY} animation={wo.moving ? "walk" : "idle"} animDistance={wo.animDistance} face="smile" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.stall",
      ...cam.sweep({ on: on(PLACE.market, -1.2, 1.15, -3.4), dist: 8.8, distTo: 7.4, fromYaw: 34, toYaw: 12, pitch: 10, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "DIAMONDS → NAME TAGS", color: "#52e6ff" } },
      subjects: [subActor("owen"), subProp("trade-tag", [0, 0.2, 0], [0.5, 0.4, 0.2])],
      note: "Diagonal trading cut: Owen rushes up beside the Name Tag Shop Stall swapping glowing gems for another stack of 3D Name Tags!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, -0.25, 0, -4.6), on(PLACE.market, -0.75, 0, -3.1), t, 0, 1.35);
        const swap = ease(ramp(t, wordAt("1.stall", "trading") - 0.1, wordAt("1.stall", "tags") + 0.15));
        return (
          <>
            <group key="owen" position={w.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={w.moving ? w.rotationY : -0.45} animation={w.moving ? "run" : "reach"} animDistance={w.animDistance} face="grin" time={t} />
            </group>
            <group key="trade-tag" position={on(PLACE.market, -1.95 + swap * 0.9, 1.35 + Math.sin(swap * Math.PI) * 0.35, -3.6 + swap * 0.35)}>
              <NameTag3D rotation={[0.1, t * 2.5, 0.1]} scale={1.2} glow={0.35} />
            </group>
            <EmeraldGem position={on(PLACE.market, -1.3 - swap * 0.75, 1.15, -3.4 - swap * 0.45)} scale={0.95} spin={t * 4} />
          </>
        );
      },
    },
    {
      cue: "1.name",
      ...cam.sweep({ on: on(PLACE.market, 0, 1.0, 2.2), dist: 10.6, distTo: 9.2, fromYaw: -22, toYaw: 16, pitch: 12, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      subjects: [subActor("owen"), subProp("st-wolf", [0, 0.45, 0], [0.7, 0.8, 0.9]), subProp("st-sheep", [0, 0.5, 0], [0.8, 0.9, 1.0])],
      note: "Wholesome SMP street beat: Owen bends happily naming an articulated wagging Wolf, fluffy Sheep, and orange Fox!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, -0.5, 0, 1.3), on(PLACE.market, 0, 0, 2.2), t, 0, 1.25);
        const wf = moveBetween(on(PLACE.market, 0.45, 0, 2.9), on(PLACE.market, 0.65, 0, 3.8), t, 0, 1.5);
        const walk = ease(ramp(t, 0, 1.9)) * 1.4;
        return (
          <>
            <group key="owen" position={w.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={w.moving ? w.rotationY : 0.25} animation={w.moving ? "walk" : "crouch"} animDistance={w.animDistance} face="grin" time={t}>
                <NameTag3D position={[0, 0, 0.12]} scale={0.7} />
              </ServerPlayer>
            </group>
            <group key="st-wolf" position={on(PLACE.market, -1.2, 0, 2.6)}>
              <WolfPet rotationY={0.55} walkDist={walk} collar="#ffd84a" nameTag="Buddy" time={t} />
            </group>
            <group key="st-sheep" position={on(PLACE.market, 1.2, 0, 2.5)}>
              <SheepPet rotationY={-0.55} walkDist={walk * 0.7} nameTag="Cloud" time={t} />
            </group>
            <Fox who={0} scale={0.62} position={wf.position} rotationY={wf.rotationY} animation={wf.moving ? "walk" : "sit"} animDistance={wf.animDistance} time={t} />
          </>
        );
      },
    },
    {
      cue: "1.chat",
      ...cam.sweep({ on: on(PLACE.market, 0, 1.15, 4.4), dist: 9.8, distTo: 8.6, fromYaw: -18, toYaw: 18, pitch: 10, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      hud: {
        chat: [
          { sender: "Rico", text: "bro bought 40 name tags LOL", color: "#ff7266" },
          { sender: "Jake", text: "no diamond armor?? HAHA", color: "#ffd85a" },
        ],
      },
      subjects: [subActor("p1"), subActor("p2")],
      note: "Server chat lights up with mockery as armored SMP players laugh and point across the boulevard!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.market, -1.1, 0, 3.6), on(PLACE.market, -0.75, 0, 4.4), t, 0, 1.3);
        const w2 = moveBetween(on(PLACE.market, 1.1, 0, 3.6), on(PLACE.market, 0.75, 0, 4.4), t, 0, 1.3);
        return (
          <>
            <group key="p1" position={w1.position}>
              <ServerPlayer role="bully" nameTag="Rico" rotationY={w1.moving ? w1.rotationY : 0.35} animation={w1.moving ? "walk" : "point"} animDistance={w1.animDistance} face="laugh" head={<DiamondHelmet />} torso={<DiamondChest />} time={t} />
            </group>
            <group key="p2" position={w2.position}>
              <ServerPlayer role="friendB" nameTag="Zed" rotationY={w2.moving ? w2.rotationY : -0.35} animation={w2.moving ? "walk" : "jump"} animDistance={w2.animDistance} face="laugh" time={t} phase={0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.loop",
      ...cam.front({ actor: on(PLACE.market, 0, 0, 3.0), facing: 0, dist: 6.4, to: 5.2, side: 18, pitch: 8, fov: 46 }),
      zone: "market",
      look: "overworld-golden",
      subjects: [subActor("owen")],
      note: "Quiet emotional hook turn: Owen walks steadily forward ignoring the jeers, holding one cherished Name Tag close to his chest.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, 0, 0, 1.8), on(PLACE.market, 0, 0, 3.4), t, 0, 1.7);
        return (
          <group key="owen" position={w.position}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="sad" time={t}>
              <NameTag3D position={[0, 0, 0.14]} scale={0.78} glow={0.3} />
            </ServerPlayer>
          </group>
        );
      },
    },
    {
      cue: "2.meadow",
      ...cam.sweep({ on: on(PLACE.meadow, -1.0, 1.35, 0.4), dist: 12.2, distTo: 10.4, fromYaw: -22, toYaw: 16, pitch: 14, fov: 50 }),
      zone: "meadow",
      look: "overworld-day",
      hud: { clock: "OWEN'S CHERRY MEADOW" },
      subjects: [subActor("owen"), subProp("m-wolf", [0, 0.45, 0], [0.7, 0.8, 0.9])],
      note: "Gorgeous establishing reveal of Owen's sunlit Cherry Blossom Cabin & fenced pet meadow with falling pink petals and lilypad pond!",
      stage: (t) => {
        const wo = moveBetween(on(PLACE.meadow, -0.8, 0, -1.2), on(PLACE.meadow, -0.8, 0, 1.0), t, 0, 1.8);
        const ww = moveBetween(on(PLACE.meadow, 0.4, 0, -1.4), on(PLACE.meadow, 0.3, 0, 0.8), t, 0.1, 1.85);
        return (
          <>
            <group key="owen" position={wo.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={wo.rotationY} animation={wo.moving ? "walk" : "wave"} animDistance={wo.animDistance} face="grin" time={t} />
            </group>
            <group key="m-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance} collar="#ffd84a" nameTag="Grandpa" time={t} />
            </group>
            <SheepPet position={on(PLACE.meadow, -2.4, 0, -0.6)} rotationY={0.7} nameTag="Cloud" time={t} />
            <Fox who={0} scale={0.6} position={on(PLACE.meadow, -2.2, 0, 1.8)} rotationY={0.8} animation="sit" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.pets",
      ...cam.sweep({ on: on(PLACE.meadow, 0, 0.72, 0.6), dist: 5.8, distTo: 4.8, fromYaw: 28, toYaw: -10, pitch: 12, fov: 46 }),
      zone: "meadow",
      look: "overworld-day",
      hud: { banner: { text: "WOLF NAMED: GRANDPA", color: "#ffd84a" } },
      subjects: [subProp("grandpa-wolf", [0, 0.48, 0], [0.75, 0.85, 0.95])],
      note: "Heartwarming hero close-up: the bright yellow-collared wolf 'Grandpa' trots cheerfully forward wagging his fluffy tail!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.meadow, -0.2, 0, -0.4), on(PLACE.meadow, 0.15, 0, 1.1), t, 0, 1.6);
        return (
          <group key="grandpa-wolf" position={ww.position}>
            <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance} sit={!ww.moving} collar="#ffd84a" nameTag="Grandpa" scale={1.15} time={t} />
          </group>
        );
      },
    },
    {
      cue: "2.more",
      ...cam.sweep({ on: on(PLACE.meadow, -1.2, 0.72, 0.6), dist: 8.4, distTo: 7.2, fromYaw: -26, toYaw: 14, pitch: 12, fov: 48 }),
      zone: "meadow",
      look: "overworld-day",
      subjects: [subProp("m-sheep", [0, 0.55, 0], [0.8, 0.95, 1.0]), subProp("m-fox", [0, 0.45, 0], [0.7, 0.8, 0.8])],
      note: "Cozy meadow duo: fluffy white Sheep grazes right beside an adorable orange curled Fox wagging its white-tipped brush tail!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.meadow, -2.0, 0, 0.2), on(PLACE.meadow, -1.5, 0, 1.0), t, 0, 1.6);
        const wf = moveBetween(on(PLACE.meadow, -0.2, 0, 0.8), on(PLACE.meadow, -0.45, 0, 1.2), t, 0.1, 1.5);
        return (
          <>
            <group key="m-sheep" position={ws.position}>
              <SheepPet rotationY={ws.rotationY} walkDist={ws.animDistance} nameTag="Cloud" time={t} />
            </group>
            <group key="m-fox" position={wf.position}>
              <Fox who={0} scale={0.62} rotationY={wf.moving ? wf.rotationY : -0.3} animation={wf.moving ? "walk" : "sit"} animDistance={wf.animDistance} time={t} />
            </group>
            <WolfPet position={on(PLACE.meadow, 0.9, 0, -0.3)} rotationY={-0.6} sit collar="#ffd84a" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.bully",
      ...cam.sweep({ on: on(PLACE.meadow, -0.8, 1.15, 5.2), dist: 8.8, distTo: 7.6, fromYaw: 38, toYaw: 12, pitch: 9, fov: 48 }),
      zone: "meadow",
      look: "overworld-sunset",
      subjects: [subActor("rico")],
      note: "Ominous sunset tension: diamond-armored bully Rico stalks forward outside Owen's cherry meadow fence gripping a cyan Diamond Axe!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, -1.6, 0, 4.4), on(PLACE.meadow, -0.4, 0, 5.6), t, 0, 1.7);
        return (
          <group key="rico" position={w.position}>
            <ServerPlayer role="bully" nameTag="Rico" rotationY={w.rotationY} animation={w.moving ? "creep" : "idle"} animDistance={w.animDistance} face="angry" head={<DiamondHelmet />} torso={<DiamondChest />} time={t}>
              <DiamondAxe position={[0, -0.05, 0.1]} rotation={[0.5, 0, 0]} />
            </ServerPlayer>
          </group>
        );
      },
    },
    {
      cue: "2.laugh",
      ...cam.front({ actor: on(PLACE.meadow, -0.6, 0, 5.2), facing: 0, dist: 5.8, to: 4.6, side: -22, pitch: 8, fov: 46 }),
      zone: "meadow",
      look: "overworld-sunset",
      hud: { chat: [{ sender: "Rico", text: "LOL nametag noob!!", color: "#ff6659" }] },
      subjects: [subActor("rico")],
      note: "Rico steps up smirking cruelly, mocking Owen right outside the wooden fence gate.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, -0.8, 0, 4.6), on(PLACE.meadow, -0.5, 0, 5.4), t, 0, 1.3);
        return (
          <group key="rico" position={w.position}>
            <ServerPlayer role="bully" nameTag="Rico" rotationY={0.18} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="laugh" head={<DiamondHelmet />} torso={<DiamondChest />} time={t}>
              <DiamondAxe position={[0, -0.05, 0.1]} rotation={[0.4, 0, 0]} />
            </ServerPlayer>
          </group>
        );
      },
    },
    {
      cue: "2.chop",
      ...cam.sweep({ on: on(PLACE.meadow, -0.8, 1.1, 3.8), dist: 8.6, distTo: 7.4, fromYaw: -28, toYaw: 14, pitch: 11, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      hud: { banner: { text: "FENCE GATE SMASHED!", color: "#ff4b3e" } },
      subjects: [subActor("rico"), subProp("gate", [0, 0.55, 0], [1.6, 1.1, 0.3])],
      note: "Dark night griefing beat: Rico swings his gleaming cyan Diamond Axe smashing Owen's wooden meadow gate into flying wood splinters!",
      stage: (t) => {
        const hit = ease(ramp(t, wordAt("2.chop", "chopped") - 0.12, wordAt("2.chop", "gate") + 0.15));
        const wr = moveBetween(on(PLACE.meadow, -1.2, 0, 4.7), on(PLACE.meadow, -0.8, 0, 4.3), t, 0, 1.0);
        return (
          <>
            <group key="rico" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rico" rotationY={0.25} animation={wr.moving ? "walk" : "reach"} animDistance={wr.animDistance} face="angry" head={<DiamondHelmet />} torso={<DiamondChest />} time={t}>
                <DiamondAxe position={[0, -0.05, 0.1]} rotation={[0.3 + Math.sin(t * 14) * 1.1, 0, 0]} scale={1.15} />
              </ServerPlayer>
            </group>
            <group key="gate" position={on(PLACE.meadow, -0.8, 0.55 + hit * 0.25, 3.55 - hit * 0.35)} rotation={[hit * 1.1, hit * 0.4, hit * 0.6]}>
              <Block position={[0, 0, 0]} size={[1.55, 0.92, 0.14]} color="#8f6338" />
            </group>
            {hit > 0.3 ? <Puffs position={on(PLACE.meadow, -0.8, 0.7, 3.55)} color="#b8844c" count={10} size={0.2} /> : null}
          </>
        );
      },
    },
    {
      cue: "2.chase",
      ...cam.sweep({ on: on(PLACE.forest, 0, 1.0, 1.0), dist: 12.6, distTo: 11.2, fromYaw: -14, toYaw: 12, pitch: 11, fov: 50 }),
      zone: "forest",
      look: "forest-night",
      subjects: [subActor("rico"), subProp("flee-wolf", [0, 0.45, 0], [0.7, 0.8, 0.9]), subProp("flee-sheep", [0, 0.5, 0], [0.8, 0.9, 1.0])],
      note: "Frantic moonlit chase into the dark Spruce Pines: Grandpa the wolf, Cloud the sheep, and the orange fox sprint forward terrified as Rico waves his axe behind them!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.forest, 0, 0, -2.5), on(PLACE.forest, 0, 0, -0.2), t, 0, 1.8);
        const ww = moveBetween(on(PLACE.forest, -0.8, 0, 0.6), on(PLACE.forest, -1.0, 0, 3.4), t, 0, 1.85);
        const ws = moveBetween(on(PLACE.forest, 0.85, 0, 0.4), on(PLACE.forest, 1.0, 0, 3.2), t, 0, 1.85);
        const wf = moveBetween(on(PLACE.forest, 0.1, 0, 1.1), on(PLACE.forest, 0.15, 0, 3.9), t, 0, 1.85);
        return (
          <>
            <group key="rico" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rico" rotationY={wr.rotationY} animation={wr.moving ? "run" : "idle"} animDistance={wr.animDistance} face="laugh" head={<DiamondHelmet />} torso={<DiamondChest />} time={t}>
                <DiamondAxe position={[0, 0, 0.1]} rotation={[-0.6 + Math.sin(t * 14) * 0.5, 0, 0]} />
              </ServerPlayer>
            </group>
            <group key="flee-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance * 1.4} collar="#ffd84a" nameTag="Grandpa" time={t} />
            </group>
            <group key="flee-sheep" position={ws.position}>
              <SheepPet rotationY={ws.rotationY} walkDist={ws.animDistance * 1.3} time={t} />
            </group>
            <Fox who={0} scale={0.6} position={wf.position} rotationY={wf.rotationY} animation={wf.moving ? "run" : "idle"} animDistance={wf.animDistance} ears={0.9} puff={0.8} time={t} />
          </>
        );
      },
    },
    {
      cue: "2.msg",
      ...cam.sweep({ on: on(PLACE.meadow, -0.8, 1.1, 1.4), dist: 7.4, distTo: 6.2, fromYaw: 24, toYaw: -14, pitch: 9, fov: 46 }),
      zone: "meadow",
      look: "overworld-night",
      hud: { chat: [{ sender: "Owen", text: "typing...", color: "#b8d4f0" }] },
      subjects: [subActor("owen")],
      note: "Heartbreaking quiet night beat: Owen walks slowly into his empty, ruined meadow with tears shimmering down his cheeks.",
      stage: (t) => {
        const w = moveBetween(on(PLACE.meadow, -0.8, 0, 0.2), on(PLACE.meadow, -0.8, 0, 1.7), t, 0, 1.5);
        return (
          <group key="owen" position={w.position}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "walk" : "crouch"} animDistance={w.animDistance} face="sad" tears={0.85} time={t} />
          </group>
        );
      },
    },
    {
      cue: "2.quit",
      ...cam.sweep({ on: on(PLACE.meadow, -0.8, 1.15, 1.4), dist: 8.6, distTo: 9.8, fromYaw: -22, toYaw: 10, pitch: 11, fov: 48 }),
      zone: "meadow",
      look: "overworld-night",
      hud: {
        chat: [
          { sender: "Owen", text: "Please do not let them despawn.", color: "#ffffff" },
          { text: "Owen left the game", color: "#ffeb5c" },
        ],
      },
      subjects: [subProp("quit-puff", [0, 0.9, 0], [1.1, 1.5, 1.1])],
      note: "Owen disconnects in a soft white cloud of pixel smoke leaving the cherry meadow empty under the moonlight.",
      stage: (t) => {
        const gone = t >= wordAt("2.quit", "left");
        return (
          <group key="quit-puff" position={on(PLACE.meadow, -0.8, gone ? 0.1 * Math.sin(t * 6) : 0, 1.4)}>
            {!gone ? (
              <ServerPlayer role="hero" nameTag="Owen" rotationY={0.1} animation="idle" face="sad" tears={0.95} time={t} />
            ) : (
              <Puffs position={[0, 0.9, 0]} color="#dce8f5" count={12} size={0.24} />
            )}
          </group>
        );
      },
    },
  ],
});
