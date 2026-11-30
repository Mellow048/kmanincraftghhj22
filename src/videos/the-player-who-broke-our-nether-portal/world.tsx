import {Dust, Glow, GodRay, LightPool, Torch, Tree, Vox, Zone} from '../../engine';
import {House} from '../../serverlore-batch/common';
export function World(){return <>
 <Zone name="green">
  <Vox kind="grass" position={[0,-.38,0]} size={[27,.76,24]}/>
  <Vox kind="cobble" tint="#a6a59a" position={[0,.009,.96]} size={[3.89,.017,8.6]}/>
  <House p={[-4.55,0,-4.48]} color="#b78a53" /><House p={[4.89,0,-7.78]} color="#b68a60" />
  {[[-4.5,-.2],[6.6,1.1],[-5.4,-8.8],[4.8,-3.4],[7.4,-5.6]].map(([x,z],i)=><Tree key={i} position={[x,0,z]} height={3.47+i*.27}/>) }
  <Torch position={[-2.08,.59,-.46]} light={2}/><Torch position={[2.36,.65,-.79]} light={1}/>
  <Vox kind="log" position={[-2.08,.31,-.46]} size={[.24,.62,.22]}/>
  <Vox kind="log" position={[2.36,.32,-.79]} size={[.32,.63,.27]}/>
  <Vox kind="cobble" position={[2.1,.32,1.67]} size={[.57,.64,.60]}/>
  <LightPool position={[0,.024,-.68]} width={3.5} depth={3.6} color="#cb8dff" opacity={.12}/>
  <GodRay position={[-3.6,3.88,-2.5]} height={7.2} width={1.4} opacity={.07}/>
  <Dust position={[0,1.36,.07]} area={[6.3,3.3,5.3]} color="#ffca90" count={16}/>
 </Zone>
 <Zone name="cliff">
  <Vox kind="lava" position={[0,-3.70,4.01]} size={[30,.18,25]} />
  <Vox kind="basalt" position={[0,-1.00,-2.89]} size={[7.45,2,3.22]} />
  <Vox kind="basalt" position={[0,2.72,-4.59]} size={[14.7,10.7,2.16]} />
  <Vox kind="basalt" position={[-4.07,-1.24,2.34]} size={[1.2,4.87,2.96]} />
  <Vox kind="basalt" position={[4.77,-.79,3.97]} size={[1.88,6.54,2.94]} />
  <Vox kind="basalt" position={[-6.36,1.37,4.10]} size={[2.72,10.06,8.12]} />
  <Vox kind="basalt" position={[7.40,1.59,8.05]} size={[2.53,10.02,7.83]} />
  <Vox kind="magma" position={[-3.75,-3.29,8.5]} size={[2.83,.67,3.13]} />
  <Vox kind="magma" position={[2.92,-3.11,6.6]} size={[2.31,.95,2.37]} />
  {[-5.4,-1.6,2.4,5.7].map(x=><Glow key={x} position={[x,-2.94,4.63]} color="#ff7131" size={2.48} opacity={.15} />)}
  <GodRay position={[4.6,4.92,7.1]} color="#ee8d5a" height={8.12} width={1.13} opacity={.06} />
  <Dust position={[0,1.02,2.31]} area={[9.3,5.4,8.6]} count={25} size={.03} color="#ffa66d" />
  <pointLight position={[.29,2.75,2.05]} color="#ffba96" intensity={22} distance={13.5}/>
  <pointLight position={[.28,-1.11,4.31]} color="#ff6d3e" intensity={23} distance={10.0}/>
 </Zone>
</>}
