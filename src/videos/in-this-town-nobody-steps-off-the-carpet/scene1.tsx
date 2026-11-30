import {
  ADULT,
  Block,
  BreadLoaf,
  Bubble,
  CHILD,
  Hero,
  PLACE,
  ROBE,
  SculkPulse,
  Villager,
  WoodenSwordProp,
  WoolChicken,
  cam,
  ease,
  heroSub,
  jolt,
  kidVillagerSub,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  villagerSub,
  wordAt,
} from "./kit";

const wOff = wordAt("1.town", "off");
const wHop = wordAt("1.hop", "hop");
const wDrop = wordAt("1.baker", "dropped");
const wBoots = wordAt("1.boots", "boots");
const wSocks = wordAt("2.socks", "socks");
const wSneeze = wordAt("2.school", "sneeze");
const wTrip = wordAt("2.trip", "trip");
const wDropped = wordAt("2.toy", "dropped");
const wSnow = wordAt("2.snow", "snow");
const wTwitched = wordAt("3.sensor", "twitched");
const wWrong = wordAt("3.wrong", "wrong");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Red Wool Carpet Rule",
  shots: [
    {
      cue: "1.town",
      subjects: [heroSub, villagerSub("v1")],
      grade: "vibrant-day",
      ...cam.push({
        on: on(PLACE.square, -0.15, 0.9, 2.2),
        dist: 6.8,
        to: 6.0,
        yaw: -16,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      note: "Bright sunlit Frame-0 hook: Leo walks smoothly in wool boots beside a villager balancing carefully on the red wool carpet.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.2;
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -0.68, 0, 1.5 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face={t >= wOff ? "grin" : "smile"}
              headYaw={Math.sin(t * 3.5) * 0.14}
              time={t}
            />
            <Villager
              key="v1"
              robe={ROBE.farmer}
              scale={ADULT}
              position={on(PLACE.square, 0.42, 0.06, 2.2)}
              rotationY={-0.25}
              lean={Math.sin(t * 5.2) * 0.12}
              turn={-0.3 + Math.sin(t * 3) * 0.12}
              hmm={0.6}
            />
          </>
        );
      },
    },
    {
      cue: "1.hop",
      subjects: [villagerSub("hopperA"), villagerSub("hopperB")],
      ...cam.orbit({
        on: on(PLACE.square, 0.0, 0.98, 1.8),
        dist: 7.4,
        distTo: 6.6,
        yaw: 24,
        yawTo: 8,
        pitch: 13,
        fov: 46,
      }),
      zone: "square",
      note: "Side-front orbit showing two neighbors hopping from red wool pad to red wool pad like the floor is lava.",
      stage: (t, { p }) => {
        const hopA = ease(p);
        const arcA = Math.sin(hopA * Math.PI) * 0.42;
        const hopB = ease(ramp(t, Math.max(0.1, wHop * 0.5), 1.6));
        const arcB = Math.sin(hopB * Math.PI) * 0.38;
        return (
          <>
            <Villager
              key="hopperA"
              robe={ROBE.brown}
              scale={ADULT}
              position={on(PLACE.square, -0.85 + hopA * 0.75, 0.06 + arcA, 1.55)}
              rotationY={Math.PI / 2}
              walk={hopA * 0.75}
              lean={0.14 * Math.sin(t * 6)}
            />
            <Villager
              key="hopperB"
              robe={ROBE.blue}
              scale={ADULT}
              position={on(PLACE.square, 0.25 + hopB * 0.65, 0.06 + arcB, 2.15)}
              rotationY={Math.PI / 2}
              walk={hopB * 0.65}
              nod={-0.15 * Math.cos(t * 5)}
            />
          </>
        );
      },
    },
    {
      cue: "1.baker",
      subjects: [villagerSub("baker"), heroSub],
      ...cam.push({
        on: on(PLACE.square, 2.55, 0.9, 2.0),
        dist: 6.8,
        to: 6.0,
        yaw: -18,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      note: "Baker drops a warm loaf onto bare cobblestone and tips backward in dramatic panic while Leo watches.",
      stage: (t) => {
        const fall = ease(ramp(t, wDrop, wDrop + 0.38));
        const faint = ease(ramp(t, wDrop + 0.22, wDrop + 0.78));
        return (
          <>
            <Villager
              key="baker"
              robe={ROBE.white}
              scale={ADULT}
              position={on(PLACE.square, 3.1, 0.06, 1.85)}
              rotationY={-0.35}
              lean={-0.52 * faint}
              tilt={0.2 * faint}
              nod={0.25 * (1 - faint)}
            />
            <BreadLoaf
              position={on(PLACE.square, 2.55, 0.95 * (1 - fall) + 0.02, 2.15)}
              rotationY={fall * 1.6}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, 1.95, 0, 2.1)}
              rotationY={0.45}
              animation={t >= wDrop ? "scared" : "talk"}
              face={t >= wDrop ? "wow" : "smile"}
              headYaw={0.2 * Math.sin(t * 4)}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "1.boots",
      subjects: [heroSub],
      ...cam.front({
        actor: on(PLACE.square, -0.9, 0, 3.0),
        facing: 0,
        height: 0.78,
        dist: 4.5,
        to: 3.8,
        side: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "square",
      note: "Close 3/4 push on Leo marching proudly across bare stone showing off Grandpa's thick white wool-wrapped boots.",
      stage: (t, { p }) => {
        const step = ease(p) * 1.2;
        return (
          <Hero
            key="hero"
            position={on(PLACE.square, -0.9, 0, 2.3 + step)}
            rotationY={0}
            animation="walk"
            animDistance={step}
            face={t >= wBoots ? "grin" : "smile"}
            headYaw={Math.sin(t * 4) * 0.15}
            time={t}
          />
        );
      },
    },
    {
      cue: "2.socks",
      subjects: [heroSub, { key: "chick1", center: [0, 0.28, 0], size: [0.38, 0.52, 0.42] }],
      ...cam.orbit({
        on: on(PLACE.school, -0.3, 0.68, 1.85),
        dist: 6.2,
        distTo: 5.5,
        yaw: -24,
        yawTo: -8,
        pitch: 12,
        fov: 45,
      }),
      zone: "school",
      note: "Sunny lawn sight-gag: village chickens strut past in tiny white wool socks while Leo laughs.",
      stage: (t, { p }) => {
        const strut = ease(p) * 0.52;
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.school, -0.78, 0, 1.6)}
              rotationY={0.45}
              animation="laugh"
              face={t >= wSocks ? "laugh" : "grin"}
              headPitch={0.2}
              headYaw={Math.sin(t * 4) * 0.14}
              time={t}
            />
            <WoolChicken
              key="chick1"
              position={on(PLACE.school, -0.35 + strut, 0, 2.08)}
              rotationY={Math.PI / 2}
              walk={strut * 2.4}
              peck={Math.sin(t * 6) * 0.4}
            />
            <WoolChicken
              position={on(PLACE.school, -0.58 + strut * 0.85, 0, 2.52)}
              rotationY={Math.PI / 2}
              walk={strut * 2.0}
              peck={Math.cos(t * 5) * 0.35}
            />
          </>
        );
      },
    },
    {
      cue: "2.school",
      subjects: [villagerSub("teacher"), kidVillagerSub("sneaker")],
      ...cam.push({
        on: on(PLACE.school, 0.1, 0.88, -2.0),
        dist: 6.8,
        to: 6.0,
        yaw: 16,
        pitch: 9,
        fov: 46,
      }),
      zone: "school",
      note: "Outside the schoolhouse, one kid villager sneezes and the strict teacher leans forward sending him straight home.",
      stage: (t, { p }) => {
        const achoo = jolt(t, wSneeze, 0.35);
        const sent = ease(p) * 0.65;
        return (
          <>
            <Villager
              key="teacher"
              robe={ROBE.elder}
              scale={ADULT}
              position={on(PLACE.school, -0.55, 0.06, -2.15)}
              rotationY={0.45}
              lean={0.22 * sent}
              nod={0.18 * Math.sin(t * 5)}
            />
            <Villager
              key="sneaker"
              robe={ROBE.friend}
              kid
              scale={CHILD}
              position={on(PLACE.school, 0.45 + sent * 0.45, 0.06, -1.9 + sent * 0.55)}
              rotationY={Math.atan2(0.45, 0.55)}
              walk={sent * 0.71}
              nod={achoo * 0.8}
            />
            {t >= wSneeze ? (
              <Bubble
                text="ACHOO!"
                position={on(PLACE.school, 0.55, 1.75, -1.8)}
                rotationY={0.25}
                scale={0.75 * pop(t, wSneeze)}
              />
            ) : null}
          </>
        );
      },
    },
    {
      cue: "2.trip",
      subjects: [heroSub, kidVillagerSub("kidA"), kidVillagerSub("kidB")],
      ...cam.push({
        on: on(PLACE.school, 0.15, 0.82, 1.25),
        dist: 7.2,
        to: 6.4,
        yaw: -16,
        pitch: 10,
        fov: 46,
      }),
      zone: "school",
      note: "Leo stumbles forward while two school kids step back on the red carpet calling him Loud Feet.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.9;
        const stumble = jolt(t, wTrip, 0.3);
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.school, -0.68, 0, 0.75 + w)}
              rotationY={0.1}
              animation="walk"
              animDistance={w}
              face={t >= wTrip ? "ouch" : "uneasy"}
              headPitch={0.25 * stumble}
              time={t}
            />
            <Villager
              key="kidA"
              robe={ROBE.red}
              kid
              scale={CHILD}
              position={on(PLACE.school, 0.35, 0.06, 1.4)}
              rotationY={-0.45}
              lean={-0.18 * ease(ramp(t, wTrip, wTrip + 0.4))}
              turn={-0.25 + Math.sin(t * 4) * 0.1}
            />
            <Villager
              key="kidB"
              robe={ROBE.blue}
              kid
              scale={CHILD}
              position={on(PLACE.school, 0.95, 0.06, 1.15)}
              rotationY={-0.55}
              nod={0.16 * Math.sin(t * 6)}
            />
          </>
        );
      },
    },
    {
      cue: "2.toy",
      subjects: [heroSub],
      ...cam.orbit({
        on: on(PLACE.square, -0.85, 0.82, -3.35),
        dist: 5.4,
        distTo: 4.7,
        yaw: -28,
        yawTo: -10,
        pitch: 14,
        fov: 45,
      }),
      zone: "square",
      note: "Planted memory at the open village well: young Leo reaches out as his carved wooden sword slips over the stone rim.",
      stage: (t) => {
        const drop = ease(ramp(t, wDropped, wDropped + 0.65));
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -1.15, 0, -3.2)}
              rotationY={0.85}
              animation="reach"
              face={t >= wDropped ? "wow" : "uneasy"}
              headPitch={0.28 * drop}
              time={t}
            />
            <WoodenSwordProp
              position={on(PLACE.square, -0.35, 1.32 - drop * 1.2, -4.15)}
              rotation={[drop * 2.1, 0.4, 0.6]}
              scale={0.95 * (1 - drop * 0.45)}
            />
          </>
        );
      },
    },
    {
      cue: "2.left",
      subjects: [heroSub, villagerSub("elder1")],
      ...cam.push({
        on: on(PLACE.square, -0.45, 0.88, -2.35),
        dist: 6.6,
        to: 5.8,
        yaw: 20,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      note: "An elder villager shakes his head firmly and leads sad Leo back onto the red wool carpet away from the well.",
      stage: (t, { p }) => {
        const pull = ease(p) * 0.75;
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -1.05 + pull * 0.45, 0, -2.7 + pull * 0.55)}
              rotationY={Math.atan2(0.45, 0.55)}
              animation="walk"
              animDistance={Math.hypot(pull * 0.45, pull * 0.55)}
              face="frown"
              headYaw={Math.sin(t * 3) * 0.12}
              time={t}
            />
            <Villager
              key="elder1"
              robe={ROBE.elder}
              scale={ADULT}
              position={on(PLACE.square, 0.15, 0.06, -2.1)}
              rotationY={-0.55}
              turn={Math.sin(t * 7) * 0.28}
              lean={0.1}
            />
          </>
        );
      },
    },
    {
      cue: "2.snow",
      subjects: [villagerSub("elderA"), villagerSub("elderB")],
      ...cam.push({
        on: on(PLACE.square, -3.55, 0.92, -1.75),
        dist: 6.8,
        to: 6.0,
        yaw: 32,
        pitch: 12,
        fov: 46,
      }),
      zone: "square",
      note: "Planted setup: two elders stack fresh white snow blocks into the oak trough beside the square.",
      stage: (t) => {
        const lift = ease(ramp(t, 0.05, Math.max(0.55, wSnow + 0.35)));
        return (
          <>
            <Villager
              key="elderA"
              robe={ROBE.smith}
              scale={ADULT}
              position={on(PLACE.square, -3.75, 0, -1.25)}
              rotationY={-0.65}
              lean={0.22 * lift}
              nod={0.18 * Math.sin(t * 4)}
            />
            <Villager
              key="elderB"
              robe={ROBE.brown}
              scale={ADULT}
              position={on(PLACE.square, -3.25, 0, -2.25)}
              rotationY={-1.05}
              turn={0.18 * Math.cos(t * 4)}
            />
            <Block
              position={on(PLACE.square, -4.55, 0.95 + (1 - lift) * 0.35, -1.65)}
              size={[0.42, 0.42, 0.42]}
              color="#f8fbff"
            />
          </>
        );
      },
    },
    {
      cue: "3.rule",
      subjects: [villagerSub("w1"), villagerSub("w2"), heroSub],
      ...cam.orbit({
        on: on(PLACE.square, 0, 0.92, 2.35),
        dist: 6.9,
        distTo: 6.1,
        yaw: -24,
        yawTo: -8,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      note: "Three-shot on the wool carpet: two neighbors lean together whispering about the monster under the cobble while Leo listens.",
      stage: (t) => (
        <>
          <Villager
            key="w1"
            robe={ROBE.farmer}
            scale={ADULT}
            position={on(PLACE.square, -0.78, 0.06, 2.1)}
            rotationY={0.5}
            lean={0.14}
            turn={0.2 + Math.sin(t * 5) * 0.12}
          />
          <Villager
            key="w2"
            robe={ROBE.white}
            scale={ADULT}
            position={on(PLACE.square, 0.78, 0.06, 2.15)}
            rotationY={-0.5}
            lean={0.14}
            nod={Math.sin(t * 4.5) * 0.14}
          />
          <Hero
            key="hero"
            position={on(PLACE.square, 0, 0.06, 2.95)}
            rotationY={0}
            animation="scared"
            face="uneasy"
            headYaw={Math.sin(t * 3.5) * 0.22}
            time={t}
          />
        </>
      ),
    },
    {
      cue: "3.sensor",
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }, heroSub],
      ...cam.crane({
        on: on(PLACE.square, -0.45, 0.72, -3.95),
        dist: 6.6,
        toDist: 5.8,
        yaw: 16,
        fromPitch: 24,
        toPitch: 15,
        fov: 46,
      }),
      zone: "square",
      note: "High crane peering into the open stone well where glowing cyan sculk tendrils twitch at the slightest sound.",
      stage: (t) => {
        const pulse = ease(ramp(t, Math.max(0.08, wTwitched - 0.15), wTwitched + 0.55));
        return (
          <>
            <SculkPulse
              key="sensor"
              position={on(PLACE.square, 0, 0.36 + Math.sin(t * 5) * 0.02, -4.6)}
              active={0.35 + pulse * 0.65}
              rings={0.15 + pulse * 0.55}
              t={t}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.92, 0, -3.35)}
              rotationY={0.55}
              animation="cower"
              face="fear"
              headPitch={0.18 + Math.sin(t * 4) * 0.06}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "3.thought",
      subjects: [heroSub],
      ...cam.front({
        actor: on(PLACE.square, 0, 0.06, 1.4),
        facing: 0,
        height: 0.78,
        dist: 4.5,
        to: 3.8,
        side: -22,
        pitch: 7,
        fov: 43,
      }),
      zone: "square",
      note: "Intimate 3/4 portrait push on Leo glancing nervously back toward the dark well behind him.",
      stage: (t) => (
        <Hero
          key="hero"
          position={on(PLACE.square, 0, 0.06, 1.4)}
          rotationY={0}
          animation="talk"
          face="uneasy"
          headYaw={-0.28 + Math.sin(t * 3.2) * 0.14}
          time={t}
        />
      ),
    },
    {
      cue: "3.wrong",
      subjects: [heroSub],
      ...cam.orbit({
        on: on(PLACE.square, 0, 0.78, 1.4),
        dist: 4.4,
        distTo: 3.8,
        yaw: 26,
        yawTo: 8,
        pitch: 6,
        fov: 43,
      }),
      zone: "square",
      note: "Tight reverse orbit on Leo's determined eyes as the open-loop realization lands on 'more wrong'.",
      stage: (t) => (
        <Hero
          key="hero"
          position={on(PLACE.square, 0, 0.06, 1.4)}
          rotationY={0.12}
          animation="shrug"
          face={t >= wWrong ? "brave" : "wow"}
          headYaw={Math.sin(t * 4) * 0.1}
          time={t}
        />
      ),
    },
  ],
});
