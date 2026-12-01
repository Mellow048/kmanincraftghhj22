import { Block, MinecraftAvatar, Vox, actionProgress } from '../../engine';
import type { Vec3 } from '../../engine';
import { Euler, Quaternion, Vector3 } from 'three';

export const mix = (a:Vec3,b:Vec3,p:number):Vec3 => [a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p];
export const catchPoint:Vec3 = [-.16,.37,.57];
export const dadMark:Vec3 = [.64,.04,-.35];
export const childMark:Vec3 = [-.53,.04,.38];
const teal = '#244753';

const Limb = ({ from, to, width, tint }: { from:Vec3; to:Vec3; width:number; tint:string }) => {
  const v=new Vector3(...to).sub(new Vector3(...from));
  const rot=new Euler().setFromQuaternion(new Quaternion().setFromUnitVectors(new Vector3(0,1,0),v.clone().normalize()));
  return <Vox kind="basalt" tint={tint} position={mix(from,to,.5)} size={[width,v.length()+.12,width]} rotation={[rot.x,rot.y,rot.z]} tile={.88} />;
};

export function Warden({ at, scale=1, yaw=0, yawHead=0, stride=0, crouch=0, reach, trade=0, bib }: {
  at:Vec3; scale?:number; yaw?:number; yawHead?:number; stride?:number; crouch?:number; reach?:Vec3; trade?:number; bib?:string;
}) {
  const base = 1.57-.48*crouch, step=Math.sin(stride), left:Vec3=[-.69,base+.40,.035];
  const elbow:Vec3=reach?[-.94,base-.18,.53]:[-.76,base-.23,.16+step*.13];
  const end:Vec3=reach??[-.78,base-.82,.12+step*.32+trade*.55];
  return <group position={at} scale={scale} rotation={[0,yaw,0]}>
    {[-1,1].map(k=><group key={k} position={[k*.30,.71,0]} rotation={[k*step*.35-crouch*.24,0,0]}>
      <Vox kind="basalt" position={[0,-.30,0]} size={[.38,.78,.45]} tint={teal}/>
      <Vox kind="basalt" position={[0,-.61,.075]} size={[.41,.2,.56]} tint="#22343e"/>
    </group>)}
    <group position={[0,base,.32*crouch]} rotation={[.39*crouch,0,0]}>
      <Vox kind="basalt" size={[1.18,1.26,.70]} tint={teal} />
      <Vox kind="basalt" position={[0,.43,0]} size={[1.33,.28,.83]} tint="#3b5b61" />
      <Block position={[0,-.06,.359]} size={[.70,.62,.03]} color="#187774" emissive="#2acaa9" emissiveIntensity={.44} />
      {[[-1,.18],[-1,-.03],[-1,-.24],[1,.18],[1,-.03],[1,-.24]].map(([side,y])=><Block key={`${side}-${y}`} position={[side*.282,y,.398]} size={[.31,.094,.085]} color="#b4c099"/>)}
      {bib && <Vox kind="wool" position={[0,-.49,.373]} size={[.89,.22,.11]} tint={bib} tile={.64}/>}
      <group position={[0,.99,.025]} rotation={[.12*crouch,yawHead,0]}>
        <Vox kind="basalt" size={[.83,.68,.72]} tint="#2c5057" />
        <Block position={[0,-.14,.365]} size={[.46,.227,.061]} color="#101f28" />
        <Block position={[0,.225,.352]} size={[.71,.17,.067]} color="#98aa8f" />
        {[-1,1].map(k=><group key={k} position={[k*.408,.13,0]}>
          <Block position={[k*.12,.02,0]} size={[.25,.19,.25]} color="#37877c"/>
          <Block position={[k*.23,.18,0]} size={[.16,.33,.22]} color="#57b5a1" emissive="#1f786c" emissiveIntensity={.25}/>
          <Block position={[k*.35,.31,0]} size={[.29,.16,.19]} color="#81c5ae"/>
          <Block position={[k*.46,.44,-.01]} size={[.16,.19,.17]} color="#8ed1bd"/>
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
  <Block position={[0,.065,0]} size={[.049,.19,.022]} color="#d9e3d4" />
  <Block position={[0,-.04,0]} size={[.12,.12,.043]} color="#e1eadb" />
  <Block position={[0,-.063,.027]} size={[.078,.064,.015]} color="#a5baaf" />
</group>; }

const release:Vec3=[-.31,.95,.57];
export const fall = (t:number) => mix(release,[-.145,.442,.59],actionProgress(t,0,.34,'inCubic'));
export function Catch({ clock, kid=true }: {clock:number; kid?:boolean}) {
  const bend=actionProgress(clock,0,.32,'outCubic')*(1-.72*actionProgress(clock,.38,.62,'inOutSine'));
  const hand=mix([-.13,.93,.02],catchPoint,actionProgress(clock,.05,.29,'outCubic'));
  hand[1]+=.66*actionProgress(clock,.38,.62,'inOutSine');
  const inspecting=actionProgress(clock,1.09,.35,'outSine')-.63*actionProgress(clock,1.57,.40,'inOutSine');
  hand[0]-=.23*inspecting;
  hand[1]+=.14*inspecting;
  const spoon=clock < .34 ? fall(clock) : [hand[0]+.015,hand[1]+.072,hand[2]+.02] as Vec3;
  return <>
    <group key="dad" position={dadMark}><Warden at={[0,0,0]} crouch={bend} yawHead={-.38*actionProgress(clock,0,.26,'outCubic')} reach={[hand[0]-dadMark[0],hand[1]-dadMark[1],hand[2]-dadMark[2]]}/></group>
    {kid && <MinecraftAvatar key="boy" position={childMark} rotationY={.68} scale={.68} face="wow" lookAt={spoon} animation="peek" time={clock} colors={{torso:'#edbe4c',arms:'#d99c34',legs:'#354f6a'}}/>}
    <group key="spoon" position={spoon}><Spoon at={[0,0,0]} angle={-.35-.92*actionProgress(clock,0,.34,'outCubic')}/></group>
  </>;
}

export const Parcel = ({ at }: {at:Vec3}) => <group position={at}>
  <Vox kind="planks" size={[.37,.34,.34]} tint="#bd8b5c" tile={.36} />
  <Vox kind="wool" size={[.07,.347,.349]} tint="#e1ca94" tile={.38}/>
</group>;
