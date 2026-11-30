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
  SolidBox,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
  blendPose,
  cam,
  clamp01,
  getPose,
  lerp,
  moveBetween,
  plankTex,
  storyScene,
  useActiveShot,
} from "../../engine";
import type { AnimName, FaceName, Pose, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  Bell,
  Bubble,
  FireLight,
  ForestEdge,
  Hut,
  KID,
  LampPost,
  Pine,
  Player,
  Puffs,
  ROBE,
  Smoke,
  Stall,
  SubscribeSign,
  VillageStreet,
  Villager,
  ease,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  Bell,
  Block,
  Bubble,
  Clouds,
  Dust,
  FireLight,
  ForestEdge,
  Glow,
  GodRay,
  Hut,
  KID,
  LampPost,
  LightPool,
  Pine,
  Player,
  Puffs,
  ROBE,
  Sign,
  Smoke,
  SolidBox,
  Stall,
  SubscribeSign,
  Torch,
  Tree,
  VillageStreet,
  Villager,
  Vox,
  Water,
  Zone,
  blendPose,
  cam,
  clamp01,
  ease,
  getPose,
  jolt,
  lerp,
  moveBetween,
  plankTex,
  pop,
  ramp,
  storyScene,
  useActiveShot,
};
export type { AnimName, FaceName, Pose, ShotSubject, Timing, Vec3 };

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

/** 4 dense, architecturally enclosed Minecraft zones (ZERO empty green voids!). */
export const PLACE = {
  street: [0, 0, 0] as Vec3,       // Full VillageStreet + Bakery + Market Stall + Bell Tower
  forge: [0, 0, 96] as Vec3,       // Blacksmith Holt's Stonebrick Forge Courtyard flanked by cottages
  square: [0, 0, 192] as Vec3,     // Harvest Fair Town Square + Stone Well + Hay Wagon + Cottages
  hills: [0, 0, 288] as Vec3,      // Rolling Terraced Green Hills & Village Gate overlooking town
};

export const on = (base: Vec3, x = 0, y = 0, z = 0): Vec3 => [
  base[0] + x,
  base[1] + y,
  base[2] + z,
];

/** Compute exact facing yaw (radians) from `from` directly toward `to` (character faces +Z at yaw=0). */
export const faceTo = (from: Vec3, to: Vec3): number => Math.atan2(to[0] - from[0], to[2] - from[2]);

/** Snappy energetic clock so reactions/waves/panics/jumps NEVER feel slow-motion! */
export const fastClock = (t: number, speed = 1.95, phase = 0): number => t * speed + phase;

export const subActor = (key: string, withBody = true): ShotSubject => ({
  key,
  center: [0, 0.92, 0],
  size: [0.7, 1.82, 0.62],
  ...(withBody ? { body: [0.34, 1.82] as [number, number] } : {}),
});

export const subProp = (key: string, center: Vec3, size: Vec3): ShotSubject => ({
  key,
  center,
  size,
});

// ----------------------------------------------------------------------------- High-Energy Physical Choreography Poses

/**
 * Full-body VERTICAL OVERHEAD CHOP (`p: 0..1`) — ZERO sideways waving!
 * 0.00..0.35: Wind-up high overhead (`armR[0]: -1.1 -> -2.92`, torso coils back)
 * 0.35..0.64: Blazing vertical downward smash straight in the Y-Z plane (`armR[0]: -2.92 -> -0.42`, torso drives +0.44)
 * 0.64..1.00: Heavy impact follow-through & spring rebound!
 */
