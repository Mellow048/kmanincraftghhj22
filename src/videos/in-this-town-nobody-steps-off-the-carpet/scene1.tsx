import {
  ADULT,
  Block,
  BreadLoaf,
  Bubble,
  CHILD,
  HeldWoodenSword,
  Hero,
  HingedDoorway,
  PLACE,
  Puffs,
  ROBE,
  SculkPulse,
  SquareTownLife,
  Villager,
  WoodenSwordProp,
  WoolChicken,
  cam,
  clamp01,
  ease,
  heroSub,
  jolt,
  kidVillagerSub,
  on,
  physicalGrabPose,
  pop,
  ramp,
  storyScene,
  timing,
  travel,
  turnAngle,
  villagerSub,
  wordAt,
} from "./kit";

const wHop = wordAt("1.hop", "hop");
const wSneeze = wordAt("2.school", "sneeze");
const wTwitched = wordAt("3.sensor", "twitched");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Red Wool Carpet Rule",
  shots: [
    // 1.town (1.90s -> split at 0.95s: Cottage door flies open -> Brisk front-tracking sprint onto carpet!)
    {
      cue: "1.town",
      subjects: [heroSub, villagerSub("v1")],
      grade: "vibrant-day",
      ...cam.sweep({
        on: on(PLACE.square, -0.15, 0.88, 5.5),
        dist: 8.4,
        distTo: 7.2,
        fromYaw: 22,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Frame-0 hook: Leo bursts his oak cottage door open and sprints toward camera onto the red wool runner while a villager hops past!",
      stage: (t, { p }) => {
        const doorOpen = ease(clamp01(p * 2.4));
        const run = travel(on(PLACE.square, -0.82, 0, 5.15), on(PLACE.square, -0.25, 0, 5.75), p);
        const vHop = Math.abs(Math.sin(t * 7)) * 0.32;
        return (
          <>
            <HingedDoorway position={on(PLACE.square, -1.65, 0, 5.15)} rotationY={Math.PI / 2} open={doorOpen} />
            <Hero key="hero" position={run.position} rotationY={run.rotationY} animation="run" animDistance={run.animDistance * 1.4} face="grin" time={t} />
            <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 0.48, vHop, 5.0 + ease(p) * 0.85)} rotationY={0} walk={ease(p) * 1.6} lean={Math.sin(t * 8) * 0.16} />
            <SquareTownLife t={t} />
          </>
        );
      },
    },
    {
      cue: "1.town",
      cut: 0.95,
      subjects: [heroSub],
      grade: "vibrant-day",
      ...cam.track({
        from: on(PLACE.square, -0.35, 0, 5.4),
        to: on(PLACE.square, -0.35, 0, 2.2),
        sideDist: 4.03,
        side: 1,
        lead: 4.43,
        height: 1.75,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Low 3/4-front tracking shot leading Leo sprinting down the crimson wool carpet past nervous townsfolk.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.45, 0, 5.4), on(PLACE.square, -0.45, 0, 2.2), p);
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.2} face="grin" time={t} />
            <Villager robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 1.65, Math.abs(Math.sin(t * 8)) * 0.22, 4.4)} rotationY={-2.65} lean={-0.18} turn={Math.sin(t * 7) * 0.22} />
            <SquareTownLife t={t + 1} />
          </>
        );
      },
    },

    // 1.hop (2.50s -> split at 1.25s: Wide aerial leap across pads -> Close wobble balance on wool square!)
    {
      cue: "1.hop",
      subjects: [villagerSub("hopperA"), villagerSub("hopperB")],
      ...cam.streetOverview({
        from: on(PLACE.square, -1.5, 0, 9.2),
        to: on(PLACE.square, 1.5, 0, 8.0),
        on: on(PLACE.square, 0, 0.9, 1.8),
        height: 4.6,
        fov: 48,
      }),
      zone: "square",
      look: "overworld-day",
      note: "High crane sweep showing villagers leaping desperately from red wool pad to red wool pad like the stone is lava.",
      stage: (t, { p }) => {
        const hopA = ease(p);
        const arcA = Math.sin(hopA * Math.PI) * 0.58;
        const hopB = ease(ramp(t, Math.max(0.04, wHop * 0.35), 1.05));
        const arcB = Math.sin(hopB * Math.PI) * 0.52;
        return (
          <>
            <Villager key="hopperA" robe={ROBE.brown} scale={ADULT} position={on(PLACE.square, -0.78 + hopA * 0.62, arcA, 1.8)} rotationY={Math.PI / 2} walk={hopA * 1.9} lean={0.22 * Math.sin(t * 9)} />
            <Villager key="hopperB" robe={ROBE.blue} scale={ADULT} position={on(PLACE.square, 0.15 + hopB * 0.62, arcB, 1.8)} rotationY={Math.PI / 2} walk={hopB * 1.8} nod={-0.22 * Math.cos(t * 9)} />
            <SquareTownLife t={t + 2} />
          </>
        );
      },
    },
    {
      cue: "1.hop",
      cut: 1.25,
      subjects: [villagerSub("hopperA"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 1.1, 0.92, 1.85),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Close sweep as the villager lands wobbling on the wool square while Leo jogs toward camera waving.",
      stage: (t, { p }) => {
        const arc = Math.sin(clamp01(p * 1.8) * Math.PI) * 0.42;
        const leoRun = travel(on(PLACE.square, 0.48, 0, 1.0), on(PLACE.square, 0.48, 0, 2.7), p);
        return (
          <>
            <Villager key="hopperA" robe={ROBE.brown} scale={ADULT} position={on(PLACE.square, 1.72, arc, 1.8)} rotationY={-0.45} tilt={Math.sin(t * 14) * 0.24 * (1 - p * 0.5)} lean={0.2 * Math.cos(t * 12)} />
            <Hero key="hero" position={leoRun.position} rotationY={leoRun.rotationY} animation="walk" arms="wave" animDistance={leoRun.animDistance * 1.3} face="grin" time={t} />
            <SquareTownLife t={t + 3} />
          </>
        );
      },
    },

    // 1.baker (2.77s -> split at 1.38s: Baker steps out stall, loaf tumbles onto stone -> Snap-zoom faint!)
    {
      cue: "1.baker",
      subjects: [villagerSub("baker"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 2.5, 0.92, 2.0),
        dist: 7.8,
        distTo: 6.5,
        fromYaw: -24,
        toYaw: 20,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Baker hurries across the wool pad carrying fresh bread when one loaf tumbles off and hits bare cobblestone in a flour puff!",
      stage: (t, { p }) => {
        const fall = ease(ramp(t, 0.18, 0.68));
        const hitStone = t >= 0.64;
        return (
          <>
            <Villager key="baker" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 3.25 - ease(clamp01(p * 1.6)) * 0.35, 0, 1.85)} rotationY={-Math.PI / 2} walk={ease(p) * 0.9} lean={0.28 * fall} nod={0.3 * fall} />
            <BreadLoaf position={on(PLACE.square, 2.9 - fall * 0.4, (1 - fall) * 0.96 + 0.02 + Math.sin(fall * Math.PI) * 0.22, 2.12)} rotationY={fall * 2.8} />
            {hitStone ? <Puffs position={on(PLACE.square, 2.5, 0.08, 2.12)} color="#fffaf0" count={8} spread={0.35} rise={0.4} size={0.14} speed={1.4} /> : null}
            <Hero key="hero" position={on(PLACE.square, 1.75, 0, 2.05)} rotationY={0.55} animation="jump" face="wow" time={t} />
            <SquareTownLife t={t + 4} />
          </>
        );
      },
    },
    {
      cue: "1.baker",
      cut: 1.38,
      subjects: [villagerSub("baker"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 2.55, 0.88, 2.0),
        dist: 6.8,
        distTo: 5.6,
        fromYaw: 26,
        toYaw: -18,
        pitch: 8,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Snap-in reverse angle as the horrified baker keels backward fainting while Leo lunges in to steady him!",
      stage: (t, { p }) => {
        const faint = ease(clamp01(p * 1.7));
        const rush = travel(on(PLACE.square, 1.85, 0, 2.05), on(PLACE.square, 2.38, 0, 1.95), p);
        return (
          <>
            <Villager key="baker" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 3.05 + faint * 0.22, 0, 1.9)} rotationY={-0.45} lean={-0.68 * faint} tilt={0.28 * faint} />
            <BreadLoaf position={on(PLACE.square, 2.5, 0.02, 2.12)} rotationY={2.8} />
            <Hero key="hero" position={rush.position} rotationY={rush.rotationY} animation="run" arms="reach" animDistance={rush.animDistance * 1.3} face="scared" time={t} />
          </>
        );
      },
    },

    // 1.boots (2.90s -> split at 1.45s: Grandpa kneels tying wool around Leo's boots -> Low front sprint across bare stone!)
    {
      cue: "1.boots",
      subjects: [heroSub, villagerSub("grandpa")],
      ...cam.sweep({
        on: on(PLACE.square, -0.25, 0.78, 2.4),
        dist: 6.8,
        distTo: 5.6,
        fromYaw: -26,
        toYaw: 20,
        pitch: 12,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Grandpa leans down wrapping thick white wool around Leo's boots before Leo hops up to test them!",
      stage: (t, { p }) => {
        const hopUp = Math.sin(clamp01((p - 0.45) / 0.55) * Math.PI) * 0.32;
        return (
          <>
            <Villager key="grandpa" robe={ROBE.elder} scale={ADULT} position={on(PLACE.square, 0.28, 0, 2.35)} rotationY={-1.15} lean={0.36 * (1 - p * 0.4)} nod={Math.sin(t * 9) * 0.2} />
            <Hero key="hero" position={on(PLACE.square, -0.65, hopUp, 2.4)} rotationY={0.45 - ease(p) * 0.45} animation={p < 0.45 ? "lookAround" : "cheer"} face="grin" time={t} />
            <Block position={on(PLACE.square, -0.22, 0.14, 2.45)} size={[0.28, 0.24, 0.28]} color="#fbfcff" />
            <SquareTownLife t={t + 5} />
          </>
        );
      },
    },
    {
      cue: "1.boots",
      cut: 1.45,
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.square, -2.2, 0, 3.8),
        to: on(PLACE.square, -2.2, 0, 0.4),
        sideDist: 3.25,
        side: 1,
        lead: 3.58,
        height: 1.35,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Low-angle front-3/4 tracking sprint across bare cobblestone showing Leo's silent fluffy white wool boots!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -2.2, 0, 3.8), on(PLACE.square, -2.2, 0, 0.4), p);
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.25} face="grin" time={t} />
            <SquareTownLife t={t + 6} />
          </>
        );
      },
    },

    // 2.socks (3.10s -> split at 1.55s: Parade of wool-sock chickens trotting -> Leo laughing!)
    {
      cue: "2.socks",
      subjects: [heroSub, { key: "chick1", center: [0, 0.28, 0], size: [0.38, 0.52, 0.42] }],
      ...cam.sweep({
        on: on(PLACE.school, -0.15, 0.65, 1.9),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 20,
        pitch: 13,
        fov: 45,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Sunny schoolyard: three chickens trot briskly past wearing tiny white wool socks while Leo points laughing!",
      stage: (t, { p }) => {
        const strut = ease(p) * 0.9;
        return (
          <>
            <Hero key="hero" position={on(PLACE.school, -0.75, 0, 1.55)} rotationY={0.45} animation="point" face="laugh" time={t} />
            <WoolChicken key="chick1" position={on(PLACE.school, -0.35 + strut, 0, 2.05)} rotationY={Math.PI / 2} walk={strut * 3.2} peck={Math.sin(t * 10) * 0.45} />
            <WoolChicken position={on(PLACE.school, -0.85 + strut * 0.95, 0, 2.48)} rotationY={Math.PI / 2} walk={strut * 3.0} peck={Math.cos(t * 9) * 0.4} />
            <WoolChicken position={on(PLACE.school, -1.25 + strut * 0.9, 0, 1.92)} rotationY={Math.PI / 2} walk={strut * 2.8} peck={Math.sin(t * 11) * 0.38} />
          </>
        );
      },
    },
    {
      cue: "2.socks",
      cut: 1.55,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.school, -0.35, 0.72, 1.8),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 28,
        toYaw: -20,
        pitch: 9,
        fov: 44,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Close reverse sweep as Leo laughs while the wool-sock chickens hop happily around his boots.",
      stage: (t, { p }) => {
        const hopC = Math.abs(Math.sin(t * 9)) * 0.18;
        return (
          <>
            <Hero key="hero" position={on(PLACE.school, -0.55, 0, 1.7)} rotationY={0.25 + ease(p) * 0.35} animation="laugh" face="laugh" time={t} />
            <WoolChicken position={on(PLACE.school, 0.15 + ease(p) * 0.7, hopC, 2.05)} rotationY={Math.PI / 2} walk={ease(p) * 2.6} peck={Math.sin(t * 10) * 0.4} />
          </>
        );
      },
    },

    // 2.school (2.73s -> split at 1.36s: School door opens & kid sneezes ACHOO -> Door slams as kid scurries home!)
    {
      cue: "2.school",
      subjects: [villagerSub("teacher"), kidVillagerSub("sneaker")],
      ...cam.sweep({
        on: on(PLACE.school, 0, 0.88, -3.4),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 24,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Outside the schoolhouse doorway, a student sneezes ACHOO and the strict teacher swings the oak door wide!",
      stage: (t, { p }) => {
        const achoo = jolt(t, Math.min(wSneeze, 0.38), 0.32);
        const doorOpen = ease(clamp01(p * 1.9));
        return (
          <>
            <HingedDoorway position={on(PLACE.school, 0, 0, -4.8)} rotationY={0} open={doorOpen} wallColor="#d2a368" />
            <Villager key="teacher" robe={ROBE.elder} scale={ADULT} position={on(PLACE.school, -0.55, 0, -3.55)} rotationY={0.55} lean={0.24 * doorOpen} nod={0.22 * Math.sin(t * 8)} />
            <Villager key="sneaker" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.school, 0.52, achoo * 0.16, -3.35)} rotationY={-0.35} nod={achoo * 0.95} />
            <Bubble text="ACHOO!" position={on(PLACE.school, 0.55, 1.72, -3.3)} scale={0.72 * pop(t, 0.12)} />
          </>
        );
      },
    },
    {
      cue: "2.school",
      cut: 1.36,
      subjects: [kidVillagerSub("sneaker")],
      ...cam.track({
        from: on(PLACE.school, 0.35, 0, -2.8),
        to: on(PLACE.school, 0.35, 0, 0.2),
        sideDist: 3.77,
        side: 1,
        lead: 4.15,
        height: 1.55,
        fov: 45,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Front-3/4 tracking shot as the sneezing kid scurries straight home down the red carpet while the school door slams shut behind him!",
      stage: (t, { p }) => {
        const d = ease(p) * 3.0;
        const slamShut = 1 - ease(clamp01(p * 2.2));
        return (
          <>
            <HingedDoorway position={on(PLACE.school, 0, 0, -4.8)} rotationY={0} open={slamShut} wallColor="#d2a368" />
            <Villager robe={ROBE.elder} scale={ADULT} position={on(PLACE.school, -0.45, 0, -3.6)} rotationY={0} lean={0.18} />
            <Villager key="sneaker" robe={ROBE.friend} kid scale={CHILD} position={on(PLACE.school, 0.35, 0, -2.8 + d)} rotationY={0} walk={d * 1.4} lean={0.2} />
          </>
        );
      },
    },

    // 2.trip (2.13s -> split at 1.06s: Leo runs & trips on rolled rug edge -> Snap-zoom shock face!)
    {
      cue: "2.trip",
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.school, -0.45, 0, -0.6),
        to: on(PLACE.school, -0.45, 0, 1.6),
        sideDist: 3.64,
        side: -1,
        lead: 4.00,
        height: 1.55,
        fov: 45,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Leo sprints down the school carpet, catches his toe on a rolled rug edge, and stumbles forward!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.school, -0.55, 0, -0.6), on(PLACE.school, -0.55, 0, 1.6), p);
        const tripArc = Math.sin(clamp01((p - 0.45) / 0.55) * Math.PI) * 0.26;
        return (
          <>
            <Block position={on(PLACE.school, -0.55, 0.04, 0.85)} size={[0.75, 0.08, 0.16]} color="#a61e1e" />
            <Hero key="hero" position={[w.position[0], tripArc, w.position[2]]} rotationY={w.rotationY} animation={p > 0.5 ? "stagger" : "run"} animDistance={w.animDistance * 1.3} face={p > 0.5 ? "ouch" : "grin"} time={t} />
            <Villager robe={ROBE.red} kid scale={CHILD} position={on(PLACE.school, 0.58, 0, 1.55)} rotationY={-0.55} lean={-0.22 * ease(p)} />
          </>
        );
      },
    },
    {
      cue: "2.trip",
      cut: 1.06,
      subjects: [heroSub, kidVillagerSub("kidA")],
      ...cam.sweep({
        on: on(PLACE.school, 0, 0.78, 1.65),
        dist: 6.6,
        distTo: 5.5,
        fromYaw: 24,
        toYaw: -18,
        pitch: 8,
        fov: 45,
      }),
      zone: "school",
      look: "overworld-day",
      note: "Snap punch-in on Leo's embarrassed face as schoolmates jump back shushing him.",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.school, -0.52, 0, 1.65)} rotationY={0.35 - ease(p) * 0.25} animation="shrug" face="ouch" time={t} />
          <Villager key="kidA" robe={ROBE.red} kid scale={CHILD} position={on(PLACE.school, 0.55, 0, 1.65)} rotationY={-0.55} turn={Math.sin(t * 9) * 0.2} lean={-0.18} />
          <Bubble text="SHHH!" dark position={on(PLACE.school, 0.55, 1.68, 1.65)} scale={0.62 * pop(t, 0.06)} />
        </>
      ),
    },

    // 2.toy (2.27s -> split at 1.13s: Leo swings wooden sword in vertical plane -> Sword slips into well!)
    {
      cue: "2.toy",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -1.35, 0.82, -2.85),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -28,
        toYaw: 18,
        pitch: 12,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Young Leo excitedly swings his carved wooden sword (vertical plane!) beside the stone well before it slips!",
      stage: (t, { p }) => {
        const released = p >= 0.68;
        const slip = clamp01((p - 0.68) / 0.32);
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -1.35, 0, -2.85)}
              rotationY={turnAngle(0.35, 0.85, p)}
              animation={released ? "reach" : "cheer"}
              face={released ? "wow" : "grin"}
              time={t}
            >
              {!released ? <HeldWoodenSword /> : null}
            </Hero>
            {released ? (
              <WoodenSwordProp
                position={on(PLACE.square, -0.82 + slip * 0.55, 1.18 - slip * 0.35, -3.45 - slip * 0.55)}
                rotation={[slip * 1.4, 0.6, 0]}
                scale={0.95}
              />
            ) : null}
          </>
        );
      },
    },
    {
      cue: "2.toy",
      cut: 1.13,
      subjects: [heroSub],
      ...cam.crane({
        on: on(PLACE.square, -1.15, 0.78, -3.05),
        dist: 6.4,
        toDist: 5.3,
        yaw: 22,
        fromPitch: 24,
        toPitch: 12,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-day",
      note: "High crane over the well rim as the wooden sword tumbles down into the dark shaft while Leo reaches out!",
      stage: (t, { p }) => {
        const drop = ease(clamp01(p * 1.45));
        return (
          <>
            <Hero key="hero" position={on(PLACE.square, -1.35, 0, -2.85)} rotationY={0.85} animation="reach" face="wow" time={t} />
            <WoodenSwordProp
              position={on(PLACE.square, -0.15, 0.92 - drop * 1.35, -4.35)}
              rotation={[1.4 + drop * 2.4, 0.6, 0]}
              scale={0.92 * (1 - drop * 0.45)}
            />
          </>
        );
      },
    },

    // 2.left (1.27s) — Elder rushes in and leads sad Leo back onto the red carpet!
    {
      cue: "2.left",
      subjects: [heroSub, villagerSub("elder1")],
      ...cam.sweep({
        on: on(PLACE.square, -0.25, 0.88, -1.8),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: 24,
        toYaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Elder villager hurries in shaking his head firmly and pulls sad Leo back onto the red wool carpet.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.88, 0, -2.4), on(PLACE.square, -0.45, 0, -1.2), p);
        const eWalk = travel(on(PLACE.square, 0.22, 0, -2.1), on(PLACE.square, 0.25, 0, -1.1), p);
        return (
          <>
            <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.3} face="sad" headYaw={0.35} time={t} />
            <Villager key="elder1" robe={ROBE.elder} scale={ADULT} position={eWalk.position} rotationY={eWalk.rotationY} walk={eWalk.animDistance * 1.3} turn={Math.sin(t * 10) * 0.3} />
            <SquareTownLife t={t + 7} />
          </>
        );
      },
    },

    // 2.snow (3.30s -> split at 1.65s: Elders lifting & packing snow blocks -> Leo touching cold snow!)
    {
      cue: "2.snow",
      subjects: [villagerSub("elderA"), villagerSub("elderB")],
      ...cam.sweep({
        on: on(PLACE.square, -3.55, 0.88, -1.75),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: 38,
        toYaw: -8,
        pitch: 12,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Planted setup: two blacksmith/elder villagers carry and pack crisp white snow blocks into the oak trough.",
      stage: (t, { p }) => {
        const placeK = ease(clamp01(p * 1.5));
        return (
          <>
            <Villager key="elderA" robe={ROBE.smith} scale={ADULT} position={on(PLACE.square, -3.45, 0, -1.25)} rotationY={-0.75} lean={0.28 * placeK} nod={0.2 * Math.sin(t * 7)} />
            <Villager key="elderB" robe={ROBE.brown} scale={ADULT} position={on(PLACE.square, -3.25, 0, -2.25)} rotationY={-1.05} nod={0.22 * Math.sin(t * 8)} />
            <Block position={on(PLACE.square, -4.35 - placeK * 0.35, 1.18 - placeK * 0.36, -1.65)} size={[0.38, 0.38, 0.38]} color="#f8fbff" />
            {placeK > 0.85 ? <Puffs position={on(PLACE.square, -4.7, 0.88, -1.65)} color="#ffffff" count={6} spread={0.3} rise={0.28} size={0.11} speed={1.3} /> : null}
          </>
        );
      },
    },
    {
      cue: "2.snow",
      cut: 1.65,
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -3.55, 0.78, -1.65),
        dist: 5.0,
        distTo: 4.0,
        fromYaw: -24,
        toYaw: 28,
        pitch: 11,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Close sweep as curious Leo leans toward the oak trough patting the cold white snow!",
      stage: (t, { p }) => {
        const reachK = Math.sin(clamp01(p * 1.3) * Math.PI * 0.75);
        return (
          <Hero key="hero" position={on(PLACE.square, -3.55, 0, -1.65)} rotationY={-1.15} pose={physicalGrabPose(reachK * 0.65, false)} face="wow" time={t} />
        );
      },
    },

    // 3.rule (2.70s -> split at 1.35s: Huddled whispering villagers -> Leo creeping toward well!)
    {
      cue: "3.rule",
      subjects: [villagerSub("w1"), villagerSub("w2"), heroSub],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.88, 2.35),
        dist: 8.0,
        distTo: 6.7,
        fromYaw: -26,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Whispering townsfolk lean close warning Leo about the sleeping monster beneath the cobblestones.",
      stage: (t, { p }) => (
        <>
          <Villager key="w1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, -0.78, 0, 2.1)} rotationY={0.55} lean={0.22} turn={0.22 + Math.sin(t * 8) * 0.16} />
          <Villager key="w2" robe={ROBE.white} scale={ADULT} position={on(PLACE.square, 0.78, 0, 2.15)} rotationY={-0.55} lean={0.22} nod={Math.sin(t * 7.5) * 0.18} />
          <Hero key="hero" position={on(PLACE.square, 0, 0, 2.95)} rotationY={turnAngle(-0.3, 0.3, p)} animation="lookAround" face="uneasy" time={t} />
          <SquareTownLife t={t + 8} />
        </>
      ),
    },
    {
      cue: "3.rule",
      cut: 1.35,
      subjects: [heroSub],
      ...cam.track({
        from: on(PLACE.square, -0.85, 0, 1.2),
        to: on(PLACE.square, -0.85, 0, -2.2),
        sideDist: 3.51,
        side: -1,
        lead: 3.86,
        height: 1.65,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Front-3/4 tracking shot (seeing Leo's fearful eyes!) as he tiptoes cautiously toward the stone well.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.85, 0, 1.2), on(PLACE.square, -0.85, 0, -2.2), p);
        return (
          <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="creep" animDistance={w.animDistance * 1.35} face="fear" time={t} />
        );
      },
    },

    // 3.sensor (3.10s -> split at 1.55s: Plunging crane into glowing cyan well -> Tight sculk tendril pulse!)
    {
      cue: "3.sensor",
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }, heroSub],
      ...cam.crane({
        on: on(PLACE.square, -0.52, 0.72, -3.75),
        dist: 8.2,
        toDist: 7.0,
        yaw: 12,
        fromPitch: 30,
        toPitch: 12,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Plunging crane into the open stone well as glowing cyan sculk tendrils twitch and flare!",
      stage: (t) => {
        const pulseAmt = ease(ramp(t, Math.max(0.06, wTwitched * 0.35), wTwitched + 0.5));
        return (
          <>
            <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.36 + Math.sin(t * 7) * 0.03, -4.6)} active={0.5 + pulseAmt * 0.5} rings={0.25 + pulseAmt * 0.6} t={t} />
            <Hero key="hero" position={on(PLACE.square, -1.02, 0, -2.85)} rotationY={0.45} animation="cower" face="fear" time={t} />
          </>
        );
      },
    },
    {
      cue: "3.sensor",
      cut: 1.55,
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.65, -4.6),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -32,
        toYaw: 24,
        pitch: 19,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Fast 56-degree close orbit around the pulsing cyan acoustic rings inside the well shaft.",
      stage: (t, { p }) => (
        <SculkPulse key="sensor" position={on(PLACE.square, 0, 0.38, -4.6)} active={1} rings={0.25 + ease(p) * 0.7} t={t} />
      ),
    },

    // 3.thought (2.57s -> split at 1.28s: Leo backs onto carpet glancing back -> Wide town suspense!)
    {
      cue: "3.thought",
      subjects: [heroSub],
      ...cam.sweep({
        on: on(PLACE.square, -0.2, 0.78, 0.8),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: -28,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Close front sweep as Leo steps back onto the red wool carpet glancing nervously over his shoulder.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.square, -0.35, 0, 0.1), on(PLACE.square, -0.1, 0, 1.3), p);
        return (
          <Hero key="hero" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.25} headYaw={0.45 * Math.sin(t * 5)} face="uneasy" time={t} />
        );
      },
    },
    {
      cue: "3.thought",
      cut: 1.28,
      subjects: [heroSub, villagerSub("v1")],
      ...cam.sweep({
        on: on(PLACE.square, 0, 0.88, 1.8),
        dist: 7.8,
        distTo: 6.5,
        fromYaw: 26,
        toYaw: -20,
        pitch: 11,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-day",
      note: "Wide reverse sweep across the village square with townsfolk hurrying along the red carpet.",
      stage: (t, { p }) => (
        <>
          <Hero key="hero" position={on(PLACE.square, -0.55, 0, 1.9)} rotationY={0.2 + ease(p) * 0.25} animation="talk" face="sad" time={t} />
          <Villager key="v1" robe={ROBE.farmer} scale={ADULT} position={on(PLACE.square, 0.72, 0, 1.75)} rotationY={-0.35} lean={-0.16} turn={Math.sin(t * 7) * 0.18} />
          <SquareTownLife t={t + 9} />
        </>
      ),
    },

    // 3.wrong (1.67s) — Punchy dolly-zoom reveal on Leo's eyes ("We were wrong.")!
    {
      cue: "3.wrong",
      subjects: [heroSub],
      ...cam.dollyZoom({
        on: on(PLACE.square, 0, 0.78, 1.9),
        dist: 5.4,
        to: 3.9,
        fov: 38,
        yaw: -14,
        pitch: 6,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Dramatic dolly-zoom into Leo's determined face as golden sunset hits the village.",
      stage: (t, { p }) => (
        <Hero key="hero" position={on(PLACE.square, 0, 0, 1.9)} rotationY={turnAngle(-0.18, 0.14, p)} animation="talk" face="brave" time={t} />
      ),
    },
  ],
});
