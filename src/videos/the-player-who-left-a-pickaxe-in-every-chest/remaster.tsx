import { Block, PixelText, SolidBox, blendPose, gaitPose, getPose, moveBetween, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { Pickaxe } from '../../../Topics/Explainer';
import { ServerPlayer } from './kit';
import { LoadChest, aimHand, between, ease, grip, trayKneel } from '../../pilots/directing-proof/blocking';
import { miraOpeningShots } from '../../pilots/directing-proof/mira';

export const openingRetakes = miraOpeningShots.map((shot,i)=>({...shot,cue:['1.leave','1.trail','1.last','1.question','2.shortage'][i]}));
const lead = (key:string):ShotSubject=>({key,center:[0,.82,0],size:[.72,1.67,.60],body:[.24,1.64]});
const tray:ShotSubject={key:'chest',center:[0,.43,0],size:[.95,.96,.94]};
const held:ShotSubject={key:'pick',center:[0,.12,0],size:[.52,.55,.32]};
const aimPoint:Vec3=[.03,.92,.22];
const a:Vec3=[-.64,0,.53], b:Vec3=[.65,0,.37];
const handover=.76, handoffEnd=1.04;
const travelPose=(move:ReturnType<typeof moveBetween>,t:number,start:number,end:number) => blendPose(getPose('idle',0),gaitPose('walk',move.animDistance),ease(t,start,start+.20)*(1-ease(t,end-.18,end+.02)));
function duringHandoff(t:number) {
  const lean = ease(t,.13,handover);
  const walkM = moveBetween(between(a,[-.47,0,.51],lean),[-.55,0,2.39],t,1.06,2.23);
  const walkA = moveBetween(between(b,[.53,0,.37],lean),[.64,0,2.17],t,1.19,2.31);
  const yawM=1.69*(1-ease(t,.93,1.30));
  const yawA=-1.46*(1-ease(t,1.04,1.41));
  const reaches = ease(t,.11,handover)*(1-ease(t,.84,1.21));
  const receives=ease(t,.23,handover)*(1-ease(t,handoffEnd,1.36));
  const pm = aimHand(walkM.position,yawM,travelPose(walkM,t,1.06,2.23),1,aimPoint,reaches);
  const pa = aimHand(walkA.position,yawA,travelPose(walkA,t,1.19,2.31),-1,aimPoint,receives);
  return {m:walkM.position, a:walkA.position, walkM, walkA, yawM, yawA, pm, pa,
    tool:between(grip(walkM.position,yawM,pm),grip(walkA.position,yawA,pa,-1),ease(t,handover,.82))};
}
function Tool({at,angle=[.14,-.22,-.36],keyName='pick'}:{at:Vec3;angle?:Vec3;keyName?:string}) {
  return <group key={keyName} position={at}><group rotation={angle}>
    <Pickaxe position={[0,-.17,0]} scale={.84} headColor="#ebf5ff" />
  </group></group>;
}
export const guide:StoryShot = {
  cue:'5.guide',zone:'tunnel',grade:'lantern-story',
  from:[-.68,1.85,5.10],to:[.12,1.81,6.64],target:[0,.92,.48],targetTo:[.10,1.05,1.92],fov:54,
  subjects:[lead('mira'),lead('ari'),held],note:'Ari reaches to take the pickaxe from Mira. Once he has it, stay ahead of both as they turn and follow the torchlight out.',
  stage:t=>{
    const h=duringHandoff(t);
    return <>
      <ServerPlayer key="mira" role="hero" shirtColor="#9957aa" position={h.m} rotationY={h.yawM} pose={h.pm} animation={t>1.29&&h.walkM.moving?'walk':'idle'} animDistance={h.walkM.animDistance} plantFeet breath={0} weightShift={0} lookAt={t<1.05?aimPoint:[-.4,1.42,3.4]} face="calm" />
      <ServerPlayer key="ari" role="friendB" position={h.a} rotationY={h.yawA} pose={h.pa} animation={t>1.40&&h.walkA.moving?'walk':'idle'} animDistance={h.walkA.animDistance} plantFeet breath={0} weightShift={0} lookAt={t<1.21?aimPoint:[.2,1.36,3.5]} face={t<.97?'uneasy':'smile'} />
      {Tool({at:h.tool})}
    </>;
  },
};

const station:Vec3=[0,.026,0];
// Opposite ends and separate lanes: a pair of white heads shouldn't read as one.
const single:Vec3=[.165,.432,.193];
const second:Vec3=[-.165,.432,-.193];
const runner:Vec3=[.80,0,.56];
const flat:Vec3=[-Math.PI/2,0,0];
const flatSecond:Vec3=[-Math.PI/2,0,-Math.PI];
const upright:Vec3=[.12,-.28,-.34];
const startCam={from:[2.03,2.28,4.86] as Vec3,to:[1.96,2.15,4.57] as Vec3,target:[.53,.92,.36] as Vec3,fov:53};
const visiblePair:ShotSubject[]=[tray,{...held,center:[0,.03,-.115],size:[.46,.18,.58]},{key:'second',center:[0,.03,.115],size:[.46,.18,.58]}];
const insertCam={from:[1.18,2.81,2.64] as Vec3,to:[.86,2.54,2.51] as Vec3,target:[.04,.53,.04] as Vec3,fov:52};
function Station() {return <>
  <group key="chest" position={station}>
    <LoadChest position={[0,0,0]} open={.94} label="TAKE ONE" />
  </group>
  <SolidBox name="public chest" position={[0,.25,0]} size={[.94,.5,.88]} />
  <group position={[-.68,0,-.53]}>
    <Block position={[0,.43,0]} size={[.095,.86,.085]} color="#58402d" />
    <Block position={[0,.86,0]} size={[1.17,.35,.092]} color="#634323" />
    <PixelText position={[0,.87,.055]} height={.1} maxWidth={1.04} text="LEAVE ONE IF YOU CAN" />
  </group>
</>;}
function Runner({position=runner,yaw=-1.93,pose=getPose('idle',0),target=single}:{position?:Vec3;yaw?:number;pose?:ReturnType<typeof getPose>;target?:Vec3}) {
  return <ServerPlayer key="miner" role="friendB" position={position} rotationY={yaw} pose={pose} plantFeet breath={0} weightShift={0} lookAt={target} />;
}
function take(t:number) {
  const kneel=ease(t,.05,.47)*(1-ease(t,.51,.95));
  const base=blendPose(getPose('idle',0),trayKneel(),kneel);
  const pose=aimHand(runner,-1.93,base,1,between(single,[.58,.92,.45],ease(t,.48,.88)),ease(t,.06,.43));
  return {pose,wrist:grip(runner,-1.93,pose)};
}
function returns(t:number) {
  const step=moveBetween([1.77,0,1.11],runner,t,-.18,.40);
  const dip=ease(t,.30,.66)*(1-ease(t,1.22,1.58));
  const base=blendPose(travelPose(step,t,-.18,.40),getPose('crouch',0),dip);
  const poseR=aimHand(step.position,-1.93,base,1,[.12,.75,.25],.63+.37*ease(t,.36,.66));
  const pose=aimHand(step.position,-1.93,poseR,-1,[.38,.76,.10],.55+.45*ease(t,.68,.96));
  return {pos:step.position,pose};
}
function arrivalTool(t:number,release:number,side:1|-1,to:Vec3,keyName:string) {
  const mark=returns(Math.min(t,release));
  const k=ease(t,release,release+.23);
  return Tool({at:between(grip(mark.pos,-1.93,mark.pose,side),to,k),angle:between(upright,side===1?flat:flatSecond,k),keyName});
}
const finaleTakes:StoryShot[] = [
  {cue:'7.race',zone:'trail',look:'overworld-day',...startCam,from:[.38,2.66,8.45],to:[.19,2.23,6.36],target:[.41,.86,1.94],targetTo:[-.02,.82,.99],fov:60,
    subjects:[lead('miner'),lead('finn')],note:'Track from behind as the older miner and Finn take separate lanes; the miner brakes beside the tool first.',stage:t=>{
      const m=moveBetween([1.43,0,2.62],runner,t,.12,1.77);
      const f=moveBetween([-.67,0,2.75],[-.84,0,1.16],t,.39,2.03);
      return <>{Station()}{Tool({at:single,angle:flat})}
        {Runner({position:m.position,yaw:2.86+.89*ease(t,1.53,1.98),pose:travelPose(m,t,.12,1.77)})}
        <ServerPlayer key="finn" role="friendC" shirtColor="#e6ac54" position={f.position} rotationY={3.10-.64*ease(t,1.75,2.37)} pose={travelPose(f,t,.39,2.03)} animation={f.moving?'walk':'idle'} animDistance={f.animDistance} lookAt={single} plantFeet breath={0} weightShift={0} />
      </>;
    }},
  {cue:'7.one',zone:'trail',look:'overworld-day',...insertCam,subjects:[tray,{...held,center:[0,.03,0],size:[.53,.18,.54]}],stillReason:'camera-reveal',
    note:'Hold on exactly one pickaxe in the public chest before the miner touches it.',stage:()=> <>{Station()}{Tool({at:single,angle:flat})}</>},
  {cue:'7.take',zone:'trail',look:'overworld-day',...startCam,subjects:[tray,lead('miner'),held],note:'Show the miner lifting the single iron tool out of the tray, leaving the tray visibly empty.',stage:t=>{
    const {pose,wrist}=take(t);
    const k=ease(t,.41,.65);
    return <>{Station()}{Runner({pose})}{Tool({at:between(single,wrist,k),angle:between(flat,upright,k)})}</>;
  }},
  {cue:'7.take',cut:.96,zone:'mine',from:[1.82,1.86,3.70],to:[1.43,1.74,3.28],target:[.49,.92,.17],fov:53,grade:'lantern-story',
    subjects:[lead('miner'),held],note:'A distinct cut underground: the same iron pick swings onto the seam and cracks it.',stage:t=>{
      const hit=ease(t,.06,.33);
      const pickTarget=between([.62,1.42,.45],[.08,1.02,-.13],hit);
      const mark:Vec3=[.85,0,.43], yaw=-1.88;
      const pose=aimHand(mark,yaw,getPose('idle',0),1,pickTarget,1);
      return <>
        {Runner({position:mark,yaw,pose,target:pickTarget})}
        {Tool({at:grip(mark,yaw,pose),angle:between([.12,0,-.59],[-.63,0,1.05],hit)})}
        <group position={[-.08,.67,-.15]}><Block size={[.48,1.34,.54]} color="#565963" />
          {[0,1,2].map(i=><Block key={i} position={[-.12+i*.1,.28-i*.22,.279]} size={[.08,.095,.022]} color={t>.28?'#2b282c':'#d3a17c'} />)}
        </group>
      </>;
    }},
  {cue:'7.take',cut:1.53,zone:'trail',look:'overworld-day',...insertCam,from:[.22,3.16,3.18],to:[.17,2.76,2.87],target:[.30,.61,.25],fov:52,subjects:[tray,held],
    note:'Return to the same chest frame. Both tools arrive visibly in separate hands and drop into different places.',stage:t=>{
      const p=returns(t+.39);
      return <>{Station()}{Runner({position:p.pos,pose:p.pose})}{arrivalTool(t+.39,.76,1,single,'pick')}{arrivalTool(t+.39,.98,-1,second,'second')}</>;
    }},
  {cue:'7.subscribe',zone:'trail',look:'overworld-day',...insertCam,subjects:visiblePair,stillReason:'camera-reveal',
    note:'Repeat the one-pick composition with two tools now resting inside. The before/after survives on mute.',stage:()=> <>{Station()}{Tool({at:single,angle:flat})}{Tool({at:second,angle:flatSecond,keyName:'second'})}</>},
];
export const payoffRetakes = new Map<string,StoryShot[]>(finaleTakes.map(s=>s.cue).map(cue=>[cue,finaleTakes.filter(s=>s.cue===cue)]));
payoffRetakes.set(guide.cue,[guide]);

// In the middle, move people for decisions rather than recycling a reach/point loop.
const questionChest:Vec3=[.02,.025,.15];
function confrontation(t:number) {
  const miraFrom:Vec3=[-.87,0,.49], miraTo:Vec3=[-1.29,0,.86];
  const gusIn=moveBetween([1.04,0,-1.67],[1.08,0,.42],t,.18,1.53);
  const step=moveBetween(miraFrom,miraTo,t,2.47,3.22);
  const stand=travelPose(step,t,2.47,3.22);
  const glance=ease(t,.85,1.58);
  const show=ease(t,4.12,5.28);
  const miraYaw=.93-.53*show;
  const miraPose=aimHand(step.position,miraYaw,aimHand(step.position,miraYaw,stand,1,[-.86,1.13,1.22],show),-1,[-1.65,1.13,1.14],show);
  const gusYaw=gusIn.rotationY+(-1.48-gusIn.rotationY)*ease(t,1.38,1.95);
  const gusPose=aimHand(gusIn.position,gusYaw,travelPose(gusIn,t,.18,1.53),1,[.08,.72,.46],glance*(1-ease(t,2.21,2.49)));
  return <>
    <ServerPlayer key="mira" role="hero" shirtColor="#9957aa" nameTag="Mira" position={step.position} rotationY={miraYaw} pose={miraPose} breath={0} weightShift={0} plantFeet lookAt={glance<.5?questionChest:[.85,1.38,.50]} face={show>.5?'calm':'uneasy'} />
    <ServerPlayer key="gus" role="bully" nameTag="Gus" position={gusIn.position} rotationY={gusYaw} pose={gusPose} animation={gusIn.moving?'walk':'idle'} animDistance={gusIn.animDistance} breath={0} weightShift={0} plantFeet lookAt={[-1.26,1.4,.83]} face="frown" />
    <group key="chest" position={questionChest}><LoadChest position={[0,0,0]} open={.2+.4*ease(t,.08,.64)} label="STORE" /></group>
    <SolidBox name="store chest" position={[.02,.25,.15]} size={[.94,.5,.88]} />
  </>;
}
payoffRetakes.set('2.accuse',[{
  cue:'2.accuse', zone:'trail',from:[.45,2.18,7.08],to:[.27,2.09,7.06],target:[.13,.92,-.1],targetTo:[-.27,.92,.53],fov:56,
  subjects:[lead('mira'),lead('gus'),tray],hud:{chat:[{sender:'Gus',text:'Stop taking our tools.'}],typing:true},
  note:'Gus walks in on Mira at the chest, points at the store, and makes her step back before showing her hands.', stage:t=>confrontation(t),
}]);
payoffRetakes.set('2.hands',[{
  cue:'2.hands',zone:'trail',from:[-1.70,1.77,4.0],to:[-1.33,1.54,3.52],target:[-1.30,1.18,.86],targetTo:[-1.29,1.09,.98],fov:48,
  subjects:[{...lead('mira'),center:[0,1.17,0],size:[.78,.98,.54]}],note:'Cut to Mira as both empty hands turn into view. Gus’s accusation now has a visible answer.', stage:t=>confrontation(4.5333+t),
}]);

const paperEye:Vec3=[-.39,1.19,-.76];
function paperStage(t:number) {
  const mark:Vec3=[-.44,0,-1.13], yaw=.24;
  const show=ease(t,.35,1.58);
  const pose=aimHand(mark,yaw,blendPose(getPose('idle',0),getPose('leanOver',0),.28*(1-show)),1,[.04,1.01,-.46],.70+.30*show);
  const paper=grip(mark,yaw,pose);
  const mira=moveBetween([1.39,0,-.59],[.85,0,-.91],t,.35,1.43);
  return <>
    <ServerPlayer key="finn" role="friendC" shirtColor="#e6ac54" position={mark} rotationY={yaw} pose={pose} breath={0} weightShift={0} plantFeet lookAt={t<1.7?paper:[.85,1.36,-.91]} />
    <ServerPlayer key="mira" role="hero" shirtColor="#9957aa" position={mira.position} rotationY={mira.rotationY+(.18-mira.rotationY)*ease(t,1.28,1.80)}
      animation={mira.moving?'walk':'idle'} animDistance={mira.animDistance} pose={travelPose(mira,t,.35,1.43)} plantFeet breath={0} weightShift={0} lookAt={paper} />
    <group key="drawing" position={paper} rotation={between([-1.11,.21,-.23],[-.12,.21,.08],show)}>
      <group position={[-.26,.185,0]}>
        <Block size={[.59,.41,.025]} color="#fcf4d4" />
        <Block position={[0,-.058,.018]} size={[.35,.19,.014]} color="#8e582d" />
        <Block position={[0,.051,.018]} size={[.37,.069,.013]} color="#b48146" />
        <Block position={[0,.018,.029]} size={[.05,.066,.014]} color="#f4ba5b" />
        <Pickaxe position={[-.09,.052,.029]} rotation={[0,0,-.72]} headColor="#747880" scale={.21} />
      </group>
    </group>
  </>;
}
const drawing:ShotSubject={key:'drawing',center:[-.26,.19,0],size:[.59,.43,.039]};
payoffRetakes.set('4.desk',[{
  cue:'4.desk',zone:'irl',from:[.71,2.04,4.57],to:[.84,1.85,3.46],target:[.47,.97,-.71],targetTo:[.25,1.04,-.89],fov:54,
  subjects:[lead('finn'),lead('mira'),drawing],note:'Start from behind Mira as she steps closer, then favor Finn lifting the keepsake into view with his own hand.',stage:t=>paperStage(t),
}]);
payoffRetakes.set('4.drawing',[{
  cue:'4.drawing',zone:'irl',from:[.54,1.61,1.51],to:[.35,1.52,1.25],target:paperEye,fov:44,
  subjects:[drawing],stillReason:'camera-reveal',note:'Move to Finn’s hand and focus on the one-pick drawing, held in the same grip as the previous shot.',stage:t=>paperStage(2.47+t*.05),
}]);

const returnProof = payoffRetakes.get('7.subscribe')![0];
export const afterProof = (previous: StoryShot) => ({ ...previous, cut:.65 });
payoffRetakes.set('7.twoBack',[{...returnProof,cue:'7.twoBack',note:'The two tools stay in view for a readable beat before the cut to Finn putting the paper away.'}]);
payoffRetakes.set('7.putAway',[{
  cue:'7.putAway',zone:'trail',look:'overworld-day',from:[-1.25,2.11,4.33],to:[-.78,1.97,4.66],target:[-.53,.83,.46],targetTo:[-.59,.85,.58],fov:57,
  subjects:[lead('finn'),tray],note:'Match back to the stocked TAKE ONE chest. Finn smiles at the two real tools and walks on instead of pulling the drawing back out.',stage:t=>{
    const w=moveBetween([-.72,0,.91],[-1.11,0,1.12],t,.56,1.84);
    const turn=ease(t,.24,.56);
    return <>{Station()}{Tool({at:single,angle:flat})}{Tool({at:second,angle:flatSecond,keyName:'second'})}
      <ServerPlayer key="finn" role="friendC" shirtColor="#e6ac54" position={w.position} rotationY={2.62+(w.rotationY+Math.PI*2-2.62)*turn} pose={travelPose(w,t,.56,1.84)} plantFeet breath={0} weightShift={0} lookAt={t<.62?single:[-2.68,1.34,2.03]} face="smile" />
    </>;
  },
}]);

// Open during the actual move, not with a waiting beat. Both angles run
// on the same action clock, preserving the planted hinge grip and release.
const openTake = openingRetakes[0];
const quickOpen: NonNullable<StoryShot['stage']> = (t,info) => openTake.stage!(Math.min(2.30,.33+1.49*t),info);
export const punchInOpen: StoryShot[] = [
  {...openTake,stage:quickOpen,from:[-.65,2.03,4.83],to:[-.43,1.86,4.33]},
  {...openTake,cut:.73,from:[-.35,2.82,2.65],to:[-.10,2.52,2.35],target:[.35,.63,.12],targetTo:[.24,.59,.13],fov:58,
    subjects:[tray,{key:'tool',center:[0,.07,0],size:[.49,.27,.50]}],look:'overworld-day',
    note:'Cut over the rim and follow the real pickaxe out of Mira’s hand while the word “pickaxe” lands.',stage:(t,info)=>quickOpen(t+.73,info)},
];

// First time this memory gets a physical ledge, a fall and a lost tool.
// The next shot can then cut to respawn instead of miming what happened.
export const lostTool: StoryShot = {
  cue:'3.quit',zone:'shaft',look:'lantern-night',from:[3.98,1.66,-.81],to:[3.68,.73,-.92],target:[.03,.74,.88],targetTo:[.21,-.49,-.49],fov:62,
  subjects:[lead('finn')],note:'Finn reaches the lip. His boot slips and the iron pick falls away before the respawn.',
  stage:t=>{
    const w=moveBetween([-.45,0,1.71],[.13,0,.13],t,-.02,.93);
    const fall=ease(t,1.18,2.23);
    const pastLip=between(w.position,[.22,0,-.37],ease(t,.85,1.17));
    const pos=between(pastLip,[.28,-1.58,-.80],fall);
    const yaw=2.70+.43*ease(t,.58,1.15);
    const base=travelPose(w,t,0,.93);
    const pose=blendPose(base,getPose('scared',0),ease(t,.76,1.37));
    const heldTool=grip(pos,yaw,pose,1);
    const drop=between(heldTool,[.47,-2.62,-1.26],ease(t,1.24,2.35));
    return <>
      <ServerPlayer key="finn" role="friendC" shirtColor="#e6ac54" rotationY={yaw} position={pos} pose={pose}
        animation={w.moving?'walk':'idle'} animDistance={w.animDistance} plantFeet breath={0} weightShift={0} face={t>.72?'wow':'calm'} lookAt={[.05,-1.2,-.59]} />
      <group key="lost-pick" position={drop}><Pickaxe position={[0,-.27,0]} scale={.78} rotation={[-.31+fall*.9,-.3,-.38+fall*2.52]} /></group>
    </>;
  },
};

// Only split sentences whose second clause has a new picture: accusation,
// evidence, memory, empty chest, repair. No changes to the voice clock.
export function paceMira(shot:StoryShot, duration:number):StoryShot[] {
  if(shot.cut!==undefined) return [shot];
  const inserts: Record<string,{at:number, changes:Partial<StoryShot>}>={
    '2.accuse':{at:2.27,changes:{from:[1.94,2.07,5.47],to:[1.51,1.87,4.98],target:[.92,1.02,.40],targetTo:[.92,.98,.42],fov:58,subjects:[lead('gus')],note:'Cut to Gus and the store chest when the accusation appears in chat.'}},
    '2.two':{at:1.42,changes:{from:[-1.25,2.74,2.28],to:[-.98,2.50,2.08],target:[.10,.52,.24],fov:55,subjects:[tray],stillReason:'camera-reveal',note:'Two iron heads prove what Mira has been doing. A chest insert, not another wide conversation.'}},
    '3.brother':{at:1.47,changes:{from:[.62,1.87,3.72],to:[.46,1.73,3.19],target:[-.42,1.14,.08],fov:54,subjects:[{...lead('lead'),center:[0,1.12,0],size:[.7,1.06,.60]}],stillReason:'held-beat',note:'The room reveal becomes a close shot of Finn with his hands off the keyboard.'}},
    '4.drawing':{at:1.54,changes:{from:[.72,1.92,2.42],to:[.51,1.78,2.08],target:[-.53,1.14,-.72],fov:53,subjects:[drawing],note:'Reframe the one-pick sketch with Finn, then match that shape to the real chest.'}},
    '5.empty':{at:1.04,changes:{from:[1.08,2.83,2.64],to:[.77,2.46,2.31],target:[.05,.45,.18],fov:52,subjects:[tray],stillReason:'camera-reveal',look:'lantern-night',note:'Cut down into the empty chest where an iron head should be.'}},
    '6.lights':{at:1.40,changes:{from:[1.45,2.16,3.05],to:[.91,1.98,2.84],target:[.06,.70,.06],fov:58,stillReason:'camera-reveal',subjects:[{key:'fix',center:[0,.62,0],size:[1.01,1.25,1.13]}],look:'overworld-golden',note:'Move to the new warm torch as the tool trail starts to look safe again.'}},
  };
  const split=inserts[shot.cue];
  if(!split||!shot.stage) return [shot];
  const stage=shot.stage;
  const at=split.at;
  const read=(t:number)=>stage(t,{dur:duration,p:Math.max(0,Math.min(1,t/duration))});
  return [{...shot,stage:t=>read(t)},{...shot,...split.changes,cut:at,stage:t=>read(t+at)}];
}