export function chopPose(progress: number, airborne = false): Pose {
  const p = clamp01(progress);
  const base = getPose("idle", 0);
  if (p < 0.35) {
    const u = ease(p / 0.35);
    return {
      ...base,
      bodyY: airborne ? 0 : -0.09 * u,
      bodyPitch: -0.10 * u,
      torso: [-0.26 * u, -0.34 * u, 0],
      head: [-0.14 * u, 0.16 * u, 0],
      armR: [-1.15 - u * 1.77, 0, 0.08 * u],
      armL: [-0.55 - u * 0.5, 0, -0.18],
      legR: [airborne ? -0.55 * u : 0.25 * u, 0, 0],
      legL: [airborne ? 0.35 * u : -0.35 * u, 0, 0],
      kneeR: [airborne ? 0.95 * u : 0.38 * u, 0, 0],
      kneeL: [airborne ? 0.65 * u : 0.42 * u, 0, 0],
    };
  }
  if (p < 0.64) {
    const s = ease((p - 0.35) / 0.29);
    return {
      ...base,
      bodyY: airborne ? 0 : -0.09 * (1 - s * 0.6),
      bodyPitch: -0.10 + s * 0.32,
      torso: [-0.26 + s * 0.72, -0.34 + s * 0.70, 0],
      head: [-0.14 + s * 0.28, 0.16 - s * 0.28, 0],
      armR: [-2.92 + s * 2.52, 0, 0.08 * (1 - s)],
      armL: [-1.05 + s * 1.55, 0, -0.22],
      legR: [airborne ? -0.55 + s * 0.35 : 0.25 - s * 0.65, 0, 0],
      legL: [airborne ? 0.35 - s * 0.2 : -0.35 + s * 0.68, 0, 0],
      kneeR: [airborne ? 0.95 - s * 0.3 : 0.38 + s * 0.18, 0, 0],
      kneeL: [airborne ? 0.65 - s * 0.2 : 0.42 - s * 0.15, 0, 0],
    };
  }
  const r = ease((p - 0.64) / 0.36);
  return {
    ...base,
    bodyY: airborne ? 0 : -0.036 * (1 - r),
    bodyPitch: 0.22 - r * 0.12,
    torso: [0.46 - r * 0.26, 0.36 - r * 0.22, 0],
    head: [0.14 - r * 0.08, -0.12 + r * 0.08, 0],
    armR: [-0.40 - r * 0.35, 0, 0],
    armL: [0.50 - r * 0.35, 0, -0.16],
    legR: [-0.40 + r * 0.2, 0, 0],
    legL: [0.33 - r * 0.18, 0, 0],
    kneeR: [0.56 - r * 0.25, 0, 0],
    kneeL: [0.27 - r * 0.12, 0, 0],
  };
}

/** Physical reach -> grip -> pull back (for grabbing the wall sword or placing signs cleanly with ZERO teleporting!). */
export function reachGrabPose(progress: number, high = true): Pose {
  const p = clamp01(progress);
  const base = getPose("idle", 0);
  if (p < 0.5) {
    const u = ease(p / 0.5);
    return {
      ...base,
      bodyY: high ? 0.05 * u : -0.12 * u,
      torso: [(high ? -0.12 : 0.26) * u, 0.24 * u, 0],
      head: [(high ? -0.22 : 0.24) * u, -0.12 * u, 0],
      armR: [-(high ? 2.25 : 1.55) * u, 0, 0.05 * u],
      armL: [-0.45 * u, 0, -0.14 * u],
      legR: [-0.22 * u, 0, 0],
      legL: [0.22 * u, 0, 0],
    };
  }
  const r = ease((p - 0.5) / 0.5);
  return {
    ...base,
    bodyY: (high ? 0.05 : -0.12) * (1 - r),
    torso: [(high ? -0.12 : 0.26) * (1 - r), 0.24 * (1 - r), 0],
    head: [(high ? -0.22 : 0.24) * (1 - r), 0, 0],
    armR: [-(high ? 2.25 : 1.55) * (1 - r) - 0.95 * r, 0, 0.05 * (1 - r)],
    armL: [-0.45 * (1 - r) - 0.25 * r, 0, -0.14],
    legR: [-0.22 * (1 - r), 0, 0],
    legL: [0.22 * (1 - r), 0, 0],
  };
}

