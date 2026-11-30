import type React from "react";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  LightPool,
  MinecraftAvatar,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Zone,
  cam,
  moveBetween,
  plankTex,
  storyScene,
  useActiveShot,
} from "../../engine";
import type { MinecraftAvatarProps, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  ChestGridUI,
  DeskSetup,
  FloatingHeart,
  FloatingNumber,
  Hut,
  OpenBookPage,
  OpeningChest,
  ServerNameTag,
  ServerPlayer,
  ShopStand,
  Sign,
  SubscribeSign,
  Villager,
  WritableBook,
  ease,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/ServerLore";
import { Fence, IronGolem, LampPost, Poppy, Puffs } from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  Block,
  ChestGridUI,
  Clouds,
  DeskSetup,
  Dust,
  Fence,
  FloatingHeart,
  FloatingNumber,
  Glow,
  GodRay,
  Hut,
  IronGolem,
  LampPost,
  LightPool,
  OpenBookPage,
  OpeningChest,
  Poppy,
  Puffs,
  ServerNameTag,
  ServerPlayer,
  ShopStand,
  Sign,
  SolidBox,
  SubscribeSign,
  Torch,
  Tree,
  Villager,
  Vox,
  WritableBook,
  Zone,
  cam,
  ease,
  moveBetween,
  plankTex,
  pop,
  ramp,
  storyScene,
  useActiveShot,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

/** 6 physically separated authentic ServerLore zones — ZERO ScoreboardWall! */
export const PLACE = {
  spawn: [0, 0, 0] as Vec3,
  meadow: [0, 0, 64] as Vec3,
  pines: [0, 0, 128] as Vec3,
  irl: [0, 0, 192] as Vec3,
  cabin: [0, 0, 256] as Vec3,
  sanctuary: [0, 0, 320] as Vec3,
};

export const on = (base: Vec3, x: number, y: number, z: number): Vec3 => [
  base[0] + x,
  base[1] + y,
  base[2] + z,
];

export const subPlayer = (key: string, withBody = true): ShotSubject => ({
  key,
  center: [0, 0.92, 0],
  size: [0.7, 1.82, 0.62],
  ...(withBody ? { body: [0.34, 1.82] as [number, number] } : {}),
});

export const subPet = (key: string, withBody = true): ShotSubject => ({
  key,
  center: [0, 0.45, 0],
  size: [0.72, 0.85, 0.92],
  ...(withBody ? { body: [0.34, 0.8] as [number, number] } : {}),
});

export const subProp = (key: string, center: Vec3, size: Vec3): ShotSubject => ({
  key,
  center,
  size,
});

// ----------------------------------------------------------------------------- custom characters

type A = Partial<MinecraftAvatarProps>;

/** Owen in humble leather tunic (warm brown leather & patched jeans) vs diamond-armored friends! */
export const Owen: React.FC<A & { nameTag?: string; tears?: number }> = ({ nameTag, tears = 0, ...p }) => (
  <ServerPlayer
    role="hero"
    shirtColor="#8f5932"
    nameTag={nameTag}
    tears={tears}
    {...p}
  />
);

/** Bully Rico in flashy dark crimson & diamond-trimmed armor */
export const Rico: React.FC<A & { nameTag?: string }> = ({ nameTag, ...p }) => (
  <ServerPlayer
    role="bully"
    shirtColor="#a82632"
    nameTag={nameTag}
    {...p}
  />
);

/** Grandpa (IRL warm knit cardigan & silver hair) */
export const GrandpaAvatar: React.FC<A> = (p) => (
  <MinecraftAvatar
    scale={1.0}
    outfit="hoodie"
    skin="#e2b594"
    hair="#d4d2ce"
    colors={{ torso: "#5d7a64", arms: "#536e59", legs: "#3e424a" }}
    blink
    {...p}
  />
);

/** Owen's Mom (IRL warm lavender sweater) */
export const MomAvatar: React.FC<A> = (p) => (
  <MinecraftAvatar
    scale={0.98}
    outfit="hoodie"
    skin="#e4b898"
    hair="#543422"
    colors={{ torso: "#8a68a8", arms: "#7d5c9c", legs: "#353c52" }}
    blink
    {...p}
  />
);

// ----------------------------------------------------------------------------- authentic Minecraft pets & props

/** Tamed Minecraft Wolf with bright yellow collar & optional floating "Grandpa" name tag! */
export const WolfPet: React.FC<{
  position?: Vec3;
  rotationY?: number;
  nameTag?: string;
  collar?: string;
  running?: boolean;
  sitting?: boolean;
  time?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  nameTag,
  collar = "#f5d442",
  running = false,
  sitting = false,
  time = 0,
}) => {
  const swing = running ? Math.sin(time * 12) * 0.45 : 0;
  const wag = Math.sin(time * (running ? 14 : 6.5)) * 0.35;
  const bodyY = sitting ? 0.38 : 0.48 + Math.abs(Math.sin(time * (running ? 12 : 3))) * (running ? 0.08 : 0.01);
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {/* Torso & fluffy ruff */}
      <Block position={[0, bodyY, -0.08]} size={[0.38, 0.36, 0.62]} color="#dcd9d2" />
      <Block position={[0, bodyY + 0.02, 0.24]} size={[0.46, 0.42, 0.28]} color="#e6e3dc" />
      {/* Bright yellow collar */}
      <Block position={[0, bodyY + 0.02, 0.35]} size={[0.48, 0.43, 0.09]} color={collar} />
      {/* Head, snout, ears & expressive dark eyes */}
      <group position={[0, bodyY + 0.08, 0.52]}>
        <Block position={[0, 0, 0]} size={[0.36, 0.34, 0.34]} color="#e0ddd6" />
        <Block position={[0, -0.05, 0.22]} size={[0.2, 0.16, 0.18]} color="#c9c4bc" />
        <Block position={[0, 0.0, 0.31]} size={[0.1, 0.07, 0.04]} color="#262422" />
        <Block position={[-0.12, 0.22, -0.04]} size={[0.1, 0.14, 0.08]} color="#cfc9c0" />
        <Block position={[0.12, 0.22, -0.04]} size={[0.1, 0.14, 0.08]} color="#cfc9c0" />
        <Block position={[-0.1, 0.05, 0.175]} size={[0.07, 0.07, 0.02]} color="#1c1b19" />
        <Block position={[0.1, 0.05, 0.175]} size={[0.07, 0.07, 0.02]} color="#1c1b19" />
      </group>
      {/* Wagging tail */}
      <group position={[0, bodyY + 0.08, -0.4]} rotation={[-0.4, wag, 0]}>
        <Block position={[0, 0, -0.18]} size={[0.12, 0.12, 0.38]} color="#d4d0c7" />
      </group>
      {/* 4 Legs */}
      <Block position={[-0.12, 0.18, 0.22]} rotation={[swing, 0, 0]} size={[0.11, 0.36, 0.11]} color="#d4d0c7" />
      <Block position={[0.12, 0.18, 0.22]} rotation={[-swing, 0, 0]} size={[0.11, 0.36, 0.11]} color="#d4d0c7" />
      <Block position={[-0.12, 0.18, -0.26]} rotation={[-swing, 0, 0]} size={[0.11, 0.36, 0.11]} color="#cbc6bd" />
      <Block position={[0.12, 0.18, -0.26]} rotation={[swing, 0, 0]} size={[0.11, 0.36, 0.11]} color="#cbc6bd" />
      {nameTag ? <ServerNameTag text={nameTag} position={[0, 1.18, 0.15]} color="#ffe57a" /> : null}
    </group>
  );
};

