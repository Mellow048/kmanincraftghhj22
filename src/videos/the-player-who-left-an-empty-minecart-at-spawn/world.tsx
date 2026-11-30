import {Block, Dust, Glow, GodRay, LightPool, Torch, Tree, Vox, Zone} from '../../engine';
import {House} from '../../serverlore-batch/common';
export function Track({z,x=0,powered=false}:{z:number;x?:number;powered?:boolean}){return <group position={[x,0,z]}>
 {[0,1,2].map(i=><Vox key={i} kind="planks" position={[0,.018,-.33+i*.33]} size={[1.08,.035,.098]} tint="#8d6044"/>)}
 {[-1,1].map(s=><Block key={s} position={[.323*s,.041,0]} size={[.065,.059,1.002]} color={powered?'#d6a649':'#99a5ad'} metalness={.35}/>)}
</group>}
export function World(){return <>
 <Zone name="track">
  <Vox kind="grass" position={[0,-.40,0]} size={[29,.8,43]}/>
  <Vox kind="stone" tint="#8d8881" position={[0,.008,0]} size={[1.46,.019,34]}/>
  {Array.from({length:34},(_,i)=>i-16).filter(z=>z!==2).map(z=><Track key={z} z={z} powered={z%5===0}/>)}
  {[[3.8,8.1],[4.4,-5.5],[-3.8,3],[-4.8,10],[5.8,13],[-6.7,-6],[3.6,-12]].map(([x,z],i)=><Tree key={i} position={[x,0,z]} height={3.5+(i%3)*.52}/>) }
  {[-1,1].map(k=><group key={k}>
    <Vox kind="grass" position={[k*8,.45,-1]} size={[7,1,16.4]}/>
    <Vox kind="grass" position={[k*10.8,1.18,2.8]} size={[7.11,.51,10.9]}/>
    <Vox kind="stone" position={[k*3.38,.27,6.1]} size={[.82,.52,.62]}/>
  </group>)}
  <House p={[3.55,0,16.0]} /><House p={[-3.90,0,16.7]} color="#ced09c"/>
  <Vox kind="planks" position={[-1.60,.08,13.3]} size={[1.56,.16,4.68]}/>
  <Torch position={[-2.02,.57,14.7]} light={2}/>
  <LightPool position={[0,.018,13.2]} width={4.4} depth={4.8} opacity={.16}/>
  <Glow position={[-2.02,1.04,14.7]} opacity={.13} size={.68} />
  <GodRay position={[3.3,4.6,14.6]} height={7} width={1.3} opacity={.06}/>
  <Dust position={[0,1.1,7]} area={[6,3.2,22]} count={11}/>
 </Zone>
 <Zone name="bed">
  <Vox kind="planks" position={[0,-.16,0]} size={[7,.32,7]}/>
  <Vox kind="planks" position={[0,1.45,-2.81]} size={[7,2.9,.22]}/>
  <Vox kind="log" position={[2.87,1.42,-.92]} size={[.22,2.83,1.98]}/>
  <Torch position={[-1.82,1.17,-2.59]} light={2}/>
  <pointLight position={[.64,2.5,2.2]} color="#ffc994" intensity={9} distance={6}/>
 </Zone>
</>}
