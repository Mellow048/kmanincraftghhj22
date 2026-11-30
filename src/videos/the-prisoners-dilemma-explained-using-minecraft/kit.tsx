import React from "react";
import {
  Balance,
  BannerFlag,
  BarChart,
  CitizenLead,
  CoinPile,
  EliteLead,
  Felint,
  Official,
  ShopStall,
  StoneBillboard,
  cam,
  ease,
  pop,
  ramp,
  storyScene,
} from "../../../Topics/Explainer";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  LightPool,
  Sign,
  SolidBox,
  Torch,
  Vox,
  Water,
  Zone,
  getPose,
  kneelPose,
  moveBetween,
} from "../../engine";
import type { Pose, Timing, Vec3 } from "../../engine";
import { OpeningChest } from "../../../Topics/ServerLore";
import { Puffs } from "../../../Topics/Shared";
import timingData from "./timing.json";

export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));

export {
  Balance,
  BannerFlag,
  BarChart,
  Block,
  CitizenLead,
  Clouds,
  CoinPile,
  Dust,
  EliteLead,
  Felint,
  Glow,
  GodRay,
  LightPool,
  Official,
  OpeningChest,
  Puffs,
  ShopStall,
  Sign,
  SolidBox,
  StoneBillboard,
  Torch,
  Vox,
  Water,
  Zone,
  cam,
  ease,
  kneelPose,
  moveBetween,
  pop,
  ramp,
  storyScene,
};
export type { Pose, Timing, Vec3 };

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
  plaza: [0, 0, 0] as Vec3,
  bridge: [0, 0, 100] as Vec3,
  market: [0, 0, 200] as Vec3,
  river: [0, 0, 300] as Vec3,
};

export function fastClock(t: number, mult = 2.0, phase = 0): number {
  return t * mult + phase;
}

function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/**
 * Distinct Explainer-channel partner "Leo":
 * Uses `CitizenLead variant="sam"` (cool teal jacket, jet-black hair, NO glasses)
 * so Felint (warm terracotta + glasses) and Leo (cool teal) are 100% visually distinct in every shot!
 */
export const PartnerLeo: React.FC<Omit<React.ComponentProps<typeof CitizenLead>, "variant" | "nameTag">> = (props) => (
  <CitizenLead variant="sam" nameTag="Leo" {...props} />
);

/** Dramatic button/lever slam pose (unified bodyPitch, torso bolted [0,0,0]!). */
export function slamButtonPose(progress: number): Pose {
  const p = clamp01(progress);
  if (p < 0.4) {
    const u = ease(p / 0.4);
    return mkPose({
      bodyPitch: -0.1 * u,
      torso: [0, 0, 0],
      head: [-0.08 * u, 0, 0],
      armR: [-2.4 * u, 0, -0.06],
      armL: [-0.45 * u, 0, 0.14],
      bodyY: 0.04 * u,
    });
  }
  const u = ease((p - 0.4) / 0.6);
  return mkPose({
    bodyPitch: -0.1 + 0.34 * u,
    torso: [0, 0, 0],
    head: [-0.08 + 0.24 * u, 0, 0],
    armR: [-2.4 + 1.45 * u, 0, -0.06],
    armL: [-0.45 - 0.2 * u, 0, 0.14],
    bodyY: 0.04 - 0.1 * u,
  });
}

/** Hands-on-head shocked/trapped reaction pose (unified bodyPitch). */
export function trappedPose(t: number): Pose {
  const sway = Math.sin(t * 6.5) * 0.14;
  return mkPose({
    bodyPitch: 0.08,
    torso: [0, 0, 0],
    head: [0.1, sway, 0],
    armR: [-2.35, 0.28, -0.32],
    armL: [-2.35, -0.28, 0.32],
  });
}

/** Crisp 3D Glowing Emerald Crystal Cluster. */
export const EmeraldStack: React.FC<{ position?: Vec3; scale?: number; spin?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
  spin = 0,
}) => (
  <group position={position} scale={scale} rotation={[0, spin, 0]}>
    {[
      [0, 0.14, 0, 0],
      [-0.22, 0.12, 0.14, 0.4],
      [0.22, 0.12, 0.12, -0.35],
      [0, 0.34, 0.04, 0.2],
    ].map(([x, y, z, r], i) => (
      <group key={i} position={[x, y, z]} rotation={[0, r, 0]}>
        <Block position={[0, 0, 0]} size={[0.19, 0.27, 0.11]} color="#1fd168" emissive="#129947" emissiveIntensity={0.55} />
        <Block position={[0, 0.02, 0.062]} size={[0.1, 0.16, 0.02]} color="#9bffc2" emissive="#4ff08f" emissiveIntensity={0.65} castShadow={false} />
      </group>
    ))}
  </group>
);

