import { Block, cam, getPose, storyScene } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, Chest, Juke, Kid, kick, ledgeMark, mix, pop, recordMark, smooth, Warden } from './kit';
import { danger, Loose, Signal } from './bridge';
import { leapStart, thePause } from './scene4';
import { at, hit, timing } from './staging';

const gripPoint:Vec3=[-1.40,-1.67,-.54];
const kneePoint:Vec3=[-1.45,-.93,-.24];
const safe:Vec3=[-.61,.04,.92];
const ledgeTop=add(ledgeMark,[0,.05,0]);
function Rescue(t:number){
  const fly=smooth(t,hit.leap,hit.grip-hit.leap), sag=kick(t,hit.grip,.69), swing=kick(t,hit.grip+.37,1.91),
    knee=smooth(t,at('5.brace')+.10,.76), fall=kick(t,hit.chip+.13,.93), choose=smooth(t,at('5.choice')+.38,1.24), lean=smooth(t,at('5.need')+.23,1.20),
    turn=pop(t,hit.knock[0]+.12,.31), turnMore=pop(t,hit.knock[2]+.11,.51), scoop=smooth(t,hit.grab-.52,.66), hoist=smooth(t,at('5.arm')+.31,1.66);
  const contact=hit.knock.reduce((a,n,i)=>a+kick(t,n-.18,i===2?.44:.30),0);
  const latest=[...hit.knock].reverse().find(x=>t>=x+.09);
  const ear=latest===undefined?-1:t-latest-.09;
  const slide=.28*smooth(t,at('5.fall')+.18,1.46)+.52*smooth(t,at('5.turn')+.19,.92);
  const rise=mix(mix(leapStart,gripPoint,fly),kneePoint,knee);
  rise[1]+=.97*kick(t,hit.leap,.91)-.12*sag+.06*fall;
  rise[0]-=.15*swing;
  // Re-seat the elbow and knee while he searches for a place to knock.
  const reset=kick(t,at("5.choice")+1.47,1.02)+.62*kick(t,at("5.need")+1.81,1.15);
  rise[1]+=.08*reset;
  const boy=mix(rise,safe,hoist);
  const dad=mix(add(thePause,[0,0,-.18*slide]),[-.43,.04,.59],.53*turnMore+.25*scoop+.22*hoist);
  const aim=mix(add(danger,[0,.2,0]),[-.55,1.64,.88],hoist);
  const hand:Vec3=[-.55+.21*hoist,.56+1.00*hoist,.82-.08*hoist];
  return <>
    <Chest open={1.5}/><Juke at={recordMark}/><Signal/><Loose slip={slide} chip={t-hit.chip} age={t-hit.break}/>
    {Kid({at:boy,t,yaw:(-.42+.47*fly)*(1-knee)-1.43*knee+.87*hoist,look:mix(aim,ledgeTop,.63*choose*(1-hoist)),face:hoist>.66?'smile':choose>.4?'brave':'fear',
      pose:{...getPose('idle',t),bodyPitch:.38*kick(t,0,.33)+.30*knee-.24*hoist,
        armR:[-.18-2.63*fly+1.67*knee-.47*lean+.63*contact-.65*scoop+.64*hoist,0,-.13-.17*fly],
        armL:[-.25-2.49*fly+1.79*knee-.31*fall+.84*hoist-.29*reset,0,.18+.17*fly],
        legL:[-.68*kick(t,hit.leap,.86)+.43*swing-.96*knee+.78*hoist,0,.08],legR:[.55*kick(t,hit.leap,.65)-.32*swing+.23*fall,0,-.13]}})}
    <Warden at={dad} yaw={3.18+.76*turn+.58*turnMore+.26*scoop-.73*hoist} yawHead={-.2+.47*turn+.35*turnMore-.45*scoop} stride={slide*2.9+hoist*1.14}
      crouch={.07+.5*scoop-.38*hoist} reach={scoop>.12?hand:undefined} alert={Math.max(0,1-ear*3)*Number(ear>=0)} hear={ear} bib="#b38a52"/>
    {hit.knock.map((n,i)=>{
      const u=(t-n)/.32; if(u<0||u>=1) return null;
      return <Block key={n} position={add(ledgeTop,[.14+.31*u,.028+.19*u,-.08-i*.045])} size={[.055,.06,.057]} color="#dfcd9d" opacity={1-u}/>;
    })}
  </>;
}
export const scene5=storyScene(timing,{
  id:'scene5',title:'His first sound',shots:[
    {cue:'5.land',zone:'bridge',...cam.truck({on:[-.94,.83,-1.77],by:[-.37,-.55,1.37],dist:3.70,yaw:-92,pitch:10,fov:48}),cameraWindow:[.20,1.27],
      note:'Travel beside the jump rather than aiming ahead of it; cross the drop with the boy and end on the catch.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.land',
      cut:1.51,zone:'bridge',...cam.crane({on:[-1.43,-.58,-.23],onTo:[-1.44,-1.28,-.56],dist:2.53,toDist:2.78,yaw:-111,fromPitch:7,toPitch:-8,fov:44}),
      note:'Follow his legs swinging down, below the level of the fingers, so the narration lands with the miss.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.brace',zone:'bridge',...cam.hold({on:[-1.48,-.68,-.49],dist:2.50,yaw:-71,pitch:12,fov:42}),
      note:'Wait on the lift and the single bent knee breaking the line at the top edge of the step.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.fall',zone:'bridge',...cam.pan({from:[-2.31,1.37,-1.26],on:[.39,.33,-.05],onTo:[-.76,-.91,-.44],fov:48}),cameraWindow:[1.05,1.92],
      note:'Lead from Dad’s weight to a chip falling toward the shoe, which jerks out of its path.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.fall',
      cut:2.04,zone:'bridge',...cam.crane({on:[-.92,-.96,-.61],onTo:[-1.45,.09,-.31],dist:2.63,toDist:2.52,yaw:-107,fromPitch:-10,toPitch:5,fov:43}),
      note:'Allow the chip to drop out of frame while the lens comes back to the boy getting his balance.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.choice',zone:'bridge',...cam.orbit({on:[-1.46,.35,-.24],dist:2.37,distTo:1.96,yaw:-109,yawTo:-78,pitch:7,fov:37}),
      note:'Move into the eyeline before he lowers it to his hand; this is the rule he is choosing to break.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.need',zone:'bridge',...cam.pan({from:[-3.1,.99,-.17],on:[.24,1.88,.27],onTo:[-1.41,-.53,-.27],fov:47}),
      note:'Go from the last good foothold under Dad to the spot the boy has chosen to make the noise.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.need',
      cut:1.71,zone:'bridge',...cam.push({on:[-1.44,-.28,-.28],onTo:[-1.42,-.53,-.20],dist:2.82,to:2.12,yaw:-74,pitch:15,fov:39}),
      note:'Frame the wrist pulling back from the lit stone, echoing the farewell without replaying it.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.knock',zone:'bridge',...cam.hold({on:[-1.40,-.35,-.24],dist:1.87,yaw:-68,pitch:20,fov:39}),
      note:'Leave the ledge and hand unobstructed for the first decisive strike. The dust pops only on contact.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.pattern',zone:'bridge',...cam.truck({on:[.39,2.34,.41],by:[-.42,-.13,.13],dist:3.10,yaw:-138,pitch:8,fov:42}),
      note:'Watch the two horn pulses from the front as the third knock finally draws Dad’s shoulder around.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.turn',zone:'bridge',...cam.crane({on:[.37,1.80,.36],onTo:[.36,-.24,-.23],dist:4.28,toDist:3.95,yaw:-66,fromPitch:5,toPitch:22,fov:50}),
      note:'Track from the turn to the open gap, holding the block’s former space until it drops visibly out.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.turn',
      cut:2.15,zone:'bridge',...cam.crane({on:[.41,-.82,-.32],onTo:[.26,-3.53,-.53],dist:3.34,toDist:3.67,yaw:105,fromPitch:20,toPitch:-7,fov:46}),
      note:'Behind the kid, follow the chalky block through blue air and let the empty edge dominate before the reach.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.catch',zone:'bridge',...cam.pan({from:[-3.33,.48,-2.74],on:[-.17,1.18,.40],onTo:[-1.02,.07,-.26],fov:44}),
      note:'Shoot low across the edge so the hand appears from above it and not through the stone.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
    {cue:'5.arm',zone:'bridge',...cam.crane({on:[-1.18,-.06,-.28],onTo:[-.47,1.25,.60],dist:3.08,toDist:4.11,yaw:-43,fromPitch:1,toPitch:10,fov:43}),
      note:'Lift with the boy until the ground returns under him; end on both bodies at the safe side.',stage:(_,{sceneTime})=>Rescue(sceneTime)},
  ],
});
