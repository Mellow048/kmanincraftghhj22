import React, { useMemo } from "react";
import * as THREE from "three";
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
  useFilmTime,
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
import { MinecraftHeartBar } from "../../../Topics/Shared";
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
  MinecraftHeartBar,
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
  useFilmTime,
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
      bodyPitch: -0.18 * u,
      bodyYaw: -0.24 * u,
      torso: [0, 0, 0],
      head: [0.06 * u, 0.16 * u, 0],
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
      bodyPitch: -0.18 + s * 0.48,
      bodyYaw: -0.24 + s * 0.52,
      torso: [0, 0, 0],
      head: [0.06 - s * 0.12, 0.16 - s * 0.28, 0],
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
    bodyPitch: 0.30 - r * 0.18,
    bodyYaw: 0.28 - r * 0.18,
    torso: [0, 0, 0],
    head: [-0.06 + r * 0.06, -0.12 + r * 0.08, 0],
    armR: [-0.40 - r * 0.35, 0, 0],
    armL: [0.50 - r * 0.35, 0, -0.16],
    legR: [-0.40 + r * 0.2, 0, 0],
    legL: [0.33 - r * 0.18, 0, 0],
    kneeR: [0.56 - r * 0.25, 0, 0],
    kneeL: [0.27 - r * 0.12, 0, 0],
  };
}

/** Physical reach -> grip -> pull back (torso + head + arms pivot unified via bodyPitch/bodyYaw!). */
export function reachGrabPose(progress: number, high = true): Pose {
  const p = clamp01(progress);
  const base = getPose("idle", 0);
  if (p < 0.5) {
    const u = ease(p / 0.5);
    return {
      ...base,
      bodyY: high ? 0.05 * u : -0.1 * u,
      bodyPitch: (high ? -0.08 : 0.18) * u,
      bodyYaw: 0.18 * u,
      torso: [0, 0, 0],
      head: [(high ? -0.16 : 0.12) * u, -0.12 * u, 0],
      armR: [-(high ? 2.25 : 1.55) * u, 0, 0.05 * u],
      armL: [-0.45 * u, 0, -0.14 * u],
      legR: [-0.26 * u, 0, 0],
      legL: [0.16 * u, 0, 0],
    };
  }
  const r = ease((p - 0.5) / 0.5);
  return {
    ...base,
    bodyY: (high ? 0.05 : -0.1) * (1 - r),
    bodyPitch: (high ? -0.08 : 0.18) * (1 - r),
    bodyYaw: 0.18 * (1 - r),
    torso: [0, 0, 0],
    head: [(high ? -0.16 : 0.12) * (1 - r), 0, 0],
    armR: [-(high ? 2.25 : 1.55) * (1 - r) - 0.95 * r, 0, 0.05 * (1 - r)],
    armL: [-0.45 * (1 - r) - 0.25 * r, 0, -0.14],
    legR: [-0.26 * (1 - r), 0, 0],
    legL: [0.16 * (1 - r), 0, 0],
  };
}

/**
 * Natural connected crouch / kneel pose — `torso: [0, 0, 0]` so the head, shoulders, and torso
 * ALWAYS move together as ONE solid body via `bodyPitch` (ZERO disconnected floating head!).
 */
export function quickCrouchPose(progress: number, reach = true): Pose {
  const u = ease(clamp01(progress));
  const base = getPose("idle", 0);
  return {
    ...base,
    bodyY: -0.24 * u,
    bodyPitch: 0.22 * u,
    torso: [0, 0, 0],
    head: [-0.08 * u, 0, 0],
    armR: [reach ? -1.35 * u : -0.52 * u, 0, 0.06 * u],
    armL: [reach ? -0.95 * u : -0.45 * u, 0, -0.12 * u],
    legR: [-0.82 * u, 0, 0],
    legL: [-0.68 * u, 0, 0],
    kneeR: [1.32 * u, 0, 0],
    kneeL: [1.18 * u, 0, 0],
  };
}

