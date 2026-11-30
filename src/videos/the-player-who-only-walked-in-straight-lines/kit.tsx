import type React from "react";
import {
  Bed,
  Block,
  Clouds,
  Dust,
  EmberDrift,
  Glow,
  GodRay,
  LightPool,
  Sign,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
  cam,
  clamp01,
  moveBetween,
  plankTex,
  storyScene,
} from "../../engine";
import type { MinecraftAvatarProps, Pose, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  BadgePop,
  Bits,
  Bubble,
  Clock3AM,
  DeskSetup,
  FloatingHeart,
  Hut,
  IslandBridge,
  LampPost,
  MineEntrance,
  ObsidianLavaPit,
  OpenBookPage,
  OpeningChest,
  Puffs,
  RedstoneLamp,
  ServerChatBox,
  ServerCrowd,
  ServerNameTag,
  ServerPlayer as BaseServerPlayer,
  SubscribeSign,
  TearDrops,
  WritableBook,
  ease,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/ServerLore";
import type { BadgeKind, ServerPlayerProps, ServerRoleName } from "../../../Topics/ServerLore";
import timingJson from "./timing.json";

export {
  BadgePop,
  Bed,
  Bits,
  Block,
  Bubble,
  Clock3AM,
  Clouds,
  DeskSetup,
  Dust,
  EmberDrift,
  FloatingHeart,
  Glow,
  GodRay,
  Hut,
  IslandBridge,
  LampPost,
  LightPool,
  MineEntrance,
  ObsidianLavaPit,
  OpenBookPage,
  OpeningChest,
  Puffs,
  RedstoneLamp,
  ServerChatBox,
  ServerCrowd,
  ServerNameTag,
  Sign,
  SolidBox,
  SubscribeSign,
  TearDrops,
  Torch,
  Tree,
  Vox,
  Water,
  WritableBook,
  Zone,
  cam,
  clamp01,
  ease,
  jolt,
  moveBetween,
  plankTex,
  pop,
  ramp,
  storyScene,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

export const PLACE = {
  path: [0, 0, 0] as Vec3,
  mine: [120, 0, 0] as Vec3,
  irl: [240, 0, 0] as Vec3,
  cabin: [360, 0, 0] as Vec3,
  rails: [480, 0, 0] as Vec3,
};

export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [
  base[0] + dx,
  base[1] + dy,
  base[2] + dz,
];

export const playerSub = (key: string, scale = 1): ShotSubject => ({
  key,
  center: [0, 0.92 * scale, 0],
  size: [0.54 * scale, 1.82 * scale, 0.46 * scale],
  body: [0.3 * scale, 1.82 * scale],
});

export const propSub = (
  key: string,
  size: Vec3 = [1.0, 1.0, 1.0],
  centerY = 0.6,
): ShotSubject => ({
  key,
  center: [0, centerY, 0],
  size,
});

/** Exact 1:1 inOutSine locomotion helper locked to `cam.track` & `cam.sweep` across `p` (0..1). */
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

/** Smoothly turns an actor from `fromYaw` to `toYaw` over `p` (0..1). */
export function turnAngle(fromYaw: number, toYaw: number, p: number): number {
  let diff = toYaw - fromYaw;
  while (diff > Math.PI) diff -= Math.PI * 2;
  while (diff < -Math.PI) diff += Math.PI * 2;
  return fromYaw + diff * ease(clamp01(p));
}

function fastAnimSpeed(animation?: MinecraftAvatarProps["animation"]): number {
  if (!animation || animation === "walk" || animation === "run" || animation === "creep" || animation === "stagger") {
    return 1.55;
  }
  return 2.25;
}

/** Snappy SMP ServerPlayer wrapper with crisp 2.25x gesture speed & 1.55x gait speed. */
export const ServerPlayer: React.FC<ServerPlayerProps> = ({
  animation,
  animSpeed,
  time,
  ...rest
}) => {
  const speed = animSpeed ?? fastAnimSpeed(animation);
  return (
    <BaseServerPlayer
      {...rest}
      animation={animation}
      animSpeed={speed}
      time={time === undefined ? undefined : time * speed}
    />
  );
};

/** Leo: SMP hero player; `withCast` mounts a bright white plaster cast & blue sling on his right arm for IRL bedroom beats. */
export const LeoPlayer: React.FC<
  Omit<MinecraftAvatarProps, "outfit" | "skin" | "hair"> & {
    nameTag?: string;
    badge?: BadgeKind;
    badgePopStart?: number;
    tears?: number;
    torch?: boolean;
    withCast?: boolean;
  }
> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
  nameTag,
  badge,
  badgePopStart,
  tears = 0,
  torch = false,
  withCast = false,
  torso,
  children,
  ...rest
}) => (
  <ServerPlayer
    role="hero"
    position={position}
    rotationY={rotationY}
    scale={scale}
    nameTag={nameTag}
    badge={badge}
    badgePopStart={badgePopStart}
    tears={tears}
    torch={torch}
    torso={
      <>
        {withCast ? (
          <group>
            {/* Blue medical sling strap across chest to right arm (+X) */}
            <Block
              position={[0.04, 0.14, 0.148]}
              rotation={[0, 0, 0.58]}
              size={[0.1, 0.56, 0.026]}
              color="#2b7be0"
            />
            {/* Thick white plaster forearm cast cradling right arm (+X) across chest */}
            <Block
              position={[0.16, -0.02, 0.21]}
              rotation={[0.08, -0.16, -0.12]}
              size={[0.42, 0.2, 0.21]}
              color="#f8faff"
            />
            {/* Blue sling cradle */}
            <Block
              position={[0.14, -0.03, 0.225]}
              rotation={[0.08, -0.16, -0.12]}
              size={[0.24, 0.215, 0.22]}
              color="#2b7be0"
            />
          </group>
        ) : null}
        {torso}
      </>
    }
    {...rest}
  >
    {children}
  </ServerPlayer>
);

