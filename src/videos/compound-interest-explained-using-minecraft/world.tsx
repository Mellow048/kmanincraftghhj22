import { Dust, Glow, GodRay, LightPool, Zone } from '../../engine';
import { MintWorld } from '../../pilots/directing-proof/felint';

export const World = () => <>
  {MintWorld()}
  <Zone name="mint-atmosphere" with={['mint']}>
    <GodRay position={[-1.93,3.12,-2.19]} rotation={[0,0,.38]} width={2.2} height={4.8} opacity={.05} />
    <Glow position={[1.66,1.90,-2.44]} size={.56} color="#ffd488" opacity={.15} />
    <LightPool position={[0,.012,-1.23]} width={4.4} depth={2.63} color="#fff0cc" opacity={.11} />
    <Dust position={[0,1.88,-1.83]} area={[5,2.6,2.4]} count={13} size={.024} seed={8} />
  </Zone>
</>;
