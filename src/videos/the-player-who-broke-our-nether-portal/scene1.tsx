import {Block, Glow, Vox, type StoryShot} from '../../engine';
import {actor, add, flecks, jump, lerp, move, prop, pt, smooth, torso, view, type V} from '../../serverlore-batch/common';
import {accent, compressedImpact} from '../../serverlore-batch/performance';
const day='overworld-golden',dark='overworld-night';
const ivo=torso('ivo'),narr=torso('narrator'),portal=prop('portal',[0,1.34,0],[1.44,2.11,.45]);
const slab=(p:V,key='rock',size:V=[.53,.31,.53])=><Vox key={key} kind="cobble" position={p} size={size} tint="#9a9590" />;
const rock=(p:V)=>slab(p,'rock',[.39,.37,.37]);
const face=[0,0,-.70] as V;
function arch(p:V,t:number,lit=1){return <group key="portal" position={p}>
 {[0,1,2,3,4].map(i=>[-1,1].map(j=><Vox key={`${i}${j}`} kind="obsidian" position={[j*.98,.32+i*.55,0]} size={[.50,.55,.56]} />))}
 {[0,4].map(i=><Vox key={i} kind="obsidian" position={[0,.32+i*.55,0]} size={[1.51,.55,.56]}/>) }
 {lit>.02&&<>
  <Block position={[0,1.42,0]} size={[1.46,1.75,.09]} color="#7538b2" emissive="#b55aff" emissiveIntensity={.56} opacity={.77*lit} />
  {[0,1,2,3,4,5,6].map(i=>{const d=(t*.83+i*.137)%1;return <Block key={i} position={[Math.sin(i*5.1)*.58,.55+d*1.74,.064]} size={[.14+(i%3)*.12,.06+(i%4)*.092,.04]} color={i%2?'#dfa0ff':'#581d9b'} opacity={lit*.58} />})}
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
const close=(p:number,t:number,z=-1.02)=>{
 const dip=accent(p,.07,.32,.74), tip=smooth(p,.07,.35)*(1-smooth(p,.52,.81));
 const h=lerp([-.59,.94,-.25],[-.23,.83,-.60],smooth(p,.06,.31));
 const down=smooth(p,.31,.56),lit=1-smooth(p,.34,.42);
 return <>{arch([0,0,z],t,lit)}
  {actor({id:'ivo',p:[-.78,0,-.05],time:t,style:'lead',face:'brave',yaw:2.47,look:[0,.52,z+.22],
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
function build(t:number,p:number,roof=true){const progress=smooth(p,0,.88);return <>
  {Array.from({length:8},(_,i)=>{
    const z=.8+i*.90,q=smooth(progress,.04+i*.07,.19+i*.085),y=.68*(1-q);
    return <group key={i} position={[0,0,z]}>
      <Vox kind="cobble" position={[0,-.20+y,.0]} size={[2.62,.42,.91]} tint="#7c7574"/>
      {roof&&[-1,1].map(side=><Vox key={side} kind="stoneBrick" tint="#8d7772" position={[side*1.26,1.11+y,0]} size={[.22,2.27,.91]}/>)}
      {roof&&<Vox kind="cobble" position={[0,2.36+1.14*(1-q),0]} size={[2.75,.23,.92]} tint="#957a6d"/>}
    </group>;
  })}
  {stair()}
 </>}
import {storyScene,type Timing} from '../../engine';
import clock from './timing.json';
export const timing=clock as Timing;
const delta=(a:V,b:V):V=>[b[0]-a[0],0,b[2]-a[2]];

export const scene1=storyScene(timing,{
 id:'scene1',title:"The Player Who Broke Our Nether Portal",shots:[
 {cue: '1.01', zone:'green', look:day,
  from: add(pt(-.31,-.62,1.29),[1.60,1.45,3.92]),
  to: add(pt(-.31,-.62,1.29),add([1.60,1.45,3.92],[-.20,-.085,-.19])),
  target: pt(-.31,-.62,1.29), fov:62, subjects:[portal],
  note: 'The violet doorway is already lit. Ivo tips the bucket and the purple field disappears.',
  stage: (t,{p})=>((p:number,t:number)=>close(p,t))(p,t),
 },
 {cue: '1.02', zone:'green', look:day,
  from: add(pt(-.25,-.29,1.11),[-2.24,1.22,3.18]),
  to: add(pt(-.25,-.29,1.11),add([-2.24,1.22,3.18],[-.20,-.085,-.19])),
  target: pt(-.25,-.29,1.11), fov:61, subjects:[ivo],
  note: 'Reverse to the watching player as Ivo’s water hits the base and the frame goes dark.',
  stage: (t,{p})=>((p:number,t:number)=><>{close(p,t*.9)}{actor({id:'narrator',p:[.64,0,.11],time:t,face:'wow',yaw:-1.03,look:[-.45,1.19,-.39],hand:[.20,1.03,-.15]})}</>)(p,t),
 },
 {cue: '1.03', zone:'green', look:day,
  from: add(pt(.78,1.05,.93),[1.78,1.46,3.77]),
  to: add(pt(.27,-.09,.99),add([1.78,1.46,3.77],[-.20,-.085,-.19])),
  target: pt(.78,1.05,.93), targetTo:pt(.27,-.09,.99), fov:63, subjects:[ivo],
  note: 'Ivo grabs a rough cobblestone block and runs away from the broken portal.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([1.75,0,1.66],[.28,0,-.45],p,.05,.91);return <>{arch([0,0,-1.02],t,0)}{actor({id:'ivo',p:w.position,walk:w,time:t,style:'lead',face:'brave',look:[.05,1.26,-3.32],hand:add(w.position,[.12,.91,-.35]),held:h=>rock(h)})}</>})(p,t),
 },
 {cue: '1.04', zone:'green', look:day,
  from: add(pt(.26,.32,1.00),[2.12,1.1,3.06]),
  to: add(pt(.09,-.52,.96),add([2.12,1.1,3.06],[-.20,-.085,-.19])),
  target: pt(.26,.32,1.00), targetTo:pt(.09,-.52,.96), fov:61, subjects:[narr],
  note: 'From behind his shoulder, the narrator rushes into the relit opening before Ivo returns.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.38,0,1.18],[.04,0,-.91],p,0,.93);return <>{arch([0,0,-1.02],t,1)}{actor({id:'narrator',p:w.position,walk:w,time:t,face:'brave',run:true,look:[.04,1.23,-1.18]})}</>})(p,t),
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
  from: add(pt(.37,.83,.89),[-2.23,1.15,3.15]),
  to: add(pt(.37,.83,.89),add([-2.23,1.15,3.15],[-.20,-.085,-.19])),
  target: pt(.37,.83,.89), fov:61, subjects:[narr],
  note: 'From behind the corner he leans down, then works his way back a half-step without jumping.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.33,0,.87],[-.14,0,.46],p,.12,.86);return <>{archCliff(t)}{edge()}{actor({id:'narrator',p:w.position,walk:w,time:t,face:'fear',crouch:.82,yaw:w.moving?w.rotationY:.24,look:[.26,-.95,1.69]})}</>})(p,t),
 },
 {cue: '2.04', zone:'cliff', look:dark,
  from: add(pt(-.47,1.25,.44),[1.77,1.66,2.97]),
  to: add(pt(-.47,1.25,.44),add([1.77,1.66,2.97],[-.20,-.085,-.19])),
  target: pt(-.47,1.25,.44), fov:58, subjects:[prop('rock',[0,0,0],[.39,.37,.37])],
  note: 'A block rises in a hand from below the narrating player’s boot and locks onto the lip.',
  stage: (t,{p})=>((p:number,t:number)=>{const m=smooth(p,.20,.73),h=lerp([-.79,.27,1.70],[-.28,.05,1.29],m);return <>{archCliff(t)}{edge()}{actor({id:'ivo',p:[-.90,-.96,1.79],style:'lead',time:t,look:[.21,.56,.67],hand:h})}{rock(h)}{actor({id:'narrator',p:[.32,0,.66],time:t,face:'wow',crouch:.59,look:[-.37,.23,1.39]})}</>})(p,t),
 },
 {cue: '3.01', zone:'cliff', look:dark,
  from: add(pt(.56,.64,.99),[1.76,1.45,3.46]),
  to: add(pt(.56,.64,.99),add([1.76,1.45,3.46],[-.20,-.085,-.19])),
  target: pt(.56,.64,.99), fov:62, subjects:[prop('ledge',[0,0,0],[.68,.36,.63])], stillReason:"camera-reveal",
  note: 'Earlier: a ghast fireball crosses the tiny landing; the outer block breaks loose.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.08,.57),f=smooth(p,.57,.97);return <>{archCliff(t)}{edge()}{p<.98&&<group position={[.79+.24*f,-.20-1.58*f,1.04+f*.57]} rotation={[f*1.21,f*.51,f*2.1]}>{slab([0,0,0],'oldslab',[.60,.42,.73])}</group>}{p<.58&&spark(lerp([2.57,2.98,5.88],[.88,.17,1.15],q),q)}{p>.555&&flecks([.79,.03,1.19],smooth(p,.555,.91),'#a0877b')} {ghast([1.44,2.87,5.65],t,Math.PI)}</>})(p,t),
 },
 {cue: '3.02', zone:'green', look:day,
  from: add(pt(-.31,-.49,1.08),[2.03,1.32,3.65]),
  to: add(pt(-.31,-.49,1.08),add([2.03,1.32,3.65],[-.20,-.085,-.19])),
  target: pt(-.31,-.49,1.08), fov:60, subjects:[ivo],
  note: 'Back in the overworld, Ivo extinguishes the link so nobody else can step onto the wrecked landing.',
  stage: (t,{p})=>((p:number,t:number)=>close(p,t))(p,t),
 },
 {cue: '3.03', zone:'green', look:day,
  from: add(pt(.26,-.51,1.03),[-2.32,1.12,3.17]),
  to: add(pt(.55,.99,.99),add([-2.32,1.12,3.17],[-.20,-.085,-.19])),
  target: pt(.26,-.51,1.03), targetTo:pt(.55,.99,.99), fov:59, subjects:[ivo],
  note: 'Ivo checks the dark portal, then turns away with a load of stone rather than relighting it.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.20,0,-.03],[.66,0,1.43],p,.16,.89);return <>{arch([0,0,-1.02],t,0)}{actor({id:'ivo',p:w.position,walk:w,time:t,style:'lead',face:'brave',look:[3.46,1.3,2.41],held:h=>rock(h)})}</>})(p,t),
 },
 {cue: '3.04', zone:'cliff', look:dark,
  from: add(pt(-2.08,3.60,-.77),[3.25,2.19,3.74]),
  to: add(pt(-1.82,2.62,-.24),add([3.25,2.19,3.74],[-.20,-.085,-.19])),
  target: pt(-2.08,3.60,-.77), targetTo:pt(-1.82,2.62,-.24), fov:64, subjects:[ivo],
  note: 'From behind the cliff path, Ivo climbs the staggered cobble steps after taking the long route around.',
  stage: (t,{p})=>((p:number,t:number)=>{const a=[-2.01,-1.99,4.22] as V,b=[-1.62,-.91,2.22] as V;const w=move(a,b,p,.08,.94);return <>{archCliff(t)}{edge()}{stair()}{actor({id:'ivo',p:w.position,walk:w,time:t,style:'lead',face:'brave',look:[.13,.76,-.21],held:h=>rock(h)})}</>})(p,t),
 },
 {cue: '4.01', zone:'cliff', look:dark,
  from: add(pt(-1.48,1.37,-.30),[-2.28,2.32,3.62]),
  to: add(pt(-1.48,1.37,-.30),add([-2.28,2.32,3.62],[-.20,-.085,-.19])),
  target: pt(-1.48,1.37,-.30), fov:62, subjects:[ivo], stillReason:"camera-reveal",
  note: 'Over the narrator’s shoulder, the rough steps continue down the cliff face behind Ivo.',
  stage: (t,{p})=>((p:number,t:number)=><>{archCliff(t)}{edge()}{stair()}{actor({id:'ivo',p:[-1.09,-.67,1.74],style:'lead',face:'brave',time:t,crouch:.74*(1-smooth(p,.13,.73)),look:[-.28,.21,1.35],hand:[-.47,-.12,1.40]})}{actor({id:'narrator',p:[.32,0,.76],face:'wow',time:t,crouch:.67,look:[-1.71,-1.16,2.42]})}</>)(p,t),
 },
 {cue: '4.02', zone:'cliff', look:dark,
  from: add(pt(2.57,6.12,2.31),[-.45,1.73,3.91]),
  to: add(pt(-.44,1.24,.30),add([-.45,1.73,3.91],[-.20,-.085,-.19])),
  target: pt(2.57,6.12,2.31), targetTo:pt(-.44,1.24,.30), fov:64, subjects:[prop('spark',[0,0,0],[.37,.32,.33])],
  note: 'The ghast’s fireball streaks in and knocks the new cobblestone back out.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.10,.68);return <>{archCliff(t)}{edge()}{stair()}{ghast([2.76,2.51,6.72],t,Math.PI+.23)}{spark(lerp([2.61,2.4,6.27],[-.42,.09,1.23],q),q)}{q<.89&&slab([-.42,-.13,1.26],'lastblock')}{q>.84&&flecks([-.42,.07,1.26],smooth(p,.52,1),'#8b7c72')}</>})(p,t),
 },
 {cue: '4.03', zone:'cliff', look:dark,
  from: add(pt(-.19,.89,.87),[-2.34,1.42,3.31]),
  to: add(pt(-.19,.89,.87),add([-2.34,1.42,3.31],[-.20,-.085,-.19])),
  target: pt(-.19,.89,.87), fov:62, subjects:[narr,ivo],
  note: 'Ivo staggers back one step. The narrator catches his arm and sets the support block down at their feet.',
  stage: (t,{p})=>((p:number,t:number)=>{const t1=smooth(p,.17,.78),w=move([-.48,0,1.04],[-.43,0,.57],p,.09,.66);return <>{archCliff(t)}{edge()}{stair()}{actor({id:'ivo',p:w.position,walk:w,time:t,style:'lead',face:'fear',look:[0,1.26,.31],hand:[.05,1.05,.86]})}{actor({id:'narrator',p:[.24,0,.63],time:t,face:'brave',yaw:-1.0,crouch:.49*t1,look:[-.16,.83,1.28],other:[-.18,.92,.92],hand:[.12,.44,1.30],held:h=>t1<.77?rock(h):null})}{t1>=.77&&slab([.12,-.15,1.37])}</>})(p,t),
 },
 {cue: '4.04', zone:'cliff', look:dark,
  from: add(pt(.02,1.27,.86),[2.06,1.81,3.07]),
  to: add(pt(.02,1.27,.86),add([2.06,1.81,3.07],[-.20,-.085,-.19])),
  target: pt(.02,1.27,.86), fov:64, subjects:[narr,ivo],
  note: 'Both kneel and place paired blocks edge to edge. The rescuers are finally building together.',
  stage: (t,{p})=>((p:number,t:number)=>{const b=smooth(p,.23,.76);return <>{archCliff(t)}{edge()}{stair()}{actor({id:'narrator',p:[.45,0,.84],time:t,face:'brave',yaw:-.48,crouch:.74*b,hand:[.32,.52,1.37]})}{actor({id:'ivo',p:[-.62,0,.63],time:t,style:'lead',face:'brave',yaw:.21,crouch:.72*b,hand:[-.30,.56,1.29]})}{slab([.29,.52*(1-b)-.15,1.27],'pairA')}{slab([-.26,.55*(1-b)-.15,1.28],'pairB')}</>})(p,t),
 },
 {cue: '5.01', zone:'cliff', look:dark,
  from: add(pt(.13,2.85,1.18),[3.54,3.11,4.16]),
  to: add(pt(.15,3.89,1.15),add([3.54,3.11,4.16],[-.20,-.085,-.19])),
  target: pt(.13,2.85,1.18), targetTo:pt(.15,3.89,1.15), fov:62, subjects:[ivo],
  note: 'A long angle watches the roof and two side walls meet above the widening path.',
  stage: (t,{p})=>((p:number,t:number)=><>{archCliff(t)}{edge()}{build(t,p)}{actor({id:'ivo',p:[0,0,1.42],walk:move([.18,0,.28],[.18,0,3.90],p,.09,.94),time:t,style:'lead',run:true,look:[0,1.27,6.6]})}</>)(p,t),
 },
 {cue: '5.02', zone:'green', look:day,
  from: add(pt(-.26,-.61,1.18),[-1.83,1.26,3.75]),
  to: add(pt(-.26,-.61,1.18),add([-1.83,1.26,3.75],[-.20,-.085,-.19])),
  target: pt(-.26,-.61,1.18), fov:64, subjects:[ivo,portal],
  note: 'From behind his elbow, Ivo relights the frame himself only after the passage is finished.',
  stage: (t,{p})=>((p:number,t:number)=>{const q=smooth(p,.24,.69);return <>{arch([0,0,-1.02],t,q)}{actor({id:'ivo',p:[-.66,0,-.25],time:t,style:'lead',face:'smile',yaw:2.5,look:[-.27,.63,-.81],hand:lerp([-.49,1.17,-.31],[-.21,.63,-.57],q)})}{p>.22&&flecks([-.24,.62,-.79],smooth(p,.21,.87),'#f3a54e')}</>})(p,t),
 },
 {cue: '5.03', zone:'cliff', look:dark,
  from: add(pt(.03,1.91,1.04),[.54,.56,3.63]),
  to: add(pt(.11,3.84,1.04),add([.54,.56,3.63],[-.20,-.085,-.19])),
  target: pt(.03,1.91,1.04), targetTo:pt(.11,3.84,1.04), fov:61, subjects:[torso('new')],
  note: 'The new player emerges already in frame and runs toward us without slowing to check the floor.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.12,0,.22],[.16,0,3.94],p,0,.95);return <>{archCliff(t)}{edge()}{build(t,1)}{actor({id:'new',p:w.position,walk:w,time:t,style:'new',face:'smile',run:true,look:[0,1.42,6.39]})}</>})(p,t),
 },
 {cue: '5.04', zone:'cliff', look:dark,
  from: add(pt(.15,3.62,1.07),[.24,.47,3.92]),
  to: add(pt(.17,6.33,1.12),add([.24,.47,3.92],[-.20,-.085,-.19])),
  target: pt(.15,3.62,1.07), targetTo:pt(.17,6.33,1.12), fov:64, subjects:[torso('new')],
  note: 'Track backward through the finished passage as the newcomer runs straight out the far end.',
  stage: (t,{p})=>((p:number,t:number)=>{const w=move([.16,0,3.51],[.17,0,6.98],p,0,.96);return <>{archCliff(t)}{edge()}{build(t,1)}{actor({id:'new',p:w.position,walk:w,time:t,style:'new',face:'smile',run:true,look:[0,1.47,8.09]})}</>})(p,t),
 },
 ]
});
