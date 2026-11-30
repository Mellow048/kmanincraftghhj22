import type React from "react";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  LightPool,
  MinecraftAvatar,
  Sign,
  Tree,
  Vox,
  Zone,
  blendPose,
  cam,
  clamp01,
  gaitPose,
  getPose,
  moveBetween,
  storyScene,
} from "../../engine";
import type { MinecraftAvatarProps, Pose, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  Bell,
  Bits,
  Bubble,
  Fence,
  ForestEdge,
  Hut,
  Lantern,
  Pine,
  Player,
  Puffs,
  ROBE,
  Stall,
  SubscribeSign,
  Villager,
  WatchTower,
  Well,
  ease,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  Bell,
  Bits,
  Block,
  Bubble,
  Clouds,
  Dust,
  Fence,
  ForestEdge,
  Glow,
  GodRay,
  Hut,
  Lantern,
  LightPool,
  MinecraftAvatar,
  Pine,
  Player,
  Puffs,
  ROBE,
  Sign,
  Stall,
  SubscribeSign,
  Tree,
  Villager,
  Vox,
  WatchTower,
  Well,
  Zone,
  blendPose,
  cam,
  clamp01,
  ease,
  gaitPose,
  getPose,
  jolt,
  moveBetween,
  pop,
  ramp,
  storyScene,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

export const PLACE = {
  square: [0, 0, 0] as Vec3,
  school: [80, 0, 140] as Vec3,
  hill: [0, 0, 144] as Vec3,
};

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [
  base[0] + dx,
  base[1] + dy,
  base[2] + dz,
];

/** Shot-progress (0..1) travel helper: always moves cleanly across each sub-shot regardless of `cut:`! */
export function travel(from: Vec3, to: Vec3, p: number) {
  const k = ease(clamp01(p));
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const dz = to[2] - from[2];
  return {
    position: [from[0] + dx * k, from[1] + dy * k, from[2] + dz * k] as Vec3,
    rotationY: Math.atan2(dx, dz),
    animDistance: Math.hypot(dx, dz) * k,
  };
}

/** Smooth angular interpolation so characters physically turn instead of snapping robotically. */
export function turnAngle(fromYaw: number, toYaw: number, k: number): number {
  let diff = toYaw - fromYaw;
  while (diff > Math.PI) diff -= Math.PI * 2;
  while (diff < -Math.PI) diff += Math.PI * 2;
  return fromYaw + diff * ease(clamp01(k));
}

export const KID = 0.8;
export const ADULT = 0.94;
export const CHILD = 0.68;

export const heroSub: ShotSubject = {
  key: "hero",
  center: [0, 0.78, 0],
  size: [0.46, 1.5, 0.42],
  body: [0.26, 1.5],
};

export const villagerSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.92, 0],
  size: [0.54, 1.82, 0.46],
  body: [0.28, 1.82],
});

export const kidVillagerSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.65, 0],
  size: [0.42, 1.3, 0.38],
  body: [0.24, 1.3],
});

export const raiderSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.96, 0],
  size: [0.56, 1.9, 0.48],
  body: [0.3, 1.9],
});

export const wardenSub: ShotSubject = {
  key: "warden",
  center: [0, 1.28, 0],
  size: [1.2, 2.55, 0.92],
  body: [0.62, 2.55],
};

type A = Omit<MinecraftAvatarProps, "outfit" | "skin" | "hair">;

/**
 * Leo (age 12): teal hoodie + Grandpa's thick fluffy white wool-wrapped boots (`shoes="#f7f7fc"` + 3D wool cuffs!).
 * Defaults to snappy `animSpeed={2.2}` so reactions, waves, jumps, and reaches feel crisp and alive!
 */
export const Hero: React.FC<A & { woolCuffs?: boolean }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animSpeed = 2.2,
  time,
  woolCuffs = true,
  ...p
}) => (
  <MinecraftAvatar
    time={time === undefined ? undefined : time * animSpeed}
    position={position}
    rotationY={rotationY}
    scale={KID}
    animSpeed={animSpeed}
    outfit="hoodie"
    skin="#e6b48e"
    hair="#472b18"
    hairLayer
    colors={{ torso: "#1fa4d9", arms: "#198bb8", legs: "#2d3752" }}
    shoes={woolCuffs ? "#fbfcff" : "#4a3525"}
    blink
    {...p}
  />
);

