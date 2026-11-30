import React, { useMemo } from "react";
import * as THREE from "three";
import {
  BadgePop,
  OpeningChest,
  ServerNameTag,
  cam,
  ease,
  pop,
  ramp,
  storyScene,
} from "../../../Topics/ServerLore";
import { CitizenLead, EliteLead, StoneBillboard } from "../../../Topics/Explainer";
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
import { MinecraftFire, MinecraftHeartBar } from "../../../Topics/Shared";
import timingData from "./timing.json";

export {
  BadgePop,
  Block,
  Bubble,
  CitizenLead,
  Clouds,
  Dust,
  EliteLead,
  Glow,
  GodRay,
  Hut,
  LampPost,
  MinecraftFire,
  MinecraftHeartBar,
  OpeningChest,
  Pine,
  Puffs,
  ServerNameTag,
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
  town: [0, 0, 0] as Vec3,
  forest: [0, 0, 100] as Vec3,
  bedroom: [0, 0, 200] as Vec3,
  cabin: [0, 0, 300] as Vec3,
  rails: [0, 0, 400] as Vec3,
} as const;

export const FRIENDS: CitizenVariant[] = ["sam", "alex", "maya", "builder", "leo"];
export const fastClock = (t: number, mult = 2.05, offset = 0) => t * mult + offset;

function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/** Expressive axe-chop swing pose (unified bodyPitch, ZERO torso disconnect). */
export function chopSwingPose(t: number): Pose {
  const cyc = (t * 2.2) % 1;
  const hit = Math.sin(cyc * Math.PI);
  return mkPose({
    bodyPitch: 0.16 * hit,
    torso: [0, 0, 0],
    head: [0.08 * hit, 0, 0],
    armR: [-2.1 + 1.85 * hit, 0, -0.1],
    armL: [-0.55 * hit, 0, 0.16],
    legR: [0.18 * hit, 0, 0],
    legL: [-0.16 * hit, 0, 0],
  });
}

/** Realistic seated IRL desk pose — knees bent cleanly forward ABOVE stool, right arm cradled in cast, left hand slides between W key & mouse! */
export function irlDeskPose(handPhase: number): Pose {
  // handPhase 0 = left hand on W key (left side), 1 = left hand reaches across to mouse (right side)
  const reach = clamp01(handPhase);
  return mkPose({
    bodyY: -0.34,
    bodyPitch: 0.12,
    torso: [0, 0, 0],
    head: [0.14, -0.1 + reach * 0.24, 0],
    // Right arm immobilized gently across chest in plaster cast!
    armR: [-0.72, 0.52, 0.35],
    // Left arm actively slides from keyboard (left/center) to mouse (right)
    armL: [-1.18, -0.18 - reach * 0.45, -0.05 + reach * 0.38],
    // Seated thighs straight forward, shins bent cleanly downward (no chair clipping!)
    legR: [-1.42, 0, -0.06],
    kneeR: [1.42, 0, 0],
    legL: [-1.42, 0, 0.06],
    kneeL: [1.42, 0, 0],
  });
}

/** Seated inside minecart waving cheerfully! */
export function minecartRidePose(t: number): Pose {
  const w = Math.sin(t * 7.5) * 0.35;
  return mkPose({
    bodyY: -0.35,
    bodyPitch: -0.04,
    torso: [0, 0, 0],
    head: [-0.06, Math.sin(t * 2.4) * 0.18, 0],
    armR: [-2.4 + w, 0, -0.22],
    armL: [-0.85, 0, 0.18],
    legR: [-1.35, 0, 0],
    kneeR: [1.25, 0, 0],
    legL: [-1.35, 0, 0],
    kneeL: [1.25, 0, 0],
  });
}

