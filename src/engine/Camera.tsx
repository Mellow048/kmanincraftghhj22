import { useEffect } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import { useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import { useCollisionWorld } from "./collision";
import { pickShot, sampleCameraPose } from "./camera-pose";
import type { Shot } from "./types";

export { pickShot, shotEase, sampleCameraPose } from "./camera-pose";

/**
 * Drives the render camera from a list of SHOTS.
 *
 * One `<Camera>` per scene. Each shot owns a time window, so hard cuts inside a
 * scene are explicit and reviewable. Between scenes the camera simply keeps its
 * last transform, which is how a continuous fly-through can carry across a cut.
 */

export const Camera: React.FC<{ shots: Shot[]; duration: number; sceneId?: string; authored?: boolean }> = ({
  shots,
  duration,
  sceneId,
  authored,
}) => {
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const cworld = useCollisionWorld();
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;

  const shot = pickShot(shots, t);
  const { position, target, fov, roll } = sampleCameraPose(shot, t, authored ? width / height : 9 / 16);

  useFrame(() => {
    // Only legacy films use live rescue. Verified shots fail rehearsal instead of
    // silently reframing on a different axis when a wall enters the boom.
    if (cworld && !authored) {
      const r = cworld.resolveCameraLadder([target.x, target.y, target.z], [position.x, position.y, position.z]);
      position.set(r.position[0], r.position[1], r.position[2]);
    }
    camera.position.copy(position);
    camera.up.set(0, 1, 0);
    camera.lookAt(target);
    if (roll) camera.rotateZ(roll);
    if (Math.abs(camera.fov - fov) > 1e-4) {
      camera.fov = fov;
      camera.updateProjectionMatrix();
    }
  }, -1); // Update before sky, billboards and post, including on a non-sequential frame seek.

  useEffect(() => {
    const last = shots[shots.length - 1];
    const end = last.at + last.dur;
    if (end < duration - 0.05) {
      console.warn(
        `[${sceneId ?? "scene"}] camera plan ends at ${end.toFixed(2)}s but the scene is ${duration.toFixed(2)}s. ` +
          `The last shot will hold. Add a shot or shorten the scene.`,
      );
    }
    for (let i = 1; i < shots.length; i++) {
      if (shots[i].at < shots[i - 1].at + shots[i - 1].dur - 0.001) {
        console.warn(`[${sceneId ?? "scene"}] shot ${i} overlaps shot ${i - 1}.`);
      }
    }
  }, [shots, duration, sceneId]);

  return null;
};
