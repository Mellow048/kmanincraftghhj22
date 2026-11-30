import React from "react";
import {
  BadgePop,
  Block,
  ChatToast,
  CherryCabinMap,
  Clouds,
  ComputerRoomMap,
  Dust,
  Glow,
  GodRay,
  LightPool,
  OpeningChest,
  ServerPlayer,
  Sign,
  Torch,
  Tree,
  VillageStreet,
  Vox,
  Water,
  Zone,
  cam,
  clamp01,
  storyScene,
} from "../../../Topics/ServerLore";
import { SolidBox, getPose, kneelPose, moveBetween } from "../../engine";
import type { Pose, Timing, Vec3 } from "../../engine";
import { Puffs } from "../../../Topics/Shared";
import timingData from "./timing.json";

/** Floating red voxel Minecraft hearts rising joyfully above characters! */
export const FloatingHearts: React.FC<{ position: Vec3; time?: number }> = ({ position, time = 0 }) => (
  <group position={position}>
    {[
      [-0.45, 0.0, 0.1, 0],
      [0.0, 0.25, -0.1, 1.3],
      [0.45, 0.1, 0.12, 2.5],
    ].map(([hx, hy, hz, ph], i) => {
      const lift = ((time * 0.9 + ph!) % 1.4) * 0.7;
      return (
        <group key={i} position={[hx!, hy! + lift, hz!]} scale={0.18}>
          <Block position={[-0.4, 0.35, 0]} size={[0.7, 0.7, 0.4]} color="#ff3b5c" emissive="#d9163a" emissiveIntensity={0.75} />
          <Block position={[0.4, 0.35, 0]} size={[0.7, 0.7, 0.4]} color="#ff3b5c" emissive="#d9163a" emissiveIntensity={0.75} />
          <Block position={[0, -0.15, 0]} size={[1.1, 0.75, 0.4]} color="#ff3b5c" emissive="#d9163a" emissiveIntensity={0.75} />
          <Block position={[0, -0.65, 0]} size={[0.55, 0.5, 0.4]} color="#ff3b5c" emissive="#d9163a" emissiveIntensity={0.75} />
        </group>
      );
    })}
  </group>
);

export {
  BadgePop,
  Block,
  ChatToast,
  CherryCabinMap,
  Clouds,
  ComputerRoomMap,
  Dust,
  Glow,
  GodRay,
  LightPool,
  OpeningChest,
  Puffs,
  ServerPlayer,
  Sign,
  SolidBox,
  Torch,
  Tree,
  VillageStreet,
  Vox,
  Water,
  Zone,
  cam,
  clamp01,
  kneelPose,
  moveBetween,
  storyScene,
};
export type { Pose, Timing, Vec3 };

export const timing = timingData as Timing;

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [base[0] + dx, base[1] + dy, base[2] + dz];
export const subActor = (key: string) => ({ key, center: [0, 0.95, 0] as Vec3, size: [0.65, 1.9, 0.55] as Vec3, body: [0.35, 1.9] as [number, number] });
export const subProp = (key: string, center: Vec3, size: Vec3) => ({ key, center, size });

export const PLACE = {
  town: [0, 0, 0] as Vec3,
  forest: [0, 0, 100] as Vec3,
  mine: [0, 0, 200] as Vec3,
  bedroom: [0, 0, 300] as Vec3,
  cabin: [0, 0, 400] as Vec3,
  rails: [0, 0, 500] as Vec3,
};

export function ease(x: number): number {
  const t = clamp01(x);
  return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
}
export function ramp(t: number, start: number, end: number): number {
  return clamp01((t - start) / Math.max(0.001, end - start));
}
export function fastClock(t: number, mult = 2.0, phase = 0): number {
  return t * mult + phase;
}
export function faceTo(from: Vec3, to: Vec3): number {
  return Math.atan2(to[0] - from[0], to[2] - from[2]);
}

