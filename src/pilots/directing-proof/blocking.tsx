import { Euler, Quaternion, Vector3 } from 'three';
import { Block, PixelText, Vox, clamp01, getPose, type Pose, type Vec3 } from '../../engine';
import { groundedHip, PX } from '../../engine/footing';

export const ease = (t: number, a: number, b: number) => {
  const u = clamp01((t - a) / (b - a));
  return u * u * (3 - 2 * u);
};
export const between = (a: Vec3, b: Vec3, t: number): Vec3 => a.map((n, i) => n + (b[i] - n) * t) as Vec3;

// A full squat lets a planted rig reach props in a low tray without moving
// the item toward a hand that has never touched it.
export function trayKneel(): Pose {
  return {...getPose('crouch',0), bodyPitch:.53, legR:[-1.25,0,.08],legL:[-1.25,0,-.08],kneeR:[2.45,0,0],kneeL:[2.45,0,0]};
}

// The rig's root, hip and shoulder pivots. All proof actors use planted shoes,
// full scale and zero idle offsets so the computed grip is exactly the rendered grip.
function rig(pos: Vec3, yaw: number, pose: Pose, side: 1 | -1) {
  const root = new Quaternion().setFromAxisAngle(new Vector3(0, 1, 0), yaw);
  const angles: Vec3 = [pose.bodyPitch, pose.bodyYaw, pose.bodyRoll];
  const spine = new Quaternion().setFromEuler(new Euler(...angles));
  const shoulder = new Vector3(side * 6 * PX, 12 * PX, 0).applyQuaternion(spine)
    .add(new Vector3(0, groundedHip(pose, angles, true), 0)).applyQuaternion(root).add(new Vector3(...pos));
  return { shoulder, frame: root.multiply(spine) };
}
export function aimHand(pos: Vec3, yaw: number, pose: Pose, side: 1 | -1, at: Vec3, weight = 1): Pose {
  const { shoulder, frame } = rig(pos, yaw, pose, side);
  const direction = new Vector3(...at).sub(shoulder).applyQuaternion(frame.invert()).normalize();
  const arm = new Quaternion().setFromEuler(new Euler(...(side === 1 ? pose.armR : pose.armL)));
  arm.slerp(new Quaternion().setFromUnitVectors(new Vector3(0, -1, 0), direction), weight);
  const { x, y, z } = new Euler().setFromQuaternion(arm);
  return side === 1 ? { ...pose, armR: [x, y, z] } : { ...pose, armL: [x, y, z] };
}
export function grip(pos: Vec3, yaw: number, pose: Pose, side: 1 | -1 = 1): Vec3 {
  const { shoulder, frame } = rig(pos, yaw, pose, side);
  return new Vector3(0, -11 * PX, 0).applyEuler(new Euler(...(side === 1 ? pose.armR : pose.armL)))
    .applyQuaternion(frame).add(shoulder).toArray();
}

// Keep the shoulder on the target's reach sphere while the planted crouch
// shifts its weight. The hand then follows the lid, not an approximate gesture.
export function reachFromRight(pos: Vec3, yaw: number, pose: Pose, side: 1 | -1, at: Vec3): Vec3 {
  const { shoulder } = rig(pos,yaw,pose,side);
  const across = Math.hypot(shoulder.y-at[1],shoulder.z-at[2]);
  const reach = Math.sqrt(Math.max(0,(11*PX)**2-across**2));
  return [at[0]+reach-(shoulder.x-pos[0]),pos[1],pos[2]];
}
export const lidGrip = (pos: Vec3, open: number): Vec3 => {
  const r = Math.PI * .46 * open;
  return [pos[0]+.48, pos[1] + .51 + .22 * Math.cos(r) + .43 * Math.sin(r), pos[2] - .43 - .22 * Math.sin(r) + .43 * Math.cos(r)];
};

/** Real walls and an empty inset tray. The contents are never buried in a solid cube. */
export function LoadChest({ position, open, label, sideGrip, lidless, colour = '#6e471f' }: { position: Vec3; open: number; label?: string; sideGrip?: boolean; lidless?: boolean; colour?: string }) {
  return <group position={position}>
    <Vox kind="planks" tint={colour} position={[0,.18,0]} size={[.94,.36,.88]} />
    <Block position={[0,.37,0]} size={[.82,.024,.77]} color="#412c22" />
    {[-1, 1].map(s => <group key={s}>
      <Vox kind="planks" tint={colour} position={[s*.437,.437,0]} size={[.066,.16,.88]} />
      <Vox kind="log" tint={colour} position={[0,.441,s*.414]} size={[.806,.165,.056]} />
      <Block position={[s*.362,.25,.445]} size={[.045,.48,.017]} color="#373841" metalness={.32} />
    </group>)}
    {!lidless && <group position={[0,.51,-.43]} rotation={[-Math.PI*.46*open,0,0]}>
      <Vox kind="planks" tint={colour} position={[0,.061,.433]} size={[.952,.122,.876]} />
      {sideGrip ? <>
        <Block position={[.467,.167,.43]} size={[.068,.154,.081]} color="#564b3d" />
        <Block position={[.48,.22,.43]} size={[.078,.051,.174]} color="#d5ad63" metalness={.32} />
      </> : null}
      <Block position={[0,.072,.873]} size={[.13,.12,.035]} color="#e0be70" metalness={.31} />
    </group>}
    {label ? <PixelText text={label} position={[0,.288,.462]} height={.18} maxWidth={.72} color="#fff0be" /> : null}
  </group>;
}
