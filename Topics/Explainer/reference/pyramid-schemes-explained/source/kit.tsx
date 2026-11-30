import React from "react";
import {
  Arrow,
  Balance,
  BannerFlag,
  BarChart,
  BreadShelf,
  CitizenLead,
  CoinPile,
  CompareChestPair,
  EliteLead,
  Felint,
  IngotStack,
  MysteryRecruit,
  ShopStall,
  StoneBillboard,
  cam,
  ease,
  pop,
  ramp,
  storyScene,
} from "../../../Topics/Explainer";
import type { CitizenVariant } from "../../../Topics/Explainer";
import { Block, Clouds, Dust, GodRay, LightPool, Sign, Torch, Vox, blendPose, clamp01, getPose, moveBetween, useFilmTime } from "../../engine";
import type { Pose, Timing, Vec3 } from "../../engine";
import { OpeningChest } from "../../../Topics/ServerLore";
import { Puffs } from "../../../Topics/Shared";
import timingData from "./timing.json";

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

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [base[0] + dx, base[1] + dy, base[2] + dz];
export const subActor = (key: string) => ({ key, center: [0, 0.95, 0] as Vec3, size: [0.65, 1.9, 0.55] as Vec3, body: [0.35, 1.9] as [number, number] });
export const subProp = (key: string, center: Vec3, size: Vec3) => ({ key, center, size });

export const PLACE = {
  city: [0, 0, 0] as Vec3,
  colosseum: [0, 0, 100] as Vec3,
  observatory: [0, 0, 200] as Vec3,
  workshop: [0, 0, 300] as Vec3,
};

export const VARIANTS: CitizenVariant[] = ["sam", "alex", "maya", "builder", "leo"];

/** Exact Y yaw turning `from` squarely toward 3D `to` (`+Z` forward convention). */
export function faceTo(from: Vec3, to: Vec3): number {
  return Math.atan2(to[0] - from[0], to[2] - from[2]);
}

/** Energetic clock scaling for crisp avatar animations. */
export function fastClock(t: number, mult = 1.95, phase = 0): number {
  return t * mult + phase;
}

/** Build a complete Pose from partial joint overrides on top of idle. */
function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/** Physical hand-off / deposit / grab pose (unified bodyPitch + bodyYaw, ZERO torso disconnect!). */
export function reachGrabPose(progress: number, high = false): Pose {
  const p = clamp01(progress);
  const armTarget = high ? -2.2 : -1.48;
  if (p < 0.48) {
    const u = ease(p / 0.48);
    return mkPose({
      bodyPitch: (high ? -0.06 : 0.14) * u,
      bodyYaw: -0.12 * u,
      torso: [0, 0, 0],
      head: [(high ? -0.22 : 0.06) * u, 0.1 * u, 0],
      armR: [armTarget * u, 0.08 * u, -0.06 * u],
      armL: [-0.34 * u, 0, 0.18 * u],
      legR: [0.16 * u, 0, 0],
      legL: [-0.16 * u, 0, 0],
      bodyY: high ? 0.05 * u : -0.04 * u,
    });
  }
  const u = ease((p - 0.48) / 0.52);
  return mkPose({
    bodyPitch: (high ? -0.06 : 0.14) * (1 - u),
    bodyYaw: -0.12 + 0.22 * u,
    torso: [0, 0, 0],
    head: [(high ? -0.22 : 0.06) * (1 - u), 0.1 * (1 - u), 0],
    armR: [armTarget + (-0.95 - armTarget) * u, 0.08 * (1 - u), -0.06],
    armL: [-0.34 - 0.22 * u, 0, 0.18],
    legR: [0.16 * (1 - u), 0, 0],
    legL: [-0.16 * (1 - u), 0, 0],
    bodyY: (high ? 0.05 : -0.04) * (1 - u),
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
      armR: [-1.26 * u, 0, -0.08 * u],
      armL: [-1.26 * u, 0, 0.08 * u],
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
    armR: [-1.26 - 0.64 * u, 0, -0.14],
    armL: [-1.26 - 0.64 * u, 0, 0.14],
    legR: [-0.28 * (1 - u), 0, 0],
    legL: [-0.28 * (1 - u), 0, 0],
    kneeR: [0.42 * (1 - u), 0, 0],
    kneeL: [0.42 * (1 - u), 0, 0],
    bodyY: -0.08 + 0.08 * u,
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
      head: [-0.04, Math.sin(t * 14) * 0.08, 0],
      armR: [-1.75, 0, -0.46],
      armL: [-1.75, 0, 0.46],
      legR: [-0.14, 0, 0],
      legL: [0.14, 0, 0],
      bodyY: 0.06,
    }),
    u,
  );
}

