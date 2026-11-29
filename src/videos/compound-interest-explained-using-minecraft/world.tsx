import { Block, Vox, Dust, Glow, GodRay, LightPool, Zone } from '../../engine';
import { MintWorld } from '../../pilots/directing-proof/felint';

export const World = () => <>
  {MintWorld()}
  <Zone name="mint-atmosphere" with={['mint']}>
    <Vox kind="stoneBrick" position={[0,1.42,-2.775]} size={[3.05,1.61,.13]} tint="#899bb2" />
    {[-1,1].map(side=><group key={side} position={[side*1.41,0,-2.61]}>
      <Vox kind="log" position={[0,1.20,0]} size={[.21,2.40,.24]} tint={side<0?'#819bd4':'#7eaf90'} />
      <Block position={[0,.94,.14]} size={[.17,.65,.07]} color={side<0?'#78aaff':'#64d3a3'} emissive={side<0?'#364d93':'#218558'} emissiveIntensity={.26} />
    </group>)}
    <GodRay position={[-1.93,3.12,-2.19]} rotation={[0,0,.38]} width={2.2} height={4.8} opacity={.05} />
    <Glow position={[1.66,1.90,-2.44]} size={.56} color="#ffd488" opacity={.15} />
    <LightPool position={[0,.012,-1.23]} width={4.4} depth={2.63} color="#fff0cc" opacity={.11} />
    <Dust position={[0,1.88,-1.83]} area={[5,2.6,2.4]} count={13} size={.024} seed={8} />
  </Zone>
</>;
