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
  SolidBox,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
  cam,
  clamp01,
  lerp,
  moveBetween,
  plankTex,
  storyScene,
  useActiveShot,
} from "../../engine";
import type { AnimName, FaceName, ShotSubject, Timing, Vec3 } from "../../engine";
import {
  Bell,
  Bubble,
  FireLight,
  ForestEdge,
  Hut,
  KID,
  LampPost,
  Pine,
  Player,
  Puffs,
  ROBE,
  Smoke,
  Stall,
  SubscribeSign,
  VillageStreet,
  Villager,
  ease,
  jolt,
  pop,
  ramp,
  wordClock,
} from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export {
  Bell,
  Block,
  Bubble,
  Clouds,
  Dust,
  FireLight,
  ForestEdge,
  Glow,
  GodRay,
  Hut,
  KID,
  LampPost,
  LightPool,
  Pine,
  Player,
  Puffs,
  ROBE,
  Sign,
  Smoke,
  SolidBox,
  Stall,
  SubscribeSign,
  Torch,
  Tree,
  VillageStreet,
  Villager,
  Vox,
  Water,
  Zone,
  cam,
  clamp01,
  ease,
  jolt,
  lerp,
  moveBetween,
  plankTex,
  pop,
  ramp,
  storyScene,
  useActiveShot,
};
export type { AnimName, FaceName, ShotSubject, Timing, Vec3 };

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);

/** 4 dense, architecturally enclosed Minecraft zones (ZERO empty green voids!). */
export const PLACE = {
  street: [0, 0, 0] as Vec3,       // Full VillageStreet + Bakery + Market Stall + Bell Tower
  forge: [0, 0, 96] as Vec3,       // Blacksmith Holt's Stonebrick Forge Courtyard flanked by cottages
  square: [0, 0, 192] as Vec3,     // Harvest Fair Town Square + Stone Well + Hay Wagon + Cottages
  hills: [0, 0, 288] as Vec3,      // Rolling Terraced Green Hills & Village Gate overlooking town
};

export const on = (base: Vec3, x = 0, y = 0, z = 0): Vec3 => [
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

// ----------------------------------------------------------------------------- Named Distinct Characters

/** Sam (red hoodie hero with brown hair & sneakers, lively blinking/breathing, zero slide!) */
export const Sam: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: AnimName;
  arms?: AnimName;
  blendTo?: AnimName;
  blend?: number;
  animDistance?: number;
  face?: FaceName;
  lookAt?: Vec3;
  time?: number;
  phase?: number;
  carry?: React.ReactNode;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  arms,
  blendTo,
  blend,
  animDistance,
  face = "smile",
  lookAt,
  time = 0,
  phase = 0,
  carry,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <MinecraftAvatar
      outfit="hoodie"
      skin="#f0c39e"
      hair="#5a321a"
      hairLayer
      colors={{ torso: "#d63b32", arms: "#c4322a", legs: "#2c4673" }}
      shoes="#ebe4d5"
      animation={animation}
      arms={arms}
      blendTo={blendTo}
      blend={blend}
      animDistance={animDistance}
      plantFeet={animation === "walk" || animation === "run" || animation === "creep"}
      face={face}
      lookAt={lookAt}
      blink
      time={time}
      phase={phase}
    />
    {carry ? <group position={[0.36, 0.92, 0.34]}>{carry}</group> : null}
  </group>
);

/** Mayor Oak: distinguished town mayor with tall oak-brown hat, white beard/mustache, gold chain & green coat! */
export const MayorOak: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: AnimName;
  animDistance?: number;
  face?: FaceName;
  lookAt?: Vec3;
  time?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  animDistance,
  face = "angry",
  lookAt,
  time = 0,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <MinecraftAvatar
      outfit="suit"
      skin="#e8ba94"
      hair="#dcdce4"
      hairLayer
      colors={{ torso: "#265947", arms: "#1e4738", legs: "#272b36" }}
      shoes="#2b211a"
      animation={animation}
      animDistance={animDistance}
      plantFeet={animation === "walk" || animation === "run"}
      face={face}
      lookAt={lookAt}
      blink
      time={time}
      head={
        <group>
          {/* Crisp white mustache + Mayor top hat with gold band */}
          <Block position={[0, -0.055, 0.275]} size={[0.26, 0.065, 0.048]} color="#f2f4f8" />
          <Block position={[0, 0.27, 0]} size={[0.68, 0.06, 0.68]} color="#4d311c" />
          <Block position={[0, 0.34, 0]} size={[0.5, 0.07, 0.5]} color="#f2c438" />
          <Block position={[0, 0.48, 0]} size={[0.46, 0.24, 0.46]} color="#5c3a21" />
        </group>
      }
      torso={
        <Block position={[0, 0.16, 0.14]} size={[0.24, 0.06, 0.03]} color="#ffd24c" />
      }
    />
  </group>
);

