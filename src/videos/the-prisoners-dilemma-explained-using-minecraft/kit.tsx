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
  around,
  cam,
  clamp01,
  getPose,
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
  Bridge,
  Bubble,
  CastleGateWall,
  CastleKeep,
  ChatToast,
  Chest,
  CitizenLead as BaseCitizenLead,
  Coin,
  CoinPile,
  CoinStack,
  CompareChestPair,
  EliteLead as BaseEliteLead,
  EmeraldFountain,
  ExplainerCrowd,
  Felint as BaseFelint,
  FloatingNumber,
  Hut,
  IngotStack,
  LampPost,
  Official as BaseOfficial,
  PriceTag,
  Puffs,
  RuleBoard,
  ShopStand,
  StoneBillboard,
  VillageStreet,
  Water,
  ease,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/Explainer";
import rawTiming from "./timing.json";

export {
  Arrow,
  Balance,
  BannerFlag,
  BarChart,
  Block,
  Bread,
  BreadShelf,
  Bridge,
  Bubble,
  CastleGateWall,
  CastleKeep,
  ChatToast,
  Chest,
  Clouds,
  Coin,
  CoinPile,
  CoinStack,
  CompareChestPair,
  Dust,
  EmeraldFountain,
  ExplainerCrowd,
  FloatingNumber,
  Glow,
  GodRay,
  Hut,
  IngotStack,
  LampPost,
  LightPool,
  PriceTag,
  Puffs,
  RuleBoard,
  ShopStand,
  Sign,
  SolidBox,
  StoneBillboard,
  Torch,
  Tree,
  VillageStreet,
  Vox,
  Water,
  Zone,
  around,
  cam,
  clamp01,
  ease,
  moveBetween,
  pop,
  ramp,
  storyScene,
};

// These adapters are local to this film: brisk gestures, with a slightly quicker gait.
function motionSpeed(animation?: React.ComponentProps<typeof BaseFelint>["animation"]): number {
  return animation === "walk" || animation === "run" || animation === "creep" ? 1.55 : 2.25;
}
export const Felint: React.FC<React.ComponentProps<typeof BaseFelint>> = (props) => {
  const speed = props.animSpeed ?? motionSpeed(props.animation);
  return <BaseFelint {...props} animSpeed={speed} time={props.time === undefined ? undefined : props.time * speed} />;
};
export const CitizenLead: React.FC<React.ComponentProps<typeof BaseCitizenLead>> = (props) => {
  const speed = props.animSpeed ?? motionSpeed(props.animation);
  return <BaseCitizenLead {...props} animSpeed={speed} time={props.time === undefined ? undefined : props.time * speed} />;
};
export const EliteLead: React.FC<React.ComponentProps<typeof BaseEliteLead>> = (props) => {
  const speed = props.animSpeed ?? motionSpeed(props.animation);
  return <BaseEliteLead {...props} animSpeed={speed} time={props.time === undefined ? undefined : props.time * speed} />;
};
export const Official: React.FC<React.ComponentProps<typeof BaseOfficial>> = (props) => {
  const speed = props.animSpeed ?? motionSpeed(props.animation);
  return <BaseOfficial {...props} animSpeed={speed} time={props.time === undefined ? undefined : props.time * speed} />;
};

export const timing = rawTiming as unknown as Timing;
export const wordAt = wordClock(timing);

export const PLACE = {
  plaza: [0, 0, 0] as Vec3,
  bridge: [220, 0, 0] as Vec3,
  shops: [440, 0, 0] as Vec3,
  kingdoms: [660, 0, 0] as Vec3,
};

export const on = (base: Vec3, x: number, y: number, z: number): Vec3 => [
  base[0] + x,
  base[1] + y,
  base[2] + z,
];

// Reach out, close on the control, then pull it back; the outer arm works each booth.
export function leverPose(progress: number, side: "left" | "right") {
  const p = clamp01(progress);
  const reach = ease(clamp01(p * 3));
  const pull = ease(clamp01((p - 0.34) * 1.52));
  const pose = getPose("idle", 0);
  const arm: Vec3 = [-0.25 - 1.25 * reach + 0.5 * pull, 0, (side === "left" ? -1 : 1) * 0.32 * reach];
  return {
    ...pose,
    bodyPitch: -0.08 * reach + 0.12 * pull,
    bodyYaw: (side === "left" ? -1 : 1) * 0.1 * reach,
    head: [0.12 * reach, 0, 0] as Vec3,
    armL: side === "left" ? arm : pose.armL,
    armR: side === "right" ? arm : pose.armR,
  };
}