function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/** Stiff frozen 90-degree turn pose (Leo stops dead still for 3 seconds to turn!). */
export function stiffFreezePose(): Pose {
  return mkPose({
    torso: [0, 0, 0],
    head: [0.05, 0, 0],
    armR: [0, 0, -0.05],
    armL: [0, 0, 0.05],
  });
}

/** Sad slumped IRL pose (unified bodyPitch, torso bolted [0,0,0]!). */
export function sadPose(t: number): Pose {
  return mkPose({
    bodyPitch: 0.1,
    torso: [0, 0, 0],
    head: [0.22 + Math.sin(t * 2.2) * 0.04, 0, 0],
    armR: [-0.25, 0, -0.1],
    armL: [-0.15, 0, 0.1],
  });
}

/** Physical two-handed wooden chest opening pose (Owner opens Leo's chest!). */
export function openChestPose(p: number): Pose {
  const u = ease(p);
  return mkPose({
    bodyPitch: 0.24 * u,
    torso: [0, 0, 0],
    head: [0.2 * u, 0, 0],
    armR: [-1.15 * u, -0.15 * u, -0.08],
    armL: [-1.15 * u, 0.15 * u, 0.08],
  });
}

/** Physical two-handed signed book holding pose (Owner reads Leo's book!). */
export function holdBookPose(t: number): Pose {
  return mkPose({
    bodyPitch: 0.08,
    torso: [0, 0, 0],
    head: [0.26 + Math.sin(t * 2.5) * 0.03, 0, 0],
    armR: [-1.05, -0.28, -0.12],
    armL: [-1.05, 0.28, 0.12],
  });
}

/** Seated minecart riding pose (hands up cheering smoothly around golden curves!). */
export function rideCartPose(t: number): Pose {
  const wave = Math.sin(t * 7.5) * 0.18;
  return mkPose({
    torso: [0, 0, 0],
    bodyY: -0.24,
    legL: [-1.25, 0, 0],
    legR: [-1.25, 0, 0],
    armL: [-2.1 + wave, 0, 0.24],
    armR: [-2.1 - wave, 0, -0.24],
    head: [-0.08, Math.sin(t * 3) * 0.12, 0],
  });
}

/** Bold White Plaster Arm Cast + Medical Sling worn on Leo's right arm in IRL bedroom scenes! */
export const LeoWithCast: React.FC<{
  rotationY?: number;
  face?: "neutral" | "sad" | "grin" | "wow";
  pose?: Pose;
  tears?: number;
  leftHandShift?: number; // 0 = keyboard (left), 1 = mouse (right)
}> = ({ rotationY = 0, face = "sad", pose, tears = 0, leftHandShift = 0 }) => {
  const p =
    pose ??
    mkPose({
      bodyPitch: 0.1,
      torso: [0, 0, 0],
      head: [0.18, leftHandShift * 0.22 - 0.1, 0],
      // Right arm immobilized across torso inside white plaster cast!
      armR: [-0.85, -0.35, -0.15],
      // Left arm reaches forward to keyboard (0) and shifts across to mouse (1)!
      armL: [-1.05, -0.25 + leftHandShift * 0.65, 0.12],
    });
  return (
    <group rotation={[0, rotationY, 0]}>
      <ServerPlayer role="hero" nameTag="Leo" pose={p} face={face} tears={tears} />
      {/* Bold chunky White Plaster Arm Cast + Blue Medical Sling visibly strapped across Leo's right arm! */}
      <group position={[-0.22, 1.06, 0.26]} rotation={[0.15, 0.2, -0.65]}>
        <Block position={[0, 0, 0]} size={[0.28, 0.56, 0.28]} color="#f5f5f2" />
        <Block position={[0, 0.14, 0.02]} size={[0.3, 0.1, 0.3]} color="#e3e7ee" />
        <Block position={[0, -0.14, 0.02]} size={[0.3, 0.1, 0.3]} color="#e3e7ee" />
        {/* Medical blue sling strap up to neck */}
        <Block position={[0.14, 0.24, -0.08]} size={[0.12, 0.42, 0.08]} color="#3a7bd5" />
      </group>
    </group>
  );
};

