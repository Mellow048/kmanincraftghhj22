import { actionProgress, Block, cam, storyScene, Vox } from '../../engine';
import type { ShotSubject, Timing, Vec3 } from '../../engine';
import { Boy, Catch, childMark, mix, Parcel, Warden } from './kit';
import clock from './timing.json';

export const timing = clock as Timing;
const spoon:ShotSubject={key:'spoon',center:[0,.04,0],size:[.21,.23,.11]};
const boy:ShotSubject={key:'boy',center:[0,1.50,0],size:[.45,.43,.43]};
const dad:ShotSubject={key:'dad',center:[0,2.14,.25],size:[1.30,1.24,.75]};
const mum:ShotSubject={key:'mum',center:[0,2.53,.025],size:[1.23,.92,.65]};
const crate:ShotSubject={key:'crate',center:[0,0,0],size:[.38,.35,.35]};
const chest:ShotSubject={key:'chest',center:[0,.19,0],size:[.86,.55,.65]};

// Everybody and everything is sampled on one time line. The knock insert
// changes the vantage point, not the kid's route or the crate's position.
const drop = 7.88;
const station:Vec3=[.94,.04,-1.8];
const crateMark:Vec3=[1.48,.173,-.79];
const poster:Vec3=[.08,.04,-3.33];
function Market(t:number, pulse=false) {
  const place=actionProgress(t,6.35,.52,'outSine');
  const slip=actionProgress(t,7.58,drop-7.58,'inCubic');
  const rock=actionProgress(t,drop,.26,'outCubic');
  const notice=actionProgress(t,drop+.10,.16,'outCubic')-actionProgress(t,10.4,.68,'inOutSine');
  const flinch=actionProgress(t,drop+.16,.15,'outCubic')-actionProgress(t,9.4,.32,'outSine');
  const exit=actionProgress(t,11.9,1.18,'linear');
  const look:Vec3=t<7.9?[.83,1.64,-1.64]:mix(crateMark,[1.10,.24,-4.1],exit);
  const mumYaw=.63+.45*notice;
  const hand:Vec3=[-.44+.14*place,1.08+.05*place+.44*notice,.79+.10*place];
  const carry:Vec3=[station[0]+hand[0]*Math.cos(.63)+hand[2]*Math.sin(.63),station[1]+1.08+.05*place+.24,
    station[2]-hand[0]*Math.sin(.63)+hand[2]*Math.cos(.63)];
  const parcelAt=mix(carry,crateMark,slip);
  const noise=actionProgress(t,drop,.53,'outSine');
  return <>
    {t<3.77 ? Boy({feet:childMark,t,look,surprise:0,walking:true}):
      Boy({feet:[-.12-.21*flinch+.08*exit,.04,-1.20-1.51*exit],t,look,surprise:flinch,departure:t>=11.9})}
    {t<5.1 && <Warden at={[-.72,.04,-2.86]} yaw={.53} yawHead={.3+.27*place} stride={t*4} bib="#78665a" />}
    <group key="mum" position={station} rotation={[0,mumYaw,0]}>
      <Warden at={[0,0,0]} yawHead={-.24+1.05*notice} crouch={.08+.17*place*(1-notice)} bib="#ad715b"
        reach={hand} trade={.38*place*(1-notice)}/>
    </group>
    <Warden at={[-1.32,.04,-2.36]} yaw={1.16-.63*notice} yawHead={-.24+.54*notice} bib="#7a618c" trade={.7*place*(1-notice)}/>
    <Warden at={[1.89,.04,-3.24]} yaw={-.72+.47*notice} yawHead={.34+.23*notice} bib="#567d79" trade={.53*place*(1-notice)} />
    <Warden at={poster} yaw={-.03+1.18*notice} yawHead={-.24+.61*notice} scale={.92} trade={.59*place*(1-notice)}/>
    <group key="crate" position={parcelAt} rotation={[0,.17,slip*(1-rock)*.43]}><Parcel at={[0,0,0]}/></group>
    {pulse&&noise>0&&noise<1&&Array.from({length:8},(_,i)=><Block key={i} position={[crateMark[0]-noise*(.3+i*.20),.055,crateMark[2]-(i%3)*.16*noise]} size={[.105,.04,.11]} color="#a2f9d5" emissive="#56d4cc" emissiveIntensity={.78} opacity={1-noise}/>)}
  </>;
}

export const scene1 = storyScene(timing, {
  id:'scene1', title:'The town that never makes a sound',
  shots:[
    {
      cue:'1.rule', zone:'market', subjects:[spoon,boy,dad],
      ...cam.hold({on:[.08,1.40,.24],dist:5.35,yaw:2,pitch:3,fov:45}),
      note:'Share the picture: falling spoon between the kid and the Warden. The catch takes less than a third of a second; stay for the flinch and the gentle look back.',
      stage:(_, {sceneTime})=>Catch(sceneTime),
    },
    {
      cue:'1.dad', zone:'market', subjects:[boy,mum],
      ...cam.during(cam.truck({on:[.29,1.55,-.90],by:[-.15,0,-1.05],dist:6.50,yaw:8,pitch:8,fov:50}),.04,1.15),
      note:'Follow the boy past a stall post into his mother’s transaction. Stop when he stops, then let the parcel and the two neighbors carry the frame.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
    {
      cue:'1.move', zone:'market', subjects:[crate],
      ...cam.hold({on:[1.43,.81,-.77],dist:2.95,yaw:12,pitch:9,fov:42}),
      note:'The parcel falls out of the transaction onto bare stone. Show the point of impact and the first cyan vibration before cutting away.',
      stage:(_, {sceneTime})=>Market(sceneTime,true),
    },
    {
      cue:'1.move',
      cut:.53,
      through:'1.catch',
      zone:'market', subjects:[boy,mum],
      ...cam.hold({on:[.19,1.56,-1.47],dist:5.96,yaw:-8,pitch:9,fov:51}),
      note:'The wide is the consequence: the three distracted Wardens turn together, the boy recoils, and the market goes still. Hold past the next line; let him look beyond the wool at the end.',
      stage:(_, {sceneTime})=>Market(sceneTime,true),
    },
    {
      cue:'1.glimpse', zone:'bridge', subjects:[chest],
      ...cam.during(cam.truck({on:[.44,.58,-.14],by:[.24,0,.08],dist:3.35,yaw:5,pitch:13,fov:40}),0,.53),
      stillReason:'camera-reveal',
      note:'End on a new question: beyond the last scrap of wool, the camera slides past a crumbling pillar to show green caught in a chest latch. No extra spoken line.',
      stage:()=> <group key="chest" position={[.55,.04,-.16]}>
        <Vox kind="planks" size={[.80,.41,.61]} position={[0,.205,0]} tint="#ad7c48" tile={.53}/>
        <Vox kind="darkPlanks" size={[.82,.16,.63]} position={[0,.47,0]} tint="#835333" tile={.48}/>
        <Block position={[0,.34,.322]} size={[.145,.16,.026]} color="#e1a869"/>
        <Block position={[.11,.39,.332]} size={[.12,.11,.043]} rotation={[0,0,.39]} color="#95f1a5" emissive="#37ae8a" emissiveIntensity={.38}/>
      </group>,
    },
  ],
});
