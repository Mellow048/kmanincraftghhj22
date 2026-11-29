import { Block, LightPool, PixelText, SolidBox, Torch, Vox, Zone, blendPose, defineFilm, gaitPose, getPose, moveBetween, storyScene, type ShotSubject, type StoryShot, type Timing, type Vec3 } from '../../engine';
import { Felint } from '../../../Topics/Explainer';
import { LoadChest, aimHand, between, ease, grip } from './blocking';

const id = 'felint-opening-proof';
export const left: Vec3 = [-.66,.025,0], right: Vec3 = [.66,.025,0];
export const mintChest = (key: string): ShotSubject => ({ key, center:[0,.45,0],size:[.95,1.03,.91] });
export const mintLead: ShotSubject = {key:'felint',center:[0,.80,0],size:[.72,1.61,.62],body:[.24,1.65]};
const gem: ShotSubject = {key:'deposit',center:[0,.10,0],size:[.34,.25,.27]};
export const MintWorld = () => <Zone name="mint">
  <Vox kind="stoneBrick" position={[0,-.24,-.7]} size={[13,.48,13]} />
  <Vox kind="stoneBrick" position={[0,2.1,-3.08]} size={[9,4.2,.52]} tint="#c8b99d" />
  {[-2.74,-1.78,1.78,2.74].map(x => <Vox key={x} kind="log" position={[x,1.8,-2.62]} size={[.2,3.6,.26]} />)}
  <Vox kind="planks" position={[0,2.9,-2.74]} size={[5.8,.28,.31]} />
  <Block position={[0,2.55,-2.76]} size={[1.65,.42,.13]} color="#385670" />
  <PixelText text="MINT" position={[0,2.55,-2.683]} height={.26} color="#ffe5a2" />
  {[-1.66,1.66].map(x => <Torch key={x} position={[x,1.47,-2.53]} light={1.1} />)}
  <LightPool position={[0,.009,.45]} width={4.6} depth={3.2} color="#fce1a1" opacity={.25} />
</Zone>;

export function Emeralds({count=4}:{count?:number}) {
  return <>{Array.from({length:count},(_,i)=><group key={i} position={[(i%3-1)*.09,.045+Math.floor(i/3)*.09,0]} rotation={[0,.4+i*.14,.15]}>
    <Block size={[.085,.084,.072]} color="#25db89" emissive="#12663c" emissiveIntensity={.34} />
    <Block position={[.015,.025,.038]} size={[.039,.025,.008]} color="#c7ffbb" />
  </group>)}</>;
}
export const seated = (pos:Vec3): Vec3 => [pos[0], pos[1]+.39,-.10];
export const depositAction = (deposit: boolean, contact: number) => {
  const set = deposit ? right : left;
  const side = deposit ? 1 : -1;
  const yaw = -side * 2.18;
  const at = (t: number) => {
    const step = moveBetween([set[0]+side*.98,0,1.30], [set[0]+side*.54,0,.71], t, contact-.85, contact-.23);
    const crouch = ease(t,contact-.45,contact-.05)*(1-ease(t,contact+.15,contact+.55));
    const base = blendPose(step.moving ? gaitPose('walk',step.animDistance) : getPose('idle',0),getPose('crouch',0),crouch);
    const pose=aimHand(step.position,yaw,base,1,[set[0]+side*.13,.80,.22],.38+.62*ease(t,contact-.57,contact-.05)*(1-ease(t,contact+.16,contact+.62)));
    return {pos:step.position, pose, move:step};
  };
  const release = at(contact);
  const origin = grip(release.pos,yaw,release.pose);
  return (t:number) => {
    const a=at(t); const fly = ease(t,contact,contact+.25);
    return { ...a, yaw, drop: t<contact ? grip(a.pos,yaw,a.pose) : between(origin,seated(set),fly), arrived:t>=contact+.25 };
  };
};
const cold = depositAction(false,.78), repeat=depositAction(true,9.14);

