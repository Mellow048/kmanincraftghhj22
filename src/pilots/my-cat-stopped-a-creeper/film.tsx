import { Block, ContactShadow, MinecraftAvatar, SolidBox, Vox, Zone, blendPose, defineFilm, gaitPose, getPose, moveBetween, storyScene, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { Creeper } from '../../../Topics/InThisTown';
import { aimHand, between, ease, trayKneel } from '../directing-proof/blocking';
import { GreenFloor, VillageHut, clock } from '../action-duo/stage';

const id='my-cat-stopped-a-creeper';
const perch:Vec3=[-.98,.81,1.54], intercept:Vec3=[.16,.025,.52];
const launch=3.56, land=4.24, bolt=5.06;
const home:Vec3=[-.90,0,.18];
const pet=(t:number)=>ease(t,8.47,9.13)*(1-ease(t,10.25,10.82));
const World=()=> <Zone name="farm">
  <GreenFloor path={3.65} />
  <VillageHut position={[-.68,0,-3.40]} />
  <Vox kind="planks" position={[perch[0],.40,perch[2]]} size={[.73,.80,.76]} tint="#a97046" />
  <SolidBox name="cat's crate" position={[perch[0],.40,perch[2]]} size={[.73,.80,.76]} />
  <Vox kind="planks" position={[perch[0],.412,perch[2]+.391]} size={[.73,.091,.026]} tint="#5d4435" />
  <Vox kind="planks" position={[perch[0],.412,perch[2]-.391]} size={[.73,.091,.026]} tint="#5d4435" />
  <Vox kind="dirt" position={[-1.51,.04,-.55]} size={[.90,.077,2.2]} tint="#6a4b39" />
  {[-1.42,-.96,-.47,-.13].map((z,i)=><group key={z} position={[-1.67+.10*(i%2),.12,z]}>
    {[.02,.10,-.093].map((x,j)=><Block key={x} position={[x,.14,0]} rotation={[.12,0,(j-1)*.25]} size={[.053,.32-j*.029,.05]} color={i%2?'#78a747':'#a9bd58'} />)}
    <Block position={[.016,.296,.01]} size={[.16,.10,.17]} color={i===3?'#e6ad49':'#d1bc60'} />
  </group>)}
</Zone>;

function Cat({position,yaw,step,curl,reach}:{position:Vec3;yaw:number;step:number;curl:number;reach:number}) {
  const fur='#d28b53', pale='#f6d6a2', dark='#7c432f';
  const leg=.22-.07*curl;
  return <group key="cat" position={position} rotation={[0,yaw,0]}>
    <Block position={[0,.29-.08*curl,0]} size={[.31,.28,.57]} color={fur} />
    {[-1,1].flatMap(k=>[-1,1].map(j=><group key={`${k}/${j}`} position={[k*.103,.23-.07*curl,j*.208]} rotation={[Math.sin(step*12+k*j)*.40+j*reach*.52,0,0]}>
      <Block position={[0,-leg/2,0]} size={[.11,leg,.124]} color={j===1?pale:fur} />
    </group>))}
    <group position={[0,.37-.11*curl,.35]} rotation={[.14*curl,0,-.09*curl]}>
      <Block size={[.335,.30,.275]} color={fur} />
      {[-1,1].map(k=><group key={k}>
        <Block position={[k*.111,.178,-.013]} size={[.093,.155,.116]} color={dark} />
        <Block position={[k*.09,.033,.139]} size={[.07,.057,.017]} color="#254a42" />
        <Block position={[k*.092,.036,.15]} size={[.028,.052,.012]} color="#81d885" />
      </group>)}
      <Block position={[0,-.062,.139]} size={[.205,.114,.063]} color={pale} />
      <Block position={[0,-.043,.176]} size={[.052,.038,.023]} color="#744255" />
    </group>
    <group position={[0,.325-.10*curl,-.27]} rotation={[-.68+.44*curl,.19*Math.sin(step*6+curl*2),-.22+curl*.36]}>
      <Block position={[0,.235,-.11]} size={[.08,.50,.09]} rotation={[-.36,0,0]} color={fur} />
      <Block position={[0,.47,-.202]} size={[.081,.12,.09]} color={dark} />
    </group>
  </group>;
}
function farm(t:number) {
  const leap=ease(t,launch,land);
  const jump=t<launch?perch:between(perch,intercept,leap);
  const returnPad=moveBetween(intercept,[-.60,.024,.46],t,6.96,8.33);
  const catPos:Vec3=t<land?[jump[0],jump[1]+.51*Math.sin(Math.PI*leap),jump[2]]:returnPad.position;
  const waitC=moveBetween([2.41,0,-2.37],[.92,0,-.16],t,.18,3.79);
  const run=moveBetween(waitC.position,[5.8,0,-3.57],t,bolt,7.37);
  const cYaw=-.62+2.73*ease(t,4.60,5.39);
  const dip=.70*(1-ease(t,.48,1.42));
  const recoil=moveBetween(home,[-1.23,0,.12],t,2.04,2.84);
  const pose=blendPose(recoil.moving?gaitPose('walk',recoil.animDistance):getPose('idle',0),getPose('crouch',0),dip);
  const kneel=blendPose(pose,trayKneel(),pet(t));
  const stroke=.13*Math.sin((t-9.13)*6)*pet(t);
  const arm=aimHand(recoil.position,1.02,kneel,1,[catPos[0]-.05,.382,catPos[2]+stroke],pet(t));
  return <>
    <MinecraftAvatar key="farmer" position={recoil.position} rotationY={1.02} pose={arm} plantFeet breath={0} weightShift={0}
      lookAt={t<1.2?[-1.56,.22,-.16]:t<4.0?run.position:catPos} colors={{torso:'#5c91ad',arms:'#678fac',legs:'#42516a'}} shoes="#dfd1aa" face={t>6.75?'smile':t>1.45?'wow':'calm'} />
    {t<7.4&&<Creeper key="creeper" position={run.position} rotationY={cYaw} walk={waitC.animDistance+run.animDistance}
      lookAt={t>5.04?[5.9,.94,-3.56]:t>3.73?catPos:recoil.position} fuse={.43*ease(t,2.49,3.58)*(1-ease(t,3.79,4.65))} />}
    {Cat({position:catPos,yaw:1.76-2.77*ease(t,6.87,8.01)+.97*ease(t,8.18,9.14),step:returnPad.animDistance,curl:pet(t),reach:Math.sin(leap*Math.PI)})}
    <ContactShadow position={[catPos[0],.025,catPos[2]]} opacity={t<launch?0:.22} width={.68} depth={.45} />
  </>;
}
const a:ShotSubject={key:'farmer',center:[0,.82,0],size:[.69,1.65,.58]};
const c:ShotSubject={key:'creeper',center:[0,.79,0],size:[.67,1.65,.72]};
const cat:ShotSubject={key:'cat',center:[0,.38,.08],size:[.52,.82,1.11]};
const cuts=[0,1.93,3.54,4.45,6.79,8.41];
const shots:StoryShot[]=[
  {cue:'beat-0',zone:'farm',from:[.48,2.10,7.46],to:[.31,2.02,7.54],target:[.23,.98,.03],fov:65,subjects:[a,c,cat],note:'A cat watches from a crate as the farmer looks down and a Creeper approaches behind.',stage:farm},
  {cue:'beat-1',zone:'farm',from:[-.20,1.66,6.22],to:[-.18,1.58,5.95],target:[.03,.91,-.36],fov:59,subjects:[a,c],note:'The farmer recoils and the Creeper starts to flash. Do not cut away before the threat reads.',stage:t=>farm(t+cuts[1])},
  {cue:'beat-2',zone:'farm',from:[-.52,1.44,4.66],to:[-.39,1.31,4.58],target:[-.65,.91,.90],targetTo:[-.11,.66,.68],fov:59,subjects:[cat],note:'Track the cat springing from the crate, clear of its front edge, to the ground between the farmer and the Creeper.',stage:t=>farm(t+cuts[2])},
  {cue:'beat-3',zone:'farm',from:[1.85,1.90,5.83],to:[2.55,1.84,5.71],target:[.59,.98,.27],targetTo:[3.13,.84,-1.05],fov:60,subjects:[{...cat,active:[0,.93]},c],note:'The Creeper looks down at the cat, stops flashing, pivots, and bolts down the path.',stage:t=>farm(t+cuts[3])},
  {cue:'beat-4',zone:'farm',from:[1.22,1.60,4.94],to:[1.04,1.52,4.53],target:[-.47,.74,.32],targetTo:[-.81,.71,.32],fov:62,subjects:[a,cat],note:'The cat walks back while the farmer lowers a hand to thank it.',stage:t=>farm(t+cuts[4])},
  {cue:'beat-5',zone:'farm',from:[.53,1.44,3.36],to:[.28,1.31,3.03],target:[-.77,.69,.30],fov:54,subjects:[a,cat],note:'Finish on the cat leaning into the pet, rather than a title card.',stage:t=>farm(t+cuts[5])},
];
const scene=storyScene(clock(cuts,11),{id:'farm',title:'Cat patrol',shots});
export const film=defineFilm({id,title:'My Cat Stopped a Creeper',pictureCheck:true,World,scenes:[scene],look:'overworld-golden',post:{exposure:.94,shaders:{preset:'lantern-story',bloom:.19,threshold:1.5,diffusion:.035,veil:.008,shafts:0}},audio:{src:`audio/${id}/mix.mp3`}});