/** Fluffy white Minecraft Sheep with optional floating Name Tag! */
export const SheepPet: React.FC<{
  position?: Vec3;
  rotationY?: number;
  nameTag?: string;
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, nameTag, time = 0 }) => {
  const bob = Math.sin(time * 3.2) * 0.03;
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Block position={[0, 0.56 + bob, 0]} size={[0.56, 0.5, 0.78]} color="#f5f3ee" />
      <group position={[0, 0.68 + bob, 0.46]}>
        <Block position={[0, 0, 0]} size={[0.34, 0.34, 0.32]} color="#e6c3a1" />
        <Block position={[0, 0.14, -0.02]} size={[0.38, 0.14, 0.34]} color="#f5f3ee" />
        <Block position={[-0.1, 0.02, 0.165]} size={[0.07, 0.07, 0.02]} color="#221e1a" />
        <Block position={[0.1, 0.02, 0.165]} size={[0.07, 0.07, 0.02]} color="#221e1a" />
      </group>
      {[
        [-0.17, 0.18, 0.24],
        [0.17, 0.18, 0.24],
        [-0.17, 0.18, -0.24],
        [0.17, 0.18, -0.24],
      ].map(([lx, ly, lz], i) => (
        <Block key={`sl_${i}`} position={[lx, ly, lz]} size={[0.13, 0.36, 0.13]} color="#d9b38f" />
      ))}
      {nameTag ? <ServerNameTag text={nameTag} position={[0, 1.24, 0.1]} color="#ffffff" /> : null}
    </group>
  );
};

