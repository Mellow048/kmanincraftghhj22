import { cam, gaitPose, getPose, storyScene } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, boyEdge, boyFar, Chest, Disc, Juke, Kid, kick, ledgeMark, mix, recordMark, smooth, Warden } from './kit';
import { danger, Loose, Signal } from './bridge';
import { dadEnd } from './scene3';
import { at, hit, timing } from './staging';

export const leapStart:Vec3=[-.95,.038,-1.75];
export const thePause:Vec3=[.36,.035,.48];
export const pocket:Vec3=[-.98,.96,-1.88];
function Move(t:number){
  const eject=smooth(t,hit.stop-.10,.45), getBack=smooth(t,at('4.lost')+.01,2.72), lookDown=smooth(t,at('4.gap')+.13,.68),
    signal=smooth(t,at('4.try')+.08,.48)*(1-smooth(t,at('4.try')+2.04,.69)), find=smooth(t,at('4.jump')+.2,1.0), line=smooth(t,at('4.plan')+.24,1.44),
    holdBox=smooth(t,at('4.cost')+.12,.82), leave=smooth(t,at('4.leave')+.03,.73), tuck=smooth(t,at('4.leave')+1.33,.75);
  const travel=.48*smooth(t,0,3.00)+.22*smooth(t,3.08,3.03)+.22*smooth(t,6.21,3.18)+.08*smooth(t,at('4.try')+1.1,9.4);
  const slip=.23*smooth(t,at('4.crack')+.23,1.46)+.08*kick(t,at('4.crack')+1.30,1.22);
  const fetch=smooth(t,at('4.cost')-.15,.69)*(1-smooth(t,at('4.leave')+.42,1.48));
  const feet=mix(mix(mix(boyFar,boyEdge,getBack),leapStart,line),[-.13,.04,-2.61],fetch);
  const backing=getBack>0&&getBack<1, stepping=line>0&&line<1||fetch>0&&fetch<1;
  const metres=getBack*.72+line*.26+fetch*1.12;
  const gait=gaitPose('creep',metres);
  const slot=add(recordMark,[0,.48,0]);
  const disc=mix(mix(slot,[-.42,1.07,-2.56],eject),add(pocket,[.20*(1-line),-.26*signal+.14*Math.sin(t*5)*signal,0]),getBack);
  const look=mix(mix(add(thePause,[0,1.96,0]),danger,lookDown*(1-signal)),add(ledgeMark,[0,.15,.08]),find);
  return <group>
    <Chest open={1.50}/><Signal/><Loose slip={slip}/>
    <Juke at={mix(recordMark,add(recordMark,[-.33,.42,.42]),holdBox*(1-leave))} t={t+20} play={t<hit.stop}/>
    {tuck<.98&&<Disc at={add(disc,[.16*tuck,-.28*tuck,.10*tuck])} tilt={.75-eject*.81+tuck*.35} spin={eject*.30+tuck}/ >}
    {Kid({at:feet,t,yaw:backing?-0.37:fetch>0&&t>at("4.leave")+.42?-0.78:2.67-2.67*getBack-.40*line+2.62*fetch,anim:backing?'stagger':stepping?'creep':'idle',distance:backing||stepping?metres:undefined,look,face:lookDown>.4?'fear':'uneasy',
      pose:{...(backing||stepping?gait:getPose('idle',t)),bodyPitch:.18*(1-eject)-.22*signal+.29*line,
        armR:[-.58-.77*eject+.7*getBack-1.88*signal-.53*holdBox*(1-leave)+.44*tuck,0,-.11-.6*signal],
        armL:[-.22-2.1*signal-.83*holdBox*(1-leave),0,.12+.55*signal],
        legR:[backing||stepping?gait.legR[0]:0,0,0],legL:[backing||stepping?gait.legL[0]:0,0,0]}})}
    <Warden at={mix(dadEnd,thePause,travel)} yaw={3.18+.06*Math.sin(t*2)} stride={travel*10.9} yawHead={-.15+.28*Math.sin(t*.78)} crouch={.08+.16*kick(t,at('4.crack'),2.24)} bib="#b38a52"/>
  </group>;
}
export const scene4=storyScene(timing,{
  id:'scene4',title:'He cannot see the gap',shots:[
    {cue:'4.stop',zone:'bridge',...cam.crane({on:[.50,.74,-3.01],onTo:[-.19,1.16,-2.60],dist:1.93,toDist:2.83,yaw:35,fromPitch:17,toPitch:8,fov:41}),
      note:'Snap the music out at the disc pull and follow the disc up to the boy who can still hear Dad’s steps.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.stop',
      cut:1.57,zone:'bridge',...cam.truck({on:[.57,1.49,1.79],by:[-.09,0,-.62],dist:4.00,yaw:158,pitch:1,fov:46}),
      note:'Cut on a heavy step to Dad coming toward the camera along the old center line.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.lost',zone:'bridge',...cam.truck({on:[-.40,1.05,-2.44],by:[-.26,0,.63],dist:2.88,yaw:-33,pitch:7,fov:43}),
      note:'The child retreats off the exact place Dad is homing in on; keep the jukebox behind as evidence.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.lost',
      cut:1.87,zone:'bridge',...cam.pan({from:[.59,2.40,1.88],on:[.52,.49,-3.08],onTo:[.39,.23,-1.55],fov:47}),
      note:'Behind Dad’s horns, the empty line to the music box runs straight across the missing deck.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.gap',zone:'bridge',...cam.top({on:[.18,.05,-.77],height:6.35,to:5.29,spin:[-8,-1],fov:50}),
      note:'Overhead reveal separates the open central hole from the surviving wool stones on the right.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.crack',zone:'bridge',...cam.push({on:[.36,.20,-.20],dist:2.26,to:1.82,yaw:-53,pitch:18,fov:43}),
      note:'Watch the uneven block tilt under the weight nearly touching it; the surrounding stones do not move.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.try',zone:'bridge',...cam.hold({on:[-.66,1.29,-1.90],dist:3.11,yaw:4,pitch:5,fov:44}),
      note:'Face the boy so both waving arms separate from his silhouette and visibly drop when he remembers.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.try',
      cut:2.13,zone:'bridge',...cam.orbit({on:[.38,1.70,.60],dist:3.99,distTo:3.63,yaw:-139,yawTo:-119,pitch:5,fov:46}),
      note:'Reverse to the eyeless face; the horns are silent and the foot still tracks toward the wrong sound.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.jump',zone:'bridge',...cam.crane({on:[-.68,1.15,-1.86],onTo:[-1.36,-.52,-.24],dist:4.21,toDist:3.36,yaw:-73,fromPitch:8,toPitch:30,fov:46}),
      note:'Follow the boy’s eye down and across to the offset step. Its top catches the cool light below the deck.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.jump',
      cut:2.03,zone:'bridge',...cam.push({on:[-1.33,-.58,-.24],dist:2.28,to:1.93,yaw:-108,pitch:27,fov:38}),stillReason:'camera-reveal',
      note:'Clear the railing from view to show the intact landing face and how little room there is for feet.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.plan',zone:'bridge',...cam.truck({on:[-.62,1.02,-1.81],by:[-.42,0,.11],dist:3.06,yaw:-37,pitch:15,fov:44}),
      note:'Track the sidestep into the line of the jump; frame the face calculating before he looks back.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.cost',zone:'bridge',...cam.pan({from:[1.16,1.87,-.12],on:[-.47,1.08,-1.81],onTo:[.04,.68,-2.70],fov:45}),
      note:'Turn back with his last attempt to lift the bulky box, then see that he needs both hands empty.',stage:(_,{sceneTime})=>Move(sceneTime)},
    {cue:'4.leave',zone:'bridge',...cam.orbit({on:[-.78,.86,-1.85],dist:2.67,distTo:3.18,yaw:54,yawTo:79,pitch:13,fov:48}),
      note:'He sets down the box, almost puts the disc next to it, then tucks it away as he bends to spring.',stage:(_,{sceneTime})=>Move(sceneTime)},
  ],
});
