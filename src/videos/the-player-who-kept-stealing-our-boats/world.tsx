import {LoreSets} from '../../serverlore-batch/lore';
import {Hillside, PostHookSet} from '../../serverlore-batch/terrain';
import {Block, Dust, Glow, GodRay, LightPool, Torch, Tree, Vox, Water, Zone} from '../../engine';
import {House, WoodBridge, pt} from '../../serverlore-batch/common';

export function World(){return <>
 <LoreSets film="boats"/>
 <Zone name="river">
  <PostHookSet after={3.0333} before={<Water position={[0,-.43,0]} size={[42,.13,15.8]} tint="#347d9a"/>}>
   <Water position={[0,-.43,0]} size={[112,.13,15.8]} tint="#347d9a"/>
  </PostHookSet>
  {[-1,1].map(s=><group key={s}>
    <Vox kind="sand" position={[0,-.34,s*8.54]} size={[41,.64,3.6]} />
    <Vox kind="grass" position={[0,-.36,s*16.8]} size={[40,.73,15.3]} />
    <Vox kind="cobble" tint="#998b72" position={[0,.014,s*12.4]} size={[2.0,.022,7.8]} />
    <WoodBridge p={[0,.09,s*6.04]} len={4.4} w={2.68} />
    {[-1,1].map(x=><group key={x}>
     <Vox kind="log" position={[x*1.18,.27,s*4.0]} size={[.19,.89,.19]} />
     <Torch position={[x*1.28,.61,s*6.68]} light={2} />
     <LightPool position={[x*.91,.1,s*5.30]} width={2.2} depth={2.7} opacity={.2} color="#e7a765" />
    </group>)}
  </group>)}
  {[[4.8,10],[-5.3,12],[8.0,8.9],[-6.2,-9],[6.9,-9.4],[-7.5,-15],[5.3,-14]].map(([x,z],i)=><Tree key={i} position={pt(x,z)} height={3.4+(i%3)*.66} />)}
  <House p={[3.25,0,11.5]} /><House p={[-4.15,0,16.4]} color="#987455" />
  <Vox kind="grass" position={[.7,.22,16]} size={[8,.52,3.6]} />
  <Vox kind="grass" position={[1.0,.68,19.1]} size={[11,.53,3.27]} />
  {[-4.2,3.4].map(x=><Vox key={x} kind="stone" position={[x,-.12,-2.4]} size={[.63,.55,.41]} />)}
  <PostHookSet after={3.0333}>
   <Hillside ridges={[[0,27,.035,82,34],[0,-27,.062,83,34],[-24,18,2.75,20,11],[25,-16,3.61,19,11],[14,28,5.81,17,15],[-20,-30,6.45,25,13],[19,35,8.11,26,13]]}
    trees={[[9,15,.035,4.5],[-13,12,.035,5.6],[-22,17,2.75,5.4],[-26,21,2.75,5.7],[22,-16,3.61,5.2],[27,-17,3.61,5.6],[12,29,5.81,5.4],[-14,-30,6.45,6.1],[-23,-29,6.45,5.1]]}/>
   <House p={[8.3,.035,18.7]} color="#9f865f"/><House p={[-8.9,.062,-20.4]} color="#b98a68"/>
  </PostHookSet>
  <Glow position={[1.28,.90,6.68]} size={.50} color="#ffbd67" opacity={.11} />
  <GodRay position={[-3.4,4.5,7.3]} height={6} width={1.40} opacity={.055} />
  <Dust position={[0,.42,-1]} area={[12,1.42,11]} count={20} color="#a8d7db" size={.038} />
 </Zone>
 <Zone name="shelter">
  <Vox kind="sand" position={[0,-.33,1.3]} size={[20,.66,10.1]} />
  <Vox kind="grass" position={[0,-.32,-6.0]} size={[25,.64,5.6]} />
  <Water position={[0,-.4,9.4]} size={[23,.12,6.3]} tint="#326e92" />
  {[-1,1].map(s=><group key={s}>
    <Tree position={[s*5.5,0,-2]} height={4.5} />
    <Vox kind="log" position={[s*2.68,1.12,-1.92]} size={[.25,2.24,.28]} />
    <Torch position={[s*2.57,1.25,-1.7]} light={3} />
  </group>)}
  <Vox kind="planks" position={[0,2.36,-2.51]} size={[6.12,.2,1.61]} />
  <Vox kind="planks" position={[0,1.12,-3.18]} size={[5.8,2.24,.26]} />
  <Vox kind="log" position={[0,2.54,-2.71]} size={[6.32,.19,1.42]} />
  <PostHookSet after={5.2333}>
   <Hillside ridges={[[1,-20,-.04,77,30],[-17,-11,2.85,15,12],[14,-15,3.73,16,13],[2,-28,7.2,30,15]]}
    trees={[[8,-9,-.04,5.8],[-16,-11,2.85,5.6],[14,-12,3.73,5.1],[19,-13,3.73,5.2],[-3,-27,7.2,6.1]]}/>
   <House p={[-7.5,-.04,-9.4]} color="#a27a51"/>
  </PostHookSet>
  <LightPool position={[0,.012,-.87]} width={7.5} depth={4.6} color="#ffcd91" opacity={.17} />
  <pointLight position={[0,2.21,.81]} intensity={15} distance={8} color="#ffe0ad"/>
  <Block position={[3.08,.12,1.51]} size={[.37,.23,.43]} color="#978875" />
 </Zone>
</>}
