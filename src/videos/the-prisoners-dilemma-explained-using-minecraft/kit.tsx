import React, { useMemo } from "react";
import * as THREE from "three";
import {
  Arrow,
  Balance,
  BarChart,
  CitizenLead,
  CoinPile,
  CompareChestPair,
  EliteLead,
  Felint,
  IngotStack,
  ShopStall,
  StoneBillboard,
  cam,
  ease,
  pop,
  ramp,
  storyScene,
} from "../../../Topics/Explainer";
import type { CitizenVariant } from "../../../Topics/Explainer";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  Sign,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
  blendPose,
  clamp01,
  getPose,
  kneelPose,
  moveBetween,
} from "../../engine";
import type { Pose, Timing, Vec3 } from "../../engine";
import { Bubble, Hut, LampPost, Pine, Puffs } from "../../../Topics/InThisTown";
import { OpeningChest } from "../../../Topics/ServerLore";
import { MinecraftFire } from "../../../Topics/Shared";
import timingData from "./timing.json";

export {
  Arrow,
  Balance,
  BarChart,
  Block,
  Bubble,
  CitizenLead,
  Clouds,
  CoinPile,
  CompareChestPair,
  Dust,
  EliteLead,
  Felint,
  Glow,
  GodRay,
  Hut,
  IngotStack,
  LampPost,
  MinecraftFire,
  OpeningChest,
  Pine,
  Puffs,
  ShopStall,
  Sign,
  SolidBox,
  StoneBillboard,
  Torch,
  Tree,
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
export type { CitizenVariant, Pose, Timing, Vec3 };

export const timing = timingData as Timing;
export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [base[0] + dx, base[1] + dy, base[2] + dz];
export const subActor = (key: string) => ({ key, center: [0, 0.95, 0] as Vec3, size: [0.65, 1.9, 0.55] as Vec3, body: [0.35, 1.9] as [number, number] });
export const subProp = (key: string, center: Vec3, size: Vec3) => ({ key, center, size });

export const PLACE = {
  plaza: [0, 0, 0] as Vec3,
  bridge: [0, 0, 100] as Vec3,
  market: [0, 0, 200] as Vec3,
  gorge: [0, 0, 300] as Vec3,
} as const;

export const VARIANTS: CitizenVariant[] = ["sam", "alex", "maya", "builder", "leo"];

export const fastClock = (t: number, mult = 2.05, offset = 0) => t * mult + offset;

export function faceTo(from: Vec3, to: Vec3): number {
  return Math.atan2(to[0] - from[0], to[2] - from[2]);
}

function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

export function reachGrabPose(amount: number, twoHands = false): Pose {
  const a = clamp01(amount);
  return mkPose({
    bodyPitch: 0.14 * a,
    torso: [0, 0, 0],
    head: [-0.08 * a, 0, 0],
    armR: [-1.22 * a, 0, -0.08 * a],
    armL: twoHands ? [-1.22 * a, 0, 0.08 * a] : [0.22 * a, 0, 0.12 * a],
    legR: [0.16 * a, 0, 0],
    legL: [-0.14 * a, 0, 0],
  });
}

export function leverSlamPose(progress: number): Pose {
  const p = clamp01(progress);
  const slam = ease(clamp01((p - 0.18) / 0.52));
  return mkPose({
    bodyPitch: 0.22 * slam,
    bodyY: -0.06 * slam,
    torso: [0, 0, 0],
    head: [0.12 * slam, 0, 0],
    armR: [-1.9 + 1.45 * slam, 0, -0.1],
    armL: [-0.85 * slam, 0, 0.22],
    legR: [0.25 * slam, 0, 0],
    kneeR: [0.22 * slam, 0, 0],
    legL: [-0.24 * slam, 0, 0],
  });
}

export function shockRecoilPose(t: number): Pose {
  const a = Math.sin(clamp01(t * 2.6) * Math.PI * 0.5);
  return mkPose({
    bodyPitch: -0.22 * a,
    bodyY: -0.08 * a,
    torso: [0, 0, 0],
    head: [-0.18 * a, 0, 0],
    armR: [-1.45 * a, 0, -0.45 * a],
    armL: [-1.45 * a, 0, 0.45 * a],
    legR: [-0.24 * a, 0, 0],
    kneeR: [0.32 * a, 0, 0],
    legL: [0.18 * a, 0, 0],
  });
}

export function sadPose(t: number): Pose {
  const sway = Math.sin(t * 2.2) * 0.04;
  return mkPose({
    bodyPitch: 0.22,
    bodyY: -0.05,
    torso: [0, 0, 0],
    head: [0.34, sway, 0],
    armR: [0.14, 0, -0.08],
    armL: [0.14, 0, 0.08],
  });
}

export function LeoActor(props: {
  position?: Vec3;
  rotationY?: number;
  animation?: React.ComponentProps<typeof CitizenLead>["animation"];
  animDistance?: number;
  pose?: Pose;
  face?: React.ComponentProps<typeof CitizenLead>["face"];
  lookAt?: Vec3;
  time?: number;
  showTag?: boolean;
  children?: React.ReactNode;
}) {
  return (
    <CitizenLead
      variant="leo"
      nameTag={props.showTag === false ? undefined : "Leo"}
      position={props.position}
      rotationY={props.rotationY}
      animation={props.animation}
      animDistance={props.animDistance}
      pose={props.pose}
      face={props.face}
      lookAt={props.lookAt}
      time={props.time}
    >
      {props.children}
    </CitizenLead>
  );
}

/** Stacked glowing Minecraft emerald cluster. */
export function EmeraldStack({
  position = [0, 0, 0],
  count = 4,
  scale = 1,
}: {
  position?: Vec3;
  count?: number;
  scale?: number;
}) {
  const spots: Vec3[] = [
    [0, 0.16, 0],
    [-0.22, 0.16, 0.14],
    [0.22, 0.16, 0.14],
    [0, 0.16, -0.22],
    [0, 0.42, 0],
    [-0.14, 0.4, 0.12],
  ];
  return (
    <group position={position} scale={scale}>
      {spots.slice(0, Math.min(count, spots.length)).map((p, i) => (
        <mesh key={i} position={p} rotation={[0.15 * i, 0.6 * i, 0.1]} castShadow>
          <octahedronGeometry args={[0.17, 0]} />
          <meshStandardMaterial color="#1fe066" emissive="#12b850" emissiveIntensity={0.45} roughness={0.22} />
        </mesh>
      ))}
    </group>
  );
}

/** Held glowing green emerald for right-hand grip. */
export function HeldEmerald({ scale = 1 }: { scale?: number }) {
  return (
    <group position={[0.02, -0.42, 0.14]} rotation={[0.25, 0.4, 0.12]} scale={scale}>
      <mesh castShadow>
        <octahedronGeometry args={[0.16, 0]} />
        <meshStandardMaterial color="#1fe066" emissive="#12b850" emissiveIntensity={0.45} roughness={0.22} />
      </mesh>
    </group>
  );
}

/** Chunky Minecraft Bread Loaf prop (for Bakery Price War). */
export function BreadLoafProp({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}: {
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
}) {
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <Block position={[0, 0.08, 0]} size={[0.56, 0.16, 0.28]} color="#b87634" />
      <Block position={[0, 0.2, 0]} size={[0.48, 0.12, 0.24]} color="#d89748" />
      <Block position={[-0.12, 0.26, 0]} size={[0.08, 0.03, 0.22]} color="#f0c478" />
      <Block position={[0.08, 0.26, 0]} size={[0.08, 0.03, 0.22]} color="#f0c478" />
    </group>
  );
}

