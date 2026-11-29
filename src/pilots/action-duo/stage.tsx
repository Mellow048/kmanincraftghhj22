import { Block, Torch, Tree, Vox, type Timing, type Vec3 } from '../../engine';

export function clock(cuts:number[],duration:number):Timing {
  return {fps:30,duration,words:[],cues:cuts.map((start,i)=>({id:`beat-${i}`,start,end:cuts[i+1]??duration,text:''}))};
}
export function VillageHut({position,open=0}:{position:Vec3;open?:number}) {
  return <group position={position}>
    <Vox kind="cobble" position={[0,.22,0]} size={[3.45,.44,.52]} />
    {[-1,1].map(k=><group key={k}>
      <Vox kind="planks" position={[k*1.09,1.28,0]} size={[1.27,1.68,.39]} tint="#e39962" />
      <Vox kind="log" position={[k*1.66,1.30,.175]} size={[.24,2.57,.28]} />
      <Block position={[k*1.15,1.50,.215]} size={[.44,.46,.048]} color="#613e47" />
      <Block position={[k*1.15,1.51,.246]} size={[.34,.35,.028]} color="#ffa46c" emissive="#ff9d58" emissiveIntensity={.35} />
      <Block position={[k*1.15,1.51,.267]} size={[.046,.37,.033]} color="#6c453f" />
    </group>)}
    <Block position={[0,1.31,-.16]} size={[.94,1.74,.07]} color="#392f49" />
    <group position={[-.45,.43,.31]} rotation={[0,-open*1.82,0]}><Vox kind="planks" position={[.44,.87,0]} size={[.86,1.74,.075]} tint="#754a3e" /><Block position={[.71,.84,.063]} color="#ffc269" size={[.11,.105,.075]} /></group>
    {Array.from({length:4},(_,i)=><Vox key={i} kind="planks" position={[0,2.18+i*.29,-i*.14]} size={[3.85-i*.55,.30,.88]} tint={i%2?'#845366':'#9a5b65'} />)}
    <Torch position={[-.64,1.60,.34]} light={1.1} />
  </group>;
}
export function GreenFloor({color='#8ebd62',path=3.3}:{color?:string;path?:number}) {
  return <>
    <Vox kind="grass" position={[0,-.36,0]} size={[18,.72,18]} tint={color} />
    <Vox kind="stone" position={[0,.01,1]} size={[path,.019,12]} tint="#9b8c87" />
    {[[-3.5,-1.89],[3.76,-2.39],[-4.65,-3.7],[4.81,-4.3]].map(([x,z],i)=><Tree key={x} position={[x,0,z]} height={3.9+i*.32} leaf={i%2?'#3c735c':'#578056'} />)}
  </>;
}
