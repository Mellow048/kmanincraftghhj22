import { Euler, Vector3 } from 'three';
import { groundedHip, PX } from '../../engine/footing';
import { Block, MinecraftAvatar, SolidBox, Vox, blendPose, gaitPose, getPose, moveBetween, type Pose, type Vec3 } from '../../engine';
import { Skeleton } from '../../../Topics/InThisTown';
import { joint } from '../../pilots/bridge-opening-proof/film';
import { aimHand, between, ease, grip, trayKneel } from '../../pilots/directing-proof/blocking';
import { spanCenter } from './world';

export const pulse=(t:number,mark:number,before=.13,after=.18)=>ease(t,mark-before,mark)*(1-ease(t,mark,mark+after));
const taps=(t:number,marks:number[])=>Math.max(...marks.map(mark=>pulse(t,mark,.13,.16)));
export const contacts={dayHeel:[14.58,14.93],dayReply:[15.63,16.03],stormKnocks:[32.66,33.08,33.54],detach:36.86,splash:37.50,throw:41.76,ropeLand:42.78,catch:57.98,heel:[67.03,67.43],reply:[68.66,68.99],release:83.47,lastSplash:84.43,shoe:[89.97,90.44],answer:[92.03,92.46]};
const {dayHeel,dayReply,stormKnocks,detach,splash,throw:send,ropeLand,heel,reply,release,shoe,answer}=contacts;
export function spanDrop(t:number) {
  return .09*pulse(t,50.57,.31,.65)+.66*ease(t,53.37,54.92)-.41*ease(t,57.83,58.58)+1.39*ease(t,release,84.57);
}
export function spanMark(t:number):Vec3 { return [spanCenter[0],spanCenter[1]-spanDrop(t),spanCenter[2]]; }
const hook=(t:number)=>ease(t,48.9,49.94)*(1-ease(t,52.88,53.46))+ease(t,56.77,57.98)*(1-ease(t,82.97,release));
const railGrab:Vec3=[.76,.49,-.87];
const ropeRest:Vec3=[.15,.08,-.23];
const dadStand:Vec3=[-.86,0,1.56];
const dadYaw=Math.PI+.1;
// Two fully extended block arms meet at a common point in their reach circles.
// The approaching hands fan into that point before rope ownership changes.
function shoulder(position:Vec3,yaw:number,pose:Pose,side:1|-1) {
  const angles:Vec3=[pose.bodyPitch,pose.bodyYaw,pose.bodyRoll];
  return new Vector3(side*6*PX,12*PX,0).applyEuler(new Euler(...angles))
    .add(new Vector3(0,groundedHip(pose,angles,true),0))
    .applyAxisAngle(new Vector3(0,1,0),yaw).add(new Vector3(...position));
}
function handoff(a:Vector3,b:Vector3,near:Vec3):Vec3 {
  const diff=b.clone().sub(a), half=diff.length()/2, middle=a.clone().lerp(b,.5);
  const r=11*PX;
  if(half>=r)return middle.toArray();
  const axis=diff.normalize(), toward=new Vector3(...near).sub(middle);
  toward.addScaledVector(axis,-toward.dot(axis)).normalize();
  return middle.addScaledVector(toward,Math.sqrt(r*r-half*half)).toArray();
}
const misty='#94c4d9';

