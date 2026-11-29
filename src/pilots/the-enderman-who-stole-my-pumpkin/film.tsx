import { Block, ContactShadow, Dust, LightPool, MinecraftAvatar, SolidBox, Torch, Tree, Vox, Zone, blendPose, defineFilm, gaitPose, getPose, moveBetween, storyScene, type ShotSubject, type StoryShot, type Timing, type Vec3 } from '../../engine';
import { Enderman } from '../../../Topics/InThisTown';
import { aimHand, between, ease } from '../directing-proof/blocking';
import { PX } from '../../engine/footing';

const id='the-enderman-who-stole-my-pumpkin';
const stand:Vec3=[0,1.119,0];
const snowBase:Vec3=[-.24,0,.045];
const top:Vec3=[snowBase[0],1.155,snowBase[2]];
const pupil:ShotSubject={key:'kid',center:[0,.81,0],size:[.70,1.64,.57],body:[.23,1.65]};
const tall:ShotSubject={key:'thief',center:[0,1.42,0],size:[.86,2.84,.71],body:[.27,2.82]};
const fruit:ShotSubject={key:'pumpkin',center:[0,.033,0],size:[.58,.60,.56]};
const buddy:ShotSubject={key:'snow',center:[0,.47,0],size:[.65,.96,.63],body:[.33,.92]};

function Chalet({x,z}:{x:number;z:number}) {
  return <group position={[x,0,z]}>
    <Vox kind="planks" position={[0,1.11,0]} size={[3.7,2.2,.39]} tint="#795e69" />
    <Vox kind="cobble" position={[0,.24,.13]} size={[3.84,.48,.38]} tint="#7c8594" />
    {[-1.67,1.67].map(k=><Vox key={k} kind="log" position={[k,1.17,.19]} size={[.23,2.37,.26]} />)}
    <Vox kind="log" position={[0,2.15,.28]} size={[3.91,.20,.62]} />
    {[0,1,2,3].map(i=><group key={i} position={[0,2.25+i*.25,.32-i*.17]}>
      <Vox kind="planks" size={[4.05-i*.70,.26,.79]} tint="#4e4b60" />
      <Block position={[0,.142,.02]} size={[4.10-i*.70,.055,.79]} color="#d7e5fd" />
    </group>)}
    {[-.87,.87].map(k=><group key={k} position={[k,1.38,.24]}>
      <Block size={[.61,.68,.08]} color="#241c26" />
      <Block position={[0,0,.049]} size={[.48,.54,.037]} color="#d89d65" emissive="#feab5b" emissiveIntensity={.65} />
      <Block position={[0,0,.075]} size={[.045,.54,.03]} color="#523430" />
      <Block position={[0,0,.075]} size={[.47,.043,.03]} color="#523430" />
    </group>)}
  </group>;
}
const snowColor='#d7e6f7';
function SnowFloor(){return <>
  <Vox kind="stone" position={[0,-.34,-.42]} size={[15,.60,16]} tint="#6d778a" />
  <Block position={[0,-.021,-.42]} size={[15,.04,16]} color={snowColor} />
  <Vox kind="stone" position={[0,.004,.49]} size={[3.74,.013,6.31]} tint="#858da2" />
</>;}
const World=()=> <>
  <Zone name="yard">
    <SnowFloor />
    <Chalet x={0} z={-3.09} />
    <Vox kind="cobble" position={[0,.406,0]} size={[.74,.812,.70]} />
    <Vox kind="planks" position={[0,.826,0]} size={[.85,.066,.79]} tint="#795639" />
    <SolidBox name="pumpkin stand" position={[0,.428,0]} size={[.85,.856,.79]} />
    {[-2.75,2.86].map((x,i)=><Tree key={x} position={[x,0,-.97-i*.64]} height={4.75} leaf="#365d67" />)}
    <Torch position={[-1.75,1.53,-2.72]} light={1.45} />
    <LightPool position={[0,.032,-.23]} width={4.7} depth={3.65} color="#ffceab" opacity={.23} />
    <Dust position={[0,1.40,-.69]} area={[6,3.5,5]} count={22} size={.027} color="#cfddfb" seed={24} />
  </Zone>
  <Zone name="snowbank">
    <SnowFloor />
    <Chalet x={-1.42} z={-3.79} />
    {[-2.54,2.69,4.31].map((x,i)=><Tree key={x} position={[x,0,-1.99-i*.83]} height={4.84} leaf="#31545e" />)}
    <Vox kind="cobble" position={[1.85,.27,-2.85]} size={[2.2,.54,.94]} tint="#768398" />
    <Block position={[1.85,.558,-2.85]} size={[2.23,.062,.95]} color={snowColor} />
    <Torch position={[1.40,.57,-2.73]} light={1.85} />
    <LightPool position={[.06,.018,-.12]} width={3.68} depth={3.13} color="#ffbea0" opacity={.29} />
    <Dust position={[0,1.15,-1.07]} area={[6,3.3,5]} count={26} size={.027} color="#ddeaff" seed={79} />
  </Zone>