export const actorSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.94, 0],
  size: [0.6, 1.88, 0.45],
  body: [0.3, 1.88],
});

export const propSub = (
  key: string,
  size: Vec3 = [1.5, 1.4, 0.9],
  centerY = 0.85,
): ShotSubject => ({
  key,
  center: [0, centerY, 0],
  size,
});

/** Partner Leo — distinct teal-jacket CitizenLead ("alex" variant). */
export const PartnerLeo: React.FC<
  Omit<React.ComponentProps<typeof CitizenLead>, "variant">
> = (props) => <CitizenLead variant="alex" nameTag="Leo" {...props} />;

/** Seamless Frame-0 / Loop camera pair on the sunlit Emerald Plaza. */
export const LOOP_FOCUS: Vec3 = on(PLACE.plaza, 0, 1.28, -0.2);
export const LOOP_OPEN_CAM = {
  from: around(LOOP_FOCUS, 8.2, -18, 12),
  to: around(LOOP_FOCUS, 6.8, 14, 10),
  target: LOOP_FOCUS,
  fov: 46,
  ease: "inOutSine" as const,
};
export const LOOP_CLOSE_CAM = {
  from: around(LOOP_FOCUS, 9.2, -32, 15),
  to: around(LOOP_FOCUS, 8.2, -18, 12),
  target: LOOP_FOCUS,
  fov: 46,
  ease: "inOutSine" as const,
};

/** Exact 1:1 inOutSine travel helper matching `cam.track` & `cam.sweep` across a shot's `p` (0..1). */
export function travel(from: Vec3, to: Vec3, p: number) {
  const k = ease(clamp01(p));
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const dz = to[2] - from[2];
  const total = Math.hypot(dx, dz);
  return {
    position: [from[0] + dx * k, from[1] + dy * k, from[2] + dz * k] as Vec3,
    rotationY: total > 1e-4 ? Math.atan2(dx, dz) : 0,
    animDistance: total * k,
  };
}

/** Two iron-clad vault leaves swing on their outside hinges as the friends escape. */
export const VaultDoors: React.FC<{ position: Vec3; open: number }> = ({ position, open }) => (
  <group position={position}>
    {([-1, 1] as const).map((side) => (
      <group key={side} position={[side * 1.35, 0, 0]} rotation={[0, side * clamp01(open) * 1.35, 0]}>
        <Block position={[-side * 0.65, 1.1, 0]} size={[1.3, 2.2, 0.12]} color="#4d5966" metalness={0.65} />
        <Block position={[-side * 0.65, 1.1, 0.08]} size={[0.9, 0.09, 0.04]} color="#d8ae3d" metalness={0.5} />
        <Block position={[-side * 0.18, 1.05, 0.11]} size={[0.12, 0.2, 0.08]} color="#eac64f" />
      </group>
    ))}
  </group>
);

/**
 * Multi-part Waist-High Booth Console with animated GREEN button & RED snitch lever.
 * Placed cleanly beside/front-side of each booth so actors stay 100% unobstructed.
 */
export const BoothConsole: React.FC<{
  position: Vec3;
  rotationY?: number;
  greenPress?: number;
  redPull?: number;
}> = ({ position, rotationY = 0, greenPress = 0, redPull = 0 }) => {
  const gp = clamp01(greenPress);
  const rp = clamp01(redPull);
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Vox kind="stoneBrick" position={[0, 0.34, 0]} size={[0.88, 0.68, 0.48]} />
      <Block position={[0, 0.7, 0]} size={[0.94, 0.06, 0.54]} color="#2b313d" roughness={0.45} />
      {/* Left: Glowing GREEN Cooperate Button */}
      <Block position={[-0.22, 0.75, 0]} size={[0.26, 0.06, 0.26]} color="#1b5e32" />
      <Block
        position={[-0.22, 0.82 - gp * 0.05, 0]}
        size={[0.2, 0.1, 0.2]}
        color={gp > 0.2 ? "#4dff88" : "#28c75a"}
        emissive="#25e860"
        emissiveIntensity={0.28 + gp * 0.75}
      />
      {/* Right: Crimson RED Betray Lever */}
      <Vox kind="cobble" position={[0.22, 0.76, 0]} size={[0.24, 0.09, 0.24]} />
      <group position={[0.22, 0.81, 0]} rotation={[-0.48 + rp * 1.05, 0, 0]}>
        <Block position={[0, 0.17, 0]} size={[0.06, 0.34, 0.06]} color="#7a5430" />
        <Block
          position={[0, 0.36, 0]}
          size={[0.15, 0.13, 0.15]}
          color="#ff3b30"
          emissive="#ff2a1f"
          emissiveIntensity={0.3 + rp * 0.8}
        />
      </group>
    </group>
  );
};