/**
 * Heavy-booted Raider in dark coat with shiny iron helmet + visor & iron boots (`boots="iron"`).
 * Defaults to snappy `animSpeed={2.15}` and optional `axe` held properly in the vertical YZ chopping plane!
 */
export const Raider: React.FC<A & { chief?: boolean; helmetless?: boolean; axe?: boolean; children?: React.ReactNode }> = ({
  chief = false,
  helmetless = false,
  axe = false,
  animSpeed = 2.15,
  time,
  head,
  children,
  ...p
}) => (
  <MinecraftAvatar
    time={time === undefined ? undefined : time * animSpeed}
    scale={chief ? 1.04 : 0.98}
    animSpeed={animSpeed}
    outfit="suit"
    skin="#9aa4ae"
    hair="#23262b"
    colors={{
      torso: chief ? "#3b232a" : "#3a3d46",
      arms: chief ? "#2e1b21" : "#2f323a",
      legs: "#252932",
    }}
    boots="iron"
    blink
    head={
      <>
        {!helmetless ? (
          <group position={[0, 0.14, 0]}>
            <Block position={[0, 0.06, 0]} size={[0.52, 0.24, 0.52]} color={chief ? "#e2ecf5" : "#cfd7e0"} />
            <Block position={[0, -0.04, 0.25]} size={[0.5, 0.08, 0.05]} color="#8f9aa6" />
            {chief ? <Block position={[0, 0.2, 0]} size={[0.14, 0.1, 0.54]} color="#f0c43e" /> : null}
          </group>
        ) : null}
        {head}
      </>
    }
    {...p}
  >
    {axe ? <HeldVindicatorAxe /> : null}
    {children}
  </MinecraftAvatar>
);

/**
 * Vindicator Iron Axe parented to right hand (`[0, -11*PX, 0]`).
 * Built STRICTLY in the vertical YZ plane (handle extends +Z forward, blade edge faces downward -Y/+Z with thin X=0.055),
 * so overhead arm swings (`armR[0]`) slice cleanly straight down in the vertical plane — NEVER sideways!
 */
export const HeldVindicatorAxe: React.FC = () => (
  <group rotation={[-0.22, 0, 0]}>
    {/* Dark oak handle extending forward along +Z from fist */}
    <Block position={[0, 0, 0.22]} size={[0.055, 0.055, 0.56]} color="#6b4423" />
    {/* Gleaming iron axe head in YZ vertical plane (thin along X, tall along Y, deep along Z) */}
    <Block position={[0, -0.09, 0.42]} size={[0.065, 0.24, 0.2]} color="#dce4ee" metalness={0.45} roughness={0.3} />
    <Block position={[0, -0.17, 0.45]} size={[0.05, 0.1, 0.24]} color="#f2f6fb" metalness={0.5} roughness={0.25} />
    <Block position={[0, 0.05, 0.41]} size={[0.06, 0.08, 0.12]} color="#aeb8c4" metalness={0.4} roughness={0.35} />
  </group>
);

/**
 * Carved childhood Wooden Sword held in right hand — blade aligned strictly in the vertical YZ plane!
 */
export const HeldWoodenSword: React.FC = () => (
  <group rotation={[-0.35, 0, 0]}>
    <Block position={[0, 0, 0.05]} size={[0.05, 0.05, 0.16]} color="#6b4423" />
    <Block position={[0, 0, 0.14]} size={[0.055, 0.24, 0.055]} color="#8b5a2b" />
    <Block position={[0, 0, 0.35]} size={[0.045, 0.1, 0.38]} color="#c9965b" />
    <Block position={[0, 0, 0.56]} size={[0.045, 0.065, 0.065]} color="#d8a96e" />
  </group>
);

