import { cutPerformance } from '../../engine/action-clock';
import { Block, PixelText, SolidBox, Vox, blendPose, gaitPose, getPose, moveBetween, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { Pickaxe } from '../../../Topics/Explainer';
import { ServerPlayer } from './kit';
import { LoadChest, aimHand, between, ease, grip, lidGrip, trayKneel } from '../../pilots/directing-proof/blocking';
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
function Station(open=.94) {return <>
  <group key="chest" position={station}>
    <LoadChest position={[0,0,0]} open={open} label="TAKE ONE" sideGrip />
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

// Open during the actual move, not with a waiting beat. Both angles run
// on the same action clock, preserving the planted hinge grip and release.
const openTake = openingRetakes[0];
export const punchInOpen = cutPerformance({
  ...openTake, stage:openTake.stage!,from:[-.65,2.03,4.83],to:[-.43,1.86,4.33],
},{ duration:2.30,start:.33,rate:1.49,cuts:[{at:.73,angle:{
  from:[-.35,2.82,2.65],to:[-.10,2.52,2.35],target:[.35,.63,.12],targetTo:[.24,.59,.13],fov:58,
  subjects:[tray,{key:'tool',center:[0,.07,0],size:[.49,.27,.50]}],look:'overworld-day',
  note:'Cut over the rim and follow the real pickaxe out of Mira’s hand while the word “pickaxe” lands.',
}}]});

// Both angles see the same break, at the foot, before the body drops.
const ledgeClock=3.0667;
function shaftBreak(t:number) {
  const breakaway=ease(t,2.13,2.73);
  const fall=ease(t,2.31,4.49);
  const bootSlip=ease(t,2.16,2.54);
  const tap=ease(t,.66,1.10)*(1-ease(t,1.33,1.62));
  const mark:Vec3=[-.39+.14*bootSlip, -2.88*fall, -.26-.41*bootSlip-.14*fall];
  const yaw=2.04+.25*fall;
  const shock=ease(t,2.10,2.63);
  const base=blendPose(blendPose(getPose('idle',0),getPose('crouch',0),.12+.22*tap),getPose('scared',0),shock);
  const pose=aimHand(mark,yaw,{...base,bodyRoll:.10+.49*shock,bodyPitch:.12+.37*shock},1,
    [mark[0]+.34,mark[1]+1.27-.44*tap,mark[2]-.14],.85*(1-shock));
  const hand=grip(mark,yaw,pose);
  const drop=t>3.30?between(hand,[.35,-3.57,-1.34],ease(t,3.30,4.52)):hand;
  return <>
    <group key="ledge" position={[-.39+.19*breakaway,-.115-2.74*breakaway,-.31-.67*breakaway]} rotation={[.72*breakaway,0,-.31*breakaway]}>
      <Block size={[1.09,.25,.64]} color="#829399" />
      <Block position={[.08,.013,-.324]} size={[.24,.034,.013]} color="#405663" />
    </group>
    <ServerPlayer key="finn" role="friendC" face={t>2.08?'wow':'calm'} shirtColor="#e6ac54" position={mark} rotationY={yaw} pose={pose}
      plantFeet breath={0} weightShift={0} lookAt={[.09,-1.30,-.81]} />
    <group key="lost-pick" position={drop}><Pickaxe position={[0,-.17,0]} scale={.78} rotation={[-.23+fall*1.3,-.3,-.39+fall*2.52]} /></group>
  </>;
}
export const lostTool: Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'3.quit',zone:'shaft',look:'lantern-night',
  targetTo:[-.24,-2.13,-.80],fov:64,ease:'outCubic',subjects:[{...lead('finn'),center:[0,1.06,0],size:[.71,1.18,.60]}],stage:t=>shaftBreak(t+ledgeClock)};

// Only split sentences whose second clause has a new picture: accusation,
// evidence, memory, empty chest, repair. No changes to the voice clock.
export function paceMira(shot:StoryShot, duration:number):StoryShot[] {
  if(shot.cut!==undefined) return [shot];
  const inserts: Record<string,{at:number, changes:Omit<Partial<StoryShot>,'cue'|'cut'|'stage'> & {note:string}}>={
    '3.brother':{at:1.87,changes:{from:[2.22,3.11,-.28],to:[1.92,2.93,-.22],target:[-.26,.41,-.20],targetTo:[-.28,-.05,-.42],fov:62,subjects:[{...lead('finn'),center:[0,.30,0],size:[.58,.60,.54]}],stillReason:'camera-reveal',note:'Cut down to the shaft edge as a block chip falls and Finn loses his footing.'}},
    '4.promise':{at:1.64,changes:{from:[-1.26,2.05,4.18],to:[-1.02,1.90,3.95],target:[-.48,1.03,.41],targetTo:[-.48,1.03,.41],fov:56,subjects:[{...lead('mira'),center:[0,1.17,0],size:[.73,.98,.58]}],stillReason:'camera-reveal',note:'Cut to Mira spotting the line of trail chests and deciding what she can do.'}},
    '2.accuse':{at:2.27,changes:{from:[1.94,2.07,5.47],to:[1.51,1.87,4.98],target:[.92,1.02,.40],targetTo:[.92,.98,.42],fov:58,subjects:[lead('gus')],note:'Cut to Gus and the store chest when the accusation appears in chat.'}},
    '2.two':{at:1.42,changes:{from:[-1.25,2.74,2.28],to:[-.98,2.50,2.08],target:[.10,.52,.24],fov:55,subjects:[tray],stillReason:'camera-reveal',note:'Two iron heads prove what Mira has been doing. A chest insert, not another wide conversation.'}},
    '5.empty':{at:1.04,changes:{from:[1.08,2.83,2.64],to:[.77,2.46,2.31],target:[.05,.45,.18],fov:52,subjects:[tray],stillReason:'camera-reveal',look:'lantern-night',note:'Cut down into the empty chest where an iron head should be.'}},
    '6.bench':{at:1.08,changes:{from:[.93,2.60,-2.44],to:[.74,2.41,-2.26],target:[-.04,.69,.21],targetTo:[-.04,.52,.15],fov:60,subjects:[benchBlock],note:'Cut down to the Owner’s hands as the bench settles square on the path.'}},
    '6.lights':{at:1.40,changes:{from:[1.45,2.16,3.05],to:[.91,1.98,2.84],target:[.06,.70,.06],fov:58,stillReason:'camera-reveal',subjects:[{key:'fix',center:[0,.62,0],size:[1.01,1.25,1.13]}],look:'overworld-golden',note:'Move to the new warm torch as the tool trail starts to look safe again.'}},
  };
  const split=inserts[shot.cue];
  if(!split||!shot.stage) return [shot];
  const stage=shot.stage;
  return cutPerformance({...shot,stage},{duration,cuts:[{at:split.at,angle:split.changes}]});
}

const finnShirt='#e6ac54';
export const beforeSlip:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'3.brother',zone:'shaft',look:'lantern-night',
  fov:55,subjects:[lead('finn')],stage:shaftBreak};

