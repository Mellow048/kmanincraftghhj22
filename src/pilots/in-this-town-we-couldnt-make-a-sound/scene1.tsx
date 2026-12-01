import { actionProgress, Block, cam, MinecraftAvatar, storyScene, Vox } from '../../engine';
import type { ShotSubject, Timing, Vec3 } from '../../engine';
import { Catch, childMark, mix, Parcel, Spoon, Warden } from './kit';
import clock from './timing.json';

export const timing = clock as Timing;
const spoon:ShotSubject={key:'spoon',center:[0,.04,0],size:[.21,.23,.11]};
const boy:ShotSubject={key:'boy',center:[0,1.54,0],size:[.47,.47,.46]};
const dad:ShotSubject={key:'dad',center:[0,2.46,.14],size:[1.07,.86,.62]};
const mum:ShotSubject={...dad,key:'mum',center:[0,2.56,.025]};
const neighbor:ShotSubject={...mum,key:'vendor'};
const courier:ShotSubject={...mum,key:'courier'};

function Family({t}:{t:number}) { return <>
  <group key="dad" position={[.65,.04,-.38]} rotation={[0,-.20*actionProgress(t,.07,.54,'outSine'),0]}>
    <Warden at={[0,0,0]} yawHead={-.39+.25*actionProgress(t,.12,.4,'outCubic')} reach={[-.69,.90+.26*actionProgress(t,.2,.44,'outCubic'),.62]} />
    <Spoon at={[-.69,.975+.26*actionProgress(t,.2,.44,'outCubic'),.65]} angle={-1.20}/>
  </group>
  <MinecraftAvatar key="boy" position={childMark} scale={.68} rotationY={.77} animation="peek" lookAt={[.65,2.5,-.38]} time={t} face="uneasy" colors={{torso:'#edbe4c',arms:'#d99c34',legs:'#354f6a'}}/>
</>; }

function Market({t, reactive=false}:{t:number;reactive?:boolean}) {
  const u=actionProgress(t,0,2.2), moving=mix([.55,.04,-4.35],[-.66,.04,-1.62],u);
  const turn=reactive?actionProgress(t,.49,.20,'outCubic'):0;
  const vendorGesture=(reactive?1-turn:1)*actionProgress(t,0,.52,'outSine');
  return <>
    <group key="vendor" position={[-2.51,.04,-2.06]} rotation={[0,.78,0]}><Warden at={[0,0,0]} bib="#a97162" yawHead={.28-1.24*turn} trade={vendorGesture*.86}/></group>
    <Warden at={[-1.29,.04,-1.89]} yaw={-1.58} bib="#666ba4" yawHead={.27+.90*turn} trade={vendorGesture*.55} />
    <group key="courier" position={moving} rotation={[0,-.43,0]}>
      <Warden at={[0,0,0]} yawHead={1.18*turn} stride={t*6.7} reach={[-.48,1.11+Math.sin(t*6.7)*.03,.51]}/>
      <Parcel at={[-.42,1.36+Math.sin(t*6.7)*.03,.53]} />
    </group>
    <Warden at={[3.31,.04,-2.51]} yaw={-.47} bib="#497f78" yawHead={-.91*turn} trade={vendorGesture*.48}/>
    <Warden at={[2.05,.04,-5.84]} yaw={.68} yawHead={-.81*turn} stride={t*2.2} />
  </>;
}

const mark:Vec3=[2.01,.13,-1.06];