/** Heavy Iron Prison Cage slamming down around a player (open sightlines so face reads clearly!). */
export const IronCage: React.FC<{ position: Vec3; drop?: number; scale?: number }> = ({
  position,
  drop = 1,
  scale = 1,
}) => {
  const yOff = (1 - clamp01(drop)) * 5.2;
  const barX = [-0.92, -0.46, 0.46, 0.92];
  return (
    <group position={[position[0], position[1] + yOff, position[2]]} scale={scale}>
      <Block position={[0, 2.58, 0]} size={[2.06, 0.18, 2.06]} color="#2c3340" />
      <Block position={[0, 0.08, -0.92]} size={[2.0, 0.14, 0.14]} color="#2c3340" />
      <Block position={[0, 0.08, 0.92]} size={[2.0, 0.14, 0.14]} color="#2c3340" />
      {barX.map((bx, i) => (
        <React.Fragment key={i}>
          <Block position={[bx, 1.32, 0.92]} size={[0.09, 2.48, 0.09]} color="#4e5869" />
          <Block position={[bx, 1.32, -0.92]} size={[0.09, 2.48, 0.09]} color="#4e5869" />
        </React.Fragment>
      ))}
      {[-0.46, 0.46].map((bz, i) => (
        <React.Fragment key={i}>
          <Block position={[-0.92, 1.32, bz]} size={[0.09, 2.48, 0.09]} color="#4e5869" />
          <Block position={[0.92, 1.32, bz]} size={[0.09, 2.48, 0.09]} color="#4e5869" />
        </React.Fragment>
      ))}
      <Block position={[0, 2.74, 0]} size={[1.4, 0.12, 0.14]} color="#f0b429" />
    </group>
  );
};

/** Interactive Booth Desk holding one glowing GREEN Cooperate Button and one RED Betray Lever. */
export const ChoiceDesk: React.FC<{
  position: Vec3;
  greenPressed?: boolean;
  redPulled?: boolean;
  rotationY?: number;
}> = ({ position, greenPressed = false, redPulled = false, rotationY = 0 }) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Block position={[0, 0.44, 0]} size={[1.54, 0.88, 0.68]} color="#2a3142" />
    <Block position={[0, 0.91, 0]} size={[1.64, 0.09, 0.78]} color="#ece6d8" />
    {/* Left: Glowing GREEN Button */}
    <group position={[-0.42, 0.96, 0.04]}>
      <Block position={[0, 0.025, 0]} size={[0.42, 0.05, 0.42]} color="#273242" />
      <Block
        position={[0, greenPressed ? 0.055 : 0.12, 0]}
        size={[0.3, greenPressed ? 0.05 : 0.16, 0.3]}
        color="#2ee86c"
        emissive="#18b54c"
        emissiveIntensity={greenPressed ? 1.5 : 0.6}
      />
    </group>
    {/* Right: Glowing RED Lever */}
    <group position={[0.42, 0.96, 0.04]}>
      <Block position={[0, 0.025, 0]} size={[0.42, 0.05, 0.42]} color="#273242" />
      <group position={[0, 0.06, 0]} rotation={[redPulled ? 0.85 : -0.45, 0, 0]}>
        <Block position={[0, 0.19, 0]} size={[0.075, 0.38, 0.075]} color="#d8c3a5" />
        <Block
          position={[0, 0.39, 0]}
          size={[0.2, 0.16, 0.2]}
          color="#ff3b30"
          emissive="#d41c12"
          emissiveIntensity={redPulled ? 1.5 : 0.65}
        />
      </group>
    </group>
  </group>
);

