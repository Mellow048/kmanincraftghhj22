import { Block, cam, getPose, storyScene, Vox } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, Chest, Disc, Juke, Kid, kick, mix, roomBox, smooth, Walker, Warden } from './kit';
import { Loose, Signal } from './bridge';
import { at, hit, timing } from './staging';

const wrist:Vec3=[-.24,1.04,.67], kidSafe:Vec3=[-.61,.04,.92], dadSafe:Vec3=[-.43,.04,.59];
function Back(t:number){
  const back=at('6.back'), carry=at('6.carry');
  const tap=[0,.28,.84].reduce((sum,o)=>sum+kick(t,hit.reply+o,o>.8?.43:.20),0);
  const reply=[0,.28,.84].reduce((sum,o)=>sum+kick(t,hit.answer+o,o>.8?.43:.20),0);
  const withdraw=smooth(t,hit.answer+1.10,.72);
  const sideTime=back+1.9, kidEnd:Vec3=[-4.82,.04,-2.27];
  const go=smooth(t,back+.01,1.57), cross=smooth(t,sideTime-.38,2.10),
    lift=smooth(t,carry+.06,.88), carryOff=smooth(t,carry+.84,2.55),
    dad=mix(mix(dadSafe,[-4.70,.04,1.27],go),[-4.76,.04,-3.55],cross);
  const reachFar=smooth(t,back+2.73,.76)*(1-smooth(t,carry+.64,.91));
  const retrieval=mix(dad,[.22,.04,-3.13],reachFar);
  const child=mix(mix(kidSafe,[-4.59,.04,1.40],go),kidEnd,cross);
  const kidWool:Vec3=[-4.25+carryOff*.14,.22+lift*.65,-2.56+carryOff*2.78];
  return <>
    <Chest open={1.5}/><Loose age={3}/><Signal/>
    {t<back ? <>
      {Kid({at:kidSafe,t,yaw:.64+.44*withdraw,look:mix(wrist,[-.43,2.5,.58],withdraw),face:'smile',
        pose:{...getPose('idle',t),armR:[-1.12+.78*withdraw,0,-.06],armL:[-.39-.93*reply,0,.13],bodyPitch:.07*reply}})}
      <group key="wrist" position={add(wrist,[0,-.055*tap+.047*reply,0])} rotation={[0,-.20,.08+.28*withdraw]}>
        <Block position={[-.043,0,0]} size={[.176,.12,.124]} color="#dcab82"/>
        <Block position={[-.16,0,0]} size={[.172,.134,.134]} color="#bc8541"/>
      </group>
      <Warden at={[-.07,.04,.69]} yaw={.34} yawHead={-.41+.23*reply} crouch={.76-.28*withdraw} bib="#b38a52" reach={[-.24,.95-.15*tap+.09*reply,.30+.19*withdraw]}/>
    </> : <>
      <Warden at={add(retrieval,[0,0,carryOff*2.7])} yaw={-1.73-1.35*cross+3.09*carryOff} stride={(go*.48+cross*.58+carryOff*.53)*25}
        yawHead={.28-.53*lift+.37*carryOff} crouch={.10+.40*kick(t,carry-.05,1.40)} bib="#b38a52" reach={lift>.09?[-.31,1.17,.66]:undefined}/>
      {t<carry ? Kid({at:child,t,yaw:cross>0?-3.08:-1.44,look:[-4.84,.50,-3.64],anim:'walk',distance:go*3.9+cross*3.9}) :
        Walker({a:kidEnd,b:[-4.45,.04,.70],t,start:carry+.81,seconds:2.58,look:[-4.48,1.03,1.44],face:'smile'})}
      <Juke at={mix([.52,.04,-3.05],add(retrieval,[.27,1.09,-.03]),lift)}/>
      {Array.from({length:3},(_,i)=><Vox key={i} kind="wool" position={add(kidWool,[.027*i,.133*i,0])} size={[.40-i*.056,.129,.32]} tint={['#b68870','#a76463','#b18f92'][i]} tile={.44}/>)}</>}
  </>;
}
function ListenRoom(t:number){
  const room=at('6.room'), wool=at('6.wool'), listen=at('6.listen'), mum=at('6.mum'), end=at('6.end');
  const build=smooth(t,room+.12,1.29), pad=smooth(t,wool+.20,1.44), play=t>=listen+.75&&t<end+.4||t>=hit.replay;
  const dance=smooth(t,listen+.35,.46), enter=smooth(t,mum+.23,1.97),
    inspect=smooth(t,mum+2.38,1.33), stop=smooth(t,end+.38,.66), replay=smooth(t,hit.replay-.58,.58),
    giveIn=smooth(t,hit.replay+.31,1.02);
  const sway=Math.sin((t-listen)*5.8), tuck=1-smooth(t,mum-.17,.45)+giveIn;
  const kidAt:Vec3=[-.63,.07,.40];
  const mumAt:Vec3=mix([2.62,.063,1.49],[.97,.063,-.29],enter);
  const jukeAt=mix([.34,.83,1.12],roomBox,build);
  return <>
    <Juke at={jukeAt} t={t>=hit.replay?t-hit.replay:t-listen-.75} play={play}/>
    {t<listen+.75&&<Disc at={mix([-.62,1.04,.16],add(roomBox,[0,.49,0]),smooth(t,listen+.17,.58))} tilt={smooth(t,listen+.17,.58)*1.22}/>}
    {t>=end+.162&&t<hit.replay&&<Disc at={add(roomBox,[0,.62+.13*kick(t,end+.16,hit.replay-end-.16),0])} tilt={1.16} spin={.3*replay}/>}
    <Vox kind="wool" position={mix([-.77,1.08,.53],[-1.18,.068,.98],pad)} size={[.65,.11,.65]} tint="#ddae8a" tile={.46}/>
    {Kid({at:add(kidAt,[.07*Number(play)*sway,Math.max(0,sway)*.10*dance*tuck,0]),t,yaw:1.23-1.08*dance+.94*enter-.61*giveIn,look:mix(add(roomBox,[0,.7,0]),add(mumAt,[0,1.85,0]),enter*(1-.43*giveIn)),face:enter>.19&&giveIn<.35?'uneasy':'grin',
      pose:{...getPose('idle',t),bodyRoll:.15*sway*dance*tuck,armR:[-.29-.86*(1-pad)-.15*sway*dance-.78*kick(t,listen+.19,.66),0,-.13-.62*dance*tuck],armL:[-.22-.48*(1-build)+.16*sway*dance,0,.19+.57*dance*tuck],legR:[-.20*sway*dance*tuck,0,0]}})}
    <Warden at={mix([.6,.04,.98],[-1.19,.60,-1.05],pad)} yaw={-.25+1.04*pad+.24*sway*dance} yawHead={.24*enter-.20*giveIn} crouch={.45+.16*pad-.09*giveIn}
      reach={[-.50,1.06+.36*(1-build)+.12*sway*dance,.58]} bib="#b38a52" stride={pad*7.5}/>
    <Warden at={mumAt} yaw={-2.03+1.52*enter+.28*giveIn} stride={enter*9.58} crouch={.11+.39*inspect+.36*replay-.28*giveIn}
      yawHead={-.28+.45*inspect+.25*stop+.26*sway*giveIn} reach={inspect>.1?[-.37-.12*replay,1.23-.26*replay+.22*giveIn,.48+.24*replay]:undefined}
      bib="#b36553" coat="#514544" horn={.90}/>
    {t<room+1.7&&<Block position={mix([-.91,1.67,-2.15],[-.77,1.95,-2.70],build)} size={[.70,.69,.25]} color="#a67c84"/>}
  </>;
}

