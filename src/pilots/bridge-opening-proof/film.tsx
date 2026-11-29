import { Euler, Quaternion, Vector3 } from 'three';
import { Block, LightPool, MinecraftAvatar, SolidBox, Torch, Tree, Vox, Zone, blendPose, defineFilm, gaitPose, getPose, moveBetween, storyScene, type ShotSubject, type StoryShot, type Timing, type Vec3 } from '../../engine';
import { Skeleton } from '../../../Topics/InThisTown';
import { between, ease } from '../directing-proof/blocking';

const id='bridge-opening-proof';
const pier:Vec3=[0,-.97,-1.25];
const plank:Vec3=[0,-.083,.45];
const post:Vec3=[-1.14,.47,.85];
const boot:Vec3=[.55,.10,.47];
const knocks=[5.08,5.48,5.94] as const;
const pulse=(t:number,at:number,pre=.14,post=.20)=>ease(t,at-pre,at)*(1-ease(t,at,at+post));
const plankTip=(t:number)=>.025*pulse(t,.33,.18,.30)+.19*pulse(t,5.98,.05,.53)+.23*ease(t,7.51,8.02)*(1-ease(t,8.88,9.34));
const plankTop=(t:number):Vec3=>[.76*Math.cos(plankTip(t)),.76*Math.sin(plankTip(t)),.45];

export const OpeningWorld=()=> <Zone name="crossing">
  <Vox kind="grass" position={[.8,-.57,3.41]} size={[12.2,1.12,4.98]} tint="#687871" />
  <Vox kind="stone" position={[.8,-1.4,3.41]} size={[12.18,.53,4.98]} tint="#52677a" />
  <Vox kind="grass" position={[.0,-.56,-4.86]} size={[11,1.12,4.52]} tint="#657970" />
  <Vox kind="cobble" position={pier} size={[1.49,1.88,.87]} tint="#697c8c" />
  <Vox kind="cobble" position={[0,-1.43,.53]} size={[1.86,.76,.86]} tint="#536778" />
  <SolidBox name="stone abutment" position={[0,-1.43,.53]} size={[1.86,.76,.86]} />
  <Block position={[0,-1.57,-1.18]} size={[16,.10,3.65]} color="#3e6878" />
  {[-1,1].map(k=><Vox key={k} kind="log" position={[.55*k,-.25,-.87]} size={[.19,.20,3.55]} tint="#51465a" />)}
  {Array.from({length:10},(_,i)=><Vox key={i} kind="planks" position={[0,-.10,.79-.34*i]} size={[1.70,.195,.325]} tint={i%2?'#846b65':'#716069'} />).filter((_,i)=>i!==1)}
  <Vox kind="log" position={post} size={[.24,1.19,.20]} tint="#5e4d45" />
  <SolidBox name="knocking post" position={post} size={[.24,1.19,.20]} />
  <Vox kind="log" position={[-1.56,.51,2.48]} size={[.14,1.02,.14]} tint="#705445" />
  <Torch position={[-1.56,1.02,2.48]} light={1.95} />
  <Torch position={[1.04,.26,-2.83]} light={1.6} />
  <pointLight position={[1.95,-.28,.20]} color="#83b2de" intensity={5.1} distance={4.8} />
  <pointLight position={[-.76,1.54,1.25]} color="#f6ca9c" intensity={2.7} distance={4.4} />
  <LightPool position={[-.77,.018,1.42]} width={4.1} depth={2.65} color="#ffcc9b" opacity={.23} />
  {[[2.84,3.47],[-2.99,3.04],[1.96,-3.79],[-1.97,-4.36]].map(([x,z],i)=><Tree key={x} position={[x,0,z]} height={3.9+.3*i} leaf="#304e55" />)}
</Zone>;