/** Snappy 0.25s crouch-down & inspect (replaces slow-motion default crouch!). */
export function quickCrouchPose(progress: number, reach = true): Pose {
  const u = ease(clamp01(progress));
  const base = getPose("idle", 0);
  return {
    ...base,
    bodyY: -0.34 * u,
    bodyPitch: 0.18 * u,
    torso: [0.34 * u, 0, 0],
    head: [0.28 * u, 0, 0],
    armR: [reach ? -1.42 * u : -0.5 * u, 0, 0.08 * u],
    armL: [-0.52 * u, 0, -0.14 * u],
    legR: [-0.95 * u, 0, 0],
    legL: [-0.82 * u, 0, 0],
    kneeR: [1.46 * u, 0, 0],
    kneeL: [1.34 * u, 0, 0],
  };
}

/** Crisp cartoon gasp / shock recoil (arms fly wide, slight hop-back!). */
export function shockRecoilPose(progress: number): Pose {
  const p = clamp01(progress);
  const snap = ease(Math.min(1, p * 3.4));
  const settle = ease(Math.max(0, (p - 0.35) / 0.65));
  const peak = snap * (1 - settle * 0.25);
  const base = getPose("idle", 0);
  return {
    ...base,
    bodyY: Math.sin(Math.min(1, p * 2.6) * Math.PI) * 0.18,
    bodyPitch: -0.16 * peak,
    torso: [-0.22 * peak, 0, 0],
    head: [-0.14 * peak, 0, 0],
    armR: [-2.38 * peak, 0, 0.56 * peak],
    armL: [-2.38 * peak, 0, -0.56 * peak],
    legR: [0.18 * peak, 0, 0],
    legL: [-0.18 * peak, 0, 0],
    kneeR: [0.28 * peak, 0, 0],
    kneeL: [0.28 * peak, 0, 0],
  };
}

/** Expressive full-body toss (water bucket splash / Holt's carrot throw!). */
export function tossPose(progress: number): Pose {
  const p = clamp01(progress);
  const base = getPose("idle", 0);
  if (p < 0.42) {
    const u = ease(p / 0.42);
    return {
      ...base,
      torso: [-0.18 * u, -0.36 * u, 0],
      armR: [0.72 * u, 0, 0.1 * u],
      armL: [-0.6 * u, 0, -0.14 * u],
      bodyY: -0.06 * u,
      kneeR: [0.25 * u, 0, 0],
      kneeL: [0.25 * u, 0, 0],
    };
  }
  const s = ease((p - 0.42) / 0.58);
  return {
    ...base,
    torso: [-0.18 + s * 0.48, -0.36 + s * 0.72, 0],
    armR: [0.72 - s * 2.52, 0, 0.1 * (1 - s)],
    armL: [-0.6 + s * 0.95, 0, -0.14],
    bodyY: -0.06 * (1 - s),
    kneeR: [0.25 * (1 - s), 0, 0],
    kneeL: [0.25 * (1 - s), 0, 0],
  };
}

// ----------------------------------------------------------------------------- Named Distinct Characters (Tools Mounted INSIDE Right Hand Pivot!)

/** Sam (red hoodie hero with brown hair & sneakers; `children` mounts cleanly INSIDE the animated right fist!) */
export const Sam: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: AnimName;
  arms?: AnimName;
  blendTo?: AnimName;
  blend?: number;
  animDistance?: number;
  pose?: Pose;
  face?: FaceName;
  lookAt?: Vec3;
  time?: number;
  phase?: number;
  children?: React.ReactNode;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  arms,
  blendTo,
  blend,
  animDistance,
  pose,
  face = "smile",
  lookAt,
  time = 0,
  phase = 0,
  children,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <MinecraftAvatar
      outfit="hoodie"
      skin="#f0c39e"
      hair="#5a321a"
      hairLayer
      colors={{ torso: "#d63b32", arms: "#c4322a", legs: "#2c4673" }}
      shoes="#ebe4d5"
      animation={animation}
      arms={arms}
      blendTo={blendTo}
      blend={blend}
      animDistance={animDistance}
      pose={pose}
      plantFeet={!pose && (animation === "walk" || animation === "run" || animation === "creep")}
      face={face}
      lookAt={lookAt}
      blink
      time={time}
      phase={phase}
    >
      {children}
    </MinecraftAvatar>
  </group>
);