// ---------------------------------------------------------------------------
// Custom Multi-Beat Physical Acting Poses
// ---------------------------------------------------------------------------

/**
 * Overhead vertical tree-chopping pose!
 * `swingPhase` cycles 0..1: lifts right arm overhead (0..0.38), whips vertically down into trunk (0.38..0.68), recovers (0.68..1).
 */
export function chopTreePose(swingPhase: number): Pose {
  const p = ((swingPhase % 1) + 1) % 1;
  if (p < 0.38) {
    const k = ease(p / 0.38);
    return {
      bodyY: 0.03 * k,
      bodyPitch: -0.14 * k,
      bodyRoll: 0,
      bodyYaw: -0.22 * k,
      torso: [0, 0, 0],
      head: [-0.08 * k, 0.08 * k, 0],
      armR: [-0.95 - 1.6 * k, 0.12 * k, -0.1 * k],
      armL: [-0.45 - 0.35 * k, 0, -0.14],
      legR: [-0.24 * k, 0, 0],
      legL: [0.22 * k, 0, 0],
      kneeR: [0.16 * k, 0, 0],
      kneeL: [0.08 * k, 0, 0],
    };
  }
  if (p < 0.68) {
    const k = ease((p - 0.38) / 0.3);
    return {
      bodyY: 0.03 * (1 - k) - 0.06 * k,
      bodyPitch: -0.14 + 0.38 * k,
      bodyRoll: 0,
      bodyYaw: -0.22 + 0.46 * k,
      torso: [0, 0, 0],
      head: [-0.08 + 0.22 * k, 0.08 - 0.16 * k, 0],
      armR: [-2.55 + 2.05 * k, 0.12 - 0.24 * k, -0.1 + 0.18 * k],
      armL: [-0.8 + 0.45 * k, 0, -0.14],
      legR: [-0.24 + 0.42 * k, 0, 0],
      legL: [0.22 - 0.42 * k, 0, 0],
      kneeR: [0.16 * (1 - k) + 0.22 * k, 0, 0],
      kneeL: [0.24 * k, 0, 0],
    };
  }
  const k = ease((p - 0.68) / 0.32);
  return {
    bodyY: -0.06 * (1 - k),
    bodyPitch: 0.24 * (1 - k),
    bodyRoll: 0,
    bodyYaw: 0.24 * (1 - k),
    torso: [0, 0, 0],
    head: [0.14 * (1 - k), -0.08 * (1 - k), 0],
    armR: [-0.5 - 0.45 * k, -0.12 * (1 - k), 0.08 * (1 - k)],
    armL: [-0.35 - 0.1 * k, 0, -0.14],
    legR: [0.18 * (1 - k), 0, 0],
    legL: [-0.2 * (1 - k), 0, 0],
    kneeR: [0.22 * (1 - k), 0, 0],
    kneeL: [0.24 * (1 - k), 0, 0],
  };
}

