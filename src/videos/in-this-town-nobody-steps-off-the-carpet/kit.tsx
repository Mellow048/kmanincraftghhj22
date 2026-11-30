import React from "react";
import {
  Fence,
  Hut,
  LampPost,
  Pillager,
  Pine,
  ROBE,
  Smoke,
  Villager,
} from "../../../Topics/InThisTown";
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
  Zone,
  cam,
  getPose,
  kneelPose,
  moveBetween,
  storyScene,
} from "../../engine";
import type { MinecraftAvatarProps, Pose, Timing, Vec3 } from "../../engine";
import { Puffs } from "../../../Topics/Shared";
import timingData from "./timing.json";

export {
  Block,
  Clouds,
  Dust,
  Fence,
  Glow,
  GodRay,
  Hut,
  LampPost,
  LightPool,
  Pillager,
  Pine,
  Puffs,
  ROBE,
  Sign,
  Smoke,
  SolidBox,
  Torch,
  Tree,
  Villager,
  Vox,
  Zone,
  cam,
  kneelPose,
  moveBetween,
  storyScene,
};
export type { Pose, Timing, Vec3 };

export const timing = timingData as Timing;

export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
export const ease = (x: number) => {
  const t = clamp01(x);
  return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
};
export const ramp = (t: number, start: number, end: number) => clamp01((t - start) / Math.max(0.001, end - start));
export const fastClock = (t: number, mult = 2.0, phase = 0) => t * mult + phase;
export const on = (base: Vec3, dx = 0, dy = 0, dz = 0): Vec3 => [base[0] + dx, base[1] + dy, base[2] + dz];
export const faceTo = (from: Vec3, to: Vec3) => Math.atan2(to[0] - from[0], to[2] - from[2]);
export const subActor = (key: string) => ({ key, center: [0, 0.95, 0] as Vec3, size: [0.65, 1.9, 0.55] as Vec3, body: [0.35, 1.9] as [number, number] });
export const subProp = (key: string, center: Vec3, size: Vec3) => ({ key, center, size });

export const PLACE = {
  town: [0, 0, 0] as Vec3,
  school: [0, 0, 100] as Vec3,
  hill: [0, 0, 200] as Vec3,
};

function mkPose(p: Partial<Pose>): Pose {
  return { ...getPose("idle", 0), ...p };
}

/** Athletic snowball throw pose (unified bodyPitch, torso bolted [0,0,0]!). */
export function throwSnowballPose(progress: number): Pose {
  const p = clamp01(progress);
  if (p < 0.45) {
    const u = ease(p / 0.45);
    return mkPose({
      bodyPitch: -0.14 * u,
      torso: [0, 0, 0],
      armR: [-2.65 * u, -0.18 * u, -0.14],
      armL: [-0.85 * u, 0.25 * u, 0.12],
    });
  }
  const u = ease((p - 0.45) / 0.55);
  return mkPose({
    bodyPitch: -0.14 + 0.34 * u,
    torso: [0, 0, 0],
    armR: [-2.65 + 1.95 * u, -0.18 + 0.28 * u, -0.12],
    armL: [-0.85 + 0.45 * u, 0.25, 0.12],
  });
}

/** Storyteller Hero — distinct cobalt-blue traveler hoodie with warm brown hair (pops against crimson red carpet!). */
export const Hero: React.FC<Partial<MinecraftAvatarProps>> = ({
  position = [0, 0, 0],
  rotationY = 0,
  animation = "idle",
  pose,
  face = "neutral",
  blink = true,
  ...rest
}) => (
  <MinecraftAvatar
    position={position}
    rotationY={rotationY}
    outfit="hoodie"
    skin="#f0c39e"
    hair="#4a2d18"
    hairLayer
    colors={{ torso: "#2c68b8", arms: "#2559a0", legs: "#33394a" }}
    shoes="#f5f1e6"
    animation={animation}
    pose={pose}
    plantFeet={!pose && (animation === "walk" || animation === "run" || animation === "creep")}
    face={face}
    blink={blink}
    {...rest}
  />
);