const bone='#2b2c3a', skin='#3e3d48';
export function joint(a:Vec3,b:Vec3,width:number,color:string,key:string) {
  const delta=new Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]);
  const length=delta.length();
  const q=new Quaternion().setFromUnitVectors(new Vector3(0,1,0),delta.normalize());
  const e=new Euler().setFromQuaternion(q);
  return <Block key={key} position={between(a,b,.5)} rotation={[e.x,e.y,e.z]} size={[width,length+width*.24,width]} color={color} />;
}
function mum(t:number) {
  const out=ease(t,-.07,.48)*.25+ease(t,1.92,2.62)*.13+ease(t,7.17,8.06)*.22;
  const x=.20+out, y=-.72+.05*ease(t,1.86,2.58), z=.25;
  const up=ease(t,5.49,5.95)*.48+ease(t,7.23,8.01)*.52;
  const grip=between([.98,-.63,.47],plankTop(t),up);
  const local:Vec3=[grip[0]-x,grip[1]-y,grip[2]-z];
  return <group key="mum" position={[x,y,z]}>
    <Block position={[0,.025,-.47]} size={[.64,.48,.75]} color={skin} />
    <Block position={[0,.21,-.47]} size={[.39,.14,.52]} color="#514d5e" />
    <group position={[0,0,.18]} rotation={[0,1.32,0]}>
      <Block size={[.44,.43,.45]} color={skin} />
      <group key="eyes" position={[0,.025,.228]}>
      {[-1,1].flatMap(k=>[[.14,.073,.072],[.075,.002,.088],[.188,.126,.040]].map(([a,b,s])=><Block key={`${k}/${a}`} position={[k*a,b,.011]} size={[s,s,.018]} color="#a41740" emissive="#e3294d" emissiveIntensity={1.25} castShadow={false} />))}
      </group>
    </group>
    {[-1,1].flatMap(k=>[0,1,2,3].map(i=>{
      const a:Vec3=[k*.23,-.02,.10-i*.14];
      const grasp=k===1&&i===0;
      const b:Vec3=grasp?[.50,.11+up*.17,.34]:[k*(.49+.036*i),.028,(1.24-i)*.22];
      const c:Vec3=grasp?local:[k*(.75+.019*i)-out,-.35,(1.32-i)*.34];
      return <group key={`${k}/${i}`}>
        {joint(a,b,.108,bone,'upper')}{joint(b,c,.087,skin,'lower')}
      </group>;
    }))}
  </group>;
}
const kidHome:Vec3=[.52,0,.46];
function crossing(t:number) {
  const back=moveBetween(kidHome,[.62,0,1.57],t,6.06,7.39);
  const dad=moveBetween([-.83,0,2.13],[-.86,0,1.56],t,3.39,4.67);
  const hit=Math.max(...knocks.map(at=>pulse(t,at,.18,.13)));
  const startle=.70*ease(t,5.89,6.11)*(1-ease(t,6.18,6.43));
  const pose=blendPose(back.moving?gaitPose('walk',back.animDistance):getPose('idle',0),getPose('scared',0),startle+.2*pulse(t,.36,.20,.44));
  return <>
    <group key="board" position={plank} rotation={[0,0,plankTip(t)]}>
      <Vox kind="planks" size={[1.69,.162,.325]} tint="#9b7561" />
      <Block position={[.67,.083,0]} size={[.047,.013,.038]} color="#34323e" />
      <Block position={[-.60,.083,-.078]} size={[.043,.013,.033]} color="#34323e" />
    </group>
    {mum(t)}
    <group key="knock-edge" position={[-1.14,.97,.956]} />
    <group key="boy" position={[back.position[0],back.position[1]+(1-ease(t,6.06,6.64))*Math.sin(plankTip(t))*.52,back.position[2]]}>
      <MinecraftAvatar rotationY={.40+2.65*ease(t,7.38,8.15)} scale={.84} pose={pose} animation={back.moving?'walk':'idle'} time={t} animDistance={back.animDistance} plantFeet
        breath={0} weightShift={0} colors={{torso:'#c88b47',arms:'#b98455',legs:'#414a6e'}} shoes="#d6bc96" face={t<5.97?'calm':'wow'} lookAt={t<5.9?[.92,-.38,.76]:t<7.35?[-.86,1.37,1.56]:[.83,-.29,.65]} />
      <group key="boot" position={[.015,.09,.02]} />
    </group>
    <Skeleton key="dad" position={dad.position} rotationY={Math.PI+.10} walk={dad.animDistance} raise={.33+.45*hit} scarf="#69928e" lookAt={t<6.04?post:boot} jaw={.4*pulse(t,6.1,.10,.24)} />
  </>;
}

