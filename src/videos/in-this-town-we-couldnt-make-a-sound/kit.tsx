import type React from "react";
import { Euler, Quaternion, Vector3 } from "three";
import {
  Block,
  MinecraftAvatar,
  Vox,
  easings,
  gaitPose,
  walkSegment,
} from "../../engine";
import type { AnimName, ShotSubject, Timing, Vec3 } from "../../engine";
import type { FaceName } from "../../engine/face";
import { ease, ramp, wordClock } from "../../../Topics/InThisTown";
import timingJson from "./timing.json";

export const timing = timingJson as unknown as Timing;
export const wordAt = wordClock(timing);
export { moveBetween } from "../../engine";
export { ease, ramp };

export const mix = (a: Vec3, b: Vec3, p: number): Vec3 => [
  a[0] + (b[0] - a[0]) * p,
  a[1] + (b[1] - a[1]) * p,
  a[2] + (b[2] - a[2]) * p,
];
export const add = (a: Vec3, b: Vec3): Vec3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
export const smooth = (t: number, s: number, d: number) => easings.inOutSine(ramp(t, s, s + d));
export const pop = (t: number, s: number, d: number) => easings.outCubic(ramp(t, s, s + d));
export const kick = (t: number, s: number, d: number) => Math.sin(Math.PI * ramp(t, s, s + d));

export const subActor = (key: string, body = true): ShotSubject => ({
  key,
  center: [0, 0.85, 0],
  size: [0.55, 1.55, 0.50],
  ...(body ? { body: [0.24, 1.50] as [number, number] } : {}),
});
export const subFace = (key: string, y = 1.2): ShotSubject => ({
  key,
  center: [0, y, 0],
  size: [0.52, 0.56, 0.48],
});
export const subWarden = (key: string, upperOnly = false): ShotSubject => ({
  key,
  center: [0, upperOnly ? 1.85 : 1.35, 0],
  size: upperOnly ? [0.95, 1.35, 0.75] : [1.15, 2.55, 0.85],
});
export const subProp = (key: string, center: Vec3, size: Vec3): ShotSubject => ({
  key,
  center,
  size,
});

export const chestMark: Vec3 = [-0.18, 0, -4.24];
export const recordMark: Vec3 = [0.52, 0, -3.05];
export const boyFar: Vec3 = [-0.44, 0.037, -2.42];
export const boyEdge: Vec3 = [-0.69, 0.037, -1.76];
export const ledgeMark: Vec3 = [-1.35, -0.72, -0.16];
export const roomBox: Vec3 = [0.38, 0.53, -0.72];

const teal = "#244753";

const Limb = ({ from, to, width, tint }: { from: Vec3; to: Vec3; width: number; tint: string }) => {
  const v = new Vector3(...to).sub(new Vector3(...from));
  const rot = new Euler().setFromQuaternion(
    new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), v.clone().normalize()),
  );
  return (
    <Vox
      kind="basalt"
      tint={tint}
      position={mix(from, to, 0.5)}
      size={[width, v.length() + 0.12, width]}
      rotation={[rot.x, rot.y, rot.z]}
      tile={0.88}
    />
  );
};