/** InThisTown Hero wearing thick fluffy White Wool-Wrapped Boots! */
export const WoolBootHero: React.FC<React.ComponentProps<typeof Hero> & { showBoots?: boolean }> = ({
  showBoots = true,
  position = [0, 0, 0],
  rotationY = 0,
  ...props
}) => {
  const isMoving = !props.pose && (props.animation === "walk" || props.animation === "run" || props.animation === "creep");
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Hero {...props} shoes={showBoots ? "#f6f3eb" : "#3a3532"} position={[0, 0, 0]} rotationY={0} />
      {showBoots && !isMoving ? (
        <group>
          <Block position={[-0.12, 0.13, 0.01]} size={[0.28, 0.22, 0.34]} color="#f6f3eb" />
          <Block position={[0.12, 0.13, 0.01]} size={[0.28, 0.22, 0.34]} color="#f6f3eb" />
          <Block position={[-0.12, 0.25, 0.01]} size={[0.3, 0.06, 0.36]} color="#e5ded0" />
          <Block position={[0.12, 0.25, 0.01]} size={[0.3, 0.06, 0.36]} color="#e5ded0" />
        </group>
      ) : null}
    </group>
  );
};

/**
 * 100% PURE `InThisTown` ARMORED IRON RAIDER (Built on native `<Pillager />` — ZERO ugly cyan Steve!).
 * Wears a gleaming riveted Iron Helmet + heavy clanging Iron Boots + authentic Pillager Crossbow!
 */
export const IronRaider: React.FC<{
  position?: Vec3;
  rotationY?: number;
  chief?: boolean;
  n?: number;
  walk?: number;
  crossbow?: boolean;
  armR?: number;
  armL?: number;
  talk?: number;
  cheer?: number;
  lean?: number;
  clangGlow?: number;
}> = ({
  position = [0, 0, 0],
  rotationY = 0,
  chief = false,
  n = 0,
  walk = 0,
  crossbow = true,
  armR,
  armL,
  talk = 0,
  cheer = 0,
  lean = 0,
  clangGlow = 0,
}) => {
  const s = chief ? 1.08 : 0.98;
  const g = clamp01(clangGlow);
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Pillager
        chief={chief}
        n={n}
        walk={walk}
        crossbow={crossbow}
        armR={armR}
        armL={armL}
        talk={talk}
        cheer={cheer}
        lean={lean}
        mad={1}
      />
      {/* Gleaming Forged Iron Helmet sitting cleanly on Pillager's brow (flashes bright white-gold on snowball CLANG!) */}
      <group position={[0, 1.56 * s, 0]} scale={s}>
        <Block
          position={[0, 0.19, 0]}
          size={[0.52, 0.22, 0.52]}
          color={g > 0.2 ? "#fff4c2" : "#b8c2cf"}
          emissive={g > 0.2 ? "#ffd84d" : "#222933"}
          emissiveIntensity={g > 0.2 ? 0.95 : 0.15}
          metalness={0.55}
          roughness={0.28}
        />
        <Block position={[-0.24, 0.04, 0]} size={[0.08, 0.24, 0.5]} color="#9ea8b8" metalness={0.5} roughness={0.3} />
        <Block position={[0.24, 0.04, 0]} size={[0.08, 0.24, 0.5]} color="#9ea8b8" metalness={0.5} roughness={0.3} />
        <Block position={[0, 0.04, -0.24]} size={[0.5, 0.24, 0.08]} color="#9ea8b8" metalness={0.5} roughness={0.3} />
        {/* Captain's crimson crest plume */}
        {chief ? (
          <>
            <Block position={[0, 0.36, 0]} size={[0.12, 0.18, 0.44]} color="#d92b2b" />
            <Block position={[0, 0.28, 0.25]} size={[0.38, 0.08, 0.08]} color="#f0c43a" />
          </>
        ) : null}
      </group>
      {/* Heavy Clanging Iron Sabatons / Boots */}
      <Block position={[-0.14 * s, 0.12, 0.02]} size={[0.24 * s, 0.24, 0.32 * s]} color="#9ca6b5" metalness={0.55} roughness={0.28} />
      <Block position={[0.14 * s, 0.12, 0.02]} size={[0.24 * s, 0.24, 0.32 * s]} color="#9ca6b5" metalness={0.55} roughness={0.28} />
    </group>
  );
};

/**
 * SCULPTED TOWERING BLIND GUARDIAN (`WardenGiant` — Deep Dark Sculk + Layered Cyan Soul Core + Twin Sweeping Horns!).
 * Smoothly supports rising out of well (`rise`), animated horn-snapping (`headYaw`), heart thump (`pulse`),
 * roar (`roar`), and gentle kneeling beside well rim (`kneel`)!
 */