function Deck(t:number) {
  const center=spanMark(t);
  const loose=1.49*ease(t,detach,splash);
  const yRotation=.19*ease(t,detach,splash);
  const nail=.12*ease(t,30.67,31.79);
  return <>
    {t<84.9&&<group key="span" position={center} rotation={[.11*pulse(t,50.57)+.16*ease(t,54.1,55.1)-.12*ease(t,57.9,58.5),0,.08*pulse(t,50.57)]}>
      {[-.55,.55].map(x=><Vox key={x} kind="log" position={[x,-.148,0]} size={[.19,.18,1.28]} tint="#51465a" />)}
      {[-.50,-.16,.50].map(z=><Vox key={z} kind="planks" position={[0,-.01,z]} size={[1.71,.18,.326]} tint="#8b6b65" />)}
      <SolidBox name="dipping section left" position={[-.54,-.16,0]} size={[.16,.22,1.28]} />
      <SolidBox name="dipping section right" position={[.54,-.16,0]} size={[.16,.22,1.28]} />
    </group>}
    {t<37.79&&<group key="loose-board" position={[.15*loose,center[1]-loose,center[2]+.17]} rotation={[.63*loose,yRotation,-.34*loose]}>
      <Vox kind="planks" size={[1.71,.175,.326]} tint="#9b7561" />
      <Block key="nail" position={[.493,.089+nail,.052]} size={[.044,.054+nail,.044]} color="#858493" metalness={.22} />
    </group>}
  </>;
}
function wet(t:number) {
  const storm=ease(t,24.82,26.49)*(1-ease(t,83.7,89.3));
  if(storm<=0)return null;
  const flood=-1.54+.43*storm;
  const foam=Math.max(pulse(t,splash,.06,.42),pulse(t,contacts.lastSplash,.06,.51));
  return <>
    <Block key="water" position={[0,flood,-.81]} size={[18,.02,3.44]} color="#5f8c9d" />
    {Array.from({length:16},(_,i)=><Block key={i} size={[.35+i%4*.13,.009,.028]} color={i%3?'#76a4b1':'#b3c9cf'} position={[-5.1+((i*.72+t*.79)%10.1),flood+.015,-2.33+i%9*.36]} />)}
    {Array.from({length:19},(_,i)=><Block key={`rain${i}`} size={[.013,.09+i%3*.07,.013]} position={[i%7*.81-2.21,((i*1.17-t*2.9)%4.6+4.6)%4.6-.65,(i*.91)%5.9-2.71]} rotation={[0,0,-.13]} color={misty} transparent opacity={storm*.48} castShadow={false} />)}
    {foam>0&&Array.from({length:8},(_,i)=><Block key={`foam${i}`} size={[.092,.042,.092]} position={[(i%4-1.5)*(.14+.16*foam),flood+.03+.38*foam*((i%3+2)/4),-.92+(i/7-.5)*(.83+.40*foam)]} color="#b7d2de" castShadow={false} />)}
  </>;
}

function Spider(t:number,back:Vec3,bi:number,look:number,step:number) {
  const skin='#3e3d48', bone='#2b2c3a';
  const braced=hook(t);
  const leftBrace=ease(t,46.11,49.92)*(1-ease(t,81.06,83.30));
  const rim:Vec3=[.56,spanMark(t)[1]-.12,-.71];
  const card=taps(t,[...dayReply,...reply,...answer]);
  const feet=back[1]-.28;
  return <group key="mum" position={back}>
    <group rotation={[0,0,bi*Math.PI]}>
      <Block position={[0,.012,-.43]} size={[.67,.47,.79]} color={skin} />
      <Block position={[0,.208,-.43]} size={[.43,.142,.54]} color="#514d5e" />
      <group position={[0,.04*card,.16]} rotation={[.20*card,look,0]}>
        <Block size={[.47,.43,.45]} color={skin} />
        <group key="eyes" position={[0,.026,.227]}>
          {[-1,1].flatMap(k=>[[.14,.073,.072],[.075,.002,.088],[.188,.126,.040]].map(([a,b,s])=><Block key={`${k}/${a}`} position={[k*a,b,.009]} size={[s,s,.019]} color="#a41740" emissive="#e3294d" emissiveIntensity={1.25} castShadow={false} />))}
        </group>
      </group>
    </group>
    {[-1,1].flatMap(k=>[0,1,2,3].map(i=>{
      const swing=Math.sin(step*11+k*i+Math.PI*(i%2))*.14;
      const a:Vec3=[k*.22,0,.11-i*.16];
      const b:Vec3=[k*(.44+.069*i),.10+.05*bi,(1.1-i)*.22+swing*.56];
      const free:Vec3=[k*(.61+.058*i),feet-back[1]+.48*bi+swing*.23+(i===0?.21*card:0),(1.32-i)*.35+swing];
      const pin:Vec3=k===1&&i===0?rim:[-.48,-.81,-1.304];
      const weight=k===1&&i===0?braced:k===-1&&i>1?leftBrace*.96:0;
      const end=between(free,[pin[0]-back[0],pin[1]-back[1],pin[2]-back[2]],weight);
      return <group key={`${k}/${i}`}>{joint(a,b,.105,bone,'upper')}{joint(b,end,.081,skin,'lower')}{k===1&&i===0&&<group key="tip" position={end} />}</group>;
    }))}
    <group key="saddle" position={[0,.245,-.43]} />
  </group>;
}
const soon=(a:Vec3,b:Vec3,t:number,start:number,end:number)=>moveBetween(a,b,t,start,end);
const bodySize=(t:number)=>getPose('idle',t*.1);
const watch=(t:number,move:ReturnType<typeof moveBetween>,creep=false)=>move.moving?gaitPose(creep?'creep':'walk',move.animDistance):bodySize(t);
function person(name:'boy'|'kit',position:Vec3,yaw:number,pose:Pose,target:Vec3,alarm:boolean,travel:number) {
  const boy=name==='boy';
  return <MinecraftAvatar key={name} position={position} rotationY={yaw} pose={pose} animation={travel>0?'walk':'idle'} animDistance={travel} plantFeet breath={0} weightShift={0}
    lookAt={target} face={alarm?'wow':'calm'} colors={boy?{torso:'#c88b47',arms:'#b98455',legs:'#414a6e'}:{torso:'#538eb0',arms:'#738faa',legs:'#413c5b'}} shoes={boy?'#d6bc96':'#e7cba5'} />;
}
function Lantern(position:Vec3) {
  return <group key="lantern" position={position}>
    <Block position={[0,-.02,0]} size={[.195,.22,.18]} color="#f1bc73" emissive="#ef993f" emissiveIntensity={.78} />
    <Block position={[0,.106,0]} size={[.24,.052,.23]} color="#594458" />
    <Block position={[0,-.144,0]} size={[.24,.05,.23]} color="#594458" />
    <Block position={[0,.157,0]} size={[.052,.101,.049]} color="#554354" />
    <pointLight color="#ffbc7d" intensity={2.7} distance={4.8} />
  </group>;
}

