import React, { useMemo, useRef } from "react";
import { useFrame } from "@react-three/fiber";
import * as THREE from "three";
import {
  Block,
  Dust,
  FloatingHeart as FloatingHearts,
  GodRay,
  LightPool,
  OpenBookPage,
  OpeningChest,
  ServerNameTag,
  ServerPlayer,
  Sign,
  Vox,
  cam,
  clamp01,
  ease,
  pop,
  ramp,
  storyScene,
} from "../../../Topics/ServerLore";
import type { Timing, Vec3 } from "../../../Topics/ServerLore";
import { MinecraftAvatar, blendPose, getPose, moveBetween, useFilmTime } from "../../engine";
import type { Pose } from "../../engine";
import { IronGolem } from "../../../Topics/InThisTown/villagers";
import { SubscribeSign } from "../../../Topics/InThisTown/creatures";
import { Puffs, SoundRings } from "../../../Topics/Shared";
import timingData from "./timing.json";

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [base[0] + dx, base[1] + dy, base[2] + dz];
export const subActor = (key: string) => ({ key, center: [0, 0.95, 0] as Vec3, size: [0.65, 1.9, 0.55] as Vec3, body: [0.35, 1.9] as [number, number] });
export const subProp = (key: string, center: Vec3, size: Vec3) => ({ key, center, size });

export const timing = timingData as Timing;
export const WORD_INDEX = new Map<string, Map<string, number>>();
for (const c of (timingData as { cues: Array<{ id: string; start: number; words?: Array<{ word: string; start: number }> }> }).cues) {
  const m = new Map<string, number>();
  for (const w of c.words ?? []) {
    const k = w.word.toLowerCase().replace(/[^a-z0-9]/g, "");
    if (!m.has(k)) m.set(k, w.start - c.start);
  }
  WORD_INDEX.set(c.id, m);
}
export function wordAt(cueId: string, word: string, fallback = 0.35): number {
  return WORD_INDEX.get(cueId)?.get(word.toLowerCase().replace(/[^a-z0-9]/g, "")) ?? fallback;
}

export const PLACE = {
  market: [0, 0, 0] as Vec3,
  meadow: [0, 0, 96] as Vec3,
  forest: [0, 0, 192] as Vec3,
  bedroom: [0, 0, 288] as Vec3,
  cabin: [0, 0, 384] as Vec3,
  sanctuary: [0, 0, 480] as Vec3,
};

/** Exact Y yaw turning `from` squarely toward 3D `to` (`+Z` forward convention). */
export function faceTo(from: Vec3, to: Vec3): number {
  return Math.atan2(to[0] - from[0], to[2] - from[2]);
}

/** Energetic clock scaling for snappy Minecraft avatar animations. */
export function fastClock(t: number, mult = 1.9, phase = 0): number {
  return t * mult + phase;
}

/** Build a complete Pose from partial joint overrides on top of idle. */
function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/** Expressive sad/bowed-head pose with gentle breathing sway (unified bodyPitch, torso stays bolted!). */
export function sadPose(t = 0): Pose {
  return mkPose({
    bodyPitch: 0.12 + Math.sin(t * 2.2) * 0.02,
    torso: [0, 0, 0],
    head: [0.24 + Math.sin(t * 2.2) * 0.03, 0, 0],
    armR: [0.08, 0, -0.06],
    armL: [0.08, 0, 0.06],
    bodyY: -0.04,
  });
}

/**
 * Full-body VERTICAL overhead chop pose (for Rico's Diamond Axe cleaving Owen's fence gate!).
 * Unified `bodyPitch` + `bodyYaw` keeps head, shoulders & torso locked as ONE rigid Minecraft body!
 */