/** Clear 3D 4-Quadrant Prisoner's Dilemma Payoff Matrix Board (ZERO clipping, elevated clean!). */
export const PayoffMatrixBoard: React.FC<{
  position: Vec3;
  highlight?: "none" | "bothGreen" | "felintSteals" | "leoSteals" | "bothRed";
  scale?: number;
}> = ({ position, highlight = "none", scale = 1 }) => {
  const cellBg = (key: string) =>
    highlight === key ? "#ffe45e" : key === "bothGreen" ? "#1d5c37" : key === "bothRed" ? "#6b1f1c" : "#22304a";
  const cellText = (key: string) => (highlight === key ? "#12161f" : "#ffffff");
  return (
    <group position={position} scale={scale}>
      <Block position={[-1.4, 0.72, 0]} size={[0.16, 1.44, 0.16]} color="#2c3342" />
      <Block position={[1.4, 0.72, 0]} size={[0.16, 1.44, 0.16]} color="#2c3342" />
      <Block position={[0, 2.38, -0.06]} size={[3.68, 2.32, 0.16]} color="#161d2b" />
      <Block position={[0, 3.6, -0.06]} size={[3.82, 0.16, 0.22]} color="#f0c43a" />
      <StoneBillboard position={[0, 3.24, 0.04]} text="PRISONER'S DILEMMA PAYOFF" width={3.4} height={0.44} bgColor="#111724" textColor="#ffd84d" />
      <StoneBillboard position={[-0.86, 2.56, 0.04]} text={"BOTH GREEN\n+50 EACH FREE!"} width={1.64} height={0.78} bgColor={cellBg("bothGreen")} textColor={cellText("bothGreen")} />
      <StoneBillboard position={[0.86, 2.56, 0.04]} text={"FELINT RED\n+100 / LEO 10D"} width={1.64} height={0.78} bgColor={cellBg("felintSteals")} textColor={cellText("felintSteals")} />
      <StoneBillboard position={[-0.86, 1.7, 0.04]} text={"LEO RED\nFELINT 10 DAYS"} width={1.64} height={0.78} bgColor={cellBg("leoSteals")} textColor={cellText("leoSteals")} />
      <StoneBillboard position={[0.86, 1.7, 0.04]} text={"BOTH RED\n5 DAYS EACH"} width={1.64} height={0.78} bgColor={cellBg("bothRed")} textColor={cellText("bothRed")} />
    </group>
  );
};

/** Mayor Sterling's Gold Loot Cart. */
export const GoldLootCart: React.FC<{ position: Vec3; filled?: number; rotationY?: number }> = ({
  position,
  filled = 1,
  rotationY = 0,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Block position={[0, 0.48, 0]} size={[1.4, 0.72, 1.0]} color="#e6b022" metalness={0.35} roughness={0.3} />
    <Block position={[0, 0.88, 0]} size={[1.48, 0.1, 1.08]} color="#ffd84d" />
    {[-0.5, 0.5].map((wx, i) =>
      [-0.45, 0.45].map((wz, j) => (
        <Block key={`${i}-${j}`} position={[wx, 0.16, wz]} size={[0.26, 0.26, 0.12]} color="#2c2620" />
      )),
    )}
    {filled > 0.1 ? <EmeraldStack position={[0, 0.9, 0]} scale={0.75 + filled * 0.55} /> : null}
  </group>
);

/** Heavy Obsidian & Iron Minecraft Cannon for the Arms-Race beat (`6.cannons`). */
export const CannonProp: React.FC<{ position: Vec3; rotationY?: number; scale?: number }> = ({
  position,
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.25, 0]} size={[1.35, 0.5, 1.7]} color="#523721" />
    <Block position={[0, 0.8, 0.28]} size={[0.64, 0.64, 2.05]} color="#1f232e" />
    <Block position={[0, 0.8, 1.32]} size={[0.74, 0.74, 0.14]} color="#f0b429" />
    <Block position={[0, 0.8, 1.36]} size={[0.42, 0.42, 0.08]} color="#080a0f" />
  </group>
);

/** Shared Frame-0 & Frame-End Loop Stage so YouTube Shorts loops seamlessly! */
export const LOOP_CAM = cam.push({
  on: on(PLACE.plaza, 0, 1.2, 2.05),
  dist: 8.4,
  to: 7.4,
  yaw: 10,
  pitch: 9,
  fov: 50,
  ease: "outExpo",
});

export function loopStage(t: number) {
  const wf = moveBetween(on(PLACE.plaza, -1.08, 0, 1.95), on(PLACE.plaza, -1.08, 0, 2.35), t, 0, 0.9);
  const wl = moveBetween(on(PLACE.plaza, 1.08, 0, 1.95), on(PLACE.plaza, 1.08, 0, 2.35), t, 0, 0.9);
  return (
    <>
      <group key="felint-loop" position={wf.position}>
        <Felint rotationY={0.28} animation={wf.moving ? "walk" : "point"} animDistance={wf.animDistance} face="wow" time={fastClock(t, 2.1)} />
      </group>
      <group key="leo-loop" position={wl.position}>
        <PartnerLeo rotationY={-0.28} animation={wl.moving ? "walk" : "lookAround"} animDistance={wl.animDistance} face="uneasy" time={fastClock(t, 2.1, 0.5)} />
      </group>
      <group key="chest-loop" position={on(PLACE.plaza, 0, 0, 1.95)}>
        <OpeningChest open={0.85} />
        <EmeraldStack position={[0, 0.78 + Math.sin(t * 5) * 0.06, 0]} scale={1.1} spin={t * 2.1} />
      </group>
      <ChoiceDesk position={on(PLACE.plaza, -1.62, 0, 1.15)} rotationY={0.14} />
      <ChoiceDesk position={on(PLACE.plaza, 1.62, 0, 1.15)} rotationY={-0.14} />
    </>
  );
}
