import type React from "react";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  LightPool,
  MinecraftAvatar,
  Sign,
  Tree,
  Vox,
  cam,
  storyScene,
} from "../../engine";
export { moveBetween, SolidBox } from "../../engine";
import type { MinecraftAvatarProps, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  ADULT,
  Bell,
  Bits,
  Bubble,
  CHILD,
  DEG,
  EAST,
  Fence,
  ForestEdge,
  Hut,
  IronGolem,
  KID,
  LampPost,
  LanternPost,
  NORTH,
  Pine,
  Poppy,
  ROBE,
  SOUTH,
  Stall,
  SubscribeSign,
  Villager,
  WEST,
  Well,
  ahead,
  beside,
  chestOf,
  ease,
  faceOf,
  jolt,
  pop,
  ramp,
  villagerFace,
  wordClock,
} from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  ADULT,
  Bell,
  Bits,
  Block,
  Bubble,
  CHILD,
  Clouds,
  DEG,
  Dust,
  EAST,
  Fence,
  ForestEdge,
  Glow,
  GodRay,
  Hut,
  IronGolem,
  KID,
  LampPost,
  LanternPost,
  LightPool,
  NORTH,
  Pine,
  Poppy,
  ROBE,
  SOUTH,
  Sign,
  Stall,
  SubscribeSign,
  Tree,
  Villager,
  Vox,
  WEST,
  Well,
  ahead,
  beside,
  cam,
  chestOf,
  ease,
  faceOf,
  jolt,
  pop,
  ramp,
  storyScene,
  villagerFace,
  wordClock,
};

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

export const PLACE = {
  square: [0, 0, 0] as Vec3,
  school: [0, 0, 72] as Vec3,
  hill: [0, 0, 144] as Vec3,
};

export const on = (base: Vec3, x: number, y: number, z: number): Vec3 => [
  base[0] + x,
  base[1] + y,
  base[2] + z,
];

// Reusable 9:16 ShotSubjects
export const heroSub: ShotSubject = {
  key: "hero",
  center: [0, 0.72, 0],
  size: [0.46, 1.4, 0.42],
};
export const villagerSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.84, 0],
  size: [0.52, 1.62, 0.46],
});
export const kidVillagerSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.62, 0],
  size: [0.42, 1.2, 0.4],
});
export const raiderSub = (key: string): ShotSubject => ({
  key,
  center: [0, 0.9, 0],
  size: [0.54, 1.76, 0.48],
});
export const wardenSub: ShotSubject = {
  key: "warden",
  center: [0, 1.28, 0],
  size: [0.92, 2.45, 0.72],
};

