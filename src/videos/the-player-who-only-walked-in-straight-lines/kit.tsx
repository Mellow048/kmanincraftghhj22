import type React from "react";
import {
  Bed,
  Block,
  Clouds,
  Dust,
  EmberDrift,
  Glow,
  GodRay,
  LightPool,
  Sign,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
  cam,
  clamp01,
  moveBetween,
  plankTex,
  storyScene,
} from "../../engine";
import type { MinecraftAvatarProps, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  BadgePop,
  Bits,
  Bubble,
  Clock3AM,
  DeskSetup,
  FloatingHeart,
  Hut,
  IslandBridge,
  LampPost,
  MineEntrance,
  ObsidianLavaPit,
  OpenBookPage,
  OpeningChest,
  Puffs,
  RedstoneLamp,
  ServerChatBox,
  ServerCrowd,
  ServerNameTag,
  ServerPlayer,
  SubscribeSign,
  TearDrops,
  WritableBook,
  ease,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/ServerLore";
import type { BadgeKind, ServerRoleName } from "../../../Topics/ServerLore";
import timingJson from "./timing.json";

export {
  BadgePop,
  Bed,
  Bits,
  Block,
  Bubble,
  Clock3AM,
  Clouds,
  DeskSetup,
  Dust,
  EmberDrift,
  FloatingHeart,
  Glow,
  GodRay,
  Hut,
  IslandBridge,
  LampPost,
  LightPool,
  MineEntrance,
  ObsidianLavaPit,
  OpenBookPage,
  OpeningChest,
  Puffs,
  RedstoneLamp,
  ServerChatBox,
  ServerCrowd,
  ServerNameTag,
  ServerPlayer,
  Sign,
  SolidBox,
  SubscribeSign,
  TearDrops,
  Torch,
  Tree,
  Vox,
  Water,
  WritableBook,
  Zone,
  cam,
  clamp01,
  ease,
  jolt,
  moveBetween,
  plankTex,
  pop,
  ramp,
  storyScene,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

export const PLACE = {
  path: [0, 0, 0] as Vec3,
  mine: [120, 0, 0] as Vec3,
  irl: [240, 0, 0] as Vec3,
  cabin: [360, 0, 0] as Vec3,
  rails: [480, 0, 0] as Vec3,
};

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [
  base[0] + dx,
  base[1] + dy,
  base[2] + dz,
];

export const playerSub = (key: string, scale = 1): ShotSubject => ({
  key,
  center: [0, 0.92 * scale, 0],
  size: [0.54 * scale, 1.82 * scale, 0.46 * scale],
  body: [0.3 * scale, 1.82 * scale],
});

export const propSub = (
  key: string,
  size: Vec3 = [1.0, 1.0, 1.0],
  centerY = 0.6,
): ShotSubject => ({
  key,
  center: [0, centerY, 0],
  size,
});

/** Exact 1:1 inOutSine locomotion helper locked to `cam.track` & `cam.sweep` across `p` (0..1). */
export function travel(from: Vec3, to: Vec3, p: number) {
  const k = ease(clamp01(p));
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const dz = to[2] - from[2];
  const total = Math.hypot(dx, dz);
  return {
    position: [from[0] + dx * k, from[1] + dy * k, from[2] + dz * k] as Vec3,
    rotationY: total > 1e-4 ? Math.atan2(dx, dz) : 0,
    animDistance: total * k,
  };
}

/** Leo: SMP hero player; `withCast` mounts a bright white plaster cast & blue sling on his right arm for IRL bedroom beats. */
export const LeoPlayer: React.FC<
  Omit<MinecraftAvatarProps, "outfit" | "skin" | "hair"> & {
    nameTag?: string;
    badge?: BadgeKind;
    badgePopStart?: number;
    tears?: number;
    torch?: boolean;
    withCast?: boolean;
  }
> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
  nameTag,
  badge,
  badgePopStart,
  tears = 0,
  torch = false,
  withCast = false,
  torso,
  children,
  ...rest
}) => (
  <ServerPlayer
    role="hero"
    position={position}
    rotationY={rotationY}
    scale={scale}
    nameTag={nameTag}
    badge={badge}
    badgePopStart={badgePopStart}
    tears={tears}
    torch={torch}
    torso={
      <>
        {withCast ? (
          <group>
            {/* Blue medical sling strap across chest */}
            <Block
              position={[-0.04, 0.14, 0.142]}
              rotation={[0, 0, -0.58]}
              size={[0.1, 0.56, 0.024]}
              color="#2b7be0"
            />
            {/* Thick white plaster forearm cast cradled horizontally across right side of chest */}
            <Block
              position={[-0.14, -0.04, 0.2]}
              rotation={[0.08, 0.16, 0.12]}
              size={[0.38, 0.19, 0.2]}
              color="#f6f8fc"
            />
            {/* Blue sling cradle & signature stripe */}
            <Block
              position={[-0.12, -0.05, 0.215]}
              rotation={[0.08, 0.16, 0.12]}
              size={[0.22, 0.205, 0.21]}
              color="#2b7be0"
            />
          </group>
        ) : null}
        {torso}
      </>
    }
    {...rest}
  >
    {children}
  </ServerPlayer>
);

