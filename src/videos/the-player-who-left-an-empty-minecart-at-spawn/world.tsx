import {LoreSets} from '../../serverlore-batch/lore';
import {Hillside} from '../../serverlore-batch/terrain';
import {Block, Dust, Glow, GodRay, LightPool, Sign, Torch, Tree, Vox, Zone} from '../../engine';
import {House} from '../../serverlore-batch/common';
export function Track({z,x=0,powered=false}:{z:number;x?:number;powered?:boolean}){return <group position={[x,0,z]}>
 {[0,1,2].map(i=><Vox key={i} kind="planks" position={[0,.018,-.33+i*.33]} size={[1.08,.035,.098]} tint="#8d6044"/>)}
 {[-1,1].map(s=><Block key={s} position={[.323*s,.041,0]} size={[.065,.059,.996]} color={powered?'#d6a649':'#99a5ad'} metalness={.35}/>)}
</group>}
export function World(){return <>
 <LoreSets film="cart"/>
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
  <Vox kind="planks" position={[-2.78,.08,13.3]} size={[.78,.16,4.68]}/>
  <Torch position={[-2.80,.57,14.7]} light={2}/>
  <LightPool position={[0,.018,13.2]} width={4.4} depth={4.8} opacity={.16}/>
  <Glow position={[-2.80,1.04,14.7]} opacity={.13} size={.68} />
  <GodRay position={[3.3,4.6,14.6]} height={7} width={1.3} opacity={.06}/>

   <Hillside ridges={[[0,0,-.08,116,110],[-20,-15,3.41,13,26],[19,8,2.74,15,25],[-26,17,5.8,18,23],[21,27,4.6,17,18],[0,-32,3.1,18,13],[9,37,6.5,30,17]]}
    trees={[[4,-19,0,5.3],[-17,-13,3.41,5.9],[21,3,2.74,5.7],[17,12,2.74,5.3],[-23,21,5.8,5.7],[-28,17,5.8,5.5],[-4,-32,3.1,6],[6,-33,3.1,5.1],[12,32,6.5,5.7]]}/>
   <House p={[7,0,18.19]} color="#a78964"/><House p={[-6.6,0,19.1]} color="#9b7650"/>

  <Vox kind="log" position={[2.43,.83,-9.27]} size={[.14,1.66,.15]} />
  <Sign position={[2.43,1.63,-9.37]} rotationY={Math.PI} width={.96} height={.43} title="SPAWN" bg="#cfaa79" fg="#342719" />
  <Sign position={[2.43,1.63,-9.17]} width={.96} height={.43} title="SPAWN" bg="#cfaa79" fg="#342719" />
  <Vox kind="stone" position={[1.24,.013,-10.11]} size={[.72,.022,5.45]} tint="#978b7b" />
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
