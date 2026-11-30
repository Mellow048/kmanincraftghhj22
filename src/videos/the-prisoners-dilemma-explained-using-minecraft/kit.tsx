import type React from "react";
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
  Tree,
  Vox,
  Zone,
  cam,
  clamp01,
  moveBetween,
  storyScene,
} from "../../engine";
import type { ShotSubject, Timing, Vec3 } from "../../engine";
import {
  Arrow,
  Balance,
  BannerFlag,
  BarChart,
  Bread,
  BreadShelf,
  Bubble,
  CastleGateWall,
  CastleKeep,
  Chest,
  CitizenLead,
  CoinPile,
  CoinStack,
  CompareChestPair,
  EliteLead,
  EmeraldFountain,
  Felint,
  FloatingNumber,
  IngotStack,
  LampPost,
  Official,
  PriceTag,
  Puffs,
  RuleBoard,
  ShopStand,
  StoneBillboard,
  SubscribeSign,
  ease,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/Explainer";
import timingJson from "./timing.json";

export {
  Arrow,
  Balance,
  BannerFlag,
  BarChart,
  Block,
  Bread,
  BreadShelf,
  Bubble,
  CastleGateWall,
  CastleKeep,
  Chest,
  CitizenLead,
  Clouds,
  CoinPile,
  CoinStack,
  CompareChestPair,
  Dust,
  EliteLead,
  EmeraldFountain,
  Felint,
  FloatingNumber,
  Glow,
  GodRay,
  IngotStack,
  LampPost,
  LightPool,
  Official,
  PriceTag,
  Puffs,
  RuleBoard,
  ShopStand,
  Sign,
  SolidBox,
  StoneBillboard,
  SubscribeSign,
  Torch,
  Tree,
  Vox,
  Zone,
  cam,
  clamp01,
  ease,
  jolt,
  moveBetween,
  pop,
  ramp,
  storyScene,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

export const PLACE = {
  cells: [0, 0, 0] as Vec3,
  vault: [120, 0, 0] as Vec3,
  shops: [240, 0, 0] as Vec3,
  kingdoms: [360, 0, 0] as Vec3,
};

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [
  base[0] + dx,
  base[1] + dy,
  base[2] + dz,
];

export const actorSub = (key: string, scale = 1): ShotSubject => ({
  key,
  center: [0, 0.92 * scale, 0],
  size: [0.54 * scale, 1.82 * scale, 0.46 * scale],
  body: [0.3 * scale, 1.82 * scale],
});

/** Partner prisoner Leo — uses CitizenLead variant="sam" (teal coat, dark hair) so he contrasts sharply with Felint! */
export const PartnerLeo: React.FC<React.ComponentProps<typeof CitizenLead>> = (props) => (
  <CitizenLead variant="sam" glasses={false} nameTag="Leo" {...props} />
);

/** Twin Green ('QUIET') & Red ('SNITCH') Minecraft floor levers inside a cell (`greenPull`, `redPull` in 0..1). */
export const CellLeverPair: React.FC<{
  position?: Vec3;
  rotationY?: number;
  greenPull?: number;
  redPull?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, greenPull = 0, redPull = 0, scale = 1 }) => {
  const gA = -0.45 + clamp01(greenPull) * 0.95;
  const rA = -0.45 + clamp01(redPull) * 0.95;
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Vox kind="cobble" position={[0, 0.14, 0]} size={[0.78, 0.28, 0.38]} />
      {/* Green QUIET lever */}
      <group position={[-0.2, 0.28, 0]}>
        <Block position={[0, 0.03, 0]} size={[0.22, 0.06, 0.22]} color="#257a3e" />
        <group rotation={[gA, 0, 0]}>
          <Vox kind="darkPlanks" position={[0, 0.18, 0]} size={[0.055, 0.34, 0.055]} />
          <Block
            position={[0, 0.36, 0]}
            size={[0.13, 0.11, 0.13]}
            color="#42f578"
            emissive="#2ce062"
            emissiveIntensity={0.45 + clamp01(greenPull) * 0.9}
          />
        </group>
      </group>
      {/* Red SNITCH lever */}
      <group position={[0.2, 0.28, 0]}>
        <Block position={[0, 0.03, 0]} size={[0.22, 0.06, 0.22]} color="#7a2222" />
        <group rotation={[rA, 0, 0]}>
          <Vox kind="darkPlanks" position={[0, 0.18, 0]} size={[0.055, 0.34, 0.055]} />
          <Block
            position={[0, 0.36, 0]}
            size={[0.13, 0.11, 0.13]}
            color="#ff453a"
            emissive="#ff2d20"
            emissiveIntensity={0.45 + clamp01(redPull) * 0.95}
          />
        </group>
      </group>
    </group>
  );
};