// The only warm highlight in this junction is the torch beyond the chest.
// Keep the same chest position in the approach and the top-down reveal.
const spareChest:Vec3=[.08,.025,-.34];
const sparePick:Vec3=[.16,.43,-.15];
const searchMark:Vec3=[.83,0,.10];
const searchStart:Vec3=[1.18,0,1.95];
const spareBox=(open:number)=><group key="chest" position={spareChest}><LoadChest position={[0,0,0]} open={open} sideGrip /></group>;
export const followTorch:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'3.need',zone:'waypoint',look:'lantern-night',targetTo:[.45,.88,.29],fov:64,subjects:[lead('finn'),tray],stage:t=>{
    const w=moveBetween(searchStart,searchMark,t,.13,1.51);
    const turn=4.38-w.rotationY;
    const yaw=w.rotationY+Math.atan2(Math.sin(turn),Math.cos(turn))*ease(t,1.28,1.78);
    return <>{spareBox(.05)}<ServerPlayer key="finn" role="friendC" shirtColor={finnShirt} position={w.position} rotationY={yaw}
      pose={travelPose(w,t,.13,1.51)} animation={w.moving?'walk':'idle'} animDistance={w.animDistance} plantFeet breath={0} weightShift={0} lookAt={[.20,1.44,-1.15]} /></>;
  }};