/** Dilemma Booth Decision Console: chunky Green Share Button + Red Betray Lever on stone pedestal. */
export function DecisionConsole({
  position = [0, 0, 0],
  rotationY = 0,
  greenPressed = 0,
  redPulled = 0,
  scale = 1,
}: {
  position?: Vec3;
  rotationY?: number;
  greenPressed?: number;
  redPulled?: number;
  scale?: number;
}) {
  const gp = clamp01(greenPressed);
  const rp = clamp01(redPulled);
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Vox position={[0, 0.46, 0]} size={[1.5, 0.92, 0.72]} kind="stoneBrick" />
      <Block position={[0, 0.96, 0]} size={[1.58, 0.08, 0.78]} color="#3a3f47" />
      {/* LEFT: Green SHARE Button */}
      <Block position={[-0.42, 1.02, 0]} size={[0.48, 0.06, 0.44]} color="#24302a" />
      <mesh position={[-0.42, 1.11 - gp * 0.06, 0]} castShadow>
        <boxGeometry args={[0.38, 0.14, 0.34]} />
        <meshStandardMaterial color="#27e065" emissive="#1ac854" emissiveIntensity={0.35 + gp * 0.75} roughness={0.35} />
      </mesh>
      {/* RIGHT: Red BETRAY Lever */}
      <Block position={[0.42, 1.02, 0]} size={[0.48, 0.08, 0.44]} color="#382224" />
      <group position={[0.42, 1.06, 0]} rotation={[-0.55 + rp * 1.18, 0, 0]}>
        <Block position={[0, 0.24, 0]} size={[0.09, 0.48, 0.09]} color="#9e8264" />
        <mesh position={[0, 0.52, 0]} castShadow>
          <boxGeometry args={[0.24, 0.22, 0.24]} />
          <meshStandardMaterial color="#ff3b30" emissive="#e02218" emissiveIntensity={0.35 + rp * 0.95} roughness={0.3} />
        </mesh>
      </group>
    </group>
  );
}