export function shockRecoilPose(t: number): Pose {
  const a = Math.sin(clamp01(t * 2.6) * Math.PI * 0.5);
  return mkPose({
    bodyPitch: -0.2 * a,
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

export function sadPose(t: number): Pose {
  return mkPose({
    bodyPitch: 0.2,
    bodyY: -0.05,
    torso: [0, 0, 0],
    head: [0.34, Math.sin(t * 2.2) * 0.05, 0],
    armR: [0.14, 0, -0.08],
    armL: [0.14, 0, 0.08],
  });
}

export function openChestPose(progress: number): Pose {
  const p = clamp01(progress);
  return mkPose({
    bodyPitch: 0.22 * p,
    bodyY: -0.06 * p,
    torso: [0, 0, 0],
    head: [0.14 * p, 0, 0],
    armR: [-1.35 * p, 0, -0.1 * p],
    armL: [-1.35 * p, 0, 0.1 * p],
    legR: [-0.2 * p, 0, 0],
    kneeR: [0.3 * p, 0, 0],
    legL: [-0.2 * p, 0, 0],
    kneeL: [0.3 * p, 0, 0],
  });
}

/** Leo hero actor (warm friendly face — optional heavy white plaster cast on right arm for IRL reveal!). */
export function LeoPlayer(props: {
  position?: Vec3;
  rotationY?: number;
  animation?: React.ComponentProps<typeof CitizenLead>["animation"];
  animDistance?: number;
  pose?: Pose;
  face?: React.ComponentProps<typeof CitizenLead>["face"];
  time?: number;
  showTag?: boolean;
  armCast?: boolean;
  children?: React.ReactNode;
}) {
  return (
    <group position={props.position} rotation={[0, props.rotationY ?? 0, 0]}>
      <CitizenLead
        variant="leo"
        nameTag={props.showTag === false ? undefined : "Leo"}
        animation={props.animation}
        animDistance={props.animDistance}
        pose={props.pose}
        face={props.face ?? "smile"}
        time={props.time}
      >
        {props.armCast ? (
          /* Heavy white plaster medical cast wrapping right forearm + blue shoulder sling! */
          <group position={[0, -0.26, 0.06]}>
            <Block position={[0, 0, 0]} size={[0.31, 0.56, 0.31]} color="#f4f6fa" />
            <Block position={[0, 0.14, 0]} size={[0.32, 0.07, 0.32]} color="#dce2ec" />
            <Block position={[0, -0.12, 0]} size={[0.32, 0.07, 0.32]} color="#dce2ec" />
            <Block position={[0, 0.28, -0.02]} size={[0.14, 0.34, 0.12]} color="#3a7bd5" />
          </group>
        ) : null}
        {props.children}
      </CitizenLead>
    </group>
  );
}

/** Bully-turned-friend Rex. */
export function RexPlayer(props: {
  position?: Vec3;
  rotationY?: number;
  animation?: React.ComponentProps<typeof CitizenLead>["animation"];
  animDistance?: number;
  pose?: Pose;
  face?: React.ComponentProps<typeof CitizenLead>["face"];
  time?: number;
  children?: React.ReactNode;
}) {
  return (
    <CitizenLead
      variant="builder"
      nameTag="Rex"
      position={props.position}
      rotationY={props.rotationY}
      animation={props.animation}
      animDistance={props.animDistance}
      pose={props.pose}
      face={props.face ?? "grin"}
      time={props.time}
    >
      {props.children}
    </CitizenLead>
  );
}

/** Kind Server Owner with golden crown. */
export function ServerOwner(props: {
  position?: Vec3;
  rotationY?: number;
  animation?: React.ComponentProps<typeof EliteLead>["animation"];
  animDistance?: number;
  pose?: Pose;
  face?: React.ComponentProps<typeof EliteLead>["face"];
  time?: number;
  children?: React.ReactNode;
}) {
  return (
    <EliteLead
      variant="tycoon"
      crown
      nameTag="Owner"
      position={props.position}
      rotationY={props.rotationY}
      animation={props.animation}
      animDistance={props.animDistance}
      pose={props.pose}
      face={props.face ?? "smile"}
      time={props.time}
    >
      {props.children}
    </EliteLead>
  );
}

/** Held Iron Axe for chopping straight through oak trunks. */
export function HeldIronAxe({ scale = 1 }: { scale?: number }) {
  return (
    <group position={[0.02, -0.44, 0.16]} rotation={[0.4, 0, 0]} scale={scale}>
      <Block position={[0, 0.28, 0]} size={[0.08, 0.72, 0.08]} color="#6f4725" />
      <Block position={[0, 0.56, 0.16]} size={[0.09, 0.34, 0.26]} color="#ced6e0" />
      <Block position={[0, 0.56, 0.28]} size={[0.07, 0.28, 0.06]} color="#f1f5f9" />
    </group>
  );
}

/** Held Golden Ingot for the 20-player server rally! */
export function HeldGoldIngot({ scale = 1 }: { scale?: number }) {
  return (
    <group position={[0.02, -0.42, 0.15]} rotation={[0.2, 0.3, 0]} scale={scale}>
      <Block position={[0, 0, 0]} size={[0.36, 0.14, 0.2]} color="#f5c638" emissive="#c99316" emissiveIntensity={0.35} />
    </group>
  );
}

/** Glowing Minecraft Lava Trench across the cobblestone path. */
export function LavaTrench({
  position = [0, 0, 0],
  width = 3.8,
  depth = 2.0,
  t = 0,
}: {
  position?: Vec3;
  width?: number;
  depth?: number;
  t?: number;
}) {
  const pulse = 0.75 + Math.sin(t * 7) * 0.22;
  return (
    <group position={position}>
      {/* Dark stone rim */}
      <Block position={[0, 0.03, -depth / 2 - 0.14]} size={[width + 0.4, 0.08, 0.28]} color="#3a3d42" />
      <Block position={[0, 0.03, depth / 2 + 0.14]} size={[width + 0.4, 0.08, 0.28]} color="#3a3d42" />
      {/* Glowing magma pool */}
      <mesh position={[0, 0.02, 0]}>
        <boxGeometry args={[width, 0.06, depth]} />
        <meshStandardMaterial color="#ff5a14" emissive="#ff3d00" emissiveIntensity={pulse} roughness={0.25} />
      </mesh>
      <Block position={[-0.7, 0.06, 0.2]} size={[0.6, 0.03, 0.45]} color="#ffd84d" emissive="#ff9f1a" emissiveIntensity={0.9} />
      <Block position={[0.8, 0.06, -0.25]} size={[0.7, 0.03, 0.4]} color="#ffd84d" emissive="#ff9f1a" emissiveIntensity={0.9} />
      <MinecraftFire position={[-0.9, 0.08, 0]} scale={0.55} t={t} />
      <MinecraftFire position={[0.9, 0.08, 0.1]} scale={0.55} t={t + 0.4} />
    </group>
  );
}

/** Crisp, huge, sunlit/warm-lit 3D Signed Book Page ("ONE ARM IN A CAST. MUST STOP TO TURN. - LEO")! */
export function GiantBookReveal({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}: {
  position?: Vec3;
  rotationY?: number;
  scale?: number;
}) {
  const tex = useMemo(() => {
    if (typeof document === "undefined") return null;
    const canvas = document.createElement("canvas");
    canvas.width = 512;
    canvas.height = 340;
    const ctx = canvas.getContext("2d");
    if (!ctx) return null;

    // Warm sunlit parchment double-page spread
    ctx.fillStyle = "#f7ead0";
    ctx.fillRect(0, 0, 512, 340);
    // Leather spine border
    ctx.strokeStyle = "#6b4226";
    ctx.lineWidth = 16;
    ctx.strokeRect(8, 8, 496, 324);
    // Center crease
    ctx.fillStyle = "#d8c39e";
    ctx.fillRect(253, 16, 6, 308);

    // Left page title
    ctx.fillStyle = "#5c3418";
    ctx.font = "900 26px monospace";
    ctx.textAlign = "center";
    ctx.fillText("LEO'S NOTE", 132, 74);
    ctx.fillStyle = "#b5422a";
    ctx.font = "900 22px monospace";
    ctx.fillText("SIGNED BOOK", 132, 114);
    // Little drawn cast & W icon
    ctx.fillStyle = "#2b3038";
    ctx.fillRect(88, 150, 88, 72);
    ctx.fillStyle = "#4ce87a";
    ctx.font = "900 42px monospace";
    ctx.fillText("W", 132, 200);
    ctx.fillStyle = "#4a3320";
    ctx.font = "800 18px monospace";
    ctx.fillText("1 HAND ONLY", 132, 260);

    // Right page heartfelt note
    ctx.fillStyle = "#1b1e24";
    ctx.font = "900 24px monospace";
    ctx.fillText("ONE ARM IN", 380, 92);
    ctx.fillText("A CAST.", 380, 128);
    ctx.fillStyle = "#b52828";
    ctx.font = "900 24px monospace";
    ctx.fillText("MUST STOP", 380, 186);
    ctx.fillText("TO TURN.", 380, 222);
    ctx.fillStyle = "#3a4556";
    ctx.font = "800 20px monospace";
    ctx.fillText("- SORRY, LEO", 380, 276);

    const t = new THREE.CanvasTexture(canvas);
    t.colorSpace = THREE.SRGBColorSpace;
    t.needsUpdate = true;
    return t;
  }, []);

  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Block position={[0, 0, -0.08]} size={[2.55, 1.75, 0.14]} color="#5c3820" />
      <mesh position={[0, 0, 0.01]}>
        <planeGeometry args={[2.38, 1.58]} />
        <meshBasicMaterial map={tex} color={tex ? "#ffffff" : "#f7ead0"} toneMapped={false} />
      </mesh>
    </group>
  );
}

/** Chunky shiny Iron Minecart for Leo's golden powered-rail glide! */
export function IronMinecart({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
  children,
}: {
  position?: Vec3;
  rotationY?: number;
  scale?: number;
  children?: React.ReactNode;
}) {
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      {[[-0.45, -0.36], [0.45, -0.36], [-0.45, 0.36], [0.45, 0.36]].map(([x, z], i) => (
        <Block key={i} position={[x, 0.12, z]} size={[0.22, 0.22, 0.1]} color="#2b3038" />
      ))}
      <Block position={[0, 0.24, 0]} size={[1.28, 0.12, 0.94]} color="#7e8896" />
      <Block position={[0, 0.56, 0.42]} size={[1.32, 0.56, 0.1]} color="#a7b2c2" />
      <Block position={[0, 0.56, -0.42]} size={[1.32, 0.56, 0.1]} color="#a7b2c2" />
      <Block position={[-0.6, 0.56, 0]} size={[0.1, 0.56, 0.94]} color="#909bab" />
      <Block position={[0.6, 0.56, 0]} size={[0.1, 0.56, 0.94]} color="#909bab" />
      {children ? <group position={[0, 0.28, 0]}>{children}</group> : null}
    </group>
  );
}

/** Glowing enchanted Diamond Chestplate + Helmet gift display! */
export function DiamondArmorGift({ position = [0, 0, 0], spin = 0, scale = 1 }: { position?: Vec3; spin?: number; scale?: number }) {
  return (
    <group position={position} rotation={[0, spin, 0]} scale={scale}>
      {/* Helmet */}
      <Block position={[0, 0.88, 0]} size={[0.42, 0.38, 0.42]} color="#42e3f5" emissive="#18b6cc" emissiveIntensity={0.45} />
      {/* Chestplate */}
      <Block position={[0, 0.38, 0]} size={[0.56, 0.54, 0.3]} color="#2dd4e8" emissive="#149eb3" emissiveIntensity={0.4} />
      <Block position={[-0.36, 0.48, 0]} size={[0.18, 0.32, 0.28]} color="#42e3f5" />
      <Block position={[0.36, 0.48, 0]} size={[0.18, 0.32, 0.28]} color="#42e3f5" />
    </group>
  );
}

/** Cozy IRL Computer Desk with glowing Minecraft Monitor, Keyboard (green W key), and Mouse (ZERO clipping!). */
export function IrlGamingDesk({
  position = [0, 0, 0],
  wGlow = 1,
  mouseGlow = 0,
}: {
  position?: Vec3;
  wGlow?: number;
  mouseGlow?: number;
}) {
  return (
    <group position={position}>
      {/* Oak desktop */}
      <Block position={[0, 0.82, 0]} size={[2.6, 0.1, 1.1]} color="#b88450" />
      {/* Desk legs */}
      <Block position={[-1.15, 0.4, -0.42]} size={[0.14, 0.8, 0.14]} color="#855a32" />
      <Block position={[1.15, 0.4, -0.42]} size={[0.14, 0.8, 0.14]} color="#855a32" />
      <Block position={[-1.15, 0.4, 0.42]} size={[0.14, 0.8, 0.14]} color="#855a32" />
      <Block position={[1.15, 0.4, 0.42]} size={[0.14, 0.8, 0.14]} color="#855a32" />

      {/* Glowing Gaming Monitor */}
      <Block position={[0, 1.0, -0.32]} size={[0.16, 0.28, 0.14]} color="#252932" />
      <Block position={[0, 1.46, -0.34]} size={[1.55, 0.92, 0.1]} color="#1d222b" />
      {/* Bright Minecraft sky + grass screen glow */}
      <Block position={[0, 1.56, -0.28]} size={[1.4, 0.48, 0.03]} color="#6dc4ff" emissive="#45a8f5" emissiveIntensity={0.75} />
      <Block position={[0, 1.22, -0.28]} size={[1.4, 0.26, 0.03]} color="#5ea343" emissive="#3c8227" emissiveIntensity={0.55} />

      {/* Mechanical Keyboard with glowing GREEN W KEY! */}
      <Block position={[-0.24, 0.9, 0.14]} size={[0.92, 0.07, 0.36]} color="#262b35" />
      <Block position={[-0.44, 0.96, 0.08]} size={[0.14, 0.06, 0.12]} color="#2ee86c" emissive="#1dd65b" emissiveIntensity={0.35 + wGlow * 0.95} />
      <Block position={[-0.1, 0.94, 0.14]} size={[0.52, 0.04, 0.22]} color="#404856" />

      {/* Gaming Mouse on Dark Mousepad */}
      <Block position={[0.68, 0.88, 0.16]} size={[0.52, 0.03, 0.44]} color="#1f2530" />
      <Block position={[0.68, 0.94, 0.16]} size={[0.2, 0.1, 0.3]} color={mouseGlow > 0.3 ? "#ffd84d" : "#dce4f0"} emissive="#ffd84d" emissiveIntensity={mouseGlow * 0.85} />
    </group>
  );
}
