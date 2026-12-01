import { actionProgress, Block, cam, storyScene, Vox } from '../../engine';
import type { ShotSubject, Timing, Vec3 } from '../../engine';
import { Boy, Catch, GateStop, MarketStop, childMark, mix, Parcel, Warden } from './kit';
import clock from './timing.json';

export const timing = clock as Timing;
const spoon:ShotSubject={key:'spoon',center:[0,.03,.01],size:[.119,.259,.072]};
const boy:ShotSubject={key:'boy',center:[0,1.54,0],size:[.44,.43,.44]};
const mum:ShotSubject={key:'mum',center:[0,2.14,.07],size:[.95,1.10,.70]};
const crate:ShotSubject={key:'crate',center:[0,0,0],size:[.38,.35,.35]};
const horizon:ShotSubject={key:'lane',center:[0,0,0],size:[1.58,.043,.54]};

const drop=7.91;
const mumAt:Vec3=[.76,.04,-2.15];
const stone:Vec3=[1.48,.176,-1.28];
const wood:Vec3=[.89,1.25,-1.30];
const clue:Vec3=[1.90,.30,-7.9];
const jazz=(t:number,a:number,b:number)=>actionProgress(t,a,b,'outCubic');

// Use the same time and blocking in the shot/reverse. The prop never restarts a drop on the cut.
function Market(t:number) {
  const setDown=actionProgress(t,5.88,.49,'inOutSine');
  const slip=actionProgress(t,7.52,drop-7.52,'inCubic');
  const braced=jazz(t,drop+.09,.13)-jazz(t,9.14,.48);
  const mumTurn=jazz(t,drop+.14,.17)-.87*actionProgress(t,9.46,.55,'inOutSine');
  const vendorTurn=jazz(t,drop+.25,.16)-.92*actionProgress(t,9.51,.52,'inOutSine');
  const wake=actionProgress(t,drop,.14,'outCubic')*(1-actionProgress(t,drop+.20,.38,'outSine'));
  const look=t<drop ? wood : t<11.44 ? mix(stone,[.65,2.0,-2.15],jazz(t,9.3,.55)) : clue;
  const carry=mix([.76,1.66,-1.38],wood,setDown);
  const parcelAt=mix(carry,stone,slip);
  const u=actionProgress(t,4.38,1.64);
  return <>
    {Boy({feet:[MarketStop[0]-.21*braced,MarketStop[1],MarketStop[2]+.10*braced],t,look,
      surprise:braced,walk:t<4.21,exit:t>=11.44,yaw:.38+.40*jazz(t,9.15,.53)})}
    <group key="mum" position={mumAt} rotation={[0,.43+.96*mumTurn,0]}>
      <Warden at={[0,0,0]} scale={.89} yawHead={-.51+.49*mumTurn} crouch={.21+.15*setDown+.37*mumTurn}
        reach={[.02,1.35-.41*setDown+.35*mumTurn,.73]} bib="#a86246" coat="#394641" alert={wake} horn={.83}/>
    </group>
    <Warden at={[-1.83,.04,-2.91]} scale={.82} yaw={.78+.33*vendorTurn} yawHead={-.47+.77*vendorTurn}
      crouch={.45-.36*vendorTurn} trade={.35*(1-vendorTurn)} coat="#36455c" bib="#5b627a" alert={wake*.64} horn={.73}/>
    <Warden at={mix([2.75,.04,-5.19],[-.07,.04,-5.88],u)} yaw={-1.81+vendorTurn*.71}
      stride={u*14} crouch={.08} scale={.93} coat="#344b49" bib="#5d7459" horn={.91}/>
    <Warden at={[-1.79,.04,-6.62]} yaw={1.37} yawHead={.29} scale={.77} trade={.46} coat="#4a434d" horn={.75}/>
    <group key="crate" position={parcelAt} rotation={[0,.21,(slip-jazz(t,drop,.20))*.41]}><Parcel at={[0,0,0]}/></group>
    {wake>.005&&Array.from({length:7},(_,i)=><Block key={i} position={[stone[0]-(.31+i*.22)*jazz(t,drop,.48),.050,stone[2]-(i%3)*.16]}
      size={[.12,.033,.11]} color="#b6efc4" emissive="#42a78e" emissiveIntensity={.62} opacity={wake}/>)}
    <Vox key="lane" kind="wool" tint="#a68454" position={[.15,.023,-5.42]} size={[1.58,.043,.54]} tile={.6}/>
  </>;
}