// ---- Frame-Accurate Choreographed Pose Builders ----

/** Raider winds up and kicks forward with his right leg (`kickK` 0..1..0) while keeping left foot planted! */
export function kickCarpetPose(kickK: number, t: number): Pose {
  const base = getPose("idle", t * 2);
  const k = clamp01(kickK);
  return {
    ...base,
    bodyPitch: -0.18 * k,
    bodyYaw: 0.22 * k,
    armR: [0.55 * k, 0, 0.22],
    armL: [-0.85 * k, 0, -0.22],
    legR: [-1.32 * k, 0, 0],
    kneeR: [0.28 * (1 - k), 0, 0],
    legL: [0.12 * k, 0, 0],
    kneeL: [0.08 * k, 0, 0],
  };
}

/** Raider lifts right iron boot high (`liftK` 0..1) then slams it straight down onto bare stone! */
export function ironStompPose(liftK: number, slamJolt: number): Pose {
  const k = clamp01(liftK);
  return {
    bodyY: -0.06 * slamJolt,
    bodyPitch: 0.12 * k + 0.18 * slamJolt,
    bodyRoll: -0.06 * k,
    bodyYaw: 0,
    torso: [0.08 * slamJolt, 0, 0],
    head: [0.22, 0, 0],
    armR: [-1.45 * k - 0.35 * slamJolt, 0, 0.15],
    armL: [-0.75 * k - 0.35 * slamJolt, 0, -0.18],
    legR: [-1.22 * k, 0, 0],
    kneeR: [1.18 * k, 0, 0],
    legL: [0.05 * k, 0, 0],
    kneeL: [0.12 * slamJolt, 0, 0],
  };
}

/** Deep physical crouch/kneel so hands physically reach a trough (`reachY='mid'`) or ground prop (`reachY='low'`). */
export function physicalGrabPose(reachK: number, low = false): Pose {
  const k = clamp01(reachK);
  const depth = low ? 1.0 : 0.62;
  return {
    bodyY: -0.28 * k * depth,
    bodyPitch: (low ? 0.55 : 0.35) * k,
    bodyRoll: 0,
    bodyYaw: 0,
    torso: [0.12 * k, 0, 0],
    head: [0.25 * k, 0, 0],
    armR: [(-1.42 + (low ? 0.22 : 0)) * k, -0.12 * k, 0.06],
    armL: [(-1.32 + (low ? 0.22 : 0)) * k, 0.12 * k, -0.06],
    legR: [-0.75 * k * depth, 0, 0],
    kneeR: [1.35 * k * depth, 0, 0],
    legL: [-0.55 * k * depth, 0, 0],
    kneeL: [1.15 * k * depth, 0, 0],
  };
}

/** Snappy 3-phase snowball pitch: windup (`0..0.38`) -> whip release (`0.38..0.62`) -> follow-through (`0.62..1`). */
export function pitchSnowballPose(p: number): Pose {
  if (p < 0.38) {
    const w = ease(p / 0.38);
    return {
      bodyY: 0.02 * w,
      bodyPitch: -0.16 * w,
      bodyRoll: 0.06 * w,
      bodyYaw: -0.52 * w,
      torso: [-0.08 * w, -0.15 * w, 0],
      head: [0.06 * w, 0.42 * w, 0],
      armR: [-2.45 * w, -0.18 * w, 0.22 * w],
      armL: [-0.85 * w, 0.2 * w, -0.18 * w],
      legR: [0.28 * w, 0, 0],
      kneeR: [0.22 * w, 0, 0],
      legL: [-0.35 * w, 0, 0],
      kneeL: [0.15 * w, 0, 0],
    };
  }
  const r = ease(clamp01((p - 0.38) / 0.32));
  return {
    bodyY: -0.04 * r,
    bodyPitch: lerpNum(-0.16, 0.28, r),
    bodyRoll: lerpNum(0.06, -0.08, r),
    bodyYaw: lerpNum(-0.52, 0.42, r),
    torso: [lerpNum(-0.08, 0.14, r), lerpNum(-0.15, 0.18, r), 0],
    head: [0.05, lerpNum(0.42, -0.32, r), 0],
    armR: [lerpNum(-2.45, -0.38, r), 0.12 * r, 0.08],
    armL: [lerpNum(-0.85, 0.48, r), 0, -0.16],
    legR: [lerpNum(0.28, -0.42, r), 0, 0],
    kneeR: [0.25, 0, 0],
    legL: [lerpNum(-0.35, 0.32, r), 0, 0],
    kneeL: [0.32 * r, 0, 0],
  };
}

