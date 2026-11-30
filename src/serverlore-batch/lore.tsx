import {Block, Glow, Torch, Tree, Vox, Zone, traverse, wordTexture} from '../engine';
import {DeskSetup} from '../../Topics/ServerLore/places';
import {actor, add, flecks, House, jump, lerp, smooth, type V} from './common';

export type LoreFilm='boats'|'cart'|'gold'|'portal';
export type HouseBeat='home'|'photo'|'reason';
export type TownBeat='label'|'cost'|'owner'|'repair'|'loop'|'ritual'|'recognize'|'visit'|'rally';
const lead={boats:'sela',cart:'vale',gold:'nia',portal:'ivo'};
const enemy={boats:'guard1',cart:'guard1',gold:'narrator',portal:'guard1'};
const accusation={boats:['THIEF'],cart:["VALE'S",'ONLY FRIEND'],gold:['WORST','TRADER'],portal:['GRIEFING','IVO']};
function NicknameBoard({film,at}:{film:LoreFilm;at:V}) {
 const rows=accusation[film], width=film==='cart'?.94:1.13;
 return <group position={at}>
  <Vox kind="planks" size={[width,.34,.075]} tint="#b38857" />
  {rows.map((row,i)=><mesh key={row} position={[0,rows.length===1?0:(i===0?.064:-.066),.039]}>
   <planeGeometry args={[Math.min(width-.065,(row.length+.8)*(rows.length===1?.148:.078)),rows.length===1?.185:.127]}/>
   <meshBasicMaterial map={wordTexture(row)} transparent alphaTest={.48} toneMapped={false}/>
  </mesh>)}
 </group>;
}
const angleDelta=(from:number,to:number)=>Math.atan2(Math.sin(to-from),Math.cos(to-from));
const wood='#9c633f';
const chair=(x:number,z:number)=> <group position={[x,0,z]}>
 <Block position={[0,.45,0]} size={[.59,.09,.55]} color="#5b493f"/>
 <Block position={[0,.59,.31]} size={[.58,.35,.08]} color="#654e3e"/>
 {[-.22,.22].flatMap(a=>[-.20,.20].map(b=><Block key={`${a}/${b}`} position={[a,.22,b]} size={[.08,.43,.08]} color="#3a3431"/>))}
</group>;
export function LoreSets({film}:{film:LoreFilm}) {return <>
 <Zone name="lore-room">
  <Block position={[0,-.13,0]} size={[8,.26,9]} color="#634e48"/>
  <Block position={[0,1.58,-2.85]} size={[8,3.20,.22]} color="#9b8382"/>
  <Block position={[-3.9,1.55,0]} size={[.20,3.2,5.70]} color="#7f6768"/>
  <Block position={[3.9,1.55,0]} size={[.20,3.2,5.70]} color="#937a7a"/>
  <Block position={[0,3.17,0]} size={[8,.13,7]} color="#b3978a"/>
  <Block position={[3.77,2.02,-.89]} size={[.06,.95,1.18]} color="#474859"/>
  <Block position={[3.725,2.02,-.89]} size={[.04,.80,1.03]} color="#6c84a2" emissive="#394965" emissiveIntensity={.75}/>
  <Block position={[3.68,2.02,-.89]} size={[.05,.88,.065]} color="#6d5d58"/>
  <Block position={[3.70,1.54,-.89]} size={[.24,.07,1.19]} color="#92776b"/>
  <Block position={[1.87,1.98,-2.721]} size={[1.76,1.40,.055]} color="#313f55" emissive="#172943" emissiveIntensity={.65}/>
  <Block position={[1.87,1.98,-2.68]} size={[.07,1.44,.06]} color="#ab9190"/>
  <Block position={[1.87,1.93,-2.68]} size={[1.82,.07,.06]} color="#ab9190"/>
  <Block position={[1.87,1.26,-2.63]} size={[1.90,.12,.28]} color="#9f8381"/>
  <Block position={[-1.94,.023,.71]} size={[1.74,.046,1.73]} color={film==='boats'?'#86613d':'#536b79'}/>
  <Block position={[-2.63,.37,-1.93]} size={[1.40,.74,.53]} color="#694c42"/>
  {[0,1].map(i=><Block key={i} position={[-2.63,.23+.28*i,-1.65]} size={[1.31,.021,.034]} color="#42332a"/>)}
  <pointLight position={[1.9,2.1,-1.9]} intensity={5.5} distance={5.5} color="#8db8ff"/>
  {film==='boats'&&<group position={[-1.54,0,-.28]}>{chair(0,0)}<Block color="#93805b" position={[-.31,.58,-.12]} size={[.10,.10,.32]} rotation={[0,0,.40]}/></group>}
 </Zone>
 <Zone name="lore-yard">
  <Vox kind="grass" position={[0,-.38,-1]} size={[50,.76,55]}/>
  <Vox kind={film==='boats'?'planks':'stone'} tint="#b6a28c" position={[0,.011,0]} size={[5.2,.022,4.0]}/>
  <House p={[-3.8,0,-3.9]}/><House p={[3.86,0,-5.3]} color="#98a581"/>
  <Tree position={[-6.2,0,-7]} height={4.7}/><Tree position={[5.5,0,-10.3]} height={5.4}/>
  <Vox kind="grass" position={[-9,.55,-13]} size={[15,1.1,12]}/><Vox kind="grass" position={[9,.91,-17]} size={[14,1.8,13]}/>
  <Vox kind="log" position={[-2,.48,-.88]} size={[.24,.96,.24]}/><Torch position={[-2,.96,-.88]} light={1.0}/>
  {film==='cart'&&<>
   <Vox kind="stone" position={[0,.01,0]} size={[1.13,.025,8]} tint="#8e877c"/>
   {Array.from({length:17},(_,i)=><Vox key={i} kind="planks" position={[0,.046,-3.3+i*.40]} size={[1,.05,.12]}/>)}
   {[-.30,.30].map(x=><Block key={x} position={[x,.096,-.20]} size={[.050,.044,6.68]} color="#9aa2a6"/>)}
   <Vox kind="sand" position={[0,.09,-3.9]} size={[1.12,.18,.74]}/>
   {[0,1,2].map(i=><Block key={i} color={i%2?'#427f32':'#508c3e'} position={[0,.40+i*.47,-4.1]} size={[.62,.46,.60]}/>)}
  </>}
 </Zone>
 </>}