/** Detailed IRL Keyboard + Glowing Gaming Mouse on Desk Macro Prop. */
export const KeyboardMouseMacro: React.FC<{ position: Vec3; handOnMouse?: number; scale?: number }> = ({
  position,
  handOnMouse = 0,
  scale = 1,
}) => {
  const handX = -0.34 + clamp01(handOnMouse) * 0.72;
  return (
    <group position={position} scale={scale}>
      {/* Dark oak desk surface */}
      <Block position={[0, 0, 0]} size={[1.95, 0.1, 0.95]} color="#5e3e24" />
      {/* RGB Mechanical Keyboard (Left) */}
      <Block position={[-0.36, 0.09, 0.04]} size={[0.88, 0.08, 0.38]} color="#1b202b" />
      {[-0.64, -0.48, -0.32, -0.16].map((kx, i) => (
        <Block
          key={i}
          position={[kx, 0.145, 0.04]}
          size={[0.12, 0.04, 0.24]}
          color={i === 1 && handOnMouse < 0.5 ? "#52d1ff" : "#3a4459"}
          emissive={i === 1 && handOnMouse < 0.5 ? "#29b6f6" : "#000000"}
          emissiveIntensity={0.9}
        />
      ))}
      {/* Glowing Gaming Mouse (Right) */}
      <Block position={[0.42, 0.09, 0.06]} size={[0.26, 0.1, 0.36]} color="#1d2330" />
      <Block
        position={[0.42, 0.145, 0.02]}
        size={[0.18, 0.03, 0.14]}
        color={handOnMouse > 0.5 ? "#52ff9a" : "#38bdf8"}
        emissive={handOnMouse > 0.5 ? "#22e574" : "#1d9be0"}
        emissiveIntensity={0.95}
      />
      {/* Leo's Left Minecraft Hand sliding smoothly from W-key across to Mouse! */}
      <group position={[handX, 0.26, 0.16]}>
        <Block position={[0, 0, 0]} size={[0.22, 0.16, 0.34]} color="#f0c8a0" />
        <Block position={[0, 0.02, 0.24]} size={[0.24, 0.18, 0.2]} color="#2b6cb0" />
      </group>
    </group>
  );
};

/** Glowing Redstone Lava Trench spanning the cobble road (zero Z-fighting: top at +0.02 inside cut frame!). */
export const LavaTrench: React.FC<{ position: Vec3; width?: number; pulse?: number }> = ({
  position,
  width = 3.8,
  pulse = 0,
}) => (
  <group position={position}>
    {/* Dark obsidian curb framing the trench cleanly */}
    <Block position={[0, 0.06, -0.92]} size={[width + 0.4, 0.12, 0.22]} color="#25202d" />
    <Block position={[0, 0.06, 0.92]} size={[width + 0.4, 0.12, 0.22]} color="#25202d" />
    {/* Molten glowing lava core */}
    <Block
      position={[0, 0.04, 0]}
      size={[width, 0.08, 1.62]}
      color="#ff5a14"
      emissive="#ff4500"
      emissiveIntensity={1.15 + Math.sin(pulse * 7) * 0.22}
    />
    <Block
      position={[0.25, 0.085, 0.15]}
      size={[width * 0.55, 0.02, 0.55]}
      color="#ffd23f"
      emissive="#ffb700"
      emissiveIntensity={1.25}
      castShadow={false}
    />
  </group>
);

