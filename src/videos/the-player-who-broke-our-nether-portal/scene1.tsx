import {roomBeat,townBeat} from '../../serverlore-batch/lore';
import {actionBeat, Block, Glow, Torch, Vox, getPose, plantForGrip, type Pose, traverse, type StoryShot} from '../../engine';
import {clamp, directedCoverage, actor, add, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';
import {accent, compressedImpact} from '../../serverlore-batch/performance';
const day='overworld-golden',dark='nether-cavern';
const ivo=torso('ivo'),narr=torso('narrator'),portal=prop('portal',[0,1.34,0],[1.44,2.11,.45]);
const slab=(p:V,key='rock',size:V=[.53,.31,.53])=><Vox key={key} kind="cobble" position={p} size={size} tint="#9a9590" />;
const rock=(p:V)=>slab(p,'rock',[.39,.37,.37]);
const face=[0,0,-.70] as V;
function arch(p:V,t:number,lit=1){return <group key="portal" position={p}>
 {[0,1,2,3,4].map(i=>[-1,1].map(j=><Vox key={`${i}${j}`} kind="obsidian" position={[j*.98,.32+i*.55,0]} size={[.50,.55,.56]} />))}
 {[0,4].map(i=><Vox key={i} kind="obsidian" position={[0,.32+i*.55,0]} size={[1.46,.55,.56]}/>) }
 {lit>.02&&<>
  <Block position={[0,1.42,0]} size={[1.46,1.75,.09]} color="#7538b2" emissive="#b55aff" emissiveIntensity={.56} opacity={.77*lit} />
  {[0,1,2,3,4,5,6].map(i=>{const d=(t*.83+i*.137)%1;return <Block key={i} position={[Math.sin(i*5.1)*.58,.55+d*1.74,.064+i*.003]} size={[.14+(i%3)*.12,.06+(i%4)*.092,.04]} color={i%2?'#dfa0ff':'#581d9b'} opacity={lit*.58} />})}
  <pointLight position={[0,1.32,.51]} intensity={lit*6.5} color="#c183ff" distance={5.1} />
 </>}
 </group>}
function bucket(p:V,k:number){return <group position={p} rotation={[k*.82,0,-.34-k*.33]}>
 <Block position={[0,-.09,0]} size={[.25,.22,.22]} color="#939ba1" metalness={.36}/>
 <Block position={[0,.026,0]} size={[.20,.028,.176]} color="#488cc4" />
 <Block position={[.12,.03,0]} size={[.04,.21,.045]} color="#c9ced2"/>
 <Block position={[-.12,.03,0]} size={[.04,.21,.045]} color="#c9ced2"/>
 <Block position={[0,.128,0]} size={[.25,.04,.04]} color="#c9ced2"/>
 </group>}
const edge=([x,y,z]:V=[0,0,0])=> <group key="ledge" position={[x,y,z]}>
 <Vox kind="basalt" position={[0,-.24,-.25]} size={[2.62,.48,2.17]}/>
 <Vox kind="stoneBrick" position={[-.48,-.13,1.05]} size={[.74,.26,.48]} tint="#816d65"/>
 </group>;
const close=(p:number,t:number,z=-1.02,fromNether=false)=>{
 const dip=accent(p,.07,.32,.74), tip=smooth(p,.07,.35)*(1-smooth(p,.52,.81));
 const h=lerp([-.59,.94,-.25],[-.23,.83,-.60],smooth(p,.06,.31));
 const down=smooth(p,.31,.56),lit=1-smooth(p,.34,.42);
 const retreat=fromNether?traverse([-.50,0,-.73],[-.78,0,-.05],t,-.04,.67):undefined;
 const turn=retreat?retreat.rotationY+Math.atan2(Math.sin(2.47-retreat.rotationY),Math.cos(2.47-retreat.rotationY))*smooth(t,.66,1.02):2.47;
 return <>{arch([0,0,z],t,lit)}
  {actor({id:'ivo',p:[-.78,0,-.05],walk:retreat,time:t,style:'lead',face:'brave',yaw:turn,look:[0,.52,z+.22],
   effort:.59*dip,crouch:.31*dip,hand:h,held:h=>bucket(h,tip)})}
  {p>.27&&p<.59&&[0,1,2,3].map((i)=>{const q=smooth(p,.27+i*.024,.40+i*.037);
    return <Block key={i} position={lerp([-.16,.73,-.67],[-.19+i*.08,.10,z+.30],q)}
     size={[.09,.13,.09]} color="#63bada" opacity={.82*(1-down*.69)}/>;})}
   {p>.38&&p<.82&&flecks([-.21,.19,z+.30],smooth(p,.38,.82),'#8bd7e4')}
 </>;
};
function brace(p:number,t:number,o:{start?:V;end?:V;id?:string;look?:V;face?:'fear'|'brave'|'wow';crouch?:number;style?:string;hand?:V}={}){
 const a=o.start??[.21,0,-.02],b=o.end??[.25,0,.88],w=move(a,b,p,-.10,.60), stumble=accent(p,.36,.60,.83);
 return actor({id:o.id??'narrator',p:a,walk:w,time:t,style:o.style,yaw:w.rotationY+.12*smooth(p,.49,.80),look:o.look??lerp([.34,1.21,2.26],[.41,-1.1,2.02],smooth(p,.40,.65)),face:o.face??'fear',run:true,crouch:(o.crouch??.78)*smooth(p,.43,.72),recoil:stumble,bank:-.16*stumble,hand:o.hand?lerp(add(w.position,[.23,.72,.21]),o.hand,smooth(p,.36,.57)):undefined,other:add(w.position,[-.29-.25*stumble,1-.18*stumble,.15])});
}
function ghast(p:V,t:number,yaw=0){return <group key="ghast" position={p} rotation={[0,yaw,0]}>
 <Vox kind="wool" position={[0,0,0]} size={[1.55,1.59,1.46]} tint="#ded0ce"/>
 {[-1,1].map(s=><Block key={s} position={[s*.36,.04,.738]} size={[.24,.094,.021]} color="#a94752"/>)}
 <Block position={[.02,-.34,.738]} size={[.33,.25,.023]} color="#875259" />
 {[0,1,2,3,4,5,6,7,8].map(i=><Vox key={i} kind="wool" position={[(i%3-1)*.43,-1.17,(Math.floor(i/3)-1)*.43]} rotation={[.12*Math.sin(t*5+i),0,.17*Math.cos(t*4.7+i)]} size={[.15,.74+(i%3)*.17,.14]} tint="#cfc1c3"/>)}
 </group>}
const spark=(p:V,k:number)=> <group key="spark" position={p} rotation={[k*6,k*5,k*3]}><Vox kind="magma" size={[.32,.32,.32]}/><Block position={[0,0,0]} size={[.37,.28,.26]} opacity={.8} color="#ff7831" emissive="#ff5424" emissiveIntensity={.76}/></group>;
function stair(take=5){return Array.from({length:take},(_,i)=><Vox key={`stair${i}`} kind="cobble" position={[-1.72-(i%2)*.36,-.31-i*.46,1.33+i*.69]} size={[1.08,.54,1.02]} tint="#a18477" />)}
function archCliff(t:number,lit=1){return arch(face,t,lit)}
const workStep=()=> <Vox kind="cobble" position={[-1.08,-1.19,1.78]} size={[.78,.56,.76]} tint="#a18477"/>;
function spanSections(t:number){return Array.from({length:8},(_,i)=>{
 const z=1.28+i*.90,at=.14+i*.225;
 return <group key={i}>
  {t>=at&&<Vox kind="cobble" position={[0,-.196,z]} size={[2.62,.42,.90]} tint="#7c7574"/>}
  {t>=at+.23&&[-1,1].map(x=><Vox key={x} kind="stoneBrick" tint="#8d7772" position={[x*1.26,1.11,z]} size={[.22,2.27,.90]}/>)}
  {t>=at+.48&&<Vox kind="cobble" position={[0,2.36,z]} size={[2.75,.23,.90]} tint="#957a6d"/>}
  {t>=at+.48&&t<=at+.66&&flecks([.72,2.48,z],smooth(t,at+.48,at+.66),'#af9c82','lock')}
 </group>;
});}
import {storyScene,type Timing} from '../../engine';
import clock from './timing.json';
export const timing=clock as Timing;
const delta=(a:V,b:V):V=>[b[0]-a[0],0,b[2]-a[2]];


const scorch=[-.42,.075,1.23] as V;
const blockChip=(t:number,at:number,p:V,key:string)=>{
 const u=smooth(t,at,at+.56);
 return <group position={add(p,[.18*u,-1.48*u*u,.62*u])} rotation={[u*2.1,u*1.8,u]}>{slab([0,0,0],key)}</group>;
};
function finalSpan(){return <>{spanSections(3)}{stair()}{workStep()}
 <Vox kind="basalt" position={[0,-.35,9.42]} size={[3.37,.70,4.61]}/>
 <Torch position={[-.85,.88,7.53]} light={2.4}/><Torch position={[.86,.88,7.53]} light={2.4}/>
 </>;}
const mouth:V=[0,0,-1.02];
function ignition(t:number){
 const fire=actionBeat(t,.55,{windup:.14,strike:.12,recover:.24});
 const rise=smooth(t,.56,.72);
 const step=traverse([.42,0,.03],[.42,0,.43],t,.72,.90);
 return <>{arch(mouth,t,rise)}
  {actor({id:'narrator',p:step.position,walk:step,time:t,face:'smile',yaw:t<.74?-2.58:0,crouch:.56-.31*rise,
   look:[-.13,.69,-.76],hand:lerp(lerp([.16,.94,-.28],[.12,.70,-.74],fire.drive),add(step.position,[-.26,.83,-.18]),smooth(t,.63,.82)),held:h=><group position={h}>
   <Block size={[.13,.11,.19]} color="#4e5157"/><Block position={[.036,.014,.08]} size={[.15,.078,.06]} color="#b4adb1"/>
  </group>})}
  {t>.53&&t<.82&&flecks([.10,.63,-.73],smooth(t,.53,.82),'#ffcb66','ignition')}
 </>;
}
function tackle(t:number){
 const shut=.83, drive=actionBeat(t,shut,{windup:.25,strike:.11,recover:.25});
 const w=traverse([-1.77,0,.52],[-.70,0,-.05],t,-.10,.58);
 const recoil=actionBeat(t,.81,{strike:.12,recover:.24});
 const h=lerp(add(w.position,[.19,.93,-.21]),[-.28,.92,-.69],drive.drive);
 return <>{arch(mouth,t,1-smooth(t,shut,shut+.11))}
  {actor({id:'ivo',nameTag:t<1.01?undefined:false,p:w.position,walk:w,time:t,style:'lead',run:true,face:'brave',yaw:2.27+.31*smooth(t,.30,.61),look:[-.28,.57,-.76],
    effort:.66*drive.contact,hand:h,held:k=>bucket(k,drive.drive*(1-drive.settle))})}
  {actor({id:'narrator',p:[.42,0,.43],time:t,yaw:-2.36+1.55*smooth(t,.22,.56),face:t>.66?'wow':'smile',
    look:lerp([-.12,1.05,-.81],[-.63,1.39,-.06],smooth(t,.15,.52)),recoil:recoil.contact,
    other:lerp([.38,.87,.41],[.49,1.23,.12],recoil.contact)})}
  {t>.68&&t<1.11&&Array.from({length:8},(_,i)=>{
    const q=smooth(t,.69+i*.010,.98+i*.014);
    return <Block key={i} position={lerp([-.25,.88,-.69],[-.40+.105*i,.16,-.785+(i%3)*.09],q)} size={[.045,.11,.047]} color="#6fd2ff" opacity={.87-.45*q}/>;
  })}
  {t>.83&&t<1.20&&flecks([-.21,.53,-.71],smooth(t,.83,1.20),'#d0b0f0','shutdown')}
 </>;
}
const carryMark:V=[1.63,.53,.76], carryYaw=1.19;
const liftPose:Pose={...getPose('crouch',0),bodyPitch:.70};
const liftRoot=plantForGrip(liftPose,carryYaw,1,carryMark,.02,[.90,0,.16]);
const stack=(grip:V)=>{const p=add(grip,[0,-.24,0]);return <>{rock(p)}{slab(add(p,[.025,.335,-.032]),'stack-top',[.35,.30,.34])}</>;};
function takeStone(t:number){
 const hit=.43, up=smooth(t,hit+.04,.78), lean=smooth(t,.12,hit)*(1-up);
 const step=traverse(liftRoot,[3.86,0,-.63],t,.89,1.74);
 const hand=lerp(lerp(add(liftRoot,[.32,.72,-.31]),carryMark,smooth(t,.13,hit)),add(step.position,[.31,.94,-.25]),up);
 return <>{arch(mouth,t,0)}
  <Vox kind="planks" position={[1.65,.06,.78]} size={[.71,.09,.92]} tint="#916a49" />
  {t<hit&&stack(carryMark)}
  {actor({id:'ivo',p:step.position,walk:step,time:t,run:true,style:'lead',face:'brave',
   yaw:carryYaw+1.15*smooth(t,.75,1.04),look:lerp(carryMark,[3.95,1.11,-.62],up),
   hand,contactPose:{pose:liftPose,weight:lean},held:k=>t>=hit?stack(k):null})}
 </>;
}
export const scene1=storyScene(timing,directedCoverage(timing,'1.01',{
 id:'scene1',title:"The Player Who Broke Our Nether Portal",shots:[
 {cue:'1.01',
  zone:'green',look:day,
  from:[-.95,1.38,2.68],
  to:[-1.01,1.37,2.50],
  target:[.06,1.34,-.96],targetTo:[-.035,1.25,-.86],fov:63,subjects:[portal],stillReason:"held-beat",
  note:'Hook: tight on the flint and the violet wall that flashes into existence. Cut to the interruption before the glow settles.',
  stage:t=>ignition(t),
 },
 {cue:'1.01',
  cut: 0.90,
  zone:'green',look:day,
  from:[2.92,1.62,-.25],
  to:[2.81,1.57,-.31],
  target:[-.66,1.04,.10],fov:62,subjects:[ivo],
  note:'Front-side angle on Ivo sprinting in and throwing water through the lit doorway. The narrator recoils.',
  stage:t=>tackle(t),
 },
 {cue:'1.01',
  cut: 1.91,
  zone:'green',look:day,
  from:[-2.22,1.34,1.75],
  to:[-2.06,1.37,1.66],
  target:[.42,1.07,.40],fov:58,subjects:[narr],stillReason:"held-beat",
  note:'The magic light is gone: hold on the front of the narrator for his reaction before cutting to what Ivo actually wants.',
  stage:t=>tackle(t+1.01),
 },
 {cue:'1.03',
  zone:'green',look:day,
  from:[.16,1.31,3.85],
  to:[.31,1.24,3.53],
  target:[.91,.83,.78],fov:63,subjects:[ivo],
  note:'Stack from the pallet: Ivo plants, grips the bottom and lifts both real blocks without a spawn.',
  stage:t=>takeStone(t),
 },
 {cue:'1.03',
  cut: 0.93,
  zone:'green',look:day,
  from:[5.84,1.70,2.16],
  to:[6.79,1.58,2.01],
  target:[1.84,1.01,.39],targetTo:[4.04,1.02,-.62],ease:"outCubic",fov:63,subjects:[ivo],
  note:'Whip to the lane where Ivo sprints off with his blocks; the empty tray remains at left.',
  stage:t=>takeStone(t+.93),
 },
 {cue: '1.tag',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('guard1'),torso('ivo')],
  note: "The town put Ivo\u2019s name on the griefing board.",
  stage: t=>townBeat('portal','label',t),
 },
 {cue: '1.cost',
  zone:'lore-yard', look:'overworld-golden',
  from: [0.32, 1.74, 3.75],
  to: [0.22, 1.63, 3.55],
  target: [0.08, 0.96, 0.12], fov:68, subjects:[torso('guard1'),torso('ivo')],
  note: "Then Rowan took away his building supplies.",
  stage: t=>townBeat('portal','cost',t),
 },
 {cue:'1.04',
  zone:'green',look:day,
  from:[-2.72,1.89,-1.64],
  to:[-2.67,1.79,-1.51],
  target:[.25,1.10,.74],targetTo:[.07,1.08,-.25],fov:65,subjects:[narr],
  note:'Front-quarter: the narrator sees the lane clear, makes his choice, and runs at the relit frame.',
  stage:t=>{const w=traverse([.38,0,1.18],[.04,0,-.60],t,.52,1.25);return <>{arch(mouth,t,1)}{actor({id:'narrator',p:w.position,walk:w,time:t,face:'brave',run:true,look:lerp([3.1,1.3,-.47],[.04,1.13,-1.32],smooth(t,.2,.46))})}</>},
 },
 {cue:'1.04',
  cut: 1.24,
  zone:'green',look:day,
  from:[-1.44,1.45,-4.60],
  to:[-1.25,1.41,-4.67],
  target:[.00,1.29,-1.05],fov:60,subjects:[portal],stillReason:"camera-reveal",
  note:'At the other side of the doorway: one short upward spring crosses the purple threshold, then the portal is empty.',
  stage:t=>{const w=traverse([.04,0,-.57],[.04,0,-1.63],t,-.03,.43);const leap=smooth(t,.01,.42);return <>{arch(mouth,t,1)}{t<.45&&actor({id:'narrator',p:w.position,walk:{...w,position:add(w.position,[0,jump(leap,.38),0])},time:t,face:'wow',run:true,airborne:true,look:[.08,.79,-2.1]})}</>},
 },
 {cue: '2.01', zone:'cliff', look:dark,
  from: add(pt(.32,.43,.94),[1.79,1.45,3.26]),
  to: add(pt(.36,.69,.81),add([1.79,1.45,3.26],[-.20,-.085,-.19])),
  target: pt(.32,.43,.94), targetTo:pt(.36,.69,.81), fov:59, subjects:[narr],
  note: 'Front three-quarter on the arrival: he freezes at the uneven lip, one boot sticking out over the drop.',
  stage: (t,{p})=>((p:number,t:number)=><>{archCliff(t)}{edge()}{brace(p,t,{start:[.23,0,-.40],end:[.34,0,.82],crouch:.47,hand:[.72,1.01,1.05]})}</>)(p,t),
 },
 {cue: '2.02', zone:'cliff', look:dark,
  from: add(pt(.18,.55,.34),[-.68,3.59,2.74]),
  to: add(pt(.30,.65,.20),add([-.68,3.59,2.74],[-.20,-.085,-.19])),
  target: pt(.18,.55,.34), targetTo:pt(.30,.65,.20), fov:58, subjects:[torso('narrator',[0,.55,0],[.47,.54,.45])], stillReason:"camera-reveal",
  note: 'Drop the view over his shoulder to the bare basalt lip and the lava far underneath.',
  stage: (t,{p})=>((p:number,t:number)=><>{archCliff(t)}{edge()}{actor({id:'narrator',p:[.36,0,.79],time:t,face:'wow',crouch:.84*smooth(p,.05,.74),look:[.32,-1.42,2.26],hand:[.55,.84,1.06]})}</>)(p,t),
 },
 {cue: '2.03', zone:'cliff', look:dark,
  from: [-2.21,1.58,3.11],
  to: [-2.61,1.46,2.72],
  target:[.30,.75,.84],targetTo:[.09,.77,.63],fov:60,subjects:[narr],
  note: 'The narrator tests a step, tilts toward the drop, and retreats toward the nearest interior corner.',
  stage: (t)=>{const slip=actionBeat(t,.62,{strike:.14,recover:.32});const w=traverse([.33,0,.86],[-.14,0,.46],t,.76,1.44);
   return <>{archCliff(t)}{edge()}{actor({id:'narrator',p:w.position,walk:w,time:t,face:'fear',yaw:w.rotationY+(w.rotationY<0?1:-1)*2.18*smooth(t,1.44,1.76),crouch:.65+.21*slip.contact,bank:.14*slip.contact,
     recoil:.74*slip.contact,look:[.26,-.93,1.63],other:add(w.position,[-.38,.91,.21])})}
    {t>.61&&t<1.18&&flecks([.61,-.027,1.05],smooth(t,.61,1.18),'#9e7467','slip-dust')}</>; },
 },
 {cue: '2.04', zone:'cliff', look:dark,
  from: [2.71,1.94,3.47],
  to: [2.35,1.25,3.32],
  target:[-.29,.37,1.38],targetTo:[-.38,.25,1.36],fov:59,subjects:[ivo],
  note: 'Ivo raises a block into the empty spot below the narrator’s boot and the narrator shifts forward as it catches.',
  stage: (t)=>{const insert=actionBeat(t,1.43,{windup:.26,strike:.17,recover:.37});const h=lerp([-.86,-.29,1.82],[-.46,.18,1.25],insert.contact);
    return <>{archCliff(t)}{edge()}{stair()}{workStep()}
    {actor({id:'ivo',nameTag:false,p:[-.89,-.91,1.79],yaw:.77,style:'lead',time:t,crouch:.39*(1-insert.drive),look:[.21,.56,.67],hand:h,held:k=>t<1.43?rock(k):null})}
    {t>=1.43&&slab([-.42,-.13,1.26],'lastblock')}
    {actor({id:'narrator',p:[.32,0,.66],time:t,face:'wow',crouch:.78-.22*insert.drive,look:[-.37,.23,1.39],other:[-.12,.93,.67]})}
    {t>=1.43&&t<1.85&&flecks(scorch,smooth(t,1.43,1.85),'#a19387','support-dust')}
   </>; },
 },
 {cue: '3.01', zone:'cliff', look:dark,
  from: add(pt(.56,.64,.99),[1.76,1.45,3.46]),
  to: add(pt(.56,.64,.99),add([1.76,1.45,3.46],[-.20,-.085,-.19])),
  target: pt(.56,.64,.99), fov:62, subjects:[prop('ledge',[0,0,0],[.68,.36,.63])], stillReason:"camera-reveal",
  note: 'Earlier: a ghast fireball crosses the tiny landing; the outer block breaks loose.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=clamp((p-.36)/.21),f=clamp((p-.57)/.26);return <>{archCliff(t)}{edge()}{p<.83&&<group position={[.79+.24*f,-.20-2.12*f*f,1.04+f*.57]} rotation={[f*1.21,f*.51,f*2.1]}>{slab([0,0,0],'oldslab',[.60,.42,.73])}</group>}{p<.58&&spark(lerp([2.57,2.98,5.88],[.88,.17,1.15],q),q)}{p>.555&&flecks([.79,.03,1.19],smooth(p,.555,.91),'#a0877b')} {ghast([1.44,2.87,5.65],t,Math.PI)}</>})(p,t),
 },
 {cue: '3.02', zone:'green', look:day,
  from: add(pt(-.31,-.49,1.08),[2.03,1.32,3.65]),
  to: add(pt(-.31,-.49,1.08),add([2.03,1.32,3.65],[-.20,-.085,-.19])),
  target: pt(-.31,-.49,1.08), fov:60, subjects:[ivo],
  note: 'Back in the overworld, Ivo extinguishes the link so nobody else can step onto the wrecked landing.',
  stage: (t,{p})=>close(p,t,-1.02,true),
 },
 {cue: '3.home',
  zone:'lore-room', look:'warm-room',
  from: [1.93, 1.95, 3.78],
  to: [1.6, 1.83, 3.62],
  target: [-0.25, 0.99, 1.08], fov:71, subjects:[torso('ivo')],
  note: "Establish the real desk and the person who has been missing.",
  stage: t=>roomBeat('portal','home',t),
 },
 {cue: '3.photo',
  zone:'lore-room', look:'warm-room',
  from: [-2.9, 1.62, 2.35],
  to: [-2.51, 1.62, 1.76],
  target: [0.4, 1.01, 0.83], stillReason:'camera-reveal', fov:69, subjects:[torso('ivo')],
  note: "Show the evidence with the player\u2019s hands in the frame.",
  stage: t=>roomBeat('portal','photo',t),
 },
 {cue: '3.reason',
  zone:'lore-room', look:'warm-room',
  from: [-2.72, 1.61, 1.36],
  to: [-2.41, 1.44, 0.74],
  target: [0.28, 1.03, 0.71], stillReason:'camera-reveal', fov:69, subjects:[torso('ivo')],
  note: "Hold on the shared space and the detail that explains the habit.",
  stage: t=>roomBeat('portal','reason',t),
 },
 {cue: '3.04', zone:'cliff', look:dark,
  from: add(pt(-2.08,3.60,-.77),[3.26,2.48,3.65]),
  to: add(pt(-1.82,2.62,-.24),[2.11,2.31,4.36]),
  target: pt(-2.08,3.60,-.77), targetTo:pt(-1.82,2.62,-.24),fov:64,subjects:[ivo],
  note: 'Follow Ivo from behind as he climbs the last three stone risers rather than sliding up a ramp.',
  stage: (t)=>{const w=traverse([-1.91,-1.99,4.22],[-1.90,-.91,2.22],t,-.07,2.22);const z=w.position[2];
   const lifted=-1.99+.46*smooth(4.22-z,.07,.40)+.46*smooth(4.22-z,.68,1.02)+.16*smooth(4.22-z,1.37,1.72);
   return <>{archCliff(t)}{edge()}{stair()}{actor({id:'ivo',p:[w.position[0],lifted,z],walk:{...w,position:[w.position[0],lifted,z]},
    time:t,style:'lead',face:'brave',look:[.13,.76,-.21],effort:.29,hand:[-1.52,lifted+.77,z-.31],held:k=>rock(k)})}</>; },
 },
 {cue: '4.01', zone:'cliff', look:dark,
  from: [-3.66,2.40,5.02],
  to: [-2.89,1.58,4.62],
  target:[-1.29,.15,1.66],targetTo:[-1.18,.29,1.69],fov:63,subjects:[ivo],stillReason:"camera-reveal",
  note: 'From down the cliff path, see the staggered steps connect to Ivo and the block he just set.',
  stage: (t)=>{const check=actionBeat(t,.62,{strike:.15,recover:.40});return <>
   {archCliff(t)}{edge()}{stair()}{slab([-.42,-.13,1.26],'lastblock')}
   {actor({id:'ivo',p:[-1.10,-.67,1.74],yaw:.3,style:'lead',time:t,crouch:.57-.31*check.drive,
    look:[-.42,.12,1.28],hand:lerp([-.51,-.12,1.40],[-.58,.27,1.56],check.drive)})}
   {actor({id:'narrator',p:[.32,0,.76],face:'wow',yaw:-.75,time:t,crouch:.58-.27*check.drive,look:[-1.71,-1.16,2.42]})}
  </>; },
 },
 {cue: '4.02', zone:'cliff', look:dark,
  from: [1.22,3.08,2.87],
  to: [1.34,3.18,3.03],
  target:[2.58,2.24,5.77],targetTo:[2.58,2.23,5.68],ease:"linear",fov:67,subjects:[prop('blast-track',[0,0,0],[.30,.30,.30])],
  note: 'See the ghast’s face and the charged fireball first, then track the shot as it crosses the lava.',
  stage: (t)=>{const hit=1.51, charge=smooth(t,.12,.90), speed=clamp((t-.90)/(hit-.90));
    const path=lerp([2.61,2.18+.14*(1-charge),5.89-.30*charge],scorch,speed);return <>
    {archCliff(t)}{edge()}{stair()}{ghast([2.76,2.51,6.72],t,Math.PI+.23)}
    <group key="blast-track" position={path}/>{t<hit&&spark(path,t)}
    {t<hit?slab([-.42,-.13,1.26],'lastblock'):t<hit+.57&&blockChip(t,hit,[-.42,-.13,1.26],'lost-block')}
    {t>=hit&&t<hit+.43&&<><Glow position={scorch} color="#ff8c51" size={1.4} opacity={.73*(1-smooth(t,hit,hit+.43))}/>
      {flecks(scorch,smooth(t,hit,hit+.43),'#a88c79')}</>}
   </>; },
 },
 {cue: '4.03', zone:'cliff', look:dark,
  from: [-2.68,2.46,4.19],
  to: [-2.58,1.92,4.34],
  target:[-.15,.88,.85],targetTo:[-.12,.73,1.01],fov:62,subjects:[narr,ivo],
  note: 'Ivo loses his footing, the narrator steadies him, and the two turn back to the ledge instead of retreating.',
  stage: (t)=>{const w=traverse([-.50,0,1.03],[-.46,0,.53],t,-.07,.63);const catchBeat=actionBeat(t,.59,{strike:.19,recover:.35});const seat=actionBeat(t,1.78,{windup:.19,strike:.22,recover:.34});return <>
     {archCliff(t)}{edge()}{stair()}
     {actor({id:'ivo',nameTag:false,p:w.position,walk:w,time:t,style:'lead',face:'fear',look:[.19,1.21,.74],bank:-.23*catchBeat.contact,recoil:.63*catchBeat.contact,hand:[-.11,1.01,.78]})}
     {actor({id:'narrator',p:[.24,0,.64],time:t,face:'brave',yaw:-.78,crouch:.67*seat.contact,look:[-.11,.67,1.24],
       other:lerp([.10,.67,.87],[-.13,1.04,.76],catchBeat.contact),hand:lerp([.32,.88,1.04],[.19,.41,1.31],seat.contact),held:k=>t<1.78?rock(k):null})}
     {t>=1.78&&slab([.16,-.15,1.37],'support-base')}
   </>; },
 },
 {cue: '4.04', zone:'cliff', look:dark,
  from: [2.61,2.27,4.24],
  to: [1.46,2.13,4.23],
  target:[-.05,.77,1.20],targetTo:[-.01,.64,1.44],fov:63,subjects:[narr,ivo],
  note: 'Now both work on the same ledge: one block snaps in, then the other closes the remaining gap.',
  stage: (t)=>{const place=(id:string,style:string,p:V,h:V,b:V,at:number,yaw:number)=>{const seat=actionBeat(t,at,{strike:.16,recover:.29});return <group key={id+'-work'}>
   {actor({id,style,p,time:t,yaw,face:'brave',crouch:.77*seat.contact,look:b,hand:lerp(h,add(b,[0,.39,0]),seat.contact),held:k=>t<at?rock(k):null})}
   {t>=at&&slab(b,id+'-block')}{t>at&&t<at+.32&&flecks(add(b,[0,.13,0]),smooth(t,at,at+.32),'#ad9690',id+'-dust')}
  </group>;};return <>{archCliff(t)}{edge()}{stair()}{slab([.16,-.15,1.37],'support-base')}
      {place('narrator','viewer',[.47,0,.72],[.41,.80,.97],[.47,-.13,1.88],.91,-.27)}
      {place('ivo','lead',[-.50,0,.68],[-.32,.83,.98],[-.28,-.13,1.54],1.67,.40)}
    </>; },
 },
 {cue: '4.owner',
  zone:'cliff', look:dark,
  from:[2.08,2.19,3.39],
  to:[1.53,1.81,2.98],
  target:[-.10,1.05,.50], targetTo:[-.02,.97,.96], fov:64, subjects:[torso('owner'),ivo],
  note:'Owner steps through the same portal, brakes on the new slab, then follows Ivo’s eyes to the missing roof.',
  stage:t=>{const q=traverse([-.22,0,-.63],[.00,0,.85],t,.08,.78,.13,.20);const stop=smooth(t,.67,1.06);return <>
   {archCliff(t)}{edge()}{stair()}{slab([.16,-.15,1.37],'support-base')}{slab([-.28,-.13,1.54],'ivo-block')}
   {actor({id:'owner',style:'helper',p:q.position,walk:q,time:t,look:lerp([.0,.35,1.32],[-.47,1.95,2.00],stop),face:'wow',recoil:.41*stop,other:lerp([-.29,.88,.80],[-.49,1.10,.86],stop)})}
   {actor({id:'ivo',style:'lead',p:[-.53,0,.87],yaw:.48,look:[-.47,1.95,2.00],time:t,hand:[-.36,1.48,1.17]})}
   <Vox kind="stone" position={[-.52,1.01,1.90]} size={[.30,2.02,.48]}/><Vox kind="stone" position={[-.23,2.13,1.90]} size={[.88,.26,.48]}/>
  </>},
 },
 {cue: '4.rally',
  zone:'cliff', look:dark,
  from:[1.95,2.22,4.97],
  to:[1.13,1.93,4.69],
  target:[.00,.73,1.42], fov:64, subjects:[torso('guard1'),ivo],
  note:'The town joins the build. Rowan brings a block across the doorway and the stone goes back into Ivo’s hands.',
  stage:t=>{const row=traverse([.47,0,-.40],[.44,0,.89],t,.02,.73,.10,.12);
    const timing=actionBeat(t,1.16,{windup:.26,strike:.15,recover:.25});const pass:V=[.06,.90,1.17];return <>
   {archCliff(t)}{edge()}{stair()}{slab([.16,-.15,1.37],'support-base')}{slab([-.28,-.13,1.54],'ivo-block')}{slab([.47,-.13,1.88],'narrator-block')}
   {actor({id:'guard1',style:'friend',p:row.position,walk:row,time:t,yaw:row.rotationY-.63*smooth(t,.55,.88),hand:lerp(add(row.position,[-.16,.90,.23]),pass,timing.drive),look:[-.47,1.34,.95],held:h=>t<1.16?rock(h):null})}
   {actor({id:'ivo',style:'lead',p:[-.46,0,.91],yaw:1.12,time:t,look:[.43,1.36,.87],hand:lerp([-.27,.78,1.12],pass,timing.contact),held:h=>t>=1.16?rock(h):null})}
   {actor({id:'guard2',style:'helper',p:[.03,0,-.40],time:t,yaw:.13,look:[-.45,1.28,.91],hand:[-.20,.87,-.04],held:h=>rock(h)})}
  </>},
 },
 {cue: '5.01', zone:'cliff', look:dark,
  from: [4.63,3.88,7.16],
  to: [3.81,3.74,10.10],
  target:[.04,1.32,3.27],targetTo:[.11,1.41,5.39],fov:63,subjects:[prop('span',[0,0,0],[.63,.47,.53])],stillReason:"camera-reveal",
  note: 'Wide enough to see the lava, watch the floor carry forward and the roof close over the last open stretch.',
  stage: (t)=><>{archCliff(t)}{edge()}{stair()}{workStep()}<group key="span" position={[.07,.67,3.77]}/>
    {spanSections(t)}<Vox kind="basalt" position={[0,-.35,9.42]} size={[3.37,.70,4.61]}/>
   </>,
 },
 {cue: '5.02', zone:'green', look:day,
  from: add(pt(-.26,-.61,1.18),[-1.83,1.26,3.75]),
  to: add(pt(-.26,-.61,1.18),add([-1.83,1.26,3.75],[-.20,-.085,-.19])),
  target: pt(-.26,-.61,1.18), fov:64, subjects:[ivo,portal],
  note: 'From behind his elbow, Ivo relights the frame himself only after the passage is finished.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.24,.69);return <>{arch([0,0,-1.02],t,q)}{actor({id:'ivo',p:[-.66,0,-.25],time:t,style:'lead',face:'smile',yaw:2.5,look:[-.27,.63,-.81],hand:lerp([-.49,1.17,-.31],[-.21,.63,-.57],q)})}{p>.22&&flecks([-.24,.62,-.79],smooth(p,.21,.87),'#f3a54e')}</>})(p,t),
 },
 {cue: '5.03', zone:'cliff', look:dark,
  from:[.58,1.62,4.39],
  to:[.63,1.65,7.44],
  target:[.10,1.06,1.65],targetTo:[.13,1.08,4.39],ease:"linear",fov:60,subjects:[torso('new')],
  note: 'Match the earlier arrival at the lip: this time a new player runs past that spot without even braking.',
  stage: (t)=>{const w=traverse([.12,0,.11],[.16,0,4.62],t,-.12,3.53);
   return <>{archCliff(t)}{edge()}{finalSpan()}{actor({id:'new',p:w.position,walk:w,time:t,style:'new',face:'smile',run:true,look:[0,1.42,8.39]})}</>; },
 },
 {cue: '5.04', zone:'cliff', look:dark,
  from:[2.92,2.67,10.89],
  to:[2.87,2.43,11.73],
  target:[.10,1.01,6.61],targetTo:[.11,1.03,8.88],fov:63,subjects:[torso('new')],
  note: 'Outside the tunnel, watch the newcomer step onto solid ground as the completed roof stretches back across the lava.',
  stage: (t)=>{const w=traverse([.16,0,5.85],[.20,0,9.37],t,-.18,1.78);
   return <>{archCliff(t)}{edge()}{finalSpan()}{actor({id:'new',p:w.position,walk:w,time:t,style:'new',face:'smile',run:true,look:[.20,1.42,10.85]})}
     <pointLight position={[.82,2.25,9.48]} color="#ffc58a" intensity={6.6} distance={4.2}/></>; },
 },
 ]
}, {
 '4.rally':{cut:1.23,reverse:{from:[-2.38,2.08,3.40],to:[-1.97,1.91,3.66],target:[-.29,.92,1.05],subjects:[ivo],fov:65,stillReason:'camera-reveal',note:'Reverse on the returned stone. Stay with Ivo as he accepts it and turns to the half-built roof.'}},
 '2.02':{cut:1.43,reverse:{from:[1.55,1.88,3.10],to:[1.46,1.63,3.54],target:[.49,.45,.82],targetTo:[.33,.28,.87],fov:64,note:'Show Alex from beyond the edge: lava below and no block beyond his boot.',stillReason:'camera-reveal'},opening:{from:[2.08,2.31,-.77],to:[1.53,1.87,.92],target:[.17,.67,.62],targetTo:[.23,.36,.78],fov:61,note:'Float past the narrator’s shoulder and over the edge to put the lava beneath his boot in the same frame.'}},
 '3.02':{cut:1.38,reverse:{from:[2.53,1.58,.32],to:[2.40,1.52,.44],target:[-.60,.98,-.27],targetTo:[-.50,.90,-.38],fov:62,note:'Match the opening’s shutoff from Ivo’s side, now seeing why he keeps anyone else from jumping.'},opening:{from:[2.44,2.04,2.64],to:[1.87,1.79,2.01],target:[-.45,1.05,-.31],targetTo:[-.46,.69,-.46],fov:57,note:'Back from the portal as Ivo stumbles through, then drop with the bucket as he shuts the link.'}},
 '4.04':{cut:1.30,reverse:{from:[-.64,2.44,4.58],to:[-.16,1.84,3.91],target:[-.03,.73,1.33],targetTo:[-.08,.67,1.54],fov:63,note:'Move to the other side of the landing to reveal Ivo snapping his block beside the narrator’s block.'}},
 '2.03':{cut:1.00,reverse:{from:[1.84,1.57,2.90],to:[1.55,1.67,2.71],target:[.05,.85,.63],targetTo:[-.14,.79,.46],fov:62,note:'Reverse onto the narrator’s face when he jerks away from the lip. Keep space for the hand coming up next.'}},
 '4.01':{cut:1.35,reverse:{from:[1.30,2.96,4.67],to:[.56,2.38,4.49],target:[-.78,.48,1.72],targetTo:[-.98,.37,1.88],fov:63,note:'From above Ivo, uncover the steps leading down toward the lava.'}},
 '5.03':{cut:1.65,reverse:{from:[-.61,1.58,5.29],to:[-.62,1.65,7.30],target:[.13,1.10,2.24],targetTo:[.14,1.10,4.38],fov:58,ease:'linear',note:'Swap to the opposite tunnel wall as the new player crosses the point where the narrator braked.'}},
 '3.01':{cut:1.52,reverse:{from:[1.28,2.14,4.83],to:[.52,1.99,4.27],target:[.67,.47,1.14],targetTo:[.80,.32,1.18],fov:64,note:'Cut from the attacker to the edge it destroys. Follow the slab down toward the lava, not back to the ghast.'}},
 '4.02':{inserts:[{at:.90,angle:{from:[3.48,3.46,5.14],to:[2.19,1.92,3.35],target:[2.61,2.19,5.59],targetTo:[-.40,.11,1.28],fov:65,ease:'linear',note:'Follow the projectile in flight between the ghast and the ledge.'}},{at:1.49,angle:{from:[1.58,2.32,4.10],to:[1.19,1.90,3.81],target:[-.43,.21,1.19],targetTo:[-.26,-.10,1.46],fov:64,note:'The flash gets a new angle on contact so the falling support is visible against the lava.',stillReason:'camera-reveal'}}]},
 '4.03':{cut:1.43,reverse:{from:[2.37,1.93,4.00],to:[1.94,1.72,3.71],target:[.05,.72,.95],targetTo:[.01,.65,1.04],fov:63,note:'Cut from catching Ivo at shoulder height to Alex using his last block under their feet.'}},
 '5.01':{cut:1.55,reverse:{from:[-3.48,2.80,7.67],to:[-3.16,2.52,8.09],target:[.06,1.01,3.74],targetTo:[.06,1.32,3.83],fov:65,note:'After the path forms, show the roof sealing across the open lava; the change makes the next player safe.'}},
}));