/** Cautious comedic backward tiptoe pose (eyes locked forward on slime while stepping backward!). */
export function tiptoeBackPose(t: number, phase = 0): Pose {
  const base = getPose("idle", 0);
  const cyc = t * 9.5 + phase;
  const step = Math.sin(cyc);
  const lift = Math.abs(Math.cos(cyc));
  return {
    ...base,
    bodyY: 0.04 + lift * 0.06,
    bodyPitch: -0.10,
    torso: [0, 0, 0],
    head: [0.12, Math.sin(cyc * 0.5) * 0.06, 0],
    armR: [-1.15, 0, 0.32 + step * 0.08],
    armL: [-1.15, 0, -0.32 + step * 0.08],
    legR: [-0.28 + step * 0.42, 0, 0],
    legL: [-0.28 - step * 0.42, 0, 0],
    kneeR: [0.42 + Math.max(0, step) * 0.35, 0, 0],
    kneeL: [0.42 + Math.max(0, -step) * 0.35, 0, 0],
  };
}

/** Crisp cartoon gasp / shock recoil (unified bodyPitch, arms fly wide, slight hop-back!). */
export function shockRecoilPose(progress: number): Pose {
  const p = clamp01(progress);
  const snap = ease(Math.min(1, p * 3.4));
  const settle = ease(Math.max(0, (p - 0.35) / 0.65));
  const peak = snap * (1 - settle * 0.25);
  const base = getPose("idle", 0);
  return {
    ...base,
    bodyY: Math.sin(Math.min(1, p * 2.6) * Math.PI) * 0.18,
    bodyPitch: -0.20 * peak,
    torso: [0, 0, 0],
    head: [0.06 * peak, 0, 0],
    armR: [-2.38 * peak, 0, 0.56 * peak],
    armL: [-2.38 * peak, 0, -0.56 * peak],
    legR: [0.22 * peak, 0, 0],
    legL: [-0.14 * peak, 0, 0],
    kneeR: [0.28 * peak, 0, 0],
    kneeL: [0.28 * peak, 0, 0],
  };
}

