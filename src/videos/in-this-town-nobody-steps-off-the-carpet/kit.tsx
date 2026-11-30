import React from "react";
import {
  Bell,
  Bubble,
  Hut,
  KID,
  LampPost,
  Pine,
  Player,
  Puffs,
  ROBE,
  Stall,
  SubscribeSign,
  Villager,
  ease,
  pop,
  ramp,
} from "../../../Topics/InThisTown";
import { StoneBillboard } from "../../../Topics/Explainer";
import {
  Block,
  Clouds,
  Dust,
  GodRay,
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
  kneelPose,
  moveBetween,
  storyScene,
} from "../../engine";
import type { Pose, Timing, Vec3 } from "../../engine";
import { MinecraftHeartBar } from "../../../Topics/Shared";
import timingData from "./timing.json";

export {
  Bell,
  Block,
  Bubble,
  Clouds,
  Dust,
  GodRay,
  Hut,
  KID,
  LampPost,
  MinecraftHeartBar,
  Pine,
  Player,
  Puffs,
  ROBE,
  Sign,
  SolidBox,
  Stall,
  StoneBillboard,
  SubscribeSign,
  Torch,
  Tree,
  Villager,
  Vox,
  Water,
  Zone,
  blendPose,
  cam,
  clamp01,
  ease,
  getPose,
  kneelPose,
  moveBetween,
  pop,
  ramp,
  storyScene,
};
export type { Pose, Timing, Vec3 };

export const timing = timingData as Timing;
export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [base[0] + dx, base[1] + dy, base[2] + dz];
export const subActor = (key: string) => ({ key, center: [0, 0.95, 0] as Vec3, size: [0.65, 1.9, 0.55] as Vec3, body: [0.35, 1.9] as [number, number] });
export const subProp = (key: string, center: Vec3, size: Vec3) => ({ key, center, size });

export const PLACE = {
  square: [0, 0, 0] as Vec3,
  school: [0, 0, 100] as Vec3,
  hill: [0, 0, 200] as Vec3,
} as const;

export const fastClock = (t: number, mult = 2.05, offset = 0) => t * mult + offset;

function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/** Snappy throwing pose for pelting snowballs onto iron helmets! */
export function throwPose(progress: number): Pose {
  const p = clamp01(progress);
  const wind = p < 0.35 ? ease(p / 0.35) : 1;
  const whip = p >= 0.35 ? ease((p - 0.35) / 0.45) : 0;
  return mkPose({
    bodyPitch: -0.1 * wind + 0.24 * whip,
    bodyYaw: -0.25 * wind + 0.55 * whip,
    torso: [0, 0, 0],
    head: [0.05 * whip, -0.15 * whip, 0],
    armR: [-2.4 * wind + 1.8 * whip, 0, -0.15],
    armL: [-0.9 * wind + 0.4 * whip, 0, 0.22],
    legR: [-0.2 * wind + 0.42 * whip, 0, 0],
    legL: [0.2 * wind - 0.35 * whip, 0, 0],
  });
}

export function shockRecoilPose(t: number): Pose {
  const a = Math.sin(clamp01(t * 2.6) * Math.PI * 0.5);
  return mkPose({
    bodyPitch: -0.22 * a,
    bodyY: -0.06 * a,
    torso: [0, 0, 0],
    head: [-0.16 * a, 0, 0],
    armR: [-1.45 * a, 0, -0.45 * a],
    armL: [-1.45 * a, 0, 0.45 * a],
    legR: [-0.22 * a, 0, 0],
    kneeR: [0.3 * a, 0, 0],
    legL: [0.16 * a, 0, 0],
  });
}

export function faintPose(progress: number): Pose {
  const a = ease(clamp01(progress));
  return mkPose({
    bodyPitch: -1.35 * a,
    bodyY: -0.58 * a,
    torso: [0, 0, 0],
    armR: [-1.8 * a, 0, -0.5 * a],
    armL: [-1.8 * a, 0, 0.5 * a],
    legR: [0.3 * a, 0, 0],
    legL: [0.3 * a, 0, 0],
  });
}

