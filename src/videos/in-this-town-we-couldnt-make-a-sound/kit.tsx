import { Block, MinecraftAvatar, Vox, actionProgress, walkSegment, getPose, gaitPose } from '../../engine';
import type { AnimName, Vec3 } from '../../engine';
import type { FaceName } from '../../engine/face';
import { Euler, Quaternion, Vector3 } from 'three';

export const mix = (a:Vec3,b:Vec3,p:number):Vec3 => [a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p];
const teal = '#244753';

const Limb = ({ from, to, width, tint }: { from:Vec3; to:Vec3; width:number; tint:string }) => {
  const v=new Vector3(...to).sub(new Vector3(...from));
  const rot=new Euler().setFromQuaternion(new Quaternion().setFromUnitVectors(new Vector3(0,1,0),v.clone().normalize()));
  return <Vox kind="basalt" tint={tint} position={mix(from,to,.5)} size={[width,v.length()+.12,width]} rotation={[rot.x,rot.y,rot.z]} tile={.88} />;
};

export function Warden({ at, scale=1, yaw=0, yawHead=0, stride=0, crouch=0, reach, trade=0, bib, coat=teal, alert=0, horn=1, hear=-1 }: {
  at:Vec3; scale?:number; yaw?:number; yawHead?:number; stride?:number; crouch?:number; reach?:Vec3; trade?:number; bib?:string; coat?:string; alert?:number; horn?:number; hear?:number;
}) {
  const base = 1.57-.48*crouch, step=Math.sin(stride), left:Vec3=[-.69,base+.40,.035];
  const elbow:Vec3=reach?[-.94,base-.18,.53]:[-.76,base-.23,.16+step*.13];
  const end:Vec3=reach??[-.78,base-.82,.12+step*.32+trade*.55];
  return <group position={at} scale={scale} rotation={[0,yaw,0]}>
    {[-1,1].map(k=><group key={k} position={[k*.30,.71,0]} rotation={[k*step*.35-crouch*.24,0,0]}>
      <Vox kind="basalt" position={[0,-.30,0]} size={[.38,.78,.45]} tint={coat}/>
      <Vox kind="basalt" position={[0,-.61,.075]} size={[.41,.2,.56]} tint="#22343e"/>
    </group>)}
    <group position={[0,base,.32*crouch]} rotation={[.39*crouch,0,0]}>
      <Vox kind="basalt" size={[1.18,1.26,.70]} tint={coat} />
      <Vox kind="basalt" position={[0,.43,0]} size={[1.33,.28,.83]} tint="#3b5b61" />
      <Block position={[0,-.06,.359]} size={[.70,.62,.03]} color="#234f52" emissive="#369b8d" emissiveIntensity={.08+.72*alert} />
      {[[-1,.18],[-1,-.03],[-1,-.24],[1,.18],[1,-.03],[1,-.24]].map(([side,y])=><Block key={`${side}-${y}`} position={[side*.282,y,.398]} size={[.31,.094,.085]} color="#778978"/>)}
      {bib && <Vox kind="wool" position={[0,-.37,.382]} size={[.93,.45,.095]} tint={bib} tile={.64}/>}
      <group position={[0,.99,.025]} rotation={[.12*crouch,yawHead,0]}>
        <Vox kind="basalt" size={[.83,.68,.72]} tint="#2c5057" />
        <Block position={[0,-.14,.365]} size={[.46,.227,.061]} color="#101f28" />
        <Block position={[0,.225,.352]} size={[.71,.17,.067]} color="#98aa8f" />
        <Hearing t={hear}/>
        {[-1,1].map(k=><group key={k} position={[k*.408,.13,0]} scale={horn} rotation={[0,0,k*(.08-.26*alert)]}>
          <Block position={[k*.12,.02,0]} size={[.25,.19,.25]} color="#37877c"/>
          <Block position={[k*.23,.18,0]} size={[.16,.33,.22]} color="#407d74" emissive="#218d79" emissiveIntensity={.09+.39*alert}/>
          <Block position={[k*.35,.31,0]} size={[.29,.16,.19]} color="#5c8a83"/>
          <Block position={[k*.46,.44,-.01]} size={[.16,.19,.17]} color="#81a79a"/>
        </group>)}
      </group>
    </group>
    <Limb from={left} to={elbow} width={.36} tint="#284954"/>
    <Limb from={elbow} to={end} width={.31} tint="#30545a"/>
    <Vox kind="basalt" position={end} size={[.35,.22,.34]} tint="#426568"/>
    {reach && <Block position={[end[0]+.135,end[1]+.075,end[2]+.06]} size={[.10,.17,.22]} color="#537975"/>}
    <group position={[.69,base+.43,.06]} rotation={[step*.3-trade*.96,0,-.08]}>
      <Vox kind="basalt" position={[0,-.45,0]} size={[.36,1.08,.37]} tint="#31515b"/>
      <Vox kind="basalt" position={[0,-1,0]} size={[.35,.25,.34]} tint="#4e6e70"/>
    </group>
  </group>;
}

