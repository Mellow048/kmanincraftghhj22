import {actionBeat, Block, Vox, type StoryShot} from '../../engine';
import {GoldIngot, GoldBootPair, Piglin} from '../in-this-town-nobody-wears-gold/kit';
import {actor, add, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';
import {accent} from '../../serverlore-batch/performance';
const nether='overworld-night',gate='lantern-night';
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
export const scene1=storyScene(timing,{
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
 {cue: '1.02', zone:'bridge', look:nether,
  from: add(pt(.38,-.37,.82),[-1.82,1.83,-3.49]),
  to: add(pt(.38,-.37,.82),add([-1.82,1.83,-3.49],[-.20,-.085,-.19])),
  target: pt(.38,-.37,.82), fov:59, subjects:[hero],
  note: 'From the narrator’s side, he scoops the second bar off the floor instead of running.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.37,.81);return <>{actor({id:'narrator',p:[.55,0,-.34],yaw:-1.8,time:t,crouch:jump(smooth(p,.07,.90),.92),look:[.10,.18,-.38],hand:p<.37?lerp([.39,1.04,-.27],[.14,.085,-.36],smooth(p,.07,.37)):lerp([.14,.085,-.36],[.24,1.12,-.34],q),effort:.69*accent(p,.14,.38,.68),held:h=>p>=.37?goldAt(h,.82,'taken'):null})}{p<.37&&goldAt([.14,.035,-.36],.88)}{runPig([.50,0,2.01],[.58,0,.99],p,{id:'pig2'})}</>})(p,t),
 },
 {cue: '1.03', zone:'bridge', look:nether,
  from: add(pt(.40,1.11,.90),[1.03,1.22,-3.33]),
  to: add(pt(.42,.96,.90),add([1.03,1.22,-3.33],[-.20,-.085,-.19])),
  target: pt(.40,1.11,.90), targetTo:pt(.42,.96,.90), fov:55, subjects:[pig],
  note: 'Low on the bridge: the first piglin stops and holds the ingot near its eyes.',
  stage: (t,{p})=>((p:number,_t:number)=>runPig([.52,0,1.88],[.37,0,.81],p,{inspect:true}))(p,t),
 },
 {cue: '1.04', zone:'bridge', look:nether,
  from: add(pt(.05,.51,1.01),[2.47,1.86,-3.46]),
  to: add(pt(.26,-.77,.98),add([2.47,1.86,-3.46],[-.20,-.085,-.19])),
  target: pt(.05,.51,1.01), targetTo:pt(.26,-.77,.98), fov:62, subjects:[torso('chase')],
  note: 'The other piglins keep running and force the narrator backward toward the portal.',
  stage: (t,{p})=>((p:number,t:number)=><>{runPig([.06,0,1.54],[.44,0,-.87],p,{id:'chase'})}{runPig([-.78,0,2.42],[-.69,0,.21],p,{id:'pig2',seed:1})}{actor({id:'narrator',p:mR,walk:move([.49,0,-.98],[.52,0,-2.15],p,.18,.85),face:'fear',run:true,time:t,look:[.06,1.47,.16]})}</>)(p,t),
 },
 {cue: '2.01', zone:'bridge', look:nether,
  from: add(pt(.40,-1.38,1.08),[-2.03,1.40,-3.22]),
  to: add(pt(.47,-1.83,1.02),add([-2.03,1.40,-3.22],[-.20,-.085,-.19])),
  target: pt(.40,-1.38,1.08), targetTo:pt(.47,-1.83,1.02), fov:61, subjects:[hero],
  note: 'In his hand, the ingot he picked up fills the foreground as he backs off.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.69,0,-1.31],[.46,0,-2.02],p,.33,.82);return actor({id:'narrator',p:w.position,walk:w,time:t,face:'wow',look:[-.69,1.38,-.13],hand:lerp([.83,.92,-1.62],[.51,1.11,-1.85],smooth(p,.25,.82)),held:h=>goldAt(h,.92,'inhand')})})(p,t),
 },
 {cue: '2.02', zone:'bridge', look:nether,
  from: add(pt(-.33,.13,.84),[2.42,1.6,-3.83]),
  to: add(pt(-.32,.64,.87),add([2.42,1.6,-3.83],[-.20,-.085,-.19])),
  target: pt(-.33,.13,.84), targetTo:pt(-.32,.64,.87), fov:62, subjects:[nia],
  note: 'Nia steps toward the far side and tosses another ingot out in front of Kit.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(mN,[-.45,0,.64],p,.03,.65);return <>{actor({id:'nia',p:w.position,walk:w,time:t,style:'lead',face:'brave',look:[-.88,1.23,4.29],hand:[-.28,.94,.64],held:h=>p<.21?goldAt(h,.91):null})}{p>.20&&drop(p,[-.28,1.02,.69],[.48,.025,2.03])}{runPig([.61,0,3.14],[.52,0,2.28],p,{id:'pigB',inspect:true})}</>})(p,t),
 },
 {cue: '2.04', zone:'bridge', look:nether,
  from: add(pt(-.67,4.65,.80),[2.66,1.66,2.72]),
  to: add(pt(-.67,4.65,.80),add([2.66,1.66,2.72],[-.20,-.085,-.19])),
  target: pt(-.67,4.65,.80), fov:57, subjects:[kit],
  note: 'Reverse: Kit peers out from behind the basalt block at the far end of the bridge.',
  stage: (t,{p})=>((p:number,t:number)=>remain(lerp(mK,[-.54,0,4.82],smooth(p,.09,.85)),t))(p,t),
 },
 {cue: '3.01', zone:'bridge', look:nether,
  from: add(pt(-.5,5.43,1.0),[2.15,1.71,-3.62]),
  to: add(pt(-.55,5.43,.95),add([2.15,1.71,-3.62],[-.20,-.085,-.19])),
  target: pt(-.5,5.43,1.0), targetTo:pt(-.55,5.43,.95), fov:60, subjects:[kit],
  note: 'A flashback to Kit taking his first steps onto the bridge, clutching a stone sword.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.23,0,6.33],[-.68,0,5.43],p,.05,.86);return actor({id:'kit',p:w.position,walk:w,time:t,style:'new',face:'wow',look:[.47,1.53,1.5],held:h=>sword(h)})})(p,t),
 },
 {cue: '3.02', zone:'bridge', look:nether,
  from: add(pt(-.82,4.91,.58),[1.68,1.51,2.78]),
  to: add(pt(-.82,4.91,.58),add([1.68,1.51,2.78],[-.20,-.085,-.19])),
  target: pt(-.82,4.91,.58), fov:55, subjects:[torso('kit',[0,.62,0],[.44,.74,.39])], stillReason:"camera-reveal",
  note: 'Tilt down to his plain boots and the stone sword he lowers when he hears the piglins.',
  stage: (t,{p})=>((p:number,t:number)=>remain(mK,t,{hand:lerp([-.64,.77,4.52],[-.58,.54,4.64],smooth(p,.13,.88))}))(p,t),
 },
 {cue: '3.04', zone:'bridge', look:nether,
  from: add(pt(.37,2.29,.98),[2.34,1.74,3.46]),
  to: add(pt(.48,3.12,1.02),add([2.34,1.74,3.46],[-.20,-.085,-.19])),
  target: pt(.37,2.29,.98), targetTo:pt(.48,3.12,1.02), fov:62, subjects:[pig],
  note: 'The nearest piglin cuts across the only strip of bridge between Kit and home.',
  stage: (t,{p})=>((p:number,t:number)=><>{runPig([.75,0,1.42],[.44,0,3.37],p)}{runPig([-.34,0,.45],[-.22,0,2.02],p,{id:'pig2',seed:1})}{remain(mK,t)}</>)(p,t),
 },
 {cue: '4.01', zone:'bridge', look:nether,
  from: add(pt(-.41,2.42,.91),[2.35,1.33,-3.58]),
  to: add(pt(-.41,2.42,.91),add([2.35,1.33,-3.58],[-.20,-.085,-.19])),
  target: pt(-.41,2.42,.91), fov:62, subjects:[nia],
  note: 'From behind her elbow, Nia throws the spare boots, but they bounce to a stop on the wrong side of the block.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.31,.82);return <>{actor({id:'nia',p:[-.50,0,2.19],time:t,style:'lead',face:'brave',look:[-.79,1.16,4.73],hand:lerp([-.25,.93,2.49],[-.06,1.22,2.54],smooth(p,.14,.40)),held:h=>p<.31?<GoldBootPair position={h} scale={.74}/>:null})}{p>=.31&&<GoldBootPair position={arc([-.17,1.14,2.66],[-.49,.06,3.66],q,.29)} rotationY={1.3*q} scale={.74}/>}</>})(p,t),
 },
 {cue: '4.02', zone:'bridge', look:nether,
  from: add(pt(.04,3.13,.70),[2.49,1.52,-2.88]),
  to: add(pt(.04,3.13,.70),add([2.49,1.52,-2.88],[-.20,-.085,-.19])),
  target: pt(.04,3.13,.70), fov:57, subjects:[pig],
  note: 'An ingot lands beside the boots; the guard piglin turns his snout down to look.',
  stage: (t,{p})=>((p:number,_t:number)=>{const q=smooth(p,.17,.58);return <>{p<.63&&goldAt(arc([-.48,1.14,2.17],[.43,.055,3.37],q,.45),.96)}{runPig([.39,0,3.97],[.40,0,3.48],p,{inspect:true})}<GoldBootPair position={[-.55,.03,3.51]} scale={.75}/></>})(p,t),
 },
 {cue: '4.03', zone:'bridge', look:nether,
  from: add(pt(-.57,4.79,.95),[2.85,1.93,2.26]),
  to: add(pt(-.45,4.41,.91),add([2.85,1.93,2.26],[-.20,-.085,-.19])),
  target: pt(-.57,4.79,.95), targetTo:pt(-.45,4.41,.91), fov:61, subjects:[kit],
  note: 'Kit takes one careful step beyond the block, and the second piglin turns to face him.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move(mK,[-.41,0,4.33],p,.10,.79);return <>{actor({id:'kit',p:w.position,walk:w,time:t,style:'new',face:'fear',look:[.66,1.32,3.38],held:h=>sword(h)})}{runPig([.6,0,3.37],[.39,0,4.11],p,{id:'pig2'})}</>})(p,t),
 },
 {cue: '4.04', zone:'bridge', look:nether,
  from: add(pt(.14,2.13,.84),[1.55,1.47,3.56]),
  to: add(pt(.14,2.13,.84),add([1.55,1.47,3.56],[-.20,-.085,-.19])),
  target: pt(.14,2.13,.84), fov:57, subjects:[hero],
  note: 'Close on the same hand as before: this time it opens and lets the gold fall.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.35,.77);return <>{actor({id:'narrator',p:[.43,0,1.91],time:t,face:'brave',yaw:-.93,look:lerp([.44,1.38,3.29],[.15,.39,2.54],smooth(p,.16,.52)),effort:.53*accent(p,.19,.44,.79),hand:lerp([.39,1.12,2.27],[.13,.70,2.47],q),held:h=>p<.35?goldAt(h,.84):null})}{p>=.35&&goldAt(arc([.28,1.00,2.32],[.16,.035,2.68],q,.13))}</>})(p,t),
 },
 {cue: '5.01', zone:'bridge', look:nether,
  from: add(pt(.33,2.83,.90),[1.96,1.41,-3.18]),
  to: add(pt(.37,2.94,.92),add([1.96,1.41,-3.18],[-.20,-.085,-.19])),
  target: pt(.33,2.83,.90), targetTo:pt(.37,2.94,.92), fov:55, subjects:[pig],
  note: 'The second piglin stops for that dropped ingot. It keeps its attention on the bar instead of Kit.',
  stage: (t,{p})=>((p:number,_t:number)=>runPig([.55,0,3.74],[.36,0,2.80],p,{inspect:true}))(p,t),
 },
 {cue: '5.02', zone:'bridge', look:nether,
  from: add(pt(-.64,4.13,.80),[2.1,1.69,-3.93]),
  to: add(pt(-.59,2.37,.81),add([2.1,1.69,-3.93],[-.20,-.085,-.19])),
  target: pt(-.64,4.13,.80), targetTo:pt(-.59,2.37,.81), fov:64, subjects:[kit],
  note: 'Kit runs past the distracted piglin and scoops the gold boots off the bridge.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([-.63,0,4.67],[-.59,0,1.97],p,.02,.94);return <>{actor({id:'kit',p:w.position,walk:w,run:true,time:t,style:'new',face:'brave',look:[-.63,1.43,-4.98],crouch:.44*jump(smooth(p,.29,.65),1),held:h=>p>.59?<GoldBootPair position={h} scale={.64}/>:null})}{p<.61&&<GoldBootPair position={[-.54,.04,3.52]} scale={.74}/>}<Piglin position={[.43,0,3.01]} rotationY={2.46} calm={1} holdGold sword={false}/></>})(p,t),
 },
 {cue: '5.03', zone:'gate', look:gate,
  from: add(pt(-.33,-.29,1.08),[1.19,1.30,3.86]),
  to: add(pt(-.33,-.29,1.08),add([1.19,1.30,3.86],[-.20,-.085,-.19])),
  target: pt(-.33,-.29,1.08), fov:61, subjects:[hero],
  note: 'From behind the armor shelf, the group raises the last wall blocks and sets gold boots by the portal before anyone new arrives.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-1.04,0,-.73],time:t,face:'smile',hand:[-1.38,.81,-1.53],yaw:2.61,held:h=>p<.66?<GoldBootPair position={h} scale={.72}/>:null})}{p>=.65&&<GoldBootPair position={[-1.41,.68,-1.77]} scale={.78}/>}{[0,1,2].map(i=><Vox key={i} kind="basalt" position={[1.95,2.04+ .27*(1-smooth(p,.16+i*.12,.41+i*.13)),-2.09+i*.93]} size={[.53,.51,.91]}/>)}</>)(p,t),
 },
 {cue: '5.04', zone:'gate', look:gate,
  from: add(pt(-.1,-1.93,1.03),[1.57,1.22,3.68]),
  to: add(pt(-.1,-1.93,1.03),add([1.57,1.22,3.68],[-.20,-.085,-.19])),
  target: pt(-.1,-1.93,1.03), fov:61, subjects:[kit,torso('new2')],
  note: 'Kit greets the next visitor and reaches out with the same bright pair of boots.',
  stage: (t,{p})=>((p:number,t:number)=>{const a=[-.60,0,-1.88] as V,b=[.56,0,-2.23] as V,k=smooth(p,.26,.74),handoff=lerp([-.37,1.01,-1.81],[.23,1.01,-1.93],k);return <>{actor({id:'kit',p:a,time:t,style:'new',face:'smile',yaw:.71,hand:handoff,look:[.53,1.39,-2.17]})}{actor({id:'new2',p:b,time:t,style:'helper',face:'wow',yaw:-.45,other:handoff,look:[-.56,1.42,-1.88]})}<GoldBootPair position={handoff} scale={.69}/></>})(p,t),
 },
 ]
});
