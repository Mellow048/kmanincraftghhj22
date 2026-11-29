import { Block, Dust, Glow, GodRay, LightPool, Torch, Tree, Vox, Zone } from '../../engine';
export function World(){return <>
  <Zone name="mine">
    <Vox kind="stone" position={[0,-.32,0]} size={[10,.64,10]}/>
    <Vox kind="stone" position={[0,1.9,-.75]} size={[10,3.8,1.6]}/>
    <Vox kind="stone" position={[-1.55,1.58,1.2]} size={[.52,3.16,4.2]}/>
    <Vox kind="log" position={[1.44,1.27,.13]} size={[.21,2.54,.25]}/>
    {[[-.23,.69],[.02,.75],[.25,.56],[.32,1.02],[-.27,1.04]].map(([x,y],i)=><Block key={i} position={[x,y,.07]} size={[.16,.12,.055]} color={i%2?"#a38571":"#bb9d86"}/>)}
    <Torch position={[1.36,1.2,.29]} light={4}/>
    <pointLight position={[.34,2.2,2.69]} intensity={10} distance={6.8} color="#fed5aa"/>
  </Zone>
  <Zone name="village">
  <Vox kind="grass" position={[0,-.32,0]} size={[24,.64,23]}/>
  <Vox kind="cobble" tint="#b6afa2" position={[0,.006,1.3]} size={[4.5,.012,9.8]}/>
  <Vox kind="planks" position={[0,-.01,-2.65]} size={[4.6,.09,2.05]}/>
  {[-1,1].map(s=><group key={s}>
    <Vox kind="planks" position={[s*1.52,1.32,-2.02]} size={[1.47,2.64,.27]}/>
    <Vox kind="log" position={[s*.79,1.32,-1.94]} size={[.20,2.64,.27]}/>
    <Torch position={[s*1.38,1.38,-1.79]} light={2}/>
    <Vox kind="stoneBrick" position={[s*2.10,.35,-1.83]} size={[.54,.70,.38]}/>
    <Tree position={[s*5.23,0,-4.16]} height={4.1}/>
    <Vox kind="planks" position={[s*4.42,1.0,-5.05]} size={[2.19,2,1.22]}/>
    <Vox kind="log" position={[s*4.42,2.14,-5.05]} size={[2.63,.28,1.60]}/>
  </group>)}
  <Vox kind="planks" position={[0,2.70,-2.26]} size={[4.9,.28,1.63]}/>
  <Vox kind="log" position={[0,2.90,-2.45]} size={[4.52,.25,1.73]}/>
  <Vox kind="planks" tint="#585d76" position={[0,1.30,-3.44]} size={[4.5,2.57,.21]}/>
  {[2.63,3.62,4.62].map(x=><Vox key={x} kind="log" position={[x,.53,-.91]} size={[.18,1.06,.16]}/>)}
  {[.38,.68].map(y=><Vox key={y} kind="planks" position={[3.60,y,-.91]} size={[2.04,.13,.13]}/>)}
  <Block position={[-1.19,.24,1.19]} size={[.13,.48,.13]} color="#697e4c"/>
  <GodRay position={[-2.2,3.9,-.4]} rotation={[0,0,-.32]} height={5} width={1.4} opacity={.06}/>
  <LightPool position={[0,.019,-1.0]} width={2.8} depth={2.65} opacity={.12}/>
  <Glow position={[1.39,1.74,-1.81]} opacity={.10} size={.45} color="#ffd07f"/>
  <Dust position={[.1,1.2,-1.53]} area={[3,2,1]} count={12} size={.02}/>
  <pointLight position={[-2.4,2.2,-1.31]} color="#ffd0a0" intensity={3} distance={5}/>
  <pointLight position={[2.9,2.8,1.35]} color="#c1dcff" intensity={3} distance={7}/>
  <pointLight position={[.08,2.66,3.44]} color="#ffdcad" intensity={6} distance={7}/>
</Zone>
</>}