/** A double outline starts at the ears, not the chest. The same effect answers the heel and the three knocks. */
function Hearing({t}:{t:number}) {
  return <>{[0,.155].flatMap((delay,row)=>{
    const u=(t-delay)/.32;
    if(u<0 || u>1) return [];
    return [-1,1].flatMap(side=>[[.85,.19],[.98,.38],[.84,.57],[1.12,.49]].map(([x,y],i)=><Block
      key={`${row}-${side}-${i}`} position={[side*(x+.25*u),y+.23*u,.29]} size={[.11,.11,.075]}
      color={row?'#55eac5':'#cdfff0'} emissive="#53dfcb" emissiveIntensity={.75} opacity={(1-u)*.93} castShadow={false}/>));
  })}</>;
}
export const ramp=actionProgress;
export const smooth=(t:number,s:number,d:number)=>ramp(t,s,d,'inOutSine');
export const pop=(t:number,s:number,d:number)=>ramp(t,s,d,'outCubic');
export const kick=(t:number,s:number,d:number)=>Math.sin(Math.PI*ramp(t,s,d));
export const add=(a:Vec3,b:Vec3):Vec3=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
export const chestMark:Vec3=[-.18,0,-4.24];
export const recordMark:Vec3=[.52,0,-3.05];
export const boyFar:Vec3=[-.44,.037,-2.42];
export const boyEdge:Vec3=[-.69,.037,-1.76];
export const ledgeMark:Vec3=[-1.35,-.72,-.16];
export const roomBox:Vec3=[.38,.53,-.72];
export function Kid({at,t,look,yaw=0,anim='idle',distance,carry,face='calm',motion=0,pose}: {
  at:Vec3;t:number;look?:Vec3;yaw?:number;anim?:AnimName;distance?:number;carry?:React.ReactNode;
  pose?:ReturnType<typeof getPose>;face?:'calm'|'wow'|'uneasy'|'fear'|'smile'|'brave'|'grin';motion?:number;
}){
  const p=carry && distance!=null ? gaitPose(anim==='run'?'run':'walk',distance) : undefined;
  return <MinecraftAvatar key="kid" position={at} rotationY={yaw} scale={.81} time={t} lookAt={look} animation={anim}
    plantFeet={distance!=null} animDistance={distance} face={{calm:'neutral',wow:'surprised',uneasy:'worried',fear:'scared',smile:'happy',brave:'neutral',grin:'happy'}[face] as FaceName} blink
    headRoll={motion*.12} pose={pose ?? (p ? {...p,armR:[-1.16,0,-.11]} : undefined)} arms={carry&&!p?'hold':undefined}
    outfit="hoodie" colors={{torso:'#e8a94a',arms:'#ba7331',legs:'#3b527c'}}>{carry}</MinecraftAvatar>;
}
export function Walker({a,b,t,start=0,seconds,look,fast=false,carry,face,motion}: {a:Vec3;b:Vec3;t:number;start?:number;seconds:number;
  look?:Vec3;fast?:boolean;carry?:React.ReactNode;motion?:number;face?:'calm'|'wow'|'uneasy'|'fear'|'smile'|'brave'|'grin'}) {
  const w=walkSegment(a,b,t,start,start+seconds,{gait:fast?'run':'walk',ease:'linear'});
  return Kid({at:w.position,t,yaw:w.rotationY,look,anim:w.animation,distance:w.animation==='idle'?undefined:w.animDistance,carry,face,motion});
}
// An oval bowl, darker recessed interior, bright rim, and a long handle. No square face on the prop.
export function Spoon({at=[0,0,0],roll=0}: {at?:Vec3;roll?:number}={}) {
  const rim=Array.from({length:14},(_,i)=>{
    const a=i*2*Math.PI/14; return [Math.cos(a)*.087,Math.sin(a)*.119] as const;
  });
  return <group position={at} rotation={[0,-.13,roll]}>
    <Block position={[0,.158,0]} size={[.034,.221,.025]} color="#beb8a6"/>
    <Block position={[.006,.180,.013]} size={[.014,.170,.009]} color="#f9deb0"/>
    <mesh position={[0,0,-.008]} scale={[.088,.12,.016]}><sphereGeometry args={[1,12,6]}/><meshStandardMaterial color="#574c43" roughness={1}/></mesh>
    <mesh position={[0,.002,.006]} scale={[.073,.103,.011]}><sphereGeometry args={[1,12,6]}/><meshStandardMaterial color="#a18e71" roughness={1}/></mesh>
    {rim.map(([x,y],i)=><Block key={i} position={[x,y,.018]} size={[.038,.033,.015]} rotation={[0,0,-i*Math.PI/7]} color={i<7?'#fff1c1':'#c7ac84'}/>)}
  </group>;
}
export function Cup({at=[0,0,0]}:{at?:Vec3}) {return <group position={at}>
  <Vox kind="bricks" position={[0,.08,0]} size={[.28,.16,.29]} tint="#9a5645" tile={.29}/>
  {[[-.13,0],[.13,0],[0,-.13],[0,.13]].map(([x,z],i)=><Block key={i} position={[x,.18,z]} size={[i<2?.04:.26,.22,i<2?.26:.04]} color="#b16e55"/>)}
  <Block position={[0,.113,0]} size={[.22,.04,.22]} color="#694135"/>
  <Block position={[.18,.20,0]} size={[.095,.04,.08]} color="#a0604c"/>
  <Block position={[.18,.10,0]} size={[.095,.04,.08]} color="#a0604c"/>
  <Block position={[.224,.15,0]} size={[.04,.13,.08]} color="#a0604c"/>
</group>;}
export function Parcel({at=[0,0,0]}:{at?:Vec3}){return <group position={at}>
  <Vox kind="planks" tint="#c39355" size={[.33,.29,.31]} tile={.40}/><Vox kind="wool" tint="#dcc69a" size={[.063,.297,.318]} tile={.42}/>
</group>;}
export function Disc({at=[0,0,0],tilt=0,spin=0}:{at?:Vec3;tilt?:number;spin?:number}){return <group position={at} rotation={[tilt,0,spin]}>
  <mesh rotation={[Math.PI/2,0,0]}><cylinderGeometry args={[.188,.188,.026,16]}/><meshStandardMaterial color="#20282c" roughness={1}/></mesh>
  <mesh position={[0,0,.016]}><ringGeometry args={[.10,.119,16]}/><meshStandardMaterial color="#4b5654" roughness={1}/></mesh>
  <Block position={[0,0,.016]} size={[.115,.115,.013]} color="#81ba56"/>
  <Block position={[.018,.022,.025]} size={[.037,.037,.01]} color="#e8e59e"/>
</group>;}
export function Juke({at=[0,0,0],t=0,play=false}:{at?:Vec3;t?:number;play?:boolean}){return <group position={at}>
  <Vox kind="darkPlanks" size={[.53,.46,.53]} position={[0,.23,0]} tint="#8c5038" tile={.52}/>
  <Block position={[0,.465,0]} size={[.51,.019,.49]} color="#ad7151"/>
  <Block position={[0,.478,0]} size={[.37,.013,.056]} color="#241d20"/>
  <Block position={[0,.24,.269]} size={[.37,.24,.014]} color="#563831"/>
  {[-.125,0,.125].map(x=><Block key={x} position={[x,.24,.28]} size={[.047,.18,.015]} color="#27252b"/>)}
  {play && [0,1,2].map(i=>{
    const u=(t*1.44+i*.329)%1; const x=Math.sin(t*3+i*2)*.23;
    return <group key={i} position={[x,.55+.77*u,.025]} rotation={[0,0,x]}>
      <Block position={[0,0,0]} size={[.086,.067,.024]} color="#9bd781" emissive="#6eab62" emissiveIntensity={.38} opacity={1-u}/>
      <Block position={[.038,.078,0]} size={[.025,.149,.024]} color="#b4e68f" opacity={1-u}/>
      <Block position={[.078,.134,0]} size={[.092,.03,.024]} color="#b4e68f" opacity={1-u}/>
    </group>;
  })}
</group>;}
export function Chest({at=chestMark,open=0}:{at?:Vec3;open?:number}){return <group position={at}>
  <Vox kind="planks" size={[.78,.37,.63]} position={[0,.185,0]} tint="#af754d" tile={.68}/>
  <Block position={[0,.374,0]} size={[.67,.018,.50]} color="#211e25"/>
  <group position={[0,.376,-.30]} rotation={[-open,0,0]}>
    <Vox kind="darkPlanks" size={[.81,.15,.64]} position={[0,.075,.307]} tint="#915b40" tile={.61}/>
    <Block position={[0,.046,.636]} size={[.136,.149,.048]} color="#ebbd77"/>
    <Block position={[.103,.06,.653]} size={[.085,.052,.028]} color="#79c14a" emissive="#4a7f38" emissiveIntensity={.18}/>
  </group>
</group>;}
export function Chip({at,wide=false}:{at:Vec3;wide?:boolean}){return <Vox kind="stoneBrick" tint="#575b5d" position={at} size={wide?[.70,.24,.62]:[.11,.09,.13]} tile={.72}/>;}
