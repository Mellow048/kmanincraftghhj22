import React from "react";
import { useMcFrame } from "./mcTime";

export type ToiletSpec = {
  /** World base point resting flush on floor (e.g. [0.0, 0.0, 0.0]) */
  at: [number, number, number];
  /** Yaw in degrees (0 faces +z toward camera) */
  facing?: number;
  /** Optional [frame, openAmt 0..1] keys for lid open angle (default open = 1) */
  lid?: [number, number][];
  /** Flush handle pull keyframes [frame, amt 0..1] */
  flush?: [number, number][];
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

const ToiletUnit: React.FC<{ spec: ToiletSpec }> = ({ spec }) => {
  const frame = useMcFrame();
  const yaw = ((spec.facing ?? 0) * Math.PI) / 180;
  const lidK = evalKeys(spec.lid, frame, 1);
  const flushK = evalKeys(spec.flush, frame, 0);

  return (
    <group position={spec.at} rotation={[0, yaw, 0]}>
      {/* Pedestal base */}
      <mesh position={[0, 0.14, 0.04]} castShadow receiveShadow>
        <boxGeometry args={[0.42, 0.28, 0.44]} />
        <meshStandardMaterial color="#e8ecf2" roughness={0.35} />
      </mesh>
      {/* Porcelain bowl outer rim */}
      <mesh position={[0, 0.34, 0.08]} castShadow receiveShadow>
        <boxGeometry args={[0.56, 0.16, 0.56]} />
        <meshStandardMaterial color="#f8fafc" roughness={0.28} />
      </mesh>
      {/* Toilet seat ring */}
      <mesh position={[0, 0.43, 0.08]} castShadow receiveShadow>
        <boxGeometry args={[0.52, 0.04, 0.52]} />
        <meshStandardMaterial color="#ffffff" roughness={0.22} />
      </mesh>
      {/* Inner water pool */}
      <mesh position={[0, 0.435, 0.10]}>
        <boxGeometry args={[0.34, 0.035, 0.34]} />
        <meshStandardMaterial color="#38a3ff" roughness={0.18} />
      </mesh>
      {/* Back water tank */}
      <mesh position={[0, 0.72, -0.26]} castShadow receiveShadow>
        <boxGeometry args={[0.58, 0.56, 0.24]} />
        <meshStandardMaterial color="#f1f5f9" roughness={0.3} />
      </mesh>
      {/* Tank lid */}
      <mesh position={[0, 1.02, -0.26]} castShadow>
        <boxGeometry args={[0.62, 0.05, 0.28]} />
        <meshStandardMaterial color="#ffffff" roughness={0.22} />
      </mesh>
      {/* Chrome flush lever on right-front of tank */}
      <mesh position={[0.31, 0.90, -0.22]} rotation={[flushK * 0.65, 0, 0]} castShadow>
        <boxGeometry args={[0.04, 0.04, 0.14]} />
        <meshStandardMaterial color="#cbd5e1" metalness={0.7} roughness={0.25} />
      </mesh>
      {/* Toilet seat hinged lid */}
      <group position={[0, 0.45, -0.14]} rotation={[-lidK * Math.PI * 0.47, 0, 0]}>
        <mesh position={[0, 0.02, 0.24]} castShadow>
          <boxGeometry args={[0.50, 0.04, 0.48]} />
          <meshStandardMaterial color="#f8fafc" roughness={0.25} />
        </mesh>
      </group>
      {/* Toilet paper roll on mini stand to side */}
      <group position={[-0.46, 0, -0.10]}>
        <mesh position={[0, 0.30, 0]} castShadow>
          <boxGeometry args={[0.06, 0.60, 0.06]} />
          <meshStandardMaterial color="#94a3b8" metalness={0.4} roughness={0.4} />
        </mesh>
        <mesh position={[0, 0.54, 0.04]} castShadow>
          <boxGeometry args={[0.16, 0.14, 0.16]} />
          <meshStandardMaterial color="#ffffff" roughness={0.75} />
        </mesh>
      </group>
    </group>
  );
};

export const Toilets: React.FC<{ specs?: ToiletSpec[] }> = ({ specs }) => {
  if (!specs?.length) return null;
  return (
    <>
      {specs.map((s, i) => (
        <ToiletUnit key={i} spec={s} />
      ))}
    </>
  );
};
