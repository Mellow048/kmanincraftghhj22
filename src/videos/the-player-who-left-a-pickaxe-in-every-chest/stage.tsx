import { Block, PixelText, Torch, moveBetween, type AnimName, type ShotHud, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { Chest, CraftingStation, Pickaxe, ServerPlayer } from './kit';

type Place = 'trail'|'tunnel'|'irl';
type Focus = 'crate'|'walk'|'duo'|'paper'|'fix';
const shots: Record<string,[Place,Focus]> = {
  leave:['trail','crate'],
  trail:['trail','walk'],
  last:['trail','walk'],
  question:['trail','crate'],
  shortage:['tunnel','walk'],
  accuse:['trail','duo'],
  hands:['trail','duo'],
  two:['trail','crate'],
  staff:['trail','crate'],
  brother:['irl','duo'],
  quit:['tunnel','walk'],
  lost:['tunnel','walk'],
  need:['tunnel','duo'],
  desk:['irl','duo'],
  drawing:['irl','paper'],
  stranger:['tunnel','crate'],
  promise:['irl','paper'],
  empty:['tunnel','crate'],
  notice:['tunnel','crate'],
  broke:['tunnel','duo'],
  spare:['tunnel','walk'],
  guide:['tunnel','duo'],
  owner:['trail','duo'],
  bench:['trail','fix'],
  iron:['trail','fix'],
  lights:['trail','fix'],
  sign:['trail','crate'],
  share:['trail','crate'],
  login:['irl','duo'],
  race:['trail','duo'],
  one:['trail','crate'],
  take:['trail','crate'],
  twoBack:['irl','paper'],
  putAway:['trail','duo'],
  subscribe:['trail','crate'],
};
const actor = (key:string,scale=1):ShotSubject => ({key,center:[0,.86,0],size:[.7,1.73,.56],body:[.25,1.62*scale]});
const box:ShotSubject={key:'chest',center:[0,.51,0],size:[.94,1.17,1.15]};
const card:ShotSubject={key:'drawing',center:[0,0,0],size:[.88,.56,.11]};
const station:ShotSubject={key:'fix',center:[0,.51,0],size:[1.02,1.17,1.14]};
const walk=(a:Vec3,b:Vec3,p:number)=>moveBetween(a,b,p,0,1);
const night=['empty','notice','broke','spare','guide'];
const child=['brother','quit','lost','need','desk','drawing','promise','login','race','twoBack','putAway'];
const pair=['accuse','hands','brother','desk','broke','guide','owner','login','race','putAway'];
const full=['question','two','staff','stranger','sign','share','one','subscribe'];
const chest=[.02,.02,.15] as const;
const chat:Record<string,ShotHud>={accuse:{chat:[{sender:'Gus',text:'Stop taking our tools.'}],typing:true},broke:{chat:[{sender:'Ari',text:'My pick broke.'}],typing:true},subscribe:{subscribe:true}};
function Sign({text,sub,position}:{text:string;sub?:string;position:Vec3}){
  return <group position={position}>
    <Block position={[0,-.36,-.012]} size={[.065,.75,.06]} color="#664826" />
    <Block size={[.97,.33,.09]} color="#6d461f" />
    <PixelText text={text} position={[0,sub ? .06 : 0,.05]} height={.135} maxWidth={.92} />
    {sub?<PixelText text={sub} position={[0,-.08,.05]} height={.103} maxWidth={.91} />:null}
  </group>;
}
function Drawing() {
  return <>
    <Block size={[.86,.55,.03]} color="#faf1d2" />
    <Block position={[.05,-.02,.018]} size={[.59,.29,.009]} color="#a06e36" />
    <Block position={[.05,.03,.026]} size={[.60,.042,.008]} color="#59402e" />
    <Pickaxe position={[-.07,-.11,.037]} rotation={[0,0,-.55]} scale={.42} />
  </>;
}
export function setShot(id: string, i: number): Omit<StoryShot, 'cue' | 'note'> {
  const tag=id.split('.')[1], [zone,focus]=shots[tag];
  const isChild=child.includes(tag), two=pair.includes(tag), cold=night.includes(tag), near=focus==='crate'||focus==='fix';
  const dist=tag==='guide'?7.05:near?4.05:focus==='paper'?3.55:6.22, y=near?2.17:focus==='paper'?2.15:2.4;
  const flip=i%2 ? -1 : 1;
  const diag = i%3===1 || i%7===6;
  const offset=diag?(zone==='tunnel'?2.35:near?2.75:3.26):(near?.86:.64);
  const target:Vec3=focus==='paper'?[.15,1.08,.28]:near?[.05,.81,.1]:[two?0:-.55,1.05,.24];
  return {zone,from:[flip*offset,y+(i%3)*.24,dist] as Vec3,
    to:[flip*(diag?offset-.58:near?.2:-.38),y-.23+(i%3)*.24,dist-(near?.40:.29)] as Vec3,target,
    stillReason:['question','stranger','notice','subscribe'].includes(tag)?'camera-reveal' as const:undefined,
    fov:51,handheld:0,ease:'inOutSine' as const,grade:cold?'lantern-story':'vibrant-day',hud:chat[tag],
    subjects:focus==='crate'?[box]:focus==='paper'?[card]:focus==='fix'?[station]:two?[actor('lead'),actor('guest')]:[actor('lead')],
    stage:(t,{p})=>{
      const ramp=Math.min(1,Math.max(0,(p-.09)/.83));
      const moves=focus==='walk'||tag==='guide'||tag==='race'||tag==='owner';
      const primary=tag==='brother'?moveBetween([-.72,0,-.21],[-.72,0,.27],t,.02,1.06):moves?walk([-.82,0,-1.49],[tag==='race'?-.88:-.97,0,.34],ramp):null;
      const guest=tag==='guide'||tag==='race'?walk([.88,0,-1.9],[.91,0,.36],Math.max(0,(ramp-.08)/.92)):null;
      const position:Vec3=primary?.position??[near?-1.24:-.72,0,.24];
      const action:AnimName=primary?.moving?'walk':tag==='hands'?'reach':tag==='broke'?'shrug':focus==='paper'?'hold':tag==='brother'?'leanOver':p<.60?'reach':'point';
      const content=full.includes(tag)?(tag==='two'||tag==='staff'||tag==='subscribe'?2:1):tag==='take'?(p<.34?1:p>.70?2:0):tag==='leave'&&p>.49?1:0;
      const opening=['leave','two','empty','one','take','staff','sign','share'].includes(tag)? Math.min(1,.19+3*ramp):.88;
      const staff=['staff','notice','empty','spare','bench'].includes(tag), renewed=['sign','share','one','take','subscribe'].includes(tag);
      const showChest=zone!=='irl'&&focus!=='fix';
      return <>
        <ServerPlayer key="lead" role={isChild?'friendC':tag==='owner'?'owner':tag==='shortage'?'bully':'hero'} nameTag={zone==='irl'?undefined:isChild?'Finn':tag==='owner'?'Owner':tag==='shortage'?'Gus':'Mira'}
          shirtColor={isChild?'#e6ac54':tag==='owner'?'#4156ad':'#9957aa'} position={position} rotationY={primary?.rotationY??.78}
          animation={action} animDistance={primary?.animDistance} face={cold?'uneasy':'smile'} time={t} />
        {two?<ServerPlayer key="guest" role={zone==='irl'?'hero':tag==='accuse'||tag==='hands'?'bully':'friendB'} shirtColor={zone==='irl'?'#9957aa':undefined} nameTag={zone==='irl'?undefined:tag==='accuse'||tag==='hands'?'Gus':'Ari'}
          position={guest?.position??[.83,0,-.62]} rotationY={guest?.rotationY??-.62} animation={guest?.moving?'walk':p<.57?'point':'reach'} animDistance={guest?.animDistance} time={t} />:null}
        {showChest?<group key="chest" position={chest}>
          <Chest open={opening} scale={.93} />
          {Array.from({length:content},(_,j)=><Pickaxe key={j} position={[.24*(j-(content-1)/2),.5,.29]} scale={.74} rotation={[-.94,0,(j-.5)*.43]} />)}
          <Sign text={staff?'STAFF ONLY':renewed?'TAKE ONE':'FREE'} sub={renewed?'LEAVE ONE IF YOU CAN':undefined} position={[0,.32,.49]} />
        </group>:null}
        {tag==='leave'||tag==='staff'||tag==='guide'||tag==='take'?<Pickaxe position={tag==='guide'?[-.65+1.22*ramp,.92,.62]:[tag==='staff'?.85*ramp:(tag==='leave'?-.60*(1-ramp):.37*ramp),tag==='staff'?.64+.55*ramp:tag==='take'?.82+.55*Math.sin(ramp*Math.PI):.64+(.96*(1-ramp))**2,.53]} rotation={[-.33,0,-.69+ramp*.42]} />:null}
        {focus==='fix'?<group key="fix" position={[.0,tag==='bench'?.72*(1-ramp):.02,.06]}>
          <CraftingStation />
          {tag==='iron'?<Block position={[0,.96+.7*(1-ramp),.17]} size={[.4,.14,.22]} color="#c4dde0" metalness={.39} />:null}
          {tag==='lights'?<Torch position={[.68,1.09+.69*(1-ramp),.21]} light={ramp>.75?2:0} />:null}
        </group>:null}
        {zone==='irl'&&tag!=='brother'?<group key="drawing" position={[.14,tag==='twoBack'?1.23-.5*ramp:.91+.32*ramp,.22]} rotation={[-.2-.61*ramp,0,.12-.26*ramp]}><Drawing /></group>:null}
      </>;
    },
  };
}
