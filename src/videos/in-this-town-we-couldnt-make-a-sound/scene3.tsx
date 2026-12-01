import { cam, gaitPose, getPose, storyScene } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, boyEdge, boyFar, Chest, Juke, Kid, kick, mix, pop, recordMark, smooth, Warden } from './kit';
import { bare, homeSide, Loose, Signal } from './bridge';
import { at, cue, hit, timing } from './staging';

const songAge=cue('3.music')-cue('2.slide')+at('2.slide')-hit.song;
export const dadEnd:Vec3=[.59,.04,2.20];
const stare:Vec3=[.43,.86,-3.02];
function Listen(t:number){
  const first=smooth(t,0,.87), closer=smooth(t,1.42,1.20), drift=smooth(t,3.29,1.55), beat=t-at('3.beat');
  const bounce=(kick(beat,.64,.25)+kick(beat,.94,.25)+kick(beat,1.23,.64))*.9 + Math.sin(Math.PI*2*(t+songAge)*1.8)*.11;
  const remember=smooth(t,at('3.beat')+.30,1.24)*(1-smooth(t,at('3.want')+.12,1.04));
  const want=smooth(t,at('3.want')+.16,1.04), reach=smooth(t,at('3.heel')+.10,1.43), heel=smooth(t,hit.heel-.33,.33), stiff=kick(t,hit.heel,.43),
    retreat=smooth(t,hit.heel+.51,2.05), turn=pop(t,hit.ear,.24), dadWalk=smooth(t,hit.ear+.61,1.37);
  const pos=mix(boyFar,[-.38,.036,-2.93],.62*closer-.25*drift+.63*reach);
  pos[0]+=.16*heel; pos[1]+=.042*bounce;
  const final=mix(pos,boyEdge,retreat);
  const stepping=closer>0&&closer<1 || reach>0&&reach<1 || retreat>0&&retreat<1;
  const gait=gaitPose('creep',closer*.38+reach*.39+retreat*1.14);
  const look=mix(add(stare,[0,closer*.34,0]),[.38,2.05,2.55],want*(1-reach)+retreat);
  final[1]+=.051*kick(t,hit.heel+.52,.62);
  return <>
    <Chest open={1.5}/><Loose/><Signal age={t-hit.heel}/>
    <Juke at={recordMark} t={t+songAge} play/>
    {Kid({at:final,t,look:mix(look,bare,stiff),yaw:retreat>0?-.44:3.2-.32*first-.58*closer+.36*want,anim:stepping?'creep':'idle',distance:stepping?closer*.38+reach*.39+retreat*1.14:undefined,face:stiff>.10||retreat>.4?'fear':first<.8?'wow':'smile',motion:-bounce,
      pose:{...(stepping?gait:getPose('idle',t)),bodyPitch:.03+.24*closer-.22*drift+.14*reach-.35*stiff,
        armR:[-.17-.44*first+.46*closer-.53*remember-.96*reach+.34*stiff+bounce*.18,0,-.10-.28*stiff],
        armL:[-.12-.41*first+.57*closer-.84*remember-.36*stiff,0,.14+.16*stiff],legL:[(stepping?gait.legL[0]:0)-.21*reach+.28*heel,0,0]}})}
    <Warden at={mix(homeSide,dadEnd,dadWalk)} yaw={.55+2.51*turn} yawHead={-.48-.41*turn+.68*dadWalk} bib="#b38a52" stride={dadWalk*3.6} crouch={.12+.13*kick(t,hit.ear,.59)}
      alert={kick(t,hit.ear-.04,.70)} hear={t-hit.ear}/>
  </>;
}
export const scene3=storyScene(timing,{
  id:'scene3',title:'A song loud enough to hear',shots:[
    {cue:'3.music',zone:'bridge',...cam.orbit({on:[-.32,1.21,-2.65],dist:2.50,distTo:2.24,yaw:104,yawTo:128,pitch:5,fov:38}),
      note:'Orbit toward his eyes as his shoulders move back from the first note and the fear turns into a smile.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.still',zone:'bridge',...cam.crane({on:[.36,.74,-3.04],onTo:[.19,1.10,-2.88],dist:2.53,toDist:2.82,yaw:67,fromPitch:22,toPitch:9,fov:44}),
      note:'Put the rising notes beside the face as he inches closer, with the box remaining planted on the wool.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.still',
      cut:1.86,zone:'bridge',...cam.orbit({on:[-.32,1.18,-2.86],dist:2.57,distTo:2.39,yaw:155,yawTo:133,pitch:3,fov:39}),
      note:'Stay at face height when the wait becomes delight; catch the lean back and the first nod on the beat.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.beat',zone:'bridge',...cam.hold({on:[-.27,.96,-2.83],dist:2.44,yaw:115,pitch:19,fov:37}),
      note:'His hand involuntarily plays the rhythm against the cuff; the camera sits close enough to see the gesture.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.beat',
      cut:2.14,zone:'bridge',...cam.orbit({on:[.03,1.04,-2.92],dist:3.30,distTo:3.09,yaw:131,yawTo:83,pitch:6,fov:43}),
      note:'Swing across the music to his listening face and carry his rising eyeline to Dad’s side of the bridge.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.want',zone:'bridge',...cam.pan({from:[-1.27,1.91,-3.85],on:[.44,.76,-3.17],onTo:[.39,1.79,2.01],fov:54}),
      note:'Over his shoulder toward the other bank. Dad is small here because the space separating them is the point.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.heel',zone:'bridge',...cam.crane({on:[.19,.92,-2.99],onTo:[-.19,.27,-2.81],dist:2.55,toDist:2.10,yaw:62,fromPitch:6,toPitch:24,fov:42}),
      note:'Start following the hand, then leave that target for the foot crossing the wool seam.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.heel',
      cut:2.27,zone:'bridge',...cam.hold({on:[-.24,.20,-2.81],dist:1.68,yaw:10,pitch:14,fov:40}),
      note:'Low floor insert from behind the heel: the heel lands outside the wool and the first sculk patch lights at contact.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.answer',zone:'bridge',...cam.truck({on:[.06,.24,-2.56],by:[.62,.18,4.67],dist:4.58,yaw:59,pitch:39,fov:48}),
      note:'Chase the signal on the floor around the missing stones; it leads the eye to the far bank before the reverse.',stage:(_,{sceneTime})=>Listen(sceneTime)},
    {cue:'3.other',zone:'bridge',...cam.orbit({on:[.38,2.12,2.47],onTo:[.59,2.02,2.2],dist:3.17,distTo:2.82,yaw:125,yawTo:153,pitch:6,fov:43}),
      note:'The effect fires from the ears during the turn. His whole weight follows his head and starts toward the box.',stage:(_,{sceneTime})=>Listen(sceneTime)},
  ],
});
