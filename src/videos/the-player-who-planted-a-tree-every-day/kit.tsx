import type React from "react";
import type { ShotSubject, Timing, Vec3 } from "../../engine";
import { Block, Vox, Zone, moveBetween } from "../../engine";
import {
  Clock3AM,
  Clouds,
  DeskSetup,
  Dust,
  EmberDrift,
  FloatingHeart,
  Glow,
  GodRay,
  LightPool,
  OpenBookPage,
  OpeningChest,
  ServerChatBox,
  ServerCrowd,
  ServerPlayer,
  Sign,
  SubscribeSign,
  Tree,
  Water,
  WritableBook,
  cam,
  clamp01,
  ease,
  pop,
  ramp,
  storyScene,
  wordClock,
} from "../../../Topics/ServerLore";
import rawTiming from "./timing.json";

export {
  Block,
  Clock3AM,
  Clouds,
  DeskSetup,
  Dust,
  EmberDrift,
  FloatingHeart,
  Glow,
  GodRay,
  LightPool,
  OpenBookPage,
  OpeningChest,
  ServerChatBox,
  ServerCrowd,
  ServerPlayer,
  Sign,
  SubscribeSign,
  Tree,
  Vox,
  Water,
  WritableBook,
  Zone,
  cam,
  clamp01,
  ease,
  moveBetween,
  pop,
  ramp,
  storyScene,
};
export type { ShotSubject, Vec3 };

export const timing = rawTiming as unknown as Timing;
export const wordAt = wordClock(timing);
export const on = (base: Vec3, x = 0, y = 0, z = 0): Vec3 => [base[0] + x, base[1] + y, base[2] + z];

/** Three open, physically separated sets. The server has no central beacon or dense hub geometry. */
export const PLACE = {
  spawn: [0, 0, 0] as Vec3,
  memory: [0, 0, 80] as Vec3,
  irl: [0, 0, 160] as Vec3,
};

export const actor = (key: string): ShotSubject => ({
  key,
  center: [0, 0.89, 0],
  size: [0.76, 1.78, 0.62],
  body: [0.30, 1.68],
});
export const seatedActor = (key = "narrator"): ShotSubject => ({
  key,
  center: [0, 1.38, 0],
  size: [0.72, 1.04, 0.62],
});
export const SAPLING: ShotSubject = { key: "sapling", center: [0, 0.44, 0], size: [0.74, 0.88, 0.74] };
export const BOOK: ShotSubject = { key: "book", center: [0, 0, 0], size: [1.76, 2.08, 0.14] };
export const CHEST: ShotSubject = { key: "chest", center: [0, 0.52, -0.12], size: [1.02, 1.18, 1.30] };
export const SAPLING_GRID: ShotSubject = { key: "saplings", center: [0, 0.44, 0], size: [4.15, 0.88, 4.15] };
export const TREE: ShotSubject = { key: "tree", center: [0, 2.65, 0], size: [3.55, 6.10, 3.55] };
export const signSubject = (width = 2.6, height = 1.4, key = "sign"): ShotSubject => ({
  key,
  center: [0, 0, 0],
  size: [width + 0.10, height + 0.10, 0.18],
});

type PlayerProps = React.ComponentProps<typeof ServerPlayer> & { subjectKey?: string };
export const Player: React.FC<PlayerProps> = ({ subjectKey, ...props }) => <ServerPlayer key={subjectKey} {...props} />;
export const Finn: React.FC<PlayerProps> = (props) => (
  <Player role="hero" nameTag="Finn" shirtColor="#527a45" {...props} />
);

/** A real little oak sapling in a flush dirt planting square, with a planting/growth transform on its keyed root. */
export const Sapling: React.FC<{
  position: Vec3;
  growth?: number;
  lean?: number;
  subjectKey?: string;
  leaf?: string;
}> = ({ position, growth = 1, lean = 0, subjectKey, leaf = "#4d923d" }) => {
  const s = 0.45 + 0.55 * clamp01(growth);
  return (
    <group key={subjectKey} position={position} rotation={[0, 0, lean]} scale={s}>
      <Vox kind="dirt" position={[0, 0.018, 0]} size={[0.58, 0.036, 0.58]} />
      <Block position={[0, 0.31, 0]} size={[0.12, 0.58, 0.12]} color="#76502c" />
      <Block position={[0, 0.66, 0]} size={[0.66, 0.34, 0.62]} color={leaf} />
      <Block position={[-0.19, 0.49, 0.04]} size={[0.38, 0.25, 0.42]} color="#397c35" />
      <Block position={[0.18, 0.83, -0.04]} size={[0.34, 0.24, 0.36]} color="#65a84c" />
    </group>
  );
};

/** Twenty-five visible saplings stand in for the two hundred named by the counter and chat. */
export const SaplingGrid: React.FC<{ position: Vec3; growth?: number; subjectKey?: string }> = ({
  position,
  growth = 1,
  subjectKey,
}) => (
  <group key={subjectKey} position={position}>
    {Array.from({ length: 25 }, (_, i) => {
      const x = (i % 5) - 2;
      const z = Math.floor(i / 5) - 2;
      return <Sapling key={i} position={[x * 0.80, 0, z * 0.80]} growth={clamp01(growth + ((i % 4) - 1.5) * 0.035)} />;
    })}
  </group>
);