/** Exact 1:1 inOutSine locomotion helper locked to `cam.track` & `cam.sweep` across `p` (0..1). */
export function travel(from: Vec3, to: Vec3, p: number) {
  const k = ease(Math.max(0, Math.min(1, p)));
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

type A = Partial<MinecraftAvatarProps>;

/**
 * Leo — kid narrator in a bright cyan hoodie with Grandpa's fluffy white wool-wrapped boots!
 */
export const Hero: React.FC<A> = ({ position = [0, 0, 0], rotationY = 0, ...p }) => (
  <MinecraftAvatar
    position={position}
    rotationY={rotationY}
    scale={KID}
    outfit="hoodie"
    skin="#e6b48e"
    hair="#472b18"
    hairLayer
    colors={{ torso: "#1fa4d9", arms: "#198bb8", legs: "#2d3752" }}
    shoes="#f7f7fc"
    blink
    {...p}
  />
);

/**
 * Heavy-booted Raider in dark coat with shiny iron helmet + visor & iron greaves.
 */
export const Raider: React.FC<A & { chief?: boolean; helmetless?: boolean }> = ({
  chief = false,
  helmetless = false,
  head,
  ...p
}) => (
  <MinecraftAvatar
    scale={chief ? 1.04 : 0.98}
    outfit="suit"
    skin="#9aa4ae"
    hair="#23262b"
    colors={{
      torso: chief ? "#3b232a" : "#3a3d46",
      arms: chief ? "#2e1b21" : "#2f323a",
      legs: "#252932",
    }}
    shoes="#cfd6df"
    blink
    head={
      <>
        {!helmetless ? (
          <group position={[0, 0.14, 0]}>
            <Block position={[0, 0.06, 0]} size={[0.52, 0.24, 0.52]} color={chief ? "#e2ecf5" : "#cfd7e0"} />
            <Block position={[0, -0.04, 0.25]} size={[0.5, 0.08, 0.05]} color="#8f9aa6" />
            {chief ? <Block position={[0, 0.2, 0]} size={[0.14, 0.1, 0.54]} color="#f0c43e" /> : null}
          </group>
        ) : null}
        {head}
      </>
    }
    {...p}
  />
);

/**
 * Cute multi-part blocky Minecraft Chicken wearing tiny white wool socks!
 */
export const WoolChicken: React.FC<{
  position?: Vec3;
  rotationY?: number;
  walk?: number;
  peck?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, walk = 0, peck = 0 }) => {
  const step = Math.sin(walk * 7) * 0.28;
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {/* Fluffy white wool socks on feet */}
      <Block position={[-0.08, 0.07, Math.sin(step) * 0.05]} size={[0.11, 0.14, 0.15]} color="#fafafc" />
      <Block position={[0.08, 0.07, -Math.sin(step) * 0.05]} size={[0.11, 0.14, 0.15]} color="#fafafc" />
      <Block position={[-0.08, 0.13, Math.sin(step) * 0.05]} size={[0.12, 0.03, 0.16]} color="#d63636" />
      <Block position={[0.08, 0.13, -Math.sin(step) * 0.05]} size={[0.12, 0.03, 0.16]} color="#d63636" />
      {/* Body & wings */}
      <Block position={[0, 0.3, 0]} size={[0.32, 0.28, 0.4]} color="#f4f4f6" />
      <Block position={[-0.18, 0.31, 0]} size={[0.05, 0.2, 0.28]} color="#e6e6ec" />
      <Block position={[0.18, 0.31, 0]} size={[0.05, 0.2, 0.28]} color="#e6e6ec" />
      {/* Head, yellow beak, red wattle */}
      <group position={[0, 0.46, 0.15]} rotation={[peck * 0.55, 0, 0]}>
        <Block position={[0, 0.08, 0]} size={[0.2, 0.24, 0.2]} color="#f7f7f9" />
        <Block position={[0, 0.08, 0.13]} size={[0.12, 0.07, 0.1]} color="#e6b12e" />
        <Block position={[0, 0.01, 0.12]} size={[0.08, 0.07, 0.06]} color="#d92b2b" />
        <Block position={[-0.07, 0.13, 0.102]} size={[0.035, 0.035, 0.01]} color="#17181c" />
        <Block position={[0.07, 0.13, 0.102]} size={[0.035, 0.035, 0.01]} color="#17181c" />
      </group>
    </group>
  );
};

/**
 * Glowing Sculk Sensor + acoustic cyan shockwave rings inside/around the village well.
 */
export const SculkPulse: React.FC<{
  position?: Vec3;
  active?: number;
  t?: number;
  rings?: number;
}> = ({ position = [0, 0, 0], active = 0.4, t = 0, rings = 0 }) => {
  const sway = Math.sin(t * 7) * (0.12 + active * 0.25);
  return (
    <group position={position}>
      <Block position={[0, 0.2, 0]} size={[0.88, 0.4, 0.88]} color="#0d232b" />
      <Block position={[-0.24, 0.41, -0.22]} size={[0.16, 0.03, 0.16]} color="#25d8e8" emissive="#1de4f7" emissiveIntensity={0.8 + active} />
      <Block position={[0.22, 0.41, 0.2]} size={[0.18, 0.03, 0.14]} color="#25d8e8" emissive="#1de4f7" emissiveIntensity={0.8 + active} />
      {/* 4 waving cyan sculk tendrils */}
      {[
        [-0.24, -0.24],
        [0.24, -0.24],
        [-0.24, 0.24],
        [0.24, 0.24],
      ].map(([tx, tz], idx) => (
        <Block
          key={idx}
          position={[tx, 0.56, tz]}
          rotation={[sway * (idx % 2 === 0 ? 1 : -1), 0, sway * 0.7]}
          size={[0.09, 0.34, 0.09]}
          color="#2df0ff"
          emissive="#1ad8eb"
          emissiveIntensity={1.1 + active * 1.4}
        />
      ))}
      {rings > 0.02 ? (
        <>
          <Block
            position={[0, 0.46, 0]}
            size={[0.9 + rings * 2.4, 0.03, 0.9 + rings * 2.4]}
            color="#36f3ff"
            emissive="#25e4f5"
            emissiveIntensity={1.4 * (1 - rings * 0.6)}
          />
          <Glow position={[0, 0.6, 0]} size={1.6 + rings * 1.5} color="#2ef2ff" opacity={0.35 + active * 0.25} />
        </>
      ) : null}
    </group>
  );
};