/** Mayor Oak: distinguished town mayor with tall oak-brown hat, white beard/mustache, gold chain & green coat! */
export const MayorOak: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: AnimName;
  animDistance?: number;
  pose?: Pose;
  face?: FaceName;
  lookAt?: Vec3;
  time?: number;
  children?: React.ReactNode;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  animDistance,
  pose,
  face = "angry",
  lookAt,
  time = 0,
  children,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <MinecraftAvatar
      outfit="suit"
      skin="#e8ba94"
      hair="#dcdce4"
      hairLayer
      colors={{ torso: "#265947", arms: "#1e4738", legs: "#272b36" }}
      shoes="#2b211a"
      animation={animation}
      animDistance={animDistance}
      pose={pose}
      plantFeet={!pose && (animation === "walk" || animation === "run")}
      face={face}
      lookAt={lookAt}
      blink
      time={time}
      head={
        <group>
          <Block position={[0, -0.055, 0.275]} size={[0.26, 0.065, 0.048]} color="#f2f4f8" />
          <Block position={[0, 0.27, 0]} size={[0.68, 0.06, 0.68]} color="#4d311c" />
          <Block position={[0, 0.34, 0]} size={[0.5, 0.07, 0.5]} color="#f2c438" />
          <Block position={[0, 0.48, 0]} size={[0.46, 0.24, 0.46]} color="#5c3a21" />
        </group>
      }
      torso={
        <Block position={[0, 0.16, 0.14]} size={[0.24, 0.06, 0.03]} color="#ffd24c" />
      }
    >
      {children}
    </MinecraftAvatar>
  </group>
);

/** Blacksmith Holt: soot-aproned veteran smith with bushy dark eyebrows, leather apron & animated right-hand tool grip! */
export const BlacksmithHolt: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: AnimName;
  arms?: AnimName;
  animDistance?: number;
  pose?: Pose;
  face?: FaceName;
  lookAt?: Vec3;
  time?: number;
  children?: React.ReactNode;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  arms,
  animDistance,
  pose,
  face = "angry",
  lookAt,
  time = 0,
  children,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <MinecraftAvatar
      outfit="tee"
      skin="#dba984"
      hair="#2c2420"
      hairLayer
      colors={{ torso: "#4c4e56", arms: "#dba984", legs: "#30333b" }}
      shoes="#2b211a"
      animation={animation}
      arms={arms}
      animDistance={animDistance}
      pose={pose}
      plantFeet={!pose && (animation === "walk" || animation === "run")}
      face={face}
      lookAt={lookAt}
      blink
      time={time}
      head={
        <group>
          <Block position={[-0.1, 0.095, 0.268]} size={[0.13, 0.042, 0.032]} color="#261f1b" />
          <Block position={[0.1, 0.095, 0.268]} size={[0.13, 0.042, 0.032]} color="#261f1b" />
          <Block position={[0, -0.11, 0.262]} size={[0.28, 0.1, 0.045]} color="#322a25" />
        </group>
      }
      torso={
        <group>
          <Block position={[0, -0.02, 0.138]} size={[0.42, 0.56, 0.04]} color="#5c3920" />
          <Block position={[0, 0.08, 0.162]} size={[0.44, 0.06, 0.03]} color="#3a2313" />
        </group>
      }
    >
      {children}
    </MinecraftAvatar>
  </group>
);

// ----------------------------------------------------------------------------- Organic Squash-and-Stretch Slime!

