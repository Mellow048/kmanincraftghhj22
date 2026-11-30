import type {ReactNode} from 'react';
import {Tree,Vox,useFilmTime} from '../engine';
import type {V} from './common';

/** The approved opening keeps its old art and silhouette. */
export function PostHookSet({after,children,before=null}:{after:number;children:ReactNode;before?:ReactNode}) {
 return useFilmTime()+1e-6>=after ? <>{children}</> : <>{before}</>;
}

/** A connected hillside, not a second thin platform. Bottoms live below the terrain. */
export function Hillside({ridges,trees}:{ridges:readonly [number,number,number,number,number][];trees:readonly [number,number,number,number][]}) {
 const terraces=ridges.flatMap(([x,z,top,w,d],i)=>{
  if(top<1) return [[x,z,top,w,d] as const];
  // Each tier owns its top face. No broad same-height overlap; the core
  // narrows toward the crest and moves off-center to break the straight rim.
  const sign=i%2===0?1:-1;
  return [[x,z,top*.43,w,d],[x+w*.065*sign,z-d*.055,top*.73,w*.87,d*.83],
   [x-w*.076*sign,z+d*.105,top,w*.60,d*.59]] as const;
 });
 const ground=(x:number,z:number,fallback:number)=>{
  const layers=terraces.filter(([a,b,,w,d])=>Math.abs(x-a)<=w*.5 && Math.abs(z-b)<=d*.5);
  return layers.length?Math.max(...layers.map(([, ,y])=>y),fallback<.08?fallback:-5):Math.min(fallback,0);
 };
 return <>
  {terraces.map(([x,z,top,w,d],i)=><Vox key={i} kind="grass" tint={i%2?'#a7b889':'#bac49e'} position={[x,(top-5)/2,z]} size={[w,top+5,d]}/>)}
  {trees.flatMap(([x,z,y,h],i)=>{
   const ax=x+(i%2?2.55:-3.25),az=z+(i%2?-2.25:2.83);
   return [<Tree key={i} position={[x,ground(x,z,y),z]} height={h}/>,
    ...(i%3===1?[<Tree key={'grove'+i} position={[ax,ground(ax,az,y),az]} height={h*.75}/>] : [])];
  })}
 </>;
}

export function CavernRibs({marks,tint='#6b4c57'}:{marks:readonly [number,number,number,number][];tint?:string}){
 return <>{marks.map(([x,z,h,w],i)=>{
  const p:V=[x,h/2-4.7,z];
  return <group key={i}>
   <Vox kind="basalt" tint={tint} position={p} size={[w,h,3.8+i%3*.37]}/>
   <Vox kind="basalt" tint={tint} position={[x+(x<0?-.51:.51),p[1]+2.3,z+.53]} size={[w+.74,h*.71,2.9]}/>
   {i%2===0&&<Vox kind="magma" position={[x,-2.61,z-1.82]} size={[w*.79,.41,.34]}/>}
  </group>;
 })}</>;
}