/**
 * Imposing 2.55m Blind Deep Dark Warden Giant with throbbing cyan chest heart,
 * bone ribcage, acoustic horns that snap toward noise, and kneeling pose.
 */
export const WardenGiant: React.FC<{
  position?: Vec3;
  rotationY?: number;
  walk?: number;
  roar?: number;
  kneel?: number;
  hornSnap?: number;
  pulse?: number;
  t?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  walk = 0,
  roar = 0,
  kneel = 0,
  hornSnap = 0,
  pulse = 0.7,
  t = 0,
}) => {
  const stride = Math.sin(walk * 3.4) * 0.45 * (1 - kneel);
  const beat = 0.75 + 0.35 * Math.sin(t * 6.5) * pulse;
  const dropY = -0.52 * kneel;
  const torsoTilt = kneel * 0.32 - roar * 0.22;

  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {/* Heavy sculk legs */}
      <Block
        position={[-0.26, 0.46 + dropY * 0.45, Math.sin(stride) * 0.18]}
        rotation={[stride, 0, 0]}
        size={[0.38, 0.92 - kneel * 0.28, 0.42]}
        color="#10272f"
      />
      <Block
        position={[0.26, 0.46 + dropY * 0.45, -Math.sin(stride) * 0.18]}
        rotation={[-stride, 0, 0]}
        size={[0.38, 0.92 - kneel * 0.28, 0.42]}
        color="#10272f"
      />
      {/* Massive ribcage torso + glowing cyan soul-heart */}
      <group position={[0, 1.35 + dropY, 0]} rotation={[torsoTilt, 0, 0]}>
        <Block position={[0, 0, 0]} size={[0.96, 0.98, 0.58]} color="#15333d" />
        {/* Glowing cyan heart core */}
        <Block
          position={[0, 0.04, 0.26]}
          size={[0.42, 0.46, 0.1]}
          color="#35f4ff"
          emissive="#1ce7f7"
          emissiveIntensity={1.2 * beat + roar * 0.9}
        />
        {/* Bone-pale ribs */}
        {[-0.18, 0.04, 0.24].map((ry, i) => (
          <group key={i}>
            <Block position={[-0.31, ry, 0.29]} size={[0.24, 0.08, 0.08]} color="#cfd6c2" />
            <Block position={[0.31, ry, 0.29]} size={[0.24, 0.08, 0.08]} color="#cfd6c2" />
          </group>
        ))}
        {/* Long heavy arms */}
        <group
          position={[-0.64, 0.32, 0]}
          rotation={[-roar * 2.1 - kneel * 0.75 - stride * 0.7, 0, -0.08 - roar * 0.25]}
        >
          <Block position={[0, 0.06, 0]} size={[0.34, 0.24, 0.38]} color="#cfd6c2" />
          <Block position={[0, -0.52, 0]} size={[0.3, 1.16, 0.34]} color="#173844" />
          <Block position={[0, -1.04, 0.04]} size={[0.32, 0.18, 0.36]} color="#26c8d9" />
        </group>
        <group
          position={[0.64, 0.32, 0]}
          rotation={[-roar * 2.1 - kneel * 0.75 + stride * 0.7, 0, 0.08 + roar * 0.25]}
        >
          <Block position={[0, 0.06, 0]} size={[0.34, 0.24, 0.38]} color="#cfd6c2" />
          <Block position={[0, -0.52, 0]} size={[0.3, 1.16, 0.34]} color="#173844" />
          <Block position={[0, -1.04, 0.04]} size={[0.32, 0.18, 0.36]} color="#26c8d9" />
        </group>
        {/* Blind sculk head + snapping acoustic horns */}
        <group position={[0, 0.78, 0.04]} rotation={[-roar * 0.3 + kneel * 0.22, hornSnap * 0.45, 0]}>
          <Block position={[0, 0, 0]} size={[0.78, 0.64, 0.62]} color="#163640" />
          {/* Dark blind mouth opening */}
          <Block
            position={[0, -0.1, 0.3]}
            size={[0.44, 0.18 + roar * 0.16, 0.06]}
            color="#071318"
          />
          <Block position={[0, 0.06, 0.31]} size={[0.52, 0.09, 0.05]} color="#c9d1bd" />
          {/* Twin cyan-tipped acoustic horns */}
          <group position={[-0.48, 0.18, 0]} rotation={[0, 0, 0.35 + Math.sin(t * 9) * (0.08 + Math.abs(hornSnap) * 0.22)]}>
            <Block position={[-0.14, 0.14, 0]} size={[0.32, 0.12, 0.12]} color="#1c4a57" />
            <Block
              position={[-0.28, 0.3, 0]}
              size={[0.14, 0.28, 0.12]}
              color="#35f3ff"
              emissive="#1ee3f5"
              emissiveIntensity={1.1 + Math.abs(hornSnap)}
            />
          </group>
          <group position={[0.48, 0.18, 0]} rotation={[0, 0, -0.35 - Math.sin(t * 9) * (0.08 + Math.abs(hornSnap) * 0.22)]}>
            <Block position={[0.14, 0.14, 0]} size={[0.32, 0.12, 0.12]} color="#1c4a57" />
            <Block
              position={[0.28, 0.3, 0]}
              size={[0.14, 0.28, 0.12]}
              color="#35f3ff"
              emissive="#1ee3f5"
              emissiveIntensity={1.1 + Math.abs(hornSnap)}
            />
          </group>
        </group>
        <Glow position={[0, 0.1, 0.45]} size={1.9} color="#2ef2ff" opacity={0.28 * beat} />
      </group>
    </group>
  );
};