export function chopPose(progress: number): Pose {
  const p = clamp01(progress);
  if (p < 0.36) {
    const u = ease(p / 0.36);
    return mkPose({
      bodyPitch: -0.18 * u,
      bodyYaw: -0.24 * u,
      torso: [0, 0, 0],
      head: [0.08 * u, 0.2 * u, 0],
      armR: [-2.94 * u, -0.06 * u, -0.06 * u],
      armL: [-0.55 * u, 0, 0.32 * u],
      legR: [-0.24 * u, 0, 0],
      legL: [0.3 * u, 0, 0],
      bodyY: 0.05 * u,
    });
  }
  if (p < 0.72) {
    const u = ease((p - 0.36) / 0.36);
    return mkPose({
      bodyPitch: -0.18 + 0.46 * u,
      bodyYaw: -0.24 + 0.52 * u,
      torso: [0, 0, 0],
      head: [0.08 - 0.16 * u, 0.2 - 0.34 * u, 0],
      armR: [-2.94 + 2.58 * u, -0.06 + 0.1 * u, -0.06],
      armL: [-0.55 + 1.0 * u, 0, 0.32 + 0.2 * u],
      legR: [-0.24 + 0.62 * u, 0, 0],
      legL: [0.3 - 0.66 * u, 0, 0],
      bodyY: 0.05 - 0.14 * u,
    });
  }
  const u = ease((p - 0.72) / 0.28);
  return mkPose({
    bodyPitch: 0.28 - 0.18 * u,
    bodyYaw: 0.28 - 0.18 * u,
    torso: [0, 0, 0],
    head: [-0.08 + 0.08 * u, -0.14 + 0.1 * u, 0],
    armR: [-0.36 - 0.32 * u, 0.04 * (1 - u), -0.04],
    armL: [0.45 - 0.35 * u, 0, 0.52 - 0.32 * u],
    legR: [0.38 - 0.24 * u, 0, 0],
    legL: [-0.36 + 0.22 * u, 0, 0],
    bodyY: -0.09 + 0.07 * u,
  });
}

/** Physical reach / trade / hang-sign pose (unified bodyPitch + bodyYaw, ZERO torso disconnect!). */
export function reachGrabPose(progress: number, high = false): Pose {
  const p = clamp01(progress);
  const armTarget = high ? -2.28 : -1.48;
  if (p < 0.48) {
    const u = ease(p / 0.48);
    return mkPose({
      bodyPitch: (high ? -0.08 : 0.12) * u,
      bodyYaw: -0.12 * u,
      torso: [0, 0, 0],
      head: [(high ? -0.24 : 0.06) * u, 0.1 * u, 0],
      armR: [armTarget * u, 0.08 * u, -0.06 * u],
      armL: [-0.32 * u, 0, 0.18 * u],
      legR: [0.16 * u, 0, 0],
      legL: [-0.16 * u, 0, 0],
      bodyY: high ? 0.05 * u : -0.04 * u,
    });
  }
  const u = ease((p - 0.48) / 0.52);
  return mkPose({
    bodyPitch: (high ? -0.08 : 0.12) * (1 - u),
    bodyYaw: -0.12 + 0.22 * u,
    torso: [0, 0, 0],
    head: [(high ? -0.24 : 0.06) * (1 - u), 0.1 * (1 - u), 0],
    armR: [armTarget + (-0.95 - armTarget) * u, 0.08 * (1 - u), -0.06],
    armL: [-0.32 - 0.24 * u, 0, 0.18],
    legR: [0.16 * (1 - u), 0, 0],
    legL: [-0.16 * (1 - u), 0, 0],
    bodyY: (high ? 0.05 : -0.04) * (1 - u),
  });
}

/**
 * Natural connected crouch / kneel pose (petting Grandpa wolf, tagging pets, dropping Anvil!).
 * `torso: [0, 0, 0]` ensures head, shoulders, arms & torso ALWAYS move together cleanly via `bodyPitch`!
 */
export function quickCrouchPose(progress: number, reach = true): Pose {
  const u = ease(clamp01(progress));
  return mkPose({
    bodyPitch: 0.22 * u,
    torso: [0, 0, 0],
    head: [0.06 * u, 0, 0],
    armR: [(reach ? -1.32 : -0.58) * u, 0, -0.06 * u],
    armL: [(reach ? -0.96 : -0.46) * u, 0, 0.12 * u],
    legR: [-0.84 * u, 0, 0],
    legL: [-0.68 * u, 0, 0],
    kneeR: [1.34 * u, 0, 0],
    kneeL: [1.18 * u, 0, 0],
    bodyY: -0.24 * u,
  });
}

/** Two-handed physical chest-lid lift pose (unified bodyPitch, ZERO torso disconnect!). */
export function openChestPose(progress: number): Pose {
  const p = clamp01(progress);
  if (p < 0.4) {
    const u = ease(p / 0.4);
    return mkPose({
      bodyPitch: 0.22 * u,
      torso: [0, 0, 0],
      head: [0.12 * u, 0, 0],
      armR: [-1.25 * u, 0, -0.08 * u],
      armL: [-1.25 * u, 0, 0.08 * u],
      legR: [-0.28 * u, 0, 0],
      legL: [-0.28 * u, 0, 0],
      kneeR: [0.42 * u, 0, 0],
      kneeL: [0.42 * u, 0, 0],
      bodyY: -0.08 * u,
    });
  }
  const u = ease((p - 0.4) / 0.6);
  return mkPose({
    bodyPitch: 0.22 - 0.14 * u,
    torso: [0, 0, 0],
    head: [0.12 - 0.06 * u, 0, 0],
    armR: [-1.25 - 0.65 * u, 0, -0.14],
    armL: [-1.25 - 0.65 * u, 0, 0.14],
    legR: [-0.28 * (1 - u), 0, 0],
    legL: [-0.28 * (1 - u), 0, 0],
    kneeR: [0.42 * (1 - u), 0, 0],
    kneeL: [0.42 * (1 - u), 0, 0],
    bodyY: -0.08 + 0.08 * u,
  });
}

