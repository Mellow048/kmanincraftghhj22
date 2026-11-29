import { Block, ContactShadow, MinecraftAvatar, SolidBox, Vox, Zone, blendPose, defineFilm, gaitPose, getPose, moveBetween, storyScene, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { Villager } from '../../../Topics/InThisTown';
import { aimHand, between, ease } from '../directing-proof/blocking';
import { GreenFloor, VillageHut, clock } from '../action-duo/stage';

const id='the-bell-above-the-slime-block';
const drop=2.57, hitPad=3.49, hitBell=4.29, land=5.26;
const deckY=2.22, padY=.40;
const pad:Vec3=[.16,.20,.56];
const bell:Vec3=[.47,3.54,-.10];
const clapper:Vec3=[.47,2.953,.23];
const ledge:Vec3=[-1.05,deckY,.58];
const World=()=> <Zone name="bell-yard">
  <GreenFloor color="#689973" path={4.7} />
  <Vox kind="planks" position={[-2.32,2.08,.56]} size={[2.60,.28,1.36]} tint="#966c5e" />
  <SolidBox name="work ledge" position={[-2.32,2.08,.56]} size={[2.60,.28,1.36]} />
  {[-1.84,-3.35].map(x=><Vox key={x} kind="log" position={[x,1.02,.31]} size={[.26,2.04,.31]} tint="#735047" />)}
  <Vox kind="cobble" position={[-2.63,.30,.31]} size={[2.18,.60,1.00]} tint="#657486" />
  <Vox kind="log" position={[-2.58,2.62,-.12]} size={[2.06,.18,.145]} tint="#684c41" />
  {[-1,1].map(k=><Vox key={k} kind="log" position={[.45+k*.72,1.85,-.63]} size={[.18,3.70,.21]} tint="#694253" />)}
  <Vox kind="log" position={[.45,3.66,-.61]} size={[1.76,.19,.29]} tint="#74484d" />
  <Vox kind="planks" position={[.45,3.83,-.62]} size={[2.04,.19,.72]} tint="#ad5857" />
  <Block position={[bell[0],3.56,-.375]} size={[.14,.22,.60]} color="#695052" />
</Zone>;

function Pad({bounce}:{bounce:number}) {
  const h=.388-.036*bounce;
  return <group key="pad" position={pad}>
    <Block position={[0,(h-.388)/2,0]} size={[1.11+.06*bounce,h,1.02+.04*bounce]} color="#81b958" />
    <Block position={[0,h-.197,0]} size={[1.103+.06*bounce,.052,1.042+.04*bounce]} color="#a4e97c" />
    {[-.26,.26].map(x=><Block key={x} position={[x,.026-bounce*.018,.517+.02*bounce]} size={[.17,.16,.023]} color="#73a846" />)}
    <Block position={[.20,h-.168,-.21]} size={[.21,.016,.27]} color="#c0ef91" />
  </group>;
}
function HangingBell({t}:{t:number}) {
  const age=t-hitBell;
  const ring=age<0?0:.44*Math.sin(age*12.5)*Math.exp(-age*1.58);
  return <group key="bell" position={bell} rotation={[.19*ring,0,ring]}>
    <Block position={[0,-.10,0]} size={[.34,.18,.33]} color="#b17a38" metalness={.32} />
    <Block position={[0,-.27,0]} size={[.53,.25,.48]} color="#dbac4b" metalness={.40} roughness={.40} />
    <Block position={[0,-.40,0]} size={[.71,.11,.60]} color="#ffd66b" metalness={.26} />
    <Block position={[0,-.44,.06]} size={[.61,.024,.52]} color="#8e5838" />
    <Block position={[0,-.52,.24]} size={[.074,.17,.074]} color="#7c5550" />
    <Block position={[0,-.587,.33]} size={[.132,.093,.096]} color="#ddaa61" />
  </group>;
}
function bellYard(t:number) {
  const approach=moveBetween([-2.43,deckY,.56],ledge,t,.12,drop);
  const fall=Math.max(0,Math.min(1,(t-drop)/(hitPad-drop)));
  const ups=Math.max(0,Math.min(1,(t-hitPad)/(land-hitPad)));
  const bounce=4*ups*(1-ups);
  const impact=ease(t,hitPad-.05,hitPad)*(1-ease(t,hitPad,hitPad+.18));
  const overshoot=moveBetween([1.00,0,1.05],[1.47,0,1.45],t,land+.04,6.12);
  const pos:Vec3=t<drop?approach.position:t<hitPad?[ledge[0]+1.21*fall,deckY-(deckY-padY)*fall*fall,.56]:t<land?[.16+.84*ups,padY*(1-ups)+1.65*bounce,.56+.49*ups]:overshoot.position;
  const yaw=1.57-1.27*ease(t,3.80,4.27)+.73*ease(t,5.28,6.57);
  const airborne=t>=drop&&t<land;
  const flex=ease(t,5.18,5.31)*(1-ease(t,5.40,6.12));
  const pose=airborne?blendPose(getPose('scared',0),getPose('crouch',0),.73*impact):blendPose(t<drop?(approach.moving?gaitPose('walk',approach.animDistance):getPose('idle',0)):overshoot.moving?gaitPose('walk',overshoot.animDistance):getPose('idle',0),getPose('crouch',0),flex);
  const reach=ease(t,3.85,hitBell)*(1-ease(t,hitBell+.08,4.74));
  const wave=ease(t,8.25,8.65)*(1-ease(t,10.25,10.81));
  const arm=aimHand(pos,yaw,blendPose(pose,getPose('wave',t-8.34),wave),1,clapper,reach);
  const hut:Vec3=[2.16,0,-3.39];
  const villager=moveBetween([2.16,.44,-3.16],[2.19,.44,-2.77],t,6.19,7.32);
  return <>
    <VillageHut position={hut} open={ease(t,5.86,6.53)} />
    {Pad({bounce:impact})}{HangingBell({t})}
    <MinecraftAvatar key="bouncer" position={pos} rotationY={yaw} pose={arm} plantFeet breath={0} weightShift={0} colors={{torso:'#d26d5d',arms:'#cb7964',legs:'#4a5986'}} shoes="#ead8a3"
      lookAt={t<2.15?[.3,2.26,.56]:t<3.67?pad:t<5.09?clapper:villager.position} face={t>6.5?'happy':t>2.36?'wow':'calm'} />
    {t>=6.17&&<Villager key="neighbor" position={villager.position} rotationY={.13} walk={villager.animDistance} lookAt={[1.47,1.35,1.45]} robe="#8664a5" />}
    {t>=drop&&<ContactShadow position={[pos[0],.023,pos[2]]} width={.64} depth={.43} opacity={.29-.09*Math.min(2,pos[1])} />}
  </>;
}
const kid:ShotSubject={key:'bouncer',center:[0,.81,0],size:[.77,1.65,.72]};
const slime:ShotSubject={key:'pad',center:[0,.02,0],size:[1.19,.44,1.12]};
const gong:ShotSubject={key:'bell',center:[0,-.29,0],size:[.85,.98,.83]};
const neighbor:ShotSubject={key:'neighbor',center:[0,.85,0],size:[.72,1.83,.57]};
const cuts=[0,2.23,3.41,4.00,5.10,6.31,8.17];
const shots:StoryShot[]=[
  {cue:'beat-0',zone:'bell-yard',from:[-.58,3.23,8.13],to:[-.49,3.08,7.67],target:[-1.07,2.21,.45],fov:59,subjects:[kid,slime,gong],note:'Open on the player walking a timber ledge, with the green landing pad and bell both in the same tall frame.',stage:bellYard},
  {cue:'beat-1',zone:'bell-yard',from:[1.63,2.67,5.91],to:[1.27,2.10,5.72],target:[-.50,2.52,.57],targetTo:[.05,1.60,.56],fov:55,subjects:[kid],note:'Travel with the last step and the drop; retain enough of the ledge to see where the feet came from.',stage:t=>bellYard(t+cuts[1])},
  {cue:'beat-2',zone:'bell-yard',from:[1.14,1.43,4.24],to:[1.13,1.61,4.32],target:[.19,.94,.61],targetTo:[.36,1.76,.62],fov:60,subjects:[kid,{...slime,active:[0,.28]}],note:'Hold the green block and both shoes through contact, compression and rebound.',stage:t=>bellYard(t+cuts[2])},
  {cue:'beat-3',zone:'bell-yard',from:[1.28,2.82,4.67],to:[1.27,2.59,4.69],target:[.64,2.63,.28],targetTo:[.78,1.97,.58],fov:54,subjects:[kid,gong],note:'Cut up to the bell as the rising player brushes the clapper; keep the visible swing as the player drops away.',stage:t=>bellYard(t+cuts[3])},
  {cue:'beat-4',zone:'bell-yard',from:[2.31,1.82,5.28],to:[2.23,1.76,4.93],target:[1.05,.95,.96],fov:53,subjects:[kid],note:'Show the second, smaller landing and the step that catches the player’s weight.',stage:t=>bellYard(t+cuts[4])},
  {cue:'beat-5',zone:'bell-yard',from:[2.83,1.58,1.26],to:[2.77,1.52,1.02],target:[2.16,1.35,-2.79],fov:52,subjects:[neighbor],note:'The bell woke someone: the villager leans out of the house to find out who rang.',stage:t=>bellYard(t+cuts[5])},
  {cue:'beat-6',zone:'bell-yard',from:[3.29,2.16,6.38],to:[3.04,2.07,5.90],target:[1.70,1.34,-.44],fov:55,subjects:[kid,neighbor],note:'Show the embarrassed wave from the yard back to the villager who answered.',stage:t=>bellYard(t+cuts[6])},
];
const scene=storyScene(clock(cuts,11.5),{id:'bell-yard',title:'Accidental doorbell',shots});
export const film=defineFilm({id,title:'The Bell Above the Slime Block',pictureCheck:true,World,scenes:[scene],look:'overworld-golden',post:{exposure:.96,shaders:{preset:'lantern-story',bloom:.17,threshold:1.45,diffusion:.035,veil:.006,shafts:0}},audio:{src:`audio/${id}/mix.mp3`}});