/** Mature grove dressing kept behind the open acting lane. */
export const ForestBackdrop: React.FC<{ position: Vec3; growth?: number }> = ({ position, growth = 1 }) => {
  const trees: Array<[number, number, number]> = [
    [-4.0, -3.5, 4.2], [-1.7, -4.8, 4.8], [1.3, -5.0, 4.5], [4.1, -3.8, 4.9],
    [-4.5, -0.8, 4.0], [4.6, -0.5, 4.3], [-3.4, -7.4, 5.0], [3.2, -7.8, 4.7],
  ];
  return (
    <group position={position}>
      {trees.map(([x, z, h], i) => (
        <group key={i} position={[x, 0, z]} scale={0.35 + 0.65 * clamp01(growth)}>
          <Tree position={[0, 0, 0]} height={h} leaf={i % 2 ? "#4b963d" : "#3f8738"} spread={0.82} />
        </group>
      ))}
      <Vox kind="grass" position={[0, 0.012, -3.8]} size={[11.5, 0.024, 9.5]} />
    </group>
  );
};

export const BurntTree: React.FC<{ position: Vec3; subjectKey?: string; sway?: number }> = ({ position, subjectKey, sway = 0 }) => (
  <group key={subjectKey} position={position} rotation={[0, 0, sway]}>
    <Vox kind="log" tint="#352a24" position={[0, 1.35, 0]} size={[0.48, 2.7, 0.48]} />
    <Block position={[0.42, 2.05, 0]} rotation={[0, 0, -0.65]} size={[0.18, 1.15, 0.18]} color="#30251f" />
    <Block position={[-0.34, 1.48, 0.03]} rotation={[0, 0, 0.72]} size={[0.16, 0.88, 0.16]} color="#2a211d" />
    <Block position={[0, 2.74, 0]} size={[0.56, 0.12, 0.54]} color="#201c1a" />
  </group>
);

/** Animated voxel flames; the keyed group bounds enclose every tongue of fire. */
export const FireCluster: React.FC<{ position: Vec3; t: number; subjectKey?: string }> = ({ position, t, subjectKey }) => (
  <group key={subjectKey} position={position}>
    {[-0.85, 0, 0.85].map((x, i) => {
      const h = 1.25 + 0.35 * Math.sin(t * 8 + i * 1.8);
      return (
        <group key={i} position={[x, 0, 0]}>
          <Block position={[0, h / 2, 0]} size={[0.58, h, 0.48]} color="#e85a24" emissive="#ff4d16" emissiveIntensity={1.1} />
          <Block position={[0, h * 0.62, 0.05]} size={[0.28, h * 0.65, 0.30]} color="#ffc94f" emissive="#ffae32" emissiveIntensity={1.3} />
        </group>
      );
    })}
    <Glow position={[0, 1.0, 0]} size={3.0} color="#ff6b2c" opacity={0.34} />
  </group>
);

export const LeafPile: React.FC<{ position: Vec3; subjectKey?: string }> = ({ position, subjectKey }) => (
  <group key={subjectKey} position={position}>
    {[[-0.32, 0, -0.18], [0.12, 0.03, 0.12], [0.38, 0, -0.08], [-0.08, 0.07, -0.02], [0.22, 0.09, 0.26]].map((p, i) => (
      <Block key={i} position={p as Vec3} rotation={[0, i * 0.7, 0]} size={[0.28, 0.07, 0.24]} color={i % 2 ? "#4a8739" : "#67a84b"} />
    ))}
  </group>
);

export const Broom: React.FC = () => (
  <group position={[0.08, -0.45, 0.16]} rotation={[0.55, 0, -0.25]}>
    <Block position={[0, -0.35, 0]} size={[0.055, 1.25, 0.055]} color="#9a6b37" />
    <Block position={[0, -0.98, 0]} size={[0.48, 0.22, 0.18]} color="#c4a45c" />
  </group>
);

export const FineToken: React.FC<{ position: Vec3; subjectKey?: string }> = ({ position, subjectKey }) => (
  <group key={subjectKey} position={position} rotation={[0.25, 0.35, 0.15]}>
    <Block size={[0.42, 0.20, 0.42]} color="#35d57b" emissive="#20a95c" emissiveIntensity={0.5} />
    <Block position={[0, 0.12, 0]} size={[0.24, 0.08, 0.24]} color="#8bf5b5" emissive="#52d98d" emissiveIntensity={0.45} />
  </group>
);

export const Quill: React.FC<{ position: Vec3; subjectKey?: string }> = ({ position, subjectKey }) => (
  <group key={subjectKey} position={position} rotation={[0.15, 0, -0.45]}>
    <Block size={[0.045, 0.55, 0.045]} color="#f7f2df" />
    <Block position={[0.08, 0.14, 0]} size={[0.20, 0.34, 0.035]} color="#ffffff" />
  </group>
);
