import {
  Bits,
  BreadLoaf,
  Bubble,
  CHILD,
  DiamondTrio,
  Hero,
  PLACE,
  ROBE,
  Raider,
  SnowballOrb,
  SubscribeSign,
  Villager,
  WardenGiant,
  WoodenSwordProp,
  cam,
  ease,
  heroSub,
  jolt,
  kidVillagerSub,
  on,
  pop,
  raiderSub,
  ramp,
  storyScene,
  timing,
  wardenSub,
  wordAt,
} from "./kit";

const wThrow = wordAt("5.throw", "threw");
const wClang = wordAt("5.clang", "Clang");
const wSpun = wordAt("5.turn", "spun");
const wPelt = wordAt("5.pelt", "pelted");
const wRoar = wordAt("5.roar", "roar");
const wSniff = wordAt("6.stop", "sniffed");
const wKneel = wordAt("6.kneel", "knelt");
const wSub = wordAt("6.cta", "Subscribe");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Snowball Clangs & The Quiet Guardian",
  shots: [
    {
      cue: "5.throw",
      subjects: [heroSub, raiderSub("chief")],
      ...cam.push({
        on: on(PLACE.square, -0.75, 0.92, 0.85),
        dist: 8.0,
        to: 7.2,
        yaw: -14,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Two-shot across the square: Leo hurls a white snowball arcing straight toward the Raider captain's iron helmet.",
      stage: (t) => {
        const fly = ease(ramp(t, Math.max(0.05, wThrow), wThrow + 0.65));
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -1.75, 0, 0.8)}
              rotationY={1.25}
              animation="push"
              face="brave"
              time={t}
            />
            <Raider
              key="chief"
              chief
              position={on(PLACE.square, 0.25, 0, 0.9)}
              rotationY={-0.35}
              animation="talk"
              face="smug"
              time={t}
            />
            <SnowballOrb
              position={on(
                PLACE.square,
                -1.45 + fly * 1.65,
                1.18 + Math.sin(fly * Math.PI) * 0.65,
                0.85,
              )}
            />
          </>
        );
      },
    },
    {
      cue: "5.clang",
      subjects: [raiderSub("chief")],
      ...cam.front({
        actor: on(PLACE.square, 0.6, 0, 0.9),
        facing: 0,
        height: 0.92,
        dist: 4.8,
        to: 4.1,
        side: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "CLANG! The snowball splatters against the Raider captain's iron helmet sending snow bits and a loud metallic ring.",
      stage: (t) => {
        const hit = jolt(t, Math.max(0.05, wClang), 0.35);
        return (
          <>
            <Raider
              key="chief"
              chief
              position={on(PLACE.square, 0.6, 0, 0.9)}
              rotationY={0}
              animation="ache"
              face="ouch"
              headPitch={-0.32 * hit}
              time={t}
            />
            <Bits position={on(PLACE.square, 0.6, 1.72, 1.05)} t={Math.max(0, t - 0.05)} color="#ffffff" count={14} power={2.2} />
            <Bubble
              text="CLANG!"
              position={on(PLACE.square, 0.75, 2.35, 0.9)}
              rotationY={0.2}
              scale={0.82 * pop(t, 0.05)}
            />
          </>
        );
      },
    },
    {
      cue: "5.turn",
      subjects: [wardenSub, kidVillagerSub("little")],
      ...cam.push({
        on: on(PLACE.square, 0.55, 1.12, 0.85),
        dist: 7.8,
        to: 7.0,
        yaw: 18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Right on cue, the blind giant spins away from the relieved villager kid toward the clanging metal helmet.",
      stage: (t) => {
        const spin = ease(ramp(t, Math.max(0.05, wSpun - 0.15), wSpun + 0.55));
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, 0.05, 0, -0.45)}
              rotationY={0.48 - spin * 0.95}
              hornSnap={1 - spin * 2}
              pulse={1.3}
              t={t}
            />
            <Villager
              key="little"
              robe={ROBE.friend}
              kid
              scale={CHILD}
              position={on(PLACE.square, 1.05, 0, 2.15)}
              rotationY={-0.3}
              nod={0.18 * Math.sin(t * 5)}
            />
          </>
        );
      },
    },
    {
      cue: "5.pelt",
      subjects: [heroSub, raiderSub("r1"), raiderSub("r2")],
      ...cam.orbit({
        on: on(PLACE.square, -0.05, 0.92, 1.0),
        dist: 8.2,
        distTo: 7.4,
        yaw: -22,
        yawTo: -6,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Wide action orbit: Leo rapid-fires snowballs ringing across all four raiders' shiny iron helmets.",
      stage: (t) => {
        const f1 = (t * 1.9) % 1;
        const f2 = ((t + 0.45) * 1.9) % 1;
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -1.15, 0, 1.2)}
              rotationY={1.15}
              animation="push"
              face="grin"
              headYaw={Math.sin(t * 6) * 0.15}
              time={t}
            />
            <Raider
              key="r1"
              chief
              position={on(PLACE.square, 0.35, 0, 0.75)}
              rotationY={-0.5}
              animation={t >= wPelt ? "panic" : "ache"}
              face="ouch"
              time={t}
            />
            <Raider
              key="r2"
              position={on(PLACE.square, 1.05, 0, 1.15)}
              rotationY={-0.65}
              animation="panic"
              face="fear"
              time={t}
            />
            <SnowballOrb position={on(PLACE.square, -0.95 + f1 * 1.3, 1.2 + Math.sin(f1 * Math.PI) * 0.5, 1.0)} />
            <SnowballOrb position={on(PLACE.square, -0.95 + f2 * 1.95, 1.2 + Math.sin(f2 * Math.PI) * 0.58, 1.1)} />
          </>
        );
      },
    },
    {
      cue: "5.roar",
      subjects: [wardenSub, raiderSub("r1")],
      ...cam.push({
        on: on(PLACE.square, 0.25, 1.18, 0.35),
        dist: 8.2,
        to: 7.3,
        yaw: 16,
        pitch: 7,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "With one thunderous roar, the blind giant throws both arms high and charges straight after the clanging raiders.",
      stage: (t, { p }) => {
        const charge = ease(p) * 0.85;
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, -0.35 + charge * 0.65, 0, -0.35 + charge * 0.65)}
              rotationY={Math.atan2(0.65, 0.65)}
              walk={charge * 1.6}
              roar={t >= wRoar * 0.4 ? 0.85 : 0.45}
              pulse={1.5}
              t={t}
            />
            <Raider
              key="r1"
              chief
              position={on(PLACE.square, 0.75 + charge * 0.45, 0, 0.85 + charge * 0.45)}
              rotationY={Math.atan2(0.45, 0.45)}
              animation="run"
              animDistance={Math.hypot(charge * 0.45, charge * 0.45)}
              face="fear"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "5.flee",
      subjects: [raiderSub("r1"), raiderSub("r2"), wardenSub],
      ...cam.truck({
        on: on(PLACE.hill, 0, 1.15, 2.8),
        by: [0, 0, -2.6],
        dist: 8.2,
        yaw: 158,
        pitch: 12,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      note: "From behind chase tracking shot as all four raiders flee away north up the cobblestone hill with the giant behind them.",
      stage: (t, { p }) => {
        const run = ease(p) * 2.6;
        return (
          <>
            <Raider
              key="r1"
              chief
              position={on(PLACE.hill, -0.62, 0, 1.8 - run)}
              rotationY={Math.PI}
              animation="run"
              animDistance={run}
              face="fear"
              time={t}
            />
            <Raider
              key="r2"
              position={on(PLACE.hill, 0.65, 0, 1.5 - run)}
              rotationY={Math.PI}
              animation="run"
              animDistance={run}
              face="fear"
              time={t}
            />
            <WardenGiant
              key="warden"
              position={on(PLACE.hill, 0, 0, 4.1 - run)}
              rotationY={Math.PI}
              walk={run * 1.3}
              pulse={1.2}
              t={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.back",
      subjects: [wardenSub, heroSub],
      ...cam.push({
        on: on(PLACE.square, -0.15, 1.12, -0.2),
        dist: 8.0,
        to: 7.2,
        yaw: -22,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      note: "Dead-quiet square: the giant calmly walks back toward Leo standing alone in his white wool boots.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.1;
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, 0.1, 0, -2.1 + w)}
              rotationY={0}
              walk={w * 1.1}
              pulse={0.6}
              t={t}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.45, 0.06, 1.25)}
              rotationY={-0.25}
              animation="scared"
              face="uneasy"
              headYaw={Math.sin(t * 3) * 0.1}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.stop",
      subjects: [wardenSub, heroSub],
      ...cam.push({
        on: on(PLACE.square, -0.2, 1.1, 0.3),
        dist: 7.4,
        to: 6.6,
        yaw: 22,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      note: "Two blocks apart, the towering blind giant leans slightly forward sniffing Leo's fluffy wool-wrapped boots.",
      stage: (t) => {
        const sniff = ease(ramp(t, Math.max(0.05, wSniff - 0.15), wSniff + 0.55));
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, 0.25, 0, -0.55)}
              rotationY={-0.25}
              kneel={0.22 * sniff}
              hornSnap={Math.sin(t * 5) * 0.25}
              pulse={0.5}
              t={t}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.65, 0.06, 1.15)}
              rotationY={0.35}
              animation="talk"
              face="wow"
              headPitch={-0.18}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.kneel",
      subjects: [wardenSub, heroSub],
      ...cam.orbit({
        on: on(PLACE.square, -0.25, 1.02, -1.35),
        dist: 7.2,
        distTo: 6.4,
        yaw: 26,
        yawTo: 10,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      note: "Slow emotional orbit as the huge blind giant kneels gently beside the stone well rim.",
      stage: (t) => {
        const kn = ease(ramp(t, Math.max(0.05, wKneel - 0.2), wKneel + 0.75));
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, 0.35, 0, -1.85)}
              rotationY={-0.25}
              kneel={0.22 + kn * 0.72}
              pulse={0.45}
              t={t}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.85, 0.06, -0.95)}
              rotationY={0.45}
              animation="reach"
              face="wow"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.gift",
      subjects: [{ key: "diamonds", center: [0, 0.14, 0], size: [0.68, 0.38, 0.48] }, heroSub],
      ...cam.push({
        on: on(PLACE.square, -0.28, 0.65, 0.3),
        dist: 5.2,
        to: 4.5,
        yaw: 18,
        pitch: 14,
        fov: 45,
      }),
      zone: "square",
      note: "Close reveal on the red wool carpet as three sparkling blue diamonds shine right in front of Leo.",
      stage: (t) => {
        const grow = 0.85 + 0.25 * ease(ramp(t, 0, 0.6));
        return (
          <>
            <DiamondTrio
              key="diamonds"
              position={on(PLACE.square, 0.15, 0.06, 0.2)}
              scale={grow}
              t={t}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.62, 0.06, 0.42)}
              rotationY={0.55}
              animation="reach"
              face="wow"
              headPitch={0.24}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.sword",
      subjects: [{ key: "sword", center: [0, 0.28, 0], size: [0.62, 0.55, 0.45] }, heroSub],
      ...cam.orbit({
        on: on(PLACE.square, -0.25, 0.68, 0.3),
        dist: 5.0,
        distTo: 4.3,
        yaw: -20,
        yawTo: -6,
        pitch: 13,
        fov: 44,
      }),
      zone: "square",
      note: "Planted-clue payoff: resting atop the three diamonds sits Leo's tiny carved wooden sword from age five.",
      stage: (t) => {
        const lift = ease(ramp(t, 0, 0.65));
        return (
          <>
            <DiamondTrio position={on(PLACE.square, 0.15, 0.06, 0.2)} scale={1.05} t={t} />
            <WoodenSwordProp
              key="sword"
              position={on(PLACE.square, 0.15, 0.2 + lift * 0.08, 0.25)}
              rotation={[0.2, 0.35 + lift * 0.25, 1.15]}
              scale={1.05}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.58, 0.06, 0.42)}
              rotationY={0.55}
              animation="hug"
              face="smile"
              headPitch={0.18 + Math.sin(t * 3) * 0.06}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.truth",
      subjects: [wardenSub, heroSub],
      ...cam.push({
        on: on(PLACE.square, -0.15, 1.05, -0.55),
        dist: 7.2,
        to: 6.4,
        yaw: 18,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      note: "Warm two-shot: Leo holds up his wooden sword smiling at the kneeling blind guardian who protected the quiet town.",
      stage: (t) => (
        <>
          <WardenGiant
            key="warden"
            position={on(PLACE.square, 0.35, 0, -1.25)}
            rotationY={-0.3}
            kneel={0.85}
            pulse={0.45}
            t={t}
          />
          <Hero
            key="hero"
            position={on(PLACE.square, -0.62, 0.06, 0.15)}
            rotationY={0.35}
            animation="wave"
            face="grin"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "6.now",
      subjects: [heroSub, { key: "v1", center: [0, 0.84, 0], size: [0.52, 1.62, 0.46] }],
      ...cam.truck({
        on: on(PLACE.square, 0.05, 0.9, 0.6),
        by: [0, 0, 1.5],
        dist: 6.8,
        yaw: -16,
        pitch: 12,
        fov: 46,
      }),
      zone: "square",
      note: "Bright morning: fresh red wool carpet leads across the square as Leo and neighbors walk cheerfully forward.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.5;
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -0.52, 0.06, 0.5 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
            <Villager
              key="v1"
              robe={ROBE.white}
              position={on(PLACE.square, 0.62, 0.06, 0.3 + w)}
              rotationY={0}
              walk={w}
              nod={0.12 * Math.sin(t * 4)}
            />
          </>
        );
      },
    },
    {
      cue: "6.lunch",
      subjects: [heroSub, wardenSub],
      ...cam.push({
        on: on(PLACE.square, -0.05, 1.02, -2.65),
        dist: 7.0,
        to: 6.2,
        yaw: -16,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      note: "Heartwarming finale two-shot: Leo shares fresh loaves of bread beside the kneeling guardian at the well.",
      stage: (t) => (
        <>
          <Hero
            key="hero"
            position={on(PLACE.square, -0.72, 0.06, -2.45)}
            rotationY={0.35}
            animation="reach"
            face="smile"
            headYaw={Math.sin(t * 3.5) * 0.12}
            time={t}
          />
          <BreadLoaf position={on(PLACE.square, -0.15, 0.92, -2.55)} rotationY={0.4} scale={1.15} />
          <WardenGiant
            key="warden"
            position={on(PLACE.square, 0.58, 0, -2.85)}
            rotationY={-0.35}
            kneel={0.9}
            pulse={0.5}
            t={t}
          />
        </>
      ),
    },
    {
      cue: "6.cta",
      subjects: [heroSub, wardenSub],
      ...cam.front({
        actor: on(PLACE.square, -0.2, 0.08, -2.45),
        facing: 0,
        height: 1.0,
        dist: 7.2,
        to: 6.4,
        side: 12,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      note: "Final front subscribe button: Leo grins in his wool boots next to the gentle guardian and a 3D SubscribeSign.",
      stage: (t) => (
        <>
          <Hero
            key="hero"
            position={on(PLACE.square, -0.78, 0.06, -2.25)}
            rotationY={0.1}
            animation="cheer"
            face="grin"
            time={t}
          />
          <WardenGiant
            key="warden"
            position={on(PLACE.square, 0.42, 0, -2.65)}
            rotationY={-0.15}
            kneel={0.85}
            hornSnap={Math.sin(t * 5) * 0.2}
            pulse={0.6}
            t={t}
          />
          <SubscribeSign
            position={on(PLACE.square, -1.65, 1.15, -2.05)}
            rotationY={0.22}
            scale={0.88 * pop(t, Math.max(0.05, wSub))}
          />
        </>
      ),
    },
  ],
});