export function riverStage(t:number) {
  const daytime=t<24.8333;
  const daylightWalk=soon([.23,0,.48],[.20,0,-2.89],t,16.78,21.61);
  const backtrack=soon([-.28,0,-.12],[-.32,0,1.33],t,33.68,34.71);
  const approach=soon(backtrack.position,[-.25,0,-.10],t,64.76,66.42);
  const crawl=ease(t,64.54,65.09)*(1-ease(t,79.94,81.93));
  const standAfter=soon(approach.position,[-.43,0,1.55],t,80.24,82.13);
  const giveKitRoom=soon(standAfter.position,[-1.75,0,1.67],t,85.68,87.16);
  const boyMove=daytime?daylightWalk:t<64.65?backtrack:t<80.24?approach:t<85.68?standAfter:giveKitRoom;
  let bp:Vec3=boyMove.position;
  const boyYaw=daytime?Math.PI-.13:Math.PI+.11+(Math.PI-.11)*ease(t,33.45,33.77)*(1-ease(t,64.55,65.18))+(Math.PI-.11)*ease(t,80.33,81.03)-1.48*ease(t,85.32,85.76)+2.38*ease(t,87.26,87.61);
  const tap=taps(t,[...dayHeel,...heel]);
  bp=[bp[0],bp[1]+.083*tap,bp[2]];

  const spiderUnder=soon([.32,-.59,.48],[.25,-.60,-2.17],t,16.80,19.94);
  const emerge=soon([.86,-.97,-1.33],[.72,-.72,-.74],t,46.02,48.18);
  const lift=ease(t,70.63,72.21);
  const liftBack:Vec3=[emerge.position[0]-.16*lift,emerge.position[1]+.53*lift,emerge.position[2]+.18*lift];
  const carry=soon(liftBack,[.35,.28,1.60],t,80.31,81.88);
  const lower=soon(carry.position,[.92,-.38,.68],t,83.18,86.00);
  const sp=daytime?spiderUnder.position:t<80.30?liftBack:t<83.18?carry.position:lower.position;
  const step=daytime?spiderUnder.animDistance:carry.animDistance+lower.animDistance;

  const dayKit=soon([-.26,0,2.51],[-.29,0,-.70],t,19.72,24.82);
  const crossKit=soon([.18,0,-2.24],[.41,0,-1.01],t,28.63,30.21);
  const fatalStep=soon(crossKit.position,[.46,0,-.65],t,34.73,35.88);
  const fall=ease(t,36.88,38.14);
  const hangY=-.78-.15*pulse(t,54.89,.67,.41);
  const legs=.07*taps(t,[38.42,39.18,39.94,40.82,55.30,55.71]);
  const hanging:Vec3=[fatalStep.position[0]+.09*fall,hangY*fall+legs,fatalStep.position[2]-.04*fall];
  const mount=ease(t,77.40,79.83);
  const saddle:Vec3=[sp[0],sp[1]+.278,sp[2]-.43];
  let kp=daytime?dayKit.position:between(hanging,saddle,mount);
  const dismount=ease(t,81.52,82.02);
  kp=between(kp,[.48,0,1.42],dismount);
  const kitYaw=daytime?Math.PI-.1:.20-2.53*ease(t,37.06,38.68)-1.08*ease(t,77.80,79.45)+2.20*ease(t,81.65,82.58);
  const grab=ease(t,37.47,38.36)*(1-ease(t,77.72,78.79));
  const reachRope=ease(t,43.85,44.49)*(1-ease(t,45.13,45.73))+ease(t,74.87,75.58)*(1-ease(t,79.21,80.08));
  const scared=blendPose(watch(t,daytime?dayKit:t<34.5?crossKit:fatalStep),getPose('scared',0),fall*(1-mount));
  const ridePose=blendPose(scared,getPose('sit',0),.50*mount*(1-dismount)+.79*ease(t,85.17,86.11));
  const shoeAt:Vec3=[-.22,.15,1.56];
  const shoeTap=taps(t,shoe);
  const shoeTake=ease(t,87.28,88.38)*(1-ease(t,91.48,92.23));
  const pinned=aimHand(kp,kitYaw,ridePose,1,railGrab);
  const wrist=grip(kp,kitYaw,pinned,1);
  kp=kp.map((x,i)=>x+(railGrab[i]-wrist[i])*grab) as Vec3;
  const kp0=aimHand(kp,kitYaw,ridePose,1,railGrab,grab);
  const boyBase=blendPose(watch(t,boyMove,crawl>.5),trayKneel(),.75*crawl);
  const pass=ease(t,74.87,75.58)*(1-ease(t,75.61,75.94));
  const meet=handoff(shoulder(bp,boyYaw,boyBase,-1),shoulder(kp,kitYaw,kp0,-1),[.30,.66,-.48]);
  const rescueHold=ease(t,64.38,65.17)*(1-ease(t,75.61,76.18));
  const boyHold:Vec3=[bp[0]+.37,.59,bp[2]-.27];
  const boyPose=aimHand(bp,boyYaw,boyBase,-1,between(boyHold,meet,pass),rescueHold);
  const boyGrip=grip(bp,boyYaw,boyPose,-1);
  const tension=ease(t,75.62,76.40);
  const kitReach=between(meet,[-.46,.98,.46],tension);
  const kp1=aimHand(kp,kitYaw,kp0,-1,t<73?ropeRest:kitReach,reachRope);
  const tapPose=blendPose(kp1,{...trayKneel(),bodyPitch:1.02},.96*shoeTap);
  const kitPose=aimHand(kp,kitYaw,tapPose,1,between([.33,.61,1.11],shoeAt,shoeTap),shoeTake);
  const kitGrip=grip(kp,kitYaw,kitPose,1);
  const kitRopeGrip=grip(kp,kitYaw,kitPose,-1);
  const dadWalk=soon([-.87,0,2.49],dadStand,t,27.19,28.86);
  const dadLean=soon(dadWalk.position,[-.94,0,1.88],t,76.41,77.03);
  const power=taps(t,stormKnocks);
  const cast=pulse(t,send,.33,.32);
  const gather=soon(dadLean.position,[-.94,0,2.30],t,81.85,82.86);
  const makeSpace=soon(gather.position,[-1.63,0,2.79],t,85.12,86.85);
  const dp=makeSpace.position;
  const dYaw=dadYaw-2.88*ease(t,76.33,76.44)-1.18*ease(t,84.82,85.18)+2.41*ease(t,86.84,87.26);
  const dadWalkClock=dadWalk.animDistance+dadLean.animDistance+gather.animDistance+makeSpace.animDistance;
  const raised=.33+.45*Math.max(power,cast,.53*ease(t,62.3,63.08));
  const gait=dadWalkClock*5.2;
  const skeletonHand=(side:1|-1,angle:number):Vec3=>new Vector3(0,-12*PX,0)
    .applyEuler(new Euler(angle,0,0)).add(new Vector3(side*5*PX,11*PX,0))
    .applyEuler(new Euler(0,0,Math.sin(gait)*.03))
    .add(new Vector3(0,12*PX+Math.abs(Math.sin(gait))*.03+Math.sin(t*1.3)*.005,0))
    .applyAxisAngle(new Vector3(0,1,0),dYaw).add(new Vector3(...dp)).toArray();
  const dadLine=skeletonHand(1,-1.4*raised);
  const lanternGrip=skeletonHand(-1,Math.sin(gait)*.56);
  const lineThrow=ease(t,send,ropeLand);
  const pull=ease(t,62.52,63.86);
  const lineDrop=between(ropeRest, [dadLine[0]+.08,.66,1.03],pull);
  const thrown=between(dadLine,ropeRest,lineThrow);
  const end:Vec3=t<ropeLand?[thrown[0],thrown[1]+.63*Math.sin(lineThrow*Math.PI),thrown[2]]:t<64.55?lineDrop:t<75.61?boyGrip:t<81.91?kitRopeGrip:between(kitRopeGrip,dadLine,ease(t,81.88,82.97));
  const ropeMid=between(dadLine,end,.53);
  ropeMid[1]-=t>76.7?.064:.13;
  const light=Lantern([lanternGrip[0],lanternGrip[1]-.199,lanternGrip[2]]);
  return <>
    {Deck(t)}{wet(t)}
    {person('boy',bp,boyYaw,boyPose,t<24.83?sp:t<35?[.40,.72,-1.0]:kp,t>=32.3&&t<79.4,boyMove.moving?boyMove.animDistance:0)}
    {person('kit',kp,kitYaw,kitPose,t<24.83?bp:t<46?railGrab:sp,t>=36.5&&t<80.28,(daytime?dayKit:t<34.7?crossKit:fatalStep).moving?(daytime?dayKit:t<34.7?crossKit:fatalStep).animDistance:0)}
    {!daytime&&<Skeleton key="dad" position={dp} rotationY={dYaw} walk={dadWalkClock}
      raise={raised} scarf="#69928e" lookAt={power>.01?[-1.14,.95,.85]:kp} />}
    {(daytime||t>=45.4)&&Spider(t,sp,daytime?1:0,daytime?.91:1.28-.48*lift-1.48*ease(t,79.82,80.42)*(1-ease(t,82.22,83.10)),step)}
    {!daytime&&light}
    {t>=send-.13&&t<83.12&&<group key="line" position={end}>
      {joint([dadLine[0]-end[0],dadLine[1]-end[1],dadLine[2]-end[2]],[ropeMid[0]-end[0],ropeMid[1]-end[1],ropeMid[2]-end[2]],.042,'#e4c195','rope-a')}
      {joint([ropeMid[0]-end[0],ropeMid[1]-end[1],ropeMid[2]-end[2]],[0,0,0],.042,'#e4c195','rope-b')}
      <Block size={[.105,.091,.133]} color="#dabb8e" />
    </group>}
    <Vox kind="stone" key="shoe-stone" position={[-.14,.005,1.68]} size={[.49,.026,.44]} tint="#606a71" />
    {t>=87.25&&t<92.94&&<group key="shoe" position={[kitGrip[0],kitGrip[1]-.147,kitGrip[2]+.044]} rotation={[.25,.4,-.20]}>
      <Block size={[.208,.135,.31]} color="#ddc29c" /><Block position={[0,-.061,.04]} size={[.219,.045,.33]} color="#98866e" />
    </group>}
    <group key="edge" position={[.56,spanMark(t)[1]-.12,-.71]} />
    <group key="handoff" position={meet} />
    <group key="rail-grab" position={railGrab} />
    <group key="strike" position={[-1.14,.97,.953]} />
  </>;
}
