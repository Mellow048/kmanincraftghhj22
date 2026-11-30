import type React from "react";
import {
  Block,
  FloatingHearts,
  Fox,
  IronAnvil,
  IronGolem,
  NameTagVaultChest,
  PLACE,
  Puffs,
  ServerPlayer,
  SheepPet,
  Sign,
  SubscribeSign,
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
 * Film 2 Scene 3 (13 shots): Gold Server Ping + 20-Player Pine Forest Rescue + Cherry Sanctuary Build + Overflowing Name Tag Chest + Grandpa Reunion + Rico's Anvil Apology + 3D Subscribe!
 * Cues: 5.ping .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Nobody Despawns Here",
  shots: [
    {
      cue: "5.ping",
      ...cam.sweep({ on: on(PLACE.market, 0, 1.2, 2.0), dist: 8.4, distTo: 7.0, fromYaw: -22, toYaw: 16, pitch: 9, fov: 48 }),
      zone: "market",
      look: "overworld-day",
      hud: {
        banner: { text: "SERVER ALERT: SAVE OWEN'S PETS!", color: "#ffd84d" },
      },
      subjects: [subActor("owner-ping")],
      note: "The gold-crowned Server Owner marches down the sunlit trading boulevard firing a golden server-wide rescue ping!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.market, 0, 0, 0.2), on(PLACE.market, 0, 0, 2.4), t, 0, 1.35);
        return (
          <group key="owner-ping" position={w.position}>
            <ServerPlayer role="owner" nameTag="Owner" crown badge="!" badgePopStart={0.2} rotationY={w.rotationY} animation={w.moving ? "run" : "point"} animDistance={w.animDistance} face="brave" time={t} />
          </group>
        );
      },
    },
    {
      cue: "5.rally",
      ...cam.sweep({ on: on(PLACE.market, 0, 1.2, 2.8), dist: 10.6, distTo: 9.0, fromYaw: 24, toYaw: -18, pitch: 12, fov: 50 }),
      zone: "market",
      look: "overworld-day",
      hud: { banner: { text: "20 PLAYERS LOGGED ON!", color: "#4ce87a" } },
      subjects: [subActor("r1"), subActor("r2"), subActor("r3")],
      note: "Wholesome SMP rally! Players pop in and sprint forward down the boulevard holding glowing torches to launch the rescue!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.market, -1.2, 0, 0.6), on(PLACE.market, -0.95, 0, 3.6), t, 0, 1.75);
        const w2 = moveBetween(on(PLACE.market, 0, 0, 0.2), on(PLACE.market, 0, 0, 3.2), t, 0.08, 1.8);
        const w3 = moveBetween(on(PLACE.market, 1.2, 0, 0.8), on(PLACE.market, 0.95, 0, 3.8), t, 0.12, 1.85);
        const w4 = moveBetween(on(PLACE.market, -2.0, 0, -2.8), on(PLACE.market, -1.8, 0, 0.6), t, 0, 1.85);
        const w5 = moveBetween(on(PLACE.market, 2.0, 0, -2.6), on(PLACE.market, 1.8, 0, 0.8), t, 0.05, 1.85);
        return (
          <>
            <group key="r1" position={w1.position}>
              <ServerPlayer role="friendA" nameTag="Jake" torch rotationY={w1.rotationY} animation={w1.moving ? "run" : "idle"} animDistance={w1.animDistance} face="brave" time={t} />
            </group>
            <group key="r2" position={w2.position}>
              <ServerPlayer role="owner" nameTag="Owner" crown torch rotationY={w2.rotationY} animation={w2.moving ? "run" : "idle"} animDistance={w2.animDistance} face="brave" time={t} />
            </group>
            <group key="r3" position={w3.position}>
              <ServerPlayer role="friendC" nameTag="Mia" torch rotationY={w3.rotationY} animation={w3.moving ? "run" : "idle"} animDistance={w3.animDistance} face="grin" time={t} />
            </group>
            <ServerPlayer role="friendB" position={w4.position} rotationY={w4.rotationY} animation={w4.moving ? "run" : "idle"} animDistance={w4.animDistance} torch face="brave" time={t} />
            <ServerPlayer role="friendA" position={w5.position} rotationY={w5.rotationY} animation={w5.moving ? "run" : "idle"} animDistance={w5.animDistance} torch face="grin" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.search",
      ...cam.sweep({ on: on(PLACE.forest, 0, 1.15, 0.5), dist: 11.2, distTo: 9.6, fromYaw: -24, toYaw: 18, pitch: 11, fov: 50 }),
      zone: "forest",
      look: "forest-night",
      subjects: [subActor("s1"), subActor("s2"), subActor("s3")],
      note: "Torchlit spruce forest search party: players jog forward calling out 'Grandpa!' and 'Cloud!' lighting up the dark pines!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.forest, -1.1, 0, -2.0), on(PLACE.forest, -0.85, 0, 1.6), t, 0, 1.9);
        const w2 = moveBetween(on(PLACE.forest, 0.05, 0, -2.4), on(PLACE.forest, 0.05, 0, 1.2), t, 0.05, 1.9);
        const w3 = moveBetween(on(PLACE.forest, 1.1, 0, -1.8), on(PLACE.forest, 0.85, 0, 1.8), t, 0.1, 1.95);
        return (
          <>
            <group key="s1" position={w1.position}>
              <ServerPlayer role="friendA" torch light={2.2} rotationY={w1.rotationY} animation="run" animDistance={w1.animDistance} face="wow" time={t} />
            </group>
            <group key="s2" position={w2.position}>
              <ServerPlayer role="owner" crown torch light={2.4} rotationY={w2.rotationY} animation="run" animDistance={w2.animDistance} face="brave" time={t} />
            </group>
            <group key="s3" position={w3.position}>
              <ServerPlayer role="friendC" torch light={2.2} rotationY={w3.rotationY} animation="run" animDistance={w3.animDistance} face="smile" time={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.found",
      ...cam.sweep({ on: on(PLACE.forest, 0, 0.85, 1.4), dist: 9.4, distTo: 7.8, fromYaw: 28, toYaw: -16, pitch: 12, fov: 48 }),
      zone: "forest",
      look: "lantern-night",
      hud: { banner: { text: "ZERO PETS DESPAWNED!", color: "#4ce87a" } },
      subjects: [subProp("found-wolf", [0, 0.45, 0], [0.7, 0.8, 0.9]), subProp("found-sheep", [0, 0.5, 0], [0.8, 0.9, 1.0]), subProp("found-fox", [0, 0.45, 0], [0.7, 0.8, 0.8])],
      note: "Joyful forest clearing discovery! Grandpa the wolf, Cloud the sheep, and the orange fox trot right into the warm torchlight safe and sound!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.forest, -0.95, 0, 0.4), on(PLACE.forest, -0.75, 0, 1.8), t, 0, 1.6);
        const ws = moveBetween(on(PLACE.forest, 0.95, 0, 0.5), on(PLACE.forest, 0.75, 0, 1.9), t, 0.08, 1.65);
        const wf = moveBetween(on(PLACE.forest, 0, 0, 0.8), on(PLACE.forest, 0, 0, 2.2), t, 0.12, 1.7);
        return (
          <>
            <group key="found-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance} collar="#ffd84a" nameTag="Grandpa" scale={1.1} time={t} />
            </group>
            <group key="found-sheep" position={ws.position}>
              <SheepPet rotationY={ws.rotationY} walkDist={ws.animDistance} nameTag="Cloud" time={t} />
            </group>
            <group key="found-fox" position={wf.position}>
              <Fox who={0} scale={0.62} rotationY={wf.rotationY} animation={wf.moving ? "walk" : "sit"} animDistance={wf.animDistance} time={t} />
            </group>
            <FloatingHearts position={on(PLACE.forest, 0, 1.2, 1.8)} count={8} />
          </>
        );
      },
    },
    {
      cue: "5.build",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.8, -0.8), dist: 12.6, distTo: 10.8, fromYaw: -22, toYaw: 18, pitch: 12, fov: 50 }),
      zone: "sanctuary",
      look: "overworld-day",
      hud: { banner: { text: "BUILDING CHERRY SANCTUARY", color: "#ff9ed2" } },
      subjects: [subActor("b1"), subActor("b2"), subActor("b3")],
      note: "Epic community building montage: players carry cherry logs and cheer beneath the freshly raised pink Cherry Blossom Arch!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.sanctuary, -1.6, 0, -1.2), on(PLACE.sanctuary, -1.2, 0, 1.2), t, 0, 1.8);
        const w2 = moveBetween(on(PLACE.sanctuary, 0, 0, -1.6), on(PLACE.sanctuary, 0, 0, 0.8), t, 0.08, 1.85);
        const w3 = moveBetween(on(PLACE.sanctuary, 1.6, 0, -1.2), on(PLACE.sanctuary, 1.2, 0, 1.2), t, 0.12, 1.9);
        return (
          <>
            <group key="b1" position={w1.position}>
              <ServerPlayer role="friendA" rotationY={w1.rotationY} animation={w1.moving ? "run" : "jump"} animDistance={w1.animDistance} face="grin" time={t}>
                <Block position={[0, 0.08, 0.14]} size={[0.32, 0.32, 0.32]} color="#f5a6cc" />
              </ServerPlayer>
            </group>
            <group key="b2" position={w2.position}>
              <ServerPlayer role="owner" crown rotationY={w2.rotationY} animation={w2.moving ? "walk" : "wave"} animDistance={w2.animDistance} face="laugh" time={t} />
            </group>
            <group key="b3" position={w3.position}>
              <ServerPlayer role="friendC" rotationY={w3.rotationY} animation={w3.moving ? "run" : "jump"} animDistance={w3.animDistance} face="grin" time={t}>
                <Block position={[0, 0.08, 0.14]} size={[0.32, 0.32, 0.32]} color="#4d2c35" />
              </ServerPlayer>
            </group>
          </>
        );
      },
    },
    {
      cue: "5.golem",
      ...cam.sweep({ on: on(PLACE.sanctuary, -2.3, 1.45, -1.5), dist: 8.6, distTo: 7.4, fromYaw: 24, toYaw: 6, pitch: 8, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-day",
      subjects: [subProp("hero-golem", [0, 1.35, 0], [1.4, 2.7, 1.0])],
      note: "Hero shot of a towering vine-covered Iron Golem stepping forward gently offering a bright red poppy by the sanctuary gate!",
      stage: (t) => {
        const wg = moveBetween(on(PLACE.sanctuary, -2.5, 0, -2.0), on(PLACE.sanctuary, -2.2, 0, -1.0), t, 0, 1.6);
        return (
          <group key="hero-golem" position={wg.position}>
            <IronGolem rotationY={0.35} walk={wg.animDistance} flower armR={-0.95 + Math.sin(t * 2.5) * 0.12} scale={1.0} />
          </group>
        );
      },
    },
    {
      cue: "5.chest2",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 0.95, 1.2), dist: 7.4, distTo: 6.2, fromYaw: -18, toYaw: 12, pitch: 20, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-day",
      hud: { banner: { text: "PACKED WITH FRESH NAME TAGS!", color: "#ffd84d" } },
      subjects: [subProp("vault-chest", [0, 0.55, 0], [1.95, 1.1, 1.0])],
      note: "High-craft replacement for ChestGridUI: a big wooden Double Chest hinges wide open overflowing with gleaming 3D parchment Name Tags!",
      stage: (t) => {
        const open = ease(ramp(t, 0.08, 1.0));
        return (
          <group key="vault-chest" position={on(PLACE.sanctuary, 0, open * 0.02, 1.2)}>
            <NameTagVaultChest open={open} scale={1.05} />
          </group>
        );
      },
    },
    {
      cue: "5.sign",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 3.3, -2.35), dist: 6.4, distTo: 5.2, fromYaw: 24, toYaw: -12, pitch: -4, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subProp("sanctuary-sign", [0, 0.35, 0], [1.8, 0.9, 0.3])],
      note: "Warm heroic upward push onto the freshly hung oak plaque crowning the Cherry Arch: NOBODY DESPAWNS HERE.",
      stage: (t) => (
        <group key="sanctuary-sign" position={on(PLACE.sanctuary, 0, 3.45 + Math.sin(t * 2.4) * 0.03, -2.32)}>
          <Sign position={[0, 0, 0]} title="NOBODY DESPAWNS HERE" />
        </group>
      ),
    },
    {
      cue: "6.join",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.2, 2.2), dist: 9.2, distTo: 7.8, fromYaw: -24, toYaw: 16, pitch: 10, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { chat: [{ text: "Owen joined the game", color: "#ffeb5c" }] },
      subjects: [subActor("owen-join")],
      note: "Golden sunset return: Owen walks cautiously forward expecting empty grass — then stops eyes wide in awe!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.sanctuary, 0, 0, 0.4), on(PLACE.sanctuary, 0, 0, 2.6), t, 0, 1.55);
        return (
          <group key="owen-join" position={w.position}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face={w.moving ? "uneasy" : "wow"} time={t} />
          </group>
        );
      },
    },
    {
      cue: "6.run",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 0.95, 1.5), dist: 9.4, distTo: 8.0, fromYaw: 34, toYaw: -10, pitch: 11, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owen-hug"), subProp("run-wolf", [0, 0.45, 0], [0.75, 0.85, 0.95])],
      note: "PURE PAYOFF!! Grandpa the yellow-collared wolf sprints joyfully straight across the flowers leaping up to reunite with Owen!",
      stage: (t) => {
        const ww = moveBetween(on(PLACE.sanctuary, -1.6, 0, 0.2), on(PLACE.sanctuary, -0.35, 0, 1.8), t, 0, 1.55);
        const wo = moveBetween(on(PLACE.sanctuary, 1.0, 0, 1.9), on(PLACE.sanctuary, 0.6, 0, 1.8), t, 0, 1.3);
        return (
          <>
            <group key="owen-hug" position={wo.position}>
              <ServerPlayer role="hero" nameTag="Owen" rotationY={wo.moving ? wo.rotationY : -0.75} animation={wo.moving ? "walk" : "crouch"} animDistance={wo.animDistance} face="laugh" time={t} />
            </group>
            <group key="run-wolf" position={ww.position}>
              <WolfPet rotationY={ww.rotationY} walkDist={ww.animDistance * 1.6} collar="#ffd84a" nameTag="Grandpa" scale={1.12} time={t} />
            </group>
            <SheepPet position={on(PLACE.sanctuary, -1.8, 0, -0.8)} rotationY={0.5} nameTag="Cloud" time={t} />
            <Fox who={0} scale={0.62} position={on(PLACE.sanctuary, 1.8, 0, -0.6)} rotationY={-0.6} animation="jump" time={t} />
            <FloatingHearts position={on(PLACE.sanctuary, 0.1, 1.2, 1.8)} count={10} />
          </>
        );
      },
    },
    {
      cue: "6.hearts",
      ...cam.front({ actor: on(PLACE.sanctuary, 0, 0, 1.8), facing: 0, dist: 7.0, to: 5.8, side: -18, pitch: 8, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      subjects: [subActor("owen-quiet"), subProp("heart-wolf", [0, 0.45, 0], [0.75, 0.85, 0.95])],
      note: "Emotional climax: Owen stands quietly smiling with happy tears while Grandpa sits loyally beside him and red hearts float everywhere!",
      stage: (t) => (
        <>
          <group key="owen-quiet" position={on(PLACE.sanctuary, -0.45, Math.sin(t * 2.2) * 0.015, 1.8)}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.18} animation="idle" face="smile" tears={0.45} time={t} />
          </group>
          <group key="heart-wolf" position={on(PLACE.sanctuary, 0.55, Math.abs(Math.sin(t * 4.5)) * 0.08, 1.9)}>
            <WolfPet rotationY={-0.25} sit collar="#ffd84a" nameTag="Grandpa" scale={1.1} time={t} />
          </group>
          <FloatingHearts position={on(PLACE.sanctuary, 0, 1.35, 1.85)} count={16} spread={2.4} />
        </>
      ),
    },
    {
      cue: "6.sorry",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.05, 1.4), dist: 9.0, distTo: 7.6, fromYaw: 40, toYaw: 14, pitch: 11, fov: 48 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { chat: [{ sender: "Rico", text: "sorry Owen. kept it safe.", color: "#a8f0c0" }] },
      subjects: [subActor("rico-sorry"), subProp("apology-anvil", [0, 0.45, 0], [0.95, 0.95, 0.85])],
      note: "Redemption beat: humbled Rico walks forward without armor, dropping a gleaming Iron Anvil onto the grass with dust puffs!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.sanctuary, -1.25, 0, 0.8), on(PLACE.sanctuary, -0.8, 0, 1.5), t, 0, 1.2);
        const drop = ease(ramp(t, wordAt("6.sorry", "dropped") - 0.1, wordAt("6.sorry", "anvil") + 0.15));
        return (
          <>
            <group key="rico-sorry" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rico" rotationY={wr.moving ? wr.rotationY : 0.45} animation={wr.moving ? "walk" : "crouch"} animDistance={wr.animDistance} face="sad" time={t} />
            </group>
            <group key="apology-anvil" position={on(PLACE.sanctuary, 0.55, (1 - drop) * 1.4, 1.5)}>
              <IronAnvil rotationY={-0.35} />
            </group>
            {drop > 0.7 ? <Puffs position={on(PLACE.sanctuary, 0.55, 0.15, 1.5)} color="#d8dde4" count={8} size={0.18} /> : null}
          </>
        );
      },
    },
    {
      cue: "6.cta",
      ...cam.sweep({ on: on(PLACE.sanctuary, 0, 1.65, 1.4), dist: 11.2, distTo: 9.8, fromYaw: -18, toYaw: 16, pitch: 9, fov: 50 }),
      zone: "sanctuary",
      look: "overworld-golden",
      hud: { subscribe: true },
      subjects: [subActor("owen-cta"), subProp("cta-wolf", [0, 0.45, 0], [0.75, 0.85, 0.95]), subProp("cta-sub", [0, 2.35, 0], [1.8, 1.2, 0.4])],
      note: "Iconic v8 Subscribe finale: Owen, Owner, Grandpa the wolf, Cloud the sheep, and the orange fox celebrate under the 3D red SUBSCRIBE sign and Cherry Blossom Arch!",
      stage: (t) => (
        <>
          <group key="owen-cta" position={on(PLACE.sanctuary, -0.75, 0, 2.0)}>
            <ServerPlayer role="hero" nameTag="Owen" rotationY={0.18} animation="wave" face="laugh" time={t} />
          </group>
          <ServerPlayer role="owner" nameTag="Owner" crown position={on(PLACE.sanctuary, 1.25, 0, 1.8)} rotationY={-0.25} animation="jump" face="grin" time={t} />
          <group key="cta-wolf" position={on(PLACE.sanctuary, 0.15, Math.abs(Math.sin(t * 5)) * 0.12, 2.4)}>
            <WolfPet rotationY={0.1} sit collar="#ffd84a" nameTag="Grandpa" scale={1.08} time={t} />
          </group>
          <SheepPet position={on(PLACE.sanctuary, -1.6, 0, 1.3)} rotationY={0.4} time={t} />
          <Fox who={0} scale={0.62} position={on(PLACE.sanctuary, 1.9, 0, 1.1)} rotationY={-0.4} animation="jump" time={t} />
          <group key="cta-sub" position={on(PLACE.sanctuary, 0, 0, 0.3)}>
            <SubscribeSign position={[0, 2.35, 0]} scale={1.12 * Math.max(0.5, pop(t, 0.15))} />
          </group>
          <FloatingHearts position={on(PLACE.sanctuary, 0, 1.8, 1.8)} count={12} spread={2.8} />
        </>
      ),
    },
  ],
});
