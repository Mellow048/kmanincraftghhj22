import React from "react";
import * as THREE from "three";
import { useMcFrame } from "./mcTime";

type V3 = [number, number, number];

export type SoulFlameSpec = {
  /** Follow an actor automatically by id, or anchor at static world coordinates */
  actor?: string;
  at?: V3;
  /** Offset from actor root (default [0, 1.15, 0.28] = floating brightly at chest height in front of shirt) */
  offset?: V3;
  /** Keyframed [frame, intensity 0..1] (0 = dead ash grey ember, 1 = bright blazing golden/cyan soul flame) */
  glow?: [number, number][];
  /** Keyframed uniform scale */
  scale?: [number, number][];
  /** Core & outer flame colors */
  color?: string;
  deadColor?: string;
  /** Frame when point light sparks brightest */
  light?: boolean;
};

export type TetherSpec = {
  /** Connect two actors dynamically (or fixed world points) with glowing pixel chain links */
  fromActor?: string;
  toActor?: string;
  from?: V3;
  to?: V3;
  yOffset?: number;
  links?: number;
  color?: string;
  glow?: [number, number][];
};

export type WallClockSpec = {
  /** Center position of the clock dial mounted on a tower wall */
  at: V3;
  /** Yaw degrees (0 = facing +Z) */
  facing?: number;
  /** Outer diameter in blocks (default 2.4) */
  size?: number;
  /** Hour hand value (e.g. 11.33 for 11:20, 12.0 for 12:00) or [frame, hour] keys */
  hour: number | [number, number][];
  /** Minute hand value (0..60) or [frame, minute] keys */
  minute: number | [number, number][];
};

const evalKeys = (keys: [number, number][] | undefined, frame: number, fallback: number): number => {
  if (!keys?.length) return fallback;
  if (frame <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [f0, v0] = keys[i - 1], [f1, v1] = keys[i];
    if (frame <= f1) {
      const t = Math.max(0, Math.min(1, (frame - f0) / Math.max(1, f1 - f0)));
      return v0 + (v1 - v0) * (t * t * (3 - 2 * t));
    }
  }
  return keys[keys.length - 1][1];
};

const SoulFlameUnit: React.FC<{ spec: SoulFlameSpec; actorAt: (id: string, f: number) => V3 | null }> = ({ spec, actorAt }) => {
  const frame = useMcFrame();
  const base = spec.actor ? actorAt(spec.actor, frame) : spec.at ?? [0, 0, 0];
  if (!base) return null;
  const off = spec.offset ?? [0, 1.18, 0.24];
  const g = Math.max(0, Math.min(1, evalKeys(spec.glow, frame, 1)));
  const sBase = spec.scale ? evalKeys(spec.scale, frame, 1) : 0.45 + 0.65 * g;
  const flicker = 1 + Math.sin(frame * 0.45 + base[0] * 3.1) * 0.08 * g;
  const bob = Math.sin(frame * 0.16 + base[2]) * 0.035;
  const col = new THREE.Color(spec.deadColor ?? "#4a4e58").lerp(new THREE.Color(spec.color ?? "#ff79b0"), g);
  const coreCol = new THREE.Color("#6e7380").lerp(new THREE.Color("#fff5a8"), g);

  return (
    <group position={[base[0] + off[0], base[1] + off[1] + bob, base[2] + off[2]]} scale={sBase * flicker}>
      {/* Glowing diamond core */}
      <mesh rotation={[0, frame * 0.08, Math.PI / 4]}>
        <boxGeometry args={[0.20, 0.20, 0.20]} />
        <meshBasicMaterial color={coreCol} toneMapped={false} />
      </mesh>
      {/* Outer pixel flame aura */}
      {g > 0.08 && (
        <mesh rotation={[0, -frame * 0.05, 0]}>
          <boxGeometry args={[0.30, 0.34, 0.30]} />
          <meshBasicMaterial color={col} transparent opacity={0.42 * g} toneMapped={false} depthWrite={false} />
        </mesh>
      )}
      {spec.light && g > 0.15 && (
        <pointLight color={col} intensity={1.3 * g} distance={4.2} decay={1.7} />
      )}
    </group>
  );
};