export const scene6=storyScene(timing,{
  id:'scene6',title:'The place where sound can stay',shots:[
    {cue:'6.reply',zone:'bridge',...cam.hold({on:wrist,dist:1.68,yaw:24,pitch:13,fov:36}),
      note:'Repeat the same wrist insert as the opening, only let the hand enter carefully this time.',stage:(_,{sceneTime})=>Back(sceneTime)},
    {cue:'6.reply',
      cut:2.08,zone:'bridge',...cam.crane({on:[-.13,1.12,.68],onTo:[-.27,1.62,.64],dist:2.82,toDist:3.45,yaw:43,fromPitch:11,toPitch:6,fov:44}),
      note:'Lift from the completed pattern to the boy looking for the courage to answer.',stage:(_,{sceneTime})=>Back(sceneTime)},
    {cue:'6.tap',zone:'bridge',...cam.push({on:[-.25,1.08,.68],dist:2.05,to:1.67,yaw:18,pitch:13,fov:37}),
      note:'Reverse ownership of the wrist tap. Dad’s hand goes still as the small hand sets the pace.',stage:(_,{sceneTime})=>Back(sceneTime)},
    {cue:'6.back',zone:'bridge',...cam.truck({on:[-1.17,1.15,1.04],by:[-3.07,0,.17],dist:4.56,yaw:21,pitch:11,fov:49}),
      note:'Move with both heading sideways instead of toward the missing block, revealing the other route.',stage:(_,{sceneTime})=>Back(sceneTime)},
    {cue:'6.back',
      cut:1.79,zone:'bridge',...cam.truck({on:[-4.68,1.10,.34],by:[-.02,0,-2.78],dist:4.24,yaw:76,pitch:26,fov:47}),
      note:'Track from behind as they go single file on the side planks, with the broken center still visible beyond.',stage:(_,{sceneTime})=>Back(sceneTime)},
    {cue:'6.carry',zone:'bridge',...cam.truck({on:[.19,.86,-3.18],by:[-4.65,.28,2.19],dist:3.91,yaw:67,pitch:12,fov:48}),
      note:'Show Dad taking the heavy box, then pan past the absurd height of the wool pile in the child’s arms.',stage:(_,{sceneTime})=>Back(sceneTime)},
    {cue:'6.room',zone:'room',...cam.crane({on:[-.65,.83,.78],onTo:[.11,1.42,-1.01],dist:4.03,toDist:5.41,yaw:11,fromPitch:15,toPitch:19,fov:48}),
      note:'Wool pile match-cuts into a finished patchwork wall as the jukebox settles into its final place.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
    {cue:'6.wool',zone:'room',...cam.pan({from:[1.02,2.11,2.54],on:[-.51,1.65,-2.56],onTo:[-1.14,.33,.79],fov:48}),
      note:'Track down the wool blocks into the cushion the boy pushes under the last chair.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
    {cue:'6.listen',zone:'room',...cam.orbit({on:[-.08,1.12,-.16],dist:4.06,distTo:3.67,yaw:22,yawTo:2,pitch:9,fov:44}),
      note:'The same music now makes movement safe. Frame Dad swaying and the child testing a little dance.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
    {cue:'6.mum',zone:'room',...cam.truck({on:[2.15,1.55,1.16],by:[-1.34,0,-1.32],dist:3.67,yaw:-22,pitch:8,fov:45}),
      note:'The apron enters on the beat; the child stiffens for a moment when he notices who is here.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
    {cue:'6.mum',
      cut:2.49,zone:'room',...cam.crane({on:[.94,1.85,-.23],onTo:[.75,1.15,-.55],dist:3.06,toDist:2.46,yaw:8,fromPitch:5,toPitch:13,fov:41}),
      note:'Mum leans in like a suspicious inspector, but one horn is already keeping time.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
    {cue:'6.end',zone:'room',...cam.hold({on:[.57,1.15,-.64],dist:2.08,yaw:14,pitch:18,fov:39}),
      note:'Give the sudden silence to Mum’s hand. She moves first and the disc returns to the slot.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
    {cue:'6.sub',zone:'room',...cam.orbit({on:[.06,1.18,-.33],dist:4.51,distTo:4.74,yaw:15,yawTo:-12,pitch:10,fov:47}),
      note:'The best reveal is not a sign: Mum gives herself away by dancing while the boy pretends not to see.',stage:(_,{sceneTime})=>ListenRoom(sceneTime)},
  ],
});
