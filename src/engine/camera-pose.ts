import * as THREE from "three";
import { clamp01, easings, focalMmToFov, wobble } from "./math";
import type { EaseName, Vec3 } from "./math";
import type { Shot } from "./types";

function pathCurve(points: Vec3[]): THREE.CatmullRomCurve3 {
  return new THREE.CatmullRomCurve3(
    points.map((p) => new THREE.Vector3(p[0], p[1], p[2])),
    false,
    "centripetal",
    0.5,
  );
}

function samplePath(
  path: Vec3[] | undefined,
  a: Vec3,
  b: Vec3 | undefined,
  e: number,
  arc: number,
): THREE.Vector3 {
  if (path && path.length >= 2) {
    return pathCurve(path).getPointAt(clamp01(e));
  }
  const end = b ?? a;
  const p = new THREE.Vector3(a[0], a[1], a[2]).lerp(new THREE.Vector3(end[0], end[1], end[2]), e);
  if (arc !== 0) {
    const dir = new THREE.Vector3(end[0] - a[0], 0, end[2] - a[2]);
    if (dir.lengthSq() > 1e-6) {
      const side = new THREE.Vector3().crossVectors(dir, new THREE.Vector3(0, 1, 0)).normalize();
      p.addScaledVector(side, Math.sin(Math.PI * e) * arc);
    }
  }
  return p;
}

export function pickShot(shots: Shot[], t: number): Shot {
  let active = shots[0];
  for (const shot of shots) {
    if (shot.at <= t + 1e-6) active = shot;
  }
  return active;
}

/**
 * Evaluate shot camera easing. Preserves crisp `outExpo` whip snaps on short shots (`dur <= 0.85`),
 * while blending up to 25% linear follow-through drift on longer shots so the camera never freezes
 * after ~0.4s.
 */
export function shotEase(ease: EaseName, p: number, dur: number): number {
  const k = clamp01(p);
  if (ease === "outExpo" && dur > 0.85) {
    const drift = clamp01((dur - 0.85) / 0.6) * 0.25;
    return (1 - drift) * easings.outExpo(k) + drift * k;
  }
  return easings[ease](k);
}

/** Camera pose at an output frame, before any legacy collision rescue. */
export function sampleCameraPose(shot: Shot, t: number, aspect = 9 / 16) {
  const [start, end] = shot.cameraWindow ?? [0, shot.dur];
  const travel = end - start;
  const p = clamp01((t - shot.at - start) / Math.max(travel, 1e-6));
  // Explicit windows deliberately settle; the legacy outExpo tail exists only on old full-shot moves.
  const ease = shot.ease ?? "inOutCubic";
  const e = shot.cameraWindow ? easings[ease](p) : shotEase(ease, p, shot.dur);

  // Camera position (deterministic: never snaps/flicks via runtime raycasts)
  const position = samplePath(shot.path, shot.from, shot.to, e, shot.arc ?? 0);
  if (position.y < 0.22) position.y = 0.22;

  // Target & lens first so screenOffset uses the live interpolated FOV (even during dollyZoom).
  const target = samplePath(shot.targetPath, shot.target, shot.targetTo, e, 0);
  target.y += shot.aim ?? 0;

  const baseFov = shot.focalLength != null ? focalMmToFov(shot.focalLength) : (shot.fov ?? 38);
  const endFov =
    shot.focalLength != null
      ? focalMmToFov(shot.focalLengthTo ?? shot.focalLength)
      : (shot.fovTo ?? baseFov);
  const fov = baseFov + (endFov - baseFov) * e;
  const roll = (shot.roll ?? 0) + ((shot.rollTo ?? shot.roll ?? 0) - (shot.roll ?? 0)) * e;

  // Screen-space framing offset (rule-of-thirds / caption-safe headroom) in normalized units.
  // Positive Y shifts the subject UP in frame (camera aims slightly lower); positive X shifts subject RIGHT.
  if (shot.screenOffset && (shot.screenOffset[0] !== 0 || shot.screenOffset[1] !== 0)) {
    const fwd = target.clone().sub(position);
    const dist = fwd.length();
    if (dist > 1e-4) {
      const fovRad = (fov * Math.PI) / 180;
      const vSpan = 2 * dist * Math.tan(fovRad / 2);
      const hSpan = vSpan * aspect;
      const right = new THREE.Vector3().crossVectors(fwd, new THREE.Vector3(0, 1, 0)).normalize();
      const camUp = new THREE.Vector3().crossVectors(right, fwd).normalize();
      target.addScaledVector(right, -shot.screenOffset[0] * hSpan);
      target.addScaledVector(camUp, -shot.screenOffset[1] * vSpan);
    }
  }

  // Handheld instability: deterministic, subtle, applied to both ends of the look ray.
  if (shot.shake && shot.shake > 0) {
    const amp = shot.shake;
    position.x += wobble(t * 7.1, 1) * amp;
    position.y += wobble(t * 6.3, 2) * amp * 0.7;
    position.z += wobble(t * 5.7, 3) * amp;
    target.x += wobble(t * 7.9, 4) * amp * 1.2;
    target.y += wobble(t * 8.3, 5) * amp * 0.9;
    target.z += wobble(t * 6.9, 6) * amp * 1.2;
  }

  // Operator breathing: subtle 0.01 baseline so no shot feels like a dead tripod (pass handheld: 0 to lock).
  const hhAmp = shot.locked ? 0 : (shot.handheld ?? (shot.cameraWindow ? 0 : 0.01));
  if (hhAmp > 0) {
    const amp = hhAmp;
    position.x += wobble(t * 0.53, 11) * amp;
    position.y += wobble(t * 0.41, 12) * amp * 0.8;
    position.z += wobble(t * 0.47, 13) * amp * 0.6;
    target.x += wobble(t * 0.61, 14) * amp * 1.4;
    target.y += wobble(t * 0.57, 15) * amp;
    target.z += wobble(t * 0.44, 16) * amp * 1.4;
  }

  // Timed impacts: a decaying burst of shake, for a footstep or a door slam.
  if (shot.impacts && shot.impacts.length > 0) {
    for (const impact of shot.impacts) {
      const dur = impact.dur ?? 0.35;
      const local = t - impact.at;
      if (local < 0 || local > dur) continue;
      const decay = Math.pow(1 - local / dur, 2);
      const amp = impact.amp * decay;
      position.x += wobble(local * 26 + impact.at * 7, 21) * amp;
      position.y += wobble(local * 23 + impact.at * 5, 22) * amp * 0.9;
      target.x += wobble(local * 31 + impact.at * 3, 23) * amp * 1.3;
      target.y += wobble(local * 29 + impact.at * 9, 24) * amp;
    }
  }

  return { position, target, fov, roll };
}