function lerpNum(a: number, b: number, t: number) {
  return a + (b - a) * t;
}

/**
 * Hinged Oak Cottage Doorway so characters physically swing doors open, run out, and slam them shut!
 */
export const HingedDoorway: React.FC<{
  position?: Vec3;
  rotationY?: number;
  open?: number;
  wallColor?: string;
}> = ({ position = [0, 0, 0], rotationY = 0, open = 0, wallColor = "#cfa065" }) => {
  const swing = clamp01(open) * -1.48;
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {/* Sturdy oak doorframe + flanking cottage wall panels */}
      <Vox kind="planks" position={[-1.08, 1.25, 0]} size={[1.15, 2.5, 0.28]} tint={wallColor} />
      <Vox kind="planks" position={[1.08, 1.25, 0]} size={[1.15, 2.5, 0.28]} tint={wallColor} />
      <Vox kind="darkPlanks" position={[0, 2.28, 0]} size={[1.22, 0.44, 0.32]} />
      <Vox kind="log" position={[-0.54, 1.25, 0.02]} size={[0.16, 2.5, 0.32]} />
      <Vox kind="log" position={[0.54, 1.25, 0.02]} size={[0.16, 2.5, 0.32]} />
      {/* Dark warm interior depth behind doorway */}
      <Block position={[0, 1.02, -0.32]} size={[0.98, 2.04, 0.08]} color="#261a12" />
      {/* Hinged Oak Door Leaf pivoting from left jamb [-0.46, 0, 0.06] */}
      <group position={[-0.46, 0, 0.06]} rotation={[0, swing, 0]}>
        <Block position={[0.46, 1.0, 0]} size={[0.92, 2.0, 0.1]} color="#9c6631" />
        {/* Upper window panes & iron handle */}
        <Block position={[0.28, 1.48, 0.01]} size={[0.22, 0.36, 0.11]} color="#ffe59e" emissive="#ffcb57" emissiveIntensity={0.35} />
        <Block position={[0.64, 1.48, 0.01]} size={[0.22, 0.36, 0.11]} color="#ffe59e" emissive="#ffcb57" emissiveIntensity={0.35} />
        <Block position={[0.78, 0.96, 0.07]} size={[0.07, 0.14, 0.06]} color="#cfd6df" />
      </group>
    </group>
  );
};

/**
 * Lively Background Town Activity for `square`: distant villagers hopping along wool runners & wool-socked chickens pecking,
 * kept well outside central actor staging (`|x| >= 4.2` or `z <= -6.8`) so backgrounds NEVER look frozen!
 */
export const SquareTownLife: React.FC<{ t: number; night?: boolean }> = ({ t, night = false }) => {
  if (night) return null;
  const hop1 = Math.abs(Math.sin(t * 4.8)) * 0.28;
  const hop2 = Math.abs(Math.cos(t * 4.2)) * 0.25;
  const patrol = Math.sin(t * 1.4) * 1.6;
  return (
    <group>
      <Villager
        robe={ROBE.blue}
        scale={ADULT}
        position={on(PLACE.square, -4.8, hop1, 3.6 + patrol * 0.5)}
        rotationY={0.45}
        walk={t * 1.5}
        nod={Math.sin(t * 7) * 0.18}
      />
      <Villager
        robe={ROBE.red}
        scale={ADULT}
        position={on(PLACE.square, 4.7, hop2, -1.6 - patrol * 0.4)}
        rotationY={-0.65}
        walk={t * 1.3}
        turn={Math.cos(t * 6) * 0.2}
      />
      <WoolChicken
        position={on(PLACE.square, -4.4 + Math.sin(t * 1.8) * 0.7, 0, 0.8)}
        rotationY={Math.cos(t * 1.8) > 0 ? Math.PI / 2 : -Math.PI / 2}
        walk={t * 2.2}
        peck={Math.sin(t * 9) * 0.45}
      />
      <WoolChicken
        position={on(PLACE.square, 4.3, 0, 4.4 + Math.cos(t * 1.6) * 0.65)}
        rotationY={-0.4}
        walk={t * 2.0}
        peck={Math.cos(t * 8) * 0.4}
      />
    </group>
  );
};