const TetherUnit: React.FC<{ spec: TetherSpec; actorAt: (id: string, f: number) => V3 | null }> = ({ spec, actorAt }) => {
  const frame = useMcFrame();
  const a = spec.fromActor ? actorAt(spec.fromActor, frame) : spec.from ?? null;
  const b = spec.toActor ? actorAt(spec.toActor, frame) : spec.to ?? null;
  if (!a || !b) return null;
  const g = Math.max(0, Math.min(1, evalKeys(spec.glow, frame, 1)));
  if (g <= 0.02) return null;

  const yOff = spec.yOffset ?? 1.15;
  const n = spec.links ?? 10;
  const col = spec.color ?? "#ff70b8";
  const pts: V3[] = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n;
    const sag = Math.sin(t * Math.PI) * 0.16;
    pts.push([
      a[0] + (b[0] - a[0]) * t,
      a[1] + (b[1] - a[1]) * t + yOff - sag,
      a[2] + (b[2] - a[2]) * t,
    ]);
  }

  return (
    <group>
      {pts.map((p, i) => (
        <mesh key={i} position={p} rotation={[0, (i % 2) * 0.8 + frame * 0.06, 0]}>
          <boxGeometry args={[0.11, 0.09, 0.11]} />
          <meshBasicMaterial color={col} transparent opacity={0.85 * g} toneMapped={false} />
        </mesh>
      ))}
    </group>
  );
};

const WallClockUnit: React.FC<{ spec: WallClockSpec }> = ({ spec }) => {
  const frame = useMcFrame();
  const sz = spec.size ?? 2.3;
  const yaw = ((spec.facing ?? 0) * Math.PI) / 180;
  const hr = typeof spec.hour === "number" ? spec.hour : evalKeys(spec.hour, frame, 11.9);
  const mn = typeof spec.minute === "number" ? spec.minute : evalKeys(spec.minute, frame, 55);
  const hrAng = -((hr % 12) / 12) * Math.PI * 2;
  const mnAng = -((mn % 60) / 60) * Math.PI * 2;

  return (
    <group position={spec.at} rotation={[0, yaw, 0]}>
      {/* Gold frame backing */}
      <mesh position={[0, 0, 0]} castShadow>
        <boxGeometry args={[sz, sz, 0.12]} />
        <meshStandardMaterial color="#e0b23c" roughness={0.35} />
      </mesh>
      {/* Cream clock face */}
      <mesh position={[0, 0, 0.07]}>
        <boxGeometry args={[sz * 0.82, sz * 0.82, 0.04]} />
        <meshBasicMaterial color="#fbf4dc" toneMapped={false} />
      </mesh>
      {/* 12 / 3 / 6 / 9 tick marks */}
      {[
        [0, sz * 0.34, 0.09, 0.20],
        [0, -sz * 0.34, 0.09, 0.20],
        [sz * 0.34, 0, 0.20, 0.09],
        [-sz * 0.34, 0, 0.20, 0.09],
      ].map(([tx, ty, tw, th], idx) => (
        <mesh key={idx} position={[tx, ty, 0.10]}>
          <boxGeometry args={[tw, th, 0.03]} />
          <meshBasicMaterial color="#252830" />
        </mesh>
      ))}
      {/* Hour hand */}
      <group position={[0, 0, 0.12]} rotation={[0, 0, hrAng]}>
        <mesh position={[0, sz * 0.14, 0]}>
          <boxGeometry args={[0.10, sz * 0.28, 0.04]} />
          <meshBasicMaterial color="#181a20" />
        </mesh>
      </group>
      {/* Minute hand */}
      <group position={[0, 0, 0.14]} rotation={[0, 0, mnAng]}>
        <mesh position={[0, sz * 0.21, 0]}>
          <boxGeometry args={[0.075, sz * 0.40, 0.04]} />
          <meshBasicMaterial color="#181a20" />
        </mesh>
      </group>
      {/* Center brass pin */}
      <mesh position={[0, 0, 0.16]}>
        <boxGeometry args={[0.14, 0.14, 0.05]} />
        <meshBasicMaterial color="#d49b24" />
      </mesh>
    </group>
  );
};

export const TownRuleProps: React.FC<{
  soulFlames?: SoulFlameSpec[];
  tethers?: TetherSpec[];
  wallClocks?: WallClockSpec[];
  actorAt: (id: string, f: number) => V3 | null;
}> = ({ soulFlames, tethers, wallClocks, actorAt }) => (
  <>
    {soulFlames?.map((s, i) => <SoulFlameUnit key={`sf-${i}`} spec={s} actorAt={actorAt} />)}
    {tethers?.map((t, i) => <TetherUnit key={`th-${i}`} spec={t} actorAt={actorAt} />)}
    {wallClocks?.map((c, i) => <WallClockUnit key={`wc-${i}`} spec={c} />)}
  </>
);