export const SlimeCube: React.FC<{
  position?: Vec3;
  rotationY?: number;
  size?: number;
  hopHeight?: number;
  hopSpeed?: number;
  phase?: number;
  time?: number;
  mood?: "happy" | "curious" | "angry" | "sleepy";
  squish?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  size = 1.6,
  hopHeight = 0.45,
  hopSpeed = 4.2,
  phase = 0,
  time = 0,
  mood = "happy",
  squish = 0,
}) => {
  const cyc = ((time * hopSpeed + phase) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
  const airFrac = 0.72;
  const u = cyc / (Math.PI * 2);
  let yOff = 0;
  let sy = 1;
  let sxz = 1;
  if (hopHeight > 0.001) {
    if (u < airFrac) {
      const p = u / airFrac;
      const arc = 4 * p * (1 - p);
      yOff = arc * hopHeight;
      const vel = Math.abs(1 - 2 * p);
      sy = 1 + vel * 0.22 - (1 - vel) * 0.06;
      sxz = 1 / Math.sqrt(sy);
    } else {
      const q = (u - airFrac) / (1 - airFrac);
      const compress = Math.sin(q * Math.PI) * 0.28;
      sy = 1 - compress;
      sxz = 1 + compress * 0.68;
    }
  }
  if (squish > 0) {
    sy *= 1 - squish * 0.48;
    sxz *= 1 + squish * 0.42;
  }

  const h = size;
  const half = h / 2;
  const core = h * 0.68;

  return (
    <group position={[position[0], position[1] + yOff, position[2]]} rotation={[0, rotationY, 0]}>
      <group scale={[sxz, sy, sxz]}>
        <mesh position={[0, half, 0]} castShadow receiveShadow>
          <boxGeometry args={[core, core, core]} />
          <meshStandardMaterial color="#67e639" emissive="#2a8a14" emissiveIntensity={0.24} roughness={0.35} />
        </mesh>
        <mesh position={[0, half, 0]}>
          <boxGeometry args={[h, h, h]} />
          <meshStandardMaterial color="#88ff54" transparent opacity={0.44} roughness={0.18} metalness={0.05} depthWrite={false} />
        </mesh>
        <Block position={[-h * 0.2, h * 0.88, h * 0.18]} size={[h * 0.26, h * 0.05, h * 0.22]} color="#d6ffc2" castShadow={false} />
        <group position={[0, half, core * 0.505]}>
          <Block position={[-h * 0.17, h * 0.06, 0]} size={[h * 0.13, mood === "sleepy" ? h * 0.05 : h * 0.13, h * 0.04]} color="#16420b" />
          <Block position={[h * 0.17, h * 0.06, 0]} size={[h * 0.13, mood === "sleepy" ? h * 0.05 : h * 0.13, h * 0.04]} color="#16420b" />
          {mood === "happy" || mood === "curious" ? (
            <>
              <Block position={[-h * 0.19, h * 0.09, 0.015]} size={[h * 0.04, h * 0.04, h * 0.02]} color="#c9ffae" castShadow={false} />
              <Block position={[h * 0.15, h * 0.09, 0.015]} size={[h * 0.04, h * 0.04, h * 0.02]} color="#c9ffae" castShadow={false} />
            </>
          ) : null}
          {mood === "angry" ? (
            <>
              <Block position={[-h * 0.17, h * 0.17, 0.01]} rotation={[0, 0, -0.32]} size={[h * 0.18, h * 0.05, h * 0.04]} color="#103307" />
              <Block position={[h * 0.17, h * 0.17, 0.01]} rotation={[0, 0, 0.32]} size={[h * 0.18, h * 0.05, h * 0.04]} color="#103307" />
            </>
          ) : null}
          {mood === "happy" ? (
            <>
              <Block position={[0, -h * 0.12, 0]} size={[h * 0.2, h * 0.05, h * 0.04]} color="#16420b" />
              <Block position={[-h * 0.1, -h * 0.09, 0]} size={[h * 0.05, h * 0.05, h * 0.04]} color="#16420b" />
              <Block position={[h * 0.1, -h * 0.09, 0]} size={[h * 0.05, h * 0.05, h * 0.04]} color="#16420b" />
            </>
          ) : (
            <Block position={[h * 0.05, -h * 0.11, 0]} size={[h * 0.1, h * 0.09, h * 0.04]} color="#16420b" />
          )}
        </group>
      </group>
    </group>
  );
};

// ----------------------------------------------------------------------------- Bespoke Story Props & Vertically Aligned Hand Tools!

export const NoSlimeSign: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Vox kind="log" position={[0, 0.72, 0]} size={[0.16, 1.44, 0.16]} />
    <Block position={[0, 1.46, 0.04]} size={[1.18, 0.78, 0.1]} color="#d92b2b" />
    <Block position={[0, 1.46, 0.08]} size={[0.98, 0.6, 0.05]} color="#f8f5ec" />
    <Block position={[0, 1.44, 0.115]} size={[0.3, 0.3, 0.04]} color="#6ee841" />
    <Block position={[0, 1.46, 0.145]} rotation={[0, 0, Math.PI / 4]} size={[0.62, 0.09, 0.03]} color="#d92b2b" />
    <Block position={[0, 1.46, 0.145]} rotation={[0, 0, -Math.PI / 4]} size={[0.62, 0.09, 0.03]} color="#d92b2b" />
  </group>
);