/** 3D Stone Prisoner's Dilemma Payoff Matrix Board with row highlight (`activeRow`: 0 | 1 | 2 | -1). */
export const PayoffBoard: React.FC<{
  position?: Vec3;
  rotationY?: number;
  activeRow?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, activeRow = -1, scale = 1 }) => {
  const rows = [
    { label: "BOTH GREEN: 1 YR", bg: "#1d5e34", hi: "#32a858" },
    { label: "RED/GREEN: 0 / 10", bg: "#6e5214", hi: "#c7941e" },
    { label: "BOTH RED: 5 YRS!", bg: "#6b1f1c", hi: "#c9342e" },
  ];
  return (
    <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
      <Vox kind="stoneBrick" position={[0, 0.16, 0]} size={[2.35, 0.32, 0.44]} />
      <Vox kind="darkPlanks" position={[-1.02, 1.38, -0.06]} size={[0.16, 2.35, 0.2]} />
      <Vox kind="darkPlanks" position={[1.02, 1.38, -0.06]} size={[0.16, 2.35, 0.2]} />
      <StoneBillboard
        text="3 PRISON RULES"
        position={[0, 2.38, 0.04]}
        width={2.05}
        height={0.44}
        bgColor="#1c2436"
        textColor="#ffd84d"
      />
      {rows.map((r, i) => (
        <StoneBillboard
          key={i}
          text={r.label}
          position={[0, 1.8 - i * 0.58, 0.05 + (activeRow === i ? 0.05 : 0)]}
          width={2.05}
          height={0.44}
          bgColor={activeRow === i ? r.hi : r.bg}
          textColor="#ffffff"
        />
      ))}
    </group>
  );
};

/** Multi-block Minecraft Iron & TNT Siege Cannon on oak wheels for the Kingdoms arms-race beat. */
export const VoxelCannon: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1 }) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Vox kind="darkPlanks" position={[0, 0.28, 0]} size={[0.88, 0.26, 1.25]} />
    {[-0.46, 0.46].map((x) =>
      [-0.36, 0.36].map((z) => (
        <Block key={`${x}_${z}`} position={[x, 0.22, z]} size={[0.1, 0.44, 0.44]} color="#4a321c" />
      )),
    )}
    {/* Heavy dark-iron cannon barrel + red TNT breech */}
    <Block position={[0, 0.62, 0.18]} rotation={[-0.14, 0, 0]} size={[0.46, 0.46, 1.45]} color="#2b313c" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.56, -0.45]} size={[0.5, 0.5, 0.36]} color="#d63228" />
    <Block position={[0, 0.56, -0.45]} size={[0.52, 0.14, 0.38]} color="#f4f1ea" />
  </group>
);

/** Shared Seamless Climax Stage for [1.hook] Frame-0 and [8.loop] close! */
export function climaxCellStage(t: number, redPull: number): React.ReactNode {
  return (
    <>
      <Felint
        key="felint"
        position={on(PLACE.cells, -0.78, 0, 0.15)}
        rotationY={0.18 + Math.sin(t * 3) * 0.08}
        animation={redPull > 0.5 ? "push" : "reach"}
        face={redPull > 0.5 ? "angry" : "uneasy"}
        time={t}
      />
      <PartnerLeo
        key="leo"
        position={on(PLACE.cells, 0.78, 0, 0.15)}
        rotationY={-0.18 - Math.sin(t * 3) * 0.08}
        animation={redPull > 0.5 ? "push" : "reach"}
        face={redPull > 0.5 ? "angry" : "uneasy"}
        time={t}
      />
      <EliteLead
        key="sterling"
        variant="tycoon"
        nameTag="Sterling"
        position={on(PLACE.cells, 0, 0.96, -1.8)}
        rotationY={0.08 + Math.sin(t * 2.5) * 0.14}
        animation="laugh"
        face="smug"
        time={t}
      />
      <CellLeverPair position={on(PLACE.cells, -1.25, 0, 0.65)} rotationY={0.35} redPull={redPull} />
      <CellLeverPair position={on(PLACE.cells, 1.25, 0, 0.65)} rotationY={-0.35} redPull={redPull} />
    </>
  );
}
