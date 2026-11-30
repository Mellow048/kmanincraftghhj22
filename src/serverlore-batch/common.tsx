import type {ReactNode} from 'react';
import {Block, MinecraftAvatar, Vox, blendPose, defineFilm, gaitPose, getPose, storyScene, type ShotSubject, type StoryShot, type Timing, type Vec3} from '../engine';
import {step} from './performance';
import {aimHand, grip} from '../pilots/directing-proof/blocking';

export type V=Vec3;
export const pt=(x:number,z:number,y=0):V=>[x,y,z];
export const add=(a:V,b:V):V=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
export const lerp=(a:V,b:V,t:number):V=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
export const clamp=(p:number)=>Math.min(1,Math.max(0,p));
export const smooth=(p:number,a=0,b=1)=>{const x=clamp((p-a)/(b-a));return x*x*(3-2*x);};
export const jump=(p:number,h:number)=>Math.sin(Math.PI*clamp(p))*h;
export const bearing=(a:V,b:V)=>Math.atan2(b[0]-a[0],b[2]-a[2]);
export type Move=ReturnType<typeof step>;
export const move=step;
export const torso=(key:string, center:V=[0,1.11,0],size:V=[.50,.84,.41]):ShotSubject=>({key,center,size});
export const prop=(key:string,center:V,size:V):ShotSubject=>({key,center,size});

const colors:Record<string,[string,string,string,string]>={
  viewer:['#4783be','#3e3127','#d69d6f','#293957'], lead:['#e5a34f','#46343a','#bc8056','#52506d'],
  friend:['#729853','#322d2d','#b87d53','#344c36'], helper:['#a569af','#452b24','#eaac79','#3e3055'],
  new:['#2ca591','#5b3427','#c59067','#33434e'], guard:['#b47959','#372f36','#a96f51','#44383b'],
};
export function actor({ id, p, time=0, style='viewer', walk, face='calm', yaw, sit=0, crouch=0, run=false, look, hand, held, other, effort=0, bank=0, recoil=0 }: {
  id:string;p:V;time?:number;style?:string;walk?:Move;yaw?:number;sit?:number;crouch?:number;run?:boolean;
  effort?:number;bank?:number;recoil?:number;
  face?:'calm'|'smile'|'wow'|'fear'|'brave';look?:V;hand?:V;held?:(h:V)=>ReactNode;other?:V;
}) {
  const [shirt,hair,skin,legs]=colors[style]??colors.viewer;
  const at=walk?.position??p, dir=yaw??walk?.rotationY??0, rolling=walk?.moving??false, gait=run?'run':'walk';
  const idle=getPose('idle',time);
  const base=walk?blendPose(idle,gaitPose(gait,walk.animDistance),walk.gaitWeight):idle;
  const crouching=blendPose(base,getPose('crouch',0),crouch);
  const seated={...getPose('sit',0),head:idle.head,bodyRoll:idle.bodyRoll};
  const stance=blendPose(crouching,seated,sit);
  const planted={...stance,bodyPitch:stance.bodyPitch-effort*.31+recoil*.27,
    bodyRoll:stance.bodyRoll+bank, bodyY:stance.bodyY-recoil*.08};
  const l=other?aimHand(at,dir,planted,-1,other,.94):planted;
  const pose=hand?aimHand(at,dir,l,1,hand,.91):l;
  return [<MinecraftAvatar key={id} position={at} rotationY={dir} animation={rolling?gait:sit>.5?'sit':crouch>.5?'crouch':'idle'} animDistance={walk?.animDistance}
    pose={pose} skin={skin} hair={hair} colors={{torso:shirt,arms:'skin',legs}} face={face} lookAt={look} outfit="tee" plantFeet breath={.64} weightShift={.46}/>,
    held&&<group key={`${id}-held`}>{held(grip(at,dir,pose))}</group>];
}
export function WoodBridge({p=[0,0,0],w=2.4,len=3,rail=false}:{p?:V;w?:number;len?:number;rail?:boolean}){
 return <group position={p}><Vox kind="planks" position={[0,-.13,0]} size={[w,.26,len]} />{[-1,1].map(side=><group key={side}>
  {[.12,.60,.9].map(n=><Vox key={n} kind="log" position={[side*(w*.5-.12),-.65,(n-.5)*len]} size={[.19,1.3,.23]}/>)}
  {rail&&<Vox kind="planks" position={[side*(w*.5-.12),.64,0]} size={[.13,.14,len]}/>}
 </group>)}</group>;
}
export function House({p=[0,0,0],color='#b97f4b',trim='#79563c'}:{p?:V;color?:string;trim?:string}){
 return <group position={p}>
   <Vox kind="planks" tint={color} position={[0,1.11,0]} size={[2.9,2.22,2.25]} />
   <Vox kind="stoneBrick" position={[0,.14,0]} size={[3.02,.29,2.33]} />
   {[0,1,2,3].map(i=><Vox key={i} kind="planks" tint={trim} position={[0,2.25+i*.19,0]} size={[3.36-i*.54,.22,2.61]}/>)}
   <Block position={[-.61,1.01,1.138]} size={[.71,1.61,.055]} color="#694931" />
   <Block position={[.58,1.34,1.144]} size={[.66,.57,.060]} color="#eca965" emissive="#ed9c53" emissiveIntensity={.24} />
   <Block position={[.58,1.36,1.18]} size={[.10,.57,.034]} color={trim} /><Block position={[.58,1.33,1.18]} size={[.66,.09,.034]} color={trim} />
 </group>;
}
export function flecks(p:V,factor:number,color:string,id='debris'){
  return <group key={id}>{[0,1,2,3,4,5].map((n)=><Block key={n} position={[p[0]+Math.cos(n*2.4)*factor*(.32+n*.048),p[1]+.62*jump(factor,1)-factor*.24,p[2]+Math.sin(n*2.4)*factor*.52]} rotation={[n+.4,factor*n,.6]} size={[.067,.064,.060]} color={color} />)}</group>;
}
export type Frame=(p:number,t:number)=>ReactNode;
export const view=(cue:string,zone:string,look:StoryShot['look'],target:V,eye:V,frame:Frame, subjects:ShotSubject[],note:string,opt:{targetTo?:V;travel?:V;fov?:number;hold?:boolean}={}):StoryShot=>({
  cue,zone,look,target,targetTo:opt.targetTo,from:add(target,eye),to:add(opt.targetTo??target,add(eye,opt.travel??[-.20,-.085,-.19])),
  fov:opt.fov??57,subjects,note,stage:(t,{p})=>frame(p,t),...(opt.hold?{stillReason:'camera-reveal' as const}:{})
});