/** Two-handed book reading pose (Server Owner actually holds & reads the open book!). */
export function holdBookPose(progress: number): Pose {
  const u = ease(clamp01(progress));
  return mkPose({
    bodyPitch: 0.06 * u,
    torso: [0, 0, 0],
    head: [0.28 * u, 0, 0],
    armR: [-1.28 * u, -0.28 * u, -0.1 * u],
    armL: [-1.28 * u, 0.28 * u, 0.1 * u],
    legR: [0.04 * u, 0, 0],
    legL: [-0.04 * u, 0, 0],
    bodyY: -0.02 * u,
  });
}

/** Tender hand-on-shoulder comfort pose (Owen's mom gently comforting him at his desk). */
export function restHandPose(progress: number): Pose {
  const u = ease(clamp01(progress));
  return mkPose({
    bodyPitch: 0.14 * u,
    bodyYaw: -0.1 * u,
    torso: [0, 0, 0],
    head: [0.14 * u, 0.08 * u, 0.06 * u],
    armR: [-1.15 * u, -0.18 * u, -0.08 * u],
    armL: [-0.25 * u, 0, 0.1 * u],
    legR: [0.06 * u, 0, 0],
    legL: [-0.06 * u, 0, 0],
    bodyY: -0.04 * u,
  });
}

/** Snappy shock/recoil pose (unified bodyPitch, ZERO torso disconnect!). */
export function shockRecoilPose(t: number): Pose {
  const u = ease(clamp01(t * 2.8));
  return blendPose(
    getPose("idle", 0),
    mkPose({
      bodyPitch: -0.16,
      torso: [0, 0, 0],
      head: [-0.04, Math.sin(t * 14) * 0.07, 0],
      armR: [-1.7, 0, -0.45],
      armL: [-1.7, 0, 0.45],
      legR: [-0.14, 0, 0],
      legL: [0.14, 0, 0],
      bodyY: 0.06,
    }),
    u,
  );
}

export {
  Block,
  Dust,
  FloatingHearts,
  GodRay,
  IronGolem,
  LightPool,
  OpenBookPage,
  OpeningChest,
  Puffs,
  ServerNameTag,
  ServerPlayer,
  Sign,
  SoundRings,
  SubscribeSign,
  Vox,
  cam,
  clamp01,
  ease,
  moveBetween,
  pop,
  ramp,
  storyScene,
};

/** 3D Minecraft Emerald Gem (world/floating prop). */
export const EmeraldGem: React.FC<{ position?: Vec3; scale?: number; spin?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
  spin = 0,
}) => (
  <group position={position} rotation={[0, spin, 0]} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.24, 0.32, 0.12]} color="#1fe066" emissive="#10b84e" emissiveIntensity={0.35} />
    <Block position={[0, 0.02, 0.04]} size={[0.14, 0.22, 0.08]} color="#7cffaa" emissive="#48f084" emissiveIntensity={0.45} castShadow={false} />
  </group>
);

/** Emerald physically held inside `<MinecraftAvatar>` right hand pivot (`[0, -11*PX, 0]`). */
export const HeldEmerald: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.05, 0.14]} rotation={[Math.PI * 0.5, 0, 0]} scale={scale}>
    <EmeraldGem scale={0.95} />
  </group>
);

/** Crisp 3D Minecraft Name Tag with leather string loop, gold grommet, and parchment label. */
export const NameTag3D: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
  glow?: number;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, glow = 0.2 }) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.42, 0.22, 0.04]} color="#e8d6a8" emissive="#ffe599" emissiveIntensity={glow} />
    <Block position={[0.04, 0.03, 0.024]} size={[0.22, 0.032, 0.01]} color="#4a3924" castShadow={false} />
    <Block position={[0.02, -0.035, 0.024]} size={[0.18, 0.028, 0.01]} color="#6b563a" castShadow={false} />
    <Block position={[-0.14, 0, 0]} size={[0.06, 0.06, 0.055]} color="#d8a832" />
    <Block position={[-0.24, 0.06, 0]} rotation={[0, 0, 0.6]} size={[0.18, 0.028, 0.028]} color="#a8b4be" metalness={0.4} roughness={0.4} />
    <Block position={[-0.24, -0.06, 0]} rotation={[0, 0, -0.6]} size={[0.18, 0.028, 0.028]} color="#a8b4be" metalness={0.4} roughness={0.4} />
  </group>
);

