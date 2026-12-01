import { Block, Clouds, Dust, GodRay, Glow, LightPool, Vox, Zone } from '../../engine';
import type { Vec3 } from '../../engine';

const SnowFir = ({at, height}: {at: Vec3; height: number}) => <group position={at}>
  <Vox kind="log" position={[0,height*.4,0]} size={[.34,height*.8,.34]} tint="#6c4c40" />
  {[0,1,2,3].map(i => {
    const w = 2.15-i*.46, y=height*(.36+i*.18);
    return <group key={i}>
      <Vox kind="leaves" position={[0,y,0]} size={[w,.55,w]} tint={i%2?'#396a67':'#2b5354'} />
      <Vox kind="snow" position={[0,y+.30,0]} size={[w+.05,.10,w+.05]} tint="#ebf5fb" />
    </group>;
  })}
</group>;

function Lodge({at, wide=false}: {at:Vec3;wide?:boolean}) {
  const width=wide?5.8:4.65;
  return <group position={at}>
    <Vox kind="cobble" position={[0,.20,-1.5]} size={[width,.40,3.2]} tint="#828c9c" />
    <Vox kind="planks" position={[0,1.63,-3]} size={[width,2.65,.28]} tint="#aa7044" />
    {[-1,1].map(k => <group key={k}>
      <Vox kind="planks" position={[k*(width/4+.24),1.55,0]} size={[width/2-.48,2.5,.31]} tint="#a36b43" />
      <Vox kind="darkPlanks" position={[k*(width/2-.15),1.55,-1.5]} size={[.35,2.55,3]} tint="#855336" />
      <Vox kind="darkPlanks" position={[k*1.55,1.65,.17]} size={[.86,.80,.08]} tint="#573e35" />
      <Block position={[k*1.55,1.65,.228]} size={[.68,.63,.04]} color="#eeb67b" />
      <Vox kind="log" position={[k*1.55,1.65,.254]} size={[.075,.66,.025]} tint="#6f4b39" />
      <Vox kind="log" position={[k*1.55,1.64,.258]} size={[.72,.065,.028]} tint="#6f4b39" />
      <Vox kind="log" position={[k*.55,1.16,.155]} size={[.17,2.3,.15]} tint="#65432f" />
    </group>)}
    {[0,1,2,3].map(i=><group key={i}>
      <Vox kind="stoneBrick" position={[0,2.89+i*.27,-1.46]} size={[width+.68-i*.83,.29,3.67-i*.38]} tint="#434e67" />
      <Vox kind="snow" position={[0,3.055+i*.27,-1.46]} size={[width+.72-i*.83,.085,3.7-i*.38]} tint="#f0f7ff" />
    </group>)}
    <Vox kind="darkPlanks" position={[0,2.27,.17]} size={[1.24,.22,.17]} tint="#704b35" />
  </group>;
}

export const Bell = ({position, angle=0}:{position:Vec3;angle?:number})=><group position={position}>
  <Vox kind="log" position={[-.46,.78,0]} size={[.16,1.58,.18]} tint="#6a4c3a" />
  <Vox kind="log" position={[.46,.78,0]} size={[.16,1.58,.18]} tint="#6a4c3a" />
  <Vox kind="planks" position={[0,1.54,0]} size={[1.12,.16,.24]} tint="#896042" />
  <group position={[0,1.45,0]} rotation={[0,0,angle]}>
    <Block position={[0,-.14,0]} size={[.29,.30,.28]} color="#e2ab4e" />
    <Block position={[0,-.28,0]} size={[.43,.10,.40]} color="#ffcf61" />
    <Block position={[0,-.37,0]} size={[.12,.16,.12]} color="#9b5a28" />
  </group>
</group>;

const Ground = ({ x=0, hollow=false }: {x?:number;hollow?:boolean}) => <group position={[x,0,0]}>
  {hollow ? <>
    <Vox kind="snow" position={[-10.78,-.23,0]} size={[20,.46,25]} tint="#d8e7f2" />
    <Vox kind="snow" position={[10.84,-.23,0]} size={[20,.46,25]} tint="#e8f4fc" />
    <Vox kind="snow" position={[.03,-.23,-7.05]} size={[1.62,.46,10.9]} tint="#e5f2fc" />
    <Vox kind="snow" position={[.03,-.23,7.05]} size={[1.62,.46,10.9]} tint="#eaf5fc" />
    <Vox kind="snow" position={[.03,-1.77,0]} size={[1.62,.29,3.2]} tint="#abc9e0" />
  </> : <Vox kind="snow" position={[0,-.23,-2]} size={[50,.46,31]} tint="#deedf6" />}
  <Clouds y={12} span={24} color="#eaf6ff" opacity={.73} />
  <GodRay position={[2,7,-5]} rotation={[0,0,-.25]} width={4} height={11} color="#fff4de" opacity={.017} />
  <LightPool position={[0,.015,-2]} width={9} depth={6} color="#f0f6ff" opacity={.11} />
  <Glow position={[0,3,-5]} size={2.6} color="#ffc993" opacity={.12} />