/** Carved childhood wooden sword prop */
export const WoodenSwordProp: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.08, 0]} size={[0.07, 0.18, 0.05]} color="#6b4423" />
    <Block position={[0, 0.19, 0]} size={[0.26, 0.06, 0.06]} color="#8b5a2b" />
    <Block position={[0, 0.42, 0]} size={[0.11, 0.42, 0.045]} color="#c9965b" />
    <Block position={[0, 0.65, 0]} size={[0.07, 0.07, 0.045]} color="#d8a96e" />
  </group>
);

/** Three sparkling cyan Minecraft diamonds */
export const DiamondTrio: React.FC<{ position?: Vec3; scale?: number; t?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
  t = 0,
}) => (
  <group position={position} scale={scale}>
    {[
      [-0.2, 0.08, 0.04],
      [0.0, 0.09, -0.08],
      [0.2, 0.08, 0.05],
    ].map(([dx, dy, dz], i) => (
      <Block
        key={i}
        position={[dx, dy + Math.sin(t * 4 + i) * 0.015, dz]}
        rotation={[0.25, t * 1.4 + i, 0.35]}
        size={[0.16, 0.16, 0.08]}
        color="#4cf6ff"
        emissive="#25dce8"
        emissiveIntensity={0.85}
      />
    ))}
  </group>
);

/** Snowball projectile or pile */
export const SnowballOrb: React.FC<{ position?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.18, 0.18, 0.18]} color="#f8fbff" />
    <Block position={[0, 0, 0]} size={[0.21, 0.12, 0.12]} color="#eef5fc" />
  </group>
);

/** Warm baked loaf of bread */
export const BreadLoaf: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.06, 0]} size={[0.28, 0.12, 0.18]} color="#b8742a" />
    <Block position={[0, 0.13, 0]} size={[0.24, 0.05, 0.15]} color="#e09c42" />
  </group>
);
