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
  ADULT,
  Bits,
  Blaze,
  Bubble,
  CHILD,
  DEG,
  EAST,
  Fence,
  FireLight,
  Hut,
  KID,
  LampPost,
  NORTH,
  Player,
  Poppy,
  Puffs,
  ROBE,
  SOUTH,
  Slime,
  Smoke,
  Stall,
  SubscribeSign,
  Villager,
  WEST,
  Wisps,
  ahead,
  beside,
  chestOf,
  ease,
  faceOf,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  ADULT,
  Bits,
  Blaze,
  Block,
  Bubble,
  CHILD,
  Clouds,
  DEG,
  Dust,
  EAST,
  Fence,
  FireLight,
  Glow,
  GodRay,
  Hut,
  KID,
  LampPost,
  LightPool,
  NORTH,
  Player,
  Poppy,
  Puffs,
  ROBE,
  SOUTH,
  Slime,
  Smoke,
  SolidBox,
  Stall,
  SubscribeSign,
  Torch,
  Tree,
  Villager,
  Vox,
  WEST,
  Wisps,
  Zone,
  ahead,
  beside,
  cam,
  chestOf,
  ease,
  faceOf,
  jolt,
  moveBetween,
  plankTex,
  pop,
  ramp,
  storyScene,
  useActiveShot,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

/** Three physically separated zones for the village square, Holt's forge yard, and the green hills. */
export const PLACE = {
  village: [0, 0, 0] as Vec3,
  forge: [0, 0, 64] as Vec3,
  hills: [0, 0, 128] as Vec3,
};

export const on = (base: Vec3, x: number, y: number, z: number): Vec3 => [
  base[0] + x,
  base[1] + y,
  base[2] + z,
];

/** Subject helper for pictureCheck: crisp bounding box + optional collision body. */
export const subKid = (key: string): ShotSubject => ({
  key,
  center: [0, 0.72, 0],
  size: [0.62, 1.35, 0.55],
  body: [0.32, 1.35],
});

export const subAdult = (key: string): ShotSubject => ({
  key,
  center: [0, 0.92, 0],
  size: [0.72, 1.82, 0.62],
  body: [0.36, 1.82],
});

export const subSlime = (key: string, s: number, withBody = true): ShotSubject => ({
  key,
  center: [0, s * 0.5, 0],
  size: [s * 0.95, s * 0.95, s * 0.95],
  ...(withBody ? { body: [s * 0.44, s * 0.92] as [number, number] } : {}),
});

export const subProp = (key: string, center: Vec3, size: Vec3): ShotSubject => ({
  key,
  center,
  size,
});

// ----------------------------------------------------------------------------- cast

type A = Partial<MinecraftAvatarProps>;

/** Sam: bright coral-red hoodie & dark denim so he pops instantly against neon-green slimes and oak village wood. */
export const Sam: React.FC<A> = (p) => (
  <MinecraftAvatar
    scale={KID}
    outfit="hoodie"
    skin="#e0ac84"
    hair="#3b2314"
    colors={{ torso: "#d94236", arms: "#c7392e", legs: "#2b395c" }}
    blink
    {...p}
  />
);

/** Kai: Sam's best friend in a bright cobalt vest. */
export const Kai: React.FC<A> = (p) => (
  <MinecraftAvatar
    scale={KID}
    outfit="tee"
    skin="#c98e63"
    hair="#1f1712"
    colors={{ torso: "#2f7ad6", arms: "skin", legs: "#3e4659" }}
    blink
    {...p}
  />
);

/** Blacksmith Holt: tall gruff smith in dark charcoal forge apron & soot-grey boots. */
export const Holt: React.FC<A> = (p) => (
  <MinecraftAvatar
    scale={1.04}
    outfit="hoodie"
    skin="#cf9974"
    hair="#2e2926"
    colors={{ torso: "#484d57", arms: "#78533a", legs: "#2a2d33" }}
    blink
    {...p}
  />
);

/** Mayor Oak: burgundy coat, gold trim, pompous frown. */
export const MayorOak: React.FC<A> = (p) => (
  <MinecraftAvatar
    scale={1.02}
    outfit="suit"
    skin="#e6b692"
    hair="#c8c2b8"
    colors={{ torso: "#8a2626", arms: "#7a2020", legs: "#2c2426" }}
    blink
    {...p}
  />
);

// ----------------------------------------------------------------------------- bespoke Minecraft props