/** Dramatic falling iron-bar prison cage (`drop: 0 = hovering above, 1 = slammed shut on floor`). */
export function IronCage({
  position = [0, 0, 0],
  drop = 1,
  width = 2.2,
  height = 2.6,
}: {
  position?: Vec3;
  drop?: number;
  width?: number;
  height?: number;
}) {
  const yOff = (1 - clamp01(drop)) * 4.4;
  const half = width / 2;
  const bars = [-half, -half * 0.5, 0, half * 0.5, half];
  return (
    <group position={[position[0], position[1] + yOff, position[2]]}>
      <Block position={[0, height, 0]} size={[width + 0.16, 0.16, width + 0.16]} color="#2b3038" />
      <Block position={[0, 0.08, 0]} size={[width + 0.14, 0.12, width + 0.14]} color="#2b3038" />
      {bars.map((x, i) => (
        <group key={`fb_${i}`}>
          <Block position={[x, height / 2, half]} size={[0.075, height, 0.075]} color="#4e5866" />
          <Block position={[x, height / 2, -half]} size={[0.075, height, 0.075]} color="#4e5866" />
        </group>
      ))}
      {[-half * 0.5, 0, half * 0.5].map((z, i) => (
        <group key={`lr_${i}`}>
          <Block position={[-half, height / 2, z]} size={[0.075, height, 0.075]} color="#4e5866" />
          <Block position={[half, height / 2, z]} size={[0.075, height, 0.075]} color="#4e5866" />
        </group>
      ))}
    </group>
  );
}

/** Mayor Sterling's gleaming Gold Minecart stuffed with 100 stolen emeralds. */
export function GoldCart({
  position = [0, 0, 0],
  rotationY = 0,
  emeralds = true,
  scale = 1,
}: {
  position?: Vec3;
  rotationY?: number;
  emeralds?: boolean;
  scale?: number;
}) {
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      {[[-0.45, -0.35], [0.45, -0.35], [-0.45, 0.35], [0.45, 0.35]].map(([x, z], i) => (
        <Block key={i} position={[x, 0.14, z]} size={[0.24, 0.24, 0.1]} color="#2b2e34" />
      ))}
      <Block position={[0, 0.3, 0]} size={[1.38, 0.14, 0.92]} color="#c99316" />
      <Block position={[0, 0.62, 0.42]} size={[1.42, 0.54, 0.1]} color="#f5c638" />
      <Block position={[0, 0.62, -0.42]} size={[1.42, 0.54, 0.1]} color="#f5c638" />
      <Block position={[-0.66, 0.62, 0]} size={[0.1, 0.54, 0.92]} color="#e0aa22" />
      <Block position={[0.66, 0.62, 0]} size={[0.1, 0.54, 0.92]} color="#e0aa22" />
      {emeralds ? (
        <group position={[0, 0.55, 0]}>
          <EmeraldStack count={6} scale={0.9} />
          <CoinPile position={[-0.35, 0, 0.1]} count={10} />
        </group>
      ) : null}
    </group>
  );
}

/** Heavy Iron-and-Oak Minecraft Siege Cannon for the Kingdom Arms-Race standoff. */
export function SiegeCannon({
  position = [0, 0, 0],
  rotationY = 0,
  teamColor = "#2b78e4",
  scale = 1,
}: {
  position?: Vec3;
  rotationY?: number;
  teamColor?: string;
  scale?: number;
}) {
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Block position={[0, 0.42, 0]} size={[1.2, 0.32, 1.75]} color="#6f4725" />
      {[[-0.68, 0.45], [0.68, 0.45], [-0.68, -0.55], [0.68, -0.55]].map(([x, z], i) => (
        <Block key={i} position={[x, 0.36, z]} size={[0.16, 0.68, 0.68]} color="#3b2615" />
      ))}
      <Block position={[0, 0.44, -0.9]} size={[0.9, 0.28, 0.08]} color={teamColor} />
      <group position={[0, 0.88, 0.1]} rotation={[-0.14, 0, 0]}>
        <Block position={[0, 0, 0.35]} size={[0.72, 0.72, 2.35]} color="#252930" />
        <Block position={[0, 0, 1.5]} size={[0.84, 0.84, 0.22]} color="#3a404a" />
        <Block position={[0, 0, 1.62]} size={[0.46, 0.46, 0.06]} color="#0a0c10" />
        <Block position={[0, 0.46, -0.4]} size={[0.46, 0.42, 0.46]} color="#d9382e" />
        <Block position={[0, 0.46, -0.4]} size={[0.48, 0.12, 0.48]} color="#f0e8d8" />
      </group>
    </group>
  );
}

