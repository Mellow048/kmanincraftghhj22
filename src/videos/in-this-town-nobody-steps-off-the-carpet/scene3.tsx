import {
  BreadLoafProp,
  Bubble,
  DiamondTrio,
  MinecraftHeartBar,
  PLACE,
  Puffs,
  ROBE,
  SubscribeSign,
  Villager,
  WardenGiant,
  WoodenSwordProp,
  WoolBootLeo,
  cam,
  ease,
  fastClock,
  kneelPose,
  moveBetween,
  on,
  pop,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 3 Scene 3 (11 cues -> 13 heart-melting redemption & sunlit guardian finale cuts):
 * Dead-silent walk back -> Gentle sniff of Leo's wool boots -> Warden kneels softly beside well ->
 * Places 3 bright cyan diamonds + Leo's childhood carved wooden sword ->
 * Radiant morning payoff: red carpet right to the well, sharing bread lunch + SubscribeSign!
 * Cues: 6.back .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Our Gentle Guardian",
  shots: [
    // ---- 6.back (2.53s) -> DEAD SILENT BREATH: Square hushed as the giant walks calmly back! ----
    {
      cue: "6.back",
      ...cam.push({ on: on(PLACE.square, 0, 1.5, 0.6), dist: 12.6, to: 10.8, yaw: 14, pitch: 8, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { clock: "DEAD SILENCE..." },
      subjects: [subProp("warden-return", [0, 1.5, 0], [1.6, 2.6, 1.3]), subActor("leo-stand")],
      note: "Hushed breathless tension: the massive Warden steps slowly and calmly back toward Leo standing bravely on the red wool!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0, 0, 2.8), on(PLACE.square, 0, 0, 0.4), t, 0, 2.35);
        return (
          <>
            <group key="warden-return" position={w.position}>
              <WardenGiant rotationY={Math.PI} stride={w.animDistance * 0.85} roar={0} t={t} scale={1.08} />
            </group>
            <group key="leo-stand" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 3)) * 0.03, -1.6)}>
              <WoolBootLeo rotationY={0} animation="idle" face="uneasy" time={fastClock(t, 1.2)} />
            </group>
          </>
        );
      },
    },

    // ---- 6.stop (2.03s) -> Warden stops two blocks away gently sniffing Leo's fluffy wool boots! ----
    {
      cue: "6.stop",
      ...cam.push({ on: on(PLACE.square, 0, 1.2, -0.6), dist: 10.4, to: 8.8, yaw: -18, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("warden-sniff", [0, 1.4, 0], [1.6, 2.5, 1.3]), subActor("leo-brave")],
      note: "Two blocks apart: the towering blind giant leans slightly down sniffing Leo's silent white wool boots curiously!",
      stage: (t) => (
        <>
          <group key="warden-sniff" position={on(PLACE.square, 0, 0, 0.3)}>
            <WardenGiant rotationY={Math.PI} kneel={ease(ramp(t, 0.2, 1.5)) * 0.35} headYaw={Math.sin(t * 4) * 0.16} t={t} scale={1.06} />
          </group>
          <group key="leo-brave" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 3.5)) * 0.03, -1.5)}>
            <WoolBootLeo rotationY={0} animation="idle" face="wow" time={fastClock(t, 1.5)} />
          </group>
        </>
      ),
    },

    // ---- 6.kneel (2.30s) -> Heart-melting moment: the towering giant slowly KNEELS softly beside the well rim! ----
    {
      cue: "6.kneel",
      ...cam.push({ on: on(PLACE.square, 0, 1.35, -0.4), dist: 11.2, to: 9.6, yaw: 18, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "THE GIANT KNELT GENTLY!", color: "#38f5ff" } },
      subjects: [subProp("warden-kneel", [0, 1.2, 0], [1.6, 2.2, 1.3]), subActor("leo-amazed")],
      note: "Pure goosebumps! The massive guardian slowly sinks to one knee gently beside the stone well rim!",
      stage: (t) => {
        const kn = 0.35 + ease(ramp(t, 0.1, 1.8)) * 0.65;
        return (
          <>
            <group key="warden-kneel" position={on(PLACE.square, 0, 0, 0.3)}>
              <WardenGiant rotationY={Math.PI} kneel={kn} t={t} scale={1.06} />
            </group>
            <group key="leo-amazed" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 4)) * 0.04, -1.5)}>
              <WoolBootLeo rotationY={0} animation="idle" face="wow" time={fastClock(t, 1.6)} />
            </group>
          </>
        );
      },
    },

    // ---- 6.gift (2.47s) -> Three dazzling cyan DIAMONDS placed softly on the red wool rug! ----
    {
      cue: "6.gift",
      ...cam.push({ on: on(PLACE.square, 0, 0.45, -0.6), dist: 4.5, to: 3.7, yaw: -14, pitch: 16, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "GIFT: 3 BRIGHT BLUE DIAMONDS!", color: "#42f0ff" } },
      subjects: [subProp("three-diamonds", [0, 0.3, 0], [0.95, 0.55, 0.8])],
      note: "Hero close-up: three sparkling cyan diamonds gleam softly right on the gold-trimmed red wool carpet!",
      stage: (t) => (
        <>
          <group key="three-diamonds" position={on(PLACE.square, 0, 0.04 + Math.sin(t * 5) * 0.03, -0.6)} scale={0.85 + pop(t, 0.02, 0.35) * 0.3}>
            <DiamondTrio spin={t * 2.2} scale={1.1} />
          </group>
          <Puffs position={on(PLACE.square, 0, 0.55, -0.6)} color="#42f0ff" count={14} size={0.18} />
        </>
      ),
    },

    // ---- 6.sword (2.57s) -> EMOTIONAL PAYOFF: Leo's tiny carved childhood Wooden Sword resting atop the diamonds! ----
    {
      cue: "6.sword",
      ...cam.orbit({ on: on(PLACE.square, 0, 0.55, -0.6), dist: 4.6, yaw: -22, yawTo: 22, pitch: 18, fov: 46 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "MY CHILDHOOD WOODEN SWORD!!", color: "#ffd84d" } },
      subjects: [subProp("returned-sword", [0, 0.35, 0], [0.9, 0.7, 0.9])],
      note: "Emotional callback: right on top of the three diamonds rests the exact tiny carved wooden sword Leo dropped at age 5!",
      stage: (t) => (
        <>
          <DiamondTrio position={on(PLACE.square, 0, 0.04, -0.6)} spin={t * 1.5} scale={1.2} />
          <group key="returned-sword" position={on(PLACE.square, 0, 0.48 + Math.sin(t * 5) * 0.04, -0.6)} rotation={[Math.PI / 2, 0.3, 0.4]}>
            <WoodenSwordProp scale={1.15} />
          </group>
          <Puffs position={on(PLACE.square, 0, 0.65, -0.6)} color="#ffd84d" count={12} size={0.16} />
        </>
      ),
    },

    // ---- 6.truth (2.63s) -> Heartwarming sunset two-shot: Guardian + smiling Leo beneath 10/10 hearts! ----
    {
      cue: "6.truth",
      ...cam.push({ on: on(PLACE.square, 0.1, 1.4, -0.5), dist: 11.4, to: 9.8, yaw: 12, pitch: 8, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "IT GUARDED EVERYONE WHO WALKED SOFTLY", color: "#4ce87a" } },
      subjects: [subProp("warden-friend", [0, 1.2, 0], [1.6, 2.2, 1.3]), subActor("leo-friend")],
      note: "Warm two-shot: the kneeling gentle guardian and smiling Leo beside each other — it never hunted them, it protected them!",
      stage: (t) => (
        <>
          <group key="warden-friend" position={on(PLACE.square, -0.8, 0, -0.4)}>
            <WardenGiant rotationY={0.45} kneel={0.95} t={t} scale={1.04} />
          </group>
          <group key="leo-friend" position={on(PLACE.square, 1.0, Math.abs(Math.sin(t * 5)) * 0.08, -0.4)}>
            <WoolBootLeo rotationY={-0.35} animation="wave" face="grin" time={fastClock(t, 2.0)} />
          </group>
          <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.square, 0.1, 2.55, -0.4)} rotationY={0.22} scale={0.95} pulse={t} />
        </>
      ),
    },

    // ---- 6.now (2.17s) -> RADIANT MORNING EPILOGUE: Happy townsfolk strolling freely along the red carpet! ----
    {
      cue: "6.now",
      ...cam.crane({ on: on(PLACE.square, 0, 1.2, 0.8), dist: 12.2, toDist: 10.4, yaw: -16, fromPitch: 20, toPitch: 11, fov: 50 }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "NOW CARPET LEADS RIGHT TO THE WELL!", color: "#4ce87a" } },
      subjects: [subActor("now-v1"), subActor("now-v2")],
      note: "Radiant bright morning! Smiling townsfolk stroll peacefully down the fresh red wool carpet waving joyfully!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.square, -1.2, 0, -0.6), on(PLACE.square, -1.3, 0, 2.2), t, 0, 1.9);
        const w2 = moveBetween(on(PLACE.square, 1.2, 0, -0.6), on(PLACE.square, 1.3, 0, 2.2), t, 0, 1.9);
        return (
          <>
            <group key="now-v1" position={w1.position}>
              <Villager robe={ROBE.friend} rotationY={w1.rotationY} walk={w1.animDistance} gaitWeight={w1.moving ? 1 : 0} hmm={0.8} />
            </group>
            <group key="now-v2" position={w2.position}>
              <Villager robe={ROBE.blue} rotationY={w2.rotationY} walk={w2.animDistance} gaitWeight={w2.moving ? 1 : 0} hmm={0.8} />
            </group>
            <WardenGiant position={on(PLACE.square, 0, 0, -2.0)} rotationY={0} kneel={0.9} t={t} scale={1.0} />
          </>
        );
      },
    },

    // ---- 6.lunch (2.50s) -> Sweet afternoon lunch: Leo sitting beside the well sharing warm bread with the Guardian! ----
    {
      cue: "6.lunch",
      ...cam.push({ on: on(PLACE.square, 0.1, 1.2, -1.2), dist: 11.2, to: 9.6, yaw: 12, pitch: 9, fov: 48 }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "SHARING BREAD WITH OUR GUARDIAN!", color: "#ffd84d" } },
      subjects: [subActor("leo-lunch"), subProp("warden-lunch", [0, 1.2, 0], [1.6, 2.2, 1.3])],
      note: "Wholesome slice-of-life ending: Leo kneels cheerfully sliding warm golden bread loaves beside the happy kneeling Warden!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 1.35, 0, -0.7), on(PLACE.square, 0.95, 0, -1.1), t, 0, 1.2);
        return (
          <>
            <group key="warden-lunch" position={on(PLACE.square, -0.8, Math.abs(Math.sin(t * 4)) * 0.05, -1.2)}>
              <WardenGiant rotationY={0.45} kneel={0.95} headYaw={Math.sin(t * 3.5) * 0.15} t={t} scale={1.02} />
            </group>
            <group key="leo-lunch" position={w.position}>
              <WoolBootLeo rotationY={-0.45} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="laugh" time={fastClock(t, 2.0)} />
            </group>
            <BreadLoafProp position={on(PLACE.square, 0.15, 0.04 + Math.abs(Math.sin(t * 5)) * 0.05, -0.8)} scale={1.25} />
            <Bubble text="LUNCH TIME!" dark position={on(PLACE.square, 1.0, 2.45, -1.1)} scale={0.44 * pop(t, 0.2)} />
          </>
        );
      },
    },

    // ---- 6.cta (2.17s) -> Joyful finale wave + 3D SubscribeSign! ----
    {
      cue: "6.cta",
      ...cam.front({ actor: on(PLACE.square, 0, 0, 1.6), facing: 0.12, dist: 7.4, to: 6.2, side: -16, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subActor("leo-cta")],
      note: "Bright cheerful finale: WoolBootLeo jumps waving joyfully beside the gentle Guardian & 3D SubscribeSign!",
      stage: (t) => (
        <>
          <group key="leo-cta" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 7)) * 0.16, 1.6)}>
            <WoolBootLeo rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <WardenGiant position={on(PLACE.square, -1.6, 0, -0.5)} rotationY={0.3} kneel={0.8} t={t} scale={0.95} />
          <SubscribeSign position={on(PLACE.square, 1.6, 0, 0.6)} rotationY={-0.3} />
        </>
      ),
    },
  ],
});