/** Name Tag physically held inside `<MinecraftAvatar>` right hand pivot (`[0, -11*PX, 0]`). */
export const HeldNameTag: React.FC<{ scale?: number; glow?: number }> = ({ scale = 1, glow = 0.35 }) => (
  <group position={[0, -0.06, 0.2]} rotation={[Math.PI * 0.42, 0, 0.15]} scale={scale}>
    <NameTag3D scale={1.0} glow={glow} />
  </group>
);

/** Signed Book physically held inside `<MinecraftAvatar>` right hand pivot (`[0, -11*PX, 0]`). */
export const HeldSignedBook: React.FC<{ open?: boolean; scale?: number }> = ({ open = true, scale = 1 }) => (
  <group position={[-0.14, -0.04, 0.24]} rotation={[Math.PI * 0.42, 0, 0]} scale={scale}>
    {open ? (
      <>
        <Block position={[-0.14, 0, 0]} rotation={[0, 0.28, 0]} size={[0.26, 0.34, 0.035]} color="#f5ebd2" emissive="#ffe5a3" emissiveIntensity={0.22} />
        <Block position={[0.14, 0, 0]} rotation={[0, -0.28, 0]} size={[0.26, 0.34, 0.035]} color="#f5ebd2" emissive="#ffe5a3" emissiveIntensity={0.22} />
        <Block position={[0, 0, -0.03]} size={[0.06, 0.36, 0.04]} color="#7a3e1c" />
        <Block position={[-0.14, 0.06, 0.025]} rotation={[0, 0.28, 0]} size={[0.16, 0.022, 0.01]} color="#4a3824" castShadow={false} />
        <Block position={[0.14, 0.04, 0.025]} rotation={[0, -0.28, 0]} size={[0.16, 0.022, 0.01]} color="#4a3824" castShadow={false} />
      </>
    ) : (
      <>
        <Block position={[0, 0, 0]} size={[0.26, 0.34, 0.08]} color="#7a3e1c" />
        <Block position={[0, 0, 0.045]} size={[0.18, 0.06, 0.015]} color="#f0c432" castShadow={false} />
      </>
    )}
  </group>
);

/**
 * VERTICAL-PLANE Minecraft Diamond Axe for Rico's right hand (`[0, -11*PX, 0]`):
 * Blade is THIN along `X` (0.065m) and extends FORWARD along `+Z` (`Y-Z` plane)!!
 * Rotating `[Math.PI * 0.68, 0, 0]` aligns the gleaming cyan cutting edge directly forward & down
 * so `chopPose` (`armR[0]: -2.94 -> -0.38`) delivers a RAZOR-SHARP VERTICAL CHOP!
 */
export const HeldDiamondAxe: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.04, 0.05]} rotation={[Math.PI * 0.68, 0, 0]} scale={scale}>
    {/* Sturdy oak handle along +Y */}
    <Block position={[0, 0.38, 0]} size={[0.072, 0.86, 0.072]} color="#6b4423" />
    {/* Axe poll & gleaming cyan blade extending FORWARD along +Z (vertical Y-Z plane!) */}
    <Block position={[0, 0.66, 0.14]} size={[0.068, 0.28, 0.30]} color="#45e6e0" emissive="#1ec4c0" emissiveIntensity={0.4} />
    <Block position={[0, 0.56, 0.24]} size={[0.05, 0.30, 0.14]} color="#88fff8" emissive="#42e8e0" emissiveIntensity={0.55} castShadow={false} />
    {/* Back poll nub */}
    <Block position={[0, 0.68, -0.07]} size={[0.068, 0.16, 0.1]} color="#25b2ad" />
  </group>
);

/** Legacy world-mounted Diamond Axe alias (vertical Y-Z plane). */
export const DiamondAxe: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.38, 0]} size={[0.072, 0.86, 0.072]} color="#6b4423" />
    <Block position={[0, 0.66, 0.14]} size={[0.068, 0.28, 0.30]} color="#45e6e0" emissive="#1ec4c0" emissiveIntensity={0.4} />
    <Block position={[0, 0.56, 0.24]} size={[0.05, 0.30, 0.14]} color="#88fff8" emissive="#42e8e0" emissiveIntensity={0.55} castShadow={false} />
  </group>
);