export const WardenGiant: React.FC<{
  position: Vec3;
  rotationY?: number;
  rise?: number;
  headYaw?: number;
  pulse?: number;
  roar?: number;
  kneel?: number;
  stride?: number;
}> = ({
  position,
  rotationY = 0,
  rise = 1,
  headYaw = 0,
  pulse = 0,
  roar = 0,
  kneel = 0,
  stride = 0,
}) => {
  const r = clamp01(rise);
  const k = clamp01(kneel);
  const rr = clamp01(roar);
  const yOff = (1 - r) * -3.5 - k * 0.72;
  const heartGlow = 0.75 + Math.sin(pulse * 5.8) * 0.42 + rr * 0.85;
  const swing = Math.sin(stride * 3.8) * 0.32;
  const hornTwitch = Math.sin(pulse * 11) * 0.09 + rr * 0.28;

  return (
    <group position={[position[0], position[1] + yOff, position[2]]} rotation={[0, rotationY, 0]}>
      {/* Sturdy Deep-Sculk Legs */}
      <group position={[-0.44, 0.92, 0]} rotation={[k * 0.75 + swing * (1 - k), 0, 0]}>
        <Block position={[0, -0.46, 0]} size={[0.56, 0.96, 0.58]} color="#10252e" />
        <Block position={[0, -0.18, 0.3]} size={[0.38, 0.22, 0.06]} color="#1f6f80" emissive="#124e5c" emissiveIntensity={0.35} />
      </group>
      <group position={[0.44, 0.92, 0]} rotation={[k * 0.75 - swing * (1 - k), 0, 0]}>
        <Block position={[0, -0.46, 0]} size={[0.56, 0.96, 0.58]} color="#10252e" />
        <Block position={[0, -0.18, 0.3]} size={[0.38, 0.22, 0.06]} color="#1f6f80" emissive="#124e5c" emissiveIntensity={0.35} />
      </group>

      {/* Broad Sculpted Sculk Torso with Cream Bone Ribcage & Recessed Glowing Cyan Soul Core! */}
      <group position={[0, 1.9, 0]} rotation={[k * 0.34 - rr * 0.16, 0, 0]}>
        <Block position={[0, 0, 0]} size={[1.56, 1.48, 0.92]} color="#0d222c" />
        {/* Layered deep-teal sculk carapace shoulders & collar */}
        <Block position={[0, 0.58, 0.02]} size={[1.68, 0.34, 0.98]} color="#164252" />
        <Block position={[0, -0.58, 0.02]} size={[1.48, 0.26, 0.9]} color="#143a47" />
        {/* Recessed Multi-Layer Glowing Cyan Soul Heart */}
        <Block
          position={[0, 0.02, 0.44]}
          size={[0.82, 0.74, 0.1]}
          color="#17c7d9"
          emissive="#19e6ff"
          emissiveIntensity={heartGlow}
        />
        <Block
          position={[0, 0.02, 0.48]}
          size={[0.46, 0.44, 0.06]}
          color="#a8fbff"
          emissive="#64f4ff"
          emissiveIntensity={heartGlow * 1.2}
          castShadow={false}
        />
        {/* 3 Sculpted Ivory-Bone Rib Bars crossing over the glowing soul core */}
        {[-0.24, 0.02, 0.28].map((ry, i) => (
          <React.Fragment key={i}>
            <Block position={[-0.44, ry, 0.5]} size={[0.36, 0.12, 0.1]} color="#d8d1be" />
            <Block position={[0.44, ry, 0.5]} size={[0.36, 0.12, 0.1]} color="#d8d1be" />
          </React.Fragment>
        ))}

        {/* Articulated Massive Armored Arms */}
        <group position={[-1.08, 0.42, 0]} rotation={[-0.28 - rr * 1.45 - k * 0.75 - swing * (1 - k), 0, 0.1]}>
          <Block position={[0, -0.68, 0]} size={[0.52, 1.48, 0.56]} color="#133340" />
          <Block position={[0, -1.25, 0.04]} size={[0.56, 0.34, 0.6]} color="#d6ceb8" />
        </group>
        <group position={[1.08, 0.42, 0]} rotation={[-0.28 - rr * 1.45 - k * 0.75 + swing * (1 - k), 0, -0.1]}>
          <Block position={[0, -0.68, 0]} size={[0.52, 1.48, 0.56]} color="#133340" />
          <Block position={[0, -1.25, 0.04]} size={[0.56, 0.34, 0.6]} color="#d6ceb8" />
        </group>

        {/* Blind Warden Head + Sculpted Organic Twin Sweeping Acoustic Horns! */}
        <group position={[0, 1.15, 0.06]} rotation={[k * 0.24 - rr * 0.22, headYaw, 0]}>
          <Block position={[0, 0, 0]} size={[1.08, 0.88, 0.88]} color="#12313d" />
          <Block position={[0, 0.34, 0.04]} size={[0.96, 0.22, 0.86]} color="#d8d0bc" />
          {/* Dark cavernous mouth opening wider during ROAR */}
          <Block position={[0, -0.16, 0.44]} size={[0.58, 0.2 + rr * 0.24, 0.08]} color="#061217" />
          {/* Left Sweeping Curved Acoustic Horn */}
          <group position={[-0.64, 0.22, 0]} rotation={[0, 0, 0.32 + hornTwitch]}>
            <Block position={[0, 0.28, 0]} size={[0.2, 0.56, 0.16]} color="#23d6e8" emissive="#12a8b8" emissiveIntensity={0.68} />
            <Block position={[-0.14, 0.64, 0]} size={[0.28, 0.24, 0.16]} color="#7cf4ff" emissive="#2ae0f2" emissiveIntensity={0.85} />
          </group>
          {/* Right Sweeping Curved Acoustic Horn */}
          <group position={[0.64, 0.22, 0]} rotation={[0, 0, -0.32 - hornTwitch]}>
            <Block position={[0, 0.28, 0]} size={[0.2, 0.56, 0.16]} color="#23d6e8" emissive="#12a8b8" emissiveIntensity={0.68} />
            <Block position={[0.14, 0.64, 0]} size={[0.28, 0.24, 0.16]} color="#7cf4ff" emissive="#2ae0f2" emissiveIntensity={0.85} />
          </group>
        </group>
      </group>
    </group>
  );
};

