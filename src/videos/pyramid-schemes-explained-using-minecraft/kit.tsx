import type React from "react";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  LightPool,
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
import type { ShotSubject, Timing, Vec3 } from "../../engine";
import {
  Arrow,
  Bread,
  Chest,
  CoinPile,
  CompareChestPair,
  EliteLead,
  EmeraldFountain,
  Felint,
  FloatingNumber,
  IngotStack,
  Official,
  Pickaxe,
  PriceBillboard,
  ShopStall,
  ease,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/Explainer";
import { Hut, LampPost, Poppy, Puffs } from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  Arrow,
  Block,
  Bread,
  Chest,
  Clouds,
  CoinPile,
  CompareChestPair,
  Dust,
  EliteLead,
  EmeraldFountain,
  Felint,
  FloatingNumber,
  Glow,
  GodRay,
  Hut,
  IngotStack,
  LampPost,
  LightPool,
  Official,
  Pickaxe,
  Poppy,
  PriceBillboard,
  Puffs,
  ShopStall,
  SolidBox,
  Torch,
  Tree,
  Vox,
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

/** 4 physically separated Explainer zones — FLUSH y=0.0 floors! */
export const PLACE = {
  plaza: [0, 0, 0] as Vec3,
  overhead: [0, 0, 64] as Vec3,
  vault: [0, 0, 128] as Vec3,
  checklist: [0, 0, 192] as Vec3,
};

export const on = (base: Vec3, x: number, y: number, z: number): Vec3 => [
  base[0] + x,
  base[1] + y,
  base[2] + z,
];

export const subActor = (key: string, withBody = true): ShotSubject => ({
  key,
  center: [0, 0.92, 0],
  size: [0.7, 1.82, 0.62],
  ...(withBody ? { body: [0.34, 1.82] as [number, number] } : {}),
});

export const subProp = (key: string, center: Vec3, size: Vec3): ShotSubject => ({
  key,
  center,
  size,
});

// ----------------------------------------------------------------------------- bespoke Explainer props

/** Glowing green Minecraft Emerald crystal */
export const EmeraldGem: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.24, 0.36, 0.16]} color="#2ce86b" emissive="#18b54c" emissiveIntensity={0.45} />
    <Block position={[0, 0, 0]} size={[0.16, 0.44, 0.12]} color="#5ef78d" emissive="#22cc58" emissiveIntensity={0.35} />
  </group>
);

/** Crisp Minecraft Diamond Sword (for contrasting REAL products vs ZERO products!) */
export const DiamondSwordProp: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, -0.22, 0]} size={[0.1, 0.1, 0.08]} color="#4d321c" />
    <Block position={[0, -0.1, 0]} size={[0.07, 0.2, 0.07]} color="#6b4423" />
    <Block position={[0, 0.03, 0]} size={[0.32, 0.08, 0.08]} color="#2699a8" />
    <Block position={[0, 0.36, 0]} size={[0.12, 0.62, 0.06]} color="#4be6f5" emissive="#22b5c9" emissiveIntensity={0.32} />
  </group>
);

/** Rotating blocky Minecraft Planet Earth globe (for Level 14 = 6,000,000,000 humans!) */
export const VoxelEarth: React.FC<{ position?: Vec3; time?: number; scale?: number }> = ({
  position = [0, 0, 0],
  time = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0.22, time * 0.9, 0.1]} scale={scale}>
    <Block position={[0, 0, 0]} size={[1.55, 1.55, 1.55]} color="#2478d4" emissive="#154d96" emissiveIntensity={0.22} />
    <Block position={[0.35, 0.25, 0.79]} size={[0.62, 0.56, 0.06]} color="#4cb848" />
    <Block position={[-0.36, -0.22, 0.79]} size={[0.54, 0.66, 0.06]} color="#54c44f" />
    <Block position={[0.79, 0.15, -0.1]} size={[0.06, 0.75, 0.68]} color="#4cb848" />
    <Block position={[-0.79, 0.2, 0.15]} size={[0.06, 0.62, 0.72]} color="#54c44f" />
    <Block position={[0, 0.79, 0]} size={[0.92, 0.06, 0.92]} color="#eef7ff" />
    <Block position={[0, -0.79, 0]} size={[0.84, 0.06, 0.84]} color="#eef7ff" />
  </group>
);

/**
 * Literal 3D Stepped Minecraft Gold Pyramid!
 * Vertical-9:16-friendly footprint (`2.7m` base, `2.0m` summit) with progressive `tiers` (1..4) AND `collapse` (0..1)!
 */