/** Voxel Minecraft Iron Axe held or swung in forest chopping shots. */
export const IronAxeProp: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1 }) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.24, 0]} size={[0.07, 0.56, 0.07]} color="#7a512a" />
    <Block position={[0.1, 0.44, 0]} size={[0.24, 0.22, 0.08]} color="#dce3ec" metalness={0.35} roughness={0.35} />
    <Block position={[0.18, 0.34, 0]} size={[0.12, 0.12, 0.08]} color="#eef3f8" metalness={0.35} roughness={0.35} />
  </group>
);

/** Gleaming Minecraft Golden Powered Rail segment (dark oak ties + gold rails + glowing redstone core). */
export const GoldenRailSegment: React.FC<{
  position?: Vec3;
  rotationY?: number;
  length?: number;
  powered?: boolean;
}> = ({ position = [0, 0, 0], rotationY = 0, length = 1.2, powered = true }) => {
  const ties = Math.max(2, Math.round(length / 0.34));
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {Array.from({ length: ties }).map((_, i) => {
        const z = -length / 2 + ((i + 0.5) / ties) * length;
        return (
          <Vox
            key={i}
            kind="darkPlanks"
            position={[0, 0.025, z]}
            size={[0.88, 0.04, 0.14]}
          />
        );
      })}
      {/* Left & right gleaming gold rails */}
      <Block
        position={[-0.3, 0.055, 0]}
        size={[0.09, 0.045, length]}
        color="#ffd43b"
        emissive="#ffb81c"
        emissiveIntensity={powered ? 0.55 : 0.1}
        metalness={0.4}
        roughness={0.3}
      />
      <Block
        position={[0.3, 0.055, 0]}
        size={[0.09, 0.045, length]}
        color="#ffd43b"
        emissive="#ffb81c"
        emissiveIntensity={powered ? 0.55 : 0.1}
        metalness={0.4}
        roughness={0.3}
      />
      {/* Powered redstone center strip */}
      <Block
        position={[0, 0.052, 0]}
        size={[0.16, 0.03, length * 0.92]}
        color={powered ? "#ff3828" : "#5e1515"}
        emissive="#ff2a1a"
        emissiveIntensity={powered ? 0.95 : 0}
      />
    </group>
  );
};

/** Beveled iron Minecraft Minecart with wheels & optional seated passenger. */
export const MinecartProp: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
  children?: React.ReactNode;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1, children }) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    {/* 4 dark steel wheels */}
    {[
      [-0.44, -0.36],
      [0.44, -0.36],
      [-0.44, 0.36],
      [0.44, 0.36],
    ].map(([x, z], i) => (
      <Block key={i} position={[x!, 0.11, z!]} size={[0.08, 0.22, 0.22]} color="#262b34" metalness={0.4} roughness={0.4} />
    ))}
    {/* Iron hull floor & 4 sturdy walls */}
    <Block position={[0, 0.18, 0]} size={[0.92, 0.1, 1.12]} color="#8e98a8" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.44, -0.52]} size={[0.94, 0.48, 0.09]} color="#a7b2c2" metalness={0.45} roughness={0.32} />
    <Block position={[0, 0.44, 0.52]} size={[0.94, 0.48, 0.09]} color="#a7b2c2" metalness={0.45} roughness={0.32} />
    <Block position={[-0.44, 0.44, 0]} size={[0.09, 0.48, 1.08]} color="#95a0b0" metalness={0.45} roughness={0.35} />
    <Block position={[0.44, 0.44, 0]} size={[0.09, 0.48, 1.08]} color="#95a0b0" metalness={0.45} roughness={0.35} />
    {/* Dark inner floor liner */}
    <Block position={[0, 0.24, 0]} size={[0.74, 0.03, 0.92]} color="#3a404c" />
    {children}
  </group>
);

/** Sparkling cyan Diamond Armor display stand for the town-square celebration. */
export const DiamondArmorStand: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1 }) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Vox kind="cobble" position={[0, 0.06, 0]} size={[0.72, 0.12, 0.72]} />
    <Vox kind="planks" position={[0, 0.75, 0]} size={[0.1, 1.35, 0.1]} />
    {/* Diamond helmet, chestplate, leggings & boots */}
    <Block position={[0, 1.48, 0]} size={[0.38, 0.3, 0.38]} color="#42f0ec" emissive="#22cfc8" emissiveIntensity={0.45} />
    <Block position={[0, 1.05, 0]} size={[0.56, 0.46, 0.28]} color="#38e4e0" emissive="#22cfc8" emissiveIntensity={0.4} />
    <Block position={[-0.14, 0.56, 0]} size={[0.2, 0.42, 0.22]} color="#2fd4d0" emissive="#1cb8b4" emissiveIntensity={0.35} />
    <Block position={[0.14, 0.56, 0]} size={[0.2, 0.42, 0.22]} color="#2fd4d0" emissive="#1cb8b4" emissiveIntensity={0.35} />
    <Glow position={[0, 1.05, 0.15]} size={1.35} color="#4af7f2" opacity={0.32} />
  </group>
);

export type { ServerRoleName };