/**
 * Vertically-aligned Wooden Broom mounted directly inside `<MinecraftAvatar>` right hand!
 * Oriented at `rotation={[Math.PI * 0.68, 0, 0]}` so straw bristles swing OVERHEAD -> STRAIGHT DOWN in the Y-Z plane!
 */
export const HeldBroom: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.02, 0.04]} rotation={[Math.PI * 0.68, 0, 0]} scale={scale}>
    <Block position={[0, 0.38, 0]} size={[0.065, 1.28, 0.065]} color="#855a34" />
    <Block position={[0, 0.96, 0]} size={[0.14, 0.12, 0.42]} color="#5c3d22" />
    <Block position={[0, 1.14, 0]} size={[0.16, 0.3, 0.48]} color="#dfc060" />
  </group>
);

/**
 * Holt's Scuffed Wooden Sword mounted inside `<MinecraftAvatar>` right hand!
 * Blade is paper-thin on X (0.058) and wide in the vertical Y-Z chopping plane (0.155 on Z),
 * rotated `[Math.PI * 0.68, 0, 0]` so overhead `chopPose` cleaves STRAIGHT DOWN — NEVER sideways!
 */
export const HeldWoodenSword: React.FC<{ scale?: number; scuffed?: boolean }> = ({
  scale = 1.15,
  scuffed = true,
}) => (
  <group position={[0, -0.02, 0.04]} rotation={[Math.PI * 0.68, 0, 0]} scale={scale}>
    <Block position={[0, -0.14, 0]} size={[0.08, 0.1, 0.1]} color="#4d321c" />
    <Block position={[0, -0.01, 0]} size={[0.065, 0.22, 0.075]} color="#6b4423" />
    <Block position={[0, 0.13, 0]} size={[0.09, 0.09, 0.36]} color="#7a512d" />
    <Block position={[0, 0.50, 0]} size={[0.058, 0.68, 0.155]} color="#b8884d" />
    <Block position={[0, 0.87, 0]} size={[0.05, 0.10, 0.10]} color="#c9995c" />
    {scuffed ? (
      <>
        <Block position={[0.032, 0.38, 0.02]} size={[0.016, 0.15, 0.09]} color="#6ee841" emissive="#32a818" emissiveIntensity={0.55} />
        <Block position={[-0.032, 0.38, 0.02]} size={[0.016, 0.15, 0.09]} color="#6ee841" emissive="#32a818" emissiveIntensity={0.55} />
        <Block position={[0.032, 0.64, -0.02]} size={[0.016, 0.16, 0.085]} color="#7dff4d" emissive="#32a818" emissiveIntensity={0.55} />
        <Block position={[-0.032, 0.64, -0.02]} size={[0.016, 0.16, 0.085]} color="#7dff4d" emissive="#32a818" emissiveIntensity={0.55} />
      </>
    ) : null}
  </group>
);