/**
 * Animated Overhead Iron Drop-Cage (`drop = 0` hovering open at y=3.0, `drop = 1` slammed down around actor).
 * Front window bars are spaced wide (`±0.48`) so the character's face & acting are 100% readable!
 */
export const IronDropCage: React.FC<{
  position: Vec3;
  drop: number;
  dustAt?: number;
}> = ({ position, drop, dustAt = 0 }) => {
  const d = clamp01(drop);
  const y = (1 - d) * 2.95;
  return (
    <group position={position}>
      <group position={[0, y, 0]}>
        {/* Heavy dark-iron top cap + redstone beacon */}
        <Block position={[0, 2.22, 0]} size={[1.32, 0.16, 1.32]} color="#3a414d" metalness={0.55} roughness={0.35} />
        <Block
          position={[0, 2.36, 0]}
          size={[0.28, 0.14, 0.28]}
          color={d > 0.6 ? "#ff3b30" : "#5e6878"}
          emissive="#ff2a1f"
          emissiveIntensity={d > 0.6 ? 0.75 : 0.05}
        />
        {/* 4 Corner bars + side/back iron bars (front center open so face reads cleanly!) */}
        {[
          [-0.56, -0.56],
          [0.56, -0.56],
          [-0.56, 0.56],
          [0.56, 0.56],
          [-0.2, -0.56],
          [0.2, -0.56],
          [-0.56, 0],
          [0.56, 0],
        ].map(([bx, bz], i) => (
          <Block
            key={i}
            position={[bx, 1.1, bz]}
            size={[0.075, 2.2, 0.075]}
            color="#9aa5b5"
            metalness={0.6}
            roughness={0.3}
          />
        ))}
        {/* Horizontal iron ring band at y = 2.05 */}
        <Block position={[0, 2.05, 0.56]} size={[1.2, 0.08, 0.08]} color="#6f7a8a" metalness={0.55} />
        <Block position={[0, 2.05, -0.56]} size={[1.2, 0.08, 0.08]} color="#6f7a8a" metalness={0.55} />
      </group>
      {dustAt > 0 && d > 0.85 ? (
        <Puffs position={[0, 0.12, 0]} color="#d8d2c5" count={7} size={0.18} />
      ) : null}
    </group>
  );
};

/**
 * Central 100-Emerald Trapdoor Pedestal: when `drop` goes `0 -> 1`, twin oak trapdoors swing down
 * and glittering emerald coins cascade down into Sterling's GoldMinecart!
 */
export const EmeraldTrapPedestal: React.FC<{
  position: Vec3;
  drop?: number;
  t?: number;
}> = ({ position, drop = 0, t = 0 }) => {
  const d = clamp01(drop);
  return (
    <group position={position}>
      {/* Stone & gold pedestal frame */}
      <Vox kind="stoneBrick" position={[-0.55, 0.38, 0]} size={[0.24, 0.76, 0.92]} />
      <Vox kind="stoneBrick" position={[0.55, 0.38, 0]} size={[0.24, 0.76, 0.92]} />
      <Block position={[0, 0.78, -0.42]} size={[1.34, 0.08, 0.12]} color="#e0b130" />
      <Block position={[0, 0.78, 0.42]} size={[1.34, 0.08, 0.12]} color="#e0b130" />
      {/* Twin hinged trapdoor leaves */}
      <group position={[-0.42, 0.74, 0]} rotation={[0, 0, -d * 1.35]}>
        <Vox kind="planks" position={[0.21, 0, 0]} size={[0.42, 0.07, 0.76]} />
      </group>
      <group position={[0.42, 0.74, 0]} rotation={[0, 0, d * 1.35]}>
        <Vox kind="planks" position={[-0.21, 0, 0]} size={[0.42, 0.07, 0.76]} />
      </group>
      {/* Overflowing 100-Emerald Chest & Coins (plunge down as trapdoor opens!) */}
      <group position={[0, 0.78 - d * 0.72, 0]} scale={1 - d * 0.35}>
        <Chest position={[0, 0, 0]} open={1} gold={1} />
        <CoinPile position={[0, 0.02, 0.48]} count={12} kind="emerald" spread={0.38} />
      </group>
      {/* Cascading emeralds mid-drop */}
      {d > 0.12 && d < 0.98 ? (
        <group position={[0, 0.55 - ((t * 2.2) % 0.45), 0]}>
          <Coin position={[-0.14, 0.2, 0.1]} kind="emerald" />
          <Coin position={[0.16, 0.05, -0.08]} kind="emerald" />
          <Coin position={[0.02, 0.32, 0.04]} kind="gold" />
        </group>
      ) : null}
    </group>
  );
};

