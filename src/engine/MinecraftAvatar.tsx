import { createContext, useContext, useEffect, useMemo } from "react";
import * as THREE from "three";
import { useCurrentFrame, useVideoConfig } from "remotion";
import type { AnimName, GaitName, Pose } from "./anim";
import { blendPose, gaitPose, getPose } from "./anim";
import type { FaceName } from "./face";
import { blinkFaceTexture, faceTexture, headSideTexture } from "./face";
import { metres, PX, shin, sole, trainer } from "./footing";
import { aimAvatarHand, aimClearAvatarHand, aimAvatarHead, avatarBody, avatarGrip, handPivot, HAND_GRIP, HEAD_PIVOT } from "./avatar-rig";
import { clamp, TAU, wobble } from "./math";
import type { Vec3 } from "./math";
import { glowTex, pixelTex, stripeTex } from "./textures";

/** Explicit opt-out for a locked shot from before the contact/gaze pass. */
export const AvatarAimMode = createContext<'legacy'|'directed'>('directed');

export type OutfitName = "gown" | "pajamas" | "hoodie" | "tee" | "shadow" | "suit";

export type MinecraftAvatarProps = {
  /** Feet position on the floor. 1 unit = 1 metre. */
  position?: Vec3;
  /** Facing direction in radians. 0 faces +Z. */
  rotationY?: number;
  scale?: number;

  animation?: AnimName;
  /** Multiplier on clip speed. 1 = authored speed. */
  animSpeed?: number;
  /** Seconds of offset, so two walking characters are not in lockstep. */
  phase?: number;

  /**
   * Ground distance travelled in metres. When set, gait clips (walk/run/creep/
   * stagger) take their phase from here instead of the clock, so the feet always
   * match the ground and a character never walks in place.
   */
  animDistance?: number;
  /** Explicit opt-in to legacy clock-driven gait when `animDistance` is omitted. Default false (stationary actors never cycle legs). */
  timeGait?: boolean;
  /** Grounded walks only: keep the lowest shin/shoe on position.y as the knees bend. Not for a jump. */
  plantFeet?: boolean;

  /**
   * Take the ARMS from this clip and everything else from `animation`.
   * `animation="walk" arms="hold"` is a character walking while carrying something.
   */
  arms?: AnimName;

  /** Second clip to blend towards. */
  blendTo?: AnimName;
  /** Blend factor: 0 = `blendTo` pose, 1 = `animation` pose (to morph A->B as k goes 0->1, use animation="B" blendTo="A" blend={k}). */
  blend?: number;
  /** Clock for the `blendTo` clip. Omit to reuse `time`/the scene clock. */
  blendTime?: number;
  /** Override the animation clock (seconds). Deterministic and scene-independent. */
  time?: number;

  face?: FaceName;
  skin?: string;
  hair?: string;
  outfit?: OutfitName;
  /**
   * Custom clothes. Overrides the outfit's colours part by part, so a town can
   * have a baker, an elder and thirty kids without a new preset for each.
   * `arms: "skin"` gives short sleeves.
   */
  colors?: { torso?: string; arms?: string; legs?: string };

  /** Shoes: a colour for a pair of trainers drawn over the feet. `shoeGlow` 0–1 makes them light up. */
  shoes?: string;
  shoeGlow?: number;
  /** Chunky 3D Minecraft armor boots worn over the lower shins & feet (keeps trousers visible!). */
  boots?: "gold" | "iron" | "diamond";

  /** Additive head aim, radians. */
  headYaw?: number;
  headPitch?: number;
  /** Extra head roll, radians. */
  headRoll?: number;
  /** Look mark in the same coordinate space as position. Turn the body if the mark is behind the shoulder. */
  lookAt?: Vec3;
  /** Let a planted actor turn its shoulders for a look that exceeds neck range. */
  turnTowardLook?: boolean;

  /** Deterministic blinking. Great for making a character feel alive in close-up. */
  blink?: boolean;
  /** Breathing amplitude. 0 = off. Default 1. */
  breath?: number;
  /** Idle weight-shift amplitude. 0 = off. Default 1. */
  weightShift?: number;
  /** Deterministic eye darts. Default true; turn off for a dead stare. */
  saccade?: boolean;
  /** Fix the pupils: -1 left, 1 right, 0 centre. Omit for automatic darts. */
  gaze?: -1 | 0 | 1;
  /** Ground contact blob so the character never floats. */
  shadow?: boolean;
  shadowOpacity?: number;

  /** Make the pixel eyes emit light. 0 = off. Great for The Figure. */
  faceGlow?: number;
  /** Cheap rim silhouette for dark characters. 0 = none. */
  rim?: number;
  /** Colour tint for `rim` glow (default `#12233f` cool rim, try `#285430` or `#3b1954` for mobs). */
  rimColor?: string;
  /** Subtle 3D outer hair cap over the top/back/sides of the head for Minecraft skin depth. */
  hairLayer?: boolean;

  /**
   * A whole pose, set by the scene. Overrides `animation`, `blendTo` and `arms`: this is how a fight is
   * choreographed frame by frame (wind-up, cut, follow-through) instead of played from a looping clip.
   */
  pose?: Pose;

  /** Targets are in the same coordinate system as `position` (parent space).
   * The rest of the body, including breath and planted hip, is solved first. */
  handTargets?: { right?: Vec3; left?: Vec3; weight?: number };
  /** Draw an independently oriented prop at the actual rendered hand pivots.
   * Return geometry in the avatar parent's coordinate system. */
  gripAttachment?: (grips: {right: Vec3; left: Vec3}) => React.ReactNode;
  /** Anything parented to the right hand; inherits its rotation. */
  children?: React.ReactNode;
  /** Anything attached to the chest/back (ties, coat buttons, sashes, satchels, capes). Origin is chest center. */
  torso?: React.ReactNode;
  /**
   * Anything worn on the head: a hat, a mask, a pumpkin. It is parented to the head, with its origin
   * at the middle of the head cube, so it nods, turns and lies down with it. +Z is the face.
   */
  head?: React.ReactNode;
};