/** Slumped/defeated posture for bottom-row losers (unified bodyPitch, ZERO torso disconnect!). */
export function sadPose(t = 0): Pose {
  return mkPose({
    bodyPitch: 0.14 + Math.sin(t * 2.4) * 0.02,
    torso: [0, 0, 0],
    head: [0.24 + Math.sin(t * 2.4) * 0.03, 0, 0],
    armR: [0.08, 0, -0.06],
    armL: [0.08, 0, 0.06],
    bodyY: -0.04,
  });
}

export {
  Arrow,
  Balance,
  BannerFlag,
  BarChart,
  Block,
  BreadShelf,
  CitizenLead,
  Clouds,
  CoinPile,
  CompareChestPair,
  Dust,
  EliteLead,
  Felint,
  GodRay,
  IngotStack,
  MysteryRecruit,
  OpeningChest,
  LightPool,
  Puffs,
  ShopStall,
  Sign,
  StoneBillboard,
  Torch,
  Vox,
  cam,
  clamp01,
  ease,
  moveBetween,
  pop,
  ramp,
  storyScene,
};

/** Bright faceted Minecraft Emerald Gem. */
export const Emerald: React.FC<{ position?: Vec3; scale?: number; spin?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
  spin = 0,
}) => (
  <group position={position} rotation={[0, spin, 0]} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.24, 0.34, 0.14]} color="#1fe066" emissive="#12b84e" emissiveIntensity={0.38} />
    <Block position={[0, 0.02, 0.04]} size={[0.14, 0.22, 0.08]} color="#88ffb5" emissive="#42f082" emissiveIntensity={0.45} castShadow={false} />
  </group>
);

/** Emerald physically held inside avatar right hand (`[0, -11*PX, 0]`). */
export const HeldEmerald: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.05, 0.16]} rotation={[Math.PI * 0.5, 0, 0]} scale={scale}>
    <Emerald scale={0.95} />
  </group>
);

/** Vertical-plane Pickaxe physically held inside avatar right hand (`[0, -11*PX, 0]`). */
export const HeldPickaxe: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.04, 0.05]} rotation={[Math.PI * 0.68, 0, 0]} scale={scale}>
    <Block position={[0, 0.38, 0]} size={[0.07, 0.84, 0.07]} color="#6b4423" />
    <Block position={[0, 0.76, 0]} size={[0.07, 0.11, 0.56]} color="#b8c4d0" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.69, 0.28]} size={[0.06, 0.12, 0.12]} color="#dce6f0" />
    <Block position={[0, 0.69, -0.28]} size={[0.06, 0.12, 0.12]} color="#dce6f0" />
  </group>
);

/** Vertical-plane Iron Sword physically held inside avatar right hand (`[0, -11*PX, 0]`). */
export const HeldIronSword: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.04, 0.06]} rotation={[Math.PI * 0.68, 0, 0]} scale={scale}>
    <Block position={[0, 0.12, 0]} size={[0.07, 0.24, 0.07]} color="#5c3d22" />
    <Block position={[0, 0.26, 0]} size={[0.08, 0.07, 0.30]} color="#4a4e54" />
    <Block position={[0, 0.62, 0]} size={[0.055, 0.68, 0.12]} color="#dce4ec" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.99, 0]} size={[0.045, 0.12, 0.08]} color="#f4f8fc" />
  </group>
);

