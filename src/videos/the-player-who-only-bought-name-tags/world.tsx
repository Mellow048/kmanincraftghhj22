import type React from "react";
import {
  Block,
  Clouds,
  DeskSetup,
  Dust,
  Fence,
  Glow,
  GodRay,
  GrandpaPhotoFrame,
  Hut,
  LampPost,
  LightPool,
  PLACE,
  Poppy,
  ShopStand,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Zone,
  on,
  plankTex,
  useActiveShot,
} from "./kit";

/**
 * 6-Zone Grounded ServerLore World (ZERO ScoreboardWall, ZERO Z-Fighting, FLUSH y=0.0 Floors!):
 *   1. `spawn`     — Sunlit SMP Spawn Market Plaza & Name Tag Trading Stall
 *   2. `meadow`    — Owen's Cherry Blossom Fenced Meadow behind his cabin
 *   3. `pines`     — Dark Moonlit Spruce Pine Forest (chase & 20-player rescue search!)
 *   4. `irl`       — Open-Front Late-Night Bedroom (PC DeskSetup + Grandpa's Framed Photo!)
 *   5. `cabin`     — Owen's Cozy Oak Cabin Interior (Signed Book Chest!)
 *   6. `sanctuary` — Rebuilt Blooming Cherry Blossom Sanctuary (Archway, Iron Golems, Name Tag Chest!)
 */