/** Cute Village Chicken wearing Tiny White Wool Socks (`2.socks`)! */
export const WoolSockChicken: React.FC<{ position: Vec3; rotationY?: number; hop?: number }> = ({
  position,
  rotationY = 0,
  hop = 0,
}) => (
  <group position={[position[0], position[1] + Math.abs(Math.sin(hop * 6)) * 0.14, position[2]]} rotation={[0, rotationY, 0]}>
    <Block position={[0, 0.46, 0]} size={[0.38, 0.34, 0.48]} color="#f5f5f2" />
    <Block position={[0, 0.72, 0.22]} size={[0.24, 0.28, 0.24]} color="#f8f8f5" />
    <Block position={[0, 0.7, 0.38]} size={[0.14, 0.08, 0.14]} color="#e6a825" />
    <Block position={[0, 0.6, 0.34]} size={[0.09, 0.1, 0.08]} color="#d92b2b" />
    {/* Tiny fluffy white wool socks wrapped on both legs! */}
    <Block position={[-0.1, 0.14, 0]} size={[0.15, 0.24, 0.18]} color="#ffffff" />
    <Block position={[0.1, 0.14, 0]} size={[0.15, 0.24, 0.18]} color="#ffffff" />
  </group>
);

/** Expanding Glowing Blue Sculk Sound Ring radiating toward the Well! */
export const AcousticRing: React.FC<{ position: Vec3; progress?: number; maxRadius?: number }> = ({
  position,
  progress = 0.5,
  maxRadius = 2.6,
}) => {
  const p = clamp01(progress);
  const r = 0.45 + p * maxRadius;
  return (
    <group position={[position[0], position[1] + 0.08, position[2]]}>
      {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => {
        const a = (i / 8) * Math.PI * 2;
        return (
          <Block
            key={i}
            position={[Math.cos(a) * r, 0, Math.sin(a) * r]}
            rotation={[0, -a, 0]}
            size={[0.14, 0.09, 0.45 + p * 0.45]}
            color="#38ecff"
            emissive="#14c8e0"
            emissiveIntensity={1.15 * (1 - p * 0.6)}
            castShadow={false}
          />
        );
      })}
    </group>
  );
};

/** Snowball projectile + Cold Snow Block Trough beside the Well Rim. */
export const SnowballProp: React.FC<{ position: Vec3; scale?: number }> = ({ position, scale = 1 }) => (
  <group position={position} scale={scale}>
    <Block position={[0, 0, 0]} size={[0.24, 0.24, 0.24]} color="#f5fbff" emissive="#c2e8ff" emissiveIntensity={0.45} />
  </group>
);

