import { Block, MinecraftAvatar, Vox, actionProgress, kneelPose } from '../../engine';
import type { MinecraftAvatarProps, ShotSubject, StageInfo, Timing, Vec3 } from '../../engine';
import { Bell } from './world';
import clock from './timing.json';
export const timing = clock as Timing;
export const edge: Vec3 = [-.53,0,.18];
export const path: Vec3 = [-1.22,.049,.10];
export const drift: Vec3 = [.83,0,-.19];
export const below: Vec3 = [-.53,-1.26,.18];
export const lerp = (a:Vec3,b:Vec3,p:number):Vec3=>[a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p];
export const big:ShotSubject={key:'brother',center:[0,1.54,0],size:[.46,.46,.46]};
export const little:ShotSubject={...big,key:'sister'};
export const full:ShotSubject={...big,center:[0,.9,0],size:[.76,1.8,.59],body:[.32,1.8]};
export const other:ShotSubject={...full,key:'sister'};
export const boot:ShotSubject={...big,center:[0,.15,0],size:[.52,.29,.44]};
export const lilboot:ShotSubject={...boot,key:'sister'};
export const bell:ShotSubject={key:'bell',center:[0,1.27,0],size:[.47,.43,.36]};
export const item:ShotSubject={key:'item',center:[0,0,0],size:[.44,.34,.4]};
export const prints:ShotSubject={key:'prints',center:[0,.03,0],size:[1.12,.04,1.45]};

export function BootPair(){return <>{[-.115,.115].map(x=><group key={x} position={[x,0,0]}>
  <Block position={[0,0,0]} size={[.19,.24,.26]} color="#82543d"/>
  <Block position={[0,-.064,.061]} size={[.19,.11,.36]} color="#a56d44"/>
  <Block position={[0,-.121,.055]} size={[.198,.047,.37]} color="#513d34"/>
  <Block position={[0,.092,.127]} size={[.118,.044,.022]} color="#d5aa75"/>
</group>)}</>;}
export function Shovel(){return <group rotation={[0,0,-.42]}>
  <Block position={[0,.10,0]} size={[.072,.57,.074]} color="#936748"/>
  <Block position={[0,-.245,0]} size={[.22,.22,.083]} color="#b9c6ce"/>
  <Block position={[0,-.34,0]} size={[.15,.07,.079]} color="#e4edf4"/>
</group>;}
export function Bag({ packed=false }: { packed?:boolean } = {}){return <>
  <Block position={[0,0,0]} size={[.36,.41,.20]} color="#a65143"/>
  <Block position={[0,.11,.11]} size={[.37,.19,.07]} color="#ca7754"/>
  <Block position={[0,-.012,.15]} size={[.045,.056,.026]} color="#e7b778"/>
  {packed && <group position={[.11,.23,-.027]} rotation={[0,0,-.27]}>
    <Vox kind="log" position={[0,.09,0]} size={[.055,.26,.056]} tint="#a37b48" tile={.20}/>
    <Block position={[0,.218,0]} size={[.139,.056,.077]} color="#916943" />
  </group>}
</>;}

