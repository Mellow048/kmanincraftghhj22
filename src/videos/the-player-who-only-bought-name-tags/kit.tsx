import React from "react";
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
import { MinecraftAvatar, moveBetween, useFilmTime } from "../../engine";
import { Fox } from "../../../Topics/InThisTown/foxes";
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

export {
  Block,
  Dust,
  FloatingHearts,
  Fox,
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

/** 3D Minecraft Emerald Gem (faceted bright green crystal). */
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

/** Crisp 3D Minecraft Name Tag with leather string loop, gold grommet, and parchment label. */
export const NameTag3D: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
  glow?: number;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, glow = 0.2 }) => (
  <group position={position} rotation={rotation} scale={scale}>
    {/* Warm parchment body */}
    <Block position={[0, 0, 0]} size={[0.42, 0.22, 0.04]} color="#e8d6a8" emissive="#ffe599" emissiveIntensity={glow} />
    {/* Dark ink text lines */}
    <Block position={[0.04, 0.03, 0.024]} size={[0.22, 0.032, 0.01]} color="#4a3924" castShadow={false} />
    <Block position={[0.02, -0.035, 0.024]} size={[0.18, 0.028, 0.01]} color="#6b563a" castShadow={false} />
    {/* Gold grommet & iron ring */}
    <Block position={[-0.14, 0, 0]} size={[0.06, 0.06, 0.055]} color="#d8a832" />
    <Block position={[-0.24, 0.06, 0]} rotation={[0, 0, 0.6]} size={[0.18, 0.028, 0.028]} color="#a8b4be" metalness={0.4} roughness={0.4} />
    <Block position={[-0.24, -0.06, 0]} rotation={[0, 0, -0.6]} size={[0.18, 0.028, 0.028]} color="#a8b4be" metalness={0.4} roughness={0.4} />
  </group>
);

/** Gleaming cyan Minecraft Diamond Axe for Rico's griefing scene. */
export const DiamondAxe: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.34, 0]} size={[0.07, 0.72, 0.07]} color="#6b4423" />
    <Block position={[0.14, 0.56, 0]} size={[0.28, 0.26, 0.08]} color="#45e6e0" emissive="#1ec4c0" emissiveIntensity={0.35} />
    <Block position={[0.24, 0.48, 0]} size={[0.14, 0.28, 0.06]} color="#88fff8" emissive="#42e8e0" emissiveIntensity={0.4} castShadow={false} />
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

/** Diamond armor chestplate & helmet worn by flexing SMP friends / bully Rico. */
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
    {/* Warm wood frame & backing */}
    <Block position={[0, 0.26, 0]} size={[0.52, 0.56, 0.05]} color="#8b5a2b" />
    <Block position={[0, 0.26, 0.026]} size={[0.42, 0.46, 0.012]} color="#9fd4f5" castShadow={false} />
    {/* Sunny grass horizon inside photo */}
    <Block position={[0, 0.1, 0.032]} size={[0.42, 0.14, 0.01]} color="#5ca642" castShadow={false} />
    {/* Grandpa silhouette (silver hair, warm sweater) */}
    <Block position={[-0.08, 0.34, 0.036]} size={[0.12, 0.12, 0.012]} color="#edd0b2" castShadow={false} />
    <Block position={[-0.08, 0.41, 0.038]} size={[0.13, 0.04, 0.012]} color="#dfe3ea" castShadow={false} />
    <Block position={[-0.08, 0.21, 0.036]} size={[0.14, 0.15, 0.012]} color="#4d6e54" castShadow={false} />
    {/* Young Owen silhouette beside Grandpa */}
    <Block position={[0.09, 0.28, 0.036]} size={[0.1, 0.1, 0.012]} color="#efd0b2" castShadow={false} />
    <Block position={[0.09, 0.34, 0.038]} size={[0.11, 0.035, 0.012]} color="#5a3820" castShadow={false} />
    <Block position={[0.09, 0.18, 0.036]} size={[0.11, 0.11, 0.012]} color="#3d6e9c" castShadow={false} />
    {/* Little wolf pixel in photo corner */}
    <Block position={[0.01, 0.11, 0.038]} size={[0.08, 0.06, 0.012]} color="#e0e2e6" castShadow={false} />
    <Block position={[0.01, 0.13, 0.04]} size={[0.08, 0.015, 0.01]} color="#ffd84a" castShadow={false} />
    {/* Back easel stand */}
    <Block position={[0, 0.14, -0.1]} rotation={[0.38, 0, 0]} size={[0.12, 0.32, 0.03]} color="#69421e" />
  </group>
);