/** Authentic stepped dark-iron Minecraft Anvil (`6.sorry` apology drop). */
export const IronAnvil: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.14, 0]} size={[0.82, 0.28, 0.82]} color="#3a3d42" metalness={0.35} roughness={0.55} />
    <Block position={[0, 0.36, 0]} size={[0.54, 0.16, 0.62]} color="#484c52" metalness={0.35} roughness={0.55} />
    <Block position={[0, 0.54, 0]} size={[0.42, 0.22, 0.5]} color="#34383d" metalness={0.35} roughness={0.55} />
    <Block position={[0, 0.78, 0]} size={[0.96, 0.28, 0.68]} color="#52575e" metalness={0.4} roughness={0.45} />
    <Block position={[0, 0.925, 0]} size={[0.88, 0.02, 0.58]} color="#6c727a" castShadow={false} />
  </group>
);

/** Diamond armor helmet & chestplate worn by flexing SMP friends / bully Rico. */
export const DiamondHelmet: React.FC = () => (
  <group position={[0, 0.24, 0]}>
    <Block position={[0, 0.05, 0]} size={[0.56, 0.16, 0.56]} color="#3ce0dc" emissive="#1aa8a6" emissiveIntensity={0.22} />
    <Block position={[-0.27, -0.08, 0]} size={[0.06, 0.24, 0.54]} color="#2dc8c4" />
    <Block position={[0.27, -0.08, 0]} size={[0.06, 0.24, 0.54]} color="#2dc8c4" />
    <Block position={[0, -0.08, -0.27]} size={[0.54, 0.24, 0.06]} color="#2dc8c4" />
    <Block position={[0, -0.01, 0.27]} size={[0.12, 0.14, 0.06]} color="#6cf7f2" />
  </group>
);

export const DiamondChest: React.FC = () => (
  <group position={[0, 0.32, 0]}>
    <Block position={[0, 0, 0]} size={[0.54, 0.68, 0.3]} color="#3adcd8" emissive="#18a6a2" emissiveIntensity={0.18} />
    <Block position={[0, 0.12, 0.155]} size={[0.22, 0.18, 0.02]} color="#7cfff9" castShadow={false} />
  </group>
);

/** Warm golden-framed desk photo showing Grandpa & Owen smiling with a yellow wolf (`3.photo`). */
export const FramedGrandpaPhoto: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.26, 0]} size={[0.52, 0.56, 0.05]} color="#8b5a2b" />
    <Block position={[0, 0.26, 0.026]} size={[0.42, 0.46, 0.012]} color="#9fd4f5" castShadow={false} />
    <Block position={[0, 0.1, 0.032]} size={[0.42, 0.14, 0.01]} color="#5ca642" castShadow={false} />
    <Block position={[-0.08, 0.34, 0.036]} size={[0.12, 0.12, 0.012]} color="#edd0b2" castShadow={false} />
    <Block position={[-0.08, 0.41, 0.038]} size={[0.13, 0.04, 0.012]} color="#dfe3ea" castShadow={false} />
    <Block position={[-0.08, 0.21, 0.036]} size={[0.14, 0.15, 0.012]} color="#4d6e54" castShadow={false} />
    <Block position={[0.09, 0.28, 0.036]} size={[0.1, 0.1, 0.012]} color="#efd0b2" castShadow={false} />
    <Block position={[0.09, 0.34, 0.038]} size={[0.11, 0.035, 0.012]} color="#5a3820" castShadow={false} />
    <Block position={[0.09, 0.18, 0.036]} size={[0.11, 0.11, 0.012]} color="#3d6e9c" castShadow={false} />
    <Block position={[0.01, 0.11, 0.038]} size={[0.08, 0.06, 0.012]} color="#e0e2e6" castShadow={false} />
    <Block position={[0.01, 0.13, 0.04]} size={[0.08, 0.015, 0.01]} color="#ffd84a" castShadow={false} />
    <Block position={[0, 0.14, -0.1]} rotation={[0.38, 0, 0]} size={[0.12, 0.32, 0.03]} color="#69421e" />
  </group>
);

/** Grandpa character for warm IRL memory flashback (`3.teach`). */
export const GrandpaActor: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: "idle" | "talk" | "point" | "sit" | "wave" | "cheer";
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, animation = "talk", time }) => (
  <MinecraftAvatar
    position={position}
    rotationY={rotationY}
    outfit="hoodie"
    skin="#e8c3a2"
    hair="#dde2e8"
    hairLayer
    colors={{ torso: "#4a6b54", arms: "#3f5c48", legs: "#3b3e48" }}
    shoes="#5c422c"
    animation={animation}
    face="smile"
    blink
    time={time}
  />
);