export const scene1=storyScene(timing,{
  id:'scene1', title:'The town that never makes a sound',
  shots:[
    {
      cue:'1.rule',zone:'market',subjects:[spoon],focus:[{key:'spoon',minFill:[.10,.085]}],
      ...cam.hold({on:[-.19,.84,.62],dist:1.72,yaw:13,pitch:5,fov:39}),
      note:'Find the spoon first, close and against a dark surface. Drop through clean negative space into the reaching palm; there is no floor contact.',
      stage:(_, {sceneTime})=>Catch(sceneTime),
    },
    {
      cue:'1.rule',cut:.59,zone:'market',subjects:[boy],focus:[{key:'boy',minFill:[.14,.095],during:[0,1.32]}],
      ...cam.hold({on:[-.47,1.32,.33],dist:3.45,yaw:44,pitch:4,fov:41}),
      note:'Cut after the catch to the kid’s face, with an unmistakable Warden shoulder on the right. He flinches back, follows the hand up and realizes Dad was helping.',
      stage:(_, {sceneTime})=>Catch(sceneTime),
    },
    {
      cue:'1.dad',zone:'market',subjects:[boy],focus:[{key:'boy',minFill:[.095,.062],during:[.06,1.1]}],
      ...cam.during(cam.truck({on:[-.68,1.33,-.32],by:[0,0,-1.22],dist:4.54,yaw:44,pitch:7,fov:43}),.08,1.10),
      note:'Follow the kid into a parcel counter, not a row of posed faces. Two steps past a post add depth. When he stops, Mum and the parcel become the picture.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
    {
      cue:'1.dad',cut:2.70,zone:'market',subjects:[mum,crate],focus:[{key:'mum',minFill:[.125,.103]}],
      ...cam.hold({on:[.84,1.54,-1.87],dist:4.65,yaw:4,pitch:12,fov:47}),
      note:'The market has different jobs: apron at the counter, folded hands by a stall, and a courier crossing far behind. Keep the parcel on the near side of the picture.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
    {
      cue:'1.move',zone:'market',subjects:[crate],focus:[{key:'crate',minFill:[.13,.11]}],
      ...cam.hold({on:[1.26,.77,-1.22],dist:3.18,yaw:7,pitch:8,fov:41}),
      note:'Distinct cut to the parcel, with patterned wool ending next to bare stone. Keep the whole fall and stone strike on screen; the sculk flickers only after contact.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
    {
      cue:'1.move',cut:.62,zone:'market',subjects:[mum],focus:[{key:'mum',minFill:[.125,.12],during:[0,1.3]}],
      ...cam.hold({on:[.71,1.58,-2.02],dist:4.55,yaw:-9,pitch:5,fov:44}),
      note:'Mum snaps toward the noise, the Warden behind turns a beat later, and the boy jumps back. The apron and horns turn in silhouette against the far lamp, then everyone stops.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
    {
      cue:'1.catch',zone:'market',subjects:[boy],focus:[{key:'boy',minFill:[.085,.058],during:[.14,1.4]}],
      ...cam.during(cam.truck({on:[-.67,1.30,-2.01],by:[0,0,-1.55],dist:4.52,yaw:46,pitch:9,fov:42}),.30,1.73),
      note:'Stay with the boy after the commotion from the side and behind. Follow as he leaves the counter and stops at the end of the wool; aim his eyeline beyond the gate before showing that direction.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
    {
      cue:'1.glimpse',zone:'market',subjects:[horizon],focus:[{key:'lane',minFill:[.30,.034]}],
      ...cam.during(cam.pan({from:[.03,2.25,-2.48],on:[.15,.43,-5.55],onTo:[.25,.73,-6.01],fov:55}),0,.48),
      stillReason:'camera-reveal',
      note:'Reverse along the kid’s eyeline. Leave his yellow shoulder in foreground; what he is looking at is the last piece of wool and the broken path beyond, not a cutaway chest.',
      stage:(_, {sceneTime})=>Market(sceneTime),
    },
  ],
});
