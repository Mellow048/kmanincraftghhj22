import {CavernRibs, PostHookSet} from '../../serverlore-batch/terrain';
import {Block, Dust, Glow, GodRay, LightPool, Torch, Vox, Zone} from '../../engine';
import {NetherPortal} from '../in-this-town-nobody-wears-gold/kit';
export function World(){return <>
 <Zone name="bridge">
  <PostHookSet after={5.7} before={<Vox kind="lava" position={[0,-2.42,0]} size={[28,.17,27]}/>}>
   <Vox kind="lava" position={[0,-2.42,0]} size={[90,.17,87]}/>
  </PostHookSet>
  <Vox kind="stoneBrick" tint="#864e44" position={[0,-.25,-.3725]} size={[3.02,.50,8.305]} />
  <Vox kind="basalt" position={[0,-1.08,5.92]} size={[8.4,2.16,4.28]} />
  <Vox kind="basalt" position={[0,-1.0,-6.58]} size={[7,2,4.11]} />
  <Vox kind="basalt" position={[-1.06,.53,4.16]} size={[.83,1.06,.91]} />
  <Vox kind="magma" position={[0,-.35,8.03]} size={[10,.6,3.10]} />
  {[[-4.1,-4.6,7.7],[-5.2,2.7,4.9],[5.3,1.5,5.8],[4.9,8.2,8.2],[-4.8,8.8,8.0],[4.76,-6.2,3.7]].map(([x,z,h],i)=><group key={i}>
    <Vox kind="basalt" position={[x,h*.5-2.33,z]} size={[1.3+i*.17,h,1.78]}/><Vox kind="magma" position={[x,-1.92,z+1.30]} size={[1.6,.59,1.49]}/>
  </group>)}
  <Vox kind="basalt" position={[0,3.96,9.88]} size={[19,13.2,2.22]}/>
  <Vox kind="basalt" position={[-6.68,2.21,1.44]} size={[1.72,7.39,22]}/>
  {[[-3.21,-5.15],[-3.36,3.72],[3.30,-2.05],[3.42,5.16]].map(([x,z],i)=><Glow key={i} position={[x,-1.19,z]} color="#ff623a" size={2.3} opacity={.12}/>)}
  <NetherPortal position={[0,-.50,-7.26]} lit={1} />
  <LightPool position={[0,.018,-4.6]} width={3.2} depth={4} color="#cb73ff" opacity={.24}/>
  <PostHookSet after={5.7}>
   <CavernRibs marks={[[10,-10,11,5],[12,-2,15,6],[14,7,13,6],[9,16,16,7],[-12,-12,13,5],[-13,5,12,6],[-10,-19,17,7],[0,-22,12,8],[10,-20,13,6]]}/>
   {[-2.82,.66,3.17].map((z,i)=><group key={'bridge-peer'+i}>
    <Vox kind="basalt" tint="#774a43" position={[0,-1.43,z]} size={[2.23,1.86,.58]}/>
    <Vox kind="stoneBrick" tint="#785f52" position={[0,-.61,z]} size={[2.62,.39,.72]}/>
   </group>)}
   <Vox kind="lava" position={[8.52,2.53,11.6]} size={[.81,10.1,1.17]}/>
   <Vox kind="basalt" tint="#705065" position={[0,8.14,-18]} size={[36,1.7,3.7]}/>
   <Vox kind="basalt" tint="#705065" position={[9.7,9.84,1]} size={[10,2.4,31]}/>
  </PostHookSet>
  <GodRay position={[4.2,4.2,8]} height={7.1} width={2.1} opacity={.055} color="#fa8460"/>
  <Dust position={[0,1.32,.27]} area={[9,4.2,16]} count={29} color="#fa9470" size={.038}/>
  <pointLight position={[1.54,3.14,.07]} color="#ffc3a0" intensity={15} distance={13}/>
  <pointLight position={[.02,2.35,5.82]} color="#f9c982" intensity={9} distance={11}/>
 </Zone>
 <Zone name="gate">
  <Vox kind="stoneBrick" tint="#6b4c4c" position={[0,-.32,0]} size={[6,.64,9.4]}/>
  <Vox kind="basalt" position={[-2.85,1.64,-.56]} size={[.44,3.28,8.4]}/>
  <Vox kind="basalt" position={[2.85,1.64,-.56]} size={[.44,3.28,8.4]}/>
  <Vox kind="basalt" position={[0,3.29,-.60]} size={[6.16,.28,8.4]}/>
  <NetherPortal position={[0,-.52,-4.15]} lit={1} />
  <Torch position={[-2.56,1.39,1.11]} light={2}/><Torch position={[2.55,1.55,1.28]} light={2}/>
  <Block position={[-1.42,.33,-1.77]} size={[1.14,.66,.62]} color="#80644d"/>
  <pointLight position={[.14,2.37,2.52]} color="#ffcda1" intensity={12} distance={8}/>
 </Zone>
</>}