/**
 * IRL Bedroom one-handed gaming pose!
 * Leo's right arm (`armR`) stays immobilized inside his white cast & sling across his chest.
 * His left arm (`armL`) either presses `[W]` on the keyboard (`reachToMouse = 0`)
 * or lifts up and arcs across the desk to grab and slide the mouse (`reachToMouse = 1`).
 */
export function irlOneHandPose(reachToMouse: number, tapW = 0): Pose {
  const m = clamp01(reachToMouse);
  const arcLift = Math.sin(m * Math.PI) * 0.34;
  return {
    bodyY: -0.02 * tapW,
    bodyPitch: 0.12 + arcLift * 0.06,
    bodyRoll: 0,
    bodyYaw: 0.22 * m,
    torso: [0, 0, 0],
    head: [0.18, 0.26 * m, 0],
    // Immobilized right arm (+X) tucked across chest inside the white plaster cast & blue sling
    armR: [-0.95, 0.42, 0.34],
    // Working left arm (-X): presses [W] straight ahead (m=0) -> lifts & arcs across desk to +X mouse (m=1)
    armL: [
      -1.14 - arcLift + tapW * 0.14,
      0.06 + m * 0.86,
      -0.06 + m * 0.24,
    ],
    legR: [-0.04, 0, 0],
    legL: [0.04, 0, 0],
    kneeR: [0.06, 0, 0],
    kneeL: [0.06, 0, 0],
  };
}

/** Physical kneeling & reaching pose for opening a chest and lifting out a book or gold block. */
export function chestPickupPose(kneelAmt: number, twoHands = false): Pose {
  const k = clamp01(kneelAmt);
  return {
    bodyY: -0.34 * k,
    bodyPitch: 0.42 * k,
    bodyRoll: 0,
    bodyYaw: 0,
    torso: [0, 0, 0],
    head: [0.32 * k, 0, 0],
    armR: [-1.25 * k - 0.2, -0.12 * k, 0.06],
    armL: twoHands ? [-1.18 * k - 0.2, 0.12 * k, -0.06] : [-0.35 * k, 0, -0.1],
    legR: [-0.55 * k, 0, 0],
    legL: [0.85 * k, 0, 0],
    kneeR: [0.95 * k, 0, 0],
    kneeL: [0.85 * k, 0, 0],
  };
}

/**
 * Voxel Minecraft Iron Axe held in right hand (`[0, -11*PX, 0]`):
 * Wooden handle extends forward along `+Z` and the iron blade lies in the VERTICAL `YZ` chopping plane!
 */
export const IronAxeProp: React.FC<{
  position?: Vec3;
  rotation?: Vec3;
  scale?: number;
}> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1 }) => (
  <group position={position} rotation={rotation} scale={scale}>
    {/* Dark oak handle extending forward along +Z from fist */}
    <Block position={[0, 0, 0.26]} size={[0.065, 0.065, 0.62]} color="#7a512a" />
    {/* Iron axe head & gleaming cutting edge in VERTICAL YZ plane (thin X = 0.075!) */}
    <Block position={[0, -0.1, 0.48]} size={[0.075, 0.3, 0.22]} color="#dce3ec" metalness={0.45} roughness={0.3} />
    <Block position={[0, -0.2, 0.52]} size={[0.06, 0.14, 0.26]} color="#f2f6fb" metalness={0.5} roughness={0.25} />
    <Block position={[0, 0.07, 0.46]} size={[0.07, 0.09, 0.14]} color="#b4becb" metalness={0.4} roughness={0.35} />
  </group>
);