export const scene1 = storyScene(timing, {
  id:'scene1',
  title:'The town that never makes a sound',
  shots:[
    {
      cue:'1.rule', zone:'market', subjects:[spoon],
      from:[.13,.54,2.39],
      target:[-.18,.68,.53], fov:36, locked:true,
      note:'Start with the spoon already falling. Linger at floor level just long enough to see the giant hand close around it.',
      stage:(t)=>Catch({clock:t}),
    },
    {
      cue:'1.rule',
      cut:.70, zone:'market', subjects:[spoon,boy,dad],
      ...cam.crane({on:[.11,1.27,.14],onTo:[.11,1.62,.08],dist:5.9,toDist:5.60,yaw:11,fromPitch:3,toPitch:8,fov:43}),
      note:'Continue the same catch as Dad straightens. Widen enough to show the child and horns together; it is his parent, not an attack.',
      stage:(t)=>Catch({clock:t+.70}),
    },
    {
      cue:'1.dad', zone:'market', subjects:[dad,boy],
      ...cam.truck({on:[.07,1.67,.07],by:[-.30,0,0],dist:6.40,yaw:-7,pitch:4,fov:45}),
      note:'Slide from behind the boy to show Dad lifting the spoon out of reach; give the family line a small, clear joke.',
      stage:(t)=>Family({t}),
    },
    {
      cue:'1.dad',
      cut:1.40, zone:'market', subjects:[mum],
      ...cam.orbit({on:[.93,1.70,-1.02],dist:4.95,yaw:31,yawTo:11,pitch:10,fov:43}),
      note:'A reverse angle reveals Mum, sorting parcels in the second stall rather than posing for the lens.',
      stage:(t)=><>
        <group key="mum" position={[.93,.04,-1.08]} rotation={[0,.22,0]}><Warden at={[0,0,0]} bib="#a16755" yawHead={-.25+.31*actionProgress(t,.17,.31,'outCubic')} reach={[-.63,1.13+.13*actionProgress(t,.04,.36,'outSine'),.62]}/></group>
        <Parcel at={[.39,1.40+.13*actionProgress(t,.04,.36,'outSine'),-.35]}/>
        <Vox kind="planks" position={[.43,.52,-.27]} size={[.8,.98,.65]} tint="#82664e"/>
        <Warden at={[2.57,.04,-3.23]} yaw={-.51} trade={actionProgress(t,0,.7)}/>
      </>,
    },
    {
      cue:'1.dad',
      cut:2.70, zone:'market', subjects:[courier,neighbor],
      ...cam.truck({on:[-.98,1.56,-2.43],by:[-.56,0,.38],dist:9.65,yaw:5,pitch:17,fov:53}),
      note:'Pull the stall and passing courier into one trading street. The moving camera shows how many neighbors are Wardens, not just the parents.',
      stage:(t)=>Market({t}),
    },
    {
      cue:'1.move', zone:'market', subjects:[courier,neighbor],
      ...cam.crane({on:[-1.36,1.66,-2.70],onTo:[-1.21,1.69,-2.10],dist:9.65,yaw:3,fromPitch:26,toPitch:18,fov:53}),
      note:'A floor sensor answers a single knock from the right. Heads turn in one wave while the vendor stops mid-transaction.',
      stage:(t)=>{
        const p=actionProgress(t,.33,.65,'outSine');
        return <>
          {Market({t,reactive:true})}
          <Parcel at={[2.20,.17+.37*(1-actionProgress(t,.08,.26,'inCubic')),-.70]}/>
          <Vox kind="basalt" position={mark} size={[.47,.26,.46]} tint="#318483" tile={.41}/>
          {p>0&&p<1&&Array.from({length:9},(_,i)=><Block key={i} position={[mark[0]-p*(.2+i*.20),.095,mark[2]-(i%3)*.15*p]} size={[.08,.037,.08]} color="#a2f9d5" emissive="#56d4cc" emissiveIntensity={.78} opacity={1-p}/>)}
        </>;
      },
    },
    {
      cue:'1.catch', zone:'market', subjects:[spoon],
      ...cam.push({on:[-.15,1.01,.56],dist:2.45,to:2.45,yaw:38,pitch:25,fov:39}), locked:true,
      note:'Return to the already-caught spoon, not a replay. Dad turns it across the wool seam instead of letting it touch stone.',
      stage:(t)=>Catch({clock:1.02+t*.5}),
    },
  ],
});