/** Blacksmith Holt: soot-aproned veteran smith with bushy dark eyebrows, leather apron & rolled sleeves! */
export const BlacksmithHolt: React.FC<{
  position?: Vec3;
  rotationY?: number;
  animation?: AnimName;
  arms?: AnimName;
  animDistance?: number;
  face?: FaceName;
  lookAt?: Vec3;
  time?: number;
  carry?: React.ReactNode;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  arms,
  animDistance,
  face = "angry",
  lookAt,
  time = 0,
  carry,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <MinecraftAvatar
      outfit="tee"
      skin="#dba984"
      hair="#2c2420"
      hairLayer
      colors={{ torso: "#4c4e56", arms: "#dba984", legs: "#30333b" }}
      shoes="#2b211a"
      animation={animation}
      arms={arms}
      animDistance={animDistance}
      plantFeet={animation === "walk" || animation === "run"}
      face={face}
      lookAt={lookAt}
      blink
      time={time}
      head={
        <group>
          <Block position={[-0.1, 0.095, 0.268]} size={[0.13, 0.042, 0.032]} color="#261f1b" />
          <Block position={[0.1, 0.095, 0.268]} size={[0.13, 0.042, 0.032]} color="#261f1b" />
          <Block position={[0, -0.11, 0.262]} size={[0.28, 0.1, 0.045]} color="#322a25" />
        </group>
      }
      torso={
        <group>
          {/* Heavy brown leather blacksmith apron */}
          <Block position={[0, -0.02, 0.138]} size={[0.42, 0.56, 0.04]} color="#5c3920" />
          <Block position={[0, 0.08, 0.162]} size={[0.44, 0.06, 0.03]} color="#3a2313" />
        </group>
      }
    />
    {carry ? <group position={[0.38, 0.94, 0.36]}>{carry}</group> : null}
  </group>
);

// ----------------------------------------------------------------------------- Organic Squash-and-Stretch Slime!

/**
 * Translucent glossy 3D Minecraft Slime with TRUE squash-and-stretch parabolic bounce physics!
 * Compresses organically on floor contact, stretches on launch, and shows distinct emotional eyes.
 */
