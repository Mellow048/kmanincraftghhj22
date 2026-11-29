import { Block, Dust, Glow, GodRay, LightPool, Torch, Tree, Vox, Zone } from '../../engine';
import { MiraOpeningWorld } from '../../pilots/directing-proof/mira';
import { Chest, ComputerRoomMap } from './kit';

export const World = () => <>
  {MiraOpeningWorld()}
  <Zone name="shaft">
    <Vox kind="stone" position={[0,-.31,1.92]} size={[8,.62,3.84]} tint="#859095" />
    <Vox kind="stone" position={[0,-2.68,-2.75]} size={[8,6.71,.72]} tint="#506477" />
    <Vox kind="stone" position={[0,-3.87,-.97]} size={[8,.41,4.9]} tint="#283d55" />
    <Vox kind="log" position={[-1.27,1.21,-1.81]} size={[.27,2.43,.31]} />
    <Vox kind="log" position={[1.33,1.21,-1.81]} size={[.27,2.43,.31]} />
    <Vox kind="log" position={[0,2.36,-1.81]} size={[2.87,.29,.31]} />
    <Torch position={[-1.3,.91,-1.62]} light={3} />
    <pointLight position={[1.3,-1.8,-.65]} color="#80b8fb" intensity={12} distance={6} />
    <Dust position={[0,-.9,-.85]} area={[4,3,3]} size={.033} color="#97beeb" count={18} />
  </Zone>
  <Zone name="trail">
    <Vox kind="grass" position={[0,-.4,0]} size={[21,.8,19]} />
    <Vox kind="stone" tint="#929ca4" position={[0,.011,0]} size={[4,.02,17]} />
    {[-1,1].map(d=><group key={d}>
      <Vox kind="stone" position={[d*4.5,1.4,-4.4]} size={[3.3,2.8,3.7]} />
      <Vox kind="cobble" position={[d*3.1,1.78,-3.85]} size={[1,3.56,1.38]} />
      <Vox kind="log" position={[d*1.88,1.52,-3.05]} size={[.36,3.04,.42]} />
      <Tree position={[d*5.45,0,1]} height={4.35} />
      <Torch position={[d*1.55,1.45,-2.79]} light={1} />
    </group>)}
    <Vox kind="log" position={[0,3,-3.05]} size={[4.1,.37,.43]} />
    <Vox kind="stone" position={[0,3.62,-4.42]} size={[5.9,1.08,3.6]} />
    {[[-3.65,-2.42],[-3.2,-3.18],[3.57,-1.43],[3.32,-2.21],[2.71,-3.43]].map(([x,z],i)=><Vox key={i} kind="cobble" position={[x,.23+i*.034,z]} size={[.68+i*.076,.46+i*.068,.51]} tint={i%2?'#759276':'#8ea5a7'} />)}
    {[[-3.24,.42],[-2.65,-1.52],[2.47,-.8],[3.17,1.37]].map(([x,z],i)=><group key={i} position={[x,.014,z]}>
      <Vox kind="grass" position={[0,.104,0]} size={[.61,.208,.52]} tint="#85aa58" />
      <Vox kind="leaves" position={[.084,.318,-.052]} size={[.34,.25,.28]} tint="#6e9e5d" />
      <Block position={[-.08,.248,.168]} size={[.091,.097,.092]} color="#e26c56" />
    </group>)}
    <Vox kind="stone" position={[0,1.5,-7.3]} size={[4.2,3,.53]} tint="#434958" />
    <Chest position={[-2.45,.021,-2.18]} scale={.79} />
    <Chest position={[2.35,.021,-4.6]} scale={.74} />
    <GodRay position={[-1.5,4.6,-1]} rotation={[0,0,.45]} height={8} width={3.4} opacity={.11} />
    <Glow position={[1.55,1.84,-2.73]} size={.62} color="#ffbf72" opacity={.22} />
    <LightPool position={[0,.027,.5]} width={4.2} depth={4.9} opacity={.17} />
    <Dust position={[0,1.5,-1.2]} area={[6,3,7]} count={23} size={.04} seed={14} />
  </Zone>
  <Zone name="tunnel">
    <Vox kind="stone" position={[0,-.35,0]} size={[8,.7,16]} />
    <Vox kind="stone" position={[0,1.7,-5.2]} size={[8,3.4,1]} />
    {[-1,1].map(d=><group key={d}>
      <Vox kind="stone" position={[d*3.42,1.66,-.9]} size={[1.31,3.32,9.8]} />
      <Vox kind="log" position={[d*2.61,1.55,-2.85]} size={[.36,3.1,.36]} />
      <Torch position={[d*2.3,1.6,-2.66]} light={2} />
    </group>)}
    <Vox kind="log" position={[0,3,-2.85]} size={[5.55,.4,.36]} />
    <LightPool position={[.44,.018,-.46]} width={3.6} depth={4.4} color="#ffbb77" opacity={.23} />
    <Glow position={[-2.3,2.07,-2.62]} size={.69} color="#ffbd70" opacity={.20} />
    <Dust position={[0,1.25,-1.12]} area={[4,2.5,6]} count={24} size={.035} seed={43} color="#cbdafc" />
  </Zone>
  <Zone name="irl">
    <ComputerRoomMap screenText="MINE TRAIL SMP" clockText="6:40 PM" />
    <Vox kind="planks" position={[0,-.3,0]} size={[13.9,.49,11.5]} />
    <LightPool position={[0,.016,.4]} width={4.9} depth={4.6} color="#a9ceff" opacity={.14} />
    <Block position={[0,2.9,-4.17]} size={[1.24,.08,.035]} color="#83acbb" />
    <pointLight position={[-.8,3,1.65]} intensity={7} color="#d0e5ff" distance={10} />
  </Zone>
</>;
