import {Euler, Quaternion, Vector3} from 'three';
import type {Pose} from './anim';
import {groundedHip,PX} from './footing';
import {clamp01,type Vec3} from './math';

export type HandSide=1|-1;
export const AVATAR_HIP=12*PX;
export const handPivot=(side:HandSide):Vec3=>[side*6*PX,12*PX,0];
export const HAND_GRIP:Vec3=[0,-11*PX,0];
export type AvatarRoot={position:Vec3;yaw?:number;scale?:number};
export type AvatarBody={position:Vec3;rotation:Vec3};
const euler=(v:Vec3)=>new Euler(...v);

export function avatarBody(pose:Pose,plantFeet:boolean,shoes:boolean,pitchOffset=0,rollOffset=0,shift=0):AvatarBody {
 const rotation:Vec3=[pose.bodyPitch+pitchOffset,pose.bodyYaw,pose.bodyRoll+rollOffset];
 return {rotation,position:[shift,plantFeet?groundedHip(pose,rotation,shoes):AVATAR_HIP+pose.bodyY,0]};
}

function shoulderFrame(root:AvatarRoot,body:AvatarBody,side:HandSide) {
 const yaw=new Quaternion().setFromAxisAngle(new Vector3(0,1,0),root.yaw??0);
 const spine=new Quaternion().setFromEuler(euler(body.rotation));
 const scale=root.scale??1;
 const shoulder=new Vector3(...handPivot(side)).applyQuaternion(spine).add(new Vector3(...body.position))
   .multiplyScalar(scale).applyQuaternion(yaw).add(new Vector3(...root.position));
 return {shoulder,rotation:yaw.multiply(spine),scale};
}

/** Solve toward a world-space mark. The rigid Minecraft arm stays the same length:
 * unreachable contacts require moving the actor/mark, not stretching the mesh. */
export function aimAvatarHand(root:AvatarRoot,body:AvatarBody,side:HandSide,base:Vec3,target:Vec3,weight=1):Vec3 {
 const {shoulder,rotation}=shoulderFrame(root,body,side);
 const delta=new Vector3(...target).sub(shoulder);
 if(delta.lengthSq()<1e-12 || weight<=0) return base;
 delta.applyQuaternion(rotation.invert()).normalize();
 const arm=new Quaternion().setFromEuler(euler(base));
 // Rotate the existing hand axis into the target. Preserve as much of the
 // authored roll as possible instead of hard-resetting that twist at contact.
 const axis=new Vector3(0,-1,0).applyQuaternion(arm);
 const desired=new Quaternion().setFromUnitVectors(axis,delta).multiply(arm);
 const {x,y,z}=new Euler().setFromQuaternion(arm.slerp(desired,clamp01(weight)));
 return [x,y,z];
}

/** Exact point used by the rendered grip socket; also useful for release frames. */
export function avatarGrip(root:AvatarRoot,body:AvatarBody,side:HandSide,rotation:Vec3):Vec3 {
 const f=shoulderFrame(root,body,side);
 return new Vector3(...HAND_GRIP).applyEuler(euler(rotation)).multiplyScalar(f.scale)
  .applyQuaternion(f.rotation).add(f.shoulder).toArray();
}