/** Wall-mounted scuffed Wooden Sword (for the smithy wall clue & close-up physical grab!). */
export const WoodenSword: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number; scuffed?: boolean }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
  scuffed = true,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, -0.24, 0]} size={[0.1, 0.1, 0.08]} color="#4d321c" />
    <Block position={[0, -0.1, 0]} size={[0.07, 0.2, 0.07]} color="#6b4423" />
    <Block position={[0, 0.04, 0]} size={[0.34, 0.09, 0.08]} color="#7a512d" />
    <Block position={[0, 0.38, 0]} size={[0.13, 0.64, 0.06]} color="#b0824a" />
    <Block position={[0, 0.74, 0]} size={[0.09, 0.1, 0.05]} color="#c9995c" />
    {scuffed ? (
      <>
        <Block position={[0.02, 0.28, 0.035]} size={[0.09, 0.12, 0.02]} color="#6ee841" emissive="#32a818" emissiveIntensity={0.5} />
        <Block position={[-0.02, 0.52, 0.035]} size={[0.08, 0.14, 0.02]} color="#7dff4d" emissive="#32a818" emissiveIntensity={0.5} />
      </>
    ) : null}
  </group>
);

export const IronBucket: React.FC<{ position?: Vec3; full?: boolean; scale?: number }> = ({
  position = [0, 0, 0],
  full = false,
  scale = 1,
}) => (
  <group position={position} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.28, 0.3, 0.28]} color="#b8c0c8" metalness={0.35} roughness={0.35} />
    <Block position={[0, 0.16, 0]} size={[0.22, 0.04, 0.22]} color={full ? "#2ea8ff" : "#3a3f47"} emissive={full ? "#1c7ad6" : "#000000"} emissiveIntensity={full ? 0.45 : 0} />
  </group>
);

export const OrangeCarrot: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.34, 0.12, 0.12]} color="#ff821c" emissive="#d95800" emissiveIntensity={0.22} />
    <Block position={[-0.18, 0, 0]} size={[0.1, 0.08, 0.08]} color="#ffa245" />
    <Block position={[0.2, 0.04, 0]} size={[0.12, 0.14, 0.12]} color="#3da82d" />
  </group>
);

export const SchoolBench: React.FC<{ position?: Vec3; rotationY?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Vox kind="darkPlanks" position={[-0.85, 0.25, 0]} size={[0.16, 0.5, 0.56]} />
    <Vox kind="darkPlanks" position={[0.85, 0.25, 0]} size={[0.16, 0.5, 0.56]} />
    <Vox kind="planks" position={[0, 0.54, 0]} size={[2.1, 0.1, 0.62]} />
    <Vox kind="planks" position={[0, 0.92, -0.26]} size={[2.1, 0.36, 0.1]} />
  </group>
);

export const MelonStack: React.FC<{ position?: Vec3; squashed?: number }> = ({
  position = [0, 0, 0],
  squashed = 0,
}) => {
  const s = clamp01(squashed);
  const items: Vec3[] = [
    [-0.55, 0.26, 0.2],
    [0, 0.26, 0.2],
    [0.55, 0.26, 0.2],
    [-0.28, 0.26, -0.32],
    [0.28, 0.26, -0.32],
    [0, 0.72, -0.05],
  ];
  return (
    <group position={position}>
      {items.map((p, i) => (
        <group
          key={i}
          position={[p[0] * (1 + s * 0.28), p[1] * (1 - s * 0.72) + s * 0.08, p[2] * (1 + s * 0.28)]}
          scale={[1 + s * 0.35, 1 - s * 0.72, 1 + s * 0.35]}
        >
          <Block position={[0, 0, 0]} size={[0.48, 0.48, 0.48]} color="#68a828" />
          <Block position={[0, 0, 0]} size={[0.5, 0.48, 0.14]} color="#3a6e18" />
          {s > 0.45 ? <Block position={[0, 0.25, 0]} size={[0.42, 0.06, 0.42]} color="#e63e45" /> : null}
        </group>
      ))}
    </group>
  );
};