/** Vibrant orange Minecraft Fox with fluffy white-tipped tail & optional sleepy/active pose! */
export const FoxPet: React.FC<{
  position?: Vec3;
  rotationY?: number;
  nameTag?: string;
  sleeping?: boolean;
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, nameTag, sleeping = false, time = 0 }) => {
  const bob = sleeping ? Math.sin(time * 2.2) * 0.015 : Math.abs(Math.sin(time * 6.0)) * 0.04;
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Block position={[0, (sleeping ? 0.2 : 0.34) + bob, 0]} size={[0.34, 0.28, 0.56]} color="#e66d22" />
      <group position={[0, (sleeping ? 0.22 : 0.38) + bob, 0.36]}>
        <Block position={[0, 0, 0]} size={[0.32, 0.26, 0.28]} color="#eb7428" />
        <Block position={[0, -0.05, 0.18]} size={[0.18, 0.12, 0.14]} color="#f7f2eb" />
        <Block position={[0, -0.02, 0.26]} size={[0.08, 0.06, 0.03]} color="#1f1b18" />
        <Block position={[-0.11, 0.17, -0.02]} size={[0.09, 0.11, 0.06]} color="#2b211c" />
        <Block position={[0.11, 0.17, -0.02]} size={[0.09, 0.11, 0.06]} color="#2b211c" />
        <Block position={[-0.09, 0.03, 0.145]} size={[0.06, sleeping ? 0.02 : 0.06, 0.02]} color="#1b1816" />
        <Block position={[0.09, 0.03, 0.145]} size={[0.06, sleeping ? 0.02 : 0.06, 0.02]} color="#1b1816" />
      </group>
      {/* White-tipped fluffy tail */}
      <Block position={[0, (sleeping ? 0.16 : 0.3) + bob, -0.44]} size={[0.18, 0.18, 0.36]} color="#e66d22" />
      <Block position={[0, (sleeping ? 0.16 : 0.3) + bob, -0.64]} size={[0.16, 0.16, 0.16]} color="#f7f2eb" />
      {!sleeping
        ? [
            [-0.1, 0.11, 0.18],
            [0.1, 0.11, 0.18],
            [-0.1, 0.11, -0.18],
            [0.1, 0.11, -0.18],
          ].map(([lx, ly, lz], i) => (
            <Block key={`fl_${i}`} position={[lx, ly, lz]} size={[0.09, 0.22, 0.09]} color="#261e1a" />
          ))
        : null}
      {nameTag ? <ServerNameTag text={nameTag} position={[0, 0.96, 0.1]} color="#ffd08a" /> : null}
    </group>
  );
};

/** Iconic Minecraft Name Tag item (parchment label + brass eyelet + twine string!) */
export const NameTagProp: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1 }) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.46, 0.26, 0.05]} color="#e8d4a6" />
    <Block position={[0.15, 0, 0.032]} size={[0.09, 0.09, 0.02]} color="#c99b32" />
    <Block position={[-0.06, 0.04, 0.032]} size={[0.24, 0.04, 0.02]} color="#4a3822" />
    <Block position={[-0.08, -0.04, 0.032]} size={[0.18, 0.04, 0.02]} color="#6b5234" />
    <Block position={[0.26, 0.06, 0]} rotation={[0, 0, -0.5]} size={[0.18, 0.03, 0.03]} color="#d9d0c0" />
  </group>
);