/**
 * Giant Crystal-Clear 2x2 Minecraft Prisoner's Dilemma Payoff Matrix Board!
 * Uses pure browser-safe CanvasTexture (works both in Remotion Chromium & Node rehearse fallback!).
 */
export function PayoffMatrixBoard({
  position = [0, 0, 0],
  rotationY = 0,
  activeCell = -1,
  scale = 1,
}: {
  position?: Vec3;
  rotationY?: number;
  activeCell?: number;
  scale?: number;
}) {
  const tex = useMemo(() => {
    if (typeof document === "undefined") return null;
    const canvas = document.createElement("canvas");
    canvas.width = 512;
    canvas.height = 360;
    const ctx = canvas.getContext("2d");
    if (!ctx) return null;

    ctx.fillStyle = "#161d2b";
    ctx.fillRect(0, 0, 512, 360);
    ctx.strokeStyle = "#ffd84d";
    ctx.lineWidth = 8;
    ctx.strokeRect(4, 4, 504, 352);

    ctx.fillStyle = "#222d42";
    ctx.fillRect(10, 10, 492, 54);
    ctx.fillStyle = "#ffd84d";
    ctx.font = "900 24px monospace";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("PRISONER'S DILEMMA PAYOFF", 256, 38);

    ctx.font = "900 18px monospace";
    ctx.fillStyle = "#4ce87a";
    ctx.fillText("LEO: GREEN", 214, 86);
    ctx.fillStyle = "#ff4e42";
    ctx.fillText("LEO: RED", 406, 86);

    ctx.fillStyle = "#4ce87a";
    ctx.fillText("FELINT", 64, 152);
    ctx.fillText("GREEN", 64, 178);
    ctx.fillStyle = "#ff4e42";
    ctx.fillText("FELINT", 64, 272);
    ctx.fillText("RED", 64, 298);

    const cells = [
      { x: 124, y: 108, bg: "#1a4a2e", border: "#4ce87a", top: "+50 EACH", bot: "BOTH FREE!", topCol: "#7dff9c" },
      { x: 316, y: 108, bg: "#4a1c20", border: "#ff5548", top: "FELINT: 10d", bot: "LEO: +100!", topCol: "#ff8c82" },
      { x: 124, y: 228, bg: "#4a3812", border: "#ffd84d", top: "FELINT: +100", bot: "LEO: 10d CAGE", topCol: "#ffe45e" },
      { x: 316, y: 228, bg: "#4a1818", border: "#ff3b30", top: "5 DAYS EACH", bot: "0 EMERALDS!", topCol: "#ff665c" },
    ];
    cells.forEach((c, idx) => {
      const active = idx === activeCell;
      ctx.fillStyle = active ? "#2d3b54" : c.bg;
      ctx.fillRect(c.x, c.y, 180, 108);
      ctx.strokeStyle = active ? "#ffffff" : c.border;
      ctx.lineWidth = active ? 8 : 3;
      ctx.strokeRect(c.x, c.y, 180, 108);
      ctx.fillStyle = active ? "#ffffff" : c.topCol;
      ctx.font = "900 22px monospace";
      ctx.fillText(c.top, c.x + 90, c.y + 40);
      ctx.fillStyle = "#eef2f8";
      ctx.font = "800 18px monospace";
      ctx.fillText(c.bot, c.x + 90, c.y + 76);
    });

    const t = new THREE.CanvasTexture(canvas);
    t.colorSpace = THREE.SRGBColorSpace;
    t.needsUpdate = true;
    return t;
  }, [activeCell]);

  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Block position={[-1.05, 0.5, 0]} size={[0.22, 1.0, 0.22]} color="#4d5460" />
      <Block position={[1.05, 0.5, 0]} size={[0.22, 1.0, 0.22]} color="#4d5460" />
      <Block position={[0, 1.78, 0]} size={[2.72, 1.98, 0.22]} color="#202634" />
      <mesh position={[0, 1.78, 0.12]}>
        <planeGeometry args={[2.56, 1.82]} />
        <meshBasicMaterial map={tex} color={tex ? "#ffffff" : "#222d42"} toneMapped={false} />
      </mesh>
    </group>
  );
}