const GAITS: AnimName[] = ["walk", "run", "creep", "stagger"];
const warnedMissingAnimDist = new Set<string>();

const isGait = (name: AnimName): name is GaitName => GAITS.includes(name);

// Keep canvas-backed textures lazy: inspecting a shot plan does not mount a renderer.
const OUTFITS: Record<
  OutfitName,
  { torso: string; arms: string; legs: string; torsoTex?: () => THREE.Texture; armTex?: () => THREE.Texture; legTex?: () => THREE.Texture }
> = {
  gown: {
    torso: "#f3a03f",
    arms: "#f3a03f",
    legs: "#c9dcea",
    torsoTex: () => stripeTex("#f3a03f", "#f8eeda", { count: 4 }),
    armTex: () => stripeTex("#f3a03f", "#f8eeda", { count: 4 }),
    legTex: () => pixelTex("#e8b78d"),
  },
  pajamas: {
    torso: "#3f6fa8",
    arms: "#3f6fa8",
    legs: "#315a8c",
    torsoTex: () => stripeTex("#3f6fa8", "#8fb7d8", { count: 4, horizontal: true }),
    armTex: () => stripeTex("#3f6fa8", "#8fb7d8", { count: 4, horizontal: true }),
    legTex: () => pixelTex("#315a8c"),
  },
  hoodie: {
    torso: "#2f7d4f",
    arms: "#2f7d4f",
    legs: "#20293a",
    torsoTex: () => pixelTex("#2f7d4f", [1, 1], { jitter: 0.09 }),
    armTex: () => pixelTex("#2b7048", [1, 1], { jitter: 0.09 }),
    legTex: () => pixelTex("#20293a"),
  },
  tee: {
    torso: "#d9cdb4",
    arms: "",
    legs: "#3c5878",
    torsoTex: () => pixelTex("#d9cdb4", [1, 1], { jitter: 0.05 }),
    legTex: () => pixelTex("#3c5878"),
  },
  shadow: {
    torso: "#121826",
    arms: "#101522",
    legs: "#0d121d",
    torsoTex: () => pixelTex("#141b2a", [1, 1], { jitter: 0.16 }),
    armTex: () => pixelTex("#111726", [1, 1], { jitter: 0.16 }),
    legTex: () => pixelTex("#0e131f", [1, 1], { jitter: 0.14 }),
  },
  suit: {
    torso: "#20242e",
    arms: "#20242e",
    legs: "#161a22",
    torsoTex: () => pixelTex("#20242e", [1, 1], { jitter: 0.07 }),
    armTex: () => pixelTex("#1b1f28", [1, 1], { jitter: 0.07 }),
    legTex: () => pixelTex("#161a22"),
  },
};