/** Breakable Oak Tree for `2.tree` & `2.chop` where the upper trunk cracks, tilts, and bursts into logs! */
export const BreakableOakTree: React.FC<{
  position: Vec3;
  chopHit?: number;
  fallProgress?: number;
}> = ({ position, chopHit = 0, fallProgress = 0 }) => {
  const f = clamp01(fallProgress);
  return (
    <group position={position}>
      {/* Rooted lower stump */}
      <Vox kind="log" position={[0, 0.38, 0]} size={[0.52, 0.76, 0.52]} />
      {/* Upper trunk + canopy that shudders on hits and topples sideways when chopped through */}
      {f < 0.92 ? (
        <group
          position={[f * 0.65, 0.76 + f * 0.12, 0]}
          rotation={[0, 0, -chopHit * 0.09 - f * 1.38]}
        >
          <Vox kind="log" position={[0, 1.05, 0]} size={[0.5, 2.1, 0.5]} />
          <Vox kind="leaves" tint="#4fa338" position={[0, 2.35, 0]} size={[2.1, 1.2, 2.1]} />
          <Vox kind="leaves" tint="#5cb542" position={[0, 3.15, 0]} size={[1.4, 0.85, 1.4]} />
        </group>
      ) : null}
    </group>
  );
};

/** Hinged cabin oak doorway so the Server Owner physically swings Leo's door open when entering! */
export const HingedCabinDoor: React.FC<{
  position: Vec3;
  rotationY?: number;
  open: number;
}> = ({ position, rotationY = 0, open }) => {
  const angle = -clamp01(open) * 1.42;
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Block position={[-0.58, 1.05, 0]} size={[0.18, 2.1, 0.2]} color="#5c3d24" />
      <Block position={[0.58, 1.05, 0]} size={[0.18, 2.1, 0.2]} color="#5c3d24" />
      <Block position={[0, 2.18, 0]} size={[1.34, 0.18, 0.22]} color="#4a301c" />
      <group position={[-0.48, 0, 0]} rotation={[0, angle, 0]}>
        <Block position={[0.48, 1.0, 0]} size={[0.94, 1.98, 0.09]} color="#9e6d3b" />
        <Block position={[0.82, 0.96, 0.06]} size={[0.07, 0.14, 0.06]} color="#ffd43b" />
      </group>
    </group>
  );
};

/** Ambient SMP multiplayer background life along the forest road so the server feels populated & alive! */
export const PathBackgroundLife: React.FC<{ t: number }> = ({ t }) => {
  const zA = -9.5 + ((t * 1.6) % 7.0);
  const xB = 3.8 + Math.sin(t * 1.2) * 1.4;
  return (
    <group>
      <ServerPlayer
        role="friendB"
        position={on(PLACE.path, -3.4, 0, zA)}
        rotationY={0}
        animation="run"
        animDistance={t * 2.2}
        time={t}
      />
      <ServerPlayer
        role="friendC"
        position={on(PLACE.path, xB, 0, -7.8)}
        rotationY={Math.cos(t * 1.2) >= 0 ? Math.PI / 2 : -Math.PI / 2}
        animation="walk"
        animDistance={t * 1.6}
        time={t}
      />
    </group>
  );
};

/** Ambient SMP multiplayer background life on the Golden Rails plaza! */
export const RailsBackgroundLife: React.FC<{ t: number }> = ({ t }) => {
  const bridgeX = -3.2 + ((t * 1.8) % 6.4);
  return (
    <group>
      <ServerPlayer
        role="friendB"
        position={on(PLACE.rails, bridgeX, 0.1, -11.5)}
        rotationY={Math.PI / 2}
        animation="run"
        animDistance={t * 2.1}
        time={t}
      />
      <ServerPlayer
        role="friendC"
        position={on(PLACE.rails, 4.6, 0, -4.2)}
        rotationY={-0.65}
        animation="wave"
        time={t}
      />
    </group>
  );
};

