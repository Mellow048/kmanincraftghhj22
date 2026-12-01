import { Block, Dust, Glow, GodRay, LightPool, Vox, Zone } from '../../engine';
import type { Vec3 } from '../../engine';
import { ledgeMark } from './kit';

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
  <Vox kind="stoneBrick" position={[0,-.25,-3.5]} size={[26,.5,26]} tint="#49464d" />
  {Array.from({length:13},(_,i)=><Vox key={i} kind="wool" tile={.7} position={[-.18+(i%2)*.03,.018,5.7-i*.89]} size={[2.92,.04,.88]} tint={['#7e775f','#89795e','#807860'][i%3]} />)}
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
  <Vox kind="stoneBrick" tint="#455360" position={[.82,.105,-6.3]} size={[.75,.2,.64]} />
  <Vox kind="stoneBrick" tint="#454b5e" position={[-1.25,.36,-6.38]} size={[.53,.72,.63]} />
  <Vox kind="stoneBrick" tint="#62606a" position={[1.67,1.45,-6.61]} size={[.65,2.9,.67]} />
  <Vox kind="stoneBrick" tint="#525765" position={[-1.71,1.6,-6.63]} size={[.68,3.2,.78]} />
  <Vox kind="stoneBrick" tint="#4f5360" position={[-.02,3.24,-6.63]} size={[4,.29,.81]} />
  <Lantern at={[1.63,2.23,-6.18]}/>
  {/* Keys identify the person doing each beat; distant vaults can stay dark. */}
  <directionalLight position={[-2.6,5,4.8]} color="#f4dfbc" intensity={.56}/>
  <pointLight position={[.35,3.05,.85]} color="#ffd3a0" intensity={19} distance={7}/>
  <pointLight position={[.10,2.06,-4.41]} color="#d9b997" intensity={15} distance={6}/>
  <pointLight position={[-1.80,2.20,2.78]} color="#ffcc91" intensity={31} distance={7} />
  <pointLight position={[2.25,2.6,-1.65]} color="#87b2b0" intensity={10} distance={7} />
  <pointLight position={[-2.8,2.0,-6.3]} color="#ffc17b" intensity={46} distance={8} />
  <LightPool position={[-2.85,.038,-2.3]} width={2.5} depth={3} color="#f8b16f" opacity={.075}/>
  <Glow position={[4.02,1.87,-6.53]} size={.46} color="#ffc076" opacity={.1} />
  <GodRay position={[4.7,3,-8.8]} width={4} height={7} color="#5ad6c8" opacity={.010}/>
  <Dust position={[0,2.4,-5.8]} area={[12,5,6]} color="#6cb1ae" size={.027} count={22} opacity={.48} />
</Zone>
<BridgeSet/>
<RoomSet/>
</>; }