/** Wooden framed desk photo showing pixel-art Grandpa & young Owen smiling with a tiny wolf! */
export const GrandpaPhotoFrame: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    {/* Warm walnut picture frame */}
    <Block position={[0, 0.34, 0]} size={[0.72, 0.68, 0.08]} color="#6e4423" />
    {/* Soft sky-blue photo background */}
    <Block position={[0, 0.34, 0.044]} size={[0.58, 0.54, 0.02]} color="#88c2eb" />
    {/* Grass ground stripe in photo */}
    <Block position={[0, 0.14, 0.056]} size={[0.58, 0.14, 0.015]} color="#62ad42" />
    {/* Pixel Grandpa (left) */}
    <Block position={[-0.13, 0.32, 0.06]} size={[0.14, 0.22, 0.015]} color="#5d7a64" />
    <Block position={[-0.13, 0.48, 0.06]} size={[0.13, 0.13, 0.015]} color="#e2b594" />
    <Block position={[-0.13, 0.54, 0.064]} size={[0.14, 0.05, 0.015]} color="#d8d6d2" />
    {/* Pixel young Owen (right) */}
    <Block position={[0.12, 0.28, 0.06]} size={[0.12, 0.18, 0.015]} color="#8f5932" />
    <Block position={[0.12, 0.41, 0.06]} size={[0.11, 0.11, 0.015]} color="#e4b898" />
    <Block position={[0.12, 0.46, 0.064]} size={[0.12, 0.04, 0.015]} color="#3e2616" />
    {/* Tiny pixel wolf between them */}
    <Block position={[0.0, 0.22, 0.065]} size={[0.1, 0.08, 0.015]} color="#ebe8e0" />
    <Block position={[0.0, 0.22, 0.072]} size={[0.04, 0.04, 0.01]} color="#f5d442" />
  </group>
);

/** Heavy iron Minecraft Anvil (for Rico's apology drop!). */
export const AnvilProp: React.FC<{ position?: Vec3; rotationY?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Block position={[0, 0.12, 0]} size={[0.74, 0.24, 0.52]} color="#3a3e46" />
    <Block position={[0, 0.36, 0]} size={[0.38, 0.24, 0.3]} color="#2b2e35" />
    <Block position={[0, 0.62, 0]} size={[0.88, 0.3, 0.5]} color="#4d535e" />
  </group>
);

/** Iron Axe prop for bully Rico. */
export const IronAxeProp: React.FC<{ position?: Vec3; rotation?: Vec3 }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
}) => (
  <group position={position} rotation={rotation}>
    <Block position={[0, 0.22, 0]} size={[0.07, 0.78, 0.07]} color="#6b4423" />
    <Block position={[0.14, 0.52, 0]} size={[0.26, 0.24, 0.08]} color="#cfd6de" />
    <Block position={[0.22, 0.42, 0]} size={[0.1, 0.16, 0.07]} color="#e6ecf2" />
  </group>
);

/** Breakable Oak Fence Gate (intact or chopped open!). */
export const FenceGateProp: React.FC<{ position?: Vec3; broken?: boolean }> = ({
  position = [0, 0, 0],
  broken = false,
}) => (
  <group position={position}>
    <Vox kind="log" position={[-0.95, 0.55, 0]} size={[0.22, 1.1, 0.22]} />
    <Vox kind="log" position={[0.95, 0.55, 0]} size={[0.22, 1.1, 0.22]} />
    {broken ? (
      <>
        <Block position={[-0.55, 0.14, 0.32]} rotation={[0.4, 0.6, 0.5]} size={[0.7, 0.12, 0.1]} color="#9e7445" />
        <Block position={[0.48, 0.12, -0.24]} rotation={[-0.3, -0.5, -0.4]} size={[0.68, 0.12, 0.1]} color="#8c6438" />
      </>
    ) : (
      <>
        <Vox kind="planks" position={[0, 0.8, 0]} size={[1.68, 0.16, 0.12]} />
        <Vox kind="planks" position={[0, 0.36, 0]} size={[1.68, 0.16, 0.12]} />
        <Vox kind="darkPlanks" position={[0, 0.58, 0]} size={[0.14, 0.68, 0.14]} />
      </>
    )}
  </group>
);
