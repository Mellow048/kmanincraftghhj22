import { Block, LightPool, SolidBox, Torch, Tree, Vox, Zone, blendPose, defineFilm, gaitPose, getPose, moveBetween, storyScene, type ShotSubject, type StoryShot, type Timing, type Vec3 } from '../../engine';
import { ServerPlayer } from '../../../Topics/ServerLore';
import { Pickaxe } from '../../../Topics/Explainer';
import { LoadChest, aimHand, between, ease, grip, lidGrip, reachFromRight } from './blocking';

const id='mira-opening-proof';
const chest:Vec3=[0,.025,0];
export const MiraOpeningWorld=()=> <>
  <Zone name="mira-trail">
    <Vox kind="grass" position={[0,-.34,0]} size={[15,.68,14]} />
    <Vox kind="stone" position={[.92,.009,2.11]} size={[2.54,.018,6.4]} tint="#928375" />
    <Vox kind="stone" position={[.10,.008,-.29]} size={[3.75,.014,1.79]} tint="#a99886" />
    <Vox kind="stone" position={[2.98,1.08,-3.1]} size={[3,2.16,2.7]} />
    <Vox kind="cobble" position={[-2.95,1.21,-3.09]} size={[2.3,2.42,2.6]} />
    <Vox kind="log" position={[-1.53,1.32,-3.59]} size={[.35,2.64,.4]} />
    <Vox kind="log" position={[1.45,1.32,-3.59]} size={[.35,2.64,.4]} />
    <Vox kind="log" position={[-.04,2.58,-3.59]} size={[3.42,.4,.4]} />
    <Vox kind="stone" position={[-.04,3.1,-3.76]} size={[4.15,.71,1.36]} />
    <Vox kind="stone" position={[0,1.25,-5.11]} size={[3.25,2.5,.38]} tint="#434858" />
    <Tree position={[-3.26,0,1.28]} height={4.6} />
    <Tree position={[4.65,0,2.21]} height={4.8} />
    <Torch position={[-1.25,1.32,-3.38]} light={1.3} />
    <LightPool position={[0,.025,.18]} width={4.8} depth={3.27} color="#ffe0a0" opacity={.27} />
  </Zone>
  <Zone name="mine">
    <Vox kind="stone" position={[0,-.35,0]} size={[8,.7,12]} />
    <Vox kind="stone" position={[0,1.7,-3.31]} size={[8,3.4,.4]} tint="#596470" />
    <Vox kind="stone" position={[0,3.49,-.91]} size={[6,.3,5.3]} tint="#4d535a" />
    <Vox kind="stone" position={[-2.55,1.7,-.21]} size={[.48,3.4,6.2]} />
    <Vox kind="log" position={[2.29,1.64,-2.51]} size={[.36,3.28,.4]} />
    <Vox kind="log" position={[0,2.99,-2.49]} size={[4.96,.34,.4]} />
    <Torch position={[2.00,1.28,-2.25]} light={2.3} />
    <LightPool position={[.45,.008,-1.16]} width={3.5} depth={3.2} color="#ffb670" opacity={.24} />
  </Zone>
</>;

const releaseAt=1.48, landAt=1.79, yaw=-Math.PI/2;
const rest:Vec3=[.17,.43,.14];
function loading(t:number) {
  const step=moveBetween([1.52,0,.83],[.91,0,.28],t,-.22,.51);
  const lid=.83*ease(t,.67,1.08);
  const crouch=ease(t,.23,.65)*(1-ease(t,1.67,2.16));
  let pose=blendPose(step.moving?gaitPose('walk',step.animDistance):getPose('idle',0),getPose('crouch',0),crouch);
  const latch=lidGrip(chest,lid);
  const lift=ease(t,.45,.67)*(1-ease(t,1.08,1.34));
  const pos=between(step.position,reachFromRight(step.position,yaw,pose,-1,latch),lift);
  pose=aimHand(pos,yaw,pose,-1,latch,lift);
  pose=aimHand(pos,yaw,pose,1,[.14,.72,.21],.48+.52*ease(t,1.00,1.37)*(1-ease(t,1.50,1.97)));
  return { pos, pose, lid };
}
const release = loading(releaseAt);
const releaseGrip=grip(release.pos,yaw,release.pose);
const proofTool: ShotSubject={key:'tool',center:[0,.07,0],size:[.53,.22,.52]};
const mira: ShotSubject={key:'mira',center:[0,.81,0],size:[.71,1.62,.62],body:[.235,1.65]};
const c:ShotSubject={key:'chest',center:[0,.42,0],size:[.97,.98,.97]};
const miner:ShotSubject={key:'miner',center:[0,.80,0],size:[.72,1.60,.64],body:[.235,1.63]};