/** Crisp Readable 3D Open Signed Book Page (`"ONE ARM IN A CAST.\nMUST STOP TO TURN."`). */
export const OpenBookPage: React.FC<{ position: Vec3; rotationY?: number; scale?: number }> = ({
  position,
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0, -0.05]} size={[2.25, 1.52, 0.1]} color="#542c16" />
    <Block position={[-0.52, 0, 0.02]} size={[1.0, 1.38, 0.05]} color="#f6ebd0" />
    <Block position={[0.52, 0, 0.02]} size={[1.0, 1.38, 0.05]} color="#f6ebd0" />
    <Sign position={[-0.52, 0.06, 0.065]} title={"ONE ARM\nIN A CAST."} />
    <Sign position={[0.52, 0.06, 0.065]} title={"MUST STOP\nTO TURN."} />
  </group>
);

/** Small 3D Signed Book held cleanly in the Server Owner's hands! */
export const HeldSignedBook: React.FC<{ position: Vec3 }> = ({ position }) => (
  <group position={position} rotation={[0.45, 0, 0]}>
    <Block position={[0, 0, 0]} size={[0.44, 0.32, 0.08]} color="#6b3416" />
    <Block position={[0, 0, 0.045]} size={[0.38, 0.26, 0.03]} color="#f7eed6" />
  </group>
);

/** Chopped Oak Tree with split log drop for `2.tree` / `2.chop`! */
export const ChoppedOak: React.FC<{ position: Vec3; chopped?: number }> = ({ position, chopped = 0 }) => {
  const c = clamp01(chopped);
  return (
    <group position={position}>
      {/* Solid stump */}
      <Vox kind="darkPlanks" tint="#5e3d20" position={[0, 0.35, 0]} size={[0.78, 0.7, 0.78]} />
      {/* Upper trunk & lush canopy tipping cleanly aside when chopped! */}
      <group position={[c * 0.7, 0.7, 0]} rotation={[0, 0, -c * 1.15]}>
        <Vox kind="darkPlanks" tint="#6b4626" position={[0, 1.45, 0]} size={[0.76, 2.9, 0.76]} />
        <Block position={[0, 3.25, 0]} size={[3.2, 1.4, 3.2]} color="#3a8a35" />
        <Block position={[0, 4.15, 0]} size={[2.2, 0.9, 2.2]} color="#4aa343" />
      </group>
    </group>
  );
};

/** Shiny Detailed Minecraft Iron Minecart! */
export const IronMinecart: React.FC<{ position: Vec3; rotationY?: number; scale?: number }> = ({
  position,
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.22, 0]} size={[1.18, 0.14, 1.42]} color="#5c6473" />
    <Block position={[-0.54, 0.56, 0]} size={[0.12, 0.62, 1.42]} color="#9ba4b5" />
    <Block position={[0.54, 0.56, 0]} size={[0.12, 0.62, 1.42]} color="#9ba4b5" />
    <Block position={[0, 0.56, -0.66]} size={[1.18, 0.62, 0.12]} color="#8892a3" />
    <Block position={[0, 0.56, 0.66]} size={[1.18, 0.62, 0.12]} color="#8892a3" />
    {[-0.46, 0.46].map((wx, i) =>
      [-0.48, 0.48].map((wz, j) => (
        <Block key={`${i}-${j}`} position={[wx, 0.1, wz]} size={[0.12, 0.22, 0.22]} color="#2b303b" />
      )),
    )}
  </group>
);

/** Glowing Diamond Armor Gift Pile tossed to Leo at Town Square (`6.gear`)! */
export const DiamondGiftPile: React.FC<{ position: Vec3; spin?: number }> = ({ position, spin = 0 }) => (
  <group position={position} rotation={[0, spin, 0]}>
    <Block position={[0, 0.22, 0]} size={[0.52, 0.44, 0.34]} color="#42e3f5" emissive="#1bb9cc" emissiveIntensity={0.65} />
    <Block position={[-0.32, 0.14, 0.22]} size={[0.3, 0.28, 0.3]} color="#6ff0ff" emissive="#25cbe0" emissiveIntensity={0.55} />
    <Block position={[0.32, 0.18, 0.18]} size={[0.16, 0.36, 0.16]} color="#2ec7db" emissive="#159eb0" emissiveIntensity={0.65} />
  </group>
);
