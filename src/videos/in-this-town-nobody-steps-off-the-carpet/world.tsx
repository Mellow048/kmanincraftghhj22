import type React from "react";
import { SolidBox, useActiveShot } from "../../engine";
import {
  Bell,
  Block,
  Clouds,
  Dust,
  Fence,
  ForestEdge,
  Glow,
  GodRay,
  Hut,
  Lantern,
  LightPool,
  PLACE,
  Pine,
  Stall,
  Tree,
  Vox,
  Well,
  on,
} from "./kit";
import { Zone } from "../../engine";

/**
 * 3-Zone Bright Overworld Wool-Carpet Village (Zero Coplanar Ground, Camera-Clear Corridors):
 *   1. `square` — Sunlit Town Square with crimson-and-gold wool carpet runners, open-rim Well, and Snow Trough
 *   2. `school` — Sunny Schoolyard & Chicken Lawn with wool walkways
 *   3. `hill`   — Village North Gate & Stepped Hillside Road where Raiders arrive and flee
 */
export const World: React.FC = () => {
  const active = useActiveShot();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";

  return (
    <group>
      {/* ---- ZONE 1: Sunlit Village Square + Crimson Wool Carpet Runners + Open Well + Snow Trough ---- */}
      <Zone name="square">
        {/* Grass recessed below cobble (top at -0.10) */}
        <Vox kind="grass" position={on(PLACE.square, 0, -0.35, 0)} size={[68, 0.5, 68]} />
        {/* Cobblestone plaza recessed at -0.04 so wool carpet sits visibly raised above stone while top <= 0! */}
        <Vox kind="cobble" position={on(PLACE.square, 0, -0.065, 1)} size={[19, 0.05, 26]} />
        {/* Raised Crimson & Gold Wool Carpet Path (top at -0.005 <= 0 so actors at y = 0 NEVER intersect!) */}
        <Block position={on(PLACE.square, 0, -0.02, 4.2)} size={[2.2, 0.03, 15.6]} color="#c92a2a" />
        <Block position={on(PLACE.square, -1.16, -0.018, 4.2)} size={[0.14, 0.032, 15.6]} color="#f0c238" />
        <Block position={on(PLACE.square, 1.16, -0.018, 4.2)} size={[0.14, 0.032, 15.6]} color="#f0c238" />
        {/* Crosswise wool stepping pads across the square */}
        {[-3.4, -1.8, 1.8, 3.4, 5.0].map((wx, idx) => (
          <Block key={idx} position={on(PLACE.square, wx, -0.02, 1.8)} size={[1.15, 0.03, 1.15]} color="#c92a2a" />
        ))}
        {/* Extra wool runner spurs & hay bales/flower planters/lanterns for rich village depth */}
        <Block position={on(PLACE.square, -2.6, -0.02, 6.2)} size={[3.2, 0.03, 1.4]} color="#c92a2a" />
        <Block position={on(PLACE.square, 4.4, 0.45, 2.4)} size={[0.9, 0.9, 0.9]} color="#d9b23b" />
        <Block position={on(PLACE.square, 4.4, 0.45, 2.4)} size={[0.92, 0.12, 0.92]} color="#9e2a2b" />
        <Vox kind="darkPlanks" position={on(PLACE.square, -6.8, 0.22, 4.8)} size={[0.9, 0.44, 3.2]} />
        <Block position={on(PLACE.square, -6.8, 0.52, 4.8)} size={[0.6, 0.28, 2.8]} color="#49a035" />
        <Vox kind="darkPlanks" position={on(PLACE.square, 6.8, 0.22, 4.8)} size={[0.9, 0.44, 3.2]} />
        <Block position={on(PLACE.square, 6.8, 0.52, 4.8)} size={[0.6, 0.28, 2.8]} color="#49a035" />
        <Lantern position={on(PLACE.square, -1.6, 0, -4.4)} />
        <Lantern position={on(PLACE.square, 1.6, 0, -4.4)} />

        {/* Open-rim Village Well at [0, 0, -4.6] so Sculk tendrils & Warden emerge cleanly */}
        <Well position={on(PLACE.square, 0, 0, -4.6)} roof={false} />
        <SolidBox name="square-well" position={on(PLACE.square, 0, 0.42, -4.6)} size={[2.4, 0.84, 2.4]} blocksCamera={false} />

        {/* Oak Snow Trough stacked with cold white snow blocks at [-5.2, 0, -1.8] */}
        <Vox kind="darkPlanks" position={on(PLACE.square, -5.2, 0.28, -1.8)} size={[1.9, 0.56, 1.2]} />
        <Block position={on(PLACE.square, -5.2, 0.66, -1.8)} size={[1.64, 0.34, 0.96]} color="#f5f9ff" />
        <SolidBox name="snow-trough" position={on(PLACE.square, -5.2, 0.4, -1.8)} size={[1.9, 0.8, 1.2]} blocksCamera={false} />

        {/* Bakery Stall on East flank */}
        <Stall position={on(PLACE.square, 5.8, 0, 1.2)} />
        <SolidBox name="bakery-stall" position={on(PLACE.square, 5.8, 1.0, 1.2)} size={[2.4, 2.0, 1.8]} blocksCamera={false} />
        <Bell position={on(PLACE.square, 5.6, 0, -4.8)} />

        {/* Surrounding Village Cottages kept wide at x = ±12.5 so 360 camera arcs never clip walls */}
        <Hut at={on(PLACE.square, -12.5, 0, -3.5)} w={6.2} d={5.6} h={4.1} wall="planks" tint="#cfa065" roof="#9c2c24" turn={Math.PI / 2} lit={night} />
        <SolidBox name="sq-hut-L1" position={on(PLACE.square, -12.5, 2.05, -3.5)} size={[5.6, 4.1, 6.2]} />
        <Hut at={on(PLACE.square, 12.5, 0, -3.2)} w={6.2} d={5.6} h={4.1} wall="stoneBrick" tint="#a3abb6" roof="#355d8a" turn={-Math.PI / 2} lit={night} />
        <SolidBox name="sq-hut-R1" position={on(PLACE.square, 12.5, 2.05, -3.2)} size={[5.6, 4.1, 6.2]} />
        <Hut at={on(PLACE.square, -12.5, 0, 6.8)} w={6.0} d={5.4} h={3.9} wall="bricks" tint="#ba604c" roof="#3d6b42" turn={Math.PI / 2} lit={night} />
        <SolidBox name="sq-hut-L2" position={on(PLACE.square, -12.5, 1.95, 6.8)} size={[5.4, 3.9, 6.0]} />
        <Hut at={on(PLACE.square, 12.5, 0, 7.0)} w={6.0} d={5.4} h={3.9} wall="planks" tint="#d4ae7a" roof="#7a3b26" turn={-Math.PI / 2} lit={night} />
        <SolidBox name="sq-hut-R2" position={on(PLACE.square, 12.5, 1.95, 7.0)} size={[5.4, 3.9, 6.0]} />

        <Tree position={on(PLACE.square, -10.2, 0, -11.5)} height={4.8} />
        <Tree position={on(PLACE.square, 10.4, 0, -11.2)} height={5.0} />
        <Clouds y={48} center={PLACE.square} />
        <GodRay position={on(PLACE.square, 0, 8, -2)} rotation={[0, 0, 0.18]} width={6} height={14} color="#fff4cf" opacity={0.08} />
        <LightPool position={on(PLACE.square, 0, 0.06, 1)} width={12} depth={14} color="#fff6d8" opacity={0.18} />
        <Glow position={on(PLACE.square, 0, 3.4, -2)} size={3.2} color="#ffe9a6" opacity={0.2} />
        <Dust position={on(PLACE.square, 0, 2.2, 1)} area={[16, 4.5, 18]} count={42} size={0.038} color="#fff8de" opacity={0.46} seed={17} speed={0.18} />
        <pointLight position={on(PLACE.square, 0, 6.0, 4)} color="#fff1cf" intensity={6.5} distance={26} decay={1.6} />
      </Zone>

      {/* ---- ZONE 2: Sunny Schoolyard & Wool-Sock Chicken Lawn ---- */}
      <Zone name="school">
        <Vox kind="grass" position={on(PLACE.school, 0, -0.35, 0)} size={[62, 0.5, 62]} />
        <Vox kind="path" position={on(PLACE.school, 0, -0.065, 2)} size={[14, 0.05, 18]} />
        {/* Red wool carpet runner into schoolhouse (top <= 0) */}
        <Block position={on(PLACE.school, 0, -0.02, 1.5)} size={[2.2, 0.03, 14]} color="#c92a2a" />
        <Hut at={on(PLACE.school, 0, 0, -9.8)} w={8.6} d={5.8} h={4.6} wall="planks" tint="#d2a368" roof="#8f2922" />
        <SolidBox name="school-building" position={on(PLACE.school, 0, 2.3, -9.8)} size={[8.6, 4.6, 5.8]} />
        <Fence from={on(PLACE.school, -10.5, 0, -4)} to={on(PLACE.school, -10.5, 0, 6)} />
        <Fence from={on(PLACE.school, 10.5, 0, -4)} to={on(PLACE.school, 10.5, 0, 6)} />
        <Tree position={on(PLACE.school, -11.5, 0, -8.5)} height={4.9} />
        <Tree position={on(PLACE.school, 11.5, 0, -8.2)} height={4.7} />
        <Clouds y={48} center={PLACE.school} />
        <GodRay position={on(PLACE.school, 0, 8, -2)} rotation={[0, 0, -0.16]} width={5.5} height={14} color="#fff5d4" opacity={0.08} />
        <LightPool position={on(PLACE.school, 0, 0.06, 1)} width={11} depth={12} color="#fff7dc" opacity={0.18} />
        <Glow position={on(PLACE.school, 0, 3.2, -3)} size={2.8} color="#ffeaad" opacity={0.2} />
        <Dust position={on(PLACE.school, 0, 2.2, 1)} area={[15, 4.5, 15]} count={38} size={0.038} color="#fff8de" opacity={0.45} seed={29} speed={0.18} />
        <pointLight position={on(PLACE.school, 0, 5.8, 4)} color="#fff2d2" intensity={6} distance={24} decay={1.6} />
      </Zone>

      {/* ---- ZONE 3: Village Gate & Cobblestone Hillside Road ---- */}
      <Zone name="hill">
        <Vox kind="grass" position={on(PLACE.hill, 0, -0.35, 0)} size={[68, 0.5, 68]} />
        <Vox kind="cobble" position={on(PLACE.hill, 0, -0.065, 0)} size={[6.4, 0.05, 32]} />
        {/* Red wool carpet stopping abruptly at the village gate (top <= 0) */}
        <Block position={on(PLACE.hill, 0, -0.02, 7.5)} size={[2.2, 0.03, 9]} color="#c92a2a" />
        {/* Stone gate pillars wide apart at x = ±4.8 */}
        <Vox kind="stoneBrick" position={on(PLACE.hill, -4.8, 1.8, 2.5)} size={[1.1, 3.6, 1.1]} />
        <SolidBox name="gate-pillar-L" position={on(PLACE.hill, -4.8, 1.8, 2.5)} size={[1.1, 3.6, 1.1]} blocksCamera={false} />
        <Vox kind="stoneBrick" position={on(PLACE.hill, 4.8, 1.8, 2.5)} size={[1.1, 3.6, 1.1]} />
        <SolidBox name="gate-pillar-R" position={on(PLACE.hill, 4.8, 1.8, 2.5)} size={[1.1, 3.6, 1.1]} blocksCamera={false} />
        {/* Distant stepped grassy ridge north */}
        <Vox kind="grass" position={on(PLACE.hill, 0, 0.45, -18)} size={[28, 1.0, 10]} />
        <ForestEdge from={on(PLACE.hill, -18, 0, -23)} to={on(PLACE.hill, 18, 0, -23)} depth={8} count={14} seed={12} />
        <Pine position={on(PLACE.hill, -10.5, 0, -6)} height={6.2} spread={1.9} />
        <Pine position={on(PLACE.hill, 10.5, 0, -5.5)} height={6.4} spread={1.9} />
        <Clouds y={48} center={PLACE.hill} />
        <GodRay position={on(PLACE.hill, 0, 8, -3)} rotation={[0, 0, 0.2]} width={6} height={14} color="#fff2cc" opacity={0.08} />
        <LightPool position={on(PLACE.hill, 0, 0.06, 2)} width={10} depth={14} color="#fff5d4" opacity={0.18} />
        <Glow position={on(PLACE.hill, 0, 3.2, -4)} size={3.0} color="#ffe7a0" opacity={0.2} />
        <Dust position={on(PLACE.hill, 0, 2.2, 0)} area={[16, 4.5, 18]} count={40} size={0.038} color="#fff7da" opacity={0.46} seed={43} speed={0.18} />
        <pointLight position={on(PLACE.hill, 0, 6.0, 5)} color="#fff0cc" intensity={6} distance={26} decay={1.6} />
      </Zone>
    </group>
  );
};
