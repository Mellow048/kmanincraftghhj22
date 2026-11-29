import { Block, PixelText, moveBetween, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { Chest, EliteLead, Felint } from './kit';

type Setup = 'pair' | 'left' | 'right' | 'walk';
// Camera focus, opening-to-closing balances, and the money you physically see move.
const beats: Record<string, [Setup, number, number, number, number, number ]> = {
  equal:['pair',64,64,64,64,0],
  extra:['pair',64,64,112,125,9],
  why:['right',112,125,112,125,0],
  title:['pair',112,125,112,125,0],
  deposit:['walk',0,0,64,64,4],
  same:['pair',64,64,64,64,0],
  rate:['right',64,64,64,64,0],
  demo:['right',64,64,64,64,0],
  first:['pair',64,64,64,64,4],
  sixteen:['left',64,64,64,64,4],
  eighty:['pair',64,64,80,80,4],
  equal80:['pair',80,80,80,80,0],
  start:['left',80,80,80,80,0],
  flat:['left',80,80,96,80,4],
  left112:['left',96,80,112,80,4],
  stacks:['left',112,80,112,80,0],
  now:['right',112,80,112,80,0],
  retain:['right',112,80,112,80,0],
  twenty:['right',112,80,112,100,5],
  right100:['right',112,100,112,100,0],
  twentyfive:['right',112,100,112,125,6],
  final:['right',112,125,112,125,0],
  compare:['pair',112,125,112,125,0],
  earned:['right',112,125,112,125,0],
  withdraw:['right',112,80,112,64,-4],
  reset:['right',112,64,112,64,0],
  same16:['right',112,64,112,80,4],
  explain:['right',112,80,112,80,0],
  restore:['pair',112,80,64,64,-4],
  follow:['walk',64,64,64,64,0],
  loop:['pair',64,64,64,64,0],
};
const f: ShotSubject = {key:'felint',center:[0,.89,0],size:[.75,1.8,.65],body:[.27,1.64]};
const tray = (key:string):ShotSubject => ({key,center:[0,.56,0],size:[1.11,1.34,1.31]});
const walk = (a:Vec3,b:Vec3,p:number) => moveBetween(a,b,p,0,1);
function Bundle({position,n}:{position:Vec3;n:number}) {
  return <group position={position}>{Array.from({length:n},(_,i)=><Block key={i} position={[(i%3-1)*.106,.039+Math.floor(i/3)*.091,0]} size={[.092,.07,.105]} rotation={[0,.45,0]} color="#2ada86" emissive="#0b663c" emissiveIntensity={.25} metalness={.23} />)}</group>;
}
function Account({balance,side,lid,p,amount,tag,receipt}:{balance:number;side:number;lid:number;p:number;amount:number;tag:string;receipt?:string}) {
  const z = .53;
  const interest = balance < 80 ? [] : side < 0 ? [4,4,4].slice(0,Math.round((balance-64)/16)) : balance >= 125 ? [4,5,6] : balance >= 100 ? [4,5] : [4];
  const colour = side < 0 ? '#455ea0' : '#15734e';
  return <>
    <Chest position={[0,0,-.17]} scale={.87} open={lid} />
    <Block position={[0,.72,-.48]} size={[.96,.36,.084]} color={colour} />
    <PixelText text={`${balance}`} position={[0,.72,-.431]} height={.31} />
    <Block position={[0,1.02,-.48]} size={[.91,.21,.075]} color="#4d3422" />
    <PixelText text={tag || (side<0 ? 'START' : 'NOW')} position={[0,1.02,-.435]} height={.142} maxWidth={.86} />
    {receipt ? <PixelText text={receipt} position={[0,.29,.59]} height={.16} color="#ddffc9" /> : null}
    {interest.map((n,i)=><Bundle key={i} position={[(i-1)*.31,0,z]} n={n} />)}
    {amount !== 0 && p < .98 ? <Bundle position={[0, amount>0 ? 1.32*(1-p)**2 : .78*p, z - .38*(1-p)]} n={Math.abs(amount)} /> : null}
  </>;
}
const loopPose = {from:[0,2.45,6.65] as Vec3,target:[0,1.31,-.23] as Vec3};
export function setShot(id: string, i: number): Omit<StoryShot, 'cue' | 'note'> {
  const tag=id.split('.')[1], [setup,l0,r0,l1,r1,amount]=beats[tag];
  const side=setup==='left'?-1:setup==='right'?1:0;
  const x=side*.85, angle=i%2?-1:1;
  const close=side!==0, intro=tag==='equal', outro=tag==='loop';
  const diagonal = i%3 === 1;
  const a:Vec3=close?[x+angle*(diagonal?2.45:.63),2.5+i%3*.22,diagonal?3.8:4.2]:[angle*(diagonal?3.7:.39),2.48+(i%3)*.34,diagonal?6.55:7.38];
  const b:Vec3=close?[x+angle*(diagonal?2.21:-.26),2.12+i%3*.22,diagonal?3.72:3.85]:[angle*(diagonal?3.25:-.56),2.1+(i%3)*.34,diagonal?6.48:7.04];
  const aim:Vec3=[x,close?1.24:1.34,-.22];
  return {zone:'exchange',grade:'vibrant-day',
    from:intro?loopPose.from:a,to:outro?loopPose.from:b,target:intro||outro?loopPose.target:aim,
    fov:49 as const,handheld:0,ease:'inOutSine' as const,
    subjects:close?[tray(side<0?'left':'right')]:[f,tray('left'),tray('right')],
    stage:(t,{p})=>{
      const motion = Math.max(0, Math.min(1,(p-.07)/.83));
      const snap = (s:number,e:number)=>s===e?s:s<e?(p<.45?s:p<.75&&e-s===32?s+16:e):(p<.51?s:e);
      const travel = ['deposit','same','first','start','now','explain','left112','follow'].includes(tag);
      const person = travel?walk([x*.3-.57,0,-1.63],[x*.3+.55,0,-1.58],motion):null;
      const lid = intro ? motion : outro ? 1-motion : 1;
      const samePose = intro && t===0 || outro && motion===1;
      return <>
        <Felint key="felint" showNameTag={false} position={person?.position ?? [samePose ? 0 : x*.52,0,-1.53]} rotationY={person?.rotationY ?? -.18}
          animation={person?.moving?'walk':samePose?'idle':p<.46?'point':'reach'} animDistance={person?.animDistance}
          time={samePose?0:t} lookAt={[x,1.05,0]} face="smile" />
        {tag==='demo'?<EliteLead position={[1.75,0,-1.65]} rotationY={-.40} animation="point" time={t} />:null}
        <group key="left" position={[-.84,.63,0]}><Account balance={snap(l0,l1)} side={-1} lid={lid} p={motion} amount={!close||side<0 ? amount:0} tag="" receipt={['sixteen','flat','left112'].includes(tag) ? '+16' : undefined} /></group>
        <group key="right" position={[.84,.63,0]}><Account balance={snap(r0,r1)} side={1} lid={lid} p={motion} amount={!close||side>0 ? amount:0} tag={tag==='rate'?'25%':tag==='demo'?'DEMO RATE':''} receipt={tag==='twenty'?'+20':tag==='twentyfive'?'+25':tag==='same16'?'+16':undefined} /></group>
      </>;
    },
  };
}