/**
 * Cute multi-part blocky Minecraft Chicken wearing tiny white wool socks!
 */
export const WoolChicken: React.FC<{
  position?: Vec3;
  rotationY?: number;
  walk?: number;
  peck?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, walk = 0, peck = 0 }) => {
  const step = Math.sin(walk * 9) * 0.34;
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Block position={[-0.08, 0.07, Math.sin(step) * 0.06]} size={[0.11, 0.14, 0.15]} color="#fafafc" />
      <Block position={[0.08, 0.07, -Math.sin(step) * 0.06]} size={[0.11, 0.14, 0.15]} color="#fafafc" />
      <Block position={[-0.08, 0.13, Math.sin(step) * 0.06]} size={[0.12, 0.03, 0.16]} color="#d63636" />
      <Block position={[0.08, 0.13, -Math.sin(step) * 0.06]} size={[0.12, 0.03, 0.16]} color="#d63636" />
      <Block position={[0, 0.3, 0]} size={[0.32, 0.28, 0.4]} color="#f4f4f6" />
      <Block position={[-0.18, 0.31, 0]} size={[0.05, 0.2, 0.28]} color="#e6e6ec" />
      <Block position={[0.18, 0.31, 0]} size={[0.05, 0.2, 0.28]} color="#e6e6ec" />
      <group position={[0, 0.46, 0.15]} rotation={[peck * 0.6, 0, 0]}>
        <Block position={[0, 0.08, 0]} size={[0.2, 0.24, 0.2]} color="#f7f7f9" />
        <Block position={[0, 0.08, 0.13]} size={[0.12, 0.07, 0.1]} color="#e6b12e" />
        <Block position={[0, 0.01, 0.12]} size={[0.08, 0.07, 0.06]} color="#d92b2b" />
        <Block position={[-0.07, 0.13, 0.102]} size={[0.035, 0.035, 0.01]} color="#17181c" />
        <Block position={[0.07, 0.13, 0.102]} size={[0.035, 0.035, 0.01]} color="#17181c" />
      </group>
    </group>
  );
};

/**
 * Glowing Sculk Sensor + acoustic cyan shockwave rings inside/around the village well.
 */
export const SculkPulse: React.FC<{
  position?: Vec3;
  active?: number;
  t?: number;
  rings?: number;
}> = ({ position = [0, 0, 0], active = 0.4, t = 0, rings = 0 }) => {
  const swayAmt = Math.sin(t * 10) * (0.16 + active * 0.3);
  return (
    <group position={position}>
      <Block position={[0, 0.2, 0]} size={[0.88, 0.4, 0.88]} color="#0d232b" />
      <Block position={[-0.24, 0.41, -0.22]} size={[0.16, 0.03, 0.16]} color="#25d8e8" emissive="#1de4f7" emissiveIntensity={0.8 + active} />
      <Block position={[0.22, 0.41, 0.2]} size={[0.18, 0.03, 0.14]} color="#25d8e8" emissive="#1de4f7" emissiveIntensity={0.8 + active} />
      {[
        [-0.24, -0.24],
        [0.24, -0.24],
        [-0.24, 0.24],
        [0.24, 0.24],
      ].map(([tx, tz], idx) => (
        <Block
          key={idx}
          position={[tx, 0.56, tz]}
          rotation={[swayAmt * (idx % 2 === 0 ? 1 : -1), 0, swayAmt * 0.7]}
          size={[0.09, 0.34, 0.09]}
          color="#2df0ff"
          emissive="#1ad8eb"
          emissiveIntensity={1.1 + active * 1.4}
        />
      ))}
      {rings > 0.02 ? (
        <>
          <Block
            position={[0, 0.46, 0]}
            size={[0.9 + rings * 2.8, 0.035, 0.9 + rings * 2.8]}
            color="#36f3ff"
            emissive="#25e4f5"
            emissiveIntensity={1.5 * (1 - rings * 0.55)}
          />
          <Glow position={[0, 0.6, 0]} size={1.7 + rings * 1.6} color="#2ef2ff" opacity={0.38 + active * 0.28} />
        </>
      ) : null}
    </group>
  );
};