/** Golden Bakery Bread Loaf prop (`1.baker` & `6.lunch`)! */
export const BreadLoaf: React.FC<{ position: Vec3; rotationY?: number; scale?: number }> = ({
  position,
  rotationY = 0,
  scale = 1,
}) => (
  <group position={position} rotation={[0, rotationY, 0]} scale={scale}>
    <Block position={[0, 0.1, 0]} size={[0.42, 0.2, 0.24]} color="#c97b2e" />
    <Block position={[0, 0.18, 0]} size={[0.36, 0.08, 0.2]} color="#e69e43" />
  </group>
);

/** Tiny Carved Wooden Toy Sword (`2.toy` & `6.sword`)! */
export const CarvedWoodSword: React.FC<{ position: Vec3; rotation?: Vec3; scale?: number }> = ({
  position,
  rotation = [0, 0, 0],
  scale = 1,
}) => (
  <group position={position} rotation={rotation} scale={scale}>
    <Block position={[0, 0.34, 0]} size={[0.1, 0.52, 0.06]} color="#c49558" />
    <Block position={[0, 0.06, 0]} size={[0.34, 0.09, 0.09]} color="#7a4c26" />
    <Block position={[0, -0.09, 0]} size={[0.09, 0.22, 0.08]} color="#593518" />
  </group>
);

/** Three Bright Glowing Blue Diamonds + Tiny Carved Wooden Sword Gift on Red Wool (`6.gift`, `6.sword`)! */
export const GuardianGiftPile: React.FC<{ position: Vec3; showSword?: boolean; spin?: number }> = ({
  position,
  showSword = true,
  spin = 0,
}) => (
  <group position={position}>
    {[
      [-0.36, 0.18, 0.12],
      [0, 0.22, -0.14],
      [0.36, 0.18, 0.12],
    ].map(([dx, dy, dz], i) => (
      <group key={i} position={[dx!, dy!, dz!]} rotation={[0, spin + i * 0.7, Math.PI / 4]}>
        <Block position={[0, 0, 0]} size={[0.24, 0.24, 0.14]} color="#3ef2ff" emissive="#12c4d9" emissiveIntensity={0.85} />
      </group>
    ))}
    {showSword ? (
      <CarvedWoodSword position={[0, 0.34, 0.16]} rotation={[Math.PI / 2 - 0.12, 0.3, 0.35]} scale={1.1} />
    ) : null}
  </group>
);

/**
 * Festive Colorful Village Bunting / Pennant Garland (from `nobody-hits-the-slimes` reference standard!).
 */