/** Hero Kid wearing Grandpa's chunky fluffy white wool boots around both feet! */
export function WoolBootLeo(props: {
  position?: Vec3;
  rotationY?: number;
  animation?: React.ComponentProps<typeof Player>["animation"];
  animDistance?: number;
  pose?: Pose;
  face?: React.ComponentProps<typeof Player>["face"];
  time?: number;
  children?: React.ReactNode;
}) {
  return (
    <group position={props.position} rotation={[0, props.rotationY ?? 0, 0]}>
      <Player
        who={0}
        animation={props.animation}
        animDistance={props.animDistance}
        pose={props.pose}
        face={props.face ?? "smile"}
        time={props.time}
      >
        {props.children}
      </Player>
      {/* Fluffy chunky white wool boot wraps at base of feet */}
      <Block position={[-0.14, 0.14, 0.02]} size={[0.3, 0.26, 0.34]} color="#f6f4ee" />
      <Block position={[0.14, 0.14, 0.02]} size={[0.3, 0.26, 0.34]} color="#f6f4ee" />
    </group>
  );
}

/** Iron-armored Raider wearing shiny metallic Iron Helmet & heavy Iron Boots! */
export function IronRaider(props: {
  position?: Vec3;
  rotationY?: number;
  animation?: React.ComponentProps<typeof Player>["animation"];
  animDistance?: number;
  pose?: Pose;
  face?: React.ComponentProps<typeof Player>["face"];
  time?: number;
  captain?: boolean;
}) {
  return (
    <group position={props.position} rotation={[0, props.rotationY ?? 0, 0]}>
      <Player
        who={3}
        animation={props.animation}
        animDistance={props.animDistance}
        pose={props.pose}
        face={props.face ?? "angry"}
        time={props.time}
      />
      {/* Shiny metallic Iron Helmet */}
      <Block position={[0, 1.72, 0]} size={[0.56, 0.32, 0.56]} color={props.captain ? "#dce4f0" : "#b8c4d4"} metalness={0.55} roughness={0.28} />
      {props.captain ? <Block position={[0, 1.94, 0]} size={[0.14, 0.18, 0.44]} color="#d9382e" /> : null}
      {/* Heavy clanking Iron Boots */}
      <Block position={[-0.14, 0.14, 0.02]} size={[0.28, 0.28, 0.32]} color="#aeb9c7" metalness={0.55} roughness={0.3} />
      <Block position={[0.14, 0.14, 0.02]} size={[0.28, 0.28, 0.32]} color="#aeb9c7" metalness={0.55} roughness={0.3} />
    </group>
  );
}

/** Adorable Minecraft Chicken strutting in tiny fluffy white wool socks! */
export function WoolSockChicken({ position = [0, 0, 0], rotationY = 0, t = 0 }: { position?: Vec3; rotationY?: number; t?: number }) {
  const bob = Math.abs(Math.sin(t * 7)) * 0.06;
  return (
    <group position={[position[0], position[1] + bob, position[2]]} rotation={[0, rotationY, 0]}>
      {/* Tiny fluffy white wool socks on chicken feet! */}
      <Block position={[-0.1, 0.08, 0]} size={[0.14, 0.14, 0.18]} color="#ffffff" />
      <Block position={[0.1, 0.08, 0]} size={[0.14, 0.14, 0.18]} color="#ffffff" />
      {/* Plump voxel body */}
      <Block position={[0, 0.34, 0]} size={[0.38, 0.34, 0.48]} color="#f5f3ec" />
      {/* Wings */}
      <Block position={[-0.22, 0.34, 0]} size={[0.08, 0.22, 0.32]} color="#e5e2d8" />
      <Block position={[0.22, 0.34, 0]} size={[0.08, 0.22, 0.32]} color="#e5e2d8" />
      {/* Head, beak & red wattle */}
      <Block position={[0, 0.62, 0.22]} size={[0.26, 0.28, 0.24]} color="#f5f3ec" />
      <Block position={[0, 0.6, 0.38]} size={[0.14, 0.08, 0.14]} color="#f2a93b" />
      <Block position={[0, 0.52, 0.34]} size={[0.09, 0.1, 0.08]} color="#d9382e" />
      <Block position={[-0.08, 0.66, 0.35]} size={[0.05, 0.05, 0.02]} color="#14181e" />
      <Block position={[0.08, 0.66, 0.35]} size={[0.05, 0.05, 0.02]} color="#14181e" />
    </group>
  );
}