export const SlimeCube: React.FC<{
  position?: Vec3;
  rotationY?: number;
  size?: number;
  hopHeight?: number;
  hopSpeed?: number;
  phase?: number;
  time?: number;
  mood?: "happy" | "curious" | "angry" | "sleepy";
  squish?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  size = 1.6,
  hopHeight = 0.45,
  hopSpeed = 3.2,
  phase = 0,
  time = 0,
  mood = "happy",
  squish = 0,
}) => {
  const cyc = ((time * hopSpeed + phase) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
  // First 72% of cycle is airborne parabolic arc; remaining 28% is grounded squash anticipation!
  const airFrac = 0.72;
  const u = cyc / (Math.PI * 2);
  let yOff = 0;
  let sy = 1;
  let sxz = 1;
  if (hopHeight > 0.001) {
    if (u < airFrac) {
      const p = u / airFrac; // 0..1
      const arc = 4 * p * (1 - p); // crisp parabola 0 -> 1 -> 0
      yOff = arc * hopHeight;
      const vel = Math.abs(1 - 2 * p); // high at launch/land, 0 at apex
      sy = 1 + vel * 0.18 - (1 - vel) * 0.05;
      sxz = 1 / Math.sqrt(sy);
    } else {
      const q = (u - airFrac) / (1 - airFrac); // 0..1 grounded squash
      const compress = Math.sin(q * Math.PI) * 0.24;
      sy = 1 - compress;
      sxz = 1 + compress * 0.65;
    }
  }
  if (squish > 0) {
    sy *= 1 - squish * 0.42;
    sxz *= 1 + squish * 0.35;
  }

  const h = size;
  const half = h / 2;
  const core = h * 0.68;

  return (
    <group position={[position[0], position[1] + yOff, position[2]]} rotation={[0, rotationY, 0]}>
      <group scale={[sxz, sy, sxz]}>
        {/* Bright solid inner slime core */}
        <mesh position={[0, half, 0]} castShadow receiveShadow>
          <boxGeometry args={[core, core, core]} />
          <meshStandardMaterial color="#67e639" emissive="#2a8a14" emissiveIntensity={0.22} roughness={0.35} />
        </mesh>
        {/* Translucent outer jelly gel cube */}
        <mesh position={[0, half, 0]}>
          <boxGeometry args={[h, h, h]} />
          <meshStandardMaterial
            color="#88ff54"
            transparent
            opacity={0.44}
            roughness={0.18}
            metalness={0.05}
            depthWrite={false}
          />
        </mesh>
        {/* Specular top gel shine highlight */}
        <Block position={[-h * 0.2, h * 0.88, h * 0.18]} size={[h * 0.26, h * 0.05, h * 0.22]} color="#d6ffc2" castShadow={false} />
        {/* Expressive dark-green pixel face inside the gel */}
        <group position={[0, half, core * 0.505]}>
          {/* Left & right eyes */}
          <Block position={[-h * 0.17, h * 0.06, 0]} size={[h * 0.13, mood === "sleepy" ? h * 0.05 : h * 0.13, h * 0.04]} color="#16420b" />
          <Block position={[h * 0.17, h * 0.06, 0]} size={[h * 0.13, mood === "sleepy" ? h * 0.05 : h * 0.13, h * 0.04]} color="#16420b" />
          {/* Eye glints when happy/curious */}
          {mood === "happy" || mood === "curious" ? (
            <>
              <Block position={[-h * 0.19, h * 0.09, 0.015]} size={[h * 0.04, h * 0.04, h * 0.02]} color="#c9ffae" castShadow={false} />
              <Block position={[h * 0.15, h * 0.09, 0.015]} size={[h * 0.04, h * 0.04, h * 0.02]} color="#c9ffae" castShadow={false} />
            </>
          ) : null}
          {/* Eyebrows when angry */}
          {mood === "angry" ? (
            <>
              <Block position={[-h * 0.17, h * 0.17, 0.01]} rotation={[0, 0, -0.32]} size={[h * 0.18, h * 0.05, h * 0.04]} color="#103307" />
              <Block position={[h * 0.17, h * 0.17, 0.01]} rotation={[0, 0, 0.32]} size={[h * 0.18, h * 0.05, h * 0.04]} color="#103307" />
            </>
          ) : null}
          {/* Mouth */}
          {mood === "happy" ? (
            <>
              <Block position={[0, -h * 0.12, 0]} size={[h * 0.2, h * 0.05, h * 0.04]} color="#16420b" />
              <Block position={[-h * 0.1, -h * 0.09, 0]} size={[h * 0.05, h * 0.05, h * 0.04]} color="#16420b" />
              <Block position={[h * 0.1, -h * 0.09, 0]} size={[h * 0.05, h * 0.05, h * 0.04]} color="#16420b" />
            </>
          ) : (
            <Block position={[h * 0.05, -h * 0.11, 0]} size={[h * 0.1, h * 0.09, h * 0.04]} color="#16420b" />
          )}
        </group>
      </group>
    </group>
  );
};

// ----------------------------------------------------------------------------- Bespoke Story Props

/** Crisp Red-Bordered "NO SLIME HITTING" wooden signpost (high visibility!) */
export const NoSlimeSign: React.FC<{ position?: Vec3; rotationY?: number; scale?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Vox kind="log" position={[0, 0.72, 0]} size={[0.16, 1.44, 0.16]} />
    <Block position={[0, 1.46, 0.04]} size={[1.18, 0.78, 0.1]} color="#d92b2b" />
    <Block position={[0, 1.46, 0.08]} size={[0.98, 0.6, 0.05]} color="#f8f5ec" />
    {/* Little green slime icon crossed out with bold crimson X */}
    <Block position={[0, 1.44, 0.115]} size={[0.3, 0.3, 0.04]} color="#6ee841" />
    <Block position={[0, 1.46, 0.145]} rotation={[0, 0, Math.PI / 4]} size={[0.62, 0.09, 0.03]} color="#d92b2b" />
    <Block position={[0, 1.46, 0.145]} rotation={[0, 0, -Math.PI / 4]} size={[0.62, 0.09, 0.03]} color="#d92b2b" />
  </group>
);

/** Wooden Broom held by Blacksmith Holt in the flashback */
export const WoodenBroom: React.FC<{ position?: Vec3; rotation?: Vec3 }> = ({
  position = [0, 0, 0],
  rotation = [0.5, 0, -0.2],
}) => (
  <group position={position} rotation={rotation}>
    <Block position={[0, 0.25, 0]} size={[0.07, 1.35, 0.07]} color="#855a34" />
    <Block position={[0, -0.45, 0]} size={[0.42, 0.12, 0.12]} color="#5c3d22" />
    <Block position={[0, -0.62, 0]} size={[0.46, 0.28, 0.14]} color="#d9b85c" />
  </group>
);

/** Holt's Scuffed Wooden Sword (with glowing green slime scuffs along the oak blade!) */
export const WoodenSword: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number; scuffed?: boolean }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
  scuffed = true,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, -0.24, 0]} size={[0.1, 0.1, 0.08]} color="#4d321c" />
    <Block position={[0, -0.1, 0]} size={[0.07, 0.2, 0.07]} color="#6b4423" />
    <Block position={[0, 0.04, 0]} size={[0.34, 0.09, 0.08]} color="#7a512d" />
    <Block position={[0, 0.38, 0]} size={[0.13, 0.64, 0.06]} color="#b0824a" />
    {scuffed ? (
      <>
        <Block position={[0.02, 0.28, 0.035]} size={[0.09, 0.12, 0.02]} color="#6ee841" emissive="#32a818" emissiveIntensity={0.4} />
        <Block position={[-0.02, 0.52, 0.035]} size={[0.08, 0.14, 0.02]} color="#7dff4d" emissive="#32a818" emissiveIntensity={0.4} />
      </>
    ) : null}
  </group>
);