export const TownWell: React.FC<{ position?: Vec3 }> = ({ position = [0, 0, 0] }) => (
  <group position={position}>
    <Vox kind="cobble" position={[0, 0.48, -0.95]} size={[2.2, 0.96, 0.35]} />
    <Vox kind="cobble" position={[0, 0.48, 0.95]} size={[2.2, 0.96, 0.35]} />
    <Vox kind="cobble" position={[-0.95, 0.48, 0]} size={[0.35, 0.96, 1.55]} />
    <Vox kind="cobble" position={[0.95, 0.48, 0]} size={[0.35, 0.96, 1.55]} />
    <Block position={[0, 0.72, 0]} size={[1.55, 0.12, 1.55]} color="#2b95e8" emissive="#165ca8" emissiveIntensity={0.35} />
    {[-0.92, 0.92].flatMap((px) =>
      [-0.92, 0.92].map((pz) => (
        <Vox key={`wp_${px}_${pz}`} kind="log" position={[px, 1.75, pz]} size={[0.24, 1.85, 0.24]} />
      )),
    )}
    <Vox kind="planks" position={[0, 2.72, 0]} size={[2.6, 0.22, 2.6]} />
    <Vox kind="darkPlanks" position={[0, 2.95, 0]} size={[1.8, 0.24, 1.8]} />
  </group>
);

export const HayWagon: React.FC<{
  position?: Vec3;
  rotationY?: number;
  fire?: number;
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, fire = 0, time = 0 }) => {
  const f = clamp01(fire);
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {[-1.05, 1.05].flatMap((wx) =>
        [-0.78, 0.78].map((wz) => (
          <Block key={`w_${wx}_${wz}`} position={[wx, 0.36, wz]} size={[0.16, 0.72, 0.72]} color="#4d311c" />
        )),
      )}
      <Vox kind="planks" position={[0, 0.56, 0]} size={[2.5, 0.18, 1.45]} />
      <Vox kind="darkPlanks" position={[0, 0.92, -0.68]} size={[2.5, 0.55, 0.12]} />
      <Vox kind="darkPlanks" position={[0, 0.92, 0.68]} size={[2.5, 0.55, 0.12]} />
      <Block position={[-0.55, 1.05, 0]} size={[0.92, 0.82, 1.15]} color="#d9b438" />
      <Block position={[0.55, 1.05, 0]} size={[0.92, 0.82, 1.15]} color="#c9a22c" />
      <Block position={[0, 1.56, 0]} size={[1.1, 0.62, 0.95]} color="#e3c044" />
      <Block position={[-0.55, 1.05, 0]} size={[0.95, 0.08, 1.18]} color="#b8382c" />
      <Block position={[0.55, 1.05, 0]} size={[0.95, 0.08, 1.18]} color="#b8382c" />
      {f > 0.02 ? (
        <group position={[0, 1.75, 0]}>
          {[-0.68, -0.22, 0.24, 0.68].map((fx, i) => {
            const flicker = 0.75 + 0.35 * Math.sin(time * (13 + i * 3.1) + i * 1.9);
            const flameH = (0.68 + (i % 2) * 0.48) * f * flicker;
            return (
              <group key={i} position={[fx, flameH * 0.5, (i % 2 === 0 ? 1 : -1) * 0.18]}>
                <Block position={[0, 0, 0]} size={[0.34, flameH, 0.34]} color="#ff6214" emissive="#ff4800" emissiveIntensity={1.6} />
                <Block position={[0, flameH * 0.15, 0]} size={[0.2, flameH * 0.7, 0.2]} color="#ffd438" emissive="#ffaa00" emissiveIntensity={1.8} />
              </group>
            );
          })}
          <Smoke position={[0, 0.9 + f * 0.8, 0]} color="#42424a" />
          <pointLight position={[0, 1.2, 0.6]} color="#ff8533" intensity={8 * f} distance={14} decay={1.6} />
        </group>
      ) : null}
    </group>
  );
};
