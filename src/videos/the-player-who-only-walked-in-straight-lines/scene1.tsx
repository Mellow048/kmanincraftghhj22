import {
  BadgePop,
  ChatToast,
  ChoppedOak,
  LavaTrench,
  PLACE,
  Puffs,
  ServerPlayer,
  cam,
  ease,
  faceTo,
  fastClock,
  moveBetween,
  on,
  ramp,
  stiffFreezePose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 2 Scene 1 (17 cues -> 26 FAST, high-retention ServerLore cuts!):
 * Every shot framed inside 9:16, front-facing expressive reactions, zero floor clipping!
 * Cues: 1.hook .. 3.quit
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Broken Robot",
  shots: [
    // ---- 1.hook (2.37s) -> 2 cuts: Close phone-hook straight march -> reverse side angle! ----
    {
      cue: "1.hook",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 2.2), dist: 7.4, to: 6.0, yaw: -22, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "ONLY WALKED IN STRAIGHT LINES!", color: "#52d1ff" } },
      subjects: [subActor("leo-hook")],
      note: "Cut 1: Frame-1 phone hook — cobalt-blue Leo marches dead straight down the SMP Village Street!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, -0.5), on(PLACE.town, 0, 0, 2.8), t, 0, 1.15);
        return (
          <>
            <group key="leo-hook" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="neutral" time={fastClock(t, 2.1)} />
            </group>
            <ServerPlayer role="friendA" position={on(PLACE.town, -2.5, 0, 1.8)} rotationY={1.3} animation="lookAround" face="wow" time={fastClock(t, 1.8)} />
            <ServerPlayer role="friendB" position={on(PLACE.town, 2.5, 0, 1.0)} rotationY={-1.3} animation="lookAround" face="wow" time={fastClock(t, 1.8, 0.4)} />
          </>
        );
      },
    },
    {
      cue: "1.hook",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.town, 0, 1.15, 4.0), dist: 7.6, to: 6.4, yaw: 24, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-hook2")],
      note: "Cut 2: Reverse side-angle push as Leo walks with eerie mechanical straightness!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 2.8), on(PLACE.town, 0, 0, 4.6), t, 0, 1.1);
        return (
          <group key="leo-hook2" position={w.position}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="neutral" time={fastClock(t, 2.1)} />
          </group>
        );
      },
    },

    // ---- 1.stop (2.57s) -> 2 cuts: Dead freeze for 3 full seconds -> sharp robotic 90-deg snap turn! ----
    {
      cue: "1.stop",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 4.0), facing: 0, dist: 5.4, to: 4.3, side: -24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "FREEZE... 1... 2... 3...", color: "#ffe45e" } },
      subjects: [subActor("leo-freeze")],
      note: "Cut 1: Leo halts dead still like a statue — zero movement for three awkward seconds!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 3.5), on(PLACE.town, 0, 0, 4.0), t, 0, 0.35);
        return (
          <>
            <group key="leo-freeze" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={0} pose={w.moving ? undefined : stiffFreezePose()} animation={w.moving ? "walk" : undefined} animDistance={w.animDistance} face="uneasy" />
            </group>
            <BadgePop kind="?" position={on(PLACE.town, 0, 2.25, 4.0)} t={t} />
          </>
        );
      },
    },
    {
      cue: "1.stop",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.town, 0.75, 1.15, 4.0), dist: 7.4, to: 6.2, yaw: 20, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-turn")],
      note: "Cut 2: SNAP! Leo pivots exactly 90 degrees right and marches off on a crisp straight line!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 4.0), on(PLACE.town, 1.45, 0, 4.0), t, 0.35, 1.2);
        const turn = ease(ramp(t, 0.05, 0.32)) * (Math.PI / 2);
        return (
          <group key="leo-turn" position={w.position}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={w.moving ? w.rotationY : turn} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="neutral" time={fastClock(t, 2.1)} />
          </group>
        );
      },
    },

    // ---- 1.chat (2.53s) -> 2 cuts: Players pointing & laughing -> Leo lowering eyes! ----
    {
      cue: "1.chat",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 2.5), dist: 9.2, to: 7.8, yaw: -18, pitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("rex-laugh"), subActor("fA-laugh")],
      note: "Cut 1: Server chat explodes — Rex & bystanders point laughing at Leo's stiff turns!",
      stage: (t) => (
        <>
          <group key="rex-laugh" position={on(PLACE.town, -1.0, Math.abs(Math.sin(t * 7)) * 0.12, 2.5)}>
            <ServerPlayer role="bully" nameTag="Rex" rotationY={0.35} animation="laugh" face="laugh" time={fastClock(t, 2.4)} />
          </group>
          <group key="fA-laugh" position={on(PLACE.town, 1.0, Math.abs(Math.sin(t * 7 + 1)) * 0.12, 2.5)}>
            <ServerPlayer role="friendA" rotationY={-0.35} animation="point" face="laugh" time={fastClock(t, 2.3, 0.3)} />
          </group>
          <ChatToast position={on(PLACE.town, 0, 2.55, 2.5)} sender="Rex" text="LOL ??? BROKEN BOT?" />
        </>
      ),
    },
    {
      cue: "1.chat",
      cut: 1.3,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 3.6), facing: 0, dist: 5.2, to: 4.2, side: 26, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-chat-sad")],
      note: "Cut 2: Quiet close-up on Leo lowering his eyes as laughs flood server chat!",
      stage: (t) => (
        <>
          <group key="leo-chat-sad" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 3)) * 0.03, 3.6)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0.1} animation="cower" face="sad" time={fastClock(t, 1.8)} />
          </group>
          <BadgePop kind="?" position={on(PLACE.town, 0, 2.35, 3.6)} t={t} />
        </>
      ),
    },

    // ---- 1.bot (2.00s) -> 2 cuts: Rex stomping up taunting "BROKEN ROBOT" -> Leo walking silently away! ----
    {
      cue: "1.bot",
      ...cam.front({ actor: on(PLACE.town, -0.8, 0, 2.2), facing: 0.3, dist: 5.4, to: 4.3, side: -28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: 'NICKNAME: "THE BROKEN ROBOT"', color: "#ff5548" } },
      subjects: [subActor("rex-bot")],
      note: "Cut 1: Rex struts forward sneering and dubbing Leo 'the broken robot'!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, -1.2, 0, 1.4), on(PLACE.town, -0.6, 0, 2.5), t, 0, 0.85);
        return (
          <group key="rex-bot" position={w.position}>
            <ServerPlayer role="bully" nameTag="Rex" rotationY={w.moving ? w.rotationY : 0.3} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="laugh" time={fastClock(t, 2.3)} />
          </group>
        );
      },
    },
    {
      cue: "1.bot",
      cut: 1.0,
      ...cam.push({ on: on(PLACE.town, 0, 1.15, 4.4), dist: 6.4, to: 5.2, yaw: 24, pitch: 9, fov: 46 }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-bot2")],
      note: "Cut 2: Leo quietly marches straight forward ignoring the jeers!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 3.6), on(PLACE.town, 0, 0, 5.0), t, 0, 0.95);
        return (
          <group key="leo-bot2" position={w.position}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="sad" time={fastClock(t, 2.0)} />
          </group>
        );
      },
    },

    // ---- 1.open (1.70s) -> Dramatic foreshadowing crane pull on lonely Leo! ----
    {
      cue: "1.open",
      ...cam.crane({ on: on(PLACE.town, 0, 1.15, 4.8), dist: 9.2, toDist: 7.4, yaw: -20, fromPitch: 18, toPitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "UNTIL THEY LEARNED THE TRUTH...", color: "#ffe45e" } },
      subjects: [subActor("leo-open")],
      note: "Emotional hook: golden sunset washes over VillageStreet as Leo walks alone!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 3.8), on(PLACE.town, 0, 0, 5.5), t, 0, 1.6);
        return (
          <group key="leo-open" position={w.position}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="sad" time={fastClock(t, 1.9)} />
          </group>
        );
      },
    },

    // ---- 2.tree (1.90s) -> Front-facing Forest trail: Leo marches straight toward an Oak Trunk! ----
    {
      cue: "2.tree",
      ...cam.push({ on: on(PLACE.forest, 0, 1.35, 0.5), dist: 9.6, to: 8.2, yaw: 24, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "forest",
      look: "overworld-day",
      hud: { banner: { text: "NEVER STEPPED AROUND TREES!", color: "#4ce87a" } },
      subjects: [subActor("leo-tree"), subProp("oak-block", [0, 1.5, 0], [1.4, 3.0, 1.4])],
      note: "Front-facing forest trail: Leo marches straight toward camera right up to a solid oak trunk!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.forest, 0, 0, -1.6), on(PLACE.forest, 0, 0, 0.35), t, 0, 1.5);
        return (
          <>
            <group key="leo-tree" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.1)} />
            </group>
            <group key="oak-block" position={on(PLACE.forest, 0, 0, 1.6)}>
              <ChoppedOak position={[0, 0, 0]} chopped={0} />
            </group>
          </>
        );
      },
    },

    // ---- 2.chop (1.57s) -> Front-side THWACK!! Leo chops straight through the oak trunk! ----
    {
      cue: "2.chop",
      ...cam.push({ on: on(PLACE.forest, 0, 1.35, 0.9), dist: 8.6, to: 7.2, yaw: -32, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "forest",
      look: "overworld-day",
      impacts: [{ at: 0.45, amp: 0.16, dur: 0.2 }],
      subjects: [subActor("leo-chop"), subProp("oak-fall", [0, 1.2, 0], [1.4, 2.4, 1.4])],
      note: "Front-side THWACK! Wood chips fly as Leo hacks straight through the trunk!",
      stage: (t) => (
        <>
          <group key="leo-chop" position={on(PLACE.forest, 0, 0, 0.35)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0.15} animation="push" face="brave" time={fastClock(t, 2.8)} />
          </group>
          <group key="oak-fall" position={on(PLACE.forest, 0, 0, 1.6)}>
            <ChoppedOak position={[0, 0, 0]} chopped={ease(ramp(t, 0.25, 1.1))} />
          </group>
          <Puffs position={on(PLACE.forest, 0, 1.1, 1.6)} color="#b58348" count={12} size={0.18} />
        </>
      ),
    },

    // ---- 2.mine (1.90s) -> Torchlit Underground Mine: Leo marches 90-degree chess-rook turns! ----
    {
      cue: "2.mine",
      ...cam.push({ on: on(PLACE.mine, 0, 1.2, 0.4), dist: 8.4, to: 7.0, yaw: 20, pitch: 10, fov: 48 }),
      zone: "mine",
      look: "lantern-night",
      hud: { banner: { text: "MOVED LIKE A CHESS ROOK!", color: "#3de6ff" } },
      subjects: [subActor("leo-mine")],
      note: "Torchlit underground diamond mine: Leo marches dead straight, freezes, then pivots exactly 90 degrees!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.mine, -1.4, 0, -0.8), on(PLACE.mine, 0.0, 0, -0.8), t, 0, 0.8);
        const w2 = moveBetween(on(PLACE.mine, 0.0, 0, -0.8), on(PLACE.mine, 0.0, 0, 1.5), t, 1.0, 1.85);
        const pos = t < 0.9 ? w1.position : w2.position;
        const rot = t < 0.85 ? w1.rotationY : t < 1.0 ? Math.PI / 2 - ease(ramp(t, 0.85, 1.0)) * (Math.PI / 2) : w2.rotationY;
        const moving = w1.moving || w2.moving;
        return (
          <group key="leo-mine" position={pos}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={rot} animation={moving ? "walk" : "idle"} animDistance={w1.animDistance + w2.animDistance} face="neutral" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 2.sorry (2.63s) -> 2 cuts: Impatient teammates wait -> Leo apologizing "sorry guys"! ----
    {
      cue: "2.sorry",
      ...cam.push({ on: on(PLACE.mine, 0, 1.2, 1.2), dist: 9.8, to: 8.4, yaw: -16, pitch: 9, fov: 48 }),
      zone: "mine",
      look: "lantern-night",
      subjects: [subActor("leo-sorry"), subActor("fB-wait")],
      note: "Cut 1: Raid teammate taps his foot impatiently waiting on Leo in the diamond mine!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.mine, -0.95, 0, -0.4), on(PLACE.mine, -0.95, 0, 1.2), t, 0, 1.25);
        return (
          <>
            <group key="leo-sorry" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "cower"} animDistance={w.animDistance} face="sad" time={fastClock(t, 1.9)} />
            </group>
            <group key="fB-wait" position={on(PLACE.mine, 0.95, Math.abs(Math.sin(t * 5)) * 0.05, 1.5)}>
              <ServerPlayer role="friendB" rotationY={-0.6} animation="shrug" face="angry" time={fastClock(t, 2.0)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.sorry",
      cut: 1.3,
      ...cam.front({ actor: on(PLACE.mine, 0, 0, 1.8), facing: 0, dist: 5.2, to: 4.2, side: 24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "mine",
      look: "lantern-night",
      subjects: [subActor("leo-sorry2")],
      note: "Cut 2: Leo looks down typing a quiet apology: 'sorry guys'!",
      stage: (t) => (
        <>
          <group key="leo-sorry2" position={on(PLACE.mine, 0, Math.abs(Math.sin(t * 3)) * 0.03, 1.8)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0.1} animation="cower" face="sad" time={fastClock(t, 1.8)} />
          </group>
          <ChatToast position={on(PLACE.mine, 0, 2.45, 1.8)} sender="Leo" text="sorry guys..." />
        </>
      ),
    },

    // ---- 2.mock (2.23s) -> 2 cuts: Bullies trailing behind Leo laughing -> Rex mocking every corner! ----
    {
      cue: "2.mock",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 1.8), dist: 9.2, to: 7.8, yaw: 24, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("leo-mock"), subActor("rex-mock")],
      note: "Cut 1: Rex trails right behind Leo laughing at every corner!",
      stage: (t) => {
        const wl = moveBetween(on(PLACE.town, 0, 0, 1.2), on(PLACE.town, 0, 0, 3.0), t, 0, 1.05);
        const wr = moveBetween(on(PLACE.town, -1.1, 0, -0.4), on(PLACE.town, -1.1, 0, 1.3), t, 0, 1.05);
        return (
          <>
            <group key="leo-mock" position={wl.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={wl.rotationY} animation={wl.moving ? "walk" : "idle"} animDistance={wl.animDistance} face="sad" time={fastClock(t, 2.0)} />
            </group>
            <group key="rex-mock" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rex" rotationY={wr.rotationY} animation={wr.moving ? "walk" : "laugh"} animDistance={wr.animDistance} face="laugh" time={fastClock(t, 2.3)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.mock",
      cut: 1.1,
      ...cam.front({ actor: on(PLACE.town, -0.9, 0, 1.8), facing: 0.25, dist: 5.0, to: 4.1, side: -28, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("rex-mock2")],
      note: "Cut 2: Close-up on Rex cracking up pointing cruelly down the street!",
      stage: (t) => (
        <group key="rex-mock2" position={on(PLACE.town, -0.9, Math.abs(Math.sin(t * 7)) * 0.12, 1.8)}>
          <ServerPlayer role="bully" nameTag="Rex" rotationY={0.25} animation="laugh" face="laugh" time={fastClock(t, 2.5)} />
        </group>
      ),
    },

    // ---- 3.night (2.00s) -> 2 dusk cuts: Rex sprinting ahead down evening road -> evil smirk! ----
    {
      cue: "3.night",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 2.2), dist: 8.6, to: 7.0, yaw: -24, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "ONE EVENING, REX SET A TRAP!", color: "#ff5548" } },
      subjects: [subActor("rex-run")],
      note: "Cut 1: Sunset turns sinister — Rex sprints ahead down the cobble boulevard!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, -0.4), on(PLACE.town, 0, 0, 3.0), t, 0, 0.95);
        return (
          <group key="rex-run" position={w.position}>
            <ServerPlayer role="bully" nameTag="Rex" rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.3} face="grin" time={fastClock(t, 2.5)} />
          </group>
        );
      },
    },
    {
      cue: "3.night",
      cut: 1.0,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 3.2), facing: 0.2, dist: 5.2, to: 4.2, side: 26, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("rex-smirk")],
      note: "Cut 2: Rex glances back with a wicked grin ready to dig!",
      stage: (t) => (
        <group key="rex-smirk" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 6)) * 0.08, 3.2)}>
          <ServerPlayer role="bully" nameTag="Rex" rotationY={0.2} animation="point" face="grin" time={fastClock(t, 2.2)} />
        </group>
      ),
    },

    // ---- 3.dig (1.83s) -> Rex hacks out a glowing Lava Trench right across the cobble road! ----
    {
      cue: "3.dig",
      ...cam.push({ on: on(PLACE.town, 0, 0.85, 3.6), dist: 10.6, to: 9.2, yaw: 20, pitch: 18, fov: 50, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.5, amp: 0.14, dur: 0.2 }],
      subjects: [subActor("rex-dig"), subProp("lava-pit", [0, 0.2, 0], [3.2, 0.4, 1.6])],
      note: "Glowing orange lava bubbles inside a freshly dug trench blocking the cobble street!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, -1.8, 0, 2.0), on(PLACE.town, -1.2, 0, 2.4), t, 0, 0.9);
        return (
          <>
            <group key="rex-dig" position={w.position}>
              <ServerPlayer role="bully" nameTag="Rex" rotationY={faceTo(w.position, on(PLACE.town, 0, 0, 3.8))} animation={w.moving ? "walk" : "push"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.8)} />
            </group>
            <group key="lava-pit" position={on(PLACE.town, 0, 0, 3.8)}>
              <LavaTrench position={[0, 0, 0]} width={3.2} pulse={t} />
            </group>
            <Puffs position={on(PLACE.town, 0, 0.4, 3.8)} color="#ff7722" count={12} size={0.18} />
          </>
        );
      },
    },

    // ---- 3.march (2.33s) -> 2 tense cuts: Wide march straight toward lava -> low push on glowing rim! ----
    {
      cue: "3.march",
      ...cam.push({ on: on(PLACE.town, 0, 0.95, 2.8), dist: 10.8, to: 9.4, yaw: -16, pitch: 15, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "WALKING STRAIGHT INTO LAVA!", color: "#ff443a" } },
      subjects: [subActor("leo-march"), subProp("lava-pit2", [0, 0.2, 0], [3.2, 0.4, 1.6])],
      note: "Cut 1: Heart-stopping tension — Leo marches straight toward the glowing molten trench!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 0.4), on(PLACE.town, 0, 0, 2.4), t, 0, 1.15);
        return (
          <>
            <group key="leo-march" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="uneasy" time={fastClock(t, 2.1)} />
            </group>
            <group key="lava-pit2" position={on(PLACE.town, 0, 0, 3.8)}>
              <LavaTrench position={[0, 0, 0]} width={3.2} pulse={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.march",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.town, 0, 0.85, 3.2), dist: 10.2, to: 8.8, yaw: 18, pitch: 18, fov: 50, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("leo-edge"), subProp("lava-pit3", [0, 0.2, 0], [3.2, 0.4, 1.6])],
      note: "Cut 2: Tight push right onto Leo stepping inches from the molten lava edge!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 2.1), on(PLACE.town, 0, 0, 2.95), t, 0, 1.15);
        return (
          <>
            <group key="leo-edge" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="scared" time={fastClock(t, 2.2)} />
            </group>
            <group key="lava-pit3" position={on(PLACE.town, 0, 0, 3.8)}>
              <LavaTrench position={[0, 0, 0]} width={3.2} pulse={t} />
            </group>
          </>
        );
      },
    },

    // ---- 3.late (1.67s) -> Tight panic close-up: Leo freezes trying desperately to turn his camera! ----
    {
      cue: "3.late",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 3.0), facing: 0, dist: 5.0, to: 4.0, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("leo-late")],
      note: "Too slow to reach his mouse — Leo panics on the rim of the glowing lava pit!",
      stage: (t) => (
        <>
          <group key="leo-late" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 9)) * 0.06, 3.0)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0} animation="panic" face="fear" time={fastClock(t, 2.6)} />
          </group>
          <LavaTrench position={on(PLACE.town, 0, 0, 3.8)} width={3.2} pulse={t} />
        </>
      ),
    },

    // ---- 3.burn (2.07s) -> 2 tragic cuts: Leo stumbles into glowing lava -> orange sparks burst! ----
    {
      cue: "3.burn",
      ...cam.push({ on: on(PLACE.town, 0, 0.9, 3.6), dist: 7.4, to: 6.0, yaw: 24, pitch: 18, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.35, amp: 0.24, dur: 0.28 }],
      hud: { banner: { text: "LOST ALL HIS IRON GEAR!!", color: "#ff443a" } },
      subjects: [subActor("leo-burn")],
      note: "Cut 1: SPLASH!! Leo tumbles forward into the molten lava trench in a shower of sparks!",
      stage: (t) => {
        const u = ease(ramp(t, 0, 0.9));
        return (
          <>
            <group key="leo-burn" position={on(PLACE.town, 0, 0.02 + Math.abs(Math.sin(t * 10)) * 0.08, 3.0 + u * 0.8)}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={0.2} animation="collapse" face="fear" time={fastClock(t, 2.6)} />
            </group>
            <LavaTrench position={on(PLACE.town, 0, 0, 3.8)} width={3.2} pulse={t} />
            <Puffs position={on(PLACE.town, 0, 0.75, 3.8)} color="#ff6614" count={16} size={0.24} />
          </>
        );
      },
    },
    {
      cue: "3.burn",
      cut: 1.05,
      ...cam.front({ actor: on(PLACE.town, -1.6, 0, 2.2), facing: 0.35, dist: 5.2, to: 4.3, side: -24, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("rex-burn-laugh")],
      note: "Cut 2: Cruel Rex cracks up laughing beside the smoking lava pit!",
      stage: (t) => (
        <>
          <group key="rex-burn-laugh" position={on(PLACE.town, -1.6, Math.abs(Math.sin(t * 7)) * 0.12, 2.2)}>
            <ServerPlayer role="bully" nameTag="Rex" rotationY={0.35} animation="laugh" face="laugh" time={fastClock(t, 2.5)} />
          </group>
          <LavaTrench position={on(PLACE.town, 0, 0, 3.8)} width={3.2} pulse={t} />
        </>
      ),
    },

    // ---- 3.chat2 (2.10s) -> Heartbreaking apology toast: "sorry I am too slow" ----
    {
      cue: "3.chat2",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 1.6), facing: 0.1, dist: 5.2, to: 4.2, side: 20, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-night",
      subjects: [subActor("leo-slow")],
      note: "Heartbreak: respawned with empty hands, Leo quietly types 'sorry I am too slow'!",
      stage: (t) => (
        <>
          <group key="leo-slow" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 2.8)) * 0.03, 1.6)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0.1} animation="cower" tears={1} face="sad" time={fastClock(t, 1.6)} />
          </group>
          <ChatToast position={on(PLACE.town, 0, 2.45, 1.6)} sender="Leo" text="sorry I am too slow" />
        </>
      ),
    },

    // ---- 3.quit (1.80s) -> Leo vanishes from the empty moonlit street: "Leo left the game." ----
    {
      cue: "3.quit",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 1.6), dist: 7.4, to: 6.2, yaw: -16, pitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-night",
      hud: { banner: { text: "LEO LEFT THE GAME...", color: "#9ec5e8" } },
      subjects: [subProp("quit-puff", [0, 1.0, 0], [1.2, 1.8, 1.2])],
      note: "Quiet fade-out: grey disconnect smoke rises on the empty street where Leo logged off.",
      stage: (t) => (
        <group key="quit-puff" position={on(PLACE.town, 0, 0.2 + ease(ramp(t, 0, 1.4)) * 0.6, 1.6)}>
          <Puffs position={[0, 0.8, 0]} color="#c9d6e8" count={14} size={0.22} />
          <ChatToast position={[0, 2.15, 0]} sender="Server" text="Leo left the game." />
        </group>
      ),
    },
  ],
});
