import { Block, MinecraftAvatar, Vox, actionProgress, walkSegment } from '../../engine';
import type { Vec3 } from '../../engine';
import { Euler, Quaternion, Vector3 } from 'three';

export const mix = (a:Vec3,b:Vec3,p:number):Vec3 => [a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p];
export const catchPoint:Vec3 = [-.15,.51,.61];
export const dadMark:Vec3 = [.57,.04,-.46];
export const childMark:Vec3 = [-.67,.04,.38];
const teal = '#244753';

const Limb = ({ from, to, width, tint }: { from:Vec3; to:Vec3; width:number; tint:string }) => {
  const v=new Vector3(...to).sub(new Vector3(...from));
  const rot=new Euler().setFromQuaternion(new Quaternion().setFromUnitVectors(new Vector3(0,1,0),v.clone().normalize()));
  return <Vox kind="basalt" tint={tint} position={mix(from,to,.5)} size={[width,v.length()+.12,width]} rotation={[rot.x,rot.y,rot.z]} tile={.88} />;
};

export function Warden({ at, scale=1, yaw=0, yawHead=0, stride=0, crouch=0, reach, trade=0, bib, coat=teal, alert=0, horn=1 }: {
  at:Vec3; scale?:number; yaw?:number; yawHead?:number; stride?:number; crouch?:number; reach?:Vec3; trade?:number; bib?:string; coat?:string; alert?:number; horn?:number;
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

export function Spoon({ at, angle=0 }: {at:Vec3; angle?:number}) { return <group position={at} rotation={[0,.1,angle]}>
  <Block position={[0,.065,0]} size={[.041,.22,.028]} color="#dadac3" />
  <Block position={[0,-.04,0]} size={[.119,.124,.053]} color="#f7e5b3" />
  <Block position={[0,-.063,.027]} size={[.078,.066,.015]} color="#a4a28e" />
</group>; }

const release:Vec3=[-.28,1.02,.73];
export const catchAt = .30;
export const MarketStop:Vec3 = [-.67,.04,-1.58];
export const GateStop:Vec3 = [-.65,.04,-4.10];
export function Boy({ feet, t, look, surprise=0, walk=false, exit=false, yaw=.42 }: {
  feet:Vec3; t:number; look:Vec3; surprise?:number; walk?:boolean; exit?:boolean; yaw?:number;
}) {
  const gait=exit ? walkSegment(MarketStop,GateStop,t,11.44,13.02,{ease:'linear',endYaw:2.17,settle:.26}) :
    walkSegment(childMark,MarketStop,t,2.74,3.94,{ease:'linear',endYaw:.75,settle:.27});
  return <MinecraftAvatar key="boy" {...(walk || exit ? gait : {position:feet,rotationY:yaw})} scale={.79}
    animation={(walk || exit) && gait.animation==='walk'?'walk':surprise>.52?'peek':'idle'} plantFeet time={t}
    lookAt={look} headRoll={-.10*surprise} face={surprise>.52?'wow':'calm'}
    colors={{torso:'#e7ad49',arms:'#cc8d3a',legs:'#2b4261'}}/>;
}
export function Catch(t:number) {
  const snap=actionProgress(t,.08,catchAt-.08,'inOutCubic');
  const settle=actionProgress(t,.56,.36,'outCubic');
  const hand=mix([.21,.83,.50],catchPoint,snap);
  hand[0]-=.06*settle;
  hand[1]+=.61*settle;
  const spoon=t<catchAt ? mix(release,[-.15,.624,.645],actionProgress(t,0,catchAt,'inCubic')) :
    [hand[0],hand[1]+.114,hand[2]+.035] as Vec3;
  const lookUp=actionProgress(t,.56,.36,'outCubic');
  const flinch=actionProgress(t,catchAt,.12,'outCubic')-.80*actionProgress(t,.81,.28,'inOutSine');
  const weight=.36+.59*snap-.29*settle;
  return <>
    <group key="dad" position={dadMark}>
      <Warden at={[0,0,0]} crouch={weight} yawHead={-.17-.40*snap+.25*lookUp} coat="#294249"
        reach={[hand[0]-dadMark[0],hand[1]-dadMark[1],hand[2]-dadMark[2]]}/>
    </group>
    {Boy({feet:[childMark[0]-.13*flinch,.04,childMark[2]+.09*flinch],t,look:mix(spoon,[dadMark[0],2.05,-.19],lookUp),surprise:flinch,yaw:.24-.20*flinch})}
    <group key="spoon" position={spoon} rotation={[0,0,.10-.99*snap+.28*settle]}><Spoon at={[0,0,0]}/></group>
  </>;
}

export const Parcel = ({ at }: {at:Vec3}) => <group position={at}>
  <Vox kind="planks" size={[.37,.34,.34]} tint="#bd8b5c" tile={.36} />
  <Vox kind="wool" size={[.07,.347,.349]} tint="#e1ca94" tile={.38}/>
</group>;
