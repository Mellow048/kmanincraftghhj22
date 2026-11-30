import {Bed, Block, Vox, type StoryShot} from '../../engine';
import {Pillager, Villager} from '../../../Topics/InThisTown';
import {actor, add, bearing, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';

import {accent, compressedImpact} from '../../serverlore-batch/performance';

const dock=[0,.09,4.38] as V, tied=[.62,-.32,3.28] as V, far=[.35,-.32,-4.49] as V;
const dark='overworld-night', dusk='overworld-golden', day='overworld-day';
const crew=torso('sela'), narrator=torso('narrator'), farmer=torso('farmer',[0,.82,0],[.47,.75,.47]);
const boat=prop('boat',[0,.28,0],[.74,.38,.80]), sitting=prop('boat',[0,.85,0],[.62,1.14,.75]);
const path=(p:number,a:V,b:V)=>lerp(a,b,smooth(p,.02,.92));
function Paddle({p,yaw=0,tilt=-.42}:{p:V;yaw?:number;tilt?:number}){return <group position={p} rotation={[0,yaw,tilt]}>
 <Vox kind="log" position={[0,-.11,0]} size={[.054,1.08,.057]} tint="#c38750" />
 <Vox kind="planks" position={[0,-.77,0]} size={[.25,.39,.085]} tint="#bf7e47" />
</group>}
function Shield({p}:{p:V}){return <group position={p}><Vox kind="planks" size={[.56,.79,.095]} tint="#b47c52"/><Block position={[0,.34,.057]} size={[.55,.09,.03]} color="#bfc0bd"/><Block position={[0,-.34,.056]} size={[.55,.09,.03]} color="#bfc0bd"/><Block position={[0,0,.068]} size={[.16,.15,.048]} color="#d0c8a8"/></group>}
function skiff(p:V,yaw:number,t:number,o:{id?:string;crouch?:number;sela?:boolean;viewer?:boolean;farmer?:boolean;helper?:string;row?:boolean;pair?:boolean;fall?:number;duck?:number;arrival?:number}={}){
 const stroke=o.row?Math.sin(t*6.4):0, reach=o.row?Math.cos(t*6.4):0;
 const thrust=o.row?1:0, landing=o.fall??0;
 const roll=.075*stroke+.027*Math.sin(t*2.6)-.11*landing;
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
  {o.viewer&&actor({id:'aboard',p:[-.28,.15,-.28],sit:1-.35*(o.crouch??0),crouch:o.crouch??o.duck??0,
    face:o.crouch?'calm':o.farmer?'wow':'brave',yaw:o.farmer?-.58-(o.arrival??0)*.34:0,time:t,
    look:lerp([-.10,.92,1.52],[.36,1.06,-.35],o.arrival??Number(!!o.farmer)),
    effort:o.row&&(!o.sela||o.pair)?.33+.50*reach:0,recoil:landing,bank:-roll*.83,
    hand:o.row&&(!o.sela||o.pair)?add(rowHand(1),[0,0,-.55]):undefined,held:o.row&&(!o.sela||o.pair)?paddle(1):undefined})}
  {o.sela&&actor({id:'rower',p:[0,.15,.33],sit:1,style:'lead',time:t,face:'brave',
    hand:rowHand(1),other:rowHand(-1),effort:thrust*(.34+.54*reach),recoil:landing,bank:-roll*.7,held:paddle(1)})}
  {o.helper&&actor({id:'helper-row',p:[0,.15,.33],sit:1,style:o.helper,time:t,face:'brave',
    hand:rowHand(1),other:rowHand(-1),effort:thrust*(.34+.54*reach),bank:-roll*.7,held:paddle(1)})}
  {o.farmer&&<Villager position={[o.viewer?.32:0,.20,-.36]} scale={.75} sit hat="straw" rotationY={o.viewer?-.57:0} turn={-.3+.26*Math.sin(t*2.1)} tilt={-roll} lean={landing*.23}/>}
  {o.arrival!==undefined&&!o.farmer&&<Villager position={add(lerp([.39,.59,-1.25],[.32,.20,-.36],o.arrival),[0,jump(o.arrival,.18),0])}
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

export const scene1=storyScene(timing,{
 id:'scene1',title:"The Player Who Kept Stealing Our Boats",shots:[
 {cue:'1.01',zone:'river',look:dark,
  from: [-2.76,1.68,1.03],
  to: [-2.78,1.55,-.61],
  target:[.53,.38,3.15], targetTo:[.45,.38,1.64], fov:62,subjects:[boat],
  note:'Cold open from behind the mooring post: Sela rows the last hull away, leaving the mooring post empty.',
  stage:(t,{p})=><>{skiff(lerp([.56,-.32,3.43],[.44,-.32,1.39],smooth(p,-.24,1.31)),Math.PI,t,{sela:true,row:true})}<Vox kind="log" position={[.95,.16,4.02]} size={[.18,.48,.18]}/></>,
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
  stage: (t,{p})=>((p:number,t:number)=><>{[0,1,2].map(i=>skiff([.78+i*1.31,-.32+.63*(1-compressedImpact(p,.055+i*.09,.30+i*.09,.62+i*.09)),3.57],.10,t,{id:i===0?'boat':`boat${i}`}))}{actor({id:'friend',p:[.59,.09,4.97],style:'friend',time:t,crouch:smooth(p,.08,.41),hand:[.66,.33,4.40]})}</>)(p,t),
 },
 {cue: '1.03', zone:'river', look:dark,
  from: add(pt(.50,3.51,.71),[-2.46,2.31,-2.15]),
  to: add(add(pt(.50,3.51,.71),delta(tied,[.53,-.32,3.15])),[-2.79,1.25,-2.39]),
  target: pt(.50,3.51,.71), targetTo:add(pt(.50,3.51,.71),delta(tied,[.53,-.32,3.15])), fov:58, subjects:[sitting],
  note: 'From behind the mooring posts, the narrator ducks beneath the oak rim.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,tied,[.53,-.32,3.15]),Math.PI,t,{viewer:true,crouch:.30+.64*smooth(p,.10,.64)}))(p,t),
 },
 {cue: '1.04', zone:'river', look:dark,
  from: add(pt(-.29,6.08,.95),[2.23,1.55,-3.72]),
  to: add(pt(-.24,4.83,.97),add([2.23,1.55,-3.72],[-.20,-.085,-.19])),
  target: pt(-.29,6.08,.95), targetTo:pt(-.24,4.83,.97), fov:62, subjects:[crew],
  note: 'From water level, Sela runs between the two torches to the last hull.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(pt(-.61,7.74,.09),pt(-.37,4.49,.09),p,.05,.94);return <>{actor({id:'sela',p:dock,time:t,style:'lead',walk:w,run:true,look:tied})}{skiff(tied,Math.PI,t,{viewer:true,crouch:.94})}</>})(p,t),
 },
 {cue: '2.01', zone:'river', look:dark,
  from: add(pt(.27,3.82,.75),[1.74,2.40,4.49]),
  to: add(pt(.27,3.82,.75),add([1.74,2.40,4.49],[-.20,-.085,-.19])),
  target: pt(.27,3.82,.75), fov:62, subjects:[crew,boat],
  note: 'See Sela put both feet on the edge and grab the boat before she shoves off.',
  stage: (t,{p})=>((p:number,t:number)=><>{skiff(tied,Math.PI,t,{viewer:true,crouch:.94})}{actor({id:'sela',p:embark,time:t,style:'lead',walk:move([-.38,.09,4.99],[.04,.09,4.51],p,.03,.48),crouch:smooth(p,.24,.71)*.69,hand:[.48,.31,4.14],look:[.38,.46,3.22],effort:accent(p,.29,.59,.94),other:lerp([-.03,.78,4.58],[.22,.34,4.19],smooth(p,.17,.55))})}</>)(p,t),
 },
 {cue: '2.02', zone:'river', look:dark,
  from: add(pt(.66,3.36,.59),[2.15,1.74,-2.95]),
  to: add(add(pt(.66,3.36,.59),delta(tied,[.48,-.32,2.46])),[.91,1.34,-2.62]),
  target: pt(.66,3.36,.59), targetTo:add(pt(.66,3.36,.59),delta(tied,[.48,-.32,2.46])), fov:60, subjects:[sitting], stillReason:"camera-reveal",
  note: 'From behind the stern the hull pulls away; a straw-hatted passenger is sitting close enough to surprise the stowaway.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,tied,[.48,-.32,2.46]),Math.PI-.18*(1-smooth(p,.07,.92)),t,{viewer:true,sela:true,row:true,arrival:smooth(p,.08,.60),fall:accent(p,.49,.61,.82),duck:.92*(1-smooth(p,.31,.69))}))(p,t),
 },
 {cue: '2.03', zone:'river', look:dark,
  from: add(pt(.49,2.56,.55),[-2.80,1.41,-3.40]),
  to: add(pt(.49,2.56,.55),add([-2.80,1.41,-3.40],[-.20,-.085,-.19])),
  target: pt(.49,2.56,.55), fov:57, subjects:[sitting],
  note: 'In the boat, Sela twists in her seat and points back to the road.',
  stage: (t,{p})=>((p:number,t:number)=>{const b=path(p,[.48,-.32,2.71],[.43,-.32,2.40]);return <>{skiff(b,Math.PI,t,{viewer:true,farmer:true})}{<group position={b} userData={{movingPlatform:true}}>{actor({id:'sela',p:[0,.16,-.56],sit:1,style:'lead',time:t,yaw:2.44,hand:lerp([.32,.64,-.13],[.33,1.22,1.01],smooth(p,.15,.77)),look:[0,1,10]})}</group>}</>})(p,t),
 },
 {cue: '2.04', zone:'river', look:dark,
  from: add(pt(0,9.26,1.02),[1.68,1.24,-4.44]),
  to: add(pt(.08,8.25,.98),add([1.68,1.24,-4.44],[-.20,-.085,-.19])),
  target: pt(0,9.26,1.02), targetTo:pt(.08,8.25,.98), fov:60, subjects:[torso('raid1')],
  note: 'Reverse up the cobble lane: three armed pillagers advance into the torchlight.',
  stage: (t,{p})=>((p:number,_t:number)=>raiders([0,.012,7.95],p))(p,t),
 },
 {cue: '3.01', zone:'river', look:dark,
  from: add(pt(.44,2.45,.56),[-1.55,2.24,3.58]),
  to: add(pt(.28,1.49,.59),add([-1.55,2.24,3.58],[-.20,-.085,-.19])),
  target: pt(.44,2.45,.56), targetTo:pt(.28,1.49,.59), fov:66, subjects:[sitting],
  note: 'The crew pulls hard away from the dock; on the far edge of frame an arrow buries itself in wood.',
  stage: (t,{p})=>((p:number,t:number)=>{const b=path(p,[.44,-.32,2.67],[.24,-.32,.94]);return <>{skiff(b,Math.PI-.10+accent(p,.18,.55,.86)*.27,t,{viewer:true,sela:true,farmer:true,row:true,duck:accent(p,.31,.53,.81)*.76})}{arrow(p,pt(0,8.7,1.64),pt(.65,4.59,.11))}{p>.61&&flecks(pt(.65,4.59,.11),(p-.61)/.39,'#c79964')}</>})(p,t),
 },
 {cue: '3.02', zone:'river', look:dark,
  from: add(pt(.28,1.19,.44),[2.10,2.02,4.29]),
  to: add(add(pt(.28,1.19,.44),delta([.28,-.32,1.21],[.32,-.32,-1.87])),add([2.10,2.02,4.29],[-.20,-.085,-.19])),
  target: pt(.28,1.19,.44), targetTo:add(pt(.28,1.19,.44),delta([.28,-.32,1.21],[.32,-.32,-1.87])), fov:62, subjects:[sitting], stillReason:"camera-reveal",
  note: 'Travel alongside the oars; the far shore enters the shot as the current slides behind them.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,[.28,-.32,1.21],[.32,-.32,-1.87]),Math.PI,t,{viewer:true,sela:true,farmer:true,row:true}))(p,t),
 },
 {cue: '3.03', zone:'river', look:dusk,
  from: add(pt(.11,-2.71,.40),[3.32,2.61,4.18]),
  to: add(pt(.12,-3.73,.40),add([3.32,2.61,4.18],[-.20,-.085,-.19])),
  target: pt(.11,-2.71,.40), targetTo:pt(.12,-3.73,.40), fov:62, subjects:[boat],
  note: 'High over the bend, occupied boat in front and three missing hulls moored across the river.',
  stage: (t,{p})=>((p:number,t:number)=><>{boats(3,-4.59,t)}{skiff(path(p,[.01,-.32,-2.21],[.07,-.32,-3.81]),Math.PI,t,{viewer:true,sela:true,farmer:true,row:true})}</>)(p,t),
 },
 {cue: '3.04', zone:'shelter', look:dusk,
  from: add(pt(-.70,1.49,.96),[2.82,1.39,4.02]),
  to: add(pt(-.56,-.09,.88),add([2.82,1.39,4.02],[-.20,-.085,-.19])),
  target: pt(-.70,1.49,.96), targetTo:pt(-.56,-.09,.88), fov:62, subjects:[narrator],
  note: 'Follow from behind as he walks in from the sand and find the displaced villagers beside three beds.',
  stage: (t,{p})=>((p:number,t:number)=><>{beds(2)}{actor({id:'narrator',p:[-.38,0,.59],walk:move([-.77,0,1.67],[-.64,0,-.04],p),time:t,face:'wow',look:[-.16,1.11,-1.67]})}</>)(p,t),
 },
 {cue: '4.01', zone:'shelter', look:dusk,
  from: add(pt(-.08,-.59,.9),[-2.93,1.84,4.21]),
  to: add(pt(.67,-.59,.85),add([-2.93,1.84,4.21],[-.20,-.085,-.19])),
  target: pt(-.08,-.59,.9), targetTo:pt(.67,-.59,.85), fov:63, subjects:[crew],
  note: 'From behind Sela’s shoulder, track as she points bed to bed and stops at the empty blanket.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([-1.54,0,.20],[.95,0,.01],p,.07,.91);return <>{beds(2)}{actor({id:'sela',p:[0,0,.1],walk:w,time:t,style:'lead',look:[w.position[0],.71,-1.3],hand:add(w.position,[.19,.96,-.39]),face:'brave'})}</>})(p,t),
 },
 {cue: '4.02', zone:'shelter', look:dusk,
  from: add(pt(1.72,-1.13,.74),[1.42,2.57,2.53]),
  to: add(pt(1.72,-1.13,.74),add([1.42,2.57,2.53],[-.20,-.085,-.19])),
  target: pt(1.72,-1.13,.74), fov:57, subjects:[prop('empty',[0,0,0],[.87,.15,1.39])], stillReason:"camera-reveal",
  note: 'Cut down onto the unoccupied bed as Sela reaches for its blanket.',
  stage: (t,{p})=>((p:number,t:number)=><>{beds(2)}{actor({id:'sela',p:[1.12,0,-.21],style:'lead',yaw:2.81,time:t,face:'fear',crouch:smooth(p,.11,.69)*.6,look:[1.82,.60,-1.70],hand:[1.58,.62,-1.02]})}<group key="empty" position={[1.82,.49,-1.50]}/></>)(p,t),
 },
 {cue: '4.03', zone:'river', look:dark,
  from: add(pt(-1.02,4.89,-.09),[-1.93,1.06,-2.19]),
  to: add(pt(-1.13,4.92,.14),add([-1.93,1.06,-2.19],[-.20,-.085,-.19])),
  target: pt(-1.02,4.89,-.09), targetTo:pt(-1.13,4.92,.14), fov:53, subjects:[farmer],
  note: 'Low from the river: the straw hat pokes between the pier post and the waterline.',
  stage: (t,{p})=>((p:number,_t:number)=><Villager key="farmer" position={[-1.46+.27*smooth(p),-.29,4.79+.26*smooth(p)]} scale={.71} rotationY={-2.05} hat="straw" nod={-.24} lookAt={[-1.9,.28,3.23]} />)(p,t),
 },
 {cue: '4.04', zone:'river', look:dusk,
  from: add(pt(.35,-4.12,.61),[-2.03,1.79,-4.18]),
  to: add(pt(.35,-4.12,.61),add([-2.03,1.79,-4.18],[-.20,-.085,-.19])),
  target: pt(.35,-4.12,.61), fov:58, subjects:[sitting],
  note: 'From behind the stern, the oar strikes the shallow rocks and the broken end spins away from Sela.',
  stage: (t,{p})=>((p:number,t:number)=>{const a=smooth(p,.34,.68), b=path(p,far,[.38,-.32,-3.84]);return <>{skiff(b,.15+.46*a,t,{sela:true,row:p<.48})}{p>.43&&<Paddle p={lerp([-.31,.24,-3.91],[-1.12,-.13,-3.44],a)} tilt={-.79-a*.85}/>} {p>.43&&flecks([-.53,-.12,-3.76],a,'#be8a61')}</>})(p,t),
 },
 {cue: '5.01', zone:'river', look:dusk,
  from: add(pt(-.42,-4.63,.72),[2.27,1.61,-3.45]),
  to: add(pt(-.48,-3.1,.68),add([2.27,1.61,-3.45],[-.20,-.085,-.19])),
  target: pt(-.42,-4.63,.72), targetTo:pt(-.48,-3.1,.68), fov:58, subjects:[sitting],
  note: 'The narrator takes the first boat back; his shoulders start a hard rowing stroke.',
  stage: (t,{p})=>((p:number,t:number)=>{const b=path(p,[-.40,-.32,-4.51],[-.53,-.32,-2.69]);return skiff(b,0,t,{viewer:true,row:true})})(p,t),
 },
 {cue: '5.02', zone:'river', look:dusk,
  from: add(pt(0,-3.89,.60),[3.53,2.53,-4.23]),
  to: add(pt(0,-1.8,.65),add([3.53,2.53,-4.23],[-.20,-.085,-.19])),
  target: pt(0,-3.89,.60), targetTo:pt(0,-1.8,.65), fov:63, subjects:[sitting],
  note: 'The next two boats shove off together behind him.',
  stage: (t,{p})=>((p:number,t:number)=><>{[0,1,2].map(i=>skiff(path(p,[(i-1)*1.66,-.32,-4.44],[(i-1)*1.57,-.32,-1.28+i*.42]),0,t,{id:i===1?'boat':`rescue${i}`,helper:['helper','viewer','friend'][i],row:true}))}</>)(p,t),
 },
 {cue: '5.03', zone:'river', look:dusk,
  from: add(pt(-.28,4.15,.93),[-2.5,2.63,-3.68]),
  to: add(pt(-.28,4.15,.93),add([-2.5,2.63,-3.68],[-.20,-.085,-.19])),
  target: pt(-.28,4.15,.93), fov:63, subjects:[torso('guard1')],
  note: 'From behind the returning boat, two players on the landing lift their shields while the rescue boat swings below the pier.',
  stage: (t,{p})=>((p:number,t:number)=><>{skiff(path(p,[-.5,-.32,2.91],[-1.39,-.32,4.36]),.12,t,{viewer:true,row:true})}{actor({id:'guard1',p:[-.52,.09,5.09],time:t,style:'friend',face:'brave',hand:lerp([-.77,.58,5.25],[-.76,1.21,5.61],smooth(p,.11,.49)),effort:.30*accent(p,.20,.48,.79),held:h=><Shield p={h}/>})}{actor({id:'guard2',p:[.48,.09,5.48],time:t,style:'helper',face:'brave',hand:lerp([.39,.61,5.68],[.41,1.27,5.93],smooth(p,.24,.51)),effort:.30*accent(p,.29,.54,.87),held:h=><Shield p={h}/>})}{arrow(p,pt(.6,8.1,1.97),pt(.36,6.01,1.25))}</>)(p,t),
 },
 {cue: '5.04', zone:'river', look:dusk,
  from: add(pt(-1.38,4.03,.55),[-2.65,1.99,-2.45]),
  to: add(pt(-1.38,4.03,.55),[-2.12,1.35,-2.07]),
  target: pt(-1.38,4.03,.55), fov:54, subjects:[sitting],
  note: 'From behind the rower, the farmer drops onto the seat where the narrator was hiding.',
  stage: (t,{p})=>skiff([-1.43,-.32,4.02],.22,t,{viewer:true,arrival:smooth(p,.14,.69),fall:accent(p,.51,.69,.94),duck:.35*accent(p,.45,.70,.95)}),
 },
 {cue: '6.01', zone:'shelter', look:day,
  from: add(pt(2.65,.59,.81),[1.18,1.42,4.01]),
  to: add(pt(1.61,-.68,.78),add([1.18,1.42,4.01],[-.20,-.085,-.19])),
  target: pt(2.65,.59,.81), targetTo:pt(1.61,-.68,.78), fov:59, subjects:[farmer],
  note: 'Sunrise: follow from behind as the last farmer walks toward the bed that was empty.',
  stage: (t,{p})=>((p:number,t:number)=><>{beds(2)}<Villager key="farmer" position={path(p,[2.78,0,.86],[1.63,0,-.56])} rotationY={-2.46} scale={.72} hat="straw" walk={1.76*smooth(p,.03,.92)}/>{actor({id:'sela',p:[-.79,0,-.05],time:t,style:'lead',face:'smile',look:[1.52,1.23,-.21]})}</>)(p,t),
 },
 {cue: '6.02', zone:'river', look:day,
  from: add(pt(.02,4.30,.65),[2.02,2.93,3.5]),
  to: add(pt(.02,4.30,.65),add([2.02,2.93,3.5],[-.20,-.085,-.19])),
  target: pt(.02,4.30,.65), fov:62, subjects:[crew],
  note: 'Over the shoulder, Sela secures a line to the mooring as the boats return to both shores.',
  stage: (t,{p})=>((p:number,t:number)=><>{boats(3,3.09,t)}{boats(3,-4.51,t)}{actor({id:'sela',p:dock,time:t,style:'lead',walk:move([.43,.09,4.91],[.02,.09,4.39],p,.07,.55),face:'smile',crouch:smooth(p,.07,.68)*.73,hand:[.32,.50,4.1]})}<Block position={[.34,.24,4.05]} size={[.04,.03,.68]} color="#b69967"/></>)(p,t),
 },
 {cue: '6.03', zone:'river', look:day,
  from: add(pt(.24,5.08,1.19),[1.92,.81,-3.32]),
  to: add(pt(.24,5.08,1.19),add([1.92,.81,-3.32],[-.20,-.085,-.19])),
  target: pt(.24,5.08,1.19), fov:58, subjects:[narrator,crew],
  note: 'Meet both faces at the dock: the narrator offers Sela a paddle instead of accusing her.',
  stage:(t,{p})=>{const give=smooth(p,.14,.60),take=smooth(p,.60,.92);const h:V=[-.06,.96,4.84];
    return <>{actor({id:'narrator',p:[-.58,.09,5.10],time:t,face:'smile',yaw:2.23,look:[.43,1.27,4.64],
      effort:.23*accent(p,.14,.57,.92),hand:lerp([-.42,.69,4.97],h,give*(1-take))})}
    {actor({id:'sela',p:[.52,.09,4.56],time:t,style:'lead',face:'smile',yaw:-2.86,crouch:.26*(1-p),
      look:[-.54,1.24,5.00],other:p<.60?lerp([.31,.71,4.73],h,smooth(p,.32,.60)):lerp(h,[.25,.88,4.96],take)})}
    <Paddle p={p<.60?lerp([-.42,.69,4.97],h,give):lerp(h,[.25,.88,4.96],take)} tilt={-.91+.62*take}/>{skiff(tied,Math.PI,t)}</>;
  },
 },
 {cue: '6.04', zone:'river', look:day,
  from: add(pt(.16,3.48,.49),[-2.58,1.72,-3.84]),
  to: add(add(pt(.16,3.48,.49),delta([.16,-.32,3.49],[.33,-.32,1.07])),add([-2.58,1.72,-3.84],[-.20,-.085,-.19])),
  target: pt(.16,3.48,.49), targetTo:add(pt(.16,3.48,.49),delta([.16,-.32,3.49],[.33,-.32,1.07])), fov:58, subjects:[sitting], stillReason:"camera-reveal",
  note: 'End with the first morning crossing: they row side by side now.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,[.16,-.32,3.49],[.33,-.32,1.07]),Math.PI,t,{viewer:true,sela:true,farmer:true,row:true,pair:true}))(p,t),
 },
 ]
});