/** Gleaming Minecraft Golden Powered Rail segment (dark oak ties + gold rails + glowing redstone core). */
export const GoldenRailSegment: React.FC<{
  position?: Vec3;
  rotationY?: number;
  length?: number;
  powered?: boolean;
}> = ({ position = [0, 0, 0], rotationY = 0, length = 1.2, powered = true }) => {
  const ties = Math.max(2, Math.round(length / 0.34));
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {Array.from({ length: ties }).map((_, i) => {
        const z = -length / 2 + ((i + 0.5) / ties) * length;
        return (
          <Vox
            key={i}
            kind="darkPlanks"
            position={[0, 0.025, z]}
            size={[0.88, 0.04, 0.14]}
          />
        );
      })}
      <Block
        position={[-0.3, 0.055, 0]}
        size={[0.09, 0.045, length]}
        color="#ffd43b"
        emissive="#ffb81c"
        emissiveIntensity={powered ? 0.55 : 0.1}
        metalness={0.4}
        roughness={0.3}
      />
      <Block
        position={[0.3, 0.055, 0]}
        size={[0.09, 0.045, length]}
        color="#ffd43b"
        emissive="#ffb81c"
        emissiveIntensity={powered ? 0.55 : 0.1}
        metalness={0.4}
        roughness={0.3}
      />
      <Block
        position={[0, 0.052, 0]}
        size={[0.16, 0.03, length * 0.92]}
        color={powered ? "#ff3828" : "#5e1515"}
        emissive="#ff2a1a"
        emissiveIntensity={powered ? 0.95 : 0}
      />
    </group>
  );
};

/** Beveled iron Minecraft Minecart with wheels & optional seated passenger. */
export const MinecartProp: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
  children?: React.ReactNode;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1, children }) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    {[
      [-0.44, -0.36],
      [0.44, -0.36],
      [-0.44, 0.36],
      [0.44, 0.36],
    ].map(([x, z], i) => (
      <Block key={i} position={[x!, 0.11, z!]} size={[0.08, 0.22, 0.22]} color="#262b34" metalness={0.4} roughness={0.4} />
    ))}
    <Block position={[0, 0.18, 0]} size={[0.92, 0.1, 1.12]} color="#8e98a8" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.44, -0.52]} size={[0.94, 0.48, 0.09]} color="#a7b2c2" metalness={0.45} roughness={0.32} />
    <Block position={[0, 0.44, 0.52]} size={[0.94, 0.48, 0.09]} color="#a7b2c2" metalness={0.45} roughness={0.32} />
    <Block position={[-0.44, 0.44, 0]} size={[0.09, 0.48, 1.08]} color="#95a0b0" metalness={0.45} roughness={0.35} />
    <Block position={[0.44, 0.44, 0]} size={[0.09, 0.48, 1.08]} color="#95a0b0" metalness={0.45} roughness={0.35} />
    <Block position={[0, 0.24, 0]} size={[0.74, 0.03, 0.92]} color="#3a404c" />
    {children}
  </group>
);

/** Sparkling cyan Diamond Armor display stand for the town-square celebration. */
export const DiamondArmorStand: React.FC<{
  position?: Vec3;
  rotationY?: number;
  scale?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, scale = 1 }) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Vox kind="cobble" position={[0, 0.06, 0]} size={[0.72, 0.12, 0.72]} />
    <Vox kind="planks" position={[0, 0.75, 0]} size={[0.1, 1.35, 0.1]} />
    <Block position={[0, 1.48, 0]} size={[0.38, 0.3, 0.38]} color="#42f0ec" emissive="#22cfc8" emissiveIntensity={0.45} />
    <Block position={[0, 1.05, 0]} size={[0.56, 0.46, 0.28]} color="#38e4e0" emissive="#22cfc8" emissiveIntensity={0.4} />
    <Block position={[-0.14, 0.56, 0]} size={[0.2, 0.42, 0.22]} color="#2fd4d0" emissive="#1cb8b4" emissiveIntensity={0.35} />
    <Block position={[0.14, 0.56, 0]} size={[0.2, 0.42, 0.22]} color="#2fd4d0" emissive="#1cb8b4" emissiveIntensity={0.35} />
    <Glow position={[0, 1.05, 0.15]} size={1.35} color="#4af7f2" opacity={0.32} />
  </group>
);

export type { ServerRoleName };