export const spareReveal:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'4.stranger',zone:'waypoint',look:'lantern-night',targetTo:[.18,.62,-.28],fov:55,subjects:[tray,{...held,center:[0,.03,0],size:[.53,.18,.54],active:[.90,2.47]}],stage:t=>{
    const open=.05+.90*ease(t,.29,.86);
    const yaw=4.38, dip=ease(t,.05,.68);
    const target=lidGrip(spareChest,open);
    const pose=aimHand(searchMark,yaw,blendPose(getPose('idle',0),trayKneel(),dip*.78),-1,target,dip);
    return <>{spareBox(open)}{Tool({at:sparePick,angle:flat})}
      <ServerPlayer key="finn" role="friendC" shirtColor={finnShirt} position={searchMark} rotationY={yaw} pose={pose} plantFeet breath={0} weightShift={0} lookAt={sparePick} face={t>.85?'smile':'calm'} /></>;
  }};
export const makesItOut:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'4.promise',zone:'trail',look:'overworld-day',targetTo:[-.04,1.02,.04],fov:61,subjects:[lead('finn'),lead('mira')],
  stage:t=>{
    const w=moveBetween([.56,0,-1.78],[.62,0,.37],t,.02,1.32);
    const yaw=-.14-.91*ease(t,1.19,1.62);
    const pose=aimHand(w.position,yaw,travelPose(w,t,.02,1.32),1,[w.position[0]+.13,1.10,w.position[2]+.30],.82);
    const m=moveBetween([-1.18,0,.27],[-.62,0,.38],t,.64,1.38);
    return <>
      <ServerPlayer key="finn" role="friendC" shirtColor={finnShirt} position={w.position} rotationY={yaw} pose={pose} plantFeet breath={0} weightShift={0} face="smile" lookAt={m.position} />
      {Tool({at:grip(w.position,yaw,pose)})}
      <ServerPlayer key="mira" role="hero" shirtColor="#9957aa" position={m.position} rotationY={1.38} pose={travelPose(m,t,.64,1.38)} plantFeet breath={0} weightShift={0} lookAt={t<1.69?[.62,1.08,.37]:[-2.45,.55,-2.18]} />
    </>;
  }};

const raceStart:Vec3=[-.67,0,2.75];
export const finnReturns:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'7.login',zone:'trail',look:'overworld-day',targetTo:[-.83,.86,2.85],fov:70,subjects:[lead('finn')],
  stage:t=>{
    const w=moveBetween([-.39,0,5.23],raceStart,t,0,1.74);
    return <ServerPlayer key="finn" role="friendC" shirtColor={finnShirt} position={w.position} rotationY={w.rotationY} animation={w.moving?'run':'idle'}
      animDistance={w.animDistance} plantFeet breath={0} weightShift={0} lookAt={single} />;
  }};