/** Iconic voxel Minecraft wooden sword — optionally speckled with green slime scuffs! */
export const WoodenSwordProp: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
  scuffs?: boolean;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, scuffs = true }) => (
  <group position={position} rotation={rotation} scale={scale}>
    {/* Pommel & grip */}
    <Block position={[0, -0.26, 0]} size={[0.11, 0.11, 0.08]} color="#4e3219" />
    <Block position={[0, -0.14, 0]} size={[0.08, 0.22, 0.07]} color="#6b4423" />
    {/* Crossguard */}
    <Block position={[0, 0.01, 0]} size={[0.34, 0.09, 0.09]} color="#54361b" />
    {/* Wooden blade */}
    <Block position={[0, 0.36, 0]} size={[0.12, 0.64, 0.06]} color="#a87c4b" />
    <Block position={[0, 0.71, 0]} size={[0.08, 0.1, 0.06]} color="#b88b58" />
    {/* Green slime scuffs along blade edge */}
    {scuffs ? (
      <>
        <Block position={[0.04, 0.48, 0.036]} size={[0.06, 0.14, 0.02]} color="#5bd43b" emissive="#40a826" emissiveIntensity={0.35} />
        <Block position={[-0.03, 0.28, 0.036]} size={[0.07, 0.09, 0.02]} color="#6fe64e" emissive="#40a826" emissiveIntensity={0.35} />
        <Block position={[0.01, 0.61, 0.036]} size={[0.06, 0.07, 0.02]} color="#4ec432" emissive="#35941e" emissiveIntensity={0.3} />
      </>
    ) : null}
  </group>
);

/** Wooden broom with bright straw bristles (for Holt's broom-swat flashback!). */
export const BroomProp: React.FC<{ position?: Vec3; rotation?: Vec3 }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
}) => (
  <group position={position} rotation={rotation}>
    <Block position={[0, 0.55, 0]} size={[0.07, 1.3, 0.07]} color="#855a30" />
    <Block position={[0, -0.12, 0]} size={[0.38, 0.1, 0.12]} color="#a3392b" />
    <Block position={[0, -0.32, 0]} size={[0.44, 0.32, 0.14]} color="#dfc15c" />
  </group>
);

/** Iconic Minecraft cobblestone & oak water well (non-overlapping parts). */
export const VillageWell: React.FC<{ position?: Vec3 }> = ({ position = [0, 0, 0] }) => (
  <group position={position}>
    {/* Rim walls around central blue water */}
    <Vox kind="cobble" position={[0, 0.45, -1.05]} size={[2.5, 0.9, 0.4]} />
    <Vox kind="cobble" position={[0, 0.45, 1.05]} size={[2.5, 0.9, 0.4]} />
    <Vox kind="cobble" position={[-1.05, 0.45, 0]} size={[0.4, 0.9, 1.7]} />
    <Vox kind="cobble" position={[1.05, 0.45, 0]} size={[0.4, 0.9, 1.7]} />
    {/* Bright blue Minecraft water inside */}
    <Block position={[0, 0.65, 0]} size={[1.68, 0.12, 1.68]} color="#2c7be5" emissive="#1c5bb5" emissiveIntensity={0.28} />
    {/* Four wooden corner posts + roof */}
    {([-1.02, 1.02] as const).flatMap((x) =>
      ([-1.02, 1.02] as const).map((z) => (
        <Vox key={`wp_${x}_${z}`} kind="log" position={[x, 1.75, z]} size={[0.24, 1.7, 0.24]} />
      )),
    )}
    <Vox kind="planks" position={[0, 2.75, 0]} size={[2.8, 0.28, 2.8]} />
    <Vox kind="darkPlanks" position={[0, 3.03, 0]} size={[2.1, 0.28, 2.1]} />
  </group>
);

/** Wooden harvest hay wagon — supports burning blaze + water-doused steam state! */
export const HayWagon: React.FC<{
  position?: Vec3;
  rotationY?: number;
  fire?: number;
  wet?: boolean;
}> = ({ position = [0, 0, 0], rotationY = 0, fire = 0, wet = false }) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    {/* 4 spoked dark oak wheels */}
    {([-0.92, 0.92] as const).flatMap((x) =>
      ([-0.95, 0.95] as const).map((z) => (
        <Block key={`wh_${x}_${z}`} position={[x, 0.36, z]} size={[0.16, 0.72, 0.72]} color="#4d321c" />
      )),
    )}
    {/* Wagon bed */}
    <Vox kind="planks" position={[0, 0.68, 0]} size={[1.75, 0.18, 2.4]} />
    <Vox kind="darkPlanks" position={[-0.86, 0.98, 0]} size={[0.1, 0.45, 2.4]} />
    <Vox kind="darkPlanks" position={[0.86, 0.98, 0]} size={[0.1, 0.45, 2.4]} />
    <Vox kind="darkPlanks" position={[0, 0.98, -1.16]} size={[1.75, 0.45, 0.1]} />
    {/* Stacked golden hay bales with red bands */}
    {[
      [-0.36, 1.15, -0.52],
      [0.36, 1.15, -0.52],
      [-0.36, 1.15, 0.44],
      [0.36, 1.15, 0.44],
      [0, 1.82, -0.05],
    ].map(([hx, hy, hz], i) => (
      <group key={`hb_${i}`} position={[hx, hy, hz]}>
        <Block position={[0, 0, 0]} size={[0.68, 0.68, 0.82]} color={wet ? "#8f7b3a" : "#e0bd43"} />
        <Block position={[0, 0, 0]} size={[0.7, 0.11, 0.84]} color="#b8342a" />
      </group>
    ))}
    {fire > 0.05 ? (
      <group position={[0, 2.05, 0]} scale={0.7 + fire * 0.9}>
        <Blaze position={[0, 0, 0]} />
        <Blaze position={[-0.45, -0.25, 0.35]} />
        <Blaze position={[0.45, -0.2, -0.35]} />
        <Smoke position={[0, 0.9, 0]} />
        <FireLight position={[0, 1.2, 0]} />
      </group>
    ) : null}
    {wet ? <Puffs position={[0, 2.2, 0]} color="#d6ecff" count={8} size={0.28} /> : null}
  </group>
);