function stage(t:number) {
  const open=loading(t);
  const retreat=moveBetween([.91,0,.28],[1.56,0,2.51],t,2.3333,4.45);
  const look= ease(t,4.24,5.18)*(1-ease(t,5.81,6.49));
  const longPath=t>=2.3333;
  const pos=longPath?retreat.position:open.pos;
  const facing=longPath? yaw+(retreat.rotationY-yaw)*ease(t,2.23,2.62)+.44*look:yaw;
  const empty=aimHand(pos,facing,blendPose(retreat.moving?gaitPose('walk',retreat.animDistance):getPose('idle',0),getPose('leanOver',.4),look*.31),1,[pos[0]+.32,.93,pos[2]+.25],look);
  const stand=longPath?empty:open.pose;
  const landing=ease(t,releaseAt,landAt);
  const located=t<releaseAt?grip(pos,facing,stand):between(releaseGrip,rest,landing);
    // Keep the head broadside to the opening camera, then lay the tool flat.
  const rotate:Vec3=between([.21,-.27,-.42],[-Math.PI / 2,0,-.1],landing);
  return <>
    <ServerPlayer key="mira" role="hero" shirtColor="#9957aa" rotationY={facing} position={pos} pose={stand} plantFeet breath={0} weightShift={0}
      lookAt={t<2.27?[.06,.56,.20]:t>4.1?[pos[0]+.28,1.0,pos[2]+.27]:[2.15,1.18,3.12]} face={t<3.9?'calm':'uneasy'} shadow />
    <group key="chest" position={chest}><LoadChest position={[0,0,0]} open={open.lid} label="FREE" sideGrip />
      <SolidBox name="chest base" position={[0,.24,0]} size={[.94,.47,.88]} />
    </group>
    <group key="tool" position={located}>
      <group rotation={rotate}><Pickaxe position={[0,-.20,0]} scale={.9} headColor="#edf4fb" /></group>
    </group>
    <LoadChest position={[2.58,.027,3.09]} open={0} label="FREE" colour="#775631" />
    <SolidBox name="second trail chest" position={[2.58,.24,3.09]} size={[.94,.48,.9]} />
  </>;
}
function mine(t:number) {
  const walk=moveBetween([1.38,0,-.41],[-.23,0,-1.83],t,0,1.24);
  const rotate=walk.rotationY +(2.99-walk.rotationY)*ease(t,.83,1.36);
  const check=blendPose(walk.moving?gaitPose('walk',walk.animDistance):getPose('idle',0),getPose('crouch',0),.78*ease(t,1.2,1.72));
  return <>
    <ServerPlayer key="miner" role="bully" position={walk.position} rotationY={rotate} pose={check} plantFeet breath={0} weightShift={0} face="frown" lookAt={[-.48,.799,-2.71]} />
    <group key="seam" position={[-.49,.69,-2.95]}>
      <Vox kind="stone" position={[0,0,0]} size={[1.46,.75,.48]} tint="#737b82" />
      <Block position={[.17,.02,.248]} size={[.46,.29,.06]} color="#363f50" />
      <Block position={[-.19,-.16,.255]} size={[.44,.10,.07]} color="#979da2" />
    </group>
  </>;
}
const timing: Timing={fps:30,duration:10,cues:[
  ['gift',0,2.3333],['trail',2.3333,4.2333],['last',4.2333,6.5333],['why',6.5333,7.7333],['seam',7.7333,10],
].map(([id,start,end])=>({id:String(id),start:Number(start),end:Number(end),text:''})),words:[]};
export const miraOpeningShots: StoryShot[] = [
  {cue:'gift',zone:'mira-trail',from:[-.57,2.12,5.30],to:[-.30,1.83,4.16],target:[.70,.91,.57],targetTo:[.59,.86,.33],fov:57,subjects:[mira,c,proofTool],
    note:'Follow the braked step into the planted crouch; watch the left hand follow the latch and the right hand release the actual tool.',stage:t=>stage(t)},
  {cue:'trail',zone:'mira-trail',from:[-1.96,2.38,5.38],to:[-.95,2.05,5.14],target:[.66,.83,1.43],targetTo:[1.37,.9,2.1],fov:54,subjects:[mira],
    note:'Track parallel to Mira as she walks away from the first stop, with the next FREE chest ahead of her.',stage:t=>stage(t+2.3333)},
  {cue:'last',zone:'mira-trail',from:[3.27,1.82,4.51],to:[3.03,1.71,4.38],target:[1.53,1.09,2.44],fov:52,subjects:[{...mira,center:[0,1.12,0],size:[.70,1.07,.62]}],
    note:'Cut to her face and empty hands in a reverse, so what it costs her is visible rather than explained by a HUD.',stage:t=>stage(t+4.2333)},
  {cue:'why',zone:'mira-trail',from:[-1.61,2.42,1.12],to:[-.95,2.02,1.26],target:[.17,.48,.14],fov:52,subjects:[proofTool],stillReason:'camera-reveal',
    note:'Look straight into the tray for the lone pickaxe she left in it. Her tool stays at the same coordinates through every cut.',stage:t=>stage(t+6.5333)},
  {cue:'seam',zone:'mine',from:[1.28,2.02,4.91],to:[1.61,2.10,3.76],target:[.70,.88,-1.48],targetTo:[-.21,.78,-2.15],fov:53,grade:'lantern-story',subjects:[miner,{key:'seam',center:[0,.03,0],size:[1.46,.78,.50]}],
    note:'The miner walks across the frame toward the spent seam and lowers himself to study what is missing.',stage:t=>mine(t)},
];
const scene=storyScene(timing,{id:'mine-trail',title:'One tool, hands first',shots:miraOpeningShots});
export const miraProof=defineFilm({id,title:'Mira — opening directing proof',pictureCheck:true,World:MiraOpeningWorld,scenes:[scene],look:'overworld-golden',post:{shaders:'vibrant-day'},audio:{src:'audio/the-player-who-left-a-pickaxe-in-every-chest/mix.mp3'}});