/** Grandpa character for warm IRL memory flashback (`3.teach`). */
export const GrandpaActor: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: "idle" | "talk" | "point" | "sit" | "wave";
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
 * Articulated 4-legged Minecraft Wolf ("Grandpa") with real leg gait, wagging tail,
 * yellow collar, wet black snout, pointed ears, and auto-billboarding ServerNameTag!
 */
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
  const stride = sit ? 0 : Math.sin(walkDist * 4.5) * 0.62;
  const bob = sit ? 0 : Math.abs(Math.sin(walkDist * 4.5)) * 0.06;
  const wag = Math.sin(t * (sit ? 5.5 : 8.5)) * 0.45;
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      {/* Torso & fluffy mane */}
      <group position={[0, (sit ? 0.34 : 0.46) + bob, 0]} rotation={[sit ? -0.45 : 0, 0, 0]}>
        <Block position={[0, 0, -0.08]} size={[0.38, 0.34, 0.62]} color="#dfe2e8" />
        <Block position={[0, 0.03, 0.24]} size={[0.46, 0.4, 0.3]} color="#eaedf2" />
        {/* Bright yellow collar */}
        <Block position={[0, 0.03, 0.38]} size={[0.48, 0.42, 0.09]} color={collar} emissive={collar} emissiveIntensity={0.22} />
        {/* Head + ears + snout + expressive eyes */}
        <group position={[0, 0.08, 0.56]} rotation={[sit ? 0.35 : Math.sin(t * 2.2) * 0.06, 0, 0]}>
          <Block position={[0, 0, 0]} size={[0.38, 0.36, 0.34]} color="#e4e7ed" />
          {/* Pointed wolf ears */}
          <Block position={[-0.13, 0.24, -0.02]} size={[0.1, 0.14, 0.08]} color="#cfd4dc" />
          <Block position={[0.13, 0.24, -0.02]} size={[0.1, 0.14, 0.08]} color="#cfd4dc" />
          {/* Snout & dark nose */}
          <Block position={[0, -0.06, 0.24]} size={[0.2, 0.16, 0.2]} color="#c9cfd8" />
          <Block position={[0, -0.02, 0.34]} size={[0.1, 0.07, 0.04]} color="#1d1f24" />
          {/* Eyes */}
          <Block position={[-0.11, 0.05, 0.175]} size={[0.08, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[0.11, 0.05, 0.175]} size={[0.08, 0.06, 0.02]} color="#ffffff" castShadow={false} />
          <Block position={[-0.095, 0.05, 0.184]} size={[0.045, 0.05, 0.02]} color="#1b1d22" castShadow={false} />
          <Block position={[0.095, 0.05, 0.184]} size={[0.045, 0.05, 0.02]} color="#1b1d22" castShadow={false} />
        </group>
        {/* Fluffy wagging tail */}
        <group position={[0, 0.06, -0.4]} rotation={[-0.5, wag, 0]}>
          <Block position={[0, 0, -0.22]} size={[0.14, 0.14, 0.44]} color="#d4d9e0" />
        </group>
      </group>
      {/* 4 articulated legs */}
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
      {nameTag ? <ServerNameTag text={nameTag} position={[0, 1.18, 0.18]} scale={0.78} color="#ffe46b" /> : null}
    </group>
  );
};

/** Articulated 4-legged fluffy Minecraft Sheep with bobbing wool head & walking gait. */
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
  const stride = Math.sin(walkDist * 4.0) * 0.52;
  const bob = Math.abs(Math.sin(walkDist * 4.0)) * 0.05;
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <group position={[0, 0.62 + bob, 0]}>
        <Block position={[0, 0, 0]} size={[0.62, 0.54, 0.86]} color={wool} />
        <group position={[0, 0.14, 0.52]} rotation={[Math.sin(t * 2.4) * 0.1, 0, 0]}>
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
      {nameTag ? <ServerNameTag text={nameTag} position={[0, 1.38, 0.18]} scale={0.76} color="#ffffff" /> : null}
    </group>
  );
};

/** Open wooden Double Chest overflowing with 3D glowing golden-ringed Name Tags (replaces ugly empty gray ChestGridUI!). */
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
      {/* Overflowing 3D Name Tags rising out of the chest */}
      {tagSpots.map(([tx, ty, tz, rz], i) => (
        <NameTag3D
          key={i}
          position={[tx, ty + k * 0.12, tz]}
          rotation={[0.35, (i - 4) * 0.18, rz]}
          scale={0.78 * (0.4 + 0.6 * k)}
          glow={0.35 * k}
        />
      ))}
      {/* Hinged wide oak lid */}
      <group position={[0, 0.68, -0.46]} rotation={[-1.25 * k, 0, 0]}>
        <Vox kind="planks" tint="#a8763a" position={[0, 0.15, 0.46]} size={[1.85, 0.3, 0.92]} />
        <Block position={[0, 0.04, 0.935]} size={[0.18, 0.24, 0.06]} color="#e2e8ee" metalness={0.4} roughness={0.35} />
      </group>
      {k > 0.3 ? <pointLight position={[0, 1.3, 0.3]} color="#ffe28a" intensity={2.6 * k} distance={5} decay={2} /> : null}
    </group>
  );
};