const eyes:ShotSubject={key:'eyes',center:[0,0,0],size:[.41,.33,.04]};
const shoe:ShotSubject={key:'boot',center:[0,0,0],size:[.50,.21,.42]};
const boy:ShotSubject={key:'boy',center:[0,.72,0],size:[.64,1.46,.55]};
const dad:ShotSubject={key:'dad',center:[0,.89,0],size:[.77,1.78,.53],body:[.25,1.75]};
const strike:ShotSubject={key:'knock-edge',center:[0,0,0],size:[.24,.27,.028]};
const edge:ShotSubject={key:'board',center:[.67,.05,0],size:[.33,.23,.34]};
const cuts=[0,1.72,3.53,6.05,8.0,10.5];
const timing:Timing={fps:30,duration:10.5,words:[],cues:cuts.slice(0,-1).map((start,i)=>({id:`bridge-${i}`,start,end:cuts[i+1],text:''}))};
export const openingShots:StoryShot[]=[
  {cue:'bridge-0',zone:'crossing',from:[2.88,.04,.81],to:[2.65,.13,.78],target:[.56,-.26,.49],fov:50,subjects:[eyes,shoe,edge],note:'The cream shoe sits over the lit eyes; a small twitch in the loose plank puts both in the same narrow frame.',stage:crossing},
  {cue:'bridge-1',zone:'crossing',from:[3.92,1.66,-.35],to:[3.76,1.48,-.26],target:[.48,.37,.51],fov:55,subjects:[boy,eyes],note:'Wider angle locates the bank, the boy looking down, and the spider shifting out from beside the pier.',stage:t=>crossing(t+cuts[1])},
  {cue:'bridge-2',zone:'crossing',from:[-3.15,1.50,-1.04],to:[-2.91,1.43,-.95],target:[-.94,.90,1.49],fov:56,subjects:[dad],note:'Dad steps to the lit post and strikes three times. Keep his pale forearm separate from his ribs and the lantern.',stage:t=>crossing(t+cuts[2])},
  {cue:'bridge-2',cut:1.33,zone:'crossing',from:[-3.75,1.42,2.30],to:[-3.42,1.38,2.07],target:[-1.03,1.09,1.23],fov:55,subjects:[{...dad,center:[0,1.07,0],size:[.68,1.17,.50]},strike],note:'Cut to the contact side before the first of three strikes. See the small gap vanish between Dad’s knuckles and the wood.',stage:t=>crossing(t+cuts[2]+1.33)},
  {cue:'bridge-3',zone:'crossing',from:[3.46,1.36,2.82],to:[3.46,1.56,2.50],target:[.47,.53,.93],targetTo:[.51,.62,1.18],fov:59,subjects:[boy,edge],note:'Cut on the recoil. The boy steps back to the bank before the plank rises a second time.',stage:t=>crossing(t+cuts[3])},
  {cue:'bridge-4',zone:'crossing',from:[2.49,-.51,.79],to:[2.30,-.43,.81],target:[.61,-.39,.49],fov:49,subjects:[eyes,edge],note:'Low angle puts the hoof-like joint, lip of the plank and eyes in one frame. The leg follows the lifting plank at the lip.',stage:t=>crossing(t+cuts[4])},
];
const scene=storyScene(timing,{id:'first-plank',title:'Three knocks',shots:openingShots});
export const film=defineFilm({id,title:'Bridge opening picture proof',pictureCheck:true,World:OpeningWorld,scenes:[scene],look:'overworld-night',post:{exposure:1.03,shaders:{preset:'lantern-story',bloom:.20,threshold:1.35,diffusion:.04,veil:.015,shafts:0,warmth:.40}}});