/** Fresh baked Bread loaf physically held inside avatar right hand (`[0, -11*PX, 0]`). */
export const HeldBreadLoaf: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <group position={[0, -0.06, 0.2]} rotation={[Math.PI * 0.45, 0, 0]} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.24, 0.18, 0.42]} color="#c98532" />
    <Block position={[0, 0.09, 0]} size={[0.18, 0.06, 0.34]} color="#e3a852" />
  </group>
);

/** Stack of glowing green Minecraft Emerald blocks. */
export const EmeraldStack: React.FC<{ position?: Vec3; count?: number; scale?: number }> = ({
  position = [0, 0, 0],
  count = 5,
  scale = 1,
}) => (
  <group position={position} scale={scale}>
    {Array.from({ length: count }).map((_, i) => (
      <Block
        key={i}
        position={[((i % 3) - 1) * 0.26, 0.12 + Math.floor(i / 3) * 0.24, ((i % 2) - 0.5) * 0.2]}
        size={[0.24, 0.24, 0.24]}
        color={i % 2 === 0 ? "#1ee064" : "#15b850"}
        emissive="#109440"
        emissiveIntensity={0.28}
      />
    ))}
  </group>
);

/** Crafted Iron Sword world prop. */
export const IronSwordProp: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.12, 0]} size={[0.07, 0.24, 0.07]} color="#5c3d22" />
    <Block position={[0, 0.26, 0]} size={[0.3, 0.07, 0.08]} color="#4a4e54" />
    <Block position={[0, 0.62, 0]} size={[0.11, 0.66, 0.05]} color="#dce4ec" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.98, 0]} size={[0.06, 0.1, 0.04]} color="#f4f8fc" />
  </group>
);

/** Warm baked golden Bread loaf world prop. */
export const BreadLoafProp: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.1, 0]} size={[0.42, 0.18, 0.22]} color="#c98532" />
    <Block position={[0, 0.19, 0]} size={[0.34, 0.06, 0.16]} color="#e3a852" />
    <Block position={[-0.08, 0.22, 0]} size={[0.04, 0.02, 0.14]} color="#8a521b" castShadow={false} />
    <Block position={[0.08, 0.22, 0]} size={[0.04, 0.02, 0.14]} color="#8a521b" castShadow={false} />
  </group>
);

/** Multi-tier 3D Gold & Quartz Pyramid with progressive tier reveal AND tumbling debris collapse! */
export const GoldPyramid: React.FC<{
  position?: Vec3;
  tiers?: number;
  collapse?: number;
  highlightTier?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], tiers = 4, collapse = 0, highlightTier = -1, scale = 1 }) => {
  const c = clamp01(collapse);
  const specs = [
    { w: 3.1, h: 0.52, y: 0.26, col: "#b88a28", trim: "#8c6618", scatter: [-0.75, -0.05, 0.55, 0.45] },
    { w: 2.35, h: 0.52, y: 0.78, col: "#cfa030", trim: "#9e741c", scatter: [0.7, -0.35, -0.45, -0.55] },
    { w: 1.6, h: 0.52, y: 1.3, col: "#e6b83a", trim: "#b88d22", scatter: [-0.55, -0.8, -0.35, 0.7] },
    { w: 0.9, h: 0.52, y: 1.82, col: "#ffd64a", trim: "#e6b83a", scatter: [0.35, -1.3, 0.4, -0.8] },
  ];
  return (
    <group position={position} scale={scale}>
      {specs.slice(0, Math.max(1, Math.min(4, tiers))).map((sp, i) => {
        const dx = sp.scatter[0]! * c;
        const dy = Math.max(0.28 - sp.y, sp.scatter[1]! * c);
        const dz = sp.scatter[2]! * c;
        const rz = sp.scatter[3]! * c;
        const lit = highlightTier === i;
        return (
          <group key={i} position={[dx, sp.y + dy, dz]} rotation={[rz * 0.4, rz * 0.3, rz]}>
            <Block
              position={[0, 0, 0]}
              size={[sp.w, sp.h, sp.w]}
              color={lit ? "#ffe87a" : sp.col}
              emissive={lit ? "#ffca3a" : "#80580a"}
              emissiveIntensity={lit ? 0.55 : 0.14}
              metalness={0.35}
              roughness={0.35}
            />
            <Block position={[0, -sp.h / 2 + 0.05, 0]} size={[sp.w + 0.06, 0.1, sp.w + 0.06]} color={sp.trim} />
          </group>
        );
      })}
      {c > 0.15
        ? [
            [-1.6, 0.4, 1.3], [1.7, 0.5, 1.1], [-1.2, 0.8, -1.4], [1.4, 0.7, -1.2], [0.2, 0.35, 1.9],
          ].map(([bx, by, bz], i) => (
            <Block
              key={i}
              position={[bx! * c, Math.max(0.18, by! + (1 - c) * 1.4), bz! * c]}
              rotation={[c * (i + 1), c * 2, c * -1.4]}
              size={[0.36, 0.36, 0.36]}
              color={i % 2 === 0 ? "#ffd24a" : "#c89626"}
              metalness={0.35}
              roughness={0.4}
            />
          ))
        : null}
    </group>
  );
};