/**
 * TRUE World-Space Camera-Facing Billboard NameTag!
 * Inverts any parent group rotation (`parentWorldQuat.invert().multiply(camera.quaternion)`)
 * so pet & player name tags ALWAYS face the camera dead-on — NEVER sideways or backwards!
 */
export const CameraNameTag: React.FC<{
  text: string;
  position?: Vec3;
  scale?: number;
  color?: string;
}> = ({ text, position = [0, 0, 0], scale = 0.8, color = "#ffffff" }) => {
  const ref = useRef<THREE.Group>(null);
  const parentQuat = useMemo(() => new THREE.Quaternion(), []);
  const camQuat = useMemo(() => new THREE.Quaternion(), []);
  useFrame(({ camera }) => {
    const g = ref.current;
    if (!g) return;
    camera.updateMatrixWorld();
    camera.getWorldQuaternion(camQuat);
    if (g.parent) {
      g.parent.updateWorldMatrix(true, false);
      g.parent.getWorldQuaternion(parentQuat);
      g.quaternion.copy(parentQuat).invert().multiply(camQuat);
    } else {
      g.quaternion.copy(camQuat);
    }
  });
  return (
    <group ref={ref} position={position}>
      <ServerNameTag text={text} position={[0, 0, 0]} scale={scale} color={color} rotationY={0} />
    </group>
  );
};

/**
 * Authentic Cute 4-Legged Minecraft Red Fox (matching WolfPet & SheepPet!)
 * with pointy black-tipped ears, white-tipped swishing bushy tail, black paws & crisp CameraNameTag!
 */
