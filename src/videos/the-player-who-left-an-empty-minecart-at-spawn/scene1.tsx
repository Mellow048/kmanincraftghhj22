import {roomBeat,townBeat} from '../../serverlore-batch/lore';
import {Bed, Block, Glow, Torch, Vox, getPose, plantForGrip, actionBeat, traverse, type StoryShot} from '../../engine';
import {Creeper} from '../../../Topics/InThisTown';
import {Rain} from '../../../Topics/InThisTown/endertown';
import {directedCoverage, actor, add, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';
import {Track} from './world';
import {accent, compressedImpact} from '../../serverlore-batch/performance';
const dusk='overworld-golden',night='overworld-night',day='overworld-day';
const narrator=torso('narrator'),vale=torso('vale'),vehicle=prop('cart',[0,.48,0],[.69,.68,.63]),rider=prop('cart',[0,1.00,0],[.53,1.08,.63]);
const mark=(z:number)=>[0,.07,z] as V;
function cart(at:V,t:number,options:{id?:string;driver?:string;shake?:number;yaw?:number;boarding?:number;glance?:number;scale?:number}={}){
 const {id='cart',driver,shake=0,yaw=0,boarding=1,glance=0}=options;
 return <group key={id} position={at} scale={options.scale} userData={{movingPlatform:true}} rotation={[.022*shake,yaw,.030*shake]}>
 {[-1,1].map(s=><group key={s}>
   <Block position={[s*.44,.23,0]} size={[.113,.42,.99]} color={s<0?'#8e9ba6':'#71818f'} metalness={.28}/>
   <Block position={[s*.44,.45,0]} size={[.152,.068,1.00]} color="#b5c2c4"/>
   <Block position={[0,.24,s*.46]} size={[.88,.43,.12]} color="#778691"/>
   <Block position={[0,.46,s*.46]} size={[.99,.07,.13]} color="#bac8c8"/>
   {[-1,1].map(j=><Block key={j} position={[s*.33,.017,j*.31]} size={[.148,.16,.152]} color="#333943"/>)}
 </group>)}
 <Block position={[0,.10,0]} size={[.94,.14,1.0]} color="#4c5b68"/>
 {driver&&actor({id:driver==='new'?'new':'narrator',p:add(lerp([-.72,-.07,-.12],[0,.16,-.07],boarding),[0,jump(boarding,.26),0]),airborne:boarding<1,effort:.26+shake*.21,recoil:Math.max(0,-shake)*.52,bank:-shake*.08,style:driver,sit:boarding,time:t,face:'wow',hand:[.43,.76,.38],other:[-.37,.74,.37],look:lerp([0,1.3,2.2],[.76,1.18,-.76],glance)})}
 </group>;
}
const we=(p:V,t:number,k=1)=><Rain center={add(p,[0,1.48,0])} t={t} area={[8.3,11]} count={29} k={k}/>;
const stormFill=(z:number)=><pointLight position={[.9,2.6,z]} color="#b4caff" intensity={5.5} distance={8}/>;
function railPiece(pos:V){return <group position={pos} rotation={[0,.12,.16]}><Vox kind="planks" size={[.47,.045,.45]} tint="#ad7450"/>{[-1,1].map(s=><Block key={s} position={[s*.13,.06,0]} size={[.045,.047,.47]} color="#aab8bc"/>)}</group>}
const transfer=(from:number,to:number,p:number)=>mark(from+(to-from)*smooth(p,.02,.96));
function fixing(p:number,t:number,put:boolean){
  const contact=put?.58:.40, locked=put?p>=contact:p<contact;
  const near:V=[-.05,.12,2.02], high:V=[-.29,.86,1.84], wind:V=[-.38,.99,1.69];
  const crouch=.80*accent(p,.05,.45,.88), after=smooth(p,contact,.84);
  const h=p<contact?lerp(put?high:wind,near,smooth(p,put?.08:contact-.12,contact)):lerp(near,high,put?after:smooth(p,contact,contact+.13));
  return <>
    {locked&&<Track z={2}/>}
    {actor({id:put?'vale':'narrator',p:[-.62,0,1.74],time:t,style:put?'lead':'viewer',crouch,yaw:1.22,
      face:put?'calm':'brave',handSide:put?'right':'left',look:[0,.28,2],effort:accent(p,.2,contact,contact+.17),
      recoil:accent(p,contact-.025,contact+.04,contact+.18),hand:h,other:add(h,[-.19,.01,-.10]),
      held:h=>locked?null:railPiece(h)})}
    {p>contact&&flecks([.03,.06,2],smooth(p,contact,contact+.24),'#a79881','rail-grit')}
  </>;
}
import {storyScene,type Timing} from '../../engine';
import clock from './timing.json';
export const timing=clock as Timing;
const delta=(a:V,b:V):V=>[b[0]-a[0],0,b[2]-a[2]];

const pushMark:V=[-.35,.53,-8.30], pushYaw=2.38, pushPose={...getPose('crouch',0),bodyPitch:.70};
const pushRoot=plantForGrip(pushPose,pushYaw,1,pushMark,0,[.9,0,-.66]);
const cartOpening=(t:number)=>{
 const z=-8.82-2.82*smooth(t,.12,1.32), roll=actionBeat(t,1.26,{strike:.11,recover:.26});
 const near=traverse(pushRoot,[-.78,0,-9.20],t,.21,.76);
 const wait=traverse([-.78,0,-9.20],[-.68,0,-11.20],t,.79,1.84), w=t<.78?near:wait;
 const release=smooth(t,.19,.43), startTurn=smooth(t,.17,.47), stepTurn=smooth(t,.74,.85), watch=smooth(t,1.69,2.05);
 return <>{cart(mark(z),t,{shake:.30*Math.sin(t*17)*(1-smooth(t,1.32,1.51))+roll.contact})}
  {actor({id:'vale',p:w.position,walk:w,time:t,style:'lead',yaw:pushYaw+(.71*startTurn)+.19*stepTurn-1.1*watch,
    contactPose:{pose:pushPose,weight:1-release},hand:t<.47?lerp(add(pushMark,[0,0,z+8.82]),add(w.position,[.32,.86,-.21]),release):undefined,
    look:lerp([-.01,.50,z],[.97,1.52,-12.2],watch),face:'calm'})}
  </>;
};
const sideTracks=(from:number,count:number)=>Array.from({length:count},(_,j)=><Track key={j} z={from+j} x={-1.70}/>);
const bedBurst=(t:number)=>{
 const hit=1.62, k=actionBeat(t,hit,{windup:.26,strike:.12,recover:.34});
 return <><group key="blast" position={[.22,.55,-.67]}/>
   {t<hit&&<><Bed position={[.45,0,-.94]} blanket="#b0534a" width={.98} length={1.85}/><Creeper position={traverse([-.83,0,.43],[-.52,0,-.53],t,-.03,.65).position} fuse={smooth(t,.58,hit)}/></>}
   {t>=hit&&<><Glow position={[.22,.61,-.68]} color="#ffe0ad" size={2.05+k.settle*.78} opacity={.67*k.contact}/>
    {flecks([.22,.54,-.67],smooth(t,hit,hit+.67),'#c66455','splinter')}{flecks([.09,.62,-.80],smooth(t,hit,hit+.76),'#dbb486','boards')}
    <Vox kind="planks" position={[-.14,.052,-.81]} size={[.33,.085,.41]}/><Block position={[.73,.042,-1.14]} size={[.39,.075,.25]} color="#a83435"/>
   </>}
 </>;
};
export const scene1=storyScene(timing,directedCoverage(timing,'1.01',{
 id:'scene1',title:"The Player Who Left an Empty Minecart at Spawn",shots:[
 {cue:'1.01',
  zone:'track',look:dusk,
  from:[1.10,1.71,-12.64],
  to:[.96,1.68,-13.90],
  target:[-.34,.83,-8.25],targetTo:[-.30,.83,-9.86],fov:62,subjects:[vehicle,vale],
  note:'Vale leans into the rim, releases, then jogs by the cart. In the same frame, see the seat is empty.',
  stage:t=>cartOpening(t),
 },
 {cue:'1.01',
  cut: 0.93,
  zone:'track',look:dusk,
  from:[-1.00,1.62,-14.56],
  to:[-1.11,1.49,-14.52],
  target:[-.25,.86,-10.69],targetTo:[-.23,.87,-11.42],fov:63,subjects:[vehicle,vale],
  note:'Switch from the moving cart to the person who keeps doing this: Vale catches up, stops, checks spawn, and nobody comes.',
  stage:t=>cartOpening(t+.93),
 },
 {cue:'1.02',
  zone:'track',look:day,
  from:[1.18,1.12,3.96],
  to:[.89,1.21,3.75],
  target:[-.28,.67,1.95],fov:60,subjects:[narrator],
  note:'On the action: Alex yanks the last rail from the gravel and twists away with it.',
  stage:t=>fixing(Math.min(1,t/.98),t,false),
 },
 {cue:'1.02',
  cut: 1.26,
  zone:'track',look:dusk,
  from:[-1.84,1.25,3.90],
  to:[-1.62,1.21,3.60],
  target:[-.25,.66,1.89],fov:62,subjects:[vale],
  note:'Match the same missing rail from the other side, then Vale snaps a replacement into the gap.',
  stage:t=>fixing(Math.min(1,t/1.37),t,true),
 },
 {cue: '1.04', zone:'track', look:dusk,
  from: add(pt(-.58,-9.77,1.0),[1.68,1.01,3.94]),
  to: add(pt(-.58,-9.77,1.0),add([1.68,1.01,3.94],[-.20,-.085,-.19])),
  target: pt(-.05,-10.3,1.05), fov:60, subjects:[narrator,vale],
  note: 'From behind the questioner, Vale keeps his hand by the empty cart, not answering.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.53,0,-10.2],time:t,walk:move([-.60,0,-9.35],[-.72,0,-10.41],p,.07,.68),look:[.66,1.4,-11.1],hand:[-.17,1.19,-10.29]})}{actor({id:'vale',p:[.55,0,-11.06],time:t,style:'lead',yaw:-.67,look:[-.67,1.35,-10.39]})}{cart(mark(-12.05),t)}</>)(p,t),
 },
 {cue: '1.loop',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.27, 1.74, 4.1],
  to: [0.21, 1.61, 3.89],
  target: [-0.25, 1.03, 0.53], fov:72, subjects:[torso('owner')],
  note: "Then somebody sent the owner a photo of Vale\u2019s desk.",
  stage: t=>townBeat('cart','loop',t),
 },
 {cue: '2.01', zone:'track', look:dusk,
  from: add(pt(.46,-8.92,1.02),[1.78,1.25,3.44]),
  to: add(pt(.54,-6.86,.99),add([1.78,1.25,3.44],[-.20,-.085,-.19])),
  target: pt(.46,-8.92,1.02), targetTo:pt(.54,-6.86,.99), fov:61, subjects:[vale],
  note: 'Vale walks along the rails toward the far-off houses instead of getting on his own cart.',
  stage: (t,{p})=>((p:number,t:number)=>actor({id:'vale',p:[.54,0,-8.7],time:t,style:'lead',walk:move([.67,0,-9.92],[.56,0,-6.59],p,0,.96),look:[.56,1.3,1.21]}))(p,t),
 },
 {cue: '2.02', zone:'track', look:day,
  from: add(pt(-.27,1.94,.70),[-1.78,1.81,3.61]),
  to: add(pt(-.27,1.94,.70),add([-1.78,1.81,3.61],[-.20,-.085,-.19])),
  target: pt(-.27,1.94,.70), fov:58, subjects:[narrator],
  note: 'The narrator pulls the rails out again, leaving a jagged break in the line.',
  stage: (t,{p})=>((p:number,t:number)=><>{fixing(p,t,false)}{p>.19&&flecks([.06,.06,2],smooth(p,.16,.74),'#aa9a7f')}</>)(p,t),
 },
 {cue: '2.03', zone:'track', look:dusk,
  from: add(pt(.01,3.89,.60),[1.61,1.55,3.14]),
  to: add(pt(.05,2.47,.54),add([1.61,1.55,3.14],[-.20,-.085,-.19])),
  target: pt(.01,3.89,.60), targetTo:pt(.05,2.47,.54), fov:62, subjects:[vehicle],
  note: 'From the gravel shoulder, watch the wheels bump at the gap as Vale hurries into view carrying a spare rail.',
  stage: (t,{p})=>((p:number,t:number)=><>{cart(add(transfer(4.08,2.41,Math.min(1,p*1.65)),[0,.13*accent(p,.46,.55,.72),0]),t,{shake:2.8*accent(p,.45,.55,.75)})}{actor({id:'vale',p:[-.62,0,.65],time:t,style:'lead',walk:move([-.66,0,-.13],[-.72,0,1.50],p,.12,.92),run:true,look:[0,.44,2.42],held:h=>railPiece(h)})}</>)(p,t),
 },
 {cue: '2.04', zone:'track', look:day,
  from: add(pt(-.34,12.22,1.01),[.76,1.56,3.64]),
  to: add(pt(-.43,13.14,1.04),add([.76,1.56,3.64],[-.20,-.085,-.19])),
  target: pt(-.34,12.22,1.01), targetTo:pt(-.43,13.14,1.04), fov:61, subjects:[narrator],
  note: 'Two players grin and walk right past the rails into town.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.43,0,11.8],time:t,walk:move([-.65,0,10.61],[-.64,0,13.28],p,.10,.94),face:'smile',look:[.87,1.28,12.62]})}{actor({id:'pal',p:[.65,0,12.7],time:t,style:'friend',face:'smile',walk:traverse([.47,0,11.82],[.48,0,14.13],t,.79,2.47),look:[-.64,1.32,12.98],hand:lerp([.33,.86,12.14],[.29,1.02,13.71],smooth(t,.78,2.42))})}</>)(p,t),
 },
 {cue: '2.tag',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('guard1'),torso('vale')],
  note: "They named an empty cart VALE\u2019S ONLY FRIEND.",
  stage: t=>townBeat('cart','label',t),
 },
 {cue: '2.cost',
  zone:'lore-yard', look:'overworld-night',
  from: [1.23, 1.83, -5.04],
  to: [1.19, 1.75, -4.67],
  target: [-0.34, 0.76, -1.99], fov:68, subjects:[torso('guard1')],
  note: "That night, someone pushed his cart into a cactus.",
  stage: t=>townBeat('cart','cost',t),
 },
 {cue: '3.01', zone:'bed', look:night,
  from: add(pt(.13,-.64,.79),[1.07,1.12,3.17]),
  to: add(pt(.21,-.72,.65),[.58,.78,2.72]),
  target: pt(.13,-.64,.79),targetTo:pt(.21,-.72,.65),fov:58,subjects:[prop('blast',[0,0,0],[.37,.45,.35])],stillReason:"camera-reveal",
  note: 'The creeper walks right up to the red bed and the blast leaves broken boards where it stood.',
  stage: t=>bedBurst(t),
 },
 {cue: '3.02', zone:'track', look:night,
  from: [-2.06,2.36,-7.61],
  to: [-1.91,1.67,-8.25],
  target: [-.53,1.13,-11.02],targetTo:[-.55,1.02,-11.18],fov:60,subjects:[narrator],
  note: 'Match the blast to a fast drop at spawn; the narrator catches himself, then checks both empty palms.',
  stage: (t)=>{const land=actionBeat(t,.43,{strike:.21,recover:.27});const p:V=[-.59,.48*(1-land.drive),-11.26];const palms=smooth(t,.69,1.11);return <>
    {actor({id:'narrator',p,time:t,face:'wow',yaw:.18,crouch:.72*land.contact,recoil:.68*land.contact,
      hand:lerp([-.12,.66,-11.0],[-.20,1.02,-10.83],palms),other:lerp([-.97,.69,-11.01],[-.97,1.04,-10.82],palms),look:[-.48,.72,-10.68]})}{we(mark(-11.0),t)}{stormFill(-8.9)}</>; },
 },
 {cue: '3.03', zone:'track', look:night,
  from: add(pt(-.61,-10.5,.93),[-2.03,.79,3.84]),
  to: add(pt(-.62,-9.94,1.01),add([-2.03,.79,3.84],[-.20,-.085,-.19])),
  target: pt(-.61,-10.5,.93), targetTo:pt(-.62,-9.94,1.01), fov:57, subjects:[narrator],
  note: 'Rain cuts between the trees and the shivering narrator takes two steps into the empty track.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.58,0,-10.41],walk:move([-.58,0,-11.08],[-.69,0,-9.86],p,.11,.89),time:t,face:'fear',look:[.12,1.7,-2.8]})}{we(mark(-10.1),t)}</>)(p,t),
 },
 {cue: '3.04', zone:'track', look:night,
  from: [2.01,2.04,-7.87],
  to: [1.39,1.49,-8.09],
  target: [-.28,.74,-10.48],targetTo:[-.12,.78,-10.85],fov:61,subjects:[vehicle],stillReason:"camera-reveal",
  note: 'He finds the waiting cart, swings into it and sets off; the ride no longer starts on a jump cut.',
  stage: (t)=>{const board=actionBeat(t,1.38,{windup:.22,strike:.33,recover:.22});return <>
    {cart(mark(-11.02+.59*smooth(t,1.55,2.44)),t,{driver:'viewer',boarding:board.drive,shake:.67*board.contact})}{we(mark(-11.0),t)}{stormFill(-8.9)}
    </>; },
 },
 {cue: '4.01', zone:'track', look:night,
  from: add(pt(0,.54,.75),[1.19,1.44,3.36]),
  to: add(pt(0,3.57,.92),[.81,1.22,3.94]),
  target: pt(0,.54,.75), targetTo:pt(0,3.57,.92),ease:"linear",fov:62,subjects:[rider],
  note: 'Start low on the wheels and let the repaired rail pass between the lens and the rider.',
  stage: (t)=>{const b=traverse(mark(.18),mark(3.68),t,-.20,2.86).position;const tap=actionBeat(t,1.35,{strike:.10,recover:.21});return <><Track z={2}/>{cart(b,t,{driver:'viewer',shake:Math.sin(t*14)*.34+.66*tap.contact})}{we(b,t)}</>; },
 },
 {cue: '4.03', zone:'track', look:night,
  from: [3.32,2.12,10.06],
  to: [2.89,1.88,8.35],
  target:[.42,1.03,7.64], targetTo:[.82,1.02,5.75],fov:64,subjects:[vale],
  note: 'The ridden cart passes Vale going the other way; both turn their heads as the cart clears him.',
  stage: (t)=>{const v=traverse([.91,0,8.05],[.87,0,5.57],t,-.10,2.94), b=traverse(mark(4.04),mark(10.38),t,-.16,3.24).position;
   const glance=actionBeat(t,1.33,{strike:.25,recover:.44});return <>{cart(b,t,{driver:'viewer',glance:glance.contact,shake:.17*Math.sin(t*14)})}
    {actor({id:'vale',p:v.position,walk:v,time:t,style:'lead',look:lerp([.88,1.27,4.0],add(b,[0,1.1,0]),glance.contact)})}{we(mark(6.7),t)}{stormFill(7.1)}</>; },
 },
 {cue: '4.04', zone:'track', look:night,
  from: [-2.86,1.30,3.01],
  to: [-2.52,1.66,2.09],
  target:[.24,.85,6.20],targetTo:[.24,.90,5.11],fov:62,subjects:[vale],
  note: 'Reveal the empty cart in front of Vale. He braces against the rim and the wheels start to roll under his weight.',
  stage: (t)=>{const w=traverse([.53,0,7.15],[.51,0,4.93],t,.45,2.50);const b:V=[0,.07,w.position[2]-.79];const drive=actionBeat(t,.50,{strike:.18,recover:.39});const h:V=[.30,.57,b[2]+.43];return <>
    {cart(b,t,{shake:drive.contact*.61})}{actor({id:'vale',p:w.position,walk:w,time:t,style:'lead',face:'brave',
      hand:lerp([.21,.79,w.position[2]-.21],h,drive.drive),other:lerp([.58,.77,w.position[2]-.24],add(h,[.05,-.02,-.15]),drive.drive),
      look:[0,.78,b[2]-.1],effort:.61*drive.drive+.23*drive.contact,bank:-.08})}{we(mark(6.0),t)}{stormFill(5.1)}</>; },
 },
 {cue: '4.home',
  zone:'lore-room', look:'warm-room',
  from: [.38, 1.90, 4.56],
  to: [.37, 1.70, 4.26],
  target: [.23, .96, .96], targetTo:[.53,.94,.83], fov:73, subjects:[torso('vale'),prop('spare-chair',[0,.47,0],[.58,.60,.55])],
  note: "Establish the real desk and the person who has been missing.",
  stage: t=>roomBeat('cart','home',t),
 },
 {cue: '4.photo',
  zone:'lore-room', look:'warm-room',
  from: [-2.9, 1.62, 2.35],
  to: [-2.51, 1.62, 1.76],
  target: [0.4, 1.01, 0.83], stillReason:'camera-reveal', fov:69, subjects:[torso('vale')],
  note: "Show the evidence with the player\u2019s hands in the frame.",
  stage: t=>roomBeat('cart','photo',t),
 },
 {cue: '4.reason',
  zone:'lore-room', look:'warm-room',
  from: [-2.72, 1.61, 1.36],
  to: [-2.41, 1.44, 0.74],
  target: [0.28, 1.03, 0.71], stillReason:'camera-reveal', fov:69, subjects:[torso('vale')],
  note: "Hold on the shared space and the detail that explains the habit.",
  stage: t=>roomBeat('cart','reason',t),
 },
 {cue: '4.owner',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.27, 1.74, 4.1],
  to: [0.21, 1.61, 3.89],
  target: [-0.25, 1.03, 0.53], fov:72, subjects:[torso('owner')],
  note: "The owner steps in herself; get her hands and the supplies in the same frame.",
  stage: t=>townBeat('cart','owner',t),
 },
 {cue: '5.01', zone:'track', look:dusk,
  from: [-1.59,1.72,15.74],
  to: [-1.30,1.50,16.00],
  target:[.14,.92,12.95],targetTo:[.08,.94,13.36],fov:59,subjects:[rider],
  note: 'The brakes bite; the rider rocks forward then looks back down the line for Vale.',
  stage: (t)=>{const stop=actionBeat(t,1.04,{strike:.14,recover:.35}),w=traverse(mark(11.86),mark(13.36),t,-.12,1.07);
   return cart(w.position,t,{driver:'viewer',shake:1.50*stop.contact,glance:smooth(t,1.23,1.73)}); },
 },
 {cue: '5.02', zone:'track', look:day,
  from: [1.33,2.86,12.26],
  to: [.71,2.12,11.90],
  target:[-1.05,.74,9.03],targetTo:[-1.22,.53,9.22],fov:62,subjects:[narrator],
  note: 'Two builders fit the last segments on the side track, one click after the other.',
  stage: (t)=>{const seat=(x:number,z:number,id:string,at:number,style:string)=>{const beat=actionBeat(t,at,{windup:.23,strike:.17,recover:.32});const y:V=[x,.18,z];return <group key={id+'-placement'}>
   {actor({id,p:[x+.53,0,z+.07],time:t,yaw:-1.45,style,face:'brave',crouch:.78*beat.contact,
     hand:lerp([x+.42,.95,z+.13],y,beat.contact),look:[x,.10,z],held:h=>t<at?railPiece(h):null})}{t>=at&&<Track x={x} z={z}/>}
   {t>=at&&t<at+.40&&flecks(y,smooth(t,at,at+.40),'#a79985',id+'-grit')}</group>;};return <>
   {sideTracks(-13,22)}{sideTracks(11,3)}{seat(-1.7,9,'narrator',1.08,'viewer')}{seat(-1.7,10,'vale',1.74,'lead')}</>; },
 },
 {cue: '5.03', zone:'track', look:day,
  from: [-3.06,2.62,-6.59],
  to: [-2.69,2.36,-6.68],
  target:[-.90,.75,-10.53],targetTo:[-.89,.71,-10.66],fov:63,subjects:[prop('return',[0,.48,0],[.58,.68,.61])],
  note: 'See the return ride from behind, then the narrator steps out onto the ballast and sets a spare on the outbound rail.',
  stage: (t)=>{const exit=actionBeat(t,1.61,{strike:.41,recover:.22}),seat=actionBeat(t,1.98,{windup:.17,strike:.23,recover:.34});
    const b=traverse([-1.70,.07,-9.61],[-1.70,.07,-10.94],t,-.13,.83).position;
    const p:V=[-1.70+.99*exit.drive,b[1]+.16*(1-exit.drive)+jump(exit.drive,.16),b[2]+.07-.17*exit.drive];
    const h=lerp([-.32,1.01,-11.04],[0,.32,-11.03],seat.contact);
    return <>{sideTracks(-13,17)}{cart(b,t,{id:'return',yaw:Math.PI})}
     <group position={b} userData={{movingPlatform:true}}>{actor({id:'narrator',p:[p[0]-b[0],p[1]-b[1],p[2]-b[2]],time:t,face:'smile',yaw:Math.PI+(1.12-Math.PI)*exit.drive,sit:1-exit.drive,airborne:t>1.20&&t<1.61,
       crouch:.83*seat.contact,look:[.02-b[0],.45-b[1],-11.03-b[2]],hand:t<1.61?[p[0]-b[0]+.35,p[1]-b[1]+.68,p[2]-b[2]-.25]:[h[0]-b[0],h[1]-b[1],h[2]-b[2]],
       held:k=>t>=1.61&&t<1.98?cart(add(k,[0,-.13,0]),t,{id:'carried-cart',scale:.53+.47*seat.drive}):null})}</group>
     {t>=1.98&&cart(mark(-11.03),t,{shake:.65*seat.contact})}
    </>; },
 },
 {cue: '5.visit',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.08, 1.8, 4.27],
  to: [.32, 1.59, 4.04],
  target: [.15, .97, .77], fov:73, subjects:[torso('new2'),torso('vale')],
  note: "Vale set a second cart down. His brother took it.",
  stage: t=>townBeat('cart','visit',t),
 },
 {cue: '5.04', zone:'track', look:day,
  from: [1.67,2.07,-7.18],
  to: [1.26,1.81,-6.31],
  target:[-.27,.92,-10.94],targetTo:[-.12,.91,-8.69],fov:64,subjects:[rider],
  note: 'A newcomer boards the waiting cart and rolls away; a second empty cart remains right where the first one used to be.',
  stage: (t)=>{const board=actionBeat(t,1.17,{windup:.22,strike:.34,recover:.25}),b=traverse(mark(-11.03),mark(-8.53),t,1.32,3.01).position;return <>
   {sideTracks(-13,17)}{cart([-1.7,.07,-10.94],t,{id:'spare'})}{cart(b,t,{driver:'new',boarding:board.drive,shake:.51*board.contact})}</>; },
 },
 ]
}, {
 '4.reason':{cut:1.39,reverse:{from:[1.95,1.30,3.03],to:[1.81,1.23,2.51],target:[.82,.90,.75],subjects:[prop('spare-chair',[0,.51,0],[.58,.60,.55])],fov:68,stillReason:'camera-reveal',note:'Cut from his brother walking away to the empty chair and the disconnected screen.'}},
 '5.visit':{cut:1.49,reverse:{from:[1.20,1.45,-3.70],to:[1.47,1.56,-3.61],target:[.02,.94,-.62],targetTo:[-.05,.92,-.91],subjects:[torso('new2')],fov:63,stillReason:'camera-reveal',note:'Front of the cart as Remy catches the rail and rides past; match the opening’s empty seat to a real rider.'}},
 '2.01':{cut:1.59,reverse:{from:[1.70,1.49,-5.75],to:[1.99,1.58,-3.73],target:[.59,1.02,-8.17],targetTo:[.53,1.02,-6.58],fov:60,note:'See Vale look down the length of the line as he chooses to walk instead of taking the cart.'},opening:{from:[2.76,1.62,-12.53],to:[2.45,1.42,-11.58],target:[.62,1.04,-9.65],targetTo:[.60,1.03,-8.38],fov:59,ease:'linear',note:'Track down the rail beside Vale; the empty cart is left behind as he walks into the distance.'}},
 '2.03':{cut:1.37,reverse:{from:[-2.49,1.45,4.82],to:[-2.46,1.43,4.00],target:[.02,.67,2.62],targetTo:[-.24,.79,2.39],fov:63,note:'Reverse on the jolt and hold Vale crossing into the shot with the spare rail.'}},
 '3.03':{cut:1.46,reverse:{from:[.81,1.41,-6.04],to:[.43,1.33,-6.25],target:[-.62,.99,-10.55],targetTo:[-.62,1.01,-9.91],fov:62,note:'Turn the lonely rain wide into a face reaction: Alex looks for a light at the end of the track and finds only rain.'},opening:{from:[1.95,1.64,-7.88],to:[-.89,1.73,-8.22],target:[-.56,1.04,-10.92],targetTo:[-.57,1.13,-10.95],fov:64,note:'Slide across the wet rail to reveal how much empty track stands between the narrator and town.'}},
 '5.02':{cut:1.46,reverse:{from:[-3.96,2.05,7.04],to:[-3.38,1.65,7.81],target:[-1.28,.70,9.43],targetTo:[-1.35,.67,9.45],fov:63,subjects:[vale],note:'Cross to the second builder as his matching rail clicks into place.'}},
 '2.02':{cut:1.32,reverse:{from:[.69,2.02,4.22],to:[.30,1.51,4.00],target:[-.19,.71,1.97],targetTo:[-.26,.66,1.98],fov:60,note:'Get the narrator’s face above the bare gap when he pulls the rail clear.'}},
 '3.01':{cut:1.53,reverse:{from:[-1.82,1.28,1.61],to:[-1.27,1.67,1.66],target:[.24,.51,-.72],targetTo:[.27,.37,-.82],fov:60,note:'Cut down to mattress height for the blast and its leftover boards, then match cut to spawn.'}},
 '4.03':{cut:1.49,opening:{to:[3.0,2.0,9.36],targetTo:[.83,1.0,6.96]},reverse:{from:[-2.64,1.86,3.78],to:[-2.03,1.80,3.20],target:[.54,1.02,6.98],targetTo:[.73,1.01,5.73],fov:65,note:'Reverse to the person still walking, so Vale’s glance and the passing cart read in depth.'}},
 '2.04':{cut:1.46,reverse:{from:[-1.68,1.60,16.14],to:[-1.41,1.56,16.88],target:[-.38,1.09,12.53],targetTo:[-.48,1.08,13.19],fov:62,note:'The laugh is a two-person choice: see Alex brush off Vale’s route and follow Finn into town.'}},
 '5.03':{cut:1.46,reverse:{from:[1.62,1.34,-7.87],to:[1.20,1.36,-8.12],target:[-.45,.65,-10.99],targetTo:[-.24,.67,-10.97],fov:62,subjects:[narrator],note:'Cut from arriving at spawn to setting the spare cart on the other rail, mirroring Vale’s old routine.'}},
 '5.04':{cut:1.42,opening:{targetTo:[-.19,.96,-10.87]},reverse:{from:[-.95,1.45,-6.84],to:[-.80,1.48,-5.53],target:[.03,1.02,-9.97],targetTo:[.01,1.05,-8.43],fov:62,note:'Reverse as the newcomer rolls away; leave the rail behind the cart visible instead of holding on boarding.'}},
}));
