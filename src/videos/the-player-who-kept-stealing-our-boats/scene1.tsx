import {Bed, Block, Vox, type StoryShot} from '../../engine';
import {Pillager, Villager} from '../../../Topics/InThisTown';
import {actor, add, bearing, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';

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
function skiff(p:V,yaw:number,t:number,o:{id?:string;crouch?:boolean;sela?:boolean;viewer?:boolean;farmer?:boolean;helper?:string;row?:boolean}={}){
 const stroke=o.row?Math.sin(t*9.5):0;
 return <group key={o.id??'boat'} position={p} userData={{movingPlatform:true}} rotation={[.027*stroke,yaw,.048*stroke]}>
  <Vox kind="planks" position={[0,.04,0]} size={[.98,.18,1.62]} tint="#bc814e" />
  {[-1,1].map(s=><group key={s}>
   <Vox kind="planks" position={[s*.49,.23,0]} size={[.14,.35,1.69]} tint="#c58a55" />
   <Vox kind="planks" position={[0,.24,s*.79]} size={[.95,.35,.15]} tint="#a66d40" />
   <Vox kind="planks" position={[0,.21,s*.32]} size={[.91,.09,.18]} tint="#865334" />
   <Block position={[s*.568,.18,0]} size={[.022,.083,1.49]} color="#865537" />
  </group>)}
  {o.viewer&&actor({id:'aboard',p:[-.28,.15,-.28],sit:o.crouch?.65:1,crouch:o.crouch?.94:0,face:o.crouch?'calm':o.farmer?'wow':'brave',yaw:o.farmer?-.58:0,time:t,look:[.27,1.21,-.26],hand:o.row&&!o.sela?[.61,.94+.15*stroke,-.34]:undefined,held:o.row&&!o.sela?h=><Paddle p={h} tilt={-.74+.38*stroke}/>:undefined})}
  {o.sela&&actor({id:'rower',p:[0,.15,.33],sit:1,style:'lead',time:t,face:'brave',hand:[.62,.89+.15*stroke,.32],held:h=><Paddle p={h} tilt={-.65+.40*stroke}/>})}
  {o.helper&&actor({id:'helper-row',p:[0,.15,.33],sit:1,style:o.helper,time:t,face:'brave',hand:[.56,.94+.16*stroke,.28],held:h=><Paddle p={h} tilt={-.67+.44*stroke}/>})}
  {o.farmer&&<Villager position={[o.viewer?.32:0,.20,-.36]} scale={.75} sit hat="straw" rotationY={o.viewer?-.57:0} lookAt={[0,1.32,.73]}/>}
  {o.row&&[-1,1].map(s=><Block key={`wake${s}`} position={[s*(.61+.12*stroke),.002,-.74]} size={[.24,.025,.74+.18*stroke]} color="#9bdce5" opacity={.53} />)}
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
 {cue: '1.01', zone:'river', look:dusk,
  from: add(pt(-.24,7.13,.88),[-.73,1.79,-4.02]),
  to: add(pt(.02,4.83,.82),add([-.73,1.79,-4.02],[-.20,-.085,-.19])),
  target: pt(-.24,7.13,.88), targetTo:pt(.02,4.83,.82), fov:62, subjects:[narrator],
  note: 'Follow the narrator down the pier to the empty mooring.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(pt(-.25,7.87,.09),pt(-.48,4.58,.09),p,0,.76);return <>{actor({id:'narrator',p:dock,time:t,walk:w,face:'wow',look:[.4,.02,3.08]})}<Vox kind="log" position={[.95,.16,4.02]} size={[.18,.48,.18]}/></>})(p,t),
 },
 {cue: '1.02', zone:'river', look:day,
  from: add(pt(.40,3.66,.24),[-.59,2.95,4.12]),
  to: add(pt(.40,3.66,.24),add([-.59,2.95,4.12],[-.20,-.085,-.19])),
  target: pt(.40,3.66,.24), fov:57, subjects:[boat],
  note: 'Over the pier: three fresh oak hulls splash down, then the next cut shows the last one.',
  stage: (t,{p})=>((p:number,t:number)=><>{[0,1,2].map(i=>skiff([.78+i*1.31,-.32+.53*(1-smooth(p,0,.42-.05*i)),3.57],.10,t,{id:i===0?'boat':`boat${i}`}))}{actor({id:'friend',p:[.59,.09,4.97],style:'friend',time:t,crouch:smooth(p,.08,.41),hand:[.66,.33,4.40]})}</>)(p,t),
 },
 {cue: '1.03', zone:'river', look:dark,
  from: add(pt(.50,3.51,.71),[-2.73,1.84,-2.33]),
  to: add(add(pt(.50,3.51,.71),delta(tied,[.53,-.32,3.15])),add([-2.73,1.84,-2.33],[-.20,-.085,-.19])),
  target: pt(.50,3.51,.71), targetTo:add(pt(.50,3.51,.71),delta(tied,[.53,-.32,3.15])), fov:58, subjects:[sitting],
  note: 'From behind the mooring posts, the narrator ducks beneath the oak rim.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,tied,[.53,-.32,3.15]),Math.PI,t,{viewer:true,crouch:true}))(p,t),
 },
 {cue: '1.04', zone:'river', look:dark,
  from: add(pt(-.29,6.08,.95),[2.23,1.55,-3.72]),
  to: add(pt(-.24,4.83,.97),add([2.23,1.55,-3.72],[-.20,-.085,-.19])),
  target: pt(-.29,6.08,.95), targetTo:pt(-.24,4.83,.97), fov:62, subjects:[crew],
  note: 'From water level, Sela runs between the two torches to the last hull.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(pt(-.61,7.74,.09),pt(-.37,4.49,.09),p,.05,.94);return <>{actor({id:'sela',p:dock,time:t,style:'lead',walk:w,run:true,look:tied})}{skiff(tied,Math.PI,t,{viewer:true,crouch:true})}</>})(p,t),
 },
 {cue: '2.01', zone:'river', look:dark,
  from: add(pt(.27,3.82,.75),[1.74,2.40,4.49]),
  to: add(pt(.27,3.82,.75),add([1.74,2.40,4.49],[-.20,-.085,-.19])),
  target: pt(.27,3.82,.75), fov:62, subjects:[crew,boat],
  note: 'See Sela put both feet on the edge and grab the boat before she shoves off.',
  stage: (t,{p})=>((p:number,t:number)=><>{skiff(tied,Math.PI,t,{viewer:true,crouch:true})}{actor({id:'sela',p:embark,time:t,style:'lead',walk:move([-.38,.09,4.99],[.04,.09,4.51],p,.03,.48),crouch:smooth(p,.24,.71)*.69,hand:[.48,.31,4.14],look:[.38,.46,3.22]})}</>)(p,t),
 },
 {cue: '2.02', zone:'river', look:dark,
  from: add(pt(.66,3.36,.59),[1.68,1.82,-3.60]),
  to: add(add(pt(.66,3.36,.59),delta(tied,[.48,-.32,2.46])),add([1.68,1.82,-3.60],[-.20,-.085,-.19])),
  target: pt(.66,3.36,.59), targetTo:add(pt(.66,3.36,.59),delta(tied,[.48,-.32,2.46])), fov:60, subjects:[sitting], stillReason:"camera-reveal",
  note: 'From behind the stern the hull pulls away; a straw-hatted passenger is sitting close enough to surprise the stowaway.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,tied,[.48,-.32,2.46]),Math.PI,t,{viewer:true,sela:true,farmer:true,row:true}))(p,t),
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
  stage: (t,{p})=>((p:number,t:number)=>{const b=path(p,[.44,-.32,2.67],[.24,-.32,.94]);return <>{skiff(b,Math.PI,t,{viewer:true,sela:true,farmer:true,row:true})}{arrow(p,pt(0,8.7,1.64),pt(.65,4.59,.11))}{p>.61&&flecks(pt(.65,4.59,.11),(p-.61)/.39,'#c79964')}</>})(p,t),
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
  stage: (t,{p})=>((p:number,t:number)=><>{skiff(path(p,[-.5,-.32,2.91],[-1.39,-.32,4.36]),.12,t,{viewer:true,row:true})}{actor({id:'guard1',p:[-.52,.09,5.09],time:t,style:'friend',face:'brave',other:[-.78,1.22,5.56],held:()=> <Shield p={[-.76,1.21,5.61]}/>})}{actor({id:'guard2',p:[.48,.09,5.48],time:t,style:'helper',face:'brave',hand:[.41,1.27,5.93],held:h=><Shield p={h}/>})}{arrow(p,pt(.6,8.1,1.97),pt(.36,6.01,1.25))}</>)(p,t),
 },
 {cue: '5.04', zone:'river', look:dusk,
  from: add(pt(-1.38,4.03,.55),[-2.75,1.82,-2.52]),
  to: add(pt(-1.38,4.03,.55),add([-2.75,1.82,-2.52],[-.20,-.085,-.19])),
  target: pt(-1.38,4.03,.55), fov:54, subjects:[sitting],
  note: 'From behind the rower, the farmer drops onto the seat where the narrator was hiding.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.25,.71);return <>{skiff([-1.43,-.32-.11*jump(q,1),4.02],.22,t,{viewer:true,farmer:q>.94})}{q<=.94&&<Villager position={lerp([-1.37,-.10,4.81],[-1.21,-.12,3.71],q)} scale={.75} rotationY={2.74} sit={q>.63} hat="straw"/>}{q>.8&&flecks([-1.64,-.37,3.74],smooth(p,.79,1),'#b4e5dd')}</>})(p,t),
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
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.58,.09,5.10],time:t,face:'smile',yaw:2.23,look:[.43,1.27,4.64],hand:[-.11,.94,4.70]})}{actor({id:'sela',p:[.52,.09,4.56],time:t,style:'lead',face:'smile',yaw:-2.86,crouch:.26*(1-p),look:[-.54,1.24,5.00]})}{skiff(tied,Math.PI,t)}</>)(p,t),
 },
 {cue: '6.04', zone:'river', look:day,
  from: add(pt(.16,3.48,.49),[-2.58,1.72,-3.84]),
  to: add(add(pt(.16,3.48,.49),delta([.16,-.32,3.49],[.33,-.32,1.07])),add([-2.58,1.72,-3.84],[-.20,-.085,-.19])),
  target: pt(.16,3.48,.49), targetTo:add(pt(.16,3.48,.49),delta([.16,-.32,3.49],[.33,-.32,1.07])), fov:58, subjects:[sitting], stillReason:"camera-reveal",
  note: 'End with the first morning crossing: they row side by side now.',
  stage: (t,{p})=>((p:number,t:number)=>skiff(path(p,[.16,-.32,3.49],[.33,-.32,1.07]),Math.PI,t,{viewer:true,sela:true,farmer:true,row:true}))(p,t),
 },
 ]
});