export function Warden({
  at,
  scale = 1,
  yaw = 0,
  yawHead = 0,
  stride = 0,
  crouch = 0,
  reach,
  trade = 0,
  bib,
  coat = teal,
  alert = 0,
  horn = 1,
  hear = -1,
}: {
  at: Vec3;
  scale?: number;
  yaw?: number;
  yawHead?: number;
  stride?: number;
  crouch?: number;
  reach?: Vec3;
  trade?: number;
  bib?: string;
  coat?: string;
  alert?: number;
  horn?: number;
  hear?: number;
}) {
  const base = 1.57 - 0.48 * crouch;
  const step = Math.sin(stride);
  const left: Vec3 = [-0.69, base + 0.4, 0.035];
  const elbow: Vec3 = reach ? [-0.94, base - 0.18, 0.53] : [-0.76, base - 0.23, 0.16 + step * 0.13];
  const end: Vec3 = reach ?? [-0.78, base - 0.82, 0.12 + step * 0.32 + trade * 0.55];
  return (
    <group position={at} scale={scale} rotation={[0, yaw, 0]}>
      {[-1, 1].map((k) => (
        <group key={k} position={[k * 0.3, 0.71, 0]} rotation={[k * step * 0.35 - crouch * 0.24, 0, 0]}>
          <Vox kind="basalt" position={[0, -0.3, 0]} size={[0.38, 0.78, 0.45]} tint={coat} />
          <Vox kind="basalt" position={[0, -0.61, 0.075]} size={[0.41, 0.2, 0.56]} tint="#22343e" />
        </group>
      ))}
      <group position={[0, base, 0.32 * crouch]} rotation={[0.39 * crouch, 0, 0]}>
        <Vox kind="basalt" size={[1.18, 1.26, 0.7]} tint={coat} />
        <Vox kind="basalt" position={[0, 0.43, 0]} size={[1.33, 0.28, 0.83]} tint="#3b5b61" />
        <Block
          position={[0, -0.06, 0.359]}
          size={[0.7, 0.62, 0.03]}
          color="#234f52"
          emissive="#369b8d"
          emissiveIntensity={0.12 + 0.78 * alert}
        />
        {[
          [-1, 0.18],
          [-1, -0.03],
          [-1, -0.24],
          [1, 0.18],
          [1, -0.03],
          [1, -0.24],
        ].map(([side, y]) => (
          <Block key={`${side}-${y}`} position={[side * 0.282, y, 0.398]} size={[0.31, 0.094, 0.085]} color="#778978" />
        ))}
        {bib && <Vox kind="wool" position={[0, -0.37, 0.382]} size={[0.93, 0.45, 0.095]} tint={bib} tile={0.64} />}
        <group position={[0, 0.99, 0.025]} rotation={[0.12 * crouch, yawHead, 0]}>
          <Vox kind="basalt" size={[0.83, 0.68, 0.72]} tint="#2c5057" />
          <Block position={[0, -0.14, 0.365]} size={[0.46, 0.227, 0.061]} color="#101f28" />
          <Block position={[0, 0.225, 0.352]} size={[0.71, 0.17, 0.067]} color="#98aa8f" />
          <Hearing t={hear} />
          {[-1, 1].map((k) => (
            <group key={k} position={[k * 0.408, 0.13, 0]} scale={horn} rotation={[0, 0, k * (0.08 - 0.26 * alert)]}>
              <Block position={[k * 0.12, 0.02, 0]} size={[0.25, 0.19, 0.25]} color="#37877c" />
              <Block
                position={[k * 0.23, 0.18, 0]}
                size={[0.16, 0.33, 0.22]}
                color="#407d74"
                emissive="#218d79"
                emissiveIntensity={0.12 + 0.42 * alert}
              />
              <Block position={[k * 0.35, 0.31, 0]} size={[0.29, 0.16, 0.19]} color="#5c8a83" />
              <Block position={[k * 0.46, 0.44, -0.01]} size={[0.16, 0.19, 0.17]} color="#81a79a" />
            </group>
          ))}
        </group>
      </group>
      <Limb from={left} to={elbow} width={0.36} tint="#284954" />
      <Limb from={elbow} to={end} width={0.31} tint="#30545a" />
      <Vox kind="basalt" position={end} size={[0.35, 0.22, 0.34]} tint="#426568" />
      {reach && <Block position={[end[0] + 0.135, end[1] + 0.075, end[2] + 0.06]} size={[0.1, 0.17, 0.22]} color="#537975" />}
      <group position={[0.69, base + 0.43, 0.06]} rotation={[step * 0.3 - trade * 0.96, 0, -0.08]}>
        <Vox kind="basalt" position={[0, -0.45, 0]} size={[0.36, 1.08, 0.37]} tint="#31515b" />
        <Vox kind="basalt" position={[0, -1, 0]} size={[0.35, 0.25, 0.34]} tint="#4e6e70" />
      </group>
    </group>
  );
}

