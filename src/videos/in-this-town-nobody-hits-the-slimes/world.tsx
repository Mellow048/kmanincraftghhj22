import type React from "react";
import {
  Block,
  Clouds,
  Dust,
  Fence,
  Glow,
  GodRay,
  Hut,
  LampPost,
  LightPool,
  PLACE,
  Poppy,
  SolidBox,
  Stall,
  Torch,
  Tree,
  VillageWell,
  Vox,
  WarningPost,
  Zone,
  on,
  plankTex,
  useActiveShot,
} from "./kit";

/**
 * 3-Zone World for "In This Town, Nobody Hits The Slimes":
 *   1. `village` — Bright Plains Village Square: Bakery (west), Water Well (north-center),
 *                  Melon Market Stall (east), School Bench (south-west), Warning Posts,
 *                  hanging Harvest Fair lanterns, and stepped distant green hills.
 *   2. `forge`   — Blacksmith Holt's fenced Forge Yard: stone workshop wall, glowing furnace,
 *                  anvil, wooden wall rack, oak fences, warm lantern.
 *   3. `hills`   — Stepped Minecraft green hills overlooking the village where the giant King Slime rolls down!
 */
export const World: React.FC = () => {
  const active = useActiveShot();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";
  const golden = look === "overworld-golden";

  return (
    <group>
      {/* ---- ZONE 1: Bright Plains Village Square ---- */}
      <Zone name="village">
        {/* Flat grass meadow ground (top at y=-0.03) + cobblestone road FLUSH at y=0.0! */}
        <Vox kind="grass" position={on(PLACE.village, 0, -0.18, 0)} size={[72, 0.3, 72]} />
        <Vox kind="cobble" position={on(PLACE.village, 0, -0.015, 1.5)} size={[11.6, 0.03, 24]} />
        <Vox kind="cobble" position={on(PLACE.village, 0, -0.015, -1.5)} size={[24, 0.03, 7.0]} />

        {/* Bakery Cottage (West side, front door facing +X toward street) */}
        <Hut at={on(PLACE.village, -10.0, 0, -2.5)} w={5.4} d={5.6} h={3.4} roof="#b54736" turn={Math.PI / 2} lit={night || golden} />
        <SolidBox name="bakery-hut" position={on(PLACE.village, -10.0, 1.9, -2.5)} size={[5.6, 3.8, 5.8]} />

        {/* Water Well (North center of square) */}
        <VillageWell position={on(PLACE.village, 0, 0, -6.2)} />
        <SolidBox name="village-well" position={on(PLACE.village, 0, 1.6, -6.2)} size={[2.7, 3.2, 2.7]} />

        {/* Market Melon Stall (East side) */}
        <group position={on(PLACE.village, 8.6, 0, -2.6)} rotation={[0, -Math.PI / 2, 0]}>
          <Stall position={[0, 0, 0]} />
        </group>
        <SolidBox name="market-stall" position={on(PLACE.village, 8.6, 1.3, -2.6)} size={[2.6, 2.6, 3.8]} />

        {/* School Bench (South-West edge of square) */}
        <group position={on(PLACE.village, -6.4, 0, 4.4)} rotation={[0, Math.PI / 2, 0]}>
          <Vox kind="planks" position={[0, 0.52, 0]} size={[2.6, 0.14, 0.68]} />
          <Vox kind="darkPlanks" position={[-1.05, 0.25, 0]} size={[0.18, 0.5, 0.6]} />
          <Vox kind="darkPlanks" position={[1.05, 0.25, 0]} size={[0.18, 0.5, 0.6]} />
        </group>
        <SolidBox name="school-bench" position={on(PLACE.village, -6.4, 0.35, 4.4)} size={[0.8, 0.7, 2.7]} />

        {/* Red Warning Signs on Fence Posts */}
        <WarningPost position={on(PLACE.village, -4.6, 0, -5.6)} rotationY={0.22} />
        <WarningPost position={on(PLACE.village, 4.6, 0, -5.6)} rotationY={-0.22} />
        <SolidBox name="sign-west" position={on(PLACE.village, -4.6, 1.0, -5.6)} size={[1.1, 2.0, 0.4]} />
        <SolidBox name="sign-east" position={on(PLACE.village, 4.6, 1.0, -5.6)} size={[1.1, 2.0, 0.4]} />

        {/* Warm Village Lamp Posts */}
        <LampPost position={on(PLACE.village, -5.8, 0, -0.2)} seed={1} />
        <LampPost position={on(PLACE.village, 5.8, 0, -0.2)} seed={2} />
        <LampPost position={on(PLACE.village, -5.8, 0, 7.6)} seed={3} />
        <LampPost position={on(PLACE.village, 5.8, 0, 7.6)} seed={4} />

        {/* Background cottages & lush Minecraft trees framing the skyline (far clear of all cameras!) */}
        <Hut at={on(PLACE.village, -9.5, 0, -14.5)} w={5.2} d={4.8} h={3.2} roof="#7d4f2b" lit={night || golden} />
        <Hut at={on(PLACE.village, 9.5, 0, -14.5)} w={5.2} d={4.8} h={3.2} roof="#587042" lit={night || golden} />
        <Tree position={on(PLACE.village, -14.5, 0, -9.5)} height={5.6} />
        <Tree position={on(PLACE.village, 14.5, 0, -9.5)} height={5.4} />
        <Tree position={on(PLACE.village, -15.0, 0, 5.5)} height={5.2} />
        <Tree position={on(PLACE.village, 15.0, 0, 5.5)} height={5.5} />
        <Tree position={on(PLACE.village, 0.5, 0, -18.5)} height={6.0} />
        {/* Distant stepped green hills */}
        <Vox kind="grass" position={on(PLACE.village, -12, 0.6, -24)} size={[18, 1.2, 8]} />
        <Vox kind="grass" position={on(PLACE.village, 12, 0.6, -24)} size={[18, 1.2, 8]} />
        <Vox kind="grass" position={on(PLACE.village, 0, 1.6, -27)} size={[20, 1.2, 7]} />

        {/* Flowers */}
        <Poppy position={on(PLACE.village, -5.2, 0, -8.5)} />
        <Poppy position={on(PLACE.village, 5.2, 0, -8.2)} />
        <Poppy position={on(PLACE.village, -6.2, 0, 9.2)} />

        {/* Sky & atmosphere */}
        <Clouds y={48} center={PLACE.village} />
        <GodRay
          position={on(PLACE.village, 0, 8.5, -4)}
          rotation={[0, 0, 0.18]}
          width={6.5}
          height={15}
          color={night ? "#8ab0ff" : golden ? "#ffba66" : "#fff6d6"}
          opacity={night ? 0.06 : 0.09}
        />
        <LightPool
          position={on(PLACE.village, 0, 0.04, 1.0)}
          width={12}
          depth={12}
          color={night ? "#ffbf6b" : golden ? "#ffcb82" : "#fff8e0"}
          opacity={0.14}
        />
        <Dust
          position={on(PLACE.village, 0, 2.4, 1)}
          area={[18, 4.5, 20]}
          count={42}
          size={0.038}
          color={night ? "#ffd08a" : "#fffbe3"}
          opacity={0.45}
          seed={31}
          speed={0.16}
        />
        <pointLight
          position={on(PLACE.village, 0, 6.2, 3.0)}
          color={night ? "#ffbe73" : golden ? "#ffcf8a" : "#fff5db"}
          intensity={night ? 10 : golden ? 7.5 : 4.5}
          distance={28}
          decay={1.5}
        />
      </Zone>

      {/* ---- ZONE 2: Blacksmith Holt's Fenced Forge Yard ---- */}
      <Zone name="forge">
        <Vox kind="grass" position={on(PLACE.forge, 0, -0.18, 0)} size={[54, 0.3, 54]} />
        <Vox kind="cobble" position={on(PLACE.forge, 0, -0.015, 0.5)} size={[10.5, 0.03, 10.5]} />
        {/* Forge stone workshop building back wall (z = -5.2, solid behind z = -4.7) */}
        <Vox kind="stoneBrick" position={on(PLACE.forge, 0, 2.1, -5.2)} size={[10.4, 4.2, 0.8]} />
        <Vox kind="darkPlanks" position={on(PLACE.forge, 0, 4.4, -4.6)} size={[11.2, 0.4, 3.0]} />
        <SolidBox name="forge-wall" position={on(PLACE.forge, 0, 2.2, -5.2)} size={[10.6, 4.4, 1.0]} />
        {/* Glowing Stone Furnace on left of wall */}
        <Vox kind="cobble" position={on(PLACE.forge, -2.5, 0.72, -4.1)} size={[1.35, 1.44, 1.1]} />
        <Block
          position={on(PLACE.forge, -2.5, 0.52, -3.52)}
          size={[0.66, 0.5, 0.06]}
          color="#ff7a1f"
          emissive="#ff5e08"
          emissiveIntensity={1.6}
        />
        <SolidBox name="forge-furnace" position={on(PLACE.forge, -2.5, 0.72, -4.1)} size={[1.4, 1.5, 1.2]} />
        {/* Iron Anvil near center back */}
        <group position={on(PLACE.forge, -0.3, 0, -3.8)}>
          <Block position={[0, 0.14, 0]} size={[0.82, 0.28, 0.56]} color="#3e424a" />
          <Block position={[0, 0.42, 0]} size={[0.42, 0.28, 0.34]} color="#2f333a" />
          <Block position={[0, 0.72, 0]} size={[0.98, 0.34, 0.56]} color="#4e545e" />
        </group>
        <SolidBox name="forge-anvil" position={on(PLACE.forge, -0.3, 0.45, -3.8)} size={[1.05, 0.92, 0.64]} />
        {/* Wooden weapon rack board on right side of back wall (z = -4.74) */}
        <Block
          position={on(PLACE.forge, 2.2, 1.75, -4.74)}
          size={[1.65, 1.25, 0.1]}
          map={plankTex("#7a512d", [2, 2])}
        />
        {/* Side wooden fences framing the forge yard */}
        <Fence from={on(PLACE.forge, -5.4, 0, -4.6)} to={on(PLACE.forge, -5.4, 0, 2.6)} />
        <Fence from={on(PLACE.forge, 5.4, 0, -4.6)} to={on(PLACE.forge, 5.4, 0, 2.6)} />
        <SolidBox name="forge-fence-w" position={on(PLACE.forge, -5.4, 0.6, -1.0)} size={[0.35, 1.2, 7.2]} />
        <SolidBox name="forge-fence-e" position={on(PLACE.forge, 5.4, 0.6, -1.0)} size={[0.35, 1.2, 7.2]} />
        {/* Wall torches & warm forge ambiance */}
        <Torch position={on(PLACE.forge, -3.8, 2.4, -4.65)} light={4.5} seed={11} />
        <Torch position={on(PLACE.forge, 3.8, 2.4, -4.65)} light={4.5} seed={22} />
        <Tree position={on(PLACE.forge, -8.5, 0, -7.2)} height={5.4} />
        <Tree position={on(PLACE.forge, 8.5, 0, -7.0)} height={5.2} />
        <Clouds y={48} center={PLACE.forge} />
        <Glow position={on(PLACE.forge, -2.5, 0.8, -3.2)} size={2.2} color="#ff8533" opacity={0.28} />
        <Dust
          position={on(PLACE.forge, 0, 2.0, -1.0)}
          area={[11, 4, 10]}
          count={32}
          size={0.036}
          color="#ffe0ad"
          opacity={0.44}
          seed={51}
          speed={0.18}
        />
        <pointLight position={on(PLACE.forge, 0, 4.6, 1.5)} color="#ffdfa8" intensity={7.5} distance={20} decay={1.6} />
      </Zone>

      {/* ---- ZONE 3: Stepped Green Hills Above Town ---- */}
      <Zone name="hills">
        <Vox kind="grass" position={on(PLACE.hills, 0, -0.15, 2)} size={[56, 0.3, 44]} />
        {/* Rising terraced Minecraft hill steps (z: -3..-16) */}
        <Vox kind="grass" position={on(PLACE.hills, 0, 0.5, -5.5)} size={[34, 1.0, 5.0]} />
        <Vox kind="grass" position={on(PLACE.hills, 0, 1.5, -9.8)} size={[32, 1.0, 4.8]} />
        <Vox kind="grass" position={on(PLACE.hills, 0, 2.5, -13.8)} size={[30, 1.0, 4.6]} />
        <Vox kind="grass" position={on(PLACE.hills, 0, 3.5, -17.6)} size={[28, 1.0, 4.4]} />
        <Tree position={on(PLACE.hills, -7.8, 1.0, -5.5)} height={5.4} />
        <Tree position={on(PLACE.hills, 7.8, 1.0, -5.5)} height={5.2} />
        <Tree position={on(PLACE.hills, -9.2, 2.0, -10.5)} height={5.8} />
        <Tree position={on(PLACE.hills, 9.2, 2.0, -10.5)} height={5.6} />
        <Clouds y={50} center={PLACE.hills} />
        <Dust
          position={on(PLACE.hills, 0, 3.5, -6)}
          area={[18, 6, 18]}
          count={36}
          size={0.04}
          color="#ffdca0"
          opacity={0.44}
          seed={83}
          speed={0.2}
        />
        <pointLight position={on(PLACE.hills, 0, 8.0, 2.0)} color="#ffc982" intensity={8.0} distance={30} decay={1.5} />
      </Zone>
    </group>
  );
};