/** Expressive full-body toss (water bucket splash / Holt's carrot throw — unified bodyPitch/bodyYaw!). */
export function tossPose(progress: number): Pose {
  const p = clamp01(progress);
  const base = getPose("idle", 0);
  if (p < 0.42) {
    const u = ease(p / 0.42);
    return {
      ...base,
      bodyPitch: -0.12 * u,
      bodyYaw: -0.26 * u,
      torso: [0, 0, 0],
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
    bodyPitch: -0.12 + s * 0.34,
    bodyYaw: -0.26 + s * 0.56,
    torso: [0, 0, 0],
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
  crown?: boolean;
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
  crown = false,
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
        {/* Gleaming Minecraft Golden King Crown perched right on top of the King Slime! */}
        {crown ? (
          <group position={[0, h + 0.02, 0]}>
            {/* Solid gold headband rim */}
            <Block position={[0, 0.16, h * 0.27]} size={[h * 0.62, 0.32, 0.14]} color="#ffd238" metalness={0.45} roughness={0.25} />
            <Block position={[0, 0.16, -h * 0.27]} size={[h * 0.62, 0.32, 0.14]} color="#e6b422" metalness={0.45} roughness={0.25} />
            <Block position={[-h * 0.27, 0.16, 0]} size={[0.14, 0.32, h * 0.56]} color="#f5c42e" metalness={0.45} roughness={0.25} />
            <Block position={[h * 0.27, 0.16, 0]} size={[0.14, 0.32, h * 0.56]} color="#f5c42e" metalness={0.45} roughness={0.25} />
            {/* Velvet crimson crown cushion inside */}
            <Block position={[0, 0.14, 0]} size={[h * 0.48, 0.22, h * 0.48]} color="#b81e2c" roughness={0.7} />
            {/* 8 regal golden crown spikes around the perimeter */}
            {[
              [-h * 0.27, h * 0.27, 0.36],
              [0, h * 0.27, 0.46],
              [h * 0.27, h * 0.27, 0.36],
              [-h * 0.27, 0, 0.38],
              [h * 0.27, 0, 0.38],
              [-h * 0.27, -h * 0.27, 0.36],
              [0, -h * 0.27, 0.42],
              [h * 0.27, -h * 0.27, 0.36],
            ].map(([sx, sz, sh], idx) => (
              <Block key={idx} position={[sx!, 0.32 + sh! * 0.5, sz!]} size={[0.18, sh!, 0.18]} color="#ffe05c" emissive="#d99a00" emissiveIntensity={0.25} metalness={0.5} roughness={0.22} />
            ))}
            {/* Glowing front ruby & side emerald jewels */}
            <Block position={[0, 0.17, h * 0.34]} size={[0.24, 0.18, 0.08]} color="#ff2b3d" emissive="#ff1a2c" emissiveIntensity={0.8} />
            <Block position={[-h * 0.19, 0.17, h * 0.33]} size={[0.14, 0.13, 0.07]} color="#2de86b" emissive="#18b84c" emissiveIntensity={0.65} />
            <Block position={[h * 0.19, 0.17, h * 0.33]} size={[0.14, 0.13, 0.07]} color="#2de86b" emissive="#18b84c" emissiveIntensity={0.65} />
            <Block position={[-h * 0.34, 0.17, 0]} size={[0.07, 0.15, 0.18]} color="#38b2ff" emissive="#1c8ce0" emissiveIntensity={0.65} />
            <Block position={[h * 0.34, 0.17, 0]} size={[0.07, 0.15, 0.18]} color="#38b2ff" emissive="#1c8ce0" emissiveIntensity={0.65} />
          </group>
        ) : null}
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

// ----------------------------------------------------------------------------- Authentic Pixel-Art Minecraft Fire, Spreading House Fires, Village Bakery & Harvest Fest Bunting!

let _fireTexCache: THREE.CanvasTexture[] | null = null;
function getMinecraftFireTextures(): THREE.CanvasTexture[] {
  if (_fireTexCache) return _fireTexCache;
  // 4 distinct 16x16 authentic serrated Minecraft flame animation frames (alpha-cut pixel art!)
  const frames: string[][] = [
    [
      ".......r........",
      "......rr....r...",
      ".....roo...rr...",
      "..r..roo..roo...",
      ".rr.rooo.rooo...",
      ".ro.ooyoooyoo.r.",
      ".rooooyyooyoorr.",
      ".ooyyyyyyyyoooy.",
      ".oyyywwyyyyyyyo.",
      "ooyywwwwyyyyyyoo",
      "ooywwwwwwyyyyyoo",
      "oyywwwwwwwyyyyyo",
      "oywwwwwwwwwyyyyo",
      "oywwwwwwwwwwyyyo",
      "ooyywwwwwwwyyyoo",
      ".ooyyyyyyyyyyoo.",
    ],
    [
      "...r............",
      "..rr.....r......",
      "..roo...rr...r..",
      "..rooo..roo.rr..",
      ".rooyoorooyoroo.",
      ".ooyyyoooyyoooo.",
      "rooyyyyoooyyyoo.",
      "ooyyyyyyyyyyyoor",
      "oyyywwyyyyyyyooy",
      "oyywwwwyyyyyyyyo",
      "oywwwwwwyyyyyyoo",
      "oywwwwwwwyyyyyoo",
      "oywwwwwwwwwyyyyo",
      "oyywwwwwwwwwyyyo",
      "ooywwwwwwwwyyyoo",
      ".ooyyyyyyyyyyoo.",
    ],
    [
      "..........r.....",
      "...r.....rr.....",
      "..rr....roo..r..",
      ".roo.r..rooorr..",
      ".rooorr.ooyooo..",
      ".ooyyoooyyyooor.",
      "rooyyyyooyyyyoo.",
      "ooyyyyyyyyyyyyo.",
      "oyyyyywwyyyyyyoo",
      "oyyyywwwwyyyyyoo",
      "oyyywwwwwwyyyyyo",
      "oyywwwwwwwwyyyyo",
      "oywwwwwwwwwwyyyo",
      "oywwwwwwwwwwyyyo",
      "ooywwwwwwwwyyyoo",
      ".ooyyyyyyyyyyoo.",
    ],
    [
      ".....r..........",
      "....rr......r...",
      ".r..roo....rr...",
      "rr..rooo..roo...",
      "roo.ooyoorooyor.",
      "ooyoooyyooyyyoo.",
      "ooyyyyyyyyyyyoo.",
      ".oyyywwyyyyyyoo.",
      "ooyywwwwyyyyyyoo",
      "oyywwwwwwyyyyyoo",
      "oywwwwwwwwyyyyyo",
      "oywwwwwwwwwyyyyo",
      "oywwwwwwwwwwyyyo",
      "oyywwwwwwwwwyyyo",
      "ooyywwwwwwwyyyoo",
      ".ooyyyyyyyyyyoo.",
    ],
  ];
  const palette: Record<string, string> = {
    r: "#e8340e",
    o: "#ff7a14",
    y: "#ffd028",
    w: "#fff6a8",
  };
  _fireTexCache = frames.map((grid) => {
    const canvas = document.createElement("canvas");
    canvas.width = 16;
    canvas.height = 16;
    const ctx = canvas.getContext("2d")!;
    ctx.clearRect(0, 0, 16, 16);
    for (let y = 0; y < 16; y++) {
      const row = grid[y]!;
      for (let x = 0; x < 16; x++) {
        const ch = row[x]!;
        if (palette[ch]) {
          ctx.fillStyle = palette[ch]!;
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }
    const tex = new THREE.CanvasTexture(canvas);
    tex.magFilter = THREE.NearestFilter;
    tex.minFilter = THREE.NearestFilter;
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.needsUpdate = true;
    return tex;
  });
  return _fireTexCache;
}

/**
 * Authentic Minecraft Fire Block!
 * Crisscrossing serrated pixel-art flame planes (`+` and `X` angled fire curtains, like real Minecraft fire!)
 * cycling crisp 16x16 pixel-art flame frames + rising tiny glowing ember pixels — ZERO bouncing solid cubes!
 */
export const MinecraftFire: React.FC<{
  position?: Vec3;
  scale?: number;
  intensity?: number;
  time?: number;
  seed?: number;
  smoke?: boolean;
  light?: boolean;
}> = ({
  position = [0, 0, 0],
  scale = 1,
  intensity = 1,
  time = 0,
  seed = 0,
  smoke = false,
  light = false,
}) => {
  const f = clamp01(intensity);
  const textures = useMemo(() => getMinecraftFireTextures(), []);
  if (f <= 0.02) return null;
  const frameA = Math.floor(Math.abs(time * 12 + seed * 3)) % textures.length;
  const frameB = (frameA + 2) % textures.length;
  const texA = textures[frameA]!;
  const texB = textures[frameB]!;
  const h = scale * (0.72 + 0.42 * f);
  const w = scale * (0.85 + 0.2 * f);
  const sway = Math.sin(time * 11 + seed * 2.1) * 0.05;

  return (
    <group position={position}>
      {/* Outer angled Minecraft-style flame curtain walls (like Minecraft's 4-sided sloped fire planes!) */}
      {[0, Math.PI / 2, Math.PI, -Math.PI / 2].map((ry, i) => (
        <mesh
          key={`wall_${i}`}
          position={[Math.sin(ry) * w * 0.24, h * 0.48, Math.cos(ry) * w * 0.24]}
          rotation={[0.14 + sway * (i % 2 === 0 ? 1 : -1), ry, 0]}
        >
          <planeGeometry args={[w, h]} />
          <meshBasicMaterial map={i % 2 === 0 ? texA : texB} transparent alphaTest={0.25} side={THREE.DoubleSide} toneMapped={false} />
        </mesh>
      ))}
      {/* Inner diagonal X-cross flame planes so fire stays rich and volumetric from EVERY camera angle */}
      {[Math.PI / 4, -Math.PI / 4].map((ry, i) => (
        <mesh key={`diag_${i}`} position={[0, h * 0.54, 0]} rotation={[0, ry, sway * (i === 0 ? 1 : -1)]}>
          <planeGeometry args={[w * 0.92, h * 1.18]} />
          <meshBasicMaterial map={i === 0 ? texB : texA} transparent alphaTest={0.25} side={THREE.DoubleSide} toneMapped={false} />
        </mesh>
      ))}
      {/* Rising pixel ember sparks */}
      {[0, 1, 2].map((ei) => {
        const u = ((time * 1.45 + seed * 0.37 + ei * 0.33) % 1 + 1) % 1;
        const ex = Math.sin(u * 5 + ei * 2.4 + seed) * w * 0.34;
        const ez = Math.cos(u * 4 + ei * 1.7 + seed) * w * 0.34;
        return (
          <mesh key={`emb_${ei}`} position={[ex, h * (0.35 + u * 1.15), ez]}>
            <boxGeometry args={[0.07 * scale, 0.07 * scale, 0.07 * scale]} />
            <meshBasicMaterial color={ei % 2 === 0 ? "#ffe066" : "#ff6b1a"} toneMapped={false} />
          </mesh>
        );
      })}
      {smoke ? <Smoke position={[0, h * 0.95, 0]} color="#3a3b42" /> : null}
      {light ? <pointLight position={[0, h * 0.7, 0.35]} color="#ff7f24" intensity={6 * f} distance={14} decay={1.6} /> : null}
    </group>
  );
};

/**
 * Spreading authentic Minecraft house fires lighting up roofs, eaves & walls around Harvest Square during the panic!
 */
export const SpreadingHouseFires: React.FC<{ base: Vec3; level: number; time: number }> = ({
  base,
  level,
  time,
}) => {
  if (level <= 0.02) return null;
  const spots: Array<{ p: Vec3; s: number; minL: number; smoke?: boolean }> = [
    // Right cottage closest to burning hay wagon (ignites first!)
    { p: [8.4, 2.2, -3.5], s: 1.55, minL: 0.2, smoke: true },
    { p: [9.4, 4.2, -4.6], s: 1.75, minL: 0.25 },
    { p: [8.5, 1.4, 4.8], s: 1.45, minL: 0.35 },
    { p: [9.6, 4.0, 6.4], s: 1.65, minL: 0.45, smoke: true },
    // North cottages behind the well (visible in almost every square shot!)
    { p: [6.0, 4.4, -10.8], s: 1.85, minL: 0.3, smoke: true },
    { p: [4.2, 2.0, -10.5], s: 1.4, minL: 0.4 },
    { p: [-5.8, 4.4, -10.8], s: 1.8, minL: 0.45, smoke: true },
    { p: [-4.0, 1.8, -10.5], s: 1.35, minL: 0.55 },
    // Left cottages (full panic encirclement!)
    { p: [-8.4, 2.2, -3.2], s: 1.55, minL: 0.5 },
    { p: [-9.5, 4.2, -4.2], s: 1.75, minL: 0.6, smoke: true },
    { p: [-8.5, 1.6, 5.4], s: 1.4, minL: 0.65 },
    { p: [-9.5, 4.0, 6.6], s: 1.6, minL: 0.72 },
  ];
  return (
    <group>
      {spots.map((sp, i) => {
        const local = clamp01((level - sp.minL) / 0.35);
        if (local <= 0.02) return null;
        return (
          <MinecraftFire
            key={i}
            position={on(base, sp.p[0], sp.p[1], sp.p[2])}
            scale={sp.s}
            intensity={local}
            time={time}
            seed={i * 1.7 + 3}
            smoke={Boolean(sp.smoke)}
            light={i % 4 === 0}
          />
        );
      })}
    </group>
  );
};

/**
 * Festive Harvest Fair Colorful Triangle Bunting / Pennant Garland!
 * Sagging rope stretched between cottages/lamp posts with stepped Minecraft colorful triangle flags!
 */
export const HarvestBunting: React.FC<{
  from: Vec3;
  to: Vec3;
  sag?: number;
  count?: number;
  seed?: number;
}> = ({ from, to, sag = 0.75, count = 13, seed = 0 }) => {
  const colors = ["#e83b3b", "#ffd238", "#ff8224", "#34cc5c", "#34a6ff", "#a855f7"];
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const dz = to[2] - from[2];
  const spanYaw = Math.atan2(dx, dz);
  const segCount = count + 1;
  return (
    <group>
      {/* Sagging brown rope segments */}
      {Array.from({ length: segCount }, (_, i) => {
        const u0 = i / segCount;
        const u1 = (i + 1) / segCount;
        const um = (u0 + u1) * 0.5;
        const y0 = from[1] + dy * u0 - 4 * sag * u0 * (1 - u0);
        const y1 = from[1] + dy * u1 - 4 * sag * u1 * (1 - u1);
        const x = from[0] + dx * um;
        const y = (y0 + y1) * 0.5;
        const z = from[2] + dz * um;
        const segHoriz = Math.hypot(dx, dz) / segCount;
        const segLen = Math.hypot(segHoriz, y1 - y0);
        const pitch = -Math.atan2(y1 - y0, segHoriz);
        return (
          <group key={`r_${i}`} position={[x, y, z]} rotation={[0, spanYaw, 0]}>
            <Block position={[0, 0, 0]} rotation={[pitch, 0, 0]} size={[0.055, 0.055, segLen + 0.03]} color="#4a311e" castShadow={false} />
          </group>
        );
      })}
      {/* Colorful hanging Minecraft voxel triangles (pennants) along the sagging rope */}
      {Array.from({ length: count }, (_, i) => {
        const u = (i + 0.5) / count;
        const x = from[0] + dx * u;
        const y = from[1] + dy * u - 4 * sag * u * (1 - u);
        const z = from[2] + dz * u;
        const col = colors[(i + seed) % colors.length]!;
        return (
          <group key={`f_${i}`} position={[x, y, z]} rotation={[0, spanYaw, 0]}>
            {/* Stepped pixel-art triangle pennant pointing downward */}
            <Block position={[0, -0.09, 0]} size={[0.05, 0.14, 0.42]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
            <Block position={[0, -0.23, 0]} size={[0.05, 0.14, 0.30]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
            <Block position={[0, -0.37, 0]} size={[0.05, 0.14, 0.18]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
            <Block position={[0, -0.49, 0]} size={[0.05, 0.10, 0.08]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
          </group>
        );
      })}
    </group>
  );
};

/**
 * Charming Village Bakery with REAL Wooden Bakery Door, Red-and-White Striped Awning,
 * Warm Glowing Bread Window & Bold "BAKERY" Sign! Faces `+X` directly onto Main Street!
 */
export const VillageBakery: React.FC<{ position?: Vec3; night?: boolean }> = ({
  position = [0, 0, 0],
  night = false,
}) => (
  <group position={position}>
    {/* Main warm brick & cream bakery building (front facade flush at local x = +2.0) */}
    <Vox kind="cobble" position={[0, 0.45, 0]} size={[4.0, 0.9, 5.8]} />
    <Vox kind="bricks" tint="#c2644e" position={[0, 2.3, 0]} size={[4.0, 2.8, 5.8]} />
    {/* Dark oak corner timber framing */}
    {[-1.95, 1.95].flatMap((tx) =>
      [-2.85, 2.85].map((tz) => (
        <Vox key={`t_${tx}_${tz}`} kind="log" position={[tx, 1.9, tz]} size={[0.26, 3.8, 0.26]} />
      )),
    )}
    {/* Pitched bakery roof + cozy brick chimney with bread-oven smoke */}
    <Vox kind="darkPlanks" position={[0, 3.9, 0]} size={[4.6, 0.38, 6.4]} />
    <Vox kind="darkPlanks" position={[0, 4.32, 0]} size={[3.6, 0.46, 5.8]} />
    <Vox kind="bricks" tint="#9e4d3c" position={[-0.8, 5.0, -1.6]} size={[0.9, 1.4, 0.9]} />
    <Smoke position={[-0.8, 5.8, -1.6]} color="#d8d4cc" />

    {/* REAL RECESSED OAK WOODEN BAKERY DOOR (front face x = +2.02, centered at z = 0!) */}
    <group position={[2.02, 0, 0]}>
      {/* Stone doorstep */}
      <Vox kind="stoneBrick" position={[0.28, 0.08, 0]} size={[0.6, 0.16, 1.55]} />
      {/* Dark oak door frame */}
      <Block position={[0.04, 1.12, -0.62]} size={[0.16, 2.24, 0.14]} color="#4a2e1a" />
      <Block position={[0.04, 1.12, 0.62]} size={[0.16, 2.24, 0.14]} color="#4a2e1a" />
      <Block position={[0.04, 2.22, 0]} size={[0.18, 0.16, 1.38]} color="#4a2e1a" />
      {/* Real Minecraft Oak Wooden Door panel + upper window grilles + brass doorknob */}
      <Block position={[0.02, 1.08, 0]} size={[0.09, 2.12, 1.1]} color="#8f6034" />
      <Block position={[0.07, 1.58, -0.22]} size={[0.03, 0.32, 0.26]} color="#ffe599" emissive="#ffb84d" emissiveIntensity={night ? 0.9 : 0.45} />
      <Block position={[0.07, 1.58, 0.22]} size={[0.03, 0.32, 0.26]} color="#ffe599" emissive="#ffb84d" emissiveIntensity={night ? 0.9 : 0.45} />
      <Block position={[0.08, 1.02, 0.38]} size={[0.06, 0.14, 0.09]} color="#ffd24c" metalness={0.5} roughness={0.25} />
    </group>

    {/* Warm Bakery Display Window with fresh golden Bread Loaves on right side (z = +1.75) */}
    <group position={[2.03, 1.45, 1.75]}>
      <Block position={[0, 0, 0]} size={[0.12, 1.15, 1.45]} color="#4a2e1a" />
      <Block position={[0.04, 0, 0]} size={[0.06, 0.92, 1.2]} color="#ffe9b0" emissive="#ffbe55" emissiveIntensity={night ? 0.95 : 0.4} />
      {/* Window sill shelf + 2 golden bread loaves! */}
      <Vox kind="planks" position={[0.24, -0.58, 0]} size={[0.45, 0.12, 1.45]} />
      <Block position={[0.24, -0.44, -0.28]} size={[0.24, 0.16, 0.42]} color="#d98b32" />
      <Block position={[0.24, -0.44, 0.28]} size={[0.24, 0.16, 0.42]} color="#e69a3c" />
    </group>

    {/* Red & Cream Striped Bakery Awning overhanging the entrance */}
    <group position={[2.52, 2.52, 0.25]} rotation={[0, 0, -0.22]}>
      {[-2.0, -1.35, -0.7, -0.05, 0.6, 1.25, 1.9].map((az, i) => (
        <Block key={i} position={[0, 0, az]} size={[1.15, 0.12, 0.64]} color={i % 2 === 0 ? "#d9342b" : "#faf3e0"} />
      ))}
    </group>

    {/* Crisp "BAKERY" wooden signboard mounted above the awning */}
    <Sign position={[2.12, 3.3, 0.0]} rotationY={Math.PI / 2} title="BAKERY" />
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
        <group position={[0, 1.42, 0]}>
          <MinecraftFire position={[0, 0.42, 0]} scale={1.55} intensity={f} time={time} seed={1} smoke light />
          <MinecraftFire position={[-0.75, 0.05, 0.25]} scale={1.15} intensity={f} time={time} seed={4} />
          <MinecraftFire position={[0.75, 0.05, -0.22]} scale={1.15} intensity={f} time={time} seed={7} />
          <MinecraftFire position={[0.35, 0.15, 0.42]} scale={0.95} intensity={f} time={time} seed={11} />
        </group>
      ) : null}
    </group>
  );
};