export const receiptSpot = (i: number, selected: boolean): Vec3 => [(selected?1-i:i-1)*.24,.43,.22];
export function Account({selected, pos, amount, payment=0, rounds, plate}: {selected: boolean; pos:Vec3; amount:number; payment?: number; rounds?: readonly number[]; plate?: string}) {
  const side=selected?1:-1;
  return <>
    <LoadChest position={pos} open={1} lidless colour={selected ? '#ba9560':'#a48154'} />
    <Block position={[pos[0],.195,.463]} size={[.69,.26,.028]} color={selected?'#196a56':'#344b90'} />
    <PixelText text={String(amount)} position={[pos[0],.196,.481]} height={.213} />
    <SolidBox name="chest base" position={[pos[0],.25,0]} size={[.92,.46,.86]} />
    {plate && <>
      <Block position={[0,.344,.467]} size={[.75,.115,.026]} color="#352c26" />
      <PixelText text={plate} position={[0,.35,.482]} height={.084} maxWidth={.68} />
    </>}
    {rounds?.map((n,i) => <group key={i} position={receiptSpot(i, selected)} scale={.72}><Emeralds count={n} /></group>)}
    {payment > 0 ? <group position={[pos[0]+.12,.425,.19]}><Emeralds count={payment} /></group> : null}
    <Vox kind="cobble" position={[side*.65,.35,-.23]} size={[.25,.7,.32]} />
    <SolidBox name="mint hopper support" position={[side*.65,.35,-.23]} size={[.25,.7,.32]} />
    <Block position={[side*.66,.78,-.23]} size={[.32,.26,.34]} color="#656d76" metalness={.4} />
    <Block position={[side*.464,.675,-.17]} size={[.31,.07,.29]} rotation={[0,0,side*.31]} color="#b5bcbe" metalness={.49} />
    <Block position={[side*.66,.82,-.052]} size={[.12,.075,.04]} color="#f1c268" emissive="#e3a83f" emissiveIntensity={.6} />
  </>;
}
function stage(t:number) {
  const placing=t<2.5||t>=8.0333;
  const a=placing?(t<2.5?cold(t):repeat(t)):null;
  const path=moveBetween([-1.18,0,1.14],[1.07,0,.98],t,4.13,5.54);
  const check = a ?? {pos:path.position, move:path, yaw:1.55 + 2.2*ease(t,5.3,5.9) + 2.5*ease(t,6.08,6.76), pose:blendPose(path.moving?gaitPose('walk',path.animDistance):getPose('idle',0), getPose('crouch',0), .42*ease(t,5.1,5.91)*(1-ease(t,7.36,8.02)))};
  const pay= t>=2.61 && t<8.0333;
  const fly=(start:number)=>ease(t,start,start+.40);
  const leftPaid=pay&&t>=3.04, rightPaid=pay&&t>=3.58;
  return <>
    <Felint key="felint" showNameTag={false} position={check.pos} rotationY={check.yaw} pose={check.pose} animation={check.move.moving?'walk':'idle'} animDistance={check.move.animDistance} breath={0} weightShift={0} plantFeet
      lookAt={t<2.5?seated(left):t>=6.30&&t<8.0333?[2.80,1.65,3.27]:seated(right)} face={t>3.58&&t<7.5?'wow':'calm'} shadow />
    <group key="left" position={left}><Account selected={false} pos={[0,0,0]} amount={leftPaid?112:t<2.5&&!a?.arrived?0:64} payment={leftPaid?4:0} /></group>
    <group key="right" position={right}><Account selected pos={[0,0,0]} amount={rightPaid?125:t>=8.0333&&!a?.arrived?0:64} payment={rightPaid?7:0} /></group>
    {t>=2.5 ? <group position={seated(left)}><Emeralds /></group> : null}
    {t<8.0333 ? <group position={seated(right)}><Emeralds /></group> : null}
    {a ? <group key="deposit" position={a.drop}><Emeralds /></group> : null}
    {pay && t<3.58 ? <>
      <group key="pay-left" position={between([left[0]-.43,.70,-.15],[left[0]+.12,.43,.19],fly(2.64))} visible={!leftPaid}><Emeralds count={4} /></group>
      <group key="pay-right" position={between([right[0]+.43,.70,-.15],[right[0]+.12,.43,.19],fly(3.18))}><Emeralds count={7} /></group>
    </> : null}
  </>;
}
const timing: Timing={fps:30,duration:10,cues:[
  ['stack',0,2.5], ['yield',2.5,4.2], ['compare',4.2,6.1], ['title',6.1,8.0333], ['setup',8.0333,10],
].map(([id,start,end])=>({id:String(id),start:Number(start),end:Number(end),text:''})),words:[]};
export const mintOpeningShots: StoryShot[] = [
  {cue:'stack',zone:'mint',from:[1.36,2.55,5.24],to:[1.37,2.61,3.39],target:[-1.08,.91,.72],targetTo:[-.82,.85,.34],fov:55,subjects:[mintLead,gem,mintChest('left')] ,note:'Start with emeralds in his grip. Keep the right stack in view as Felint seats the equal left stack.',stage:t=>stage(t)},
  {cue:'yield',zone:'mint',from:[.06,4.06,3.01],to:[-.16,3.62,3.32],target:[0,.49,-.12],fov:61,subjects:[mintChest('left'),mintChest('right'),{key:'pay-left',center:[0,.12,0],size:[.32,.27,.27],active:[.15,.50]},{key:'pay-right',center:[0,.12,0],size:[.32,.27,.27],active:[.20,1.07]}],note:'Cut above the mint chutes: coins come from the machines, in unequal loads, while Felint adds nothing.',stage:t=>stage(t+2.5)},
  {cue:'compare',zone:'mint',from:[-1.5,2.15,5.72],to:[.74,2.27,5.76],target:[-.32,.85,.59],targetTo:[.40,.89,.57],fov:56,subjects:[mintLead,mintChest('left'),mintChest('right')],note:'Track him crossing toward 125. See him stop and turn when he catches the mismatch.',stage:t=>stage(t+4.2)},
  {cue:'title',zone:'mint',from:[2.77,2.33,3.80],to:[3.09,1.99,3.59],target:[.58,.83,.53],fov:57,subjects:[mintLead,mintChest('right')],note:'Reverse the angle to catch Felint lowering himself beside the taller pile and following it with his eyes.',stage:t=>stage(t+6.1)},
  {cue:'setup',zone:'mint',from:[-1.38,2.59,5.18],to:[-1.37,2.62,3.48],target:[1.12,.88,.70],targetTo:[.86,.85,.33],fov:55,subjects:[mintLead,gem,mintChest('right')],note:'Return to the original deposit on the other side. The dial only changes once the held stack lands.',stage:t=>stage(t+8.0333)},
];
const scene=storyScene(timing,{id:'mint',title:'Physical deposit and payoff',shots:mintOpeningShots});
export const felintProof = defineFilm({id,title:'Felint — opening directing proof',pictureCheck:true,World:MintWorld,scenes:[scene],look:'overworld-golden',post:{shaders:'vibrant-day'},audio:{src:'audio/compound-interest-explained-using-minecraft/mix.mp3'}});
