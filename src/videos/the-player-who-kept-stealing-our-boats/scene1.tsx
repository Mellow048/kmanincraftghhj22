import {roomBeat,townBeat} from '../../serverlore-batch/lore';
import {Bed, Block, Torch, Vox, getPose, plantForGrip, type Pose, actionBeat, traverse, type StoryShot} from '../../engine';
import {Pillager, Villager} from '../../../Topics/InThisTown';
import {directedCoverage, actor, add, bearing, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';

import {accent, compressedImpact} from '../../serverlore-batch/performance';

const dock=[0,.09,4.38] as V, tied=[.62,-.32,3.28] as V, far=[.35,-.32,-4.49] as V;
const dark='overworld-night', dusk='overworld-golden', day='overworld-day';
const crew=torso('sela'), narrator=torso('narrator'), farmer=torso('farmer',[0,.82,0],[.47,.75,.47]);
const boat=prop('boat',[0,.28,0],[.74,.38,.80]), sitting=prop('boat',[0,.85,0],[.62,1.14,.75]);
const path=(p:number,a:V,b:V)=>lerp(a,b,smooth(p,.02,.92));
function boarding(t:number,hit:number) {
 const land=actionBeat(t,hit,{windup:.1,strike:.19,recover:.24});
 return {arrival:land.drive,fall:land.contact};
}
function Paddle({p,yaw=0,tilt=-.42}:{p:V;yaw?:number;tilt?:number}){return <group position={p} rotation={[0,yaw,tilt]}>
 <Vox kind="log" position={[0,-.11,0]} size={[.054,1.08,.057]} tint="#c38750" />
 <Vox kind="planks" position={[0,-.77,0]} size={[.25,.39,.085]} tint="#bf7e47" />
</group>}
function Shield({p}:{p:V}){return <group position={p}><Vox kind="planks" size={[.56,.79,.095]} tint="#b47c52"/><Block position={[0,.34,.057]} size={[.55,.09,.03]} color="#bfc0bd"/><Block position={[0,-.34,.056]} size={[.55,.09,.03]} color="#bfc0bd"/><Block position={[0,0,.068]} size={[.16,.15,.048]} color="#d0c8a8"/></group>}
function skiff(p:V,yaw:number,t:number,o:{id?:string;hidePlayerTags?:boolean;crouch?:number;sela?:boolean;viewer?:boolean;farmer?:boolean;rescue?:boolean;helper?:string;row?:boolean;strain?:number;pair?:boolean;fall?:number;duck?:number;arrival?:number}={}){
 const stroke=o.row?Math.sin(t*6.4):0, reach=o.row?Math.cos(t*6.4):0;
 const thrust=o.row?1:0, landing=o.fall??0;
 const roll=.075*stroke+.027*Math.sin(t*2.6)-.11*landing+.12*(o.strain??0);
 const rowHand=(s:number):V=>[s*(.58+.10*reach),.86+.16*stroke,.27+.36*reach];
 const paddle=(s:number)=>(h:V)=><Paddle p={h} yaw={.60*reach} tilt={s*(-.94+.43*stroke)}/>;
 return <group key={o.id??'boat'} position={add(p,[0,.024*Math.sin(t*3.5)+.022*thrust*reach-.085*landing,0])} userData={{movingPlatform:true}} rotation={[.044*reach,yaw,roll]}>
  <Vox kind="planks" position={[0,.04,0]} size={[.98,.18,1.62]} tint="#bc814e" />
  {[-1,1].map(s=><group key={s}>
   <Vox kind="planks" position={[s*.49,.23,0]} size={[.14,.35,1.69]} tint="#c58a55" />
   <Vox kind="planks" position={[0,.24,s*.79]} size={[.95,.35,.15]} tint="#a66d40" />
   <Vox kind="planks" position={[0,.21,s*.32]} size={[.91,.09,.18]} tint="#865334" />
   <Block position={[s*.568,.18,0]} size={[.022,.083,1.49]} color="#865537" />
  </group>)}
  {o.viewer&&actor({id:'aboard',nameTag:o.hidePlayerTags||o.sela?false:undefined,p:[-.28,.15,-.28],sit:1-.35*(o.crouch??0),crouch:o.crouch??o.duck??0,
    face:o.crouch?'calm':o.farmer?'wow':'brave',yaw:o.farmer?-.58-(o.arrival??0)*.34:0,time:t,
    look:lerp([-.10,.92,1.52],[.36,1.06,-.35],o.arrival??Number(!!o.farmer)),
    effort:o.row&&(!o.sela||o.pair)?.33+.50*reach:0,recoil:landing,bank:-roll*.83,
    hand:o.row&&(!o.sela||o.pair)?add(rowHand(1),[0,0,-.55]):undefined,held:o.row&&(!o.sela||o.pair)?paddle(1):undefined})}
  {o.sela&&actor({id:'sela',nameTag:o.hidePlayerTags?false:undefined,p:[0,.15,.33],sit:1,style:'lead',time:t,face:'brave',
    hand:rowHand(1),other:rowHand(-1),effort:thrust*(.34+.54*reach),recoil:landing+(o.strain??0),bank:-roll*.7,held:paddle(1)})}
  {o.helper&&actor({id:o.helper==='helper'?'guard2':'guard1',p:[0,.15,.33],sit:1,style:o.helper,time:t,face:'brave',
    hand:rowHand(1),other:rowHand(-1),effort:thrust*(.34+.54*reach),bank:-roll*.7,held:paddle(1)})}
  {o.farmer&&<Villager position={[o.viewer?.32:0,.20,-.36]} scale={.75} sit hat="straw" rotationY={o.viewer?-.57:0} turn={-.3+.26*Math.sin(t*2.1)} tilt={-roll} lean={landing*.23}/>}
  {o.arrival!==undefined&&!o.farmer&&<Villager position={add(lerp(o.rescue?[.06,.29,.73]:[.39,.59,-1.25],[.32,.20,-.36],o.arrival),[0,jump(o.arrival,.18),0])}
    rotationY={.36-.93*o.arrival} scale={.75} sit={smooth(o.arrival,.14,.97)} hat="straw" lean={jump(o.arrival,.40)} turn={-.38*o.arrival}/>}
  {o.row&&[-1,1].flatMap(s=>[0,1,2].map(i=>{const age=(t*1.02+i/3+(s+1)*.09)%1;
    return <Block key={`wake${s}:${i}`} position={[s*(.60+.81*age),.005,-.31-1.84*age]}
      rotation={[0,s*.48,0]} size={[.13+age*.17,.026,.26+.51*age]} color={i?'#9bdce5':'#c1eeea'} opacity={.6*(1-age)} />;
  }))}
 </group>
}
const boats=(n:number,z:number,t:number,spacing=1.44)=>Array.from({length:n},(_,i)=>skiff([(i-(n-1)/2)*spacing,-.32,z],i%2?.12:-.18,t,{id:`moored${i}`}));
function beds(n:number){return [-1.84,0,1.82].map((x,i)=><group key={`bed${i}`} position={[x,0,-1.5]}>
  <Bed width={.93} length={1.58} blanket={['#af6351','#c59b57','#78958e'][i]} frame="#8a623b" />
  {i<n&&<Villager position={[-.26,0,1.03]} rotationY={.10+i*.26} scale={i===2?.69:.77} hat={i===2?'straw':'none'} />}
 </group>)}
function raiders(a:V,p:number){return [0,1,2].map(i=>{const w=move(add(a,[(i-1)*1.13,0,3.12+i*.57]),add(a,[(i-1)*.93,0,i*.52]),p,0,.97);return <Pillager key={`raid${i}`} position={w.position} rotationY={w.rotationY} scale={i===1?1.04:.87} n={i} walk={w.animDistance} crossbow chief={i===1} />})}
function arrow(p:number,start:V,end:V){const u=smooth(p,.19,.60);return <group key="arrow" position={lerp(start,end,u)} rotation={[.4,0,-.25]}><Block size={[.058,.050,.74]} color="#aa8969"/><Block position={[0,0,-.35]} size={[.12,.10,.10]} color="#d1cfaf"/><Block position={[0,0,.30]} size={[.12,.1,.12]} color="#9b9fa0"/></group>}
const embark=[.02,.09,4.57] as V;
import {storyScene,type Timing} from '../../engine';
import clock from './timing.json';
export const timing=clock as Timing;
const delta=(a:V,b:V):V=>[b[0]-a[0],0,b[2]-a[2]];

const arrowMark:V=[.70,.22,4.60];
const shaftAt=(origin:V,tip:V,u:number)=>{
 const axis=Math.atan2(tip[0]-origin[0],tip[2]-origin[2]);
 return <group position={lerp(origin,tip,u)} rotation={[.17,axis,0]}>
  <Block size={[.043,.042,.65]} color="#99754c"/>
  <Block position={[0,0,-.31]} size={[.14,.11,.14]} color="#e8dcc1"/>
  <Block position={[0,0,.31]} size={[.082,.073,.09]} color="#9aadb2"/>
 </group>;
};
const escapeAt=(t:number)=>{
 const hull=traverse([.44,-.32,2.67],[.24,-.32,.30],t,-.12,2.86).position;
 const hit=actionBeat(t,1.85,{strike:.14,recover:.26});
 return skiff(hull,Math.PI-.07+hit.contact*.28,t,{viewer:true,sela:true,farmer:true,row:true,duck:.82*hit.contact});
};
const shovePose:Pose={...getPose('crouch',0),bodyPitch:1.23,legR:[-2.55,0,.07],legL:[-2.42,0,-.085],kneeR:[2.40,0,0],kneeL:[2.10,0,0]};
const shoveYaw=2.90, transom:V=[.35,.205,4.11];
const launchFoot=plantForGrip(shovePose,shoveYaw,1,transom,.09,[.20,0,-.98]);
export const scene1=storyScene(timing,directedCoverage(timing,'1.03',{
 id:'scene1',title:"The Player Who Kept Stealing Our Boats",shots:[
 {cue:'1.01',
  zone:'river',look:dark,
  from: [-2.76,1.68,1.03],
  to: [-2.78,1.55,-.61],
  target:[.53,.38,3.15], targetTo:[.45,.38,1.64], fov:62,subjects:[boat],
  note:'Cold open from behind the mooring post: Sela rows the last hull away, leaving the mooring post empty.',
  stage:(t,{p})=><>{skiff(lerp([.56,-.32,3.43],[.44,-.32,1.39],smooth(p,-.24,1.31)),Math.PI,t,{sela:true,row:true,hidePlayerTags:true})}<Vox kind="log" position={[.95,.16,4.02]} size={[.18,.48,.18]}/></>,
 },
 {cue: '1.01', zone:'river', look:dusk,
  cut: 0.87,
  from: add(pt(-.24,7.13,.88),[-2.33,1.87,-3.57]),
  to: add(pt(.02,4.83,.71),[-.97,1.19,-3.31]),
  target: pt(-.24,7.13,.88), targetTo:pt(.02,4.83,.82), fov:62, subjects:[narrator],
  note: 'Match to morning; the narrator runs up and brakes at the now-empty mooring.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(pt(-.25,7.87,.09),pt(-.48,4.58,.09),p,-.12,.78), stop=accent(p,.63,.77,.96);return <>{actor({id:'narrator',p:dock,time:t,walk:w,face:'wow',run:true,effort:.35*w.gaitWeight,recoil:stop,crouch:stop*.42,look:lerp([-.36,1.2,3.84],[.4,.02,3.08],smooth(p,.41,.73))})}<Vox kind="log" position={[.95,.16,4.02]} size={[.18,.48,.18]}/></>})(p,t),
 },
 {cue: '1.02', zone:'river', look:day,
  from: add(pt(.40,3.66,.24),[-.59,2.95,4.12]),
  to: add(pt(.40,3.66,.24),add([-.59,2.95,4.12],[-.20,-.085,-.19])),
  target: pt(.40,3.66,.24), fov:57, subjects:[boat],
  note: 'Over the pier: three fresh oak hulls splash down, then the next cut shows the last one.',
  stage: (t,{p})=>((p:number,t:number)=><>{[0,1,2].map(i=>skiff([.78+i*1.31,-.32+.63*(1-compressedImpact(p,.055+i*.09,.30+i*.09,.62+i*.09)),3.57],.10,t,{id:i===0?'boat':`boat${i}`}))}{actor({id:'guard1',p:[.59,.09,4.97],style:'friend',time:t,crouch:smooth(p,.08,.41),hand:[.66,.33,4.40]})}</>)(p,t),
 },
 {cue:'1.02',
  cut: 0.87,
  zone:'river',look:day,
  from:[1.41,1.71,.13],
  to:[1.54,1.64,.18],
  target:[.58,.65,3.99],targetTo:[.40,.73,3.58],fov:64,subjects:[boat,torso('guard1')],
  note:'Water-side proof: Rowan leans into the transom with both arms; the hull shoots off his hands.',
  stage:t=>{
   const drive=smooth(t,.13,.40), coast=smooth(t,.40,1.08);
   const rise=smooth(t,.32,.72);
   const hull:V=[.64,-.207-.113*drive,3.25-.21*drive-.25*coast];
   const rim=add(transom,[0,-.113*drive,-.21*drive]);
   return <>{skiff(hull,0,t)}{skiff([1.95,-.32,3.31],.06,t,{id:'second'})}{skiff([3.19,-.32,3.25],.03,t,{id:'third'})}
    {actor({id:'guard1',p:launchFoot,style:'friend',time:t,yaw:shoveYaw,look:lerp(rim,[2.7,.40,3.31],smooth(t,.63,1)),face:'brave',
    contactPose:{pose:shovePose,weight:1-rise},hand:lerp(rim,add(launchFoot,[-.24,.99,-.36]),rise),other:lerp(add(rim,[.53,0,0]),add(launchFoot,[.38,1.01,-.44]),rise)})}
    {t>.32&&flecks(add(hull,[.40,.08,.27]),smooth(t,.32,.78),'#a3e9f2','launch-splash')}
   </>;
  },
 },
 {cue:'1.02',
  cut: 1.93,
  zone:'river',look:dusk,
  from:[-2.18,1.86,1.36],
  to:[-1.99,1.79,1.22],
  target:[-.14,.84,4.91],fov:64,subjects:[narrator],
  note:'Match cut across sunrise: the slips are bare. Alex jerks to a stop and points out the empty water to Rowan.',
  stage:t=>{
   const w=traverse([-.56,.09,5.75],[-.52,.09,4.45],t,-.16,.36), stop=actionBeat(t,.38,{strike:.12,recover:.34});
   return <>{actor({id:'narrator',p:w.position,walk:w,run:true,time:t,face:'wow',recoil:stop.contact,look:lerp([.60,.12,3.30],[.64,1.43,4.65],smooth(t,.43,.73)),hand:lerp([-.78,.89,4.68],[-.31,1.13,3.87],stop.drive)})}
    {actor({id:'guard1',p:[.59,.09,4.74],style:'friend',time:t,yaw:2.70-.75*smooth(t,.46,.75),face:'wow',look:lerp([.46,.11,3.22],[-.49,1.46,4.50],smooth(t,.37,.63))})}</>;
  },
 },
 {cue: '1.label',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('guard1'),torso('sela')],
  note: "Rowan nailed a THIEF sign to Sela\u2019s dock.",
  stage: t=>townBeat('boats','label',t),
 },
 {cue: '1.cost',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('guard1'),torso('sela')],
  note: "Then he locked up the spare boats.",
  stage: t=>townBeat('boats','cost',t),
 },
 {cue: '1.03', zone:'river', look:dark,
  from: add(pt(.50,3.51,.71),[-2.46,2.31,-2.15]),
  to: add(add(pt(.50,3.51,.71),delta(tied,[.53,-.32,3.15])),[-2.79,1.25,-2.39]),
  target: pt(.50,3.51,.71), targetTo:add(pt(.50,3.51,.71),delta(tied,[.53,-.32,3.15])), fov:58, subjects:[sitting],
  note: 'From behind the mooring posts, the narrator ducks beneath the oak rim.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,tied,[.53,-.32,3.15]),Math.PI,t,{viewer:true,hidePlayerTags:true,crouch:.30+.64*smooth(t,.73,1.03)}))(p,t),
 },
 {cue: '1.04', zone:'river', look:dark,
  from: add(pt(-.29,6.08,.95),[2.23,1.55,-3.72]),
  to: add(pt(-.24,4.83,.97),add([2.23,1.55,-3.72],[-.20,-.085,-.19])),
  target: pt(-.29,5.92,.95), targetTo:pt(-.24,4.24,.97), fov:62, subjects:[crew],
  note: 'From water level, Sela runs between the two torches to the last hull.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=traverse(pt(-.61,7.74,.09),pt(-.37,4.49,.09),t,.16,1.13);return <>{actor({id:'sela',p:dock,time:t,style:'lead',walk:w,run:true,look:tied})}{skiff(tied,Math.PI,t,{viewer:true,hidePlayerTags:true,crouch:.94})}</>})(p,t),
 },
 {cue: '2.01', zone:'river', look:dark,
  from: add(pt(.27,3.82,.75),[1.74,2.40,4.49]),
  to: add(pt(.27,3.82,.75),add([1.74,2.40,4.49],[-.20,-.085,-.19])),
  target: pt(.27,3.82,.75), fov:62, subjects:[crew,boat],
  note: 'See Sela put both feet on the edge and grab the boat before she shoves off.',
  stage: (t,{p})=>((p:number,t:number)=><>{skiff(tied,Math.PI,t,{viewer:true,hidePlayerTags:true,crouch:.94})}{actor({id:'sela',p:embark,time:t,style:'lead',walk:move([-.38,.09,4.99],[.04,.09,4.51],p,.03,.48),crouch:smooth(p,.24,.71)*.69,hand:[.48,.31,4.14],look:[.38,.46,3.22],effort:accent(p,.29,.59,.94),other:lerp([-.03,.78,4.58],[.22,.34,4.19],smooth(p,.17,.55))})}</>)(p,t),
 },
 {cue: '2.02', zone:'river', look:dark,
  from: add(pt(.66,3.36,.59),[2.15,1.74,-2.95]),
  to: add(add(pt(.66,3.36,.59),delta(tied,[.48,-.32,2.46])),[.91,1.34,-2.62]),
  target: pt(.66,3.36,.59), targetTo:add(pt(.66,3.36,.59),delta(tied,[.48,-.32,2.46])), fov:60, subjects:[sitting], stillReason:"camera-reveal",
  note: 'From behind the stern the hull pulls away; a straw-hatted passenger is sitting close enough to surprise the stowaway.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,tied,[.48,-.32,2.46]),Math.PI-.18*(1-smooth(p,.07,.92)),t,{viewer:true,sela:true,row:true,...boarding(t,1.18),duck:.92*(1-smooth(t,1.03,1.44))}))(p,t),
 },
 {cue: '2.03', zone:'river', look:dark,
  from: add(pt(.49,2.56,.55),[-2.80,1.41,-3.40]),
  to: add(pt(.49,2.56,.55),add([-2.80,1.41,-3.40],[-.20,-.085,-.19])),
  target: pt(.49,2.56,.55), fov:57, subjects:[sitting],
  note: 'In the boat, Sela twists in her seat and points back to the road.',
  stage: (t,{p})=>((p:number,t:number)=>{const b=path(p,[.48,-.32,2.71],[.43,-.32,2.40]);return <>{skiff(b,Math.PI,t,{viewer:true,farmer:true})}{<group position={b} userData={{movingPlatform:true}}>{actor({id:'sela',p:[0,.16,-.56],sit:1,style:'lead',time:t,yaw:2.44-2.02*smooth(t,.13,.55),hand:lerp([.38,.78,-.27],[.32,1.47,.46],actionBeat(t,.73,{windup:.22,strike:.18,recover:.61}).contact),look:lerp([.31,1.30,.23],[0,1.39,8.0],smooth(t,.14,.55))})}</group>}</>})(p,t),
 },
 {cue: '2.04', zone:'river', look:dark,
  from: add(pt(0,9.26,1.02),[1.68,1.24,-4.44]),
  to: add(pt(.08,8.25,.98),add([1.68,1.24,-4.44],[-.20,-.085,-.19])),
  target: pt(0,9.26,1.02), targetTo:pt(.08,8.25,.98), fov:60, subjects:[torso('raid1')],
  note: 'Reverse up the cobble lane: three armed pillagers advance into the torchlight.',
  stage: (t,{p})=>((p:number,_t:number)=>raiders([0,.012,7.95],p))(p,t),
 },
 {cue: '3.01', zone:'river', look:dark,
  from: [-1.22,2.30,5.71],
  to: [-1.72,1.89,4.76],
  target: [.36,.61,2.42], targetTo:[.30,.59,1.32],fov:64, subjects:[sitting],
  note: 'Chase the loaded skiff out of the dock instead of holding on the starting position.',
  stage: t=>escapeAt(t),
 },
 {cue: '3.01', zone:'river', look:dark,
  cut: 1.52,
  from:[-1.12,1.55,2.75],
  to:[-.88,1.28,2.91],
  target:[.62,.33,4.57],fov:55,subjects:[prop('struck-post',[0,0,0],[.16,.33,.16])],stillReason:"camera-reveal",
  note:'Reverse tight onto the dock post: the shot hits the oak and shakes chips free as the boat gets away.',
  stage:(t)=>{const hit=actionBeat(t,.33,{strike:.19,recover:.25});const q=hit.drive;return <>
    {escapeAt(t+1.52)}<group key="struck-post" position={arrowMark}/>
    <Vox kind="log" position={[.70,.23,4.81]} size={[.22,.43,.20]}/>
    <Torch position={[.70,.48,4.81]} light={2.4}/>
    {t>=.14&&shaftAt([.82,1.22,7.75],[.69,.29,4.60],q)}
    {t>.30&&t<.78&&flecks(arrowMark,smooth(t,.30,.76),'#dca463')}
  </>;},
 },
 {cue: '3.03', zone:'river', look:dusk,
  from: add(pt(.11,-2.71,.40),[3.64,2.74,4.11]),
  to: add(pt(.12,-3.73,.40),[2.24,3.46,4.14]),
  target: pt(.11,-2.71,.40), targetTo:pt(.12,-3.73,.40), fov:63, subjects:[boat],
  note: 'Lift over the arriving bow to make the same stolen boats visible at a hidden landing.',
  stage: (t,{p})=>{const brake=actionBeat(t,1.56,{strike:.17,recover:.40});const b=traverse([.01,-.32,-2.21],[.07,-.32,-3.81],t,-.18,1.65).position;
   return <>{boats(3,-4.59,t)}<Torch position={[-.91,.75,-5.31]} light={2.4}/><Torch position={[1.23,.75,-5.31]} light={2.1}/>
    {skiff(b,Math.PI+.17*brake.contact,t,{viewer:true,sela:true,farmer:true,row:true,strain:brake.contact})}</>; },
 },
 {cue: '3.04', zone:'shelter', look:dusk,
  from: add(pt(-.70,1.49,.96),[2.82,1.39,4.02]),
  to: add(pt(-.56,-.09,.88),[1.87,1.29,3.91]),
  target: pt(-.70,1.49,.96), targetTo:pt(-.56,-.09,.88), fov:62, subjects:[narrator],
  note: 'The narrator brakes when the rescued villagers step out between the beds to meet him.',
  stage: (t)=>{const stop=actionBeat(t,1.01,{strike:.15,recover:.30}),w=traverse([-.77,0,1.67],[-.64,0,-.04],t,-.13,1.03);
   const v=traverse([-.26,0,-.47],[.12,0,.35],t,1.06,1.74);
   return <>{beds(1)}<Villager key="arriving-villager" position={v.position} rotationY={v.rotationY} scale={.77} walk={v.animDistance} gaitWeight={v.gaitWeight} lookAt={[-.64,1.2,-.02]}/>
    {actor({id:'narrator',p:w.position,walk:w,time:t,face:'wow',recoil:stop.contact,look:lerp([-.16,1.11,-1.67],[.1,1.2,.35],smooth(t,.96,1.48))})}</>; },
 },
 {cue: '3.home',
  zone:'lore-room', look:'warm-room',
  from: [1.93, 1.95, 3.78],
  to: [1.6, 1.83, 3.62],
  target: [-0.25, 0.99, 1.08], fov:71, subjects:[torso('sela')],
  note: "Establish the real desk and the person who has been missing.",
  stage: t=>roomBeat('boats','home',t),
 },
 {cue: '3.photo',
  zone:'lore-room', look:'warm-room',
  from: [-2.89, 1.67, 1.55],
  to: [-2.55, 1.66, 0.96],
  target: [-0.1, 1.07, 0.79], stillReason:'camera-reveal', fov:69, subjects:[torso('sela')],
  note: "Show the evidence with the player\u2019s hands in the frame.",
  stage: t=>roomBeat('boats','photo',t),
 },
 {cue: '3.reason',
  zone:'lore-room', look:'warm-room',
  from: [-2.72, 1.61, 1.36],
  to: [-2.41, 1.44, 0.74],
  target: [0.28, 1.03, 0.71], stillReason:'camera-reveal', fov:69, subjects:[torso('sela')],
  note: "Hold on the shared space and the detail that explains the habit.",
  stage: t=>roomBeat('boats','reason',t),
 },
 {cue: '4.02', zone:'shelter', look:dusk,
  from: add(pt(1.72,-1.13,.74),[1.42,2.57,2.53]),
  to: add(pt(1.72,-1.13,.74),add([1.42,2.57,2.53],[-.20,-.085,-.19])),
  target: pt(1.72,-1.13,.74), fov:57, subjects:[prop('empty',[0,0,0],[.87,.15,1.39])], stillReason:"camera-reveal",
  note: 'Cut down onto the unoccupied bed as Sela reaches for its blanket.',
  stage: (t,{p})=>((p:number,t:number)=><>{beds(2)}{actor({id:'sela',p:[1.12,0,-.21],style:'lead',yaw:2.81,time:t,face:'fear',crouch:smooth(p,.11,.69)*.6,look:[1.82,.60,-1.70],hand:[1.58,.62,-1.02]})}<group key="empty" position={[1.82,.49,-1.50]}/></>)(p,t),
 },
 {cue: '4.03', zone:'river', look:dark,
  from: [-2.83,1.07,2.68],
  to: [-2.59,.67,2.87],
  target: [-1.27,.32,4.84], targetTo:[-1.26,.25,4.86],fov:54,subjects:[farmer],
  note: 'A farmer leans around the support, then ducks again when an arrow crosses behind him.',
  stage: (t)=>{const peep=actionBeat(t,.68,{windup:.15,strike:.24,recover:.61});return <>
    <Villager key="farmer" position={[-1.46+.17*peep.contact,-.29,4.79]} scale={.71} rotationY={-2.05} hat="straw"
     lean={-.12-.23*peep.contact} turn={-.31*peep.contact} tilt={.21*peep.contact} nod={.32*(1-peep.contact)}/>
    {t>.93&&t<1.18&&shaftAt([-.42,.49,6.69],[-2.35,.12,3.88],smooth(t,.93,1.18))}</>; },
 },
 {cue: '4.04', zone:'river', look:dusk,
  from: add(pt(.35,-4.12,.61),[-2.03,1.79,-4.18]),
  to: add(pt(.35,-4.12,.61),[-2.18,1.71,-4.37]),
  target: pt(.35,-4.12,.61),targetTo:pt(.21,-3.89,.48), fov:58, subjects:[sitting],
  note: 'From behind Sela, the oar hits a jutting stone and the broken blade tumbles free.',
  stage: (t,{p})=>{const hit=actionBeat(t,1.09,{strike:.11,recover:.30});const b=traverse(far,[.38,-.32,-3.84],t,-.1,1.27).position;
   const q=smooth(t,1.09,1.52);return <>{skiff(b,.15+.52*hit.drive,t,{sela:true,row:t<1.09,strain:hit.contact})}
   <Vox kind="stone" position={[-.46,-.30,-3.76]} size={[.56,.39,.55]}/>
   {t>=1.09&&<Paddle p={add(lerp([-.43,.27,-3.86],[-1.20,-.15,-3.55],q),[0,jump(q,.28),0])} tilt={-.95-q*4.4}/>}
   {t>=1.09&&t<1.68&&flecks([-.53,-.14,-3.76],smooth(t,1.09,1.68),'#dab38a')}</>; },
 },
 {cue: '4.recognize',
  zone:'lore-yard', look:'overworld-golden',
  from: [-0.15, 1.47, 2.83],
  to: [-0.12, 1.3, 2.46],
  target:[-0.3, 0.83, 0.3], fov:62, subjects:[torso('guard1')],
  note: "Rowan ran to his chest. The lock held.",
  stage: t=>townBeat('boats','recognize',t),
 },
 {cue: '4.owner',
  zone:'lore-yard', look:'overworld-golden',
  from: [1.79, 2.02, 3.13],
  to: [1.42, 1.79, 2.67],
  target: [-.36, .96, .44], fov:67, subjects:[torso('owner')],
  note: "The owner steps in herself; get her hands and the supplies in the same frame.",
  stage: t=>townBeat('boats','owner',t),
 },
 {cue: '5.01', zone:'river', look:dusk,
  from: add(pt(-.42,-4.63,.72),[2.27,1.61,-3.45]),
  to: add(pt(-.48,-3.1,.68),add([2.27,1.61,-3.45],[-.20,-.085,-.19])),
  target: pt(-.42,-4.63,.72), targetTo:pt(-.48,-3.1,.68), fov:58, subjects:[sitting],
  note: 'The narrator takes the first boat back; his shoulders start a hard rowing stroke.',
  stage: (t,{p})=>((p:number,t:number)=>{const b=path(p,[-.40,-.32,-4.51],[-.53,-.32,-2.69]);return skiff(b,0,t,{viewer:true,row:true})})(p,t),
 },
 {cue: '5.02', zone:'river', look:dusk,
  from: [3.91,4.06,-6.10],
  to: [2.72,3.55,-5.00],
  target:[.06,.55,-3.61],targetTo:[.05,.53,-1.60],fov:63, subjects:[sitting],
  note: 'The narrator launches first; two volunteers turn in after him, closing into a rescue line.',
  stage: (t)=> <>{[1,0,2].map((i,j)=>{const b=traverse([(i-1)*1.56,-.32,-4.60],[(i-1)*1.33,-.32,-.96-j*.54],t,-.32+j*.28,2.04+j*.19).position;
   return skiff(b,(i-1)*.39*(1-smooth(t,.18,1.35)),t+j*.18,{id:i===1?'boat':`rescue${i}`,viewer:i===1,helper:i===1?undefined:i===0?'helper':'friend',row:true});})}</>,
 },
 {cue: '5.03', zone:'river', look:dusk,
  from: [-3.45,2.94,1.56],
  to: [-3.19,2.60,2.08],
  target:[-.28,1.05,5.16], targetTo:[-.39,.80,4.89],fov:62, subjects:[torso('guard1')],
  note: 'Behind the returning rower, two shields come up and the nearer guard takes the hit.',
  stage: (t)=>{const impact=actionBeat(t,1.35,{strike:.13,recover:.32}), w=traverse([-.50,-.32,2.91],[-1.43,-.32,4.02],t,-.08,1.97); const up=smooth(t,.29,.60);
   return <>{skiff(w.position,.15-.51*smooth(t,.91,1.97),t,{viewer:true,row:true})}
    {actor({id:'guard1',p:[-.52,.09,5.09],time:t,style:'friend',yaw:.12,face:'brave',hand:lerp([-.32,.61,5.32],[-.40,1.12,5.63],up),recoil:.75*impact.contact,held:h=><><Shield p={h}/>{t>1.35&&shaftAt(add(h,[.04,.04,.75]),add(h,[.04,.04,.37]),1)}</>})}
    {actor({id:'guard2',p:[.48,.09,5.48],time:t,style:'helper',face:'brave',hand:lerp([.39,.61,5.68],[.41,1.27,5.93],smooth(t,.45,.76)),held:h=><Shield p={h}/>})}
    {t>1.14&&t<=1.35&&shaftAt([.1,1.68,8.10],[-.34,1.14,5.94],smooth(t,1.14,1.35))}
    {t>1.35&&t<1.76&&flecks([-.33,1.16,5.80],smooth(t,1.35,1.76),'#e1c6a1')}
   </>; },
 },
 {cue: '5.04', zone:'river', look:dusk,
  from: add(pt(-1.38,4.03,.55),[-2.65,1.99,-2.45]),
  to: add(pt(-1.38,4.03,.55),[-2.12,1.35,-2.07]),
  target: pt(-1.38,4.03,.55), fov:54, subjects:[sitting],
  note: 'From behind the rower, the farmer drops onto the seat where the narrator was hiding.',
  stage: t=>skiff([-1.43,-.32,4.02],-.36,t,{viewer:true,rescue:true,...boarding(t,1.38),duck:.35*actionBeat(t,1.38,{strike:.14,recover:.22}).contact}),
 },
 {cue: '6.01', zone:'shelter', look:day,
  from: [3.01,2.25,3.17],
  to: [1.91,1.89,2.53],
  target: [1.93,.88,-.45], targetTo:[1.69,.84,-1.15], fov:59, subjects:[farmer],
  note: 'He climbs onto the bed that was empty; in the same frame Sela lowers her shoulders and steps back.',
  stage: (t)=>{const w=traverse([2.31,0,.47],[1.81,0,-.54],t,-.07,.87), mount=actionBeat(t,1.37,{strike:.31,recover:.38});
   const seat=lerp(w.position,[1.82,.22,-1.34],mount.drive);return <>{beds(2)}
    <Villager key="farmer" position={add(seat,[0,jump(mount.drive,.09),0])} rotationY={-2.66*(1-mount.drive)} scale={.72} hat="straw" sit={mount.drive} walk={w.animDistance} gaitWeight={w.gaitWeight} nod={.24*mount.drive}/>
    {actor({id:'sela',p:[.85,0,-.13],walk:traverse([.93,0,-.16],[.54,0,.03],t,1.35,1.90),time:t,style:'lead',face:'smile',look:[1.82,.94,-1.34]})}</>; },
 },
 {cue: '6.02', zone:'river', look:day,
  from: add(pt(.02,4.30,.65),[2.02,2.93,3.5]),
  to: add(pt(.02,4.30,.65),add([2.02,2.93,3.5],[-.20,-.085,-.19])),
  target: pt(.02,4.30,.65), fov:62, subjects:[crew],
  note: 'Over the shoulder, Sela secures a line to the mooring as the boats return to both shores.',
  stage: (t,{p})=>((p:number,t:number)=><>{boats(3,3.09,t)}{boats(3,-4.51,t)}{actor({id:'sela',p:dock,time:t,style:'lead',walk:move([.43,.09,4.91],[.02,.09,4.39],p,.07,.55),face:'smile',crouch:smooth(p,.07,.68)*.73,hand:[.32,.50,4.1]})}<Block position={[.34,.24,4.05]} size={[.04,.03,.68]} color="#b69967"/></>)(p,t),
 },
 {cue: '6.repair',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('guard1'),torso('sela')],
  note: "Rowan took down his sign and built her a ramp.",
  stage: t=>townBeat('boats','repair',t),
 },
 {cue: '6.03', zone:'river', look:day,
  from: [2.16,1.91,2.02],
  to: [1.66,1.96,2.11],
  target:[-.02,1.08,4.90],fov:60,subjects:[narrator,crew],
  note: 'The narrator hands his paddle to Sela; she takes it and signals which bank needs help.',
  stage: (t)=>{const give=actionBeat(t,.83,{windup:.17,strike:.23,recover:.29});const receive=smooth(t,.83,1.44);const h:V=[-.06,.97,4.86];return <>
   {actor({id:'narrator',p:[-.58,.09,5.10],time:t,face:'smile',yaw:2.23,look:[.43,1.27,4.64],hand:lerp([-.42,.72,4.96],h,give.contact),held:k=>t<.83?<Paddle p={k} tilt={-.86}/>:null})}
   {actor({id:'sela',p:[.46,.09,4.60],time:t,style:'lead',face:'smile',yaw:-1.24,look:lerp([-.54,1.24,5.00],[.18,.85,-4.58],receive),hand:t<.83?lerp([.34,.71,4.82],h,smooth(t,.41,.83)):lerp(h,[.25,.94,4.91],receive),other:lerp([.73,.73,4.58],[.48,1.26,3.95],receive),held:k=>t>=.83?<Paddle p={k} tilt={-.86+.56*receive}/>:null})}
   {skiff(tied,Math.PI,t)}</>; },
 },
 {cue: '6.04', zone:'river', look:day,
  from: add(pt(.16,3.48,.49),[-2.58,1.72,-3.84]),
  to: add(add(pt(.16,3.48,.49),delta([.16,-.32,3.49],[.33,-.32,1.07])),add([-2.58,1.72,-3.84],[-.20,-.085,-.19])),
  target: pt(.16,3.48,.49), targetTo:add(pt(.16,3.48,.49),delta([.16,-.32,3.49],[.33,-.32,1.07])), fov:58, subjects:[sitting], stillReason:"camera-reveal",
  note: 'End with the first morning crossing: they row side by side now.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,[.16,-.32,3.49],[.33,-.32,1.07]),Math.PI,t,{viewer:true,sela:true,farmer:true,row:true,pair:true}))(p,t),
 },
 ]
}, {
 '1.04':{opening:{from:[1.30,2.47,1.79],to:[.99,1.90,1.55],target:[-.57,1.05,6.08],targetTo:[-.39,.97,4.49],fov:59,ease:'linear',note:'Retreat down the dock as Sela closes the distance; posts slide past the lens.'}},
 '2.03':{opening:{from:[-3.44,1.55,1.13],to:[-2.35,1.79,1.87],target:[.36,.59,2.42],targetTo:[.39,.87,2.36],fov:62,note:'Truck across the bow to expose Sela turning and pointing out of the skiff.'}},
 '3.04':{cut:1.50,reverse:{from:[2.68,1.85,2.70],to:[1.91,1.54,2.71],target:[.07,.87,.19],targetTo:[.10,.85,.34],fov:60,subjects:[torso('arriving-villager')],note:'From the other side of the beds, the saved villagers step into the light.'}},
 '5.01':{opening:{from:[2.96,2.10,-7.38],to:[2.46,1.49,-5.36],target:[-.42,.65,-4.33],targetTo:[-.51,.65,-2.86],fov:57,ease:'linear',note:'Accelerate out of shelter with the rower; the stern and wake open a gap behind.'}},
 '6.04':{opening:{from:[-2.64,2.13,-.86],to:[-1.92,1.85,-2.53],target:[.16,.53,3.43],targetTo:[.32,.53,1.11],fov:62,ease:'linear',note:'The camera leads the shared crossing, with both banks visible behind the working oars.'}},
 '1.03':{cut:1.14,reverse:{from:[2.19,1.32,1.68],to:[1.77,1.20,1.28],target:[.37,.54,3.42],targetTo:[.40,.55,3.14],fov:61,note:'Look from behind the hider at rim height as he disappears beneath the gunwale.'}},
 '4.owner':{cut:1.10,reverse:{from:[.24,1.52,3.66],to:[.45,1.39,3.23],target:[.46,1.01,.73],targetTo:[.30,1.09,.87],subjects:[torso('guard1')],fov:66,note:'Cut after the lock breaks; Rowan steps in, takes the shield and raises it to leave.'}},
 '4.03':{cut:.94,reverse:{from:[-2.46,1.44,3.29],to:[-2.30,1.10,3.55],target:[-1.39,.43,4.80],targetTo:[-1.41,.31,4.81],fov:61,stillReason:'camera-reveal',note:'Change height to see the arrow and hold the farmer’s crouch under the dock.'}},
 '4.02':{cut:1.53,reverse:{from:[3.10,1.85,-.73],to:[2.75,1.63,-.96],target:[1.12,.92,-.21],targetTo:[1.12,.93,-.21],fov:61,subjects:[crew],stillReason:'held-beat',note:'Reverse onto Sela looking down at the unused blanket before she looks for the missing farmer.'}},
}));