/** Multi-block textured Voxel Minecraft Earth with continents, polar caps, and orbiting clouds. */
export const VoxelPlanet: React.FC<{ position?: Vec3; scale?: number; spin?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
  spin = 0,
}) => {
  const t = useFilmTime();
  const rot = spin || t * 0.65;
  return (
    <group position={position} scale={scale}>
      <group rotation={[0.2, rot, 0.12]}>
        <Block position={[0, 0, 0]} size={[1.65, 1.65, 1.65]} color="#1c68c4" />
        <Block position={[0, 0, 0]} size={[1.95, 1.25, 1.25]} color="#2176d6" />
        <Block position={[0, 0, 0]} size={[1.25, 1.95, 1.25]} color="#1e70cc" />
        <Block position={[0, 0, 0]} size={[1.25, 1.25, 1.95]} color="#2176d6" />
        <Block position={[0, 1.0, 0]} size={[0.88, 0.14, 0.88]} color="#f0f6ff" />
        <Block position={[0, -1.0, 0]} size={[0.88, 0.14, 0.88]} color="#e6f0fc" />
        <Block position={[-0.25, 0.25, 0.96]} size={[0.72, 0.58, 0.12]} color="#42a83c" />
        <Block position={[0.35, -0.22, 0.96]} size={[0.52, 0.62, 0.12]} color="#54bf4a" />
        <Block position={[0.25, 0.35, 0.99]} size={[0.32, 0.24, 0.08]} color="#e0c268" />
        <Block position={[0.96, 0.15, -0.15]} size={[0.12, 0.72, 0.68]} color="#42a83c" />
        <Block position={[0.99, -0.25, 0.22]} size={[0.1, 0.38, 0.44]} color="#d8b85c" />
        <Block position={[-0.96, 0.05, 0.18]} size={[0.12, 0.68, 0.62]} color="#4eb846" />
        <Block position={[0.15, 0.22, -0.96]} size={[0.78, 0.66, 0.12]} color="#3c9e38" />
        <Block position={[-0.38, -0.25, -0.96]} size={[0.45, 0.48, 0.12]} color="#52bd48" />
      </group>
      <group rotation={[0.15, -rot * 1.45, 0]}>
        <Block position={[1.38, 0.32, 0.2]} size={[0.22, 0.14, 0.58]} color="#ffffff" opacity={0.88} castShadow={false} />
        <Block position={[-1.35, -0.24, -0.3]} size={[0.22, 0.14, 0.66]} color="#ffffff" opacity={0.85} castShadow={false} />
        <Block position={[0.2, 0.45, 1.38]} size={[0.62, 0.14, 0.2]} color="#ffffff" opacity={0.88} castShadow={false} />
      </group>
    </group>
  );
};
