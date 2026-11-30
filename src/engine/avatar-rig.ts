import {Euler, Quaternion, Vector3} from 'three';
import type {Pose} from './anim';
import {groundedHip,PX} from './footing';
import {clamp01,type Vec3} from './math';

export type HandSide=1|-1;
export const AVATAR_HIP=12*PX;
export const handPivot=(side:HandSide):Vec3=>[side*6*PX,12*PX,0];
export const HEAD_PIVOT:Vec3=[0,12*PX,0];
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

/** Head and limbs both solve in the rendered spine frame, then return local rotations.
 * A look is an actual fixation, not an additive idle wiggle. YXZ applies pitch under
 * the local yaw and keeps optional head roll from steering the line of sight. */
export function aimAvatarHead(root:AvatarRoot,body:AvatarBody,target:Vec3,roll=0,{pivot=HEAD_PIVOT,eyeHeight=4.5*PX}={}):Quaternion|null {
 const yaw=new Quaternion().setFromAxisAngle(new Vector3(0,1,0),root.yaw??0);
 const rotation=yaw.clone().multiply(new Quaternion().setFromEuler(euler(body.rotation)));
 const neck=new Vector3(...pivot).applyQuaternion(new Quaternion().setFromEuler(euler(body.rotation)))
   .add(new Vector3(...body.position)).multiplyScalar(root.scale??1).applyQuaternion(yaw).add(new Vector3(...root.position));
 const delta=new Vector3(...target).sub(neck).applyQuaternion(rotation.invert());
 if(delta.lengthSq()<1e-12) return null;
 // Set the two eye heights on the actual face, not at the neck pivot (4.5px up).
 const azimuth=Math.atan2(delta.x,delta.z);
 const elevation=Math.atan2(delta.y,Math.hypot(delta.x,delta.z));
 const eyeCorrection=Math.asin(Math.min(1,(eyeHeight*(root.scale??1))/delta.length()));
 const limit=(value:number,lo:number,hi:number)=>Math.max(lo,Math.min(hi,value));
 return new Quaternion().setFromEuler(new Euler(limit(eyeCorrection-elevation,-.80,.77),limit(azimuth,-1.35,1.35),roll,'YXZ'));
}

/** Keep a rigid upper arm outside the chest. An across-body reach must go
 * around the front of the chest, not tunnel through it toward a hidden target.
 * Prefer the near hand and move the root for contacts outside the reach envelope. */
export function aimClearAvatarHand(root:AvatarRoot,body:AvatarBody,side:HandSide,base:Vec3,target:Vec3,weight=1):Vec3 {
 const f=shoulderFrame(root,body,side);
 const delta=new Vector3(...target).sub(f.shoulder).applyQuaternion(f.rotation.clone().invert());
 if(delta.lengthSq()<1e-12 || weight<=0) return base;
 const axis=delta.normalize();
 // Crossing the body requires a forward lane; do not route a downward mark through the torso.
 const inward=Math.max(0,-axis.x*side);
 if(inward>.0001 && axis.y<.34) {
   const front=new Vector3(side*Math.max(-.11,axis.x*side), Math.max(-.28,axis.y), Math.max(.92,axis.z)).normalize();
   const amount=clamp01(inward/.20)*clamp01((.34-axis.y)/.34);
   axis.lerp(front,amount).normalize();
 }
 const safePoint=axis.applyQuaternion(f.rotation).multiplyScalar(Math.abs(HAND_GRIP[1])*f.scale).add(f.shoulder);
 return aimAvatarHand(root,body,side,base,safePoint.toArray(),weight);
}

/** Plant on a floor while meeting a low prop with a rigid grip. Solve the
 * horizontal staging mark rather than pulling or scaling the arm at pickup. */
export function plantForGrip(pose:Pose,yaw:number,side:HandSide,target:Vec3,floorY:number,direction:Vec3):Vec3 {
 const {shoulder}=shoulderFrame({position:[0,floorY,0],yaw},avatarBody(pose,true,false),side);
 const arm=Math.abs(HAND_GRIP[1]), rise=target[1]-shoulder.y, len=Math.hypot(direction[0],direction[2]);
 if (!Number.isFinite(rise) || Math.abs(rise)>=arm || !Number.isFinite(len) || len<1e-8) {
   throw Error('Planted grip cannot reach the mark. Lower the shoulder or change the contact.');
 }
 const run=Math.sqrt(arm*arm-rise*rise)/len;
 return [target[0]-shoulder.x-run*direction[0],floorY,target[2]-shoulder.z-run*direction[2]];
}