/** Minecraft iron bucket (empty or filled with bright blue water!). */
export const IronBucketProp: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  filled?: boolean;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], filled = false }) => (
  <group position={position} rotation={rotation}>
    <Block position={[0, 0.16, 0]} size={[0.3, 0.32, 0.3]} color="#b5bcc4" />
    <Block position={[0, 0.33, 0]} size={[0.34, 0.06, 0.34]} color="#d5dbe3" />
    <Block
      position={[0, 0.31, 0]}
      size={[0.24, 0.05, 0.24]}
      color={filled ? "#2b82ed" : "#40454d"}
      emissive={filled ? "#1f6ad0" : "#000000"}
      emissiveIntensity={filled ? 0.35 : 0}
    />
  </group>
);

/** Voxel Minecraft melon blocks (whole or squashed splats!). */
export const MelonBlock: React.FC<{ position?: Vec3; squashed?: boolean }> = ({
  position = [0, 0, 0],
  squashed = false,
}) => (
  <group position={position}>
    {squashed ? (
      <>
        <Block position={[0, 0.07, 0]} size={[0.68, 0.12, 0.64]} color="#df4646" />
        <Block position={[0.16, 0.13, 0.1]} size={[0.18, 0.06, 0.2]} color="#5ea335" />
        <Block position={[-0.18, 0.13, -0.14]} size={[0.2, 0.06, 0.18]} color="#4d8f28" />
        <Block position={[0.02, 0.14, -0.04]} size={[0.06, 0.03, 0.06]} color="#1d1b18" />
      </>
    ) : (
      <>
        <Block position={[0, 0.28, 0]} size={[0.56, 0.56, 0.56]} color="#7ab839" />
        <Block position={[0, 0.28, 0]} size={[0.58, 0.12, 0.58]} color="#4c8222" />
      </>
    )}
  </group>
);

/** Voxel bright orange carrot treat (Holt's finale gift!). */
export const CarrotProp: React.FC<{ position?: Vec3; rotation?: Vec3 }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
}) => (
  <group position={position} rotation={rotation}>
    <Block position={[0, 0.08, 0]} size={[0.12, 0.24, 0.12]} color="#f07e1a" />
    <Block position={[0, 0.22, 0]} size={[0.15, 0.12, 0.15]} color="#f79128" />
    <Block position={[0, 0.34, 0]} size={[0.18, 0.14, 0.12]} color="#44a832" />
  </group>
);

/** Red-framed Minecraft warning post ("NO HIT" sign). */
export const WarningPost: React.FC<{ position?: Vec3; rotationY?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Vox kind="log" position={[0, 0.72, 0]} size={[0.18, 1.44, 0.18]} />
    <Block position={[0, 1.56, 0]} size={[1.18, 0.74, 0.12]} color="#b82424" />
    <Block position={[0, 1.56, 0.05]} size={[1.02, 0.58, 0.05]} color="#f4e8ce" />
    {/* Bold red X mark */}
    <Block position={[0, 1.56, 0.085]} rotation={[0, 0, 0.72]} size={[0.56, 0.11, 0.03]} color="#d62222" />
    <Block position={[0, 1.56, 0.085]} rotation={[0, 0, -0.72]} size={[0.56, 0.11, 0.03]} color="#d62222" />
  </group>
);

/** Helper for authentic bouncy slime hop cycle: returns `{ y, squash }`. */
export const slimeHop = (t: number, height = 0.55, speed = 4.6, phase = 0): { y: number; squash: number } => {
  const s = Math.sin(t * speed + phase);
  if (s >= 0) {
    return { y: s * height, squash: -s * 0.25 };
  }
  return { y: 0, squash: Math.min(0.65, -s * 0.65) };
};