const storyText={boats:'FISHING WORLD',cart:'WORLD SPAWN',gold:'JUMP: RIGHT CTRL',portal:'MY TURN NEXT'};
function frameProp(at:V){return <group position={at} rotation={[.14,0,-.10]}>
 <Block color="#945835" size={[.42,.31,.040]}/><Block position={[0,0,.025]} color="#dacbb1" size={[.36,.25,.014]}/>
 <Block position={[-.065,.031,.036]} color="#b37849" size={[.085,.10,.012]}/><Block position={[.077,-.022,.038]} color="#638768" size={[.095,.14,.012]}/>
 <Block position={[0,-.090,.040]} color="#589194" size={[.29,.036,.010]}/></group>}
export function roomBeat(film:LoreFilm,beat:HouseBeat,t:number){
 const at:V=[0,0,.96], sibling:V=[1.20,0,.93];
 const tap=smooth(t,.46,.82), fingers=.026*Math.sin(t*23)*(1-smooth(t,1.30,1.70));
 const reach:V=[-.62,.90,.14]; const hold:V=[-.27,1.12,.58];
 const person=film==='gold'?'kit':lead[film];
 const entrance=traverse([-.54,0,1.64],at,t,.08,.90);
 return <>
  <DeskSetup hideChair screenText={beat==='reason'&&film==='cart'?'DISCONNECTED':storyText[film]} screenColor={beat==='reason'&&film==='cart'?'#e68f8b':'#5cbacf'} clockText={film==='boats'?'6:20 PM':'7:30 PM'}/>
  {chair(0,.95)}
  {(film==='cart'||film==='portal')&&<group key="spare-chair" position={[1.20,0,.93]}>{chair(0,0)}</group>}
  {film==='boats'&&(beat!=='photo'||t<.82)&&frameProp(reach)}
  {film==='cart'&&beat==='reason'&&actor({id:'new2',p:sibling,nameTag:false,time:t,style:'helper',yaw:-2.04-2.96*smooth(t,.30,.65),sit:1-smooth(t,.38,.65),look:[0,1.15,-.18],face:'fear',walk:traverse(sibling,[2.49,0,1.43],t,.66,1.39),hand:t<.52?[.94,.96,.55]:undefined})}
  {film==='gold'&&<Block position={[.16,.85,.12]} size={[.071,.012,.086]} color={tap>.95?'#e2c99e':'#a78b68'}/>}
  {actor({id:person,p:at,time:t,walk:beat==='home'?(film==='gold'?undefined:entrance):undefined,style:film==='gold'?'new':'lead',nameTag:false,
   yaw:beat==='home'&&film!=='gold'?entrance.rotationY-(Math.PI*.21)*smooth(t,.70,1.24):-2.50+(film==='boats'&&beat==='photo'?-.14:0),
   sit:beat==='home'&&film!=='gold'?smooth(t,.82,1.29):1, face:beat==='reason'&&film==='cart'?'fear':'calm',
   look:film==='boats'&&beat==='photo'?lerp(reach,hold,tap):beat==='home'&&film==='cart'?sibling:[0,1.24,-.18],
   hand:beat==='home'&&film!=='gold'&&t<.89?undefined:film==='boats'&&beat==='photo'?lerp(lerp([-.38,.81,.71],reach,smooth(t,.12,.80)),hold,smooth(t,.82,1.28)):[.07,.86+fingers,.22],
   held:film==='boats'&&beat==='photo'?h=>t>=.82?frameProp(h):null:undefined})}
  {film==='gold'&&beat!=='home'&&actor({id:'nia',p:[.81,0,.56],nameTag:false,time:t,style:'lead',yaw:-2.16,crouch:.38,look:[.16,.89,.13],hand:lerp([.59,1.09,.37],[.16,.87,.14],tap)})}
  {film==='portal'&&actor({id:'new',p:sibling,nameTag:false,time:t,style:'helper',yaw:-2.02,sit:1,face:'smile',look:[.07,1.04,.89],hand:lerp([1.12,.79,.69],[.83,1.01,.64],smooth(t,.50,1.08))})}
 </>;
}
const item=(film:LoreFilm,p:V)=>film==='gold'?<Block position={p} color="#ffcd41" metalness={.32} size={[.24,.09,.13]}/>:film==='portal'?<Vox position={p} kind="stone" size={[.27,.27,.27]}/>:film==='cart'?<Block position={p} color="#a3aab2" size={[.31,.08,.24]}/>:<Vox position={p} kind="planks" size={[.34,.17,.12]}/>;
const cart=(z:number)=> <group position={[0,.13,z]}><Block position={[0,.10,0]} size={[.86,.20,.86]} color="#657381"/>
 {[-.41,.41].map(x=><Block key={x} position={[x,.28,0]} size={[.11,.38,.96]} color="#9dabb1"/>)}
 {[-.44,.44].map(z=><Block key={z} position={[0,.28,z]} size={[.78,.38,.10]} color="#80929a"/>)}</group>;
