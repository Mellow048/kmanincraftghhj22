import { Block, MinecraftAvatar, Vox, actionProgress, walkSegment } from '../../engine';
import type { Vec3 } from '../../engine';
import { Euler, Quaternion, Vector3 } from 'three';

export const mix = (a:Vec3,b:Vec3,p:number):Vec3 => [a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p];
export const catchPoint:Vec3 = [-.14,.55,.46];
export const dadMark:Vec3 = [.47,.04,-.53];
export const childMark:Vec3 = [-.53,.04,.42];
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

const release:Vec3=[-.23,1.04,.65];
const hit = .28;
export function Boy({ feet, t, look, surprise=0, walking=false, departure=false }: {feet:Vec3; t:number; look:Vec3; surprise?:number; walking?:boolean; departure?:boolean}) {
  const gait = departure ? walkSegment([-.12,.04,-1.20], [-.04,.04,-2.71], t, 11.90, 13.08, { ease:'linear' }) :
    walkSegment(childMark, [-.12,.04,-1.2], t, 2.72, 3.77, { ease:'linear' });
  return <MinecraftAvatar key="boy" {...((walking || departure) ? gait : {position:feet, rotationY:.72})} scale={.77}
    animation={(walking || departure) && gait.animation==='walk'?'walk':surprise>.4?'peek':'idle'} plantFeet time={t}
    lookAt={look} headRoll={-.10*surprise} face={surprise>.44?'wow':'uneasy'}
    colors={{torso:'#f2c54b',arms:'#dfa64a',legs:'#334b6c'}}/>;
}
export function Catch(t:number) {
  const snap=actionProgress(t,.025,hit-.025,'outCubic');
  const settle=actionProgress(t,.46,.46,'inOutSine');
  const returnToBoy=actionProgress(t,1.06,.38,'outCubic');
  const bend=.60+.35*snap-.52*settle;
  const hand=mix([-.78,.97,.19],catchPoint,snap);
  hand[0]-=.06*returnToBoy;
  hand[1]+=.55*settle;
  const spoon=t<hit ? mix(release,[-.125,.632,.49],actionProgress(t,0,hit,'inCubic')) :
    [hand[0]+.015,hand[1]+.082,hand[2]+.03] as Vec3;
  const flinch=actionProgress(t,hit,.14,'outCubic')-.85*actionProgress(t,.55,.39,'inOutSine');
  return <>
    <group key="dad" position={dadMark}><Warden at={[0,0,0]} crouch={bend}
      yawHead={-.14-.51*snap+.43*returnToBoy} reach={[hand[0]-dadMark[0],hand[1]-dadMark[1],hand[2]-dadMark[2]]}/></group>
    {Boy({feet:[childMark[0]-.18*flinch,.04,childMark[2]+.08*flinch],t,look:mix(spoon,[dadMark[0],2,dadMark[2]],returnToBoy),surprise:flinch})}
    <group key="spoon" position={spoon}><Spoon at={[0,0,0]} angle={.22-1.38*actionProgress(t,0,hit,'outCubic')+.15*settle}/></group>
  </>;
}

export const Parcel = ({ at }: {at:Vec3}) => <group position={at}>
  <Vox kind="planks" size={[.37,.34,.34]} tint="#bd8b5c" tile={.36} />
  <Vox kind="wool" size={[.07,.347,.349]} tint="#e1ca94" tile={.38}/>
</group>;