type Plan={from:Vec3;to?:Vec3;face?:MinecraftAvatarProps['face'];anim?:MinecraftAvatarProps['animation'];angle?:number;look?:Vec3; leather?:boolean; prop?:'shovel'|'boots'; progress?:'drop'|'lift'; start?:number; seconds?:number; after?:MinecraftAvatarProps['animation']; noBag?:boolean; packed?:boolean;};
type Layout={ b?:Plan; s?:Plan; powder?:boolean; powderOff?:boolean; puff?:boolean; prop?:'boots'|'shovel'|'bag'; propFrom?:Vec3;propTo?:Vec3; ringing?:boolean; footprints?:boolean; classKids?:boolean; dugStep?:boolean;};
const groundBoots = (girl:boolean, leather?:boolean)=>girl||leather?'#82563e':'#c5d5de';
const students: Array<{p:Vec3;c:string}>= [{p:[93.48,.07,-4.94],c:'#5a829a'}, {p:[96.56,.07,-4.95],c:'#b07b40'}, {p:[96.53,.07,-3.85],c:'#749668'}, {p:[93.47,.07,-3.85],c:'#806698'}];
function Actor(p:Plan, girl:boolean, t:number) {
  const moving=p.to!==undefined;
  const gait=p.anim==='walk'||p.anim==='run'||p.anim==='creep';
  const dd=moving?Math.hypot(p.to![0]-p.from[0],p.to![2]-p.from[2]):0;
  const start=p.start??(p.progress==='drop'?.12:0);
  const seconds=p.seconds??(p.progress==='drop'?.36:p.progress==='lift'?.62:gait?Math.max(.22,dd/(p.anim==='creep'?.7:p.anim==='run'?2.6:1.48)):.38);
  const q=moving?actionProgress(t,start,seconds,p.progress==='drop'?'inCubic':gait?'linear':'inOutSine'):0;
  const at=moving?lerp(p.from,p.to!,q):p.from;
  const finished=moving&&q>=1;
  const anim=finished&&p.after?p.after:finished&&gait?'idle':p.anim??'talk';
  const f=p.face??'smile';
  return <MinecraftAvatar key={girl?'sister':'brother'} scale={girl?.65:.79} position={at}
    rotationY={p.angle??0} animation={anim} time={t} face={f} blink
    animDistance={dd*q} plantFeet={gait} outfit="hoodie"
    hair={girl?'#56352e':'#382b33'} skin={girl?'#dba375':'#dfa77d'}
    colors={{torso:girl?'#ce844a':'#337c98',arms:girl?'#bd6a40':'#29627d',legs:girl?'#745467':'#2d4568'}}
    shoes={groundBoots(girl,p.leather)} boots={girl||p.leather?undefined:'iron'}
    lookAt={p.look} headRoll={f==='uneasy'?.08:0} shadow={at[1]>-.10}
    pose={p.anim==='crouch'?kneelPose(.59+.25*Math.sin(Math.PI*actionProgress(t,.08,.47)),true):undefined}
    torso={girl&&!p.noBag?<group position={[0,-.035,-.19]} scale={.85}><Bag packed={p.packed} /></group>:undefined}>
    {p.prop==='shovel'?<group scale={.85} rotation={[0,0,.25]}><Shovel/></group>:p.prop==='boots'?<group scale={1.05}><BootPair/></group>:null}
  </MinecraftAvatar>;
}
function SnowPatch({ open }: {open:boolean}) {
  if(!open)return <Vox kind="snow" position={[.026,-.032,0]} size={[1.61,.062,3.18]} tint="#eff6fb" />;
  return <group>
    <Vox kind="snow" position={[.27,-.04,0]} size={[1.10,.07,3.18]} tint="#eff7fd" />
    <Vox kind="snow" position={[-.54,-.043,-.93]} size={[.50,.075,1.28]} tint="#d9ebfa" />
    <Vox kind="snow" position={[-.54,-.043,1.025]} size={[.50,.075,1.13]} tint="#e3f0fa" />
    <Vox kind="snow" position={[-.765,-.64,.1]} size={[.026,1.16,.93]} tint="#b0c8df" />
    <Vox kind="snow" position={[-.274,-.64,.1]} size={[.028,1.16,.93]} tint="#a4c2db" />
  </group>;
}
export function pair(layout:Layout){return(t:number,{p}:StageInfo)=><>
  {layout.powder&&<SnowPatch open={Boolean(layout.powderOff||layout.puff&&t>=.14)} />}
  {layout.dugStep&&<Block position={[-.769,-.85,.11]} size={[.34,.23,.52]} color="#c4dbe9" />}
  {layout.puff&&Array.from({length:13},(_,i)=>{
    const u=actionProgress(t,.14,.59), a=i*2.4, r=u*(.35+(i%4)*.17);
    return <Block key={i} position={[edge[0]+Math.sin(a)*r,.06+(.45+(i%4)*.2)*Math.sin(Math.min(1,u)*Math.PI),edge[2]+Math.cos(a)*r]} size={[.07+(i%3)*.026,.07,.07]} color={i%2?'#f5fbff':'#c6e0f4'} opacity={Math.max(0,1-u)*Math.min(1,u*18)} />;
  })}
  {layout.b&&Actor(layout.b,false,t)}
  {layout.s&&Actor(layout.s,true,t)}
  {layout.prop&&<group key="item" position={lerp(layout.propFrom!,layout.propTo??layout.propFrom!,actionProgress(t,.12,.37,layout.prop==='bag'?'inCubic':'inOutSine'))} rotation={[0,.12+Math.sin(Math.PI*p)*.25,0]}>
    {layout.prop==='boots'?<BootPair/>:layout.prop==='shovel'?<Shovel/>:<Bag/>}
  </group>}
  {layout.ringing&&<Bell key="bell" position={[65,0,.4]} angle={Math.sin(t*19)*.5*Math.exp(-t*.73)}/>}
  {layout.classKids&&students.map(({p,c},i)=><MinecraftAvatar key={i} position={p} scale={.63} outfit="hoodie" colors={{torso:c}} rotationY={.12*(i-2)} animation="sit" face={i%2?'wow':'calm'} time={t}/>)}
  {layout.footprints&&<group key="prints" position={[95,.022,-.38]}>
    {Array.from({length:12},(_,i)=>i/14<p+.22&&<Block key={i} position={[(-1+2*(i%2))*.29+(i%4>=2?.076:-.076),.003,.69-i*.12]} size={[.11,.006,.17]} color={i%2?'#736c66':'#847268'} opacity={.75}/>)}
  </group>}
</>;}