</group>;
const Trail = () => <>
  {Array.from({length:18},(_,i)=><Vox kind="stoneBrick" key={i} position={[-1.48,.024,7.8-i*.98]} size={[1.32,.047,.93]} tint={['#8e9ead','#9caab3','#abb7c2'][i%3]} />)}
  {Array.from({length:12},(_,i)=><SnowFir key={i} at={[-10+i*1.82,0,-7.4-(i%3)*2.05]} height={3.4+(i%4)*.53}/>)}
  <Block position={[0,-.015,2.73]} size={[8,.055,1.45]} color="#87bacc" />
  {[-2.20,-.76].map(x=><group key={x}>
    {[-.52,0,.52].map(z=><Block key={z} position={[x,.28,2.7+z]} size={[.14,.53,.15]} color="#986a48" />)}
    <Vox kind="planks" position={[x,.41,2.7]} size={[.13,.13,1.35]} tint="#a77b54" />
  </group>)}
  <Lodge at={[1.18,0,-8.2]} wide />
  <Dust position={[0,2.3,-1.5]} area={[15,5,15]} count={28} size={.04} color="#f7fbff" opacity={.82} seed={41} speed={.27}/>
</>;

export function World() {return <>
  <Zone name="ravine"><Ground hollow /><Trail /></Zone>
  <Zone name="home"><Ground x={35}/><Lodge at={[35,0,-.82]}/><SnowFir at={[32.2,0,-2.4]} height={3.7}/><SnowFir at={[38.5,0,-3.6]} height={4.4}/></Zone>
  <Zone name="bell"><Ground x={65}/><Lodge at={[65,0,-3.5]} wide/><SnowFir at={[61.1,0,-4]} height={4.3}/></Zone>
  <Zone name="classroom">
    <Vox kind="planks" position={[95,-.16,-1.35]} size={[10.4,.32,16]} tint="#b68658" />
    {Array.from({length:15},(_,i)=><Vox kind="planks" key={i} position={[95,.008,5.8-i*.80]} size={[10.38,.014,.77]} tint={['#ba895b','#c59767','#b78054'][i%3]}/>)}
    <Vox kind="planks" position={[95,1.83,-6.45]} size={[10.35,3.65,.26]} tint="#e2ab73" />
    <Vox kind="darkPlanks" position={[95,.17,-6.28]} size={[10.35,.34,.09]} tint="#845333" />
    <Vox kind="darkPlanks" position={[95,1.73,-6.27]} size={[3.57,1.31,.12]} tint="#704d36" />
    <Block position={[95,1.73,-6.197]} size={[3.38,1.12,.04]} color="#315855" />
    <Block position={[92.9,1.56,-6.27]} size={[.88,1.08,.12]} color="#fff1b0" />
    <Block position={[97.3,1.56,-6.27]} size={[.88,1.08,.12]} color="#fff1b0" />
    <Vox kind="log" position={[93.94,1.46,-1.85]} size={[.22,2.9,.29]} tint="#815434" />
    <Vox kind="log" position={[96.04,1.46,-1.85]} size={[.22,2.9,.29]} tint="#815434" />
    <Vox kind="log" position={[94.99,2.92,-1.85]} size={[2.32,.20,.28]} tint="#815434" />
    {[-1,1].flatMap(k=>[-4.6,-3.5].map((z,i)=><group key={`${k}_${i}`} position={[95+k*1.56,0,z]}>
      <Vox kind="planks" position={[0,.53,0]} size={[.91,.16,.56]} tint="#8b563a" />
      <Vox kind="darkPlanks" position={[-.33,.24,0]} size={[.11,.48,.43]} tint="#724631" />
      <Vox kind="darkPlanks" position={[.33,.24,0]} size={[.11,.48,.43]} tint="#724631" />
    </group>))}
  </Zone>
</>;}