/**
 * Imposing 2.55m Blind Deep Dark Warden Giant with throbbing cyan chest heart,
 * bone ribcage, acoustic horns that snap toward noise, kneeling & gift-extending arm!
 */
export const WardenGiant: React.FC<{
  position?: Vec3;
  rotationY?: number;
  walk?: number;
  roar?: number;
  kneel?: number;
  offer?: number;
  hornSnap?: number;
  pulse?: number;
  t?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  walk = 0,
  roar = 0,
  kneel = 0,
  offer = 0,
  hornSnap = 0,
  pulse = 0.7,
  t = 0,
}) => {
  const stride = Math.sin(walk * 4.6) * 0.55 * (1 - kneel);
  const beat = 0.75 + 0.35 * Math.sin(t * 8.5) * pulse;
  const dropY = -0.54 * kneel;
  const torsoTilt = kneel * 0.34 - roar * 0.24;

  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Block
        position={[-0.26, 0.46 + dropY * 0.45, Math.sin(stride) * 0.22]}
        rotation={[stride, 0, 0]}
        size={[0.38, 0.92 - kneel * 0.28, 0.42]}
        color="#10272f"
      />
      <Block
        position={[0.26, 0.46 + dropY * 0.45, -Math.sin(stride) * 0.22]}
        rotation={[-stride, 0, 0]}
        size={[0.38, 0.92 - kneel * 0.28, 0.42]}
        color="#10272f"
      />
      <group position={[0, 1.35 + dropY, 0]} rotation={[torsoTilt, 0, 0]}>
        <Block position={[0, 0, 0]} size={[0.96, 0.98, 0.58]} color="#15333d" />
        <Block
          position={[0, 0.04, 0.26]}
          size={[0.42, 0.46, 0.1]}
          color="#35f4ff"
          emissive="#1ce7f7"
          emissiveIntensity={1.2 * beat + roar * 0.9}
        />
        {[-0.18, 0.04, 0.24].map((ry, i) => (
          <group key={i}>
            <Block position={[-0.31, ry, 0.29]} size={[0.24, 0.08, 0.08]} color="#cfd6c2" />
            <Block position={[0.31, ry, 0.29]} size={[0.24, 0.08, 0.08]} color="#cfd6c2" />
          </group>
        ))}
        {/* Right arm (-X in +Z facing? No, -X is left, +X is right) — extends gently forward when `offer > 0`! */}
        <group
          position={[-0.64, 0.32, 0]}
          rotation={[-roar * 2.1 - kneel * 0.65 - offer * 0.65 - stride * 0.75, 0, -0.08 - roar * 0.25]}
        >
          <Block position={[0, 0.06, 0]} size={[0.34, 0.24, 0.38]} color="#cfd6c2" />
          <Block position={[0, -0.52, 0]} size={[0.3, 1.16, 0.34]} color="#173844" />
          <Block position={[0, -1.04, 0.04]} size={[0.32, 0.18, 0.36]} color="#26c8d9" />
        </group>
        <group
          position={[0.64, 0.32, 0]}
          rotation={[-roar * 2.1 - kneel * 0.65 - offer * 0.45 + stride * 0.75, 0, 0.08 + roar * 0.25]}
        >
          <Block position={[0, 0.06, 0]} size={[0.34, 0.24, 0.38]} color="#cfd6c2" />
          <Block position={[0, -0.52, 0]} size={[0.3, 1.16, 0.34]} color="#173844" />
          <Block position={[0, -1.04, 0.04]} size={[0.32, 0.18, 0.36]} color="#26c8d9" />
        </group>
        <group position={[0, 0.78, 0.04]} rotation={[-roar * 0.3 + kneel * 0.22, hornSnap * 0.5, 0]}>
          <Block position={[0, 0, 0]} size={[0.78, 0.64, 0.62]} color="#163640" />
          <Block position={[0, -0.1, 0.3]} size={[0.44, 0.18 + roar * 0.16, 0.06]} color="#071318" />
          <Block position={[0, 0.06, 0.31]} size={[0.52, 0.09, 0.05]} color="#c9d1bd" />
          <group position={[-0.48, 0.18, 0]} rotation={[0, 0, 0.35 + Math.sin(t * 11) * (0.09 + Math.abs(hornSnap) * 0.24)]}>
            <Block position={[-0.14, 0.14, 0]} size={[0.32, 0.12, 0.12]} color="#1c4a57" />
            <Block position={[-0.28, 0.3, 0]} size={[0.14, 0.28, 0.12]} color="#35f3ff" emissive="#1ee3f5" emissiveIntensity={1.1 + Math.abs(hornSnap)} />
          </group>
          <group position={[0.48, 0.18, 0]} rotation={[0, 0, -0.35 - Math.sin(t * 11) * (0.09 + Math.abs(hornSnap) * 0.24)]}>
            <Block position={[0.14, 0.14, 0]} size={[0.32, 0.12, 0.12]} color="#1c4a57" />
            <Block position={[0.28, 0.3, 0]} size={[0.14, 0.28, 0.12]} color="#35f3ff" emissive="#1ee3f5" emissiveIntensity={1.1 + Math.abs(hornSnap)} />
          </group>
        </group>
        <Glow position={[0, 0.1, 0.45]} size={1.9} color="#2ef2ff" opacity={0.28 * beat} />
      </group>
    </group>
  );
};