export const GoldPyramid: React.FC<{
  position?: Vec3;
  tiers?: number;
  collapse?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], tiers = 4, collapse = 0, scale = 1 }) => {
  const c = Math.max(0, Math.min(1, collapse));
  const drop = c * c;
  const levels = [
    { idx: 4, w: 2.7, y: 0.25, h: 0.5, col: "#d99e26", em: "#754e0a" },
    { idx: 3, w: 2.1, y: 0.75, h: 0.5, col: "#e6b02e", em: "#875d0c" },
    { idx: 2, w: 1.5, y: 1.25, h: 0.5, col: "#f2c438", em: "#996c0e" },
    { idx: 1, w: 0.92, y: 1.75, h: 0.5, col: "#ffd94a", em: "#b88712" },
  ];
  return (
    <group position={position} scale={scale}>
      {levels.map((lv, i) => {
        if (lv.idx > tiers) return null;
        const collapsedY = 0.16 + i * 0.04;
        const curY = lv.y * (1 - drop) + collapsedY * drop;
        const tiltZ = drop * ((i % 2 === 0 ? 1 : -1) * 0.16);
        const shiftX = drop * ((i % 2 === 0 ? -1 : 1) * 0.32);
        return (
          <group key={`tier_${lv.idx}`} position={[shiftX, curY, 0]} rotation={[drop * 0.1, 0, tiltZ]}>
            <Block
              position={[0, 0, 0]}
              size={[lv.w, lv.h * (1 - drop * 0.45), lv.w]}
              color={c > 0.4 ? "#a87e22" : lv.col}
              emissive={lv.em}
              emissiveIntensity={c > 0.4 ? 0.08 : 0.25}
            />
            {/* Glowing emerald accent strip on front face */}
            <Block
              position={[0, 0, lv.w / 2 + 0.02]}
              size={[lv.w * 0.72, 0.1, 0.04]}
              color={c > 0.5 ? "#d93b32" : "#32e86d"}
              emissive={c > 0.5 ? "#9e2019" : "#1bb54d"}
              emissiveIntensity={0.45}
            />
          </group>
        );
      })}
    </group>
  );
};

/** Exact shared camera & climax stage used by BOTH `1.hook` (Frame 0) AND `4.loop` (final shot) for seamless 100% loop! */
export const LOOP_CAM = cam.sweep({
  on: on(PLACE.plaza, 0, 1.55, -0.8),
  dist: 8.4,
  distTo: 7.8,
  fromYaw: -10,
  toYaw: 10,
  pitch: 12,
  fov: 56,
});

export const LOOP_SUBJECTS: ShotSubject[] = [
  subProp("gold-pyramid", [0, 1.0, 0], [2.7, 2.0, 2.7]),
  subActor("sterling", false),
  subActor("felint"),
];

export const loopClimaxStage = (t: number): React.ReactNode => {
  const pulse = Math.sin(t * 5.0) * 0.1;
  const wf = moveBetween(on(PLACE.plaza, -0.65, 0, 1.65), on(PLACE.plaza, 0.15, 0, 1.0), t, 0, 1.55);
  return (
    <>
      <group key="gold-pyramid" position={on(PLACE.plaza, 0, 0, -2.0)}>
        <GoldPyramid tiers={4} collapse={0} />
      </group>
      {/* Sterling grinning at the golden apex showered by emeralds */}
      <group key="sterling" position={on(PLACE.plaza, 0, 2.0, -2.0)} rotation={[0, Math.sin(t * 2.2) * 0.18, 0]}>
        <EliteLead variant="tycoon" crown nameTag="Sterling" animation="jump" face="grin" time={t} />
      </group>
      <EmeraldFountain position={on(PLACE.plaza, 0, 2.7, -2.0)} t={t} count={18} spread={1.8} height={2.0} />
      {/* Felint striding forward handing glowing emeralds UPWARD */}
      <group key="felint" position={wf.position} rotation={[0, wf.rotationY, 0]}>
        <Felint animation={wf.moving ? "walk" : "reachUp"} animDistance={wf.animDistance} face="wow" time={t} />
        <EmeraldGem position={[0.38, 1.35 + pulse, 0.35]} rotationY={t * 3} />
      </group>
      <group position={on(PLACE.plaza, 1.0, 0, 1.1)} rotation={[0, -0.45, 0]}>
        <Official animation="reachUp" face="uneasy" time={t} />
        <EmeraldGem position={[-0.38, 1.35 - pulse, 0.35]} rotationY={-t * 3} />
      </group>
    </>
  );
};
