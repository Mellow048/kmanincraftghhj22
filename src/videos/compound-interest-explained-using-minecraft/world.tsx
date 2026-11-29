import { Block, Dust, Glow, GodRay, LightPool, Torch, Vox, Zone } from '../../engine';

// An open-front exchange with a single counter. The walking lane behind it is open.
export const World = () => <Zone name="exchange">
  <Vox kind="stoneBrick" position={[0,-.3,0]} size={[16,.6,17]} />
  <Vox kind="planks" position={[0,.31,0]} size={[3.35,.62,1.28]} />
  <Vox kind="log" position={[-1.63,.31,0]} size={[.12,.62,1.31]} />
  <Vox kind="log" position={[1.63,.31,0]} size={[.12,.62,1.31]} />
  <Block position={[0,.37,.646]} size={[3.1,.07,.025]} color="#c18b44" />
  {[-4.1,-2.75,2.75,4.1].map(x=><Vox key={x} kind="log" position={[x,1.8,-3.85]} size={[.38,3.6,.38]} />)}
  <Vox kind="stoneBrick" position={[0,.51,-4]} size={[9,1.02,.36]} />
  <Vox kind="planks" position={[0,3.62,-4]} size={[9,.35,.62]} />
  {[-2.62,2.62].map(x=><Torch key={x} position={[x,1.5,-3.52]} light={1} />)}
  <GodRay position={[1.75,3.55,-2.35]} rotation={[0,0,-.32]} width={2.4} height={6} opacity={.09} />
  <Glow position={[2.62,2,-3.5]} size={.7} color="#ffd488" opacity={.19} />
  <LightPool position={[0,.012,1.85]} width={5.1} depth={3.4} color="#fff0cc" opacity={.16} />
  <Dust position={[0,1.8,-2]} area={[6,3,5]} count={17} size={.027} seed={8} />
</Zone>;