function Hearing({ t }: { t: number }) {
  return (
    <>
      {[0, 0.155].flatMap((delay, row) => {
        const u = (t - delay) / 0.32;
        if (u < 0 || u > 1) return [];
        return [-1, 1].flatMap((side) =>
          [
            [0.85, 0.19],
            [0.98, 0.38],
            [0.84, 0.57],
            [1.12, 0.49],
          ].map(([x, y], i) => (
            <Block
              key={`${row}-${side}-${i}`}
              position={[side * (x + 0.25 * u), y + 0.23 * u, 0.29]}
              size={[0.11, 0.11, 0.075]}
              color={row ? "#55eac5" : "#cdfff0"}
              emissive="#53dfcb"
              emissiveIntensity={0.8}
              opacity={(1 - u) * 0.93}
              castShadow={false}
            />
          )),
        );
      })}
    </>
  );
}

export function Kid({
  at,
  position,
  t,
  time,
  look,
  yaw = 0,
  rotationY,
  anim = "idle",
  animation,
  distance,
  animDistance,
  carry,
  face = "calm",
  motion = 0,
  pose,
  subjectKey = "kid",
}: {
  at?: Vec3;
  position?: Vec3;
  t?: number;
  time?: number;
  look?: Vec3;
  yaw?: number;
  rotationY?: number;
  anim?: AnimName;
  animation?: AnimName;
  distance?: number;
  animDistance?: number;
  carry?: React.ReactNode;
  pose?: ReturnType<typeof gaitPose>;
  face?: "calm" | "wow" | "uneasy" | "fear" | "smile" | "brave" | "grin";
  motion?: number;
  subjectKey?: string;
}) {
  const pos = position ?? at ?? ([0, 0, 0] as Vec3);
  const clock = time ?? t ?? 0;
  const dist = animDistance ?? distance;
  const act = animation ?? anim;
  const rotY = rotationY ?? yaw;
  const p = carry && dist != null ? gaitPose(act === "run" ? "run" : "walk", dist) : undefined;
  const faceMap: Record<string, FaceName> = {
    calm: "neutral",
    wow: "surprised",
    uneasy: "worried",
    fear: "scared",
    smile: "happy",
    brave: "neutral",
    grin: "happy",
  };
  return (
    <MinecraftAvatar
      key={subjectKey}
      position={pos}
      rotationY={rotY}
      scale={0.81}
      time={clock}
      lookAt={look}
      animation={act}
      plantFeet={dist != null}
      animDistance={dist}
      face={faceMap[face]}
      blink
      headRoll={motion * 0.12}
      pose={pose ?? (p ? { ...p, armR: [-1.16, 0, -0.11] } : undefined)}
      arms={carry && !p ? "hold" : undefined}
      outfit="hoodie"
      colors={{ torso: "#e8a94a", arms: "#ba7331", legs: "#3b527c" }}
    >
      {carry}
    </MinecraftAvatar>
  );
}

export function Walker({
  a,
  b,
  t,
  start = 0,
  seconds,
  look,
  fast = false,
  carry,
  face = "calm",
  motion = 0,
  subjectKey = "kid",
}: {
  a: Vec3;
  b: Vec3;
  t: number;
  start?: number;
  seconds: number;
  look?: Vec3;
  fast?: boolean;
  carry?: React.ReactNode;
  face?: "calm" | "wow" | "uneasy" | "fear" | "smile" | "brave" | "grin";
  motion?: number;
  subjectKey?: string;
}) {
  const w = walkSegment(a, b, t, start, start + seconds, { gait: fast ? "run" : "walk", ease: "linear" });
  return (
    <Kid
      subjectKey={subjectKey}
      at={w.position}
      t={t}
      yaw={w.rotationY}
      look={look}
      anim={w.animation}
      distance={w.animation === "idle" ? undefined : w.animDistance}
      carry={carry}
      face={face}
      motion={motion}
    />
  );
}