/** World-space Carved Wooden Sword prop (aligned cleanly in YZ vertical plane!) */
export const WoodenSwordProp: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.08, 0]} size={[0.05, 0.18, 0.06]} color="#6b4423" />
    <Block position={[0, 0.19, 0]} size={[0.06, 0.06, 0.26]} color="#8b5a2b" />
    <Block position={[0, 0.42, 0]} size={[0.045, 0.42, 0.11]} color="#c9965b" />
    <Block position={[0, 0.65, 0]} size={[0.045, 0.07, 0.07]} color="#d8a96e" />
  </group>
);

/** Three sparkling cyan Minecraft diamonds */
export const DiamondTrio: React.FC<{ position?: Vec3; scale?: number; t?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
  t = 0,
}) => (
  <group position={position} scale={scale}>
    {[
      [-0.2, 0.08, 0.04],
      [0.0, 0.09, -0.08],
      [0.2, 0.08, 0.05],
    ].map(([dx, dy, dz], i) => (
      <Block
        key={i}
        position={[dx, dy + Math.sin(t * 5 + i) * 0.018, dz]}
        rotation={[0.25, t * 2.0 + i, 0.35]}
        size={[0.16, 0.16, 0.08]}
        color="#4cf6ff"
        emissive="#25dce8"
        emissiveIntensity={0.85}
      />
    ))}
  </group>
);

/** Snowball projectile or held snowball */
export const SnowballOrb: React.FC<{ position?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.18, 0.18, 0.18]} color="#f8fbff" />
    <Block position={[0, 0, 0]} size={[0.21, 0.12, 0.12]} color="#eef5fc" />
  </group>
);

/** Warm baked loaf of bread */
export const BreadLoaf: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.06, 0]} size={[0.28, 0.12, 0.18]} color="#b8742a" />
    <Block position={[0, 0.13, 0]} size={[0.24, 0.05, 0.15]} color="#e09c42" />
  </group>
);