function chest(open:number){return <group position={[0,0,.1]}>
 <Vox kind="planks" tint={wood} position={[0,.27,0]} size={[1.18,.51,.68]}/>
 <Block position={[0,.526,0]} color="#39291d" size={[1.10,.018,.60]}/>
 <group position={[0,.55,-.32]} rotation={[-open,0,0]}><Vox kind="planks" tint="#aa7749" position={[0,0,.32]} size={[1.19,.074,.67]}/>
 <Block position={[0,-.027,.66]} size={[.12,.105,.029]} color="#d2a46c"/></group>
 </group>}
export function townBeat(film:LoreFilm,beat:TownBeat,t:number){
 const strike=.79, hit=smooth(t,.13,strike), settle=smooth(t,strike,1.16);
 const tagAt:V=film==='cart'?[.02,.54,.79]:[.05,1.11,.68], origin:V=[-.64,0,.07];
 const ownerWalk=traverse([-.91,0,.20],[-.57,0,.44],t,.02,.49,.11,.15);
 const leadWalk=traverse([1.14,0,-.65],[.64,0,.37],t,.06,.79);
 const hand:V=[-.12,.66,.36];
 if(beat==='label'||beat==='repair'){
  const removing=beat==='repair';const board=removing?t<strike:t>=strike;
  return <>{film!=='cart'&&<Vox kind="log" position={[tagAt[0],.53,tagAt[2]-.09]} size={[.13,1.06,.13]}/>}
   {film==='cart'&&cart(.30)}
   {board&&<NicknameBoard film={film} at={tagAt}/>}
   {actor({id:enemy[film],p:origin,style:film==='gold'?'viewer':'friend',time:t,yaw:1.22,face:removing?'calm':'smile',look:tagAt,
    hand:removing?lerp(lerp([-.28,.95,.06],tagAt,hit),[-.23,.83,.09],settle):lerp([-.22,.91,.04],tagAt,hit),
    held:h=>((removing&&t>=strike)||(!removing&&t<strike))?<NicknameBoard film={film} at={h}/>:null})}
   {actor({id:lead[film],p:leadWalk.position,walk:leadWalk,time:t,style:'lead',yaw:-.67,look:t<1.1?tagAt:[-.64,1.39,.27],face:removing?'smile':'wow',recoil:.44*settle})}
   {removing&&<Vox kind="planks" position={[.87,.13,-.62]} rotation={[.13,0,0]} size={[1.08,.15,1.37]}/>}
  </>;
 }
 if(film==='cart'&&(beat==='cost'||beat==='visit')){
  const wreck=beat==='cost', z=wreck?-1.8-2.0*smooth(t,.22,1.35):.34-1.25*smooth(t,1.12,1.89);
  const w=traverse([-.48,0,-1.15],[-.52,0,-2.55],t,.02,.70);
  return <>{(!wreck||t<1.35)&&cart(z)}{wreck&&t>=1.35&&flecks([0,.26,-3.70],smooth(t,1.35,1.84),'#9e9eaa')}
   {wreck?actor({id:'guard1',p:w.position,walk:w,time:t,style:'friend',look:[0,.65,z],hand:t<.85?[.12,.50,z+.41]:undefined,face:'smile'}):(()=>{
    const board=smooth(t,.63,1.12),enter=traverse([.90,0,1.30],[.62,0,.58],t,.05,.63);
    const seat:V=[0,.19,z]; const root=add(lerp(enter.position,seat,board),[0,jump(board,.22),0]);
    return <group position={root} userData={{movingPlatform:true}}>{actor({id:'new2',p:[0,0,0],walk:t<.63?{...enter,position:[0,0,0]}:undefined,time:t,style:'helper',sit:board,airborne:board>0&&board<1,
      yaw:t<.63?enter.rotationY:enter.rotationY+smooth(t,.63,1.03)*angleDelta(enter.rotationY,.24+Math.PI),
      hand:board>.4?[.33-root[0],.79-root[1],z-.31-root[2]]:undefined,look:board<1?[0-root[0],.48-root[1],z-root[2]]:[.08,1.1-root[1],-1.05],face:'smile'})}</group>;
   })()}
   {!wreck&&actor({id:'vale',p:[-.62,0,.62],time:t,style:'lead',look:[0,.82,z],face:'smile'})}
  </>;
 }
 if(beat==='ritual'){
  const path=traverse([.57,0,.78],[-.30,0,1.59],t,.51,1.68), release:V=[.40,.62,.81];
  return <>{actor({id:'nia',p:path.position,walk:path,style:'lead',time:t,look:[.37,.06,.72],hand:t<.61?release:undefined,held:p=>t<.61?item(film,p):null})}
   {t>=.61&&item(film,lerp(release,[.31,.05,.73],smooth(t,.61,.80)))}</>;
 }
 if(beat==='loop') return <>{actor({id:'owner',p:ownerWalk.position,walk:ownerWalk,style:'helper',time:t,look:[-.03,.96,.23],hand:[-.23,1.03,.30],held:frameProp})}<Glow position={[-.23,1,.30]} size={.40} opacity={.08}/></>;
 const good=beat==='owner'||beat==='rally';
 if(film==='boats'&&beat==='owner'){
  const broken=t>=.79, swing=smooth(t,.53,.79), rest=smooth(t,.81,1.02), take=smooth(t,1.03,1.24), swap=1.68;
  const impact:V=[0,.61,.54], gift:V=[.12,1.02,.72], axeRest:V=[-.29,.55,.35], shieldRest:V=[.06,.51,.26];
  const strikeHand:V=[-.13,.76,.52];
  const heldAxe:V=lerp(lerp([-.47,1.67,.35],strikeHand,swing),axeRest,rest);
  const shieldHand=lerp(lerp(axeRest,shieldRest,take),gift,smooth(t,1.24,swap));
  const row=traverse([1.03,0,.84],[.60,0,.83],t,.94,1.43,.10,.13);
  const receipt=smooth(t,1.37,swap), lift=smooth(t,swap,2.18);
  const shield=(h:V)=> <group key="rescue-shield" position={h} rotation={[-.12,0,.14]}>
   <Block color="#555a60" size={[.42,.56,.061]}/><Vox kind="planks" position={[0,0,.040]} size={[.36,.48,.026]} tint="#a56946"/>
   <Block position={[0,.11,.058]} size={[.36,.067,.018]} color="#bfc6cc"/>
  </group>;
  const axe=(h:V)=><group key="opening-axe" position={h} rotation={[.22,0,-.69+1.7*swing+.43*rest]}>
   <Vox kind="log" position={[0,.13,0]} size={[.055,.33,.057]}/><Block position={[.03,.28,0]} size={[.22,.13,.079]} color="#c2c9d3"/>
  </group>;
  return <>{chest(1.29*smooth(t,.79,1.00))}
   {broken&&t<1.12&&flecks(impact,smooth(t,.79,1.12),'#b97837')}
   {t<1.24&&shield(shieldRest)}{t>=1.02&&axe(axeRest)}
   {actor({id:'owner',p:[-.55,0,.43],style:'helper',time:t,yaw:.74+.58*smooth(t,1.21,1.65),face:'brave',
    look:t<1.18?impact:lerp(shieldRest,[.63,1.37,.81],smooth(t,1.24,1.65)),crouch:.61*(swing-rest)+.49*(take-smooth(t,1.25,1.46)),
    recoil:.44*(swing-smooth(t,.81,1.12)),hand:t<1.02?heldAxe:lerp(shieldHand,[-.30,.80,.58],smooth(t,swap,2.05)),
    held:h=>t<1.02?axe(h):t>=1.24&&t<swap?shield(h):null})}
   {actor({id:'guard1',style:'friend',p:row.position,walk:t<1.43?row:undefined,time:t,
    yaw:row.rotationY+angleDelta(row.rotationY,-.79)*smooth(t,1.38,1.74), face:broken?'brave':'wow',
    look:t<1.08?impact:lerp(gift,[.42,1.11,1.47],lift),recoil:.25*(swing-rest),handSide:'left',
    hand:t<1.34?undefined:lerp(lerp([.48,.82,.79],gift,receipt),[.43,1.21,1.15],lift),held:h=>t>=swap?shield(h):null})}
  </>;
 }
 if(film==='gold'&&beat==='owner'){
  const a=traverse([-.79,0,-.10],[-.60,0,.32],t,-.08,.71);const b=traverse([.82,0,-.43],[.66,0,.51],t,.35,1.69);
  return <>{chest(1.31)}{actor({id:'owner',p:a.position,walk:a,time:t,style:'helper',yaw:a.rotationY+smooth(t,.67,.98)*(1.72-a.rotationY),look:t<.96?[.04,.55,.13]:b.position,face:'brave',crouch:.55*hit,other:[-.29,.78,.25]})}
   {actor({id:'narrator',p:b.position,walk:b,time:t,face:'calm',look:[-.29,1.14,.34],hand:add(b.position,[-.17,.91,-.29]),held:h=>item('portal',h)})}</>;
 }

 const lid=beat==='recognize'?hit*.12*(1-settle):beat==='cost'&&film!=='gold'?1.27*(1-hit):1.30*hit;
 const pick=[.04,.56,.16] as V, out=lerp(pick,hand,settle);
 return <>{chest(lid)}
  {(!good&&(beat!=='cost'||t<strike))&&item(film,[.22,.575,.07])}
  {actor({id:good?'owner':enemy[film],p:good?ownerWalk.position:origin,walk:good?ownerWalk:undefined,time:t,style:good?'helper':film==='gold'?'viewer':'friend',
   yaw:good?ownerWalk.rotationY+(2.09-ownerWalk.rotationY)*smooth(t,.46,.87):2.09,look:good&&t>1.08?[.63,1.48,.35]:pick,face:beat==='recognize'?'wow':'brave',crouch:.53*hit,
   hand:good||film==='gold'?lerp(lerp([-.33,.88,.33],pick,hit),out,settle):lerp([-.34,.88,.34],[0,.57,.44],hit),
   held:h=>t>=strike&&(good||film==='gold')?item(film,h):null})}
  {(good||beat==='cost')&&actor({id:good&&film==='boats'?'guard1':lead[film],p:leadWalk.position,walk:leadWalk,time:t,style:'lead',yaw:-1.02,
   look:good?out:[0,.64,.15],hand:good?lerp([.37,.8,.4],hand,smooth(t,1,1.61)):undefined,face:good?'wow':'fear'})}
 </>;
}
