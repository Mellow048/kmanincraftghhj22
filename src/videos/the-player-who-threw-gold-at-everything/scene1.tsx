import {roomBeat,townBeat} from '../../serverlore-batch/lore';
import {actionBeat, getPose, plantForGrip, type Pose, Block, Glow, Torch, Vox, traverse, type StoryShot} from '../../engine';
import {GoldIngot, GoldBootPair, Piglin} from '../in-this-town-nobody-wears-gold/kit';
import {directedCoverage, actor, add, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';
import {accent} from '../../serverlore-batch/performance';
const nether='overworld-night',gate='lantern-night',cavern='nether-cavern';
const nia=torso('nia'),hero=torso('narrator'),kit=torso('kit'),pig=torso('pig',[0,1.03,0],[.47,.74,.42]),gold=prop('gold',[0,.07,0],[.40,.12,.23]);
const mN=[-.65,0,-.58] as V,mK=[-.99,0,4.99] as V,mR=[.55,0,-1.52] as V;
function goldAt(p:V,s=1,id='gold'){return <group key={id} position={p}><GoldIngot scale={s}/></group>}
function arc(a:V,b:V,p:number,h=.39){return add(lerp(a,b,p),[0,jump(p,h),0]);}
function sword(p:V){return <group position={p} rotation={[.18,.18,1.03]}><Vox kind="log" position={[0,-.04,0]} size={[.075,.37,.075]}/><Block position={[0,.13,0]} size={[.26,.075,.077]} color="#686875"/><Block position={[0,.42,0]} size={[.11,.58,.065]} color="#9c999e"/><Block position={[.02,.72,0]} size={[.078,.081,.065]} color="#d4c9c5"/></group>}
function runPig(a:V,b:V,p:number,o:{id?:string;inspect?:boolean;scale?:number;seed?:number}={}){const w=move(a,b,p,.02,o.inspect?.46:.97),k=o.inspect?smooth(p,.37,.68):0;
 return <Piglin key={o.id??'pig'} position={w.position} rotationY={w.rotationY} walk={w.animDistance} scale={o.scale??.97} holdGold={k>.83} calm={k} raise={1-k*.87} headPitch={k*.42} seed={o.seed??0}/>}
function remain(p:V,t:number,options:{face?:'fear'|'brave'|'wow';id?:string;hand?:V}={}){return actor({id:options.id??'kit',p,time:t,style:'new',face:options.face??'fear',yaw:2.72,look:[0,1.26,.37],crouch:.51,hand:options.hand??add(p,[.32,.76,-.23]),held:h=>sword(h)})}
function drop(p:number,a:V,b:V){return goldAt(arc(a,b,smooth(p,.16,.64),.29));}
import {storyScene,type Timing} from '../../engine';
import clock from './timing.json';
export const timing=clock as Timing;
const delta=(a:V,b:V):V=>[b[0]-a[0],0,b[2]-a[2]];

const goldOpening=(t:number)=>{
 const p=t/timing.cues[0].end, release=.62, land=1.46;
 const throwBeat=actionBeat(t,release,{windup:.29,strike:.12,recover:.28});
 const a:V=[-.29,.92,-.22], b:V=[.38,.065,.63];
 const set=lerp([-.49,1.09,-.44],[-.51,1.32,-.79],smooth(t,.14,.50));
 const hand=t<release?lerp(set,a,throwBeat.drive):lerp(a,[-.04,.91,.02],throwBeat.settle);
 const wind=throwBeat.contact-.25*throwBeat.anticipation;
 // Ballistic clock: linear travel while airborne; the small rebound is separate.
 const airborne=Math.min(1,Math.max(0,(t-release)/(land-release)));
 const rebound=.070*accent(t,land,land+.08,land+.19);
 return <>{actor({id:'nia',p:mN,time:t,style:'lead',yaw:.24+.35*wind,face:'brave',hand,
     effort:.7*wind,bank:-.15*wind,look:[.03,.86,1.12],held:h=>t<release?goldAt(h,.83):null})}
   {t>=release&&goldAt(add(arc(a,b,airborne,.31),[0,rebound,0]),.83)}
   {runPig([.45,0,2.68],[.38,0,.85],p,{inspect:true})}{runPig([-.44,0,3.92],[-.71,0,1.36],p,{id:'pig2',seed:2})}</>;
};
const scoopMark:V=[.14,.07,-.36], scoopYaw=-1.35;
const lowPose:Pose={...getPose('crouch',0),bodyPitch:1.24,legR:[-2.55,0,.07],legL:[-2.42,0,-.085],kneeR:[2.40,0,0],kneeL:[2.10,0,0]};
const scoopRoot=plantForGrip(lowPose,scoopYaw,1,scoopMark,0,[-.9,0,.26]);
const grabbedGold=(h:V)=>goldAt(add(h,[0,-.069,0]),.83,'gold');
function stealBait(t:number){
 const grasp=1.57, rise=smooth(t,grasp+.04,grasp+.34), weight=smooth(t,1.28,grasp)*(1-rise);
 const arrive=traverse([.99,0,-2.42],scoopRoot,t,.69,1.30), flee=traverse(scoopRoot,[.49,0,-2.21],t,1.99,2.61);
 const w=t<1.97?arrive:flee, turn=smooth(t,1.79,2.11);
 const h=lerp(lerp([.66,.89,-.62],scoopMark,smooth(t,1.31,grasp)),add(w.position,[-.31,.94,-.25]),rise);
 const niaRun=traverse([-.65,0,-.58],[-.70,0,-2.53],t,.40,1.22);
 return <>{t<1.30&&actor({id:'nia',p:niaRun.position,walk:niaRun,time:t,style:'lead',run:true,face:'wow',look:[.87,1.42,-1.35],
   hand:lerp([-.26,1.17,-.73],add(niaRun.position,[.22,1.14,-.33]),smooth(t,.35,.56))})}
  {actor({id:'narrator',p:w.position,walk:w,time:t,run:true,yaw:t<1.24?w.rotationY:scoopYaw*smooth(t,1.24,1.52)+(-2.86-scoopYaw)*turn,face:t>grasp+.16?'fear':'brave',
   contactPose:{pose:lowPose,weight},look:lerp(scoopMark,[.36,1.47,.90],smooth(t,grasp+.03,grasp+.33)),
   hand:t>1.17?h:undefined,held:g=>t>=grasp?grabbedGold(g):null})}
  {t<grasp&&grabbedGold(scoopMark)}
  {runPig([.35,0,2.66],[.48,0,.43],smooth(t,.8,2.39),{id:'pig2'})}
 </>;
}
const bootsMark:V=[-.55,.064,3.55];
const baitAt:V=[.21,.055,2.67];
const drawBait=(t:number,id:string,from:V,to:V,release:number,land:number)=>{
 const q=Math.min(1,Math.max(0,(t-release)/(land-release))), bounce=.06*accent(t,land,land+.075,land+.17);
 return goldAt(add(arc(from,to,q,.24),[0,bounce,0]),.9,id);
};
export const scene1=storyScene(timing,directedCoverage(timing,'1.02',{
 id:'scene1',title:"The Player Who Threw Gold at Everything",shots:[
 {cue: '1.01', zone:'bridge', look:nether,
  from: add(pt(-.28,-.06,.95),[1.40,1.33,-3.92]),
  to: add(pt(-.28,-.06,.95),add([1.40,1.33,-3.92],[-.20,-.085,-.19])),
  target: pt(-.28,-.06,.95), fov:62, subjects:[nia],
  note: 'Nia snaps her arm out toward the two charging piglins. The bright ingot breaks the dark and hits the bridge.',
  stage: (t)=>goldOpening(t),
 },
 {cue: '1.01', zone:'bridge', look:nether,
  cut: 0.97,
  from: add(pt(.20,.57,.40),[1.42,.91,-2.84]),
  to: add(pt(.36,.71,.38),[1.09,.79,-2.68]),
  target: pt(.20,.57,.40), targetTo:pt(.36,.71,.38), fov:55, subjects:[pig],
  note: 'Cut to the ingot already in flight; the nearest piglin stops at its landing spot.',
  stage: (t)=>goldOpening(t+.97),
 },
 {cue: '1.ritual',
  zone:'lore-yard', look:'overworld-golden',
  from: [.89, 1.64, 3.76],
  to: [.66, 1.55, 3.63],
  target:[.36,.83,.72], targetTo:[-.22,.92,1.46], fov:67, subjects:[torso('nia')],
  note: "Every trip, she left gold before she even saw a piglin.",
  stage: t=>townBeat('gold','ritual',t),
 },
 {cue:'1.02',
  zone:'bridge',look:cavern,
  from:[.13,1.82,-5.03],
  to:[.04,1.73,-4.67],
  target:[.74,1.05,-1.62],targetTo:[.87,.97,-1.06],fov:64,subjects:[hero],
  note:'Nia shouts and bolts for cover. Alex runs back into the danger instead, toward the bar.',
  stage:t=>stealBait(t),
 },
 {cue:'1.02',
  cut: 1.25,
  zone:'bridge',look:cavern,
  from:[-2.49,1.22,.57],
  to:[-2.31,1.18,.51],
  target:[.43,.54,-.62],fov:61,subjects:[torso('narrator',[0,.51,0],[.49,.38,.40])],
  note:'Down at floor level: see fingers land on the bar before it moves.',
  stage:t=>stealBait(t+1.25),
 },
 {cue:'1.02',
  cut: 1.84,
  zone:'bridge',look:cavern,
  from:[-1.46,1.68,-3.54],
  to:[-1.32,1.59,-4.13],
  target:[.61,1.00,-.93],targetTo:[.49,1.05,-2.06],fov:63,subjects:[hero],
  note:'Alex sees the sword behind him and flees with the bar still in his grip.',
  stage:t=>stealBait(t+1.84),
 },
 {cue: '1.03', zone:'bridge', look:cavern,
  from: add(pt(.40,1.11,.90),[1.03,1.22,-3.33]),
  to: add(pt(.42,.96,.90),add([1.03,1.22,-3.33],[-.20,-.085,-.19])),
  target: pt(.40,1.11,.90), targetTo:pt(.42,.96,.90), fov:55, subjects:[pig],
  note: 'Low on the bridge: the first piglin stops and holds the ingot near its eyes.',
  stage: (t,{p})=>((p:number,_t:number)=>runPig([.52,0,1.88],[.37,0,.81],p,{inspect:true}))(p,t),
 },
 {cue: '1.04', zone:'bridge', look:cavern,
  from: add(pt(.05,.51,1.01),[2.47,1.86,-3.46]),
  to: add(pt(.26,-.77,.98),add([2.47,1.86,-3.46],[-.20,-.085,-.19])),
  target: pt(.05,.51,1.01), targetTo:pt(.26,-.77,.98), fov:62, subjects:[torso('chase')],
  note: 'The other piglins keep running and force the narrator backward toward the portal.',
  stage: (t,{p})=>((p:number,t:number)=><>{runPig([.06,0,1.54],[.44,0,-.87],p,{id:'chase'})}{runPig([-.78,0,2.42],[-.69,0,.21],p,{id:'pig2',seed:1})}{actor({id:'narrator',p:mR,walk:move([.49,0,-.98],[.52,0,-2.15],p,.18,.85),face:'fear',run:true,time:t,look:[.06,1.47,.16]})}</>)(p,t),
 },
 {cue: '2.01', zone:'bridge', look:cavern,
  from: add(pt(.40,-1.38,1.08),[-2.03,1.40,-3.22]),
  to: add(pt(.47,-1.83,1.02),add([-2.03,1.40,-3.22],[-.20,-.085,-.19])),
  target: pt(.40,-1.38,1.08), targetTo:pt(.47,-1.83,1.02), fov:61, subjects:[hero],
  note: 'In his hand, the ingot he picked up fills the foreground as he backs off.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.69,0,-1.31],[.46,0,-2.02],p,.33,.82);return actor({id:'narrator',p:w.position,walk:w,time:t,face:'wow',look:[-.69,1.38,-.13],hand:lerp([.83,.92,-1.62],[.51,1.11,-1.85],smooth(p,.25,.82)),held:h=>goldAt(h,.92,'inhand')})})(p,t),
 },
 {cue: '2.02', zone:'bridge', look:cavern,
  from: add(pt(-.33,.13,.84),[2.42,1.6,-3.83]),
  to: add(pt(-.32,.64,.87),add([2.42,1.6,-3.83],[-.20,-.085,-.19])),
  target: pt(-.33,.13,.84), targetTo:pt(-.32,.64,.87), fov:62, subjects:[nia],
  note: 'Nia steps toward the far side and tosses another ingot out in front of Kit.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(mN,[-.45,0,.64],p,.03,.65);return <>{actor({id:'nia',p:w.position,walk:w,time:t,style:'lead',face:'brave',look:[-.88,1.23,4.29],hand:[-.28,.94,.64],held:h=>p<.21?goldAt(h,.91):null})}{p>.20&&drop(p,[-.28,1.02,.69],[.48,.025,2.03])}{runPig([.61,0,3.14],[.52,0,2.28],p,{id:'pigB',inspect:true})}</>})(p,t),
 },
 {cue: '2.tag',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('narrator'),torso('nia')],
  note: "Alex put up a sign calling Nia the server\u2019s worst trader.",
  stage: t=>townBeat('gold','label',t),
 },
 {cue: '2.cost',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('narrator'),torso('nia')],
  note: "Then he emptied her emergency chest to prove a point.",
  stage: t=>townBeat('gold','cost',t),
 },
 {cue: '2.04', zone:'bridge', look:cavern,
  from: [1.56,1.98,6.63],
  to: [1.68,1.47,6.15],
  target:[-.86,.96,4.94],targetTo:[-.63,.95,4.82],fov:58,subjects:[kit],
  note: 'Kit steps out just far enough to see Nia, grips his stone sword and rushes back under cover.',
  stage: (t)=>{const stepOut=traverse(mK,[-.54,0,4.77],t,.22,.91), back=traverse([-.54,0,4.77],mK,t,1.22,1.68),w=t<1.12?stepOut:back;
   const hide=actionBeat(t,1.48,{strike:.14,recover:.43});return actor({id:'kit',p:w.position,walk:w,time:t,style:'new',face:'fear',crouch:.23+.45*hide.contact,
   look:[-.49,1.25,2.38],hand:add(w.position,[.28,.88,-.22]),held:h=>sword(h)}); },
 },
 {cue: '3.01', zone:'bridge', look:cavern,
  from: add(pt(-.5,5.43,1.0),[2.15,1.71,-3.62]),
  to: add(pt(-.55,5.43,.95),add([2.15,1.71,-3.62],[-.20,-.085,-.19])),
  target: pt(-.5,5.43,1.0), targetTo:pt(-.55,5.43,.95), fov:60, subjects:[kit],
  note: 'A flashback to Kit taking his first steps onto the bridge, clutching a stone sword.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.23,0,6.33],[-.68,0,5.43],p,.05,.86);return actor({id:'kit',p:w.position,walk:w,time:t,style:'new',face:'wow',look:[.47,1.53,1.5],held:h=>sword(h)})})(p,t),
 },
 {cue: '3.02', zone:'bridge', look:cavern,
  from: [.88,1.76,7.23],
  to: [1.05,1.07,7.55],
  target:[-.77,.91,4.88],targetTo:[-.81,.78,4.94],fov:54,subjects:[torso('kit',[0,.62,0],[.44,.74,.39])],stillReason:"camera-reveal",
  note: 'Tilt to the plain boots as Kit hears the piglins and braces the stone sword he has instead of gold.',
  stage: (t)=>{const ready=actionBeat(t,1.45,{strike:.15,recover:.42});return actor({id:'kit',p:mK,time:t,style:'new',shoes:'#754529',yaw:.84,face:'fear',look:[.5,1.28,3.23],crouch:.30+.39*ready.contact,
    hand:lerp([-.65,.71,4.73],[-.44,1.13,4.97],ready.contact),held:h=>sword(h)}); },
 },
 {cue: '3.04', zone:'bridge', look:cavern,
  from: [2.84,2.55,5.42],
  to: [1.67,2.32,5.87],
  target:[.49,1.00,2.30],targetTo:[.33,.96,3.29],fov:64,subjects:[pig],
  note: 'From Kit’s end, the guard cuts diagonally across the bridge and he recoils into cover.',
  stage: (t,{p})=>{const flinch=actionBeat(t,1.40,{strike:.14,recover:.38});return <>
    {runPig([.94,0,1.39],[-.04,0,3.41],Math.min(1,p*1.06))}{runPig([-.34,0,.45],[-.25,0,2.48],p,{id:'pig2',seed:1})}
    {actor({id:'kit',p:mK,time:t,style:'new',yaw:2.72,face:'fear',crouch:.58+.25*flinch.contact,recoil:flinch.contact*.79,
      look:[-.06,1.32,3.37],hand:[-.72,.83,4.76],held:h=>sword(h)})}</>; },
 },
 {cue: '3.home',
  zone:'lore-room', look:'warm-room',
  from: [-2.93, 1.72, 1.82],
  to: [-2.57, 1.68, 1.20],
  target: [-0.24, 1.00, .71], fov:71, subjects:[torso('kit')],
  note: "Establish the real desk and the person who has been missing.",
  stage: t=>roomBeat('gold','home',t),
 },
 {cue: '3.photo',
  zone:'lore-room', look:'warm-room',
  from: [-2.9, 1.62, 2.35],
  to: [-2.51, 1.62, 1.76],
  target: [0.4, 1.01, 0.83], stillReason:'camera-reveal', fov:69, subjects:[torso('kit'),torso('nia')],
  note: "Show the evidence with the player\u2019s hands in the frame.",
  stage: t=>roomBeat('gold','photo',t),
 },
 {cue: '3.reason',
  zone:'lore-room', look:'warm-room',
  from: [-2.72, 1.61, 1.36],
  to: [-2.41, 1.44, 0.74],
  target: [0.28, 1.03, 0.71], stillReason:'camera-reveal', fov:69, subjects:[torso('kit')],
  note: "Hold on the shared space and the detail that explains the habit.",
  stage: t=>roomBeat('gold','reason',t),
 },
 {cue: '4.01', zone:'bridge', look:cavern,
  from: [1.62,2.31,-.29],
  to: [1.63,1.69,1.26],
  target:[-.46,.91,2.29],targetTo:[-.48,.75,2.66],fov:64,subjects:[nia],
  note: 'Nia throws the boots hard. They strike the deck short of Kit and bounce out of his reach.',
  stage: (t)=>{const toss=actionBeat(t,.88,{windup:.25,strike:.13,recover:.36});const release:V=[-.21,1.04,2.56],k=Math.min(1,Math.max(0,(t-.88)/.44));
   const bounce=.14*accent(t,1.32,1.41,1.57);return <>
    {actor({id:'nia',p:[-.50,0,2.19],time:t,style:'lead',yaw:.14,face:'brave',effort:.82*toss.contact,look:[-.74,1.16,4.73],
       hand:lerp([-.28,1.05,2.12],release,toss.contact),held:h=>t<.88?<GoldBootPair position={h} scale={.74}/>:null})}
    {t>=.88&&<group key="thrown-boots" position={add(arc(release,bootsMark,k,.28),[0,bounce,0])}><GoldBootPair position={[0,0,0]} rotationY={k*2.1} scale={.74}/></group>}
    {t>1.32&&t<1.65&&<Glow position={bootsMark} color="#ffb633" size={.52} opacity={.30*accent(t,1.32,1.38,1.65)}/>}
   </>; },
 },
 {cue: '4.02', zone:'bridge', look:cavern,
  from: [2.11,1.57,1.10],
  to: [1.99,1.34,1.05],
  target:[.38,.77,3.67],fov:59,subjects:[pig],
  note: 'The ingot clinks down beside the boots. The guard drops his sword arm and looks away from Kit.',
  stage: (t)=>{const land=1.36, look=smooth(t,land,land+.38),w=t<1.39?traverse([.58,0,4.08],[.52,0,3.91],t,.19,.71):traverse([.52,0,3.91],[.40,0,3.57],t,1.43,1.87);return <>
   <Piglin key="pig" position={w.position} rotationY={-2.72+.44*look} walk={w.animDistance} gaitWeight={w.gaitWeight} raise={.93*(1-look)}
     calm={look} headPitch={.56*look} inspect={smooth(t,1.94,2.20)} holdGold={t>1.99}/>
   {actor({id:'nia',p:[-.58,0,2.04],time:t,style:'lead',face:'brave',yaw:.35,look:[.45,1.14,3.91],
     hand:lerp([-.71,1.01,2.03],[-.48,1.14,2.29],actionBeat(t,.91,{strike:.18,recover:.36}).contact),
     held:h=>t<.91?goldAt(h,.9,'nia-bait'):null})}
   <GoldBootPair position={bootsMark} scale={.74}/>{t>=.91&&t<1.99&&drawBait(t,'nia-bait',[-.48,1.14,2.29],[.31,.055,3.39],.91,land)}
  </>; },
 },
 {cue: '4.03', zone:'bridge', look:cavern,
  from: [2.90,2.13,5.74],
  to: [1.96,1.89,5.76],
  target:[-.42,.94,4.48],targetTo:[-.31,.94,4.14],fov:62,subjects:[kit],
  note: 'Kit leaves the block; the second piglin snaps its head around and Kit stops short.',
  stage: (t)=>{const turn=actionBeat(t,1.12,{strike:.13,recover:.30});const w=traverse(mK,[-.42,0,4.33],t,.23,1.22);
  return <>{actor({id:'kit',p:w.position,walk:w,time:t,style:'new',face:'fear',recoil:turn.contact,look:[.53,1.33,3.61],
      hand:add(w.position,[.27,.78,-.27]),held:h=>sword(h)})}
    <Piglin position={[.57,0,3.45]} rotationY={2.70-3.02*turn.drive} headYaw={-.68*turn.anticipation} raise={.25+.70*turn.drive}/>
    <GoldBootPair position={bootsMark} scale={.74}/></>; },
 },
 {cue: '4.04', zone:'bridge', look:cavern,
  from: [1.92,2.35,4.90],
  to: [1.68,1.76,4.53],
  target:[.22,.90,2.21],targetTo:[.34,.70,2.15],fov:58,subjects:[hero],
  note: 'The narrator checks Kit first, then deliberately drops the same gold he took.',
  stage: (t)=>{const flop=actionBeat(t,.91,{strike:.16,recover:.27});return <>
    {actor({id:'narrator',p:[.43,0,1.91],time:t,face:'brave',yaw:-.93,crouch:.24*flop.contact,look:lerp([.44,1.38,3.29],[.15,.25,2.54],flop.drive),
        hand:lerp([.39,1.12,2.27],[.18,.88,2.39],flop.contact),held:h=>t<.91?goldAt(h,.84):null})}
    {t>=.91&&drawBait(t,'dropped',[.19,.88,2.39],baitAt,.91,1.28)}
  </>; },
 },
 {cue: '5.01', zone:'bridge', look:cavern,
  from: [1.89,1.90,.23],
  to: [1.48,1.33,.44],
  target:[.41,.88,3.36],targetTo:[.38,.61,2.86],fov:58,subjects:[pig],
  note: 'The charging piglin passes the lead mark, brakes at the gold and bends down while the route opens.',
  stage: (t)=>{const w=traverse([.56,0,3.89],[.36,0,2.79],t,-.14,.77),start=smooth(t,.63,.97),reach=smooth(t,1.08,1.36);return <>
   {t<1.28&&goldAt(baitAt,.9,'dropped')}
   <Piglin key="pig" position={w.position} rotationY={w.rotationY} walk={w.animDistance} gaitWeight={w.gaitWeight}
    headPitch={.62*start-.27*reach} raise={.94*(1-start)} calm={start} holdGold={t>=1.28} inspect={reach}/>
  </>; },
 },
 {cue: '5.02', zone:'bridge', look:cavern,
  from: [-.53,2.28,.38],
  to: [-1.11,1.95,-1.50],
  target: pt(-.64,4.13,.80), targetTo:pt(-.57,2.19,.83),fov:65,subjects:[kit],
  note: 'Kit drops his shoulder to scoop the boots, then pushes off without stepping into the piglin’s lane.',
  stage: (t)=>{const scoop=actionBeat(t,1.05,{windup:.19,strike:.23,recover:.34}),w=traverse([-.70,0,4.67],[-.59,0,1.78],t,-.06,2.51);
   return <>{actor({id:'kit',p:w.position,walk:w,run:true,time:t,style:'new',face:'brave',look:[-.63,1.43,-4.98],crouch:.88*scoop.contact,effort:.82*scoop.contact,
     hand:lerp(add(w.position,[.24,.82,-.22]),bootsMark,scoop.contact),held:h=>t>=1.05?<GoldBootPair position={h} scale={.74}/>:null})}
    {t<1.05&&<GoldBootPair position={bootsMark} scale={.74}/>}
    <Piglin position={[.43,0,3.01]} rotationY={2.46} calm={1} holdGold inspect={1} sword={false}/></>; },
 },
 {cue: '5.owner',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.39, 1.74, 4.37],
  to: [0.21, 1.61, 3.89],
  target: [0.16, 1.03, 0.53], fov:72, subjects:[torso('owner'),torso('narrator')],
  note: "The owner steps in herself; get her hands and the supplies in the same frame.",
  stage: t=>townBeat('gold','owner',t),
 },
 {cue: '5.03', zone:'gate', look:gate,
  from: [1.57,2.34,3.08],
  to: [1.28,1.75,2.15],
  target:[-.49,1.02,-.62],targetTo:[-.83,.93,-1.41],fov:62,subjects:[hero],
  note: 'Kit fits the last wall block while the narrator actually stocks the shelf with boots.',
  stage: (t)=>{const set=actionBeat(t,1.43,{strike:.18,recover:.39}), wall=actionBeat(t,.97,{strike:.18,recover:.29});return <>
   {actor({id:'narrator',p:[-1.04,0,-.73],time:t,face:'smile',hand:lerp([-1.33,.84,-1.18],[-1.36,.74,-1.63],set.contact),yaw:2.61,
     crouch:.38*set.contact,look:lerp([-1.43,.72,-1.61],[1.54,1.34,-1.32],smooth(t,1.64,2.19)),held:h=>t<1.43?<GoldBootPair position={h} scale={.75}/>:null})}
   {t>=1.43&&<GoldBootPair position={[-1.42,.68,-1.68]} scale={.75}/>}
   {actor({id:'kit',p:[1.37,0,-1.62],time:t,style:'new',yaw:1.02,face:'smile',hand:lerp([1.69,1.07,-1.39],[1.97,1.55,-1.61],wall.contact),look:[2.02,1.52,-1.62],
      held:h=>t<.97?<Vox kind="basalt" position={h} size={[.41,.41,.41]}/>:null})}
   {[0,1,2].map(i=>(i!==1||t>=.97)&&<Vox key={i} kind="basalt" position={[2.15,1.65,-2.11+i*.46]} size={[.49,.46,.46]}/>)}
   {t>=.97&&<Torch position={[2.00,1.94,-1.66]} light={1.95}/>}
  </>; },
 },
 {cue: '5.04', zone:'gate', look:gate,
  from: [1.81,2.12,1.63],
  to: [1.25,1.91,1.36],
  target:[-.06,1.04,-2.06],targetTo:[-.11,.99,-1.92],fov:60,subjects:[kit,torso('new2')],
  note: 'The newcomer comes through bare-booted. Kit steps in, offers his pair and puts the boots in the newcomer’s hands.',
  stage: (t)=>{const to:V=[.46,0,-2.44],w=traverse([.26,0,-3.25],to,t,-.1,.88);const pass=actionBeat(t,1.64,{windup:.29,strike:.23,recover:.42});
  const turn=smooth(t,.94,1.37),h:V=[0,.938,-2.10];return <>
   {actor({id:'kit',p:[-.46,0,-1.76],time:t,style:'new',face:'smile',yaw:Math.PI/2,look:[.46,1.46,-2.44],
     hand:lerp([-.33,.78,-2.04],h,pass.contact),held:k=>t<1.64?<GoldBootPair position={k} scale={.73}/>:null})}
   {actor({id:'new2',p:w.position,walk:w,time:t,style:'helper',face:t<1.6?'wow':'smile',yaw:t>.90?w.rotationY+(-Math.PI/2-w.rotationY)*turn:undefined,
     look:lerp([.21,1.34,-.89],[-.46,1.46,-1.76],turn),hand:t<1.64?lerp([.33,.75,-2.04],h,pass.drive):lerp(h,[.28,.80,-1.99],pass.settle),
     held:k=>t>=1.64?<GoldBootPair position={k} scale={.73}/>:null})}
   <GoldBootPair position={[-1.42,.68,-1.68]} scale={.75}/></>; },
 },
 ]
}, {
 '1.04':{opening:{from:[1.79,1.42,-2.99],to:[1.88,1.51,-4.24],target:[.21,.92,1.20],targetTo:[.29,.95,-.88],fov:60,ease:'linear',note:'Backpedal from the charging guard; the bridge slips under the camera.'}},
 '2.02':{opening:{from:[2.98,1.68,-1.75],to:[2.55,1.58,.35],target:[-.39,.96,.08],targetTo:[-.39,.82,.90],fov:61,note:'Move from the thrower’s shoulder toward the open bridge as she sends the gold ahead.'}},
 '4.01':{cut:1.10,reverse:{from:[1.30,2.18,4.92],to:[1.43,1.55,4.60],target:[-.51,.64,3.20],targetTo:[-.54,.43,3.45],fov:58,subjects:[prop('thrown-boots',[0,.14,0],[.30,.26,.30])],note:'Cut to the destination as the boots skid to a stop short of Kit’s cover.'}},
 '5.04':{cut:1.30,reverse:{from:[-.12,1.76,1.21],to:[-.07,1.59,.81],target:[-.09,1.02,-2.10],targetTo:[-.07,.98,-2.10],fov:64,note:'Reverse to the hands at the transfer; the gold moves to the new player, not into Kit’s chest.'}},
 '2.04':{cut:1.12,reverse:{from:[1.12,1.49,7.15],to:[-.01,1.36,7.53],target:[-.62,.93,4.90],targetTo:[-.77,.93,4.98],fov:57,note:'Track the retreat behind the basalt from Kit’s side; his sword has nowhere to go.'}},
 '4.02':{cut:1.31,reverse:{from:[-1.82,1.59,1.84],to:[-1.26,1.31,1.95],target:[.44,.73,3.64],targetTo:[.38,.68,3.55],fov:61,note:'Move to the guard’s front as the ingot lands and look for its eyes to drop off Kit.'}},
 '5.01':{cut:1.33,reverse:{from:[-1.85,1.64,1.57],to:[-1.52,1.41,1.70],target:[.36,.80,2.86],targetTo:[.36,.90,2.80],fov:62,note:'On the gold side of the bridge the guard is still looking down, and the escape lane is open.'}},
 '3.01':{cut:1.31,reverse:{from:[.42,1.44,2.99],to:[.27,1.55,2.44],target:[-.32,1.08,5.72],targetTo:[-.64,1.10,5.42],fov:61,note:'Meet Kit from the front as he steps out with his stone sword; hold his expression against the lava.'}},
 '3.02':{cut:1.86,reverse:{from:[.48,.94,6.92],to:[.64,.65,6.53],target:[-.93,.42,4.99],targetTo:[-.98,.32,5.02],fov:56,subjects:[torso('kit',[0,.30,0],[.44,.53,.38])],note:'Cut from the inadequate sword to Kit’s leather shoes, then straight to the piglins stopping him.'}},
 '5.03':{cut:1.22,reverse:{from:[-2.36,1.49,-2.64],to:[-2.22,1.40,-2.37],target:[-1.10,.90,-.89],targetTo:[-1.16,.88,-.98],fov:62,stillReason:'held-beat',note:'After the wall seats, cut to Alex stocking the gold boots so it reads as preparing for another new player.'}},
}));
