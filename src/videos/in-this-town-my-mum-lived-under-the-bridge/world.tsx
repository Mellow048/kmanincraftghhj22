import { Block, Dust, Glow, GodRay, LightPool, SolidBox, Torch, Tree, Vox, Zone, type Vec3 } from '../../engine';
import { OpeningWorld, joint } from '../../pilots/bridge-opening-proof/film';

export const warningPost:Vec3=[-1.14,.47,.85];
export const railEnds=[ [.76,.61,.48], [.76,.61,-2.36] ] as const;
export const spanCenter:Vec3=[0,-.09,-.88];

export const World=()=> <>
  {OpeningWorld()}
  <Zone name="span">
    <Vox kind="grass" position={[0,-.56,3.43]} size={[14,1.11,5.02]} tint="#728373" />
    <Vox kind="grass" position={[0,-.56,-4.81]} size={[14,1.11,4.53]} tint="#728373" />
    <Vox kind="stone" position={[0,-1.39,3.43]} size={[13.98,.52,5.02]} tint="#5f7182" />
    <Vox kind="stone" position={[0,-1.39,-4.81]} size={[13.98,.52,4.53]} tint="#5f7182" />
    <Block position={[0,-1.58,-.80]} size={[20,.10,3.7]} color="#44758c" />
    <Vox kind="cobble" position={[-.26,-.96,-1.63]} size={[1.04,1.86,.58]} tint="#71889c" />
    <Vox kind="cobble" position={[0,-1.38,.49]} size={[1.70,.66,.84]} tint="#617586" />
    <SolidBox name="far pier" position={[-.26,-.96,-1.63]} size={[1.04,1.86,.58]} />
    {[.79,.45,.11,-.23,-1.56,-1.90,-2.24].map((z,i)=><Vox key={z} kind="planks" position={[0,-.10,z]} size={[1.72,.194,.332]} tint={i%2?'#846b65':'#716069'} />)}
    {[-.55,.55].flatMap(x=>[.31,-1.92].map(z=><Vox key={`${x}/${z}`} kind="log" position={[x,-.245,z]} size={[.19,.18,z>0?1.24:1.43]} tint="#51465a" />))}
    <Vox kind="log" position={warningPost} size={[.24,1.19,.20]} tint="#5e4d45" />
    <SolidBox name="near warning post" position={warningPost} size={[.24,1.19,.20]} />
    {railEnds.map(([, ,z])=><Vox key={z} kind="log" position={[.76,.29,z]} size={[.14,.73,.15]} tint="#6a5548" />)}
    {joint([...railEnds[0]],[.76,.49,-.88],.049,'#978476','near-rope')}
    {joint([.76,.49,-.88],[...railEnds[1]],.049,'#978476','far-rope')}
    <Vox kind="log" position={[-2.05,.51,3.52]} size={[.14,1.02,.14]} tint="#705445" />
    <Torch position={[-2.05,1.02,3.52]} light={1.65} />
    <Torch position={[-1.95,.26,-3.36]} light={1.5} />
    <LightPool position={[-.85,.02,1.52]} width={3.5} depth={3.62} color="#ffcc9b" opacity={.22} />
    {[[4.97,3.93],[-6.12,4.11],[4.65,-4.12],[-2.51,-4.61]].map(([x,z],i)=><Tree key={x} position={[x,0,z]} height={4.0+.22*i} leaf="#344f55" />)}
    <Dust position={[-1.6,1.23,2.53]} area={[1.7,2.52,2.57]} size={.027} count={10} color="#b2ccd7" seed={43} />
    <Glow position={[-2.05,1.53,3.52]} size={.56} color="#ffb16a" opacity={.18} />
    <GodRay position={[-1.68,3.0,2.54]} rotation={[0,0,-.27]} height={2.9} width={1.37} opacity={.052} />
    <pointLight position={[2.02,.63,-.33]} color="#a2c8ef" intensity={4.2} distance={5.22} />
  </Zone>
</>;
