import React from "react";
import * as THREE from "three";
import { useMcFrame } from "./mcTime";

export type BrainPropSpec = {
  /** World center base point where the 3D voxel brain hovers */
  at: [number, number, number];
  /** Yaw in degrees (0 faces +z toward camera) */
  facing?: number;
  /** Uniform scale multiplier (default 1.0 -> ~1.35 blocks wide) */
  scale?: number;
  /** Optional [frame, 0..1] keys driving heartbeat pulse scale & ridge glow */
  pulse?: [number, number][];
  /** Optional [frame, 0..1] keys lighting bright neural alert flash + halo ring */
  alert?: [number, number][];
};

export type MuscleGateSpec = {
  /** Bottom-center world base directly in front of a doorway (e.g. [-14.5, 0, 5.08]) */
  at: [number, number, number];
  /** Yaw in degrees (0 faces +z toward camera) */
  facing?: number;
  /** Opening width in blocks (default 1.05) */
  w?: number;
  /** Opening height in blocks (default 2.05) */
  h?: number;
  /** [frame, 0..1] constriction: 0 = relaxed wide pink ring, 1 = angry crimson clenched & locked */
  squeeze?: [number, number][];
};

export type StretchPouchSpec = {
  /** Bottom-center base point of flexible storage pouch + ascending nerve cord */
  at: [number, number, number];
  /** Yaw in degrees (0 faces +z toward camera) */
  facing?: number;
  /** [frame, 0..1] pouch fill bulge amount (expands sides/front & stacks waste cubes inside) */
  fill?: [number, number][];
  /** World endpoint [x, y, z] of a BrainProp center to shoot a glowing nerve pulse toward */
  target?: [number, number, number];
  /** [frame, 0..1] progress (0..1) of nerve pulse orb racing along nerve cord to target */
  ping?: [number, number][];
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

const BrainUnit: React.FC<{ spec: BrainPropSpec }> = ({ spec }) => {
  const frame = useMcFrame();
  const yaw = ((spec.facing ?? 0) * Math.PI) / 180;
  const pulseK = evalKeys(spec.pulse, frame, 0);
  const alertK = evalKeys(spec.alert, frame, 0);
  const bob = Math.sin(frame * 0.14) * 0.05;
  const beat = 1 + pulseK * 0.14 * (0.65 + 0.35 * Math.sin(frame * 0.55));
  const sc = (spec.scale ?? 1.0) * beat;

  const lobeColor = alertK > 0.3 ? "#ff8fb8" : "#f48fb1";
  const ridgeColor = alertK > 0.3 ? "#ff4d88" : "#d95b88";
  const glowIntensity = 0.2 + alertK * 1.4 + pulseK * 0.8;

  return (
    <group position={[spec.at[0], spec.at[1] + bob, spec.at[2]]} rotation={[0, yaw, 0]} scale={sc}>
      {/* Left + Right folded cerebral hemispheres */}
      {[-0.27, 0.27].map((hx, idx) => (
        <group key={idx} position={[hx, 0.36, 0]}>
          <mesh castShadow receiveShadow>
            <boxGeometry args={[0.46, 0.52, 0.72]} />
            <meshStandardMaterial color={lobeColor} emissive="#ff3b7f" emissiveIntensity={glowIntensity * 0.22} roughness={0.55} />
          </mesh>
          {/* Gyri / voxel folds along top and front */}
          <mesh position={[0, 0.27, 0.04]} castShadow>
            <boxGeometry args={[0.34, 0.10, 0.56]} />
            <meshStandardMaterial color={lobeColor} emissive="#ff5294" emissiveIntensity={glowIntensity * 0.28} roughness={0.5} />
          </mesh>
          <mesh position={[idx === 0 ? -0.18 : 0.18, 0.06, 0.10]}>
            <boxGeometry args={[0.14, 0.12, 0.44]} />
            <meshStandardMaterial color={ridgeColor} emissive="#ff70a6" emissiveIntensity={glowIntensity * 0.35} roughness={0.6} />
          </mesh>
          <mesh position={[0, -0.02, 0.37]}>
            <boxGeometry args={[0.32, 0.32, 0.08]} />
            <meshStandardMaterial color={lobeColor} roughness={0.55} />
          </mesh>
        </group>
      ))}

      {/* Corpus callosum bridge + glowing neural core stripe */}
      <mesh position={[0, 0.36, 0]}>
        <boxGeometry args={[0.12, 0.38, 0.54]} />
        <meshBasicMaterial color={alertK > 0.2 ? "#fff078" : "#ffb6d0"} toneMapped={false} />
      </mesh>

      {/* Cerebellum & Brainstem */}
      <mesh position={[0, 0.08, -0.22]} castShadow>
        <boxGeometry args={[0.56, 0.22, 0.30]} />
        <meshStandardMaterial color="#c95b84" roughness={0.6} />
      </mesh>
      <mesh position={[0, -0.10, -0.14]} castShadow>
        <boxGeometry args={[0.20, 0.24, 0.20]} />
        <meshStandardMaterial color="#b84c75" roughness={0.65} />
      </mesh>

      {/* Glowing neural alert halo when brain fires */}
      {(alertK > 0.05 || pulseK > 0.2) && (
        <>
          <mesh position={[0, 0.38, 0]}>
            <torusGeometry args={[0.72 + Math.sin(frame * 0.45) * 0.06, 0.045, 8, 24]} />
            <meshBasicMaterial color="#ffe047" transparent opacity={Math.min(0.9, alertK * 0.85 + pulseK * 0.45)} toneMapped={false} />
          </mesh>
          <pointLight position={[0, 0.35, 0.55]} color="#ff7ab8" intensity={glowIntensity * 1.1} distance={4.5} decay={1.6} />
        </>
      )}
    </group>
  );
};

const MuscleGateUnit: React.FC<{ spec: MuscleGateSpec }> = ({ spec }) => {
  const frame = useMcFrame();
  const yaw = ((spec.facing ?? 0) * Math.PI) / 180;
  const sq = Math.max(0, Math.min(1, evalKeys(spec.squeeze, frame, 0)));
  const w = spec.w ?? 1.05;
  const h = spec.h ?? 2.05;

  // Color shifts smoothly from relaxed coral-pink to tense crimson as squeeze goes 0 -> 1
  const cMain = new THREE.Color("#e97482").lerp(new THREE.Color("#b81d2c"), sq);
  const cBand = new THREE.Color("#f5a3ad").lerp(new THREE.Color("#ff4757"), sq);
  const cDark = new THREE.Color("#b94754").lerp(new THREE.Color("#7a0b16"), sq);

  // Relaxed: cheeks stand clear outside the door (gap = w/2 + 0.22); Clenched: slam inward to clamp shut!
  const sideX = w * 0.52 + 0.16 - sq * 0.34;
  const sideThick = 0.22 + sq * 0.18;
  const barDrop = sq * 0.26;
  const clampBarLen = sq * (w * 0.96);

  return (
    <group position={spec.at} rotation={[0, yaw, 0]}>
      {/* Left + Right vertical striated sphincter muscle walls */}
      {[-1, 1].map((s) => (
        <group key={s} position={[s * sideX, h * 0.5, 0]}>
          <mesh castShadow receiveShadow>
            <boxGeometry args={[sideThick, h + 0.12, 0.34]} />
            <meshStandardMaterial color={cMain} roughness={0.62} />
          </mesh>
          {[0.25, 0.55, 0.85, 1.15, 1.45, 1.75].map((yy, bi) => (
            <mesh key={bi} position={[0, yy - h * 0.5, 0.175]}>
              <boxGeometry args={[sideThick * 0.88, 0.10, 0.03]} />
              <meshStandardMaterial color={bi % 2 === 0 ? cBand : cDark} roughness={0.5} />
            </mesh>
          ))}
        </group>
      ))}

      {/* Upper muscular lintel arch */}
      <mesh position={[0, h + 0.14 - barDrop * 0.5, 0]} castShadow receiveShadow>
        <boxGeometry args={[w + 0.68, 0.32 + sq * 0.14, 0.36]} />
        <meshStandardMaterial color={cMain} roughness={0.58} />
      </mesh>
      {[-0.36, 0, 0.36].map((bx, i) => (
        <mesh key={i} position={[bx, h + 0.14 - barDrop * 0.5, 0.185]}>
          <boxGeometry args={[0.24, 0.24, 0.03]} />
          <meshStandardMaterial color={cBand} roughness={0.5} />
        </mesh>
      ))}

      {/* Dynamic criss-cross glowing crimson lock/clamp bars visible when sphincter clenches! */}
      {sq > 0.22 && (
        <group position={[0, h * 0.48, 0.22]}>
          <mesh rotation={[0, 0, 0.32]}>
            <boxGeometry args={[clampBarLen, 0.14, 0.08]} />
            <meshBasicMaterial color="#ff3b4e" toneMapped={false} />
          </mesh>
          <mesh rotation={[0, 0, -0.32]}>
            <boxGeometry args={[clampBarLen, 0.14, 0.08]} />
            <meshBasicMaterial color="#ff3b4e" toneMapped={false} />
          </mesh>
        </group>
      )}
    </group>
  );
};

const StretchPouchUnit: React.FC<{ spec: StretchPouchSpec }> = ({ spec }) => {
  const frame = useMcFrame();
  const yaw = ((spec.facing ?? 0) * Math.PI) / 180;
  const fill = Math.max(0, Math.min(1, evalKeys(spec.fill, frame, 0)));
  const ping = Math.max(0, Math.min(1, evalKeys(spec.ping, frame, 0)));

  const sx = 1.0 + fill * 0.48;
  const sy = 0.85 + fill * 0.32;
  const sz = 1.0 + fill * 0.42;
  const wallCol = new THREE.Color("#f497ad").lerp(new THREE.Color("#e84c73"), fill);

  // Nerve impulse orb world-space interpolation from pouch top -> brain center
  const startW: [number, number, number] = [spec.at[0], spec.at[1] + 1.55, spec.at[2]];
  const endW = spec.target ?? [spec.at[0] + 4.0, spec.at[1] + 3.0, spec.at[2]];
  const midW: [number, number, number] = [startW[0], endW[1] + 0.25, (startW[2] + endW[2]) * 0.5];

  const nervePos = (t: number): [number, number, number] => {
    if (t < 0.45) {
      const u = t / 0.45;
      return [
        startW[0] + (midW[0] - startW[0]) * u,
        startW[1] + (midW[1] - startW[1]) * u,
        startW[2] + (midW[2] - startW[2]) * u,
      ];
    }
    const u = (t - 0.45) / 0.55;
    return [
      midW[0] + (endW[0] - midW[0]) * u,
      midW[1] + (endW[1] - midW[1]) * u,
      midW[2] + (endW[2] - midW[2]) * u,
    ];
  };

  const orb = ping > 0.02 && ping < 0.99 ? nervePos(ping) : null;

  return (
    <>
      <group position={spec.at} rotation={[0, yaw, 0]}>
        {/* Elastic curved muscular tube housing the chest */}
        <group position={[0, 0.72, 0]} scale={[sx, sy, sz]}>
          <mesh position={[-0.74, 0, 0]} castShadow receiveShadow>
            <boxGeometry args={[0.20, 1.38, 1.24]} />
            <meshStandardMaterial color={wallCol} roughness={0.58} />
          </mesh>
          <mesh position={[0.74, 0, 0]} castShadow receiveShadow>
            <boxGeometry args={[0.20, 1.38, 1.24]} />
            <meshStandardMaterial color={wallCol} roughness={0.58} />
          </mesh>
          <mesh position={[0, 0.72, 0]} castShadow>
            <boxGeometry args={[1.64, 0.20, 1.24]} />
            <meshStandardMaterial color={wallCol} roughness={0.55} />
          </mesh>
          {/* Stretchy elastic rib bands around pouch */}
          {[-0.45, 0.45].map((rz, idx) => (
            <mesh key={idx} position={[0, 0.05, rz]}>
              <boxGeometry args={[1.70, 0.16, 0.14]} />
              <meshStandardMaterial color="#ffd1dc" roughness={0.45} />
            </mesh>
          ))}
        </group>

        {/* Visible brown waste stack rising inside pouch as fill increases */}
        {fill > 0.12 && (
          <mesh position={[0, 0.22 + fill * 0.45, 0]} scale={[0.75 + fill * 0.35, 0.35 + fill * 0.65, 0.65]} castShadow>
            <boxGeometry args={[0.8, 0.8, 0.8]} />
            <meshStandardMaterial color="#7b5230" roughness={0.85} />
          </mesh>
        )}
      </group>

      {/* Glowing golden-amber nerve cord from pouch -> brain + traveling nerve signal orb */}
      <mesh position={[(startW[0] + midW[0]) * 0.5, (startW[1] + midW[1]) * 0.5, (startW[2] + midW[2]) * 0.5]}>
        <boxGeometry args={[0.08, Math.max(0.2, midW[1] - startW[1]), 0.08]} />
        <meshBasicMaterial color={ping > 0.05 ? "#ffd447" : "#f48fb1"} toneMapped={false} />
      </mesh>
      <mesh position={[(midW[0] + endW[0]) * 0.5, (midW[1] + endW[1]) * 0.5, (midW[2] + endW[2]) * 0.5]}>
        <boxGeometry args={[Math.max(0.2, Math.abs(endW[0] - midW[0])), 0.08, 0.08]} />
        <meshBasicMaterial color={ping > 0.45 ? "#ffd447" : "#f48fb1"} toneMapped={false} />
      </mesh>
      {orb && (
        <group position={orb}>
          <mesh>
            <boxGeometry args={[0.28, 0.28, 0.28]} />
            <meshBasicMaterial color="#fff159" toneMapped={false} />
          </mesh>
          <pointLight color="#ffd447" intensity={1.8} distance={3.2} decay={1.6} />
        </group>
      )}
    </>
  );
};

export const ExplainerProps: React.FC<{
  brains?: BrainPropSpec[];
  muscleGates?: MuscleGateSpec[];
  pouches?: StretchPouchSpec[];
}> = ({ brains, muscleGates, pouches }) => (
  <>
    {brains?.map((b, i) => <BrainUnit key={`br-${i}`} spec={b} />)}
    {muscleGates?.map((m, i) => <MuscleGateUnit key={`mg-${i}`} spec={m} />)}
    {pouches?.map((p, i) => <StretchPouchUnit key={`pc-${i}`} spec={p} />)}
  </>
);