/** Minecraft Iron Water Bucket (empty or gleaming blue water inside!) */
export const IronBucket: React.FC<{ position?: Vec3; full?: boolean; scale?: number }> = ({
  position = [0, 0, 0],
  full = false,
  scale = 1,
}) => (
  <group position={position} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.28, 0.3, 0.28]} color="#b8c0c8" metalness={0.35} roughness={0.35} />
    <Block position={[0, 0.16, 0]} size={[0.22, 0.04, 0.22]} color={full ? "#2ea8ff" : "#3a3f47"} emissive={full ? "#1c7ad6" : "#000000"} emissiveIntensity={full ? 0.45 : 0} />
  </group>
);

/** Bright Orange Minecraft Carrot tossed by Holt to his tiny slime */
export const OrangeCarrot: React.FC<{ position?: Vec3; rotation?: Vec3; scale?: number }> = ({
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.34, 0.12, 0.12]} color="#ff821c" emissive="#d95800" emissiveIntensity={0.22} />
    <Block position={[-0.18, 0, 0]} size={[0.1, 0.08, 0.08]} color="#ffa245" />
    <Block position={[0.2, 0.04, 0]} size={[0.12, 0.14, 0.12]} color="#3da82d" />
  </group>
);

/** Detailed Wooden School Bench */
export const SchoolBench: React.FC<{ position?: Vec3; rotationY?: number }> = ({
  position = [0, 0, 0],
  rotationY = 0,
}) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    <Vox kind="darkPlanks" position={[-0.85, 0.25, 0]} size={[0.16, 0.5, 0.56]} />
    <Vox kind="darkPlanks" position={[0.85, 0.25, 0]} size={[0.16, 0.5, 0.56]} />
    <Vox kind="planks" position={[0, 0.54, 0]} size={[2.1, 0.1, 0.62]} />
    <Vox kind="planks" position={[0, 0.92, -0.26]} size={[2.1, 0.36, 0.1]} />
  </group>
);

/** Stack of Striped Green Minecraft Melons (with `squashed` morph when a slime lands splat!) */
export const MelonStack: React.FC<{ position?: Vec3; squashed?: number }> = ({
  position = [0, 0, 0],
  squashed = 0,
}) => {
  const s = clamp01(squashed);
  const items: Vec3[] = [
    [-0.55, 0.26, 0.2],
    [0, 0.26, 0.2],
    [0.55, 0.26, 0.2],
    [-0.28, 0.26, -0.32],
    [0.28, 0.26, -0.32],
    [0, 0.72, -0.05],
  ];
  return (
    <group position={position}>
      {items.map((p, i) => (
        <group
          key={i}
          position={[p[0] * (1 + s * 0.28), p[1] * (1 - s * 0.72) + s * 0.08, p[2] * (1 + s * 0.28)]}
          scale={[1 + s * 0.35, 1 - s * 0.72, 1 + s * 0.35]}
        >
          <Block position={[0, 0, 0]} size={[0.48, 0.48, 0.48]} color="#68a828" />
          <Block position={[0, 0, 0]} size={[0.5, 0.48, 0.14]} color="#3a6e18" />
          {s > 0.45 ? <Block position={[0, 0.25, 0]} size={[0.42, 0.06, 0.42]} color="#e63e45" /> : null}
        </group>
      ))}
    </group>
  );
};