/** Multi-part Gold-Trimmed Minecart packed with emeralds & gold ingots. */
export const GoldMinecart: React.FC<{
  position: Vec3;
  rotationY?: number;
  loot?: number;
}> = ({ position, rotationY = 0, loot = 1 }) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Block position={[0, 0.34, 0]} size={[1.15, 0.48, 0.82]} color="#4a5260" metalness={0.6} roughness={0.35} />
    <Block position={[0, 0.59, 0]} size={[1.2, 0.07, 0.87]} color="#e5b52e" metalness={0.45} roughness={0.35} />
    {[
      [-0.4, -0.43],
      [0.4, -0.43],
      [-0.4, 0.43],
      [0.4, 0.43],
    ].map(([wx, wz], i) => (
      <Block key={i} position={[wx, 0.13, wz]} size={[0.24, 0.24, 0.08]} color="#232830" metalness={0.7} />
    ))}
    {loot > 0.1 ? (
      <group position={[0, 0.56, 0]} scale={clamp01(loot)}>
        <CoinPile position={[0, 0, 0]} count={16} kind="emerald" spread={0.36} />
      </group>
    ) : null}
  </group>
);

/** Multi-part Voxel Siege Cannon on oak carriage wheels. */
export const VoxelCannon: React.FC<{
  position: Vec3;
  rotationY?: number;
  recoil?: number;
}> = ({ position, rotationY = 0, recoil = 0 }) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Vox kind="darkPlanks" position={[0, 0.28, -recoil * 0.22]} size={[0.78, 0.34, 1.32]} />
    {[
      [-0.44, -0.36],
      [0.44, -0.36],
      [-0.44, 0.36],
      [0.44, 0.36],
    ].map(([wx, wz], i) => (
      <Vox key={i} kind="log" position={[wx, 0.24, wz - recoil * 0.22]} size={[0.12, 0.48, 0.48]} />
    ))}
    <group position={[0, 0.64, 0.14 - recoil * 0.28]} rotation={[-0.18, 0, 0]}>
      <Block position={[0, 0, 0]} size={[0.46, 0.46, 1.55]} color="#353b45" metalness={0.65} roughness={0.3} />
      <Block position={[0, 0, 0.78]} size={[0.54, 0.54, 0.15]} color="#d4a428" metalness={0.5} roughness={0.35} />
      <Block position={[0, 0.28, -0.58]} size={[0.08, 0.2, 0.08]} color="#ff6b2b" emissive="#ff5500" emissiveIntensity={0.7} />
    </group>
  </group>
);

/** Shared Frame-0 & [8.loop] climax stage on the sunlit Emerald Plaza! */
export function loopPlazaStage(t: number, progress: number): React.ReactElement {
  const slam = clamp01(progress);
  return (
    <>
      <Felint
        key="felint"
        position={on(PLACE.plaza, -0.82, 0, 0.35)}
        rotationY={0.28 + slam * 0.12}
        animation={slam > 0.45 ? "panic" : "push"}
        face={slam > 0.45 ? "wow" : "angry"}
        time={t}
      />
      <PartnerLeo
        key="leo"
        position={on(PLACE.plaza, 0.82, 0, 0.35)}
        rotationY={-0.28 - slam * 0.12}
        animation={slam > 0.45 ? "panic" : "push"}
        face={slam > 0.45 ? "wow" : "angry"}
        time={t}
      />
      <EliteLead
        key="sterling"
        variant="tycoon"
        nameTag="Sterling"
        position={on(PLACE.plaza, 0, 0.58, -2.05)}
        rotationY={-0.15 + slam * 0.3}
        animation="laugh"
        face="smug"
        time={t}
      />
      <BoothConsole position={on(PLACE.plaza, -1.48, 0, 0.88)} rotationY={0.35} redPull={slam} />
      <BoothConsole position={on(PLACE.plaza, 1.48, 0, 0.88)} rotationY={-0.35} redPull={slam} />
      <IronDropCage position={on(PLACE.plaza, -0.82, 0, 0.35)} drop={slam} dustAt={slam} />
      <IronDropCage position={on(PLACE.plaza, 0.82, 0, 0.35)} drop={slam} dustAt={slam} />
      <EmeraldTrapPedestal position={on(PLACE.plaza, 0, 0, -0.55)} drop={slam * 0.85} t={t} />
    </>
  );
}