export const FoxPet: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
  nameTag?: string;
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1, nameTag, time }) => {
  const clock = useFilmTime();
  const t = time ?? clock;
  const swish = Math.sin(t * 6.2) * 0.32;
  const bob = Math.abs(Math.sin(t * 4.5)) * 0.03;
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      {/* Sleek low fox torso */}
      <group position={[0, 0.34 + bob, 0]}>
        <Block position={[0, 0, 0]} size={[0.34, 0.28, 0.62]} color="#e06c1f" />
        {/* Creamy white chest fluff */}
        <Block position={[0, -0.04, 0.24]} size={[0.28, 0.2, 0.18]} color="#f7efe2" />
        {/* Expressive Minecraft Fox Head */}
        <group position={[0, 0.08, 0.44]} rotation={[Math.sin(t * 2.6) * 0.07, 0, 0]}>
          <Block position={[0, 0, 0]} size={[0.38, 0.3, 0.34]} color="#e67322" />
          {/* White lower cheeks */}
          <Block position={[0, -0.09, 0.05]} size={[0.39, 0.1, 0.26]} color="#f7efe2" />
          {/* Pointed orange & dark-tipped ears */}
          <Block position={[-0.13, 0.22, -0.04]} size={[0.1, 0.16, 0.08]} color="#d46218" />
          <Block position={[0.13, 0.22, -0.04]} size={[0.1, 0.16, 0.08]} color="#d46218" />
          <Block position={[-0.13, 0.28, -0.04]} size={[0.08, 0.06, 0.07]} color="#261a14" />
          <Block position={[0.13, 0.28, -0.04]} size={[0.08, 0.06, 0.07]} color="#261a14" />
          {/* Cute tapered snout + black nose */}
          <Block position={[0, -0.06, 0.23]} size={[0.18, 0.12, 0.16]} color="#f2e6d5" />
          <Block position={[0, -0.03, 0.31]} size={[0.09, 0.06, 0.04]} color="#1d1816" />
          {/* Bright Minecraft fox eyes */}
          <Block position={[-0.12, 0.02, 0.175]} size={[0.09, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[0.12, 0.02, 0.175]} size={[0.09, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[-0.105, 0.02, 0.184]} size={[0.05, 0.055, 0.02]} color="#1b4328" castShadow={false} />
          <Block position={[0.105, 0.02, 0.184]} size={[0.05, 0.055, 0.02]} color="#1b4328" castShadow={false} />
        </group>
        {/* Big fluffy swishing orange-and-white tail */}
        <group position={[0, 0.02, -0.32]} rotation={[0.12, swish, 0]}>
          <Block position={[0, 0, -0.22]} size={[0.2, 0.2, 0.44]} color="#e06c1f" />
          <Block position={[0, 0, -0.46]} size={[0.18, 0.18, 0.18]} color="#f7efe2" />
        </group>
      </group>
      {/* 4 dark brown/black fox paws */}
      {[
        [-0.11, 0.2],
        [0.11, 0.2],
        [-0.11, -0.2],
        [0.11, -0.2],
      ].map(([px, pz], i) => (
        <group key={i} position={[px!, 0.14, pz!]}>
          <Block position={[0, 0, 0]} size={[0.09, 0.28, 0.09]} color="#2b1f1a" />
        </group>
      ))}
      {nameTag ? <CameraNameTag text={nameTag} position={[0, 1.15, 0.08]} scale={0.82} color="#ffb86c" /> : null}
    </group>
  );
};

/** Articulated 4-legged Minecraft Wolf ("Grandpa") with brisk gait, wagging tail & yellow collar! */
export const WolfPet: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
  walkDist?: number;
  sit?: boolean;
  collar?: string;
  nameTag?: string;
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1, walkDist = 0, sit = false, collar = "#ffd84a", nameTag, time }) => {
  const clock = useFilmTime();
  const t = time ?? clock;
  const stride = sit ? 0 : Math.sin(walkDist * 5.2) * 0.68;
  const bob = sit ? 0 : Math.abs(Math.sin(walkDist * 5.2)) * 0.08;
  const wag = Math.sin(t * (sit ? 6.5 : 10.5)) * 0.5;
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <group position={[0, (sit ? 0.34 : 0.46) + bob, 0]} rotation={[sit ? -0.45 : 0, 0, 0]}>
        <Block position={[0, 0, -0.08]} size={[0.38, 0.34, 0.62]} color="#dfe2e8" />
        <Block position={[0, 0.03, 0.24]} size={[0.46, 0.4, 0.3]} color="#eaedf2" />
        <Block position={[0, 0.03, 0.38]} size={[0.48, 0.42, 0.09]} color={collar} emissive={collar} emissiveIntensity={0.25} />
        <group position={[0, 0.08, 0.56]} rotation={[sit ? 0.35 : Math.sin(t * 2.8) * 0.08, 0, 0]}>
          <Block position={[0, 0, 0]} size={[0.38, 0.36, 0.34]} color="#e4e7ed" />
          <Block position={[-0.13, 0.24, -0.02]} size={[0.1, 0.14, 0.08]} color="#cfd4dc" />
          <Block position={[0.13, 0.24, -0.02]} size={[0.1, 0.14, 0.08]} color="#cfd4dc" />
          <Block position={[0, -0.06, 0.24]} size={[0.2, 0.16, 0.2]} color="#c9cfd8" />
          <Block position={[0, -0.02, 0.34]} size={[0.1, 0.07, 0.04]} color="#1d1f24" />
          <Block position={[-0.11, 0.05, 0.175]} size={[0.08, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[0.11, 0.05, 0.175]} size={[0.08, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[-0.095, 0.05, 0.184]} size={[0.045, 0.05, 0.02]} color="#1b1d22" castShadow={false} />
          <Block position={[0.095, 0.05, 0.184]} size={[0.045, 0.05, 0.02]} color="#1b1d22" castShadow={false} />
        </group>
        <group position={[0, 0.06, -0.4]} rotation={[-0.5, wag, 0]}>
          <Block position={[0, 0, -0.22]} size={[0.14, 0.14, 0.44]} color="#d4d9e0" />
        </group>
      </group>
      {!sit ? (
        <>
          <group position={[-0.13, 0.32, 0.24]} rotation={[stride, 0, 0]}>
            <Block position={[0, -0.16, 0]} size={[0.12, 0.32, 0.12]} color="#d2d6de" />
          </group>
          <group position={[0.13, 0.32, 0.24]} rotation={[-stride, 0, 0]}>
            <Block position={[0, -0.16, 0]} size={[0.12, 0.32, 0.12]} color="#d2d6de" />
          </group>
          <group position={[-0.13, 0.32, -0.26]} rotation={[-stride, 0, 0]}>
            <Block position={[0, -0.16, 0]} size={[0.12, 0.32, 0.12]} color="#c9ced6" />
          </group>
          <group position={[0.13, 0.32, -0.26]} rotation={[stride, 0, 0]}>
            <Block position={[0, -0.16, 0]} size={[0.12, 0.32, 0.12]} color="#c9ced6" />
          </group>
        </>
      ) : (
        <>
          <Block position={[-0.13, 0.18, 0.28]} size={[0.12, 0.36, 0.12]} color="#d2d6de" />
          <Block position={[0.13, 0.18, 0.28]} size={[0.12, 0.36, 0.12]} color="#d2d6de" />
          <Block position={[-0.14, 0.1, -0.22]} rotation={[1.2, 0, 0]} size={[0.12, 0.26, 0.12]} color="#c9ced6" />
          <Block position={[0.14, 0.1, -0.22]} rotation={[1.2, 0, 0]} size={[0.12, 0.26, 0.12]} color="#c9ced6" />
        </>
      )}
      {nameTag ? <CameraNameTag text={nameTag} position={[0, 1.24, 0.1]} scale={0.8} color="#ffe46b" /> : null}
    </group>
  );
};

/** Articulated 4-legged fluffy Minecraft Sheep with lively walking gait. */
export const SheepPet: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
  walkDist?: number;
  wool?: string;
  nameTag?: string;
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1, walkDist = 0, wool = "#f5f2e6", nameTag, time }) => {
  const clock = useFilmTime();
  const t = time ?? clock;
  const stride = Math.sin(walkDist * 4.8) * 0.58;
  const bob = Math.abs(Math.sin(walkDist * 4.8)) * 0.06;
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <group position={[0, 0.62 + bob, 0]}>
        <Block position={[0, 0, 0]} size={[0.62, 0.54, 0.86]} color={wool} />
        <group position={[0, 0.14, 0.52]} rotation={[Math.sin(t * 2.8) * 0.1, 0, 0]}>
          <Block position={[0, 0, 0]} size={[0.42, 0.38, 0.42]} color={wool} />
          <Block position={[0, -0.02, 0.2]} size={[0.32, 0.28, 0.12]} color="#d8b59c" />
          <Block position={[-0.1, 0.04, 0.265]} size={[0.08, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[0.1, 0.04, 0.265]} size={[0.08, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[-0.085, 0.04, 0.275]} size={[0.04, 0.05, 0.02]} color="#1c1c20" castShadow={false} />
          <Block position={[0.085, 0.04, 0.275]} size={[0.04, 0.05, 0.02]} color="#1c1c20" castShadow={false} />
        </group>
      </group>
      {[
        [-0.2, 0.28, stride],
        [0.2, 0.28, -stride],
        [-0.2, -0.28, -stride],
        [0.2, -0.28, stride],
      ].map(([x, z, rot], i) => (
        <group key={i} position={[x!, 0.38, z!]} rotation={[rot!, 0, 0]}>
          <Block position={[0, -0.16, 0]} size={[0.16, 0.34, 0.16]} color="#cbb098" />
          <Block position={[0, -0.34, 0]} size={[0.16, 0.08, 0.16]} color="#4e443d" />
        </group>
      ))}
      {nameTag ? <CameraNameTag text={nameTag} position={[0, 1.44, 0.1]} scale={0.78} color="#ffffff" /> : null}
    </group>
  );
};

/** Open wooden Double Chest overflowing with 3D glowing golden-ringed Name Tags. */
export const NameTagVaultChest: React.FC<{
  position?: Vec3;
  rotationY?: number;
  open?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, open = 1, scale = 1 }) => {
  const k = clamp01(open);
  const tagSpots: Array<[number, number, number, number]> = [
    [-0.55, 0.72, 0.08, 0.35],
    [-0.25, 0.78, -0.05, -0.2],
    [0.05, 0.84, 0.12, 0.15],
    [0.35, 0.76, -0.08, -0.45],
    [0.62, 0.72, 0.06, 0.25],
    [-0.4, 0.88, -0.1, 0.5],
    [0.22, 0.9, 0.02, -0.18],
    [-0.08, 0.94, -0.04, 0.1],
    [0.48, 0.86, 0.1, 0.4],
  ];
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Vox kind="planks" tint="#a8763a" position={[0, 0.34, 0]} size={[1.85, 0.68, 0.92]} />
      {[-0.92, 0, 0.92].map((x) => (
        <Block key={x} position={[x, 0.34, 0]} size={[0.05, 0.7, 0.95]} color="#3a2916" />
      ))}
      {tagSpots.map(([tx, ty, tz, rz], i) => (
        <NameTag3D
          key={i}
          position={[tx, ty + k * 0.14, tz]}
          rotation={[0.35, (i - 4) * 0.18, rz]}
          scale={0.78 * (0.4 + 0.6 * k)}
          glow={0.38 * k}
        />
      ))}
      <group position={[0, 0.68, -0.46]} rotation={[-1.25 * k, 0, 0]}>
        <Vox kind="planks" tint="#a8763a" position={[0, 0.15, 0.46]} size={[1.85, 0.3, 0.92]} />
        <Block position={[0, 0.04, 0.935]} size={[0.18, 0.24, 0.06]} color="#e2e8ee" metalness={0.4} roughness={0.35} />
      </group>
      {k > 0.3 ? <pointLight position={[0, 1.3, 0.3]} color="#ffe28a" intensity={2.6 * k} distance={5} decay={2} /> : null}
    </group>
  );
};