export const HarvestBunting: React.FC<{
  from: Vec3;
  to: Vec3;
  sag?: number;
  count?: number;
  seed?: number;
}> = ({ from, to, sag = 0.55, count = 11, seed = 0 }) => {
  const colors = ["#e83b3b", "#ffd238", "#ff8224", "#34cc5c", "#34a6ff", "#a855f7"];
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const dz = to[2] - from[2];
  const spanYaw = Math.atan2(dx, dz);
  const segCount = count + 1;
  return (
    <group>
      {Array.from({ length: segCount }, (_, i) => {
        const u0 = i / segCount;
        const u1 = (i + 1) / segCount;
        const um = (u0 + u1) * 0.5;
        const y0 = from[1] + dy * u0 - 4 * sag * u0 * (1 - u0);
        const y1 = from[1] + dy * u1 - 4 * sag * u1 * (1 - u1);
        const segHoriz = Math.hypot(dx, dz) / segCount;
        const segLen = Math.hypot(segHoriz, y1 - y0);
        const pitch = -Math.atan2(y1 - y0, segHoriz);
        return (
          <group key={`r_${i}`} position={[from[0] + dx * um, (y0 + y1) * 0.5, from[2] + dz * um]} rotation={[0, spanYaw, 0]}>
            <Block position={[0, 0, 0]} rotation={[pitch, 0, 0]} size={[0.055, 0.055, segLen + 0.03]} color="#4a311e" castShadow={false} />
          </group>
        );
      })}
      {Array.from({ length: count }, (_, i) => {
        const u = (i + 0.5) / count;
        const col = colors[(i + seed) % colors.length]!;
        return (
          <group key={`f_${i}`} position={[from[0] + dx * u, from[1] + dy * u - 4 * sag * u * (1 - u), from[2] + dz * u]} rotation={[0, spanYaw, 0]}>
            <Block position={[0, -0.09, 0]} size={[0.05, 0.14, 0.4]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
            <Block position={[0, -0.23, 0]} size={[0.05, 0.14, 0.28]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
            <Block position={[0, -0.37, 0]} size={[0.05, 0.14, 0.16]} color={col} emissive={col} emissiveIntensity={0.18} castShadow={false} />
          </group>
        );
      })}
    </group>
  );
};

/**
 * Authentic Brick Village Bakery with Striped Awning, Bread Display Window & Native Wooden "BAKERY" Sign!
 * (Matches `nobody-hits-the-slimes` village quality — ZERO cross-topic Explainer billboards!)
 */
export const VillageBakery: React.FC<{ position?: Vec3; night?: boolean }> = ({
  position = [0, 0, 0],
  night = false,
}) => (
  <group position={position}>
    <Vox kind="cobble" position={[0, 0.45, 0]} size={[4.0, 0.9, 5.8]} />
    <Vox kind="bricks" tint="#c2644e" position={[0, 2.3, 0]} size={[4.0, 2.8, 5.8]} />
    {[-1.95, 1.95].flatMap((tx) =>
      [-2.85, 2.85].map((tz) => (
        <Vox key={`t_${tx}_${tz}`} kind="log" position={[tx, 1.9, tz]} size={[0.26, 3.8, 0.26]} />
      )),
    )}
    <Vox kind="darkPlanks" position={[0, 3.9, 0]} size={[4.6, 0.38, 6.4]} />
    <Vox kind="darkPlanks" position={[0, 4.32, 0]} size={[3.6, 0.46, 5.8]} />
    <Vox kind="bricks" tint="#9e4d3c" position={[-0.8, 5.0, -1.6]} size={[0.9, 1.4, 0.9]} />
    <Smoke position={[-0.8, 5.8, -1.6]} color="#d8d4cc" />
    {/* Oak Bakery Door */}
    <group position={[2.02, 0, 0]}>
      <Vox kind="stoneBrick" position={[0.28, 0.08, 0]} size={[0.6, 0.16, 1.55]} />
      <Block position={[0.04, 1.12, -0.62]} size={[0.16, 2.24, 0.14]} color="#4a2e1a" />
      <Block position={[0.04, 1.12, 0.62]} size={[0.16, 2.24, 0.14]} color="#4a2e1a" />
      <Block position={[0.04, 2.22, 0]} size={[0.18, 0.16, 1.38]} color="#4a2e1a" />
      <Block position={[0.02, 1.08, 0]} size={[0.09, 2.12, 1.1]} color="#8f6034" />
      <Block position={[0.07, 1.58, -0.22]} size={[0.03, 0.32, 0.26]} color="#ffe599" emissive="#ffb84d" emissiveIntensity={night ? 0.9 : 0.45} />
      <Block position={[0.07, 1.58, 0.22]} size={[0.03, 0.32, 0.26]} color="#ffe599" emissive="#ffb84d" emissiveIntensity={night ? 0.9 : 0.45} />
      <Block position={[0.08, 1.02, 0.38]} size={[0.06, 0.14, 0.09]} color="#ffd24c" metalness={0.5} roughness={0.25} />
    </group>
    {/* Glowing Bread Display Window */}
    <group position={[2.03, 1.45, 1.75]}>
      <Block position={[0, 0, 0]} size={[0.12, 1.15, 1.45]} color="#4a2e1a" />
      <Block position={[0.04, 0, 0]} size={[0.06, 0.92, 1.2]} color="#ffe9b0" emissive="#ffbe55" emissiveIntensity={night ? 0.95 : 0.4} />
      <Vox kind="planks" position={[0.24, -0.58, 0]} size={[0.45, 0.12, 1.45]} />
      <Block position={[0.24, -0.44, -0.28]} size={[0.24, 0.16, 0.42]} color="#d98b32" />
      <Block position={[0.24, -0.44, 0.28]} size={[0.24, 0.16, 0.42]} color="#e69a3c" />
    </group>
    {/* Striped Red & Cream Awning */}
    <group position={[2.52, 2.52, 0.25]} rotation={[0, 0, -0.22]}>
      {[-2.0, -1.35, -0.7, -0.05, 0.6, 1.25, 1.9].map((az, i) => (
        <Block key={i} position={[0, 0, az]} size={[1.15, 0.12, 0.64]} color={i % 2 === 0 ? "#d9342b" : "#faf3e0"} />
      ))}
    </group>
    <Sign position={[2.12, 3.3, 0.0]} rotationY={Math.PI / 2} title="BAKERY" />
  </group>
);