/**
 * Towering 2.8m Minecraft Blind Guardian (Warden)!
 * - Dark teal-deepslate hide + bone ribcage + pulsing cyan soul-heart core (`heartBeat`)
 * - Twin glowing acoustic sculk tendrils/horns that twitch & snap toward sound (`hornGlow`, `headYaw`)
 * - Articulated walking stomp (`stride`) AND gentle respectful `kneel` (0..1)!
 */
export function WardenGiant({
  position = [0, 0, 0],
  rotationY = 0,
  stride = 0,
  roar = 0,
  kneel = 0,
  headYaw = 0,
  t = 0,
  scale = 1,
}: {
  position?: Vec3;
  rotationY?: number;
  stride?: number;
  roar?: number;
  kneel?: number;
  headYaw?: number;
  t?: number;
  scale?: number;
}) {
  const kn = clamp01(kneel);
  const pulse = 0.6 + Math.abs(Math.sin(t * (4.5 + roar * 5))) * 0.9;
  const swing = Math.sin(stride * 3.5) * 0.45 * (1 - kn);
  const hornTwitch = Math.sin(t * (10 + roar * 14)) * (0.08 + roar * 0.16);
  const bodyDrop = kn * 0.62;
  const bodyTilt = kn * 0.32 - roar * 0.18;

  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      {/* Massive stomping legs */}
      <group position={[-0.36, 0.9 - bodyDrop * 0.5, 0]} rotation={[swing, 0, 0]}>
        <Block position={[0, -0.45, 0]} size={[0.48, 0.92, 0.5]} color="#0f252b" />
        <Block position={[0, -0.82, 0.05]} size={[0.52, 0.22, 0.58]} color="#163b45" />
      </group>
      <group position={[0.36, 0.9 - bodyDrop * 0.5, 0]} rotation={[-swing, 0, 0]}>
        <Block position={[0, -0.45, 0]} size={[0.48, 0.92, 0.5]} color="#0f252b" />
        <Block position={[0, -0.82, 0.05]} size={[0.52, 0.22, 0.58]} color="#163b45" />
      </group>

      {/* Upper torso + bone ribcage + glowing cyan soul-heart core */}
      <group position={[0, 1.55 - bodyDrop, 0]} rotation={[bodyTilt, 0, 0]}>
        <Block position={[0, 0, 0]} size={[1.28, 1.25, 0.78]} color="#102930" />
        {/* Bone-ivory shoulder plates & chest ribs */}
        <Block position={[-0.56, 0.48, 0]} size={[0.34, 0.36, 0.84]} color="#b8b094" />
        <Block position={[0.56, 0.48, 0]} size={[0.34, 0.36, 0.84]} color="#b8b094" />
        <Block position={[-0.42, 0.14, 0.41]} size={[0.26, 0.12, 0.08]} color="#c9c2a6" />
        <Block position={[0.42, 0.14, 0.41]} size={[0.26, 0.12, 0.08]} color="#c9c2a6" />
        <Block position={[-0.42, -0.14, 0.41]} size={[0.26, 0.12, 0.08]} color="#c9c2a6" />
        <Block position={[0.42, -0.14, 0.41]} size={[0.26, 0.12, 0.08]} color="#c9c2a6" />
        {/* Pulsing glowing cyan soul-heart core! */}
        <mesh position={[0, 0.04, 0.4]}>
          <boxGeometry args={[0.52, 0.56, 0.12]} />
          <meshStandardMaterial color="#38f5ff" emissive="#12d6e6" emissiveIntensity={pulse} roughness={0.2} />
        </mesh>

        {/* Huge articulated arms */}
        <group position={[-0.86, 0.38, 0]} rotation={[-swing * 0.9 - roar * 1.15 - kn * 0.45, 0, 0.1]}>
          <Block position={[0, -0.58, 0]} size={[0.42, 1.26, 0.44]} color="#13333c" />
          <Block position={[0, -1.16, 0.04]} size={[0.46, 0.24, 0.48]} color="#25e3f0" emissive="#0ea5b8" emissiveIntensity={0.4} />
        </group>
        <group position={[0.86, 0.38, 0]} rotation={[swing * 0.9 - roar * 1.15 - kn * 0.45, 0, -0.1]}>
          <Block position={[0, -0.58, 0]} size={[0.42, 1.26, 0.44]} color="#13333c" />
          <Block position={[0, -1.16, 0.04]} size={[0.46, 0.24, 0.48]} color="#25e3f0" emissive="#0ea5b8" emissiveIntensity={0.4} />
        </group>

        {/* Blind armored head + roaring jaw + twin glowing acoustic horns! */}
        <group position={[0, 0.92, 0.04]} rotation={[kn * 0.2, headYaw, 0]}>
          <Block position={[0, 0, 0]} size={[0.88, 0.72, 0.78]} color="#123038" />
          <Block position={[0, 0.06, 0.4]} size={[0.72, 0.42, 0.06]} color="#b8b094" />
          {/* Dark open sonic mouth */}
          <Block position={[0, -0.14, 0.42]} size={[0.44, 0.18 + roar * 0.16, 0.06]} color="#071317" />
          {/* Left & Right Glowing Cyan Acoustic Sculk Horns */}
          <group position={[-0.56, 0.32, 0]} rotation={[0, 0, 0.3 + hornTwitch]}>
            <Block position={[0, 0.28, 0]} size={[0.2, 0.62, 0.14]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
            <Block position={[-0.14, 0.45, 0]} size={[0.18, 0.24, 0.14]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
          </group>
          <group position={[0.56, 0.32, 0]} rotation={[0, 0, -0.3 - hornTwitch]}>
            <Block position={[0, 0.28, 0]} size={[0.2, 0.62, 0.14]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
            <Block position={[0.14, 0.45, 0]} size={[0.18, 0.24, 0.14]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
          </group>
        </group>
      </group>
    </group>
  );
}

/** Expanding bright cyan acoustic vibration ring (sound traveling to the Warden!). */
export function SculkRing({ position = [0, 0.2, 0], progress = 0.5, scale = 1 }: { position?: Vec3; progress?: number; scale?: number }) {
  const p = clamp01(progress);
  const r = (0.35 + p * 1.45) * scale;
  return (
    <mesh position={position} rotation={[-Math.PI / 2, 0, 0]}>
      <ringGeometry args={[r * 0.78, r, 16]} />
      <meshBasicMaterial color="#38f5ff" transparent opacity={1 - p * 0.85} side={2} toneMapped={false} />
    </mesh>
  );
}

/** Carved Childhood Wooden Sword prop. */
export function WoodenSwordProp({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1 }: { position?: Vec3; rotation?: Vec3; scale?: number }) {
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <Block position={[0, 0.12, 0]} size={[0.09, 0.24, 0.09]} color="#6f4725" />
      <Block position={[0, 0.26, 0]} size={[0.36, 0.08, 0.1]} color="#8c5a30" />
      <Block position={[0, 0.66, 0]} size={[0.14, 0.72, 0.06]} color="#c99352" />
      <Block position={[0, 1.04, 0]} size={[0.09, 0.12, 0.06]} color="#d9aa6a" />
    </group>
  );
}

/** Three sparkling cyan Minecraft Diamonds gifted by the Warden! */
export function DiamondTrio({ position = [0, 0, 0], spin = 0, scale = 1 }: { position?: Vec3; spin?: number; scale?: number }) {
  return (
    <group position={position} scale={scale}>
      {[[-0.32, 0.18, 0.12], [0.32, 0.18, 0.12], [0, 0.22, -0.2]].map(([x, y, z], i) => (
        <mesh key={i} position={[x, y, z]} rotation={[0.2, spin + i * 1.1, 0.15]} castShadow>
          <octahedronGeometry args={[0.19, 0]} />
          <meshStandardMaterial color="#42f0ff" emissive="#18bdd4" emissiveIntensity={0.65} roughness={0.18} />
        </mesh>
      ))}
    </group>
  );
}

/** Chunky Minecraft Bread Loaf for sharing lunch at the well! */
export function BreadLoafProp({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1 }: { position?: Vec3; rotation?: Vec3; scale?: number }) {
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <Block position={[0, 0.08, 0]} size={[0.56, 0.16, 0.28]} color="#b87634" />
      <Block position={[0, 0.2, 0]} size={[0.48, 0.12, 0.24]} color="#d89748" />
    </group>
  );
}
