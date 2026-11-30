import {
  ADULT,
  Block,
  Bubble,
  CHILD,
  Hero,
  PLACE,
  ROBE,
  Raider,
  SculkPulse,
  SnowballOrb,
  Villager,
  WardenGiant,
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
  villagerSub,
  wardenSub,
  wordAt,
} from "./kit";

const wSlam = wordAt("4.iron", "slammed");
const wKick = wordAt("4.laugh", "kicked");
const wShout = wordAt("4.mock", "shouted");
const wRings = wordAt("4.stomp", "rings");
const wShriek = wordAt("4.shriek", "shrieks");
const wHorns = wordAt("4.climb", "horns");
const wSnap = wordAt("4.snap", "snapped");
const wBlind = wordAt("5.fact", "blind");
const wScoop = wordAt("5.grab", "scooped");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Iron Boots Wake the Deep Dark",
  shots: [
    {
      cue: "4.dusk",
      subjects: [raiderSub("r1"), raiderSub("r2")],
      grade: "warm-sunset",
      ...cam.truck({
        on: on(PLACE.hill, 0, 1.0, -4.4),
        by: [0, 0, 2.4],
        dist: 7.0,
        yaw: -14,
        pitch: 11,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      note: "Four armored raiders march south through the stone village gate toward the camera in golden-hour sun.",
      stage: (t, { p }) => {
        const m = ease(p) * 2.4;
        return (
          <>
            <Raider
              key="r1"
              chief
              position={on(PLACE.hill, -0.62, 0, -4.4 + m)}
              rotationY={0}
              animation="walk"
              animDistance={m}
              face="angry"
              time={t}
            />
            <Raider
              key="r2"
              position={on(PLACE.hill, 0.65, 0, -4.65 + m)}
              rotationY={0}
              animation="walk"
              animDistance={m}
              face="angry"
              time={t}
            />
            <Raider
              position={on(PLACE.hill, -1.35, 0, -5.6 + m)}
              rotationY={0}
              animation="walk"
              animDistance={m}
              face="smug"
              time={t}
            />
            <Raider
              position={on(PLACE.hill, 1.35, 0, -5.8 + m)}
              rotationY={0}
              animation="walk"
              animDistance={m}
              face="smug"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.iron",
      subjects: [raiderSub("r1"), raiderSub("r2")],
      ...cam.truck({
        on: on(PLACE.hill, 0, 0.92, 0.2),
        by: [0, 0, 1.8],
        dist: 6.8,
        yaw: 24,
        pitch: 10,
        fov: 46,
      }),
      zone: "hill",
      look: "overworld-golden",
      note: "Side-front tracking shot on heavy iron greaves slamming across the bare cobblestone road past the gate.",
      stage: (t, { p }) => {
        const m = ease(p) * 1.8;
        const thud = jolt(t, wSlam, 0.22);
        return (
          <>
            <Raider
              key="r1"
              chief
              position={on(PLACE.hill, -0.55, thud * 0.06, 0.1 + m)}
              rotationY={0}
              animation="walk"
              animDistance={m}
              face="angry"
              time={t}
            />
            <Raider
              key="r2"
              position={on(PLACE.hill, 0.58, 0, -0.15 + m)}
              rotationY={0}
              animation="walk"
              animDistance={m}
              face="smug"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.laugh",
      subjects: [raiderSub("chief")],
      ...cam.front({
        actor: on(PLACE.square, 0.2, 0, 2.2),
        facing: 0,
        height: 0.92,
        dist: 5.0,
        to: 4.3,
        side: -20,
        pitch: 9,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Raider captain laughs and kicks a red wool carpet square flying across the cobblestone.",
      stage: (t) => {
        const kick = ease(ramp(t, wKick, wKick + 0.55));
        return (
          <>
            <Raider
              key="chief"
              chief
              position={on(PLACE.square, 0.2, 0, 2.2)}
              rotationY={0}
              animation={t < wKick ? "laugh" : "push"}
              face="smug"
              headYaw={Math.sin(t * 5) * 0.14}
              time={t}
            />
            <Block
              position={on(PLACE.square, 0.5 + kick * 1.45, 0.08 + Math.sin(kick * Math.PI) * 0.45, 3.0 + kick * 0.5)}
              rotation={[kick * 0.9, kick * 1.2, kick * 0.6]}
              size={[0.95, 0.06, 0.95]}
              color="#c92a2a"
            />
          </>
        );
      },
    },
    {
      cue: "4.mock",
      subjects: [raiderSub("chief"), villagerSub("v1")],
      ...cam.push({
        on: on(PLACE.square, 0.05, 0.92, 2.1),
        dist: 7.0,
        to: 6.2,
        yaw: 16,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Two-shot: Raider captain jeers at cowering villagers huddled on the red wool runner.",
      stage: (t) => (
        <>
          <Raider
            key="chief"
            chief
            position={on(PLACE.square, -0.72, 0, 2.0)}
            rotationY={0.45}
            animation="talk"
            face="smug"
            headYaw={Math.sin(t * 5) * 0.16}
            time={t}
          />
          <Villager
            key="v1"
            robe={ROBE.farmer}
            scale={ADULT}
            position={on(PLACE.square, 0.82, 0.06, 2.2)}
            rotationY={-0.55}
            lean={-0.2}
            turn={Math.sin(t * 6) * 0.16}
          />
          {t >= wShout - 0.15 ? (
            <Bubble
              text="COWARDS!"
              position={on(PLACE.square, -0.65, 2.25, 2.0)}
              rotationY={0.2}
              scale={0.78 * pop(t, Math.max(0.05, wShout - 0.15))}
            />
          ) : null}
        </>
      ),
    },
    {
      cue: "4.stomp",
      subjects: [raiderSub("chief"), { key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }],
      ...cam.push({
        on: on(PLACE.square, -0.45, 0.78, -3.55),
        dist: 7.2,
        to: 6.4,
        yaw: -22,
        pitch: 16,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "High 3/4 view: every heavy iron boot stomp sends bright cyan vibration rings straight into the open well.",
      stage: (t) => {
        const ring = ease(ramp(t, Math.max(0.05, wRings - 0.25), wRings + 0.65));
        return (
          <>
            <Raider
              key="chief"
              chief
              position={on(PLACE.square, -0.95, 0, -2.65)}
              rotationY={0.35}
              animation="jump"
              face="smug"
              time={t}
            />
            <SculkPulse
              key="sensor"
              position={on(PLACE.square, 0, 0.38, -4.6)}
              active={0.95}
              rings={0.18 + ring * 0.8}
              t={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.shriek",
      subjects: [{ key: "sensor", center: [0, 0.42, 0], size: [0.95, 0.8, 0.95] }, heroSub],
      ...cam.push({
        on: on(PLACE.square, -0.45, 0.78, -3.9),
        dist: 6.8,
        to: 6.0,
        yaw: 18,
        pitch: 15,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Three bright cyan shockwaves burst upward out of the stone well while Leo covers his ears.",
      stage: (t) => {
        const wave = (t * 1.6) % 1;
        return (
          <>
            <SculkPulse
              key="sensor"
              position={on(PLACE.square, 0, 0.42 + Math.sin(t * 7) * 0.03, -4.6)}
              active={1}
              rings={t >= wShriek * 0.3 ? wave : 0.35}
              t={t}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.88, 0.06, -3.25)}
              rotationY={0.55}
              animation="scared"
              face="fear"
              headYaw={Math.sin(t * 7) * 0.16}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.climb",
      subjects: [wardenSub],
      ...cam.crane({
        on: on(PLACE.square, 0, 1.25, -2.9),
        dist: 6.8,
        toDist: 6.0,
        yaw: -18,
        fromPitch: 14,
        toPitch: 5,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Dramatic crane down as twin glowing cyan horns and shoulders of the blind giant rise up from the well.",
      stage: (t) => {
        const rise = ease(ramp(t, 0, Math.max(0.9, wHorns + 0.65)));
        return (
          <WardenGiant
            key="warden"
            position={on(PLACE.square, 0, -0.85 + rise * 0.85, -2.9)}
            rotationY={0}
            roar={0.25 * rise}
            pulse={1}
            t={t}
          />
        );
      },
    },
    {
      cue: "4.warden",
      subjects: [wardenSub, raiderSub("chief")],
      ...cam.push({
        on: on(PLACE.square, -0.45, 1.15, -0.6),
        dist: 8.0,
        to: 7.2,
        yaw: 18,
        pitch: 7,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Towering 2.55m blind giant strides forward onto the sunlit town square dwarfing the stunned raider captain.",
      stage: (t, { p }) => {
        const step = ease(p) * 1.1;
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, 0.1, 0, -2.0 + step)}
              rotationY={0}
              walk={step * 1.5}
              pulse={1}
              t={t}
            />
            <Raider
              key="chief"
              chief
              position={on(PLACE.square, -0.98, 0, 0.55)}
              rotationY={0.45}
              animation="scared"
              face="fear"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.heart",
      subjects: [wardenSub],
      ...cam.push({
        on: on(PLACE.square, 0, 1.32, -1.1),
        dist: 6.4,
        to: 5.6,
        yaw: -20,
        pitch: 4,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Hero low-eye push on the giant's bone ribcage and throbbing cyan chest core beating like a war drum.",
      stage: (t) => (
        <WardenGiant
          key="warden"
          position={on(PLACE.square, 0, 0, -1.1)}
          rotationY={-0.15}
          roar={0.2 + 0.15 * Math.sin(t * 5)}
          hornSnap={Math.sin(t * 4) * 0.35}
          pulse={1.3}
          t={t}
        />
      ),
    },
    {
      cue: "4.freeze",
      subjects: [villagerSub("v1"), villagerSub("v2"), heroSub],
      ...cam.orbit({
        on: on(PLACE.square, 0, 0.9, 3.85),
        dist: 7.0,
        distTo: 6.2,
        yaw: 24,
        yawTo: 8,
        pitch: 10,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Villagers press completely still along the narrow red wool runner with Leo between them.",
      stage: (t) => (
        <>
          <Villager
            key="v1"
            robe={ROBE.farmer}
            scale={ADULT}
            position={on(PLACE.square, -0.78, 0.06, 3.7)}
            rotationY={0.15}
            lean={-0.14}
            turn={Math.sin(t * 2.5) * 0.06}
          />
          <Hero
            key="hero"
            position={on(PLACE.square, 0.0, 0.06, 4.15)}
            rotationY={0}
            animation="cower"
            face="fear"
            headYaw={Math.sin(t * 3.5) * 0.14}
            time={t}
          />
          <Villager
            key="v2"
            robe={ROBE.white}
            scale={ADULT}
            position={on(PLACE.square, 0.78, 0.06, 3.65)}
            rotationY={-0.15}
            lean={-0.16}
            nod={Math.sin(t * 3) * 0.06}
          />
        </>
      ),
    },
    {
      cue: "4.kid",
      subjects: [kidVillagerSub("little"), heroSub],
      ...cam.push({
        on: on(PLACE.square, 0.55, 0.78, 3.0),
        dist: 6.2,
        to: 5.4,
        yaw: -18,
        pitch: 11,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "A little villager kid slips forward off the edge of the red wool carpet onto the bare cobblestone.",
      stage: (t, { p }) => {
        const slip = ease(p) * 0.55;
        return (
          <>
            <Villager
              key="little"
              robe={ROBE.friend}
              kid
              scale={CHILD}
              position={on(PLACE.square, 0.85 + slip * 0.45, 0.06 * (1 - ease(p)), 2.75 + slip * 0.55)}
              rotationY={Math.atan2(0.45, 0.55)}
              walk={Math.hypot(slip * 0.45, slip * 0.55)}
              tilt={0.22 * ease(p)}
              lean={0.18 * ease(p)}
            />
            <Hero
              key="hero"
              position={on(PLACE.square, -0.05, 0.06, 3.15)}
              rotationY={0.45}
              animation="reach"
              face="fear"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.snap",
      subjects: [wardenSub, kidVillagerSub("little")],
      ...cam.push({
        on: on(PLACE.square, 0.55, 1.12, 0.9),
        dist: 7.8,
        to: 7.0,
        yaw: -16,
        pitch: 8,
        fov: 46,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Click! Both cyan acoustic horns on the blind giant snap sharply toward the trembling kid on the cobble.",
      stage: (t) => {
        const snap = ease(ramp(t, Math.max(0.05, wSnap - 0.15), wSnap + 0.25));
        return (
          <>
            <WardenGiant
              key="warden"
              position={on(PLACE.square, 0.05, 0, -0.45)}
              rotationY={0.48 * snap}
              hornSnap={snap}
              roar={0.3 * snap}
              pulse={1.4}
              t={t}
            />
            <Villager
              key="little"
              robe={ROBE.friend}
              kid
              scale={CHILD}
              position={on(PLACE.square, 1.05, 0, 2.25)}
              rotationY={-0.35}
              lean={-0.22}
              turn={Math.sin(t * 14) * 0.14}
            />
          </>
        );
      },
    },
    {
      cue: "5.small",
      subjects: [heroSub],
      ...cam.front({
        actor: on(PLACE.square, -0.6, 0.06, 2.9),
        facing: 0,
        height: 0.78,
        dist: 4.5,
        to: 3.8,
        side: 22,
        pitch: 7,
        fov: 43,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Close front push on Leo looking down at his empty hands — no iron armor, no real sword.",
      stage: (t) => (
        <Hero
          key="hero"
          position={on(PLACE.square, -0.6, 0.06, 2.9)}
          rotationY={0}
          animation="shrug"
          face="uneasy"
          headPitch={0.2 + Math.sin(t * 4) * 0.08}
          time={t}
        />
      ),
    },
    {
      cue: "5.fact",
      subjects: [heroSub],
      ...cam.orbit({
        on: on(PLACE.square, -0.6, 0.78, 2.9),
        dist: 4.4,
        distTo: 3.8,
        yaw: -26,
        yawTo: -6,
        pitch: 6,
        fov: 43,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Eureka snap! Leo's eyes light up realizing the blind giant hunts whichever sound is loudest.",
      stage: (t) => (
        <>
          <Hero
            key="hero"
            position={on(PLACE.square, -0.6, 0.06, 2.9)}
            rotationY={-0.12}
            animation={t >= wBlind ? "jump" : "talk"}
            face={t >= wBlind ? "brave" : "wow"}
            headYaw={Math.sin(t * 4) * 0.12}
            time={t}
          />
          {t >= wBlind ? (
            <Bubble
              text="SOUND!"
              position={on(PLACE.square, -0.55, 1.85, 2.9)}
              rotationY={-0.1}
              scale={0.72 * pop(t, wBlind)}
            />
          ) : null}
        </>
      ),
    },
    {
      cue: "5.silent",
      subjects: [heroSub],
      ...cam.truck({
        on: on(PLACE.square, -1.8, 0.82, -2.2),
        by: [-1.8, 0, 1.5],
        dist: 5.4,
        yaw: -28,
        pitch: 11,
        fov: 45,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Front-side tracking shot as Leo sprints silently in his wool-wrapped boots toward the snow trough.",
      stage: (t, { p }) => {
        const k = ease(p);
        const dx = -1.8 * k;
        const dz = 1.5 * k;
        return (
          <Hero
            key="hero"
            position={on(PLACE.square, -1.8 + dx, 0, -2.2 + dz)}
            rotationY={Math.atan2(-1.8, 1.5)}
            animation="run"
            animDistance={Math.hypot(dx, dz)}
            face="brave"
            time={t}
          />
        );
      },
    },
    {
      cue: "5.grab",
      subjects: [heroSub],
      ...cam.front({
        actor: on(PLACE.square, -4.05, 0, -1.2),
        facing: 0.45,
        height: 0.78,
        dist: 4.6,
        to: 3.9,
        side: 20,
        pitch: 10,
        fov: 44,
      }),
      zone: "square",
      look: "overworld-golden",
      note: "Front 3/4 shot at the oak trough as Leo scoops up two bright white snowballs ready to throw.",
      stage: (t) => {
        const grab = ease(ramp(t, Math.max(0.05, wScoop - 0.15), wScoop + 0.45));
        return (
          <>
            <Hero
              key="hero"
              position={on(PLACE.square, -4.05, 0, -1.2)}
              rotationY={0.45}
              animation={grab < 0.5 ? "reach" : "reachUp"}
              face="grin"
              time={t}
            />
            {grab > 0.35 ? (
              <>
                <SnowballOrb position={on(PLACE.square, -3.78, 1.12 + grab * 0.2, -0.95)} scale={pop(t, wScoop)} />
                <SnowballOrb position={on(PLACE.square, -4.2, 1.12 + grab * 0.2, -0.92)} scale={pop(t, wScoop + 0.08)} />
              </>
            ) : null}
          </>
        );
      },
    },
  ],
});
