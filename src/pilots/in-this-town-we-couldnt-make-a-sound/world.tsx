import { Block, Dust, Glow, GodRay, LightPool, Vox, Zone } from '../../engine';
import type { Vec3 } from '../../engine';

const Lantern = ({ at }: { at: Vec3 }) => <group position={at}>
  <Vox kind="stoneBrick" size={[.32,.38,.32]} tint="#59454a" />
  <Block size={[.24,.24,.35]} color="#ffd284" emissive="#ffad61" emissiveIntensity={1.1} />
  <Block size={[.36,.24,.24]} color="#ffd284" emissive="#ffad61" emissiveIntensity={1.1} />
</group>;

const Pilaster = ({ at, ruined = false }: { at: Vec3; ruined?: boolean }) => <group position={at}>
  <Vox kind="stoneBrick" size={[1.08,.44,1.05]} position={[0,.22,0]} tint="#454352" />
  <Vox kind="stoneBrick" size={[.75,ruined?2.55:4.7,.82]} position={[0,ruined?1.53:2.74,0]} tint="#494959" />
  <Vox kind="basalt" size={[.84,.22,.88]} position={[0,2.48,0]} tint="#30333d" />
  {!ruined && <Vox kind="stoneBrick" size={[1.04,.35,1.03]} position={[0,5.17,0]} tint="#3d4550" />}
</group>;

const Stall = ({ at, cloth }: { at: Vec3; cloth: string }) => <group position={at}>
  <Vox kind="planks" size={[2,.2,.95]} position={[0,1.07,0]} tint="#826047" />
  <Vox kind="darkPlanks" size={[1.75,.88,.76]} position={[0,.54,-.02]} />
  {[-.9,.9].map(x => <Vox key={x} kind="log" size={[.16,2.83,.17]} position={[x,1.41,-.35]} tint="#5a4c47"/>)}
  {[-.81,-.49,-.17,.15,.47,.79].map((x,i) => <Vox key={x} kind="wool" size={[.31,.12,1.21]} position={[x,2.72,-.05]} tint={i%2?cloth:'#c8aa83'} rotation={[.13,0,0]} tile={.55}/>)}
  <Vox kind="planks" size={[.4,.34,.44]} position={[.58,1.34,-.06]} tint="#b98754" />
  <Lantern at={[-.85,2.27,-.2]}/>
</group>;

export function World() { return <>
<Zone name="market">
  <Vox kind="stoneBrick" position={[0,-.25,-3.5]} size={[26,.5,26]} tint="#474454" />
  {Array.from({length:22},(_,i)=><Vox key={i} kind="wool" tile={.7} position={[-.18+(i%2)*.03,.018,5.7-i*.89]} size={[2.92,.04,.88]} tint={['#5c687b','#627384','#637583'][i%3]} />)}
  <Vox kind="basalt" position={[0,6,-10.3]} size={[36,12,2]} tint="#242c39" tile={1.5} />
  <Vox kind="basalt" position={[-10.5,6,-2]} size={[2,12,22]} tint="#303744" tile={1.5} />
  <Vox kind="basalt" position={[11.5,6,-3]} size={[2,12,24]} tint="#29313e" tile={1.5} />
  {[[-4,0,-7],[4,0,-7],[-4.5,0,-.8],[5.3,0,-.8],[-7,0,-4],[7.3,0,-5]].map((at,i)=><Pilaster key={i} at={at as Vec3} ruined={i===2 || i===5}/>)}
  <Vox kind="stoneBrick" position={[0,5.39,-7]} size={[9.2,.48,.83]} tint="#424652" />
  <Vox kind="basalt" position={[0,4.97,-7.08]} size={[7.7,.24,.64]} tint="#39444d" />
  <Stall at={[-2.85,0,-2.8]} cloth="#a76054"/>
  <Stall at={[3.20,0,-3.18]} cloth="#467c76"/>
  <Lantern at={[-3.93,1.87,-6.53]}/><Lantern at={[4.02,1.87,-6.53]}/>
  {Array.from({length:33},(_,i)=>{
    const x = (i%2?-1:1)*(2.24 + (i*7%19)*.36), z = -9.18+(i*11%37)*.32;
    const width=.3+(i%4)*.13;
    return <group key={i} position={[x,.009,z]}>
      <Vox kind="basalt" size={[width,.052,width*1.37]} tint={i%4?'#244650':'#243e47'} rotationY={i*.6}/>
      <Block position={[.08,.031,-.04]} size={[.07+(i%3)*.038,.012,.076]} color="#57c5b6" emissive="#27adb9" emissiveIntensity={.32}/>
    </group>;
  })}
  <pointLight position={[-2.3,2.7,2.45]} color="#ffdab1" intensity={31} distance={9} />
  <pointLight position={[2.25,2.6,-1.65]} color="#79dfd7" intensity={23} distance={8} />
  <pointLight position={[-2.8,2.0,-6.3]} color="#f4b673" intensity={13} distance={8} />
  <LightPool position={[-2.85,.038,-2.3]} width={2.5} depth={3} color="#f8b16f" opacity={.075}/>
  <Glow position={[4.02,1.87,-6.53]} size={.46} color="#ffc076" opacity={.1} />
  <GodRay position={[4.7,3,-8.8]} width={4} height={7} color="#5ad6c8" opacity={.028}/>
  <Dust position={[0,2.4,-5.8]} area={[12,5,6]} color="#6cb1ae" size={.027} count={22} opacity={.48} />
</Zone>
<Zone name="bridge">
  <Vox kind="stoneBrick" tint="#454452" position={[.55,-.34,-.26]} size={[2.35,.68,3.4]} />
  <Vox kind="stoneBrick" tint="#3d4353" position={[.48,-1.45,-2.7]} size={[4.1,.6,1.2]} />
  <Vox kind="basalt" tint="#473f4a" position={[-.72,1.2,.15]} size={[.68,2.4,.67]} />
  <Vox kind="stoneBrick" tint="#3f4b57" position={[1.88,1.58,-2.4]} size={[.88,3.15,.83]} />
  <Vox kind="basalt" tint="#283846" position={[0,2.3,-5.4]} size={[14,6,1.3]} />
  <Vox kind="wool" tint="#7b818a" position={[.15,.02,1.07]} size={[1.18,.04,.63]} tile={.65} />
  <Vox kind="wool" tint="#717881" position={[-.14,.02,.53]} size={[.46,.04,.41]} tile={.65} />
  <pointLight position={[.2,1.25,.95]} color="#8edbcf" intensity={8} distance={5}/>
  <pointLight position={[2.45,1.6,-2.8]} color="#92bccf" intensity={11} distance={6}/>
</Zone></>; }