export const World: React.FC = () => {
  const active = useActiveShot();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";

  return (
    <group>
      {/* ---- ZONE 1: Sunlit SMP Spawn Market Plaza ---- */}
      <Zone name="spawn">
        <Vox kind="grass" position={on(PLACE.spawn, 0, -0.18, 0)} size={[72, 0.3, 72]} />
        <Vox kind="cobble" position={on(PLACE.spawn, 0, -0.015, 1.0)} size={[13.0, 0.03, 24.0]} />
        {/* Emerald Name Tag Trading Stall at north side of plaza */}
        <ShopStand position={on(PLACE.spawn, 0, 0, -4.8)} awningColor="#22a666" />
        <SolidBox name="spawn-stall" position={on(PLACE.spawn, 0, 1.4, -4.8)} size={[3.6, 2.8, 2.2]} />
        {/* Surrounding cozy SMP wooden cottages */}
        <Hut at={on(PLACE.spawn, -9.8, 0, -4.2)} w={5.2} d={5.0} h={3.2} roof="#784f2c" turn={Math.PI / 2} lit={night} />
        <Hut at={on(PLACE.spawn, 9.8, 0, -4.2)} w={5.2} d={5.0} h={3.2} roof="#5b7843" turn={-Math.PI / 2} lit={night} />
        <LampPost position={on(PLACE.spawn, -5.2, 0, -1.0)} seed={1} />
        <LampPost position={on(PLACE.spawn, 5.2, 0, -1.0)} seed={2} />
        <Tree position={on(PLACE.spawn, -12.5, 0, -12.0)} height={5.6} />
        <Tree position={on(PLACE.spawn, 12.5, 0, -12.0)} height={5.4} />
        <Tree position={on(PLACE.spawn, -13.0, 0, 6.0)} height={5.2} leaf="#f0a8c4" />
        <Tree position={on(PLACE.spawn, 13.0, 0, 6.0)} height={5.2} />
        <Poppy position={on(PLACE.spawn, -4.8, 0, -6.5)} />
        <Poppy position={on(PLACE.spawn, 4.8, 0, -6.5)} />
        <Clouds y={48} center={PLACE.spawn} />
        <GodRay position={on(PLACE.spawn, 0, 8.5, -3)} rotation={[0, 0, 0.16]} width={6.0} height={15} color="#fff6d8" opacity={0.08} />
        <Dust position={on(PLACE.spawn, 0, 2.2, 1)} area={[16, 4.5, 18]} count={40} size={0.036} color="#fffbe6" opacity={0.44} seed={11} speed={0.16} />
        <pointLight position={on(PLACE.spawn, 0, 6.0, 2.5)} color="#fff3d4" intensity={4.5} distance={24} decay={1.6} />
      </Zone>

      {/* ---- ZONE 2: Owen's Cherry Blossom Fenced Meadow ---- */}
      <Zone name="meadow">
        <Vox kind="grass" position={on(PLACE.meadow, 0, -0.15, 0)} size={[64, 0.3, 64]} />
        {/* Owen's cherry-roof cabin on back-left */}
        <Hut at={on(PLACE.meadow, -7.8, 0, -6.5)} w={5.0} d={4.6} h={3.1} roof="#d47292" lit={night} />
        <SolidBox name="meadow-cabin" position={on(PLACE.meadow, -7.8, 1.8, -6.5)} size={[5.2, 3.6, 4.8]} />
        {/* Perimeter oak meadow fences (south opening at x = -1..+1 for dynamic FenceGateProp!) */}
        <Fence from={on(PLACE.meadow, -5.5, 0, -3.8)} to={on(PLACE.meadow, 5.5, 0, -3.8)} />
        <Fence from={on(PLACE.meadow, -5.5, 0, -3.8)} to={on(PLACE.meadow, -5.5, 0, 3.2)} />
        <Fence from={on(PLACE.meadow, 5.5, 0, -3.8)} to={on(PLACE.meadow, 5.5, 0, 3.2)} />
        <Fence from={on(PLACE.meadow, -5.5, 0, 3.2)} to={on(PLACE.meadow, -1.1, 0, 3.2)} />
        <Fence from={on(PLACE.meadow, 1.1, 0, 3.2)} to={on(PLACE.meadow, 5.5, 0, 3.2)} />
        {/* Pink Cherry Blossom Trees framing the meadow */}
        <Tree position={on(PLACE.meadow, 7.2, 0, -6.2)} height={5.4} leaf="#f2a6c4" />
        <Tree position={on(PLACE.meadow, -9.8, 0, 1.5)} height={5.2} leaf="#f5b4ce" />
        <Tree position={on(PLACE.meadow, 9.6, 0, 2.0)} height={5.5} leaf="#eba0bd" />
        <Tree position={on(PLACE.meadow, 0.5, 0, -11.0)} height={5.8} leaf="#f2a6c4" />
        <Poppy position={on(PLACE.meadow, -3.4, 0, -1.8)} />
        <Poppy position={on(PLACE.meadow, 3.6, 0, -1.4)} />
        <Poppy position={on(PLACE.meadow, -2.8, 0, 1.5)} />
        <Clouds y={48} center={PLACE.meadow} />
        <Dust position={on(PLACE.meadow, 0, 2.2, 0)} area={[16, 4.5, 16]} count={44} size={0.04} color="#ffd4e6" opacity={0.48} seed={23} speed={0.18} />
        <pointLight position={on(PLACE.meadow, 0, 5.8, 2.5)} color={night ? "#9ec0ff" : "#ffeef4"} intensity={night ? 9.0 : 4.5} distance={24} decay={1.6} />
      </Zone>

      {/* ---- ZONE 3: Dark Moonlit Spruce Pine Forest ---- */}
      <Zone name="pines">
        <Vox kind="grass" position={on(PLACE.pines, 0, -0.15, 0)} size={[64, 0.3, 64]} />
        {/* Tall dark spruce pines arranged cleanly off central trail x = -4..+4 */}
        {[
          [-6.2, -5.0, 6.2],
          [6.2, -4.8, 6.0],
          [-7.5, 1.5, 5.8],
          [7.5, 1.2, 6.1],
          [-5.4, -10.5, 6.5],
          [5.4, -10.2, 6.4],
          [-10.5, -2.0, 5.6],
          [10.5, -2.2, 5.8],
          [0.0, -14.5, 6.8],
        ].map(([tx, tz, th], i) => (
          <Tree key={`sp_${i}`} position={on(PLACE.pines, tx, 0, tz)} height={th} leaf="#244a32" />
        ))}
        <Clouds y={50} center={PLACE.pines} />
        <Dust position={on(PLACE.pines, 0, 2.2, 0)} area={[16, 4.5, 18]} count={40} size={0.036} color="#b4d0ff" opacity={0.44} seed={39} speed={0.16} />
        <pointLight position={on(PLACE.pines, 0, 6.5, 2.0)} color="#96bbff" intensity={9.5} distance={26} decay={1.5} />
      </Zone>

      {/* ---- ZONE 4: Open-Front Late-Night Real-World Bedroom (ZERO obstruction from +Z!) ---- */}
      <Zone name="irl">
        <Block position={on(PLACE.irl, 0, -0.15, 1.5)} size={[16.0, 0.3, 14.0]} map={plankTex("#765334", [6, 5])} />
        <Block position={on(PLACE.irl, 0, 3.25, -3.4)} size={[16.0, 6.5, 0.35]} color="#1c324e" />
        <SolidBox name="irl-back-wall" position={on(PLACE.irl, 0, 3.25, -3.4)} size={[16.0, 6.5, 0.4]} />
        <Block position={on(PLACE.irl, -5.8, 3.25, 1.5)} size={[0.35, 6.5, 14.0]} color="#162840" />
        <SolidBox name="irl-left-wall" position={on(PLACE.irl, -5.8, 3.25, 1.5)} size={[0.4, 6.5, 14.0]} />
        {/* Moonlit bedroom window */}
        <Block position={on(PLACE.irl, 2.2, 2.4, -3.2)} size={[1.9, 1.4, 0.06]} color="#2c5182" emissive="#4d7ec2" emissiveIntensity={0.45} />
        <Block position={on(PLACE.irl, 2.2, 2.4, -3.14)} size={[1.96, 0.08, 0.06]} color="#4e341e" />
        <Block position={on(PLACE.irl, 2.2, 2.4, -3.12)} size={[0.08, 1.46, 0.06]} color="#4e341e" />
        {/* Grounded PC DeskSetup cleanly on back wall */}
        <DeskSetup position={on(PLACE.irl, -0.6, 0, -1.9)} screenText="MC SMP" screenColor="#52e690" clockText="10:15 PM" lampOn />
        {/* Warm Grandpa Framed Photo resting beside the monitor */}
        <GrandpaPhotoFrame position={on(PLACE.irl, 0.85, 0.86, -1.65)} rotationY={-0.3} scale={0.78} />
        <Glow position={on(PLACE.irl, 0.85, 1.2, -1.55)} size={1.2} color="#ffd999" opacity={0.28} />
        <LightPool position={on(PLACE.irl, 0, 0.05, 0.4)} width={7.2} depth={6.0} color="#ffdba8" opacity={0.14} />
        <Dust position={on(PLACE.irl, 0, 1.8, 0)} area={[7.0, 3.2, 6.0]} count={30} size={0.03} color="#ffe8c4" opacity={0.42} seed={61} speed={0.14} />
        <pointLight position={on(PLACE.irl, 0.4, 3.2, 2.2)} color="#ffdca6" intensity={9.2} distance={15} decay={1.6} />
      </Zone>

      {/* ---- ZONE 5: Owen's Cozy Wooden SMP Cabin Interior ---- */}
      <Zone name="cabin">
        <Block position={on(PLACE.cabin, 0, -0.15, 0.5)} size={[13.0, 0.3, 11.0]} map={plankTex("#966c41", [5, 5])} />
        <Vox kind="planks" position={on(PLACE.cabin, 0, 3.0, -3.2)} size={[13.0, 6.0, 0.35]} />
        <SolidBox name="cabin-back-wall" position={on(PLACE.cabin, 0, 3.0, -3.2)} size={[13.0, 6.0, 0.4]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, -4.6, 3.0, 0.8)} size={[0.35, 6.0, 11.0]} />
        <SolidBox name="cabin-left-wall" position={on(PLACE.cabin, -4.6, 3.0, 0.8)} size={[0.4, 6.0, 11.0]} />
        <Torch position={on(PLACE.cabin, -2.8, 2.2, -2.9)} light={4.5} seed={7} />
        <Torch position={on(PLACE.cabin, 2.8, 2.2, -2.9)} light={4.5} seed={9} />
        <Glow position={on(PLACE.cabin, 0, 2.2, -1.2)} size={2.2} color="#ffd98c" opacity={0.24} />
        <LightPool position={on(PLACE.cabin, 0, 0.05, 0)} width={6.5} depth={6.0} color="#ffe2a8" opacity={0.18} />
        <Dust position={on(PLACE.cabin, 0, 1.8, 0)} area={[6.0, 3.2, 6.0]} count={30} size={0.032} color="#fff0c8" opacity={0.44} seed={71} speed={0.14} />
        <pointLight position={on(PLACE.cabin, 0, 3.0, 1.4)} color="#ffdfa4" intensity={9.5} distance={14} decay={1.6} />
      </Zone>

      {/* ---- ZONE 6: Rebuilt Blooming Cherry Blossom Sanctuary ---- */}
      <Zone name="sanctuary">
        <Vox kind="grass" position={on(PLACE.sanctuary, 0, -0.18, 0)} size={[70, 0.3, 70]} />
        <Vox kind="cobble" position={on(PLACE.sanctuary, 0, -0.015, 0.5)} size={[6.0, 0.03, 16.0]} />
        {/* Grand Stonebrick & Cherry Wood Sanctuary Archway at z = -4.2 */}
        <Vox kind="stoneBrick" position={on(PLACE.sanctuary, -3.2, 2.2, -4.2)} size={[0.9, 4.4, 0.9]} />
        <Vox kind="stoneBrick" position={on(PLACE.sanctuary, 3.2, 2.2, -4.2)} size={[0.9, 4.4, 0.9]} />
        <Vox kind="planks" position={on(PLACE.sanctuary, 0, 4.55, -4.2)} size={[7.8, 0.55, 1.1]} />
        <Block position={on(PLACE.sanctuary, 0, 5.05, -4.2)} size={[6.2, 0.45, 0.9]} color="#f0a8c4" />
        <SolidBox name="sanc-pillar-w" position={on(PLACE.sanctuary, -3.2, 2.2, -4.2)} size={[1.0, 4.4, 1.0]} />
        <SolidBox name="sanc-pillar-e" position={on(PLACE.sanctuary, 3.2, 2.2, -4.2)} size={[1.0, 4.4, 1.0]} />
        {/* Blooming Cherry Blossom Grove & warm lanterns */}
        <Tree position={on(PLACE.sanctuary, -7.2, 0, -5.5)} height={5.6} leaf="#f2a6c4" />
        <Tree position={on(PLACE.sanctuary, 7.2, 0, -5.5)} height={5.5} leaf="#f5b4ce" />
        <Tree position={on(PLACE.sanctuary, -8.5, 0, 2.5)} height={5.3} leaf="#f2a6c4" />
        <Tree position={on(PLACE.sanctuary, 8.5, 0, 2.5)} height={5.4} leaf="#eba0bd" />
        <Tree position={on(PLACE.sanctuary, 0, 0, -11.5)} height={6.2} leaf="#f7bdd4" />
        <LampPost position={on(PLACE.sanctuary, -4.2, 0, -1.8)} seed={11} />
        <LampPost position={on(PLACE.sanctuary, 4.2, 0, -1.8)} seed={12} />
        <Poppy position={on(PLACE.sanctuary, -3.2, 0, 1.2)} />
        <Poppy position={on(PLACE.sanctuary, 3.2, 0, 1.2)} />
        <Poppy position={on(PLACE.sanctuary, -2.4, 0, 3.4)} />
        <Poppy position={on(PLACE.sanctuary, 2.4, 0, 3.4)} />
        <Clouds y={48} center={PLACE.sanctuary} />
        <GodRay position={on(PLACE.sanctuary, 0, 9.0, -3)} rotation={[0, 0, 0.14]} width={6.8} height={16} color="#ffdf9e" opacity={0.1} />
        <Dust position={on(PLACE.sanctuary, 0, 2.4, 0)} area={[16, 4.8, 18]} count={52} size={0.044} color="#ffcce0" opacity={0.55} seed={91} speed={0.2} />
        <pointLight position={on(PLACE.sanctuary, 0, 6.2, 2.5)} color="#ffdfaa" intensity={6.5} distance={26} decay={1.5} />
      </Zone>
    </group>
  );
};