function BridgeSet(){return <Zone name="bridge">
  <Vox kind="basalt" position={[0,-5.6,-3.4]} size={[30,.65,27]} tint="#273039" tile={1.2}/>
  <Vox kind="basalt" position={[-8.8,2,-5.2]} size={[4,13,17]} tint="#35424a" tile={1.6}/>
  <Vox kind="basalt" position={[8.4,3,-4.6]} size={[3,14,18]} tint="#343b4b" tile={1.6}/>
  <Vox kind="stoneBrick" position={[0,-1.04,2.33]} size={[5.8,2.06,4.24]} tint="#565967" tile={.92}/>
  <Vox kind="stoneBrick" position={[0,-1.05,-4.32]} size={[6.5,2.08,5.24]} tint="#5b5d6c" tile={.92}/>
  <Vox kind="stoneBrick" position={[.37,-.22,.06]} size={[1.03,.43,.40]} tint="#565e69"/>
  <Vox kind="stoneBrick" position={[.36,-.22,-1.56]} size={[1.24,.43,.27]} tint="#565e69"/>
  <Vox kind="stoneBrick" position={[ledgeMark[0],-.915,ledgeMark[2]]} size={[.86,.39,.78]} tint="#8b8b8a" tile={.75}/>
  <Vox kind="stoneBrick" position={[ledgeMark[0],-2.16,.08]} size={[.43,2.29,.43]} tint="#4d5863"/>
  {/* The intact outer crossing is established before the unstable center is used. */}
  {[.30,-.04,-.40,-.79,-1.19,-1.55].map((z,i)=><group key={z} position={[1.52+(i===2?.09:0),0,z]}>
    <Vox kind="stoneBrick" position={[0,-.16,0]} size={[.63,.31,.36]} tint="#636673"/>
    {i!==2&&<Vox kind="wool" position={[0,.012,0]} size={[.58,.034,.34]} tint={i%2?'#796e76':'#a38371'} tile={.51}/>}
  </group>)}
  <Vox kind="wool" position={[.54,.012,-3.12]} size={[1.02,.04,.96]} tint="#bc9777" tile={.58}/>
  <Vox kind="wool" position={[.23,.014,1.47]} size={[3.15,.04,1.7]} tint="#a18273" tile={.7}/>
  <Vox kind="wool" position={[1.5,.014,-2.36]} size={[.64,.04,1.30]} tint="#968075" tile={.66}/>
  <Vox kind="darkPlanks" position={[-4.8,-.24,-2.4]} size={[1.14,.48,10.2]} tint="#6a5c52" tile={.8}/>
  {[1.28,-3.36].map(z=><Vox key={z} kind="darkPlanks" position={[-3.85,-.24,z]} size={[2.5,.48,1.29]} tint="#786652" tile={.8}/>)}
  {[-6,-5.6,-4.6,-3.3,-1.8,-.3,1.29,2.2].map(z=><Vox key={z} kind="log" position={[-5.42,.36,z]} size={[.17,1.21,.17]} tint="#66574e"/>)}
  {[-3.4,3.45].map((x,i)=><group key={x} position={[x,0,-6.06+i*.56]}><Pilaster at={[0,0,0]} ruined/><Lantern at={[0,1.80,.48]}/></group>)}
  {[[-2.3,0,-5.2],[1.9,0,-4.9],[-2.6,0,1.7],[2.55,0,1.8],[-3.1,-4.2,-.6],[3.1,-3,-.8]].map((a,i)=><group key={i} position={a as Vec3}>
    <Vox kind="basalt" size={[.53,.31+i*.09,.48]} tint="#31515b"/>
    <Block position={[0,.18+i*.035,.08]} size={[.115,.115,.12]} color="#538a89" emissive="#48aaa8" emissiveIntensity={.4}/>
  </group>)}
  <directionalLight position={[2.5,7,3]} color="#f8d6b6" intensity={.83}/>
  <pointLight position={[1.4,2.8,-3.6]} color="#ffd8ac" intensity={31} distance={8}/>
  <pointLight position={[-1.2,2.5,1.45]} color="#b2deee" intensity={28} distance={8}/>
  <pointLight position={[-2.8,-.75,-1.4]} color="#9ae6db" intensity={20} distance={6}/>
  <Dust position={[0,.6,-2]} area={[11,5,10]} color="#8fdfc4" count={20} size={.018} opacity={.4}/>
</Zone>;}

function RoomSet(){return <Zone name="room">
  <Vox kind="darkPlanks" position={[0,-.25,-.65]} size={[9,.50,8.6]} tint="#775747" tile={.71}/>
  <Vox kind="planks" position={[0,2.28,-3.11]} size={[7.6,4.55,.3]} tint="#9a6850" tile={.78}/>
  {Array.from({length:21},(_,i)=><Vox key={i} kind="wool" position={[(i%7-3)*.77,.44+Math.floor(i/7)*.76,-2.91]} size={[.75,.74,.29]} tint={['#754b59','#a66355','#a87866','#865965','#906e7d','#718184','#5d7578'][(i*5+Math.floor(i/7))%7]} tile={.57}/>)}
  <Vox kind="wool" position={[0,.018,-.63]} size={[5.2,.047,3.85]} tint="#b79386" tile={.78}/>
  <Vox kind="wool" position={[0,.044,-.63]} size={[3.9,.022,2.8]} tint="#8e717b" tile={.55}/>
  {[-3.15,3.15].map(x=><group key={x}><Vox kind="log" position={[x,1.88,-2.8]} size={[.25,3.76,.33]} tint="#88634b"/><Lantern at={[x,2.54,-2.52]}/></group>)}
  <Vox kind="planks" position={[.38,.265,-.72]} size={[.91,.53,.82]} tint="#aa7b5a" tile={.52}/>
  {[[-1.16,0,-1.1],[1.23,0,-1.53],[-1.58,0,.63]].map((a,i)=><group key={i} position={a as Vec3} rotation={[0,i===1?-.35:.20,0]}>
    <Vox kind="planks" position={[0,.25,0]} size={[.75,.45,.73]} tint="#956954" tile={.59}/>
    <Vox kind="wool" position={[0,.51,0]} size={[.75,.145,.72]} tint={['#dc9b7a','#87a7a0','#be8991'][i]} tile={.47}/>
  </group>)}
  <directionalLight position={[2,4,5]} color="#ffe3cb" intensity={.81}/>
  <pointLight position={[1.45,2.25,-.20]} color="#ffbe82" intensity={32} distance={7}/>
  <pointLight position={[-2.32,2.77,-2.20]} color="#ffc79b" intensity={35} distance={6}/>
</Zone>;}
