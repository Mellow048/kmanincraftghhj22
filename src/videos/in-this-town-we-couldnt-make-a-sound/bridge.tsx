import { Block, Vox } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, Chip, kick } from './kit';

export const approach:Vec3=[1.52,.04,1.24];
export const dropOff:Vec3=[1.82,.04,.99];
export const chestSide:Vec3=[.03,.02,-3.62];
export const homeSide:Vec3=[.36,.038,2.48];
export const bare:Vec3=[-.15,.02,-2.89];
export const danger:Vec3=[.41,-.10,-.29];
export function Loose({age=-1,slip=0,chip=-1}:{age?:number;slip?:number;chip?:number}){
  return <>
    <group position={add(danger,[.05*slip,-.07*slip-Math.min(6,Math.max(0,age)**2*5.7),-.04*slip])} rotation={[.06*slip+Math.min(2,Math.max(0,age)*2.8),0,.12*slip]}>
      <Vox kind="stoneBrick" tint="#79757d" size={[.81,.245,.65]} tile={.70}/>
      <Block position={[.105,.128,-.07]} size={[.029,.013,.27]} color="#343941"/>
      <Block position={[.03,.128,.066]} size={[.186,.01,.025]} color="#343941"/>
      <Block position={[-.06,.128,.13]} size={[.028,.013,.13]} color="#343941"/>
    </group>
    {chip>=0 && chip<1.25&&Array.from({length:4},(_,i)=><group key={i} rotation={[chip*3,chip*(i+2),0]} position={[-.02-.81*chip-i*.075,-.08-Math.min(5,chip*chip*5),-.38-i*.09]}><Chip at={[0,0,0]}/></group>)}
  </>;
}
export function Signal({age=-1,reverse=false}:{age?:number;reverse?:boolean}){
  return <>{Array.from({length:29},(_,i)=>{
    const n=i/28, z=-3+n*5.7, x=-.15 + (.61+Math.sin(n*5)*.34)*n;
    const flight=reverse?1-n:n;
    const pulse=kick(age,flight*2.28,.40);
    // Nothing floats over the missing floor: route the signal along the surviving edge.
    const tread=z> -1.7&&z<.23;
    return <Block key={i} position={[tread?1.52+Math.cos(i*2)*.13:x+Math.cos(i*2)*.13,tread?.041:.035,z]} size={[.095+(i%3)*.026,.045,.12]} color={pulse>.1?'#b0ffe4':'#38635d'} emissive="#48edc4" emissiveIntensity={.06+1.55*pulse}/>;
  })}</>;
}