/** Detailed Stone Village Water Well with Wooden Roof & Sparkling Blue Water Basin */
export const TownWell: React.FC<{ position?: Vec3 }> = ({ position = [0, 0, 0] }) => (
  <group position={position}>
    {/* Cobblestone basin walls */}
    <Vox kind="cobble" position={[0, 0.48, -0.95]} size={[2.2, 0.96, 0.35]} />
    <Vox kind="cobble" position={[0, 0.48, 0.95]} size={[2.2, 0.96, 0.35]} />
    <Vox kind="cobble" position={[-0.95, 0.48, 0]} size={[0.35, 0.96, 1.55]} />
    <Vox kind="cobble" position={[0.95, 0.48, 0]} size={[0.35, 0.96, 1.55]} />
    {/* Sparkling blue water surface */}
    <Block position={[0, 0.72, 0]} size={[1.55, 0.12, 1.55]} color="#2b95e8" emissive="#165ca8" emissiveIntensity={0.35} />
    {/* Four oak roof posts + pitched plank roof */}
    {[-0.92, 0.92].flatMap((px) =>
      [-0.92, 0.92].map((pz) => (
        <Vox key={`wp_${px}_${pz}`} kind="log" position={[px, 1.75, pz]} size={[0.24, 1.85, 0.24]} />
      )),
    )}
    <Vox kind="planks" position={[0, 2.72, 0]} size={[2.6, 0.22, 2.6]} />
    <Vox kind="darkPlanks" position={[0, 2.95, 0]} size={[1.8, 0.24, 1.8]} />
  </group>
);

/** Wooden Harvest Hay Wagon with REAL Animated Blocky Minecraft Voxel Flames (ZERO ugly white/yellow Glow spheres!) */
export const HayWagon: React.FC<{
  position?: Vec3;
  rotationY?: number;
  fire?: number; // 0 = dry hay, 0..1 = roaring blocky orange/yellow voxel flames!
  time?: number;
}> = ({ position = [0, 0, 0], rotationY = 0, fire = 0, time = 0 }) => {
  const f = clamp01(fire);
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      {/* Wooden cart wheels */}
      {[-1.05, 1.05].flatMap((wx) =>
        [-0.78, 0.78].map((wz) => (
          <Block key={`w_${wx}_${wz}`} position={[wx, 0.36, wz]} size={[0.16, 0.72, 0.72]} color="#4d311c" />
        )),
      )}
      {/* Wooden wagon bed & side slats */}
      <Vox kind="planks" position={[0, 0.56, 0]} size={[2.5, 0.18, 1.45]} />
      <Vox kind="darkPlanks" position={[0, 0.92, -0.68]} size={[2.5, 0.55, 0.12]} />
      <Vox kind="darkPlanks" position={[0, 0.92, 0.68]} size={[2.5, 0.55, 0.12]} />
      {/* Golden straw hay bales piled high */}
      <Block position={[-0.55, 1.05, 0]} size={[0.92, 0.82, 1.15]} color="#d9b438" />
      <Block position={[0.55, 1.05, 0]} size={[0.92, 0.82, 1.15]} color="#c9a22c" />
      <Block position={[0, 1.56, 0]} size={[1.1, 0.62, 0.95]} color="#e3c044" />
      {/* Red hay-bale twine stripes */}
      <Block position={[-0.55, 1.05, 0]} size={[0.95, 0.08, 1.18]} color="#b8382c" />
      <Block position={[0.55, 1.05, 0]} size={[0.95, 0.08, 1.18]} color="#b8382c" />
      {/* Real flickering blocky voxel flames (NEVER a screen-blocking white blob!) */}
      {f > 0.02 ? (
        <group position={[0, 1.75, 0]}>
          {[-0.68, -0.22, 0.24, 0.68].map((fx, i) => {
            const flicker = 0.75 + 0.35 * Math.sin(time * (11 + i * 2.7) + i * 1.9);
            const flameH = (0.65 + (i % 2) * 0.45) * f * flicker;
            return (
              <group key={i} position={[fx, flameH * 0.5, (i % 2 === 0 ? 1 : -1) * 0.18]}>
                <Block position={[0, 0, 0]} size={[0.34, flameH, 0.34]} color="#ff6214" emissive="#ff4800" emissiveIntensity={1.6} />
                <Block position={[0, flameH * 0.15, 0]} size={[0.2, flameH * 0.7, 0.2]} color="#ffd438" emissive="#ffaa00" emissiveIntensity={1.8} />
              </group>
            );
          })}
          <Smoke position={[0, 0.9 + f * 0.8, 0]} color="#42424a" />
          <pointLight position={[0, 1.2, 0.6]} color="#ff8533" intensity={8 * f} distance={14} decay={1.6} />
        </group>
      ) : null}
    </group>
  );
};