/** Deterministic blink envelope: closed for ~0.13s every 2.6–4.8s. */
function blinkAmount(time: number, phase: number): number {
  const period = 2.6 + (Math.abs(phase) % 1.6);
  const local = ((time + phase) % period + period) % period;
  if (local > 0.13) return 0;
  return Math.sin((local / 0.13) * Math.PI);
}

export const MinecraftAvatar: React.FC<MinecraftAvatarProps> = ({
  position = [0, 0, 0],
  rotationY = 0,
  scale = 1,
  animation = "idle",
  animSpeed = 1,
  phase = 0,
  animDistance,
  timeGait = false,
  plantFeet = false,
  arms,
  blendTo,
  blend = 1,
  blendTime,
  boots,
  time,
  face = "neutral",
  skin = "#e8b78d",
  hair = "#4a2e1c",
  outfit = "gown",
  colors,
  shoes,
  shoeGlow = 0,
  headYaw = 0,
  headPitch = 0,
  headRoll = 0,
  lookAt,
  turnTowardLook=false,
  blink = false,
  breath = 1,
  weightShift = 1,
  saccade = true,
  gaze: gazeOverride,
  shadow = false,
  shadowOpacity = 0.5,
  faceGlow = 0,
  rim = 0,
  rimColor = "#12233f",
  hairLayer = false,
  pose: posed,
  handTargets,
  gripAttachment,
  children,
  torso,
  head,
}) => {
  const legacyAim = useContext(AvatarAimMode) === "legacy";
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const clock = time !== undefined ? time : (frame / fps) * animSpeed + phase;

  // Layered secondary motion. A body that only plays a walk cycle reads as a
  // puppet; a chest that breathes and hips that shift weight read as a person.
  // Both are damped while travelling so they never fight a gait.
  const hasTravel = animDistance !== undefined ? animDistance > 1e-4 : timeGait;
  const travelling =
    hasTravel &&
    (isGait(animation) || (blendTo !== undefined && isGait(blendTo) && blend < 1));
  const breathAmt = breath * (travelling ? 0.4 : 1);
  const shiftAmt = weightShift * (travelling ? 0.18 : 1);
  const breathWave = Math.sin(clock * TAU * 0.26 + phase * 2.7);
  const shiftWave = Math.sin(clock * TAU * 0.085 + phase * 1.9);

  // Eye darts: a new fixation roughly once a second, held between saccades.
  // A scene can pin the gaze with `gaze` when the story needs a specific look.
  const gazeBucket = Math.floor(clock / 1.05);
  const gazeNoise = wobble(gazeBucket * 1.31, 7);
  const eyeDart: -1 | 0 | 1 = !saccade ? 0 : gazeNoise > 0.62 ? 1 : gazeNoise < -0.62 ? -1 : 0;
  const gaze = gazeOverride ?? (!legacyAim && lookAt ? 0 : eyeDart);

  const kit = OUTFITS[outfit];

  const materials = useMemo(() => {
    const skinMat = new THREE.MeshStandardMaterial({ color: skin, roughness: 0.95, metalness: 0 });
    const hairMat = new THREE.MeshStandardMaterial({ color: hair, roughness: 1, metalness: 0 });
    const rightSideMat = new THREE.MeshStandardMaterial({ map: headSideTexture(skin, hair, "right"), roughness: 1, metalness: 0 });
    const leftSideMat = new THREE.MeshStandardMaterial({ map: headSideTexture(skin, hair, "left"), roughness: 1, metalness: 0 });
    const faceMat = new THREE.MeshStandardMaterial({
      map: faceTexture(face, { skin, hair }),
      roughness: 1,
      metalness: 0,
      emissive: faceGlow > 0 ? new THREE.Color("#ffffff") : new THREE.Color("#000000"),
      emissiveIntensity: faceGlow,
      emissiveMap: faceGlow > 0 ? faceTexture(face, { skin, hair }) : null,
    });
    const torsoMat = new THREE.MeshStandardMaterial({ color: "#ffffff", map: kit.torsoTex?.() ?? null, roughness: 1 });
    const armMat = new THREE.MeshStandardMaterial({ color: "#ffffff", map: kit.armTex?.() ?? null, roughness: 1 });
    const legMat = new THREE.MeshStandardMaterial({ color: "#ffffff", map: kit.legTex?.() ?? null, roughness: 1 });
    if (outfit === "tee") {
      torsoMat.color = new THREE.Color(kit.torso);
      armMat.color = new THREE.Color(skin);
    }
    if (outfit === "shadow") {
      torsoMat.color = new THREE.Color(kit.torso);
      armMat.color = new THREE.Color(kit.arms);
      legMat.color = new THREE.Color(kit.legs);
    }
    if (colors?.torso) {
      torsoMat.map = pixelTex(colors.torso, [1, 1], { jitter: 0.07 });
      torsoMat.color = new THREE.Color("#ffffff");
    }
    if (colors?.arms) {
      const arm = colors.arms === "skin" ? skin : colors.arms;
      armMat.map = pixelTex(arm, [1, 1], { jitter: 0.07 });
      armMat.color = new THREE.Color("#ffffff");
    }
    if (colors?.legs) {
      legMat.map = pixelTex(colors.legs, [1, 1], { jitter: 0.06 });
      legMat.color = new THREE.Color("#ffffff");
    }
    if (rim > 0) {
      for (const m of [skinMat, hairMat, rightSideMat, leftSideMat, torsoMat, armMat, legMat]) {
        m.emissive = new THREE.Color(rimColor);
        m.emissiveIntensity = rim;
      }
    }
    return { skinMat, hairMat, rightSideMat, leftSideMat, faceMat, torsoMat, armMat, legMat };
  }, [skin, hair, face, faceGlow, outfit, rim, rimColor, kit, colors?.torso, colors?.arms, colors?.legs]);

  // Blink swaps the face map. Mutating the map keeps the material (and its shader)
  // alive; three only recompiles when the map goes null ↔ non-null.
  const blinkClosed = blink && blinkAmount(clock, phase) > 0.35;
  useEffect(() => {
    const tex = blinkClosed
      ? blinkFaceTexture(face, { skin, hair })
      : faceTexture(face, { skin, hair, gaze });
    materials.faceMat.map = tex;
    materials.faceMat.emissiveMap = faceGlow > 0 ? tex : null;
    materials.faceMat.needsUpdate = true;
  }, [materials, blinkClosed, face, skin, hair, faceGlow, gaze]);

  // Pose
  const resolvePose = (clip: AnimName, clipClock: number): Pose => {
    if (isGait(clip)) {
      if (animDistance !== undefined) {
        const dist = Number.isFinite(animDistance) ? Math.max(0, animDistance) : 0;
        if (dist <= 1e-4) return getPose("idle", clipClock);
        const gp = gaitPose(clip, dist);
        return dist < 0.12 ? blendPose(getPose("idle", clipClock), gp, dist / 0.12) : gp;
      }
      if (!timeGait) {
        if (!warnedMissingAnimDist.has(clip)) {
          warnedMissingAnimDist.add(clip);
          console.warn(`[MinecraftAvatar] animation="${clip}" has no animDistance and falls back to idle. Use walkSegment(...), stride(...), or pass animDistance.`);
        }
        return getPose("idle", clipClock);
      }
      return getPose(clip, clipClock);
    }
    return getPose(clip, clipClock);
  };

  let pose = resolvePose(animation, clock);
  if (blendTo) {
    const otherClock = blendTime !== undefined ? blendTime : clock;
    const other = resolvePose(blendTo, otherClock);
    pose = blendPose(other, pose, blend);
  }
  if (arms) {
    const upper = resolvePose(arms, clock);
    pose = { ...pose, armR: upper.armR, armL: upper.armL };
  }

  if (posed) pose = posed;

  // Head aim
  let yaw = headYaw;
  let pitch = headPitch;
  if (legacyAim && lookAt) {
    const dx = lookAt[0] - position[0];
    const dz = lookAt[2] - position[2];
    const dy = lookAt[1] - (position[1] + 1.55 * scale);
    const worldYaw = Math.atan2(dx, dz);
    let rel = worldYaw - rotationY;
    while (rel > Math.PI) rel -= Math.PI * 2;
    while (rel < -Math.PI) rel += Math.PI * 2;
    yaw = clamp(rel, -1.25, 1.25);
    pitch = clamp(-Math.atan2(dy, Math.hypot(dx, dz)), -0.7, 0.65);
  }

  const body = avatarBody(pose,plantFeet,!!shoes,breathWave*.008*breathAmt,shiftWave*.016*shiftAmt,shiftWave*.009*shiftAmt);
  let facing=rotationY;
  if(!legacyAim && turnTowardLook && lookAt && !travelling) {
    const d=Math.atan2(lookAt[0]-position[0],lookAt[2]-position[2])-facing;
    const rel=Math.atan2(Math.sin(d),Math.cos(d));
    facing+=Math.sign(rel)*Math.max(0,Math.abs(rel)-.79);
  }
  const root = {position,yaw:facing,scale};
  const aimHand=legacyAim ? aimAvatarHand : aimClearAvatarHand;
  const aimHead=(!legacyAim && lookAt) ? aimAvatarHead(root,body,lookAt,pose.head[2]*.28+headRoll) : null;
  const headRotation=aimHead ? new THREE.Euler().setFromQuaternion(aimHead,'YXZ') : null;
  const armSize=legacyAim ? 4*PX : 3.78*PX;
  const sway = breathWave*.02*breathAmt;
  const right: Vec3 = [pose.armR[0],pose.armR[1],pose.armR[2]+sway];
  const left: Vec3 = [pose.armL[0],pose.armL[1],pose.armL[2]-sway];
  const armR=handTargets?.right?aimHand(root,body,1,right,handTargets.right,handTargets.weight):right;
  const armL=handTargets?.left?aimHand(root,body,-1,left,handTargets.left,handTargets.weight):left;
  const shadowTex = glowTex();
  const bootPalette =
    boots === "gold"
      ? { main: "#f6c92e", trim: "#b87c0a", sole: "#855204", emissive: "#b88200" }
      : boots === "diamond"
        ? { main: "#46e0d2", trim: "#1c9c92", sole: "#145c63", emissive: "#1b7870" }
        : boots === "iron"
          ? { main: "#d6dce4", trim: "#8c94a0", sole: "#565d68", emissive: "#38404a" }
          : null;

  return (<>
    <group position={position} rotation-y={facing} scale={scale} userData={{ noCollide: true }}>
      {shadow && (
        <mesh position={[0, 0.026, 0]} rotation-x={-Math.PI / 2} renderOrder={2}>
          <planeGeometry args={[0.95, 0.6]} />
          <meshBasicMaterial map={shadowTex} color="#000000" transparent opacity={shadowOpacity} depthWrite={false} polygonOffset polygonOffsetFactor={-2} polygonOffsetUnits={-2} />
        </mesh>
      )}

      <group
        position={body.position}
        rotation={body.rotation}
      >
        {/* torso */}
        <group rotation={pose.torso}>
          <mesh
            castShadow
            receiveShadow
            position={[0, 6 * PX + breathWave * 0.003 * breathAmt, 0]}
            scale={[1, 1 + breathWave * 0.016 * breathAmt, 1]}
            material={materials.torsoMat}
          >
            <boxGeometry args={[8 * PX, 12 * PX, 4 * PX]} />
          </mesh>
          {torso ? <group position={[0, 6 * PX + breathWave * 0.003 * breathAmt, 0]}>{torso}</group> : null}
        </group>

        {/* head */}
        <group
          position={HEAD_PIVOT}
          rotation={headRotation ?? [
            pose.head[0] + pitch,
            pose.head[1] + yaw,
            pose.head[2] + headRoll - shiftWave * 0.008 * shiftAmt,
          ]}
        >
          <mesh castShadow receiveShadow position={[0, 4 * PX, 0]} material={[
            materials.rightSideMat,
            materials.leftSideMat,
            materials.hairMat,
            materials.skinMat,
            materials.faceMat,
            materials.hairMat,
          ]}>
            <boxGeometry args={[8 * PX, 8 * PX, 8 * PX]} />
          </mesh>
          {hairLayer ? (
            <group position={[0, 4 * PX, 0]}>
              <mesh position={[0, 3.85 * PX, 0]} material={materials.hairMat} castShadow>
                <boxGeometry args={[8.55 * PX, 1.3 * PX, 8.55 * PX]} />
              </mesh>
              <mesh position={[0, 0.3 * PX, -4.05 * PX]} material={materials.hairMat} castShadow>
                <boxGeometry args={[8.55 * PX, 7.6 * PX, 0.7 * PX]} />
              </mesh>
            </group>
          ) : null}
          {head ? <group position={[0, 4 * PX, 0]}>{head}</group> : null}
        </group>

        {/* right arm (+X) */}
        <group
          position={handPivot(1)}
          rotation={armR}
        >
          <mesh castShadow receiveShadow position={[0, -6 * PX, 0]} material={materials.armMat}>
            <boxGeometry args={[armSize, 12 * PX, armSize]} />
          </mesh>
          <group position={HAND_GRIP}>{children}</group>
        </group>

        {/* left arm (-X) */}
        <group
          position={handPivot(-1)}
          rotation={armL}
        >
          <mesh castShadow receiveShadow position={[0, -6 * PX, 0]} material={materials.armMat}>
            <boxGeometry args={[armSize, 12 * PX, armSize]} />
          </mesh>
        </group>

        {/* right leg (+X) — thigh + knee + shin, so sitting is not a plank.
            The legs are 0.4px narrower than a real Minecraft limb and sit 0.2px
            further out, so a visible seam runs between them instead of the two
            blocks fusing into one stone-coloured slab. */}
        <group position={[2.2 * PX, 0, 0]} rotation={pose.legR}>
          <mesh castShadow receiveShadow position={[0, -3 * PX, 0]} material={materials.legMat}>
            <boxGeometry args={[3.6 * PX, 6 * PX, 4 * PX]} />
          </mesh>
          <group position={[0, -6 * PX, 0]} rotation={pose.kneeR}>
            <mesh castShadow receiveShadow position={metres(shin.center)} material={materials.legMat}>
              <boxGeometry args={metres(shin.size)} />
            </mesh>
            {shoes ? (
              <>
                <mesh castShadow position={metres(trainer.center)}>
                  <boxGeometry args={metres(trainer.size)} />
                  <meshStandardMaterial color={shoes} emissive={shoes} emissiveIntensity={shoeGlow} roughness={0.6} />
                </mesh>
                <mesh position={metres(sole.center)}>
                  <boxGeometry args={metres(sole.size)} />
                  <meshStandardMaterial color="#f4f4f4" roughness={0.8} />
                </mesh>
              </>
            ) : null}
            {bootPalette ? (
              <group>
                <mesh castShadow position={[0, -4.1 * PX, 0]}>
                  <boxGeometry args={[4.45 * PX, 3.8 * PX, 4.8 * PX]} />
                  <meshStandardMaterial color={bootPalette.main} emissive={bootPalette.emissive} emissiveIntensity={0.22} roughness={0.28} metalness={0.58} />
                </mesh>
                <mesh castShadow position={[0, -2.15 * PX, 0]}>
                  <boxGeometry args={[4.7 * PX, 0.7 * PX, 5.05 * PX]} />
                  <meshStandardMaterial color={bootPalette.trim} roughness={0.35} metalness={0.62} />
                </mesh>
                <mesh castShadow position={[0, -5.05 * PX, 0.7 * PX]}>
                  <boxGeometry args={[4.5 * PX, 1.9 * PX, 4.6 * PX]} />
                  <meshStandardMaterial color={bootPalette.main} emissive={bootPalette.emissive} emissiveIntensity={0.25} roughness={0.25} metalness={0.62} />
                </mesh>
                <mesh position={[0, -5.85 * PX, 0.35 * PX]}>
                  <boxGeometry args={[4.6 * PX, 0.42 * PX, 5.35 * PX]} />
                  <meshStandardMaterial color={bootPalette.sole} roughness={0.48} metalness={0.5} />
                </mesh>
              </group>
            ) : null}
          </group>
        </group>

        {/* left leg (-X) */}
        <group position={[-2.2 * PX, 0, 0]} rotation={pose.legL}>
          <mesh castShadow receiveShadow position={[0, -3 * PX, 0]} material={materials.legMat}>
            <boxGeometry args={[3.6 * PX, 6 * PX, 4 * PX]} />
          </mesh>
          <group position={[0, -6 * PX, 0]} rotation={pose.kneeL}>
            <mesh castShadow receiveShadow position={metres(shin.center)} material={materials.legMat}>
              <boxGeometry args={metres(shin.size)} />
            </mesh>
            {shoes ? (
              <>
                <mesh castShadow position={metres(trainer.center)}>
                  <boxGeometry args={metres(trainer.size)} />
                  <meshStandardMaterial color={shoes} emissive={shoes} emissiveIntensity={shoeGlow} roughness={0.6} />
                </mesh>
                <mesh position={metres(sole.center)}>
                  <boxGeometry args={metres(sole.size)} />
                  <meshStandardMaterial color="#f4f4f4" roughness={0.8} />
                </mesh>
              </>
            ) : null}
            {bootPalette ? (
              <group>
                <mesh castShadow position={[0, -4.1 * PX, 0]}>
                  <boxGeometry args={[4.45 * PX, 3.8 * PX, 4.8 * PX]} />
                  <meshStandardMaterial color={bootPalette.main} emissive={bootPalette.emissive} emissiveIntensity={0.22} roughness={0.28} metalness={0.58} />
                </mesh>
                <mesh castShadow position={[0, -2.15 * PX, 0]}>
                  <boxGeometry args={[4.7 * PX, 0.7 * PX, 5.05 * PX]} />
                  <meshStandardMaterial color={bootPalette.trim} roughness={0.35} metalness={0.62} />
                </mesh>
                <mesh castShadow position={[0, -5.05 * PX, 0.7 * PX]}>
                  <boxGeometry args={[4.5 * PX, 1.9 * PX, 4.6 * PX]} />
                  <meshStandardMaterial color={bootPalette.main} emissive={bootPalette.emissive} emissiveIntensity={0.25} roughness={0.25} metalness={0.62} />
                </mesh>
                <mesh position={[0, -5.85 * PX, 0.35 * PX]}>
                  <boxGeometry args={[4.6 * PX, 0.42 * PX, 5.35 * PX]} />
                  <meshStandardMaterial color={bootPalette.sole} roughness={0.48} metalness={0.5} />
                </mesh>
              </group>
            ) : null}
          </group>
        </group>
      </group>
    </group>
    {gripAttachment?.({right:avatarGrip(root,body,1,armR),left:avatarGrip(root,body,-1,armL)})}
  </>);
};