function holdForNext(t:number) {
  const w=moveBetween([1.12,0,.86],[.97,0,.10],t,.04,.77);
  const dip=ease(t,.21,.97), yaw=3.94;
  const next=moveBetween([-1.08,0,2.23],[-.83,0,1.22],t,1.76,3.07);
  const open=.94-.19*ease(t,1.04,1.41)*(1-ease(t,1.51,1.87));
  const pose=aimHand(w.position,yaw,blendPose(travelPose(w,t,.04,.77),trayKneel(),dip*.70),-1,lidGrip(station,open),dip);
  return <>{Station(open)}{Tool({at:single,angle:flat})}{Tool({at:second,angle:flatSecond,keyName:'second'})}
    <ServerPlayer key="finn" role="friendC" shirtColor={finnShirt} position={w.position} rotationY={yaw} pose={pose} plantFeet breath={0} weightShift={0}
      lookAt={t<1.45?single:[-.81,1.35,1.54]} face={t<1.45?'calm':'smile'} />
    {t>1.44&&<ServerPlayer key="next" role="friendA" position={next.position} rotationY={2.77}
      animation={next.moving?'walk':'idle'} animDistance={next.animDistance} pose={travelPose(next,t,1.76,3.07)} plantFeet breath={0} weightShift={0} lookAt={single} />}
  </>;
}
export const finnHolds:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'7.twoBack',zone:'trail',look:'overworld-day',...insertCam,
  fov:62,subjects:[...visiblePair,{...lead('finn'),center:[0,.93,0],size:[.54,.89,.52]}],
  stage:t=>holdForNext(t)};
export const nextPlayer:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'7.putAway',zone:'trail',look:'overworld-day',
  fov:68,subjects:[...visiblePair,lead('finn'),{...lead('next'),active:[.16,2.24]}],
  stage:t=>holdForNext(t+1.90)};

const benchBlock:ShotSubject={key:'bench',center:[0,.42,0],size:[1.02,.88,.84]};
const installMark:Vec3=[.09,0,.93];
function install(t:number) {
  const y=.02+.57*(1-ease(t,1.18,1.83));
  const bench:Vec3=[0,y,.06];
  const crouch=ease(t,1.14,1.82)*(1-ease(t,1.88,2.44));
  const reach=ease(t,.07,.27)*(1-ease(t,.70,1.05));
  const sign:Vec3=[-.64-.37*ease(t,.49,1.03),.81-.72*ease(t,.51,1.01),.43+.22*ease(t,.46,.92)];
  const walk=moveBetween([.49,0,1.34],installMark,t,-.06,.42);
  const yaw=walk.moving?walk.rotationY:-2.89;
  const base=blendPose(travelPose(walk,t,-.06,.42),trayKneel(),crouch*.77);
  const left=aimHand(walk.position,yaw,base,-1,t<1.08?sign:[.37,y+.65,.46],t<1.08?reach:1-ease(t,1.85,2.14));
  const pose=aimHand(walk.position,yaw,left,1,[-.37,y+.65,.46],t<1.08?0:1-ease(t,1.85,2.14));
  return <>
    <ServerPlayer key="owner" role="owner" shirtColor="#4156ad" position={walk.position} rotationY={yaw} pose={pose} animation={walk.moving?'walk':'idle'} animDistance={walk.animDistance}
      plantFeet breath={0} weightShift={0} lookAt={t<1.08?sign:[0,.86,.06]} />
    <group key="board" position={sign} rotation={[-1.48*ease(t,.65,1.01),0,.30*ease(t,.25,.76)]}>
      <Block size={[.91,.27,.08]} color="#684723" /><PixelText position={[0,0,.047]} maxWidth={.83} height={.13} text="STAFF ONLY" />
    </group>
    {t>=1.08&&<group key="bench" position={bench}>
      <Vox kind="log" position={[0,.37,0]} size={[.90,.74,.81]} />
      <Vox kind="planks" position={[0,.79,0]} size={[.99,.14,.86]} />
      {[-.30,-.10,.10,.30].map(k=><Block key={k} position={[k,.864,0]} size={[.012,.008,.60]} color="#6b4423" />)}
      {[-.30,-.10,.10,.30].map(k=><Block key={k} position={[0,.864,k]} size={[.60,.008,.012]} color="#6b4423" />)}
    </group>}
  </>;
}
export const placeBench:Omit<StoryShot,'from'|'to'|'target'|'note'>={cue:'6.bench',zone:'trail',look:'overworld-golden',fov:58,
  subjects:[{key:'board',center:[0,0,0],size:[.92,.29,.12]},{...lead('owner'),center:[0,1.10,0],size:[.71,1.06,.52]}],stage:install};
