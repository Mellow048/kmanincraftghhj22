import type {Vec3} from '../engine/math';

export const unit = (x:number) => Math.min(1, Math.max(0,x));
export const ease = (x:number) => { const t=unit(x); return t*t*(3-2*t); };
export const beat = (p:number,a:number,b:number) => ease((p-a)/(b-a));
export const accent = (p:number,a:number,hit:number,end:number) => beat(p,a,hit)*(1-beat(p,hit,end));

// Feet begin the stride with the root, then settle instead of snapping from a
// full stride to an idle pose. Endpoints outside [0,1] let steps carry a cut.
export function step(a:Vec3,b:Vec3,p:number,start=.08,end=.90) {
  const r=unit((p-start)/(end-start)), u=ease(r);
  const dx=b[0]-a[0], dy=b[1]-a[1], dz=b[2]-a[2];
  const distance=Math.hypot(dx,dz), gaitWeight=distance>.05?beat(r,0,.17)*(1-beat(r,.82,1)):0;
  const position:Vec3=[a[0]+dx*u,a[1]+dy*u,a[2]+dz*u];
  return {position,rotationY:Math.atan2(dx,dz),animDistance:distance*u,gaitWeight,moving:gaitWeight>0};
}

// Bring an object to contact quickly, then carry one small rebound into rest.
export function compressedImpact(p:number,start:number,hit:number,end:number) {
  return beat(p,start,hit)-.075*accent(p,hit,hit+(end-hit)*.35,end);
}