export function Parcel({ at = [0, 0, 0] }: { at?: Vec3 }) {
  return (
    <group position={at}>
      <Vox kind="planks" tint="#c39355" size={[0.33, 0.29, 0.31]} tile={0.4} />
      <Vox kind="wool" tint="#dcc69a" size={[0.063, 0.297, 0.318]} tile={0.42} />
    </group>
  );
}

export function Disc({ at = [0, 0, 0], tilt = 0, spin = 0 }: { at?: Vec3; tilt?: number; spin?: number }) {
  return (
    <group position={at} rotation={[tilt, 0, spin]}>
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.188, 0.188, 0.026, 16]} />
        <meshStandardMaterial color="#20282c" roughness={1} />
      </mesh>
      <mesh position={[0, 0, 0.016]}>
        <ringGeometry args={[0.1, 0.119, 16]} />
        <meshStandardMaterial color="#4b5654" roughness={1} />
      </mesh>
      <Block position={[0, 0, 0.016]} size={[0.115, 0.115, 0.013]} color="#81ba56" />
      <Block position={[0.018, 0.022, 0.025]} size={[0.037, 0.037, 0.01]} color="#e8e59e" />
    </group>
  );
}

export function Juke({ at = [0, 0, 0], t = 0, play = false }: { at?: Vec3; t?: number; play?: boolean }) {
  return (
    <group position={at}>
      <Vox kind="darkPlanks" size={[0.53, 0.46, 0.53]} position={[0, 0.23, 0]} tint="#8c5038" tile={0.52} />
      <Block position={[0, 0.465, 0]} size={[0.51, 0.019, 0.49]} color="#ad7151" />
      <Block position={[0, 0.478, 0]} size={[0.37, 0.013, 0.056]} color="#241d20" />
      <Block position={[0, 0.24, 0.269]} size={[0.37, 0.24, 0.014]} color="#563831" />
      {[-0.125, 0, 0.125].map((x) => (
        <Block key={x} position={[x, 0.24, 0.28]} size={[0.047, 0.18, 0.015]} color="#27252b" />
      ))}
      {play &&
        [0, 1, 2].map((i) => {
          const u = (t * 1.44 + i * 0.329) % 1;
          const x = Math.sin(t * 3 + i * 2) * 0.23;
          return (
            <group key={i} position={[x, 0.55 + 0.77 * u, 0.025]} rotation={[0, 0, x]}>
              <Block position={[0, 0, 0]} size={[0.086, 0.067, 0.024]} color="#9bd781" emissive="#6eab62" emissiveIntensity={0.42} opacity={1 - u} />
              <Block position={[0.038, 0.078, 0]} size={[0.025, 0.149, 0.024]} color="#b4e68f" opacity={1 - u} />
              <Block position={[0.078, 0.134, 0]} size={[0.092, 0.03, 0.024]} color="#b4e68f" opacity={1 - u} />
            </group>
          );
        })}
    </group>
  );
}

export function Chest({ at = chestMark, open = 0 }: { at?: Vec3; open?: number }) {
  return (
    <group position={at}>
      <Vox kind="planks" size={[0.78, 0.37, 0.63]} position={[0, 0.185, 0]} tint="#af754d" tile={0.68} />
      <Block position={[0, 0.374, 0]} size={[0.67, 0.018, 0.5]} color="#211e25" />
      <group position={[0, 0.376, -0.3]} rotation={[-open, 0, 0]}>
        <Vox kind="darkPlanks" size={[0.81, 0.15, 0.64]} position={[0, 0.075, 0.307]} tint="#915b40" tile={0.61} />
        <Block position={[0, 0.046, 0.636]} size={[0.136, 0.149, 0.048]} color="#ebbd77" />
        <Block position={[0.103, 0.06, 0.653]} size={[0.085, 0.052, 0.028]} color="#79c14a" emissive="#4a7f38" emissiveIntensity={0.35} />
      </group>
    </group>
  );
}

export function Chip({ at, wide = false }: { at: Vec3; wide?: boolean }) {
  return <Vox kind="stoneBrick" tint="#575b5d" position={at} size={wide ? [0.7, 0.24, 0.62] : [0.11, 0.09, 0.13]} tile={0.72} />;
}
