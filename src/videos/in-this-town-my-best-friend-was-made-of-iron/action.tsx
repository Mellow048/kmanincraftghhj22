import { Block, MinecraftAvatar, Vox, blendPose, gaitPose, getPose, moveBetween, type Vec3 } from '../../engine';
import { IronGolem, Poppy, Zombie, golemHand } from '../../../Topics/InThisTown';
import { Pickaxe } from '../../../Topics/Explainer';
import { aimHand, between, ease, grip } from '../../pilots/directing-proof/blocking';

const body=[0,0,-.31] as Vec3, pad=[-1.18,0,1.30] as Vec3;
const slots:Vec3[]=[[-1.45,.911,1.26],[-1.20,.911,1.26],[-.93,.911,1.26]];
const stem:Vec3=[-.93,.91,1.26];
const pulse=(t:number, x:number,a=.17,b=.40)=>ease(t,x-a,x)*(1-ease(t,x,x+b));
function Kid({p,yaw=.3,t=0,d=0,girl=false,at,run=false,look,face='calm'}:{p:Vec3;yaw?:number;t?:number;d?:number;girl?:boolean;at?:Vec3;run?:boolean;look?:Vec3;face?:'calm'|'smile'|'wow'|'fear'|'brave'}){
  const z=d?gaitPose(run?'run':'walk',d):getPose('idle',t);
  const pose=at?aimHand(p,yaw,z,1,at,.95):z;
  return <MinecraftAvatar key={girl?'girl':'kid'} position={p} animation={d?(run?'run':'walk'):'idle'} animDistance={d} lookAt={look} rotationY={yaw} scale={girl?.72:.82} pose={pose} outfit="tee" skin={girl?'#bf8766':'#d6a781'} hair={girl?'#47261d':'#4b2a20'}
    colors={{torso:girl?'#df6380':'#337ac5',arms:'skin',legs:girl?'#553d70':'#292c4f'}} face={face} plantFeet breath={.26} weightShift={.24}/>;
}
function Lump({p,tilt=0,id}:{p:Vec3;tilt?:number;id?:string}){return <group key={id} position={p} rotation={[0,tilt,0]}><Block size={[.20,.092,.135]} color="#d5e3e7" metalness={.20}/><Block position={[.001,.049,.01]} size={[.165,.02,.11]} color="#eaf3ed" /></group>}
function Bench(){return <group key="bench" position={pad}>
  <Vox kind="log" position={[0,.398,0]} size={[.98,.80,.85]}/><Vox kind="planks" position={[0,.831,0]} size={[1.12,.14,.96]}/>
  {[-.26,0,.26].map(x=><Block key={x} position={[x,.906,-.08]} size={[.013,.007,.60]} color="#674b35"/>)}
  {[-.28,0,.23].map(z=><Block key={z} position={[0,.906,z]} size={[.87,.007,.013]} color="#674b35"/>)}
</group>}
function Door({close=0}:{close?:number}){return <group position={[-.69,.02,-1.79]} rotation={[0,-1.75*(1-close),0]}>
 <Vox kind="planks" position={[.68,1.03,0]} size={[1.34,2.06,.10]} /><Block position={[1.19,1.00,.08]} size={[.10,.10,.10]} color="#ad8a48"/>
</group>}
const crackPieces=[[-.33,1.92,.44,.18],[-.24,1.84,-.66,.20],[-.18,1.73,.43,.14],[-.29,1.67,-.65,.18],[-.12,1.81,-1.26,.18]];
function Machine({p=body,walk=0,yaw=0,arm=-.18,left=-.19,broken=0,bow=0,turn=0,down=-.15,gait=1,flower=false}:{p?:Vec3;walk?:number;yaw?:number;arm?:number;left?:number;broken?:number;bow?:number;turn?:number;down?:number;gait?:number;flower?:boolean}){return <>
 <IronGolem key="golem" position={p} rotationY={yaw} armR={arm} armL={left} walk={walk} gaitWeight={gait} bow={bow} headYaw={turn} headPitch={down+broken*.17} flower={flower}/>
 <group position={p} rotation={[0,yaw,0]}>{broken>.02&&crackPieces.map(([x,y,zRot,l],i)=><Block key={i} position={[x,y,.361+bow*.42]} rotation={[0,0,zRot]} size={[.042,l*broken,.024]} color="#272521" castShadow={false}/>)}</group>
</>}
export const travel=(a:Vec3,b:Vec3,t:number,end=1.1)=>moveBetween(a,b,t,0,end);
const plant=(x:number,z:number):Vec3=>[x,0,z];
const on=(t:number,a:number,b:number)=>ease(t,a,b);
export function picture(beat:string,t:number,p:number){
  if(beat==='3.01'){
    const mark:Vec3=[.43,0,1.04],yaw=-2.83;
    const swing=pulse(t,.49,.34,.35)+pulse(t,1.44,.37,.36);
    const hand:Vec3=[.38-.23*swing,1.49-.64*swing,.75-.38*swing];
    const pose=aimHand(mark,yaw,blendPose(getPose('idle',t),getPose('crouch',0),swing*.55),1,hand);
    const h=grip(mark,yaw,pose);
    return <><MinecraftAvatar key="kid" position={mark} scale={.82} rotationY={yaw} pose={pose} outfit="tee" colors={{torso:'#337ac5',arms:'skin',legs:'#292c4f'}} lookAt={[.13,.76,.10]} plantFeet />
      <group key="mining-pick" position={h}><Pickaxe position={[0,-.15,0]} scale={.78} rotation={[-.36-.98*swing,0,-.27]}/></group>
      {[0,1,2,3,4].map(i=><Block key={i} position={[.17+(i-2)*swing*.19,.79+swing*(.11+i*.039),.22+swing*.31]} rotation={[2*swing,0,swing*i]} size={[.05,.04,.04]} color={i%2?'#bfc2c0':'#a98066'} />)}
    </>;
  }
  if(beat.startsWith('2.')){
    const i=+beat.slice(2);const g=plant(2.50,-.15), s=plant(3.34,.32);
    const w=travel(plant(3.86,2.15),s,t,1.41);
    const arm=i===1?-.67:i===2?-.72-.84*on(t,.08,.73):i===3?-1.56+.61*on(t,.93,1.48):-.70;
    const flower=golemHand(g,0,arm), take=on(t,.54,1.04);
    const dst:Vec3=[3.15,.90,.45];const pos=i===1?w.position:s;
    const girl=Kid({girl:true,p:pos,yaw:i===1?-2.75:-1.47,d:i===1&&w.moving?w.animDistance:0,t,at:i===3?between(dst,flower,1-take):[pos[0]-.18,.82,pos[2]+.18],look:i===1?[2.45,1.62,-.1]:flower,face:'smile'});
    return <><Door close={1}/>{Machine({p:g,arm,turn:.22+.40*on(t,.08,1.10),down:.17+.17*on(t,.28,.86),bow:.14*on(t,.20,.95)})}{girl}
      <Poppy position={i===4?dst:i===3?between(flower,dst,take):flower} scale={1.24}/></>;
  }
  if(beat.startsWith('3.')||beat.startsWith('6.')||beat==='7.01'){
    const morning=beat.startsWith('6.')||beat.startsWith('7.');const i=+beat.slice(2);const kid=morning?plant(-.26,1.73):plant(-.40,1.78);
    const tip=on(t,.30,.71);
    const w=travel(plant(-.39,1.77),plant(.63,.65),Math.max(0,t-.32),1.22);
    const prep=beat==='3.03'?moveBetween(kid,plant(.87,2.68),t,1.21,2.62):null;
    const yaw=beat==='3.04'?w.rotationY:prep?.moving?prep.rotationY:-1.23;
    const model=plant(-1.90,.13);const arm=beat==='6.04'?-1.11-.16*on(t,0,1.12):-1.24;
    const revealWalk=beat==='6.02'?travel(plant(-2.48,-.48),model,t,1.02):null;
    const lift=golemHand(revealWalk?.position??model,0,arm);const flower=beat==='6.04'?between(lift,stem,on(t,.73,1.42)):beat==='6.02'||beat==='6.03'?lift:stem;
    return <><Door close={1}/>{Bench()}
      {(morning||i>=2)&&Lump({id:'first-iron',p:!morning&&i===2?between([-1.40,1.25,1.39],slots[0],tip):slots[0]})} 
      {(morning||i>=2)&&<Lump p={!morning&&i===2?between([-1.14,1.36,1.46],slots[1],on(t,.66,1.15)):slots[1]} tilt={.10}/>}
      {!morning&&<Lump p={beat==='3.03'?between([-.76,.90,1.45],[-.21,1.15,1.66],tip):[beat==='3.04'?w.position[0]+.21:-.21,1.15,beat==='3.04'?w.position[2]-.12:1.66]}/>}
      {Kid({p:beat==='3.04'?w.position:prep?.position??kid,yaw,d:beat==='3.04'&&w.moving?w.animDistance:prep?.moving?prep.animDistance:0,t,run:beat==='3.04',look:morning?flower:beat==='3.04'?[0,1,-1.78]:undefined,at:beat==='3.02'?between([-.47,1.21,1.68],slots[1],tip):morning||prep?.moving?undefined:[-.48,1.04,1.63],face:morning?'smile':beat==='3.04'?'wow':'calm'})}
      {morning&&i>=2&&beat!=='7.01'&&Machine({p:revealWalk?.position??model,walk:revealWalk?.animDistance??0,yaw:revealWalk?.moving?revealWalk.rotationY:0,arm})}
      {morning&&(i>=2||beat==='7.01')&&<Poppy key="gift" position={flower} rotation={beat==='6.04'||i>=5||beat==='7.01'?[.25,0,1.42]:[0,0,0]} scale={1.18}/>}
    </>;
  }
  const i=+beat.slice(2), intro=beat[0]==='1', repair=beat[0]==='5';
  const hit=intro?(i===1?.31:-5):beat==='4.03'?.62:beat==='4.04'?.34:-8;
  const kick=pulse(t,hit,.28,.32), load=pulse(t,hit-.22,.28,.16);
  const shove=beat==='5.05'?on(t,.67,1.36):0;
  const charge=intro&&i===1?on(t,-.15,.31):beat==='4.03'?on(t,.05,.57):1;
  const retreat=beat==='4.02'?on(t,.08,1.65):0;
  const backstep=beat==='4.02'?retreat:0;
  const threshold=beat==='4.03'?on(t,.80,2.91):0;
  const secondHit=beat==='4.03'?pulse(t,4.18,.30,.52):0;
  const seal=repair&&i===5?on(t,1.09,1.86):0;
  const golem=beat==='4.01'?plant(0,.38):beat==='4.02'?between(plant(0,.38),body,retreat):body;
  const attack=beat==='4.01'?travel(plant(.96,3.58),plant(.44,1.19),t,1.97):null;
  const tip=beat==='5.03'?on(t,.40,1.04):0;
  const dmg=intro?(i===1?on(t,.17,.50):1):repair?(i<4?1:1-on(t,.07,.70)):beat==='4.04'?on(t,.20,.48):0;
  const sg=beat==='4.01'?plant(-.63,.15):beat==='4.02'?between(plant(-.63,.15),plant(-.55,-1.05),retreat):beat==='4.03'?between(plant(-.55,-1.05),plant(-.34,-1.37),threshold):plant(-.34,-1.37-.52*seal-.16*kick);
  const z:Vec3=attack?.position??[.35+.56*shove,.31*Math.sin(Math.PI*shove),1.08+(1-charge)*.52+1.94*shove-.19*kick-.11*secondHit];
  const m=beat==='5.01'?travel(plant(-1.42,1.70),plant(-.99,.30),t,1.39):null;
  const boy=m?.position??plant(-.99,.30);const hand=between([boy[0]+.24,1.10,boy[2]+.22],[-.34,1.54,.065],tip);
  return <><Door close={repair&&i===5?seal:0}/>
    {Machine({p:golem,walk:backstep*.69,gait:beat==='4.02'?1-on(t,1.52,1.81):1,yaw:(beat==='4.02'?Math.PI*on(t,-.10,.30)*(1-on(t,1.63,2.25)):0)-.23*shove,arm:-.89+.70*dmg-.25*kick,left:-.65-.96*pulse(t,beat==='5.05'?.72:-9,.36,.60)-.21*kick,broken:dmg,bow:.21*kick+.13*secondHit-.13*shove,turn:-.30*pulse(t,1.06,.55,.54)*(beat==='4.02'?1:0)})}
    <Zombie key="zombie" position={z} rotationY={3.20-2.92*on(shove,0,.62)} walk={attack?.animDistance??(charge*.52-2.02*shove)} arms={1} armPitch={[-1.10+.53*load-.57*kick,-.63+.95*load-1.08*kick-1.06*secondHit-.37*shove]} lean={.11+.22*kick+.13*secondHit-.51*Math.sin(shove*Math.PI/2)} lookAt={[0,1.76,-.30]}/>
    {Kid({p:sg,yaw:beat==='4.02'?2.95:beat==='4.03'?.45+2.11*on(t,.31,.78):beat==='5.05'?Math.PI:.45,girl:true,t,d:retreat>0&&retreat<1?retreat*1.25:threshold>0&&threshold<1?threshold*.38:seal>0&&seal<1?seal*.52:0,run:beat==='4.02',look:[.14,1.44,.52],face:'fear',at:[sg[0]-.11,.85,sg[2]+.17]})}
    <Poppy position={[sg[0]-.11,.90,sg[2]+.20]} scale={.79}/>
    {repair&&Kid({p:boy,yaw:m?.moving?m.rotationY:1.24,t,d:m?.moving?m.animDistance:0,run:true,look:[-.34,1.54,.065],at:hand,face:'brave'})}
    {repair&&i<=3&&t<(i===3?1.04:100)&&<Lump p={hand}/>}
  </>;
}
