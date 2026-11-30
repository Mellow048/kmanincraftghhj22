import {Bed, Block, Torch, Vox, type StoryShot} from '../../engine';
import {Creeper} from '../../../Topics/InThisTown';
import {Rain} from '../../../Topics/InThisTown/endertown';
import {actor, add, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';
import {Track} from './world';
import {accent, compressedImpact} from '../../serverlore-batch/performance';
const dusk='overworld-golden',night='overworld-night',day='overworld-day';
const narrator=torso('narrator'),vale=torso('vale'),vehicle=prop('cart',[0,.48,0],[.69,.68,.63]),rider=prop('cart',[0,1.00,0],[.53,1.08,.63]);
const mark=(z:number)=>[0,.07,z] as V;
function cart(at:V,t:number,options:{id?:string;driver?:string;shake?:number;yaw?:number}={}){
 const {id='cart',driver,shake=0,yaw=0}=options;
 return <group key={id} position={at} userData={{movingPlatform:true}} rotation={[.022*shake,yaw,.030*shake]}>
 {[-1,1].map(s=><group key={s}>
   <Block position={[s*.44,.23,0]} size={[.113,.42,.99]} color={s<0?'#8e9ba6':'#71818f'} metalness={.28}/>
   <Block position={[s*.44,.45,0]} size={[.152,.068,1.00]} color="#b5c2c4"/>
   <Block position={[0,.24,s*.46]} size={[.88,.43,.12]} color="#778691"/>
   <Block position={[0,.46,s*.46]} size={[.99,.07,.13]} color="#bac8c8"/>
   {[-1,1].map(j=><Block key={j} position={[s*.33,.017,j*.31]} size={[.148,.16,.152]} color="#333943"/>)}
 </group>)}
 <Block position={[0,.10,0]} size={[.94,.14,1.0]} color="#4c5b68"/>
 {driver&&actor({id:'rider',p:[0,.16,-.07],effort:.26+shake*.21,recoil:Math.max(0,-shake)*.52,bank:-shake*.08,style:driver,sit:1,time:t,face:'wow',hand:[.43,.76,.38],other:[-.37,.74,.37],look:[0,1.3,2.2]})}
 </group>;
}
const we=(p:V,t:number,k=1)=><Rain center={add(p,[0,1.48,0])} t={t} area={[8.3,11]} count={29} k={k}/>;
function railPiece(pos:V){return <group position={pos} rotation={[0,.12,.16]}><Vox kind="planks" size={[.47,.045,.45]} tint="#ad7450"/>{[-1,1].map(s=><Block key={s} position={[s*.13,.06,0]} size={[.045,.047,.47]} color="#aab8bc"/>)}</group>}
const transfer=(from:number,to:number,p:number)=>mark(from+(to-from)*smooth(p,.02,.96));
function fixing(p:number,t:number,put:boolean){
  const contact=put?.58:.40, locked=put?p>=contact:p<contact;
  const near:V=[-.05,.12,2.02], high:V=[-.29,.86,1.84], wind:V=[-.38,.99,1.69];
  const crouch=.80*accent(p,.05,.45,.88), after=smooth(p,contact,.84);
  const h=p<contact?lerp(put?high:wind,near,smooth(p,.08,contact)):lerp(near,high,after);
  return <>
    {locked&&<Track z={2}/>}
    {actor({id:put?'vale':'narrator',p:[-.62,0,1.74],time:t,style:put?'lead':'viewer',crouch,yaw:1.22,
      face:put?'calm':'brave',look:[0,.28,2],effort:accent(p,.2,contact,contact+.17),
      recoil:accent(p,contact-.025,contact+.04,contact+.18),hand:h,other:add(h,[-.19,.01,-.10]),
      held:h=>locked?null:railPiece(h)})}
    {p>contact&&flecks([.03,.06,2],smooth(p,contact,contact+.24),'#a79881','rail-grit')}
  </>;
}
import {storyScene,type Timing} from '../../engine';
import clock from './timing.json';
export const timing=clock as Timing;
const delta=(a:V,b:V):V=>[b[0]-a[0],0,b[2]-a[2]];

export const scene1=storyScene(timing,{
 id:'scene1',title:"The Player Who Left an Empty Minecart at Spawn",shots:[
 {cue: '1.01', zone:'track', look:dusk,
  from: add(pt(.02,-9.27,.55),[-1.85,1.30,3.43]),
  to: add(pt(0,-11.50,.61),[-2.26,.59,2.63]),
  target: pt(.02,-9.27,.55), targetTo:pt(0,-11.50,.61), fov:61, subjects:[vehicle],
  note: 'The empty minecart rolls into the world-spawn stop with no one in it.',
  stage: (t,{p})=>((p:number,t:number)=>cart(mark(-9.1-2.45*compressedImpact(p,-.15,.76,1)),t,{shake:.27*Math.sin(t*17)+accent(p,.67,.77,.93)}))(p,t),
 },
 {cue: '1.02', zone:'track', look:day,
  from: add(pt(-.27,1.99,.68),[1.87,2.15,2.73]),
  to: add(pt(-.27,1.99,.68),add([1.87,2.15,2.73],[-.20,-.085,-.19])),
  target: pt(-.27,1.99,.68), fov:58, subjects:[vale],
  note: 'Vale kneels and snaps the missing rail back over the bare gravel.',
  stage: (t,{p})=>((p:number,t:number)=>fixing(p,t,true))(p,t),
 },
 {cue: '1.03', zone:'track', look:night,
  from: add(pt(.12,-11.52,.44),[-2.42,1.45,-3.28]),
  to: add(pt(.12,-11.52,.44),add([-2.42,1.45,-3.28],[-.20,-.085,-.19])),
  target: pt(.12,-11.52,.44), fov:57, subjects:[vehicle], stillReason:"camera-reveal",
  note: 'A wider angle reveals that the cart is sitting alone under the rain.',
  stage: (t,{p})=>((p:number,t:number)=><>{cart(mark(-11.58),t)}{we(mark(-11.0),t)}</>)(p,t),
 },
 {cue: '1.04', zone:'track', look:dusk,
  from: add(pt(-.58,-9.77,1.0),[1.68,1.01,3.94]),
  to: add(pt(-.58,-9.77,1.0),add([1.68,1.01,3.94],[-.20,-.085,-.19])),
  target: pt(-.58,-9.77,1.0), fov:60, subjects:[narrator],
  note: 'From behind the questioner, Vale keeps his hand by the empty cart, not answering.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.53,0,-10.2],time:t,walk:move([-.60,0,-9.35],[-.72,0,-10.41],p,.07,.68),look:[.66,1.4,-11.1],hand:[-.17,1.19,-10.29]})}{actor({id:'vale',p:[.55,0,-11.06],time:t,style:'lead',yaw:.16,look:[-.67,1.16,-10.39]})}{cart(mark(-12.05),t)}</>)(p,t),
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
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.43,0,11.8],time:t,walk:move([-.65,0,10.61],[-.64,0,13.28],p,.10,.94),face:'smile',look:[.87,1.28,12.62]})}{actor({id:'pal',p:[.65,0,12.7],time:t,style:'friend',face:'smile',yaw:-.48})}</>)(p,t),
 },
 {cue: '3.01', zone:'bed', look:night,
  from: add(pt(.19,-.70,.76),[1.66,1.63,3.44]),
  to: add(pt(.19,-.70,.76),add([1.66,1.63,3.44],[-.20,-.085,-.19])),
  target: pt(.19,-.70,.76), fov:56, subjects:[prop('blast',[0,0,0],[.94,.59,.89])], stillReason:"camera-reveal",
  note: 'A creeper flashes beside the red bed; the blanket and boards break apart.',
  stage: (t,{p})=>((p:number,_t:number)=>{const burst=smooth(p,.48,.99);return <>{burst===0&&<Bed position={[.45,0,-.94]} blanket="#b0534a" width={.98} length={1.85}/>}{p<.53&&<Creeper key="creeper" position={[-.52,0,-.53]} fuse={smooth(p,.03,.50)}/>} {p>=.49&&flecks([.22,.54,-.67],burst,'#c66455','splinter')}{p>=.49&&flecks([.09,.62,-.80],burst,'#dbb486','boards')}<group key="blast" position={[.22,.54+.80*burst,-.67]}/></>})(p,t),
 },
 {cue: '3.02', zone:'track', look:night,
  from: add(pt(-.53,-11.02,1.08),[-2.00,1.22,3.38]),
  to: add(pt(-.53,-11.02,1.08),add([-2.00,1.22,3.38],[-.20,-.085,-.19])),
  target: pt(-.53,-11.02,1.08), fov:57, subjects:[narrator],
  note: 'Cut to the same player popping back at spawn and looking down at empty hands.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.59,.64*(1-smooth(p,.03,.48)),-11.26],time:t,face:'wow',crouch:.67*jump(smooth(p,.11,.83),1),yaw:.18,hand:[-.13,.99,-10.91],look:[-.15,1.1,-10.8]})}{we(mark(-11.0),t)}</>)(p,t),
 },
 {cue: '3.03', zone:'track', look:night,
  from: add(pt(-.61,-10.5,.93),[-2.03,.79,3.84]),
  to: add(pt(-.62,-9.94,1.01),add([-2.03,.79,3.84],[-.20,-.085,-.19])),
  target: pt(-.61,-10.5,.93), targetTo:pt(-.62,-9.94,1.01), fov:57, subjects:[narrator],
  note: 'Rain cuts between the trees and the shivering narrator takes two steps into the empty track.',
  stage: (t,{p})=>((p:number,t:number)=><>{actor({id:'narrator',p:[-.58,0,-10.41],walk:move([-.58,0,-11.08],[-.69,0,-9.86],p,.11,.89),time:t,face:'fear',look:[.12,1.7,-2.8]})}{we(mark(-10.1),t)}</>)(p,t),
 },
 {cue: '3.04', zone:'track', look:night,
  from: add(pt(.02,-11.20,.50),[2.20,1.51,2.97]),
  to: add(pt(.02,-11.20,.50),add([2.20,1.51,2.97],[-.20,-.085,-.19])),
  target: pt(.02,-11.20,.50), fov:58, subjects:[vehicle], stillReason:"camera-reveal",
  note: 'That same empty cart is waiting. See the narrator touch the metal rim.',
  stage: (t,{p})=>((p:number,t:number)=><>{cart(mark(-11.33),t)}{actor({id:'narrator',p:[-.48,0,-10.16],time:t,face:'wow',crouch:.54*smooth(p,.12,.68),yaw:2.44,effort:.41*smooth(p,.12,.72),hand:lerp([-.28,1.10,-10.45],[-.07,.53,-10.9],smooth(p,.16,.65)),look:[.0,.7,-11.32]})}{we(mark(-11.3),t)}</>)(p,t),
 },
 {cue: '4.01', zone:'track', look:night,
  from: add(pt(0,.16,.98),[1.77,1.15,3.86]),
  to: add(pt(0,3.65,.98),add([1.77,1.15,3.86],[-.20,-.085,-.19])),
  target: pt(0,.16,.98), targetTo:pt(0,3.65,.98), fov:61, subjects:[rider],
  note: 'Track in front of the moving cart; the replaced rail passes underneath its wheels.',
  stage: (t,{p})=>((p:number,t:number)=><><Track z={2}/>{cart(transfer(.19,3.67,p),t,{driver:'viewer',shake:Math.sin(t*16)})}{we(transfer(.19,3.67,p),t)}</>)(p,t),
 },
 {cue: '4.02', zone:'track', look:night,
  from: add(pt(.36,3.2,.74),[-1.97,1.51,3.46]),
  to: add(pt(.23,4.5,.87),add([-1.97,1.51,3.46],[-.20,-.085,-.19])),
  target: pt(.36,3.2,.74), targetTo:pt(.23,4.5,.87), fov:62, subjects:[rider],
  note: 'The patched section has a lantern. It comes forward in the rain as the cart clears it.',
  stage: (t,{p})=>((p:number,t:number)=><><Track z={2}/><Torch position={[.99,.62,3.37]} light={3}/><Vox kind="log" position={[.99,.3,3.37]} size={[.24,.6,.23]}/>{cart(transfer(1.85,4.82,p),t,{driver:'viewer',shake:Math.sin(t*15)})}{we(mark(3.6),t)}</>)(p,t),
 },
 {cue: '4.03', zone:'track', look:night,
  from: add(pt(.81,7.90,1.04),[2.17,1.13,3.94]),
  to: add(pt(.72,5.99,1.02),add([2.17,1.13,3.94],[-.20,-.085,-.19])),
  target: pt(.81,7.90,1.04), targetTo:pt(.72,5.99,1.02), fov:62, subjects:[vale],
  note: 'Cut to the view from behind the passing cart: Vale is on foot in the rain, walking the other way.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.80,0,8.05],[.84,0,5.57],p,.06,.93);return <>{actor({id:'vale',p:w.position,walk:w,time:t,style:'lead',look:[0,1.36,6.03]})}{we(mark(6.7),t)}</>})(p,t),
 },
 {cue: '4.04', zone:'track', look:night,
  from: add(pt(.28,5.91,.90),[-2.32,1.01,-3.54]),
  to: add(pt(.3,5.02,.84),add([-2.32,1.01,-3.54],[-.20,-.085,-.19])),
  target: pt(.28,5.91,.90), targetTo:pt(.3,5.02,.84), fov:61, subjects:[vale],
  note: 'See his hand on the spare cart. He’s pushing it back to spawn before the next player needs it.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.57,0,7.13],[.58,0,4.92],p,.05,.90);return <>{cart([.0,.07,w.position[2]-.79],t)}{actor({id:'vale',p:w.position,walk:w,time:t,style:'lead',face:'brave',hand:[.31,.55,w.position[2]-.43],look:[0,.78,w.position[2]-.83],effort:.60,bank:-.07,other:[.30,.55,w.position[2]-.49]})}{we(mark(6.4),t)}</>})(p,t),
 },
 {cue: '5.01', zone:'track', look:dusk,
  from: add(pt(.20,12.75,.93),[.86,1.69,3.46]),
  to: add(pt(.13,13.18,.96),add([.86,1.69,3.46],[-.20,-.085,-.19])),
  target: pt(.20,12.75,.93), targetTo:pt(.13,13.18,.96), fov:59, subjects:[rider],
  note: 'The narrator brakes at the town platform, looking back along the rail instead of leaving.',
  stage: (t,{p})=>((p:number,t:number)=>cart(transfer(12.05,13.38,p),t,{driver:'viewer',shake:Math.sin(t*9)*(1-p)}))(p,t),
 },
 {cue: '5.02', zone:'track', look:day,
  from: add(pt(-1.24,9.04,.73),[1.88,2.01,4.25]),
  to: add(pt(-.95,9.75,.78),add([1.88,2.01,4.25],[-.20,-.085,-.19])),
  target: pt(-1.24,9.04,.73), targetTo:pt(-.95,9.75,.78), fov:62, subjects:[narrator],
  note: 'From behind the rail builders, two tracks grow side by side.',
  stage: (t,{p})=>((p:number,t:number)=><>{[-1.91,-.05].map((x,i)=><group key={i}>{Array.from({length:5},(_,j)=><group key={j} position={[0,.49*(1-smooth(p,.06+j*.082,.32+j*.12)),0]}><Track x={x} z={7+j} powered={j%2===0}/></group>)}</group>)}{actor({id:'narrator',p:[-1.25,0,7.7],walk:move([-1.25,0,7.8],[-1.23,0,9.47],p,.07,.92),time:t,hand:[-1.65,.39,9.58],look:[-1.92,.11,9.3]})}{actor({id:'pal',p:[.78,0,8.94],time:t,style:'friend',crouch:smooth(p,.19,.73)*.68,hand:[.34,.46,8.84]})}</>)(p,t),
 },
 {cue: '5.03', zone:'track', look:day,
  from: add(pt(-.81,-10.38,.64),[-2.26,1.44,3.58]),
  to: add(pt(-.81,-10.38,.64),add([-2.26,1.44,3.58],[-.20,-.085,-.19])),
  target: pt(-.81,-10.38,.64), fov:61, subjects:[vehicle],
  note: 'From behind the narrator, the return cart settles on one rail; the narrator sets a fresh cart on the other.',
  stage: (t,{p})=>((p:number,t:number)=><>{[-12,-11,-10,-9].map(z=><Track key={z} z={z} x={-1.7}/>)}{cart([-1.70,.07,-10.94+.72*(1-smooth(p,.10,.76))],t,{id:'return'})}{cart([0,.07+.50*(1-smooth(p,.10,.65)),-11.31],t)}{actor({id:'narrator',p:[-.62,0,-10.74],time:t,crouch:.61*smooth(p,.06,.70),yaw:2.33,hand:[-.16,.43,-11.03]})}</>)(p,t),
 },
 {cue: '5.04', zone:'track', look:day,
  from: add(pt(-.05,-10.65,.97),[1.87,1.05,3.57]),
  to: add(pt(-.47,-10.59,.99),add([1.87,1.05,3.57],[-.20,-.085,-.19])),
  target: pt(-.05,-10.65,.97), targetTo:pt(-.47,-10.59,.99), fov:60, subjects:[torso('new')],
  note: 'A new player walks into the same empty patch of grass, sees the waiting cart and reaches for the rim.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([-.69,0,-12.20],[-.71,0,-10.23],p,.08,.94);return <>{[-12,-11,-10,-9].map(z=><Track key={z} z={z} x={-1.7}/>)}{cart([-1.7,.07,-11.45],t,{id:'spare'})}{cart(mark(-10.41),t)}{actor({id:'new',p:w.position,walk:w,time:t,style:'new',face:'smile',look:[0,.71,-10.47]})}</>})(p,t),
 },
 ]
});