</>;

function Pumpkin({pos, yaw=0, alive=0, tip=0}:{pos:Vec3;yaw?:number;alive?:number;tip?:number}) {
  return <group key="pumpkin" position={pos} rotation={[0,yaw,tip]}>
    <Block size={[.50,.50,.48]} color="#d87525" />
    {[-.18,-.09,0,.09,.18].map((x,i)=><Block key={x} position={[x,.002,.245]} size={[.074,.48,.018]} color={i%2?'#e6993c':'#ca6526'} />)}
    <Block position={[.015,.275,0]} size={[.105,.058,.105]} color="#635337" />
    {[-.111,.111].map(x=><group key={x} position={[x,.069,.260]} rotation={[0,0,-Math.sign(x)*(.27-.21*alive)]}>
      <Block size={[.112,.10,.011]} color="#49263a" emissive="#ffd05b" emissiveIntensity={.74*alive} />
    </group>)}
    <Block position={[0,-.082,.260]} size={[.225,.067,.016]} color="#49263a" emissive="#ffb74b" emissiveIntensity={.66*alive} />
    <Block position={[.067,-.036,.264]} size={[.035,.043,.018]} color="#49263a" />
  </group>;
}
function Spark({pos,age}:{pos:Vec3;age:number}) {
  if(age<0||age>.55)return null;
  return <group key="portal" position={pos}>
    {Array.from({length:24},(_,i)=>{
      const r=.18+age*(1.42+(i%5)*.24), a=i*2.399+age*3;
      const h=(i%13)/13*2.56 + age*.64;
      const size=(.062+(i%3)*.022)*(1-ease(age,.12,.55));
      return <Block key={i} position={[Math.cos(a)*r,h,Math.sin(a)*r]} rotation={[i*.2,age*6,i*.3]} size={[size,size,size]} color={i%3?'#be70ff':'#ffdcfe'} emissive="#8c35ff" emissiveIntensity={1.3} />;
    })}
  </group>;
}
const grab=1.18, vanish=4.20, arrive=5.57;
const openingKid:Vec3=[-.87,0,.95];
function gripMark(pos:Vec3,yaw:number,distance:number):Vec3 {
  // Center the block above the two straight-roll forearms. The pack adds a
  // second idle bob of at most 8 mm; the 0.5 m block spans that tolerance.
  const length=30*PX, reach=Math.sin(.75)*length;
  const handY=41*PX-Math.cos(.75)*length+Math.abs(Math.sin(distance*2.6))*.04;
  return [pos[0]+Math.sin(yaw)*reach,pos[1]+handY+.105,pos[2]+Math.cos(yaw)*reach];
}
function yard(t:number) {
  const step=moveBetween([1.89,0,-.41],[1.13,0,-.045],t,-.12,.91);
  const pivot=ease(t,1.27,2.18);
  const yaw=-Math.PI/2+.89*pivot+.33*ease(t,3.17,4.12);
  const carry=ease(t,.61,grab);
  const fruitPos=t<grab?stand:between(stand,gripMark(step.position,yaw,step.animDistance),ease(t,grab,grab+.16));
  const flee=moveBetween(openingKid,[-1.20,0,1.07],t,1.14,1.96);
  const childTurn=ease(t,2.18,3.19);
  const childYaw=1.55-1.26*childTurn;
  const posture=blendPose(flee.moving?gaitPose('walk',flee.animDistance):getPose('idle',0),getPose('scared',0),.78*ease(t,.47,.91)*(1-ease(t,1.29,1.92)));
  const childPose=aimHand(flee.position,childYaw,posture,1,[.04,1.27,.63],.87*ease(t,2.32,3.23)*(1-ease(t,4.23,4.89)));
  return <>
    <MinecraftAvatar key="kid" position={flee.position} rotationY={childYaw} pose={childPose} plantFeet breath={0} weightShift={0}
      colors={{torso:"#d86e49",arms:"#b96047",legs:"#364460"}} shoes="#f3d9aa" lookAt={t<vanish?fruitPos:step.position} face={t<.41?'calm':'wow'} />
    {t<vanish&&<Enderman key="thief" position={step.position} rotationY={yaw} walk={step.animDistance} carry={carry} carryRoll={0} scarf="#806bb5" lookAt={t<2.0?fruitPos:[0,1.35,3]} />}
    {t<vanish&&Pumpkin({pos:fruitPos,yaw:.28-.70*pivot})}
    {Spark({pos:step.position,age:t-vanish})}
  </>;
}
const release=8.83, planted=9.14;
const enderStart:Vec3=[1.79,0,-.40], enderEnd:Vec3=[.94,0,.045];
function snowStage(t:number) {
  const step=moveBetween(enderStart,enderEnd,t,5.84,8.69);
  const yaw=-1.57+.92*ease(t,9.19,10.83);
  const seed=gripMark(enderEnd,-1.57,step.animDistance);
  const deposit=ease(t,release,planted);
  const spring=ease(t,9.28,10.18)*(1-ease(t,11.02,11.8));
  const wobble=ease(t,9.18,9.48)*(1-ease(t,10.24,10.78));
  const wake=ease(t,9.20,9.66);
  const hop=.138*Math.sin(Math.PI*ease(t,10.0,10.44));
  const pumpkinPos=t<release?gripMark(step.position,yaw,step.animDistance):between(seed,[top[0]+.072*spring,top[1]+hop,top[2]],deposit);
  const kid=moveBetween([-1.70,0,1.26],[-1.12,0,1.06],t,10.67,12.48);
  const wave=blendPose(kid.moving?gaitPose('walk',kid.animDistance):getPose('idle',0),getPose('wave',t-12.82),ease(t,12.8,13.28)*(1-ease(t,14.66,15.05)));
  return <>
    {t>=arrive&&<Enderman key="thief" position={step.position} rotationY={yaw} carry={1-ease(t,planted-.045,9.53)} carryRoll={0} walk={step.animDistance} scarf="#806bb5"
      lookAt={t<10.1?pumpkinPos:[-.40,1.48,.62]} mood={t>=10.44?'happy':'calm'} />}
    {t>=arrive&&Pumpkin({pos:pumpkinPos,yaw:-.43+.64*ease(t,8.21,9.11),alive:wake,tip:.11*wobble*Math.sin((t-9.2)*13)})}
    <group key="snow" position={[snowBase[0],hop,snowBase[2]]}>
      <Block position={[0,.24,0]} size={[.57,.47,.56]} color="#e0e7fb" />
      <Block position={[.027*spring,.696,0]} rotation={[0,0,-.08*spring]} size={[.505,.444,.50]} color="#f0edfa" />
      {[.325,.60,.75].map(y=><Block key={y} position={[.012,y,y>.5?.258:.289]} size={[.055,.055,.024]} color="#454055" />)}
      {t>9.19&&[-1,1].map(k=><group key={k} position={[k*.24,.68,0]} rotation={[0,0,k*(-.72+1.45*spring+((t>=12.5&&k===-1)?(.38+.19*Math.sin(t*11))*ease(t,12.5,12.84):0))]}>
        <Block position={[k*.205,0,0]} size={[.41,.055,.06]} color="#6c4843" />
        <Block position={[k*.385,.051,0]} rotation={[0,0,k*.42]} size={[.14,.044,.055]} color="#6c4843" />
      </group>)}
    </group>
    {t>=10.36&&<MinecraftAvatar key="kid" position={kid.position} rotationY={kid.rotationY-.80*ease(t,12.32,13.07)} pose={wave} plantFeet breath={0} weightShift={0}
        colors={{torso:"#d86e49",arms:"#b96047",legs:"#364460"}} shoes="#f3d9aa" lookAt={pumpkinPos} face={t>=12.52?'happy':'wow'} />}
    {Spark({pos:enderStart,age:t-arrive})}
    <ContactShadow position={[snowBase[0],.027,snowBase[2]]} width={.91} depth={.75} opacity={.22} />
  </>;
}
const cueMarks=[['take',0,3.13],['gone',3.13,5.37],['appear',5.37,8.20],['build',8.20,11.07],['hello',11.07,15]] as const;
const clock:Timing={fps:30,duration:15,words:[],cues:cueMarks.map(([id,start,end])=>({id,start,end,text:''}))};
const shot:StoryShot[]=[
  {cue:'take',zone:'yard',from:[-.50,2.32,7.38],to:[-.37,2.22,6.96],target:[.37,1.36,.29],targetTo:[-.11,1.38,.27],fov:58,
    subjects:[tall,pupil,fruit], note:'Start with the pumpkin face on its stand. The Enderman is already striding into its light; the player recoils as the block leaves the stand.',stage:yard},
  {cue:'take',cut:.88,zone:'yard',from:[-.61,1.63,3.57],to:[.13,1.72,3.24],target:[.15,1.11,.07],targetTo:[.50,1.21,.30],fov:50,
    subjects:[fruit],note:'At wrist height, track the pumpkin off the wood. Keep the reaching hands, stem and empty stand in the same frame.',stage:t=>yard(t+.88)},
  {cue:'gone',zone:'yard',from:[.53,2.41,7.23],to:[.38,2.06,6.55],target:[-.12,1.38,.36],targetTo:[-.07,1.24,.58],fov:58,
    subjects:[{...tall,active:[0,1.07]},{...fruit,active:[0,1.07]},pupil],note:'Reverse onto the held pumpkin and purple eyes. On the portal puff both vanish; drift to the player looking at the empty pedestal.',stage:t=>yard(t+3.13)},
  {cue:'appear',zone:'snowbank',from:[1.85,2.31,6.16],to:[1.57,2.15,5.52],target:[.90,1.44,.02],targetTo:[.66,1.35,.07],fov:57,
    subjects:[{...tall,active:[.21,2.83]},{...fruit,active:[.21,2.83]},buddy],note:'Purple sparks connect the cut to the same pumpkin in the Enderman’s arms. It walks to two plain snow blocks.',stage:t=>snowStage(t+5.37)},
  {cue:'build',zone:'snowbank',from:[-.26,2.21,5.37],to:[-.39,1.84,4.54],target:[.52,1.34,.04],targetTo:[.02,.94,.07],fov:55,
    subjects:[{...tall,active:[0,1.06]},fruit,buddy],note:'See exactly where the bottom of the pumpkin meets the snow. Hold close as the eyes light, the branch arms unfold, and the golem hops.',stage:t=>snowStage(t+8.20)},
  {cue:'hello',zone:'snowbank',from:[-.58,2.15,7.16],to:[-.58,1.96,6.03],target:[-.48,1.40,.39],targetTo:[-.24,1.41,.33],fov:58,
    subjects:[tall,pupil,fruit,buddy],note:'The player steps back into frame and sees what the theft was for. Golem and player wave across a small gap; hold on all three, not a title card.',stage:t=>snowStage(t+11.07)},
];
const scene=storyScene(clock,{id:'winter-yard',title:'Stolen pumpkin, new friend',shots:shot});
export const film=defineFilm({id,title:'The Enderman Who Stole My Pumpkin',pictureCheck:true,World,scenes:[scene],look:'overworld-day',post:{exposure:.88,shaders:{preset:'lantern-story',bloom:.24,threshold:1.36,diffusion:.043,veil:.008,shafts:0,warmth:.41}},audio:{src:`audio/${id}/mix.mp3`}});
