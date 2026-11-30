import type React from "react";
import {
  Block,
  CherryCabinMap,
  CherryCampfireMap,
  Clouds,
  ComputerRoomMap,
  Dust,
  Glow,
  GodRay,
  LightPool,
  Sign,
  Torch,
  Tree,
  VillageStreet,
  Vox,
  Zone,
} from "../../../Topics/ServerLore";
import { Fence, Stall } from "../../../Topics/InThisTown";
import { FramedGrandpaPhoto, IronAnvil, IronGolem, NameTag3D, PLACE, on } from "./kit";

/**
 * Film 2 Remastered World — 6 richly enclosed Minecraft SMP & IRL zones:
 * 1. `market`:    Full `<VillageStreet />` SMP Trading Boulevard + Name Tag Shop Stall + Iron Anvil
 * 2. `meadow`:    `<CherryCabinMap />` Cherry Blossom Grove + Owen's fenced pet meadow + pond + cabin
 * 3. `forest`:    Dense moonlit Spruce Pine Forest enclosing a narrow dirt trail + boulders + mist
 * 4. `bedroom`:   `<ComputerRoomMap />` enclosed IRL Gaming Room + Framed Grandpa Photo beside glowing monitor
 * 5. `cabin`:     Cozy enclosed Dark-Oak Cabin Interior + warm fireplace hearth + bookshelves + oak table
 * 6. `sanctuary`: `<CherryCampfireMap />` upgraded with towering Cherry Arch, Banners, Lanterns & Poppy Iron Golem Guards!
 */
export const World: React.FC<{ night?: boolean }> = ({ night = false }) => (
  <>
    {/* ---- ZONE 1: SMP Trading Boulevard (`VillageStreet`) ---- */}
    <Zone name="market">
      <VillageStreet position={PLACE.market} night={night} />
      {/* Bespoke Name Tag Shop Stall neatly on curb setback */}
      <group position={on(PLACE.market, -3.55, 0, -4.5)}>
        <Stall position={[0, 0, 0]} />
        <Sign position={[0, 1.95, 0.85]} title="NAME TAGS" />
        <NameTag3D position={[-0.35, 1.15, 0.25]} rotation={[0.4, 0.2, 0.1]} scale={0.9} glow={0.3} />
        <NameTag3D position={[0.35, 1.15, 0.25]} rotation={[0.4, -0.25, -0.1]} scale={0.9} glow={0.3} />
      </group>
      <IronAnvil position={on(PLACE.market, 3.4, 0, -4.2)} rotationY={-0.4} scale={0.85} />
      <Clouds y={48} center={PLACE.market} />
    </Zone>

    {/* ---- ZONE 2: Owen's Cherry Blossom Pet Meadow ---- */}
    <Zone name="meadow">
      <CherryCabinMap position={PLACE.meadow} night={night} />
      {/* Owen's white/oak pet sanctuary paddock framing the meadow center */}
      <Fence from={on(PLACE.meadow, -4.2, 0, -3.2)} to={on(PLACE.meadow, 2.2, 0, -3.2)} />
      <Fence from={on(PLACE.meadow, -4.2, 0, -3.2)} to={on(PLACE.meadow, -4.2, 0, 3.6)} />
      <Fence from={on(PLACE.meadow, 2.2, 0, -3.2)} to={on(PLACE.meadow, 2.2, 0, 3.6)} />
      <Fence from={on(PLACE.meadow, -4.2, 0, 3.6)} to={on(PLACE.meadow, -1.7, 0, 3.6)} />
      <Fence from={on(PLACE.meadow, 0.1, 0, 3.6)} to={on(PLACE.meadow, 2.2, 0, 3.6)} />
      {/* Warm flower clusters */}
      {[
        [-2.8, 0.8, "#ff5566"],
        [-3.2, -1.6, "#ffd84d"],
        [1.1, 1.5, "#f7a2c8"],
        [0.8, -1.9, "#ffd84d"],
        [-1.8, 2.4, "#ff5566"],
      ].map(([fx, fz, col], i) => (
        <group key={i} position={on(PLACE.meadow, fx as number, 0, fz as number)}>
          <Block position={[0, 0.12, 0]} size={[0.06, 0.24, 0.06]} color="#3a8a32" />
          <Block position={[0, 0.26, 0]} size={[0.18, 0.14, 0.18]} color={col as string} />
        </group>
      ))}
    </Zone>

    {/* ---- ZONE 3: Deep Moonlit Spruce Pine Forest ---- */}
    <Zone name="forest">
      <Vox kind="grass" tint="#2e4f2b" position={on(PLACE.forest, 0, -0.32, 0)} size={[64, 0.56, 64]} />
      {/* Winding dirt path flush at y = 0.0 */}
      <Vox kind="planks" tint="#5e462d" position={on(PLACE.forest, 0, -0.05, 0)} size={[3.4, 0.1, 34]} />
      {/* Dense perimeter spruce forest walls closing off the horizon */}
      {[
        [-4.2, -9.5, 1.4], [4.2, -9.5, 1.35], [-7.5, -6.5, 1.5], [7.5, -6.5, 1.45],
        [-4.8, -4.0, 1.3], [4.8, -4.0, 1.35], [-8.2, -0.5, 1.5], [8.2, -0.5, 1.4],
        [-4.6, 2.5, 1.25], [4.6, 2.5, 1.3], [-7.4, 6.2, 1.45], [7.4, 6.2, 1.4],
        [-2.2, -13.0, 1.6], [2.4, -12.8, 1.55], [0, -15.5, 1.7], [-6.2, -12.5, 1.6], [6.4, -12.2, 1.6],
      ].map(([tx, tz, sc], i) => (
        <Tree key={i} position={on(PLACE.forest, tx!, 0, tz!)} height={3.5 * sc!} spread={1.2 * sc!} leaf="#244f28" />
      ))}
      {/* Mossy stone boulders along the forest floor */}
      <Vox kind="cobble" tint="#4d5c4e" position={on(PLACE.forest, -2.9, 0.35, -1.5)} size={[1.1, 0.7, 0.9]} />
      <Vox kind="cobble" tint="#4a584b" position={on(PLACE.forest, 3.1, 0.45, -5.2)} size={[1.3, 0.9, 1.1]} />
      <Dust position={on(PLACE.forest, 0, 2.4, -2)} area={[12, 4, 18]} count={55} size={0.055} color="#8ed4ff" opacity={0.48} seed={31} speed={0.25} />
      <GodRay position={on(PLACE.forest, 0, 7, -7)} width={4.8} height={13} color="#7ebeff" opacity={0.08} />
    </Zone>

    {/* ---- ZONE 4: IRL Enclosed Gaming Bedroom + Framed Grandpa Photo ---- */}
    <Zone name="bedroom">
      <ComputerRoomMap position={PLACE.bedroom} screenText="SMP - GRANDPA" clockText="11:42 PM" />
      <pointLight position={on(PLACE.bedroom, 0.7, 2.2, 1.4)} color="#ffe8c4" intensity={6.5} distance={10} decay={1.6} />
      {/* Bespoke Framed Grandpa Photo resting beside Owen's monitor */}
      <FramedGrandpaPhoto position={on(PLACE.bedroom, 0.56, 0.8, -2.52)} rotationY={-0.32} scale={0.86} />
      <LightPool position={on(PLACE.bedroom, 0, 0.03, -1.4)} width={5.5} depth={5.5} color="#ffd89c" opacity={0.14} />
    </Zone>

    {/* ---- ZONE 5: Cozy Enclosed Oak Cabin Interior ---- */}
    <Zone name="cabin">
      <Vox kind="planks" tint="#7d5530" position={on(PLACE.cabin, 0, -0.18, 0)} size={[12, 0.36, 12]} />
      <Vox kind="darkPlanks" tint="#4f331c" position={on(PLACE.cabin, 0, 2.2, -4.4)} size={[12, 4.4, 0.4]} />
      <Vox kind="darkPlanks" tint="#462d18" position={on(PLACE.cabin, -5.8, 2.2, 0.6)} size={[0.4, 4.4, 10.4]} />
      <Vox kind="darkPlanks" tint="#462d18" position={on(PLACE.cabin, 5.8, 2.2, 0.6)} size={[0.4, 4.4, 10.4]} />
      {/* Warm woven crimson hearth rug (flush with floor, zero foot collision) */}
      <Block position={on(PLACE.cabin, 0, -0.014, -0.5)} size={[4.2, 0.02, 3.2]} color="#9c3234" />
      <Block position={on(PLACE.cabin, 0, -0.008, -0.5)} size={[3.6, 0.01, 2.6]} color="#c44749" castShadow={false} />
      {/* Bookshelf & stone fireplace along back wall */}
      <Vox kind="stoneBrick" position={on(PLACE.cabin, -3.1, 1.5, -3.8)} size={[2.2, 3.0, 0.9]} />
      <Block position={on(PLACE.cabin, -3.1, 0.55, -3.32)} size={[1.1, 0.85, 0.35]} color="#ff7a22" emissive="#ff6614" emissiveIntensity={1.1} />
      <pointLight position={on(PLACE.cabin, -3.0, 1.0, -2.5)} color="#ffaa55" intensity={3.8} distance={7.5} decay={2} />
      <Vox kind="planks" tint="#6a4424" position={on(PLACE.cabin, 3.1, 1.15, -3.85)} size={[2.2, 2.3, 0.6]} />
      {[-0.6, 0, 0.6].map((bx, i) => (
        <Block key={i} position={on(PLACE.cabin, 3.1 + bx, 1.55, -3.52)} size={[0.45, 0.38, 0.08]} color={["#c23b3b", "#396cb8", "#3d9452"][i]!} />
      ))}
      <Torch position={on(PLACE.cabin, -1.2, 2.1, -4.1)} />
      <Torch position={on(PLACE.cabin, 1.2, 2.1, -4.1)} />
    </Zone>

    {/* ---- ZONE 6: Rebuilt Cherry Blossom Pet Sanctuary ---- */}
    <Zone name="sanctuary">
      {/* Lush enclosed cherry grove meadow with clean flush stone-and-plank plaza (zero center collisions) */}
      <Vox kind="grass" tint="#6ba844" position={on(PLACE.sanctuary, 0, -0.32, 0)} size={[64, 0.56, 64]} />
      <Vox kind="planks" tint="#c29c5c" position={on(PLACE.sanctuary, 0, -0.05, 0.5)} size={[6.8, 0.1, 14]} />
      {/* Surrounding pink Cherry Blossom canopy */}
      {[
        [-6.4, -5.2, 1.2], [6.4, -5.2, 1.2], [-7.8, 1.8, 1.15], [7.8, 1.8, 1.15],
        [-8.8, 8.4, 1.1], [8.8, 8.4, 1.1], [-2.5, -10.5, 1.3], [2.5, -10.5, 1.3],
      ].map(([cx, cz, sc], i) => (
        <group key={i} position={on(PLACE.sanctuary, cx!, 0, cz!)} scale={sc!}>
          <Vox kind="darkPlanks" tint="#3b2128" position={[0, 2.1, 0]} size={[0.72, 4.2, 0.72]} />
          <Block position={[0.2, 4.5, 0]} size={[4.4, 1.3, 4.2]} color="#f2a8cb" />
          <Block position={[0.6, 5.4, 0.2]} size={[3.2, 0.9, 3.0]} color="#f9c2dd" />
        </group>
      ))}
      <Dust position={on(PLACE.sanctuary, 0, 2.6, 0)} area={[16, 5, 18]} count={64} size={0.058} color="#ffb8db" opacity={0.72} seed={42} speed={0.22} />
      <GodRay position={on(PLACE.sanctuary, 0, 6.8, -3)} width={5.8} height={13} color="#ffdcf0" opacity={0.09} />
      <LightPool position={on(PLACE.sanctuary, 0, 0.02, 0.8)} width={10} depth={12} color="#ffe7f2" opacity={0.16} />
      {/* Grand Pink & Dark-Oak Sanctuary Entrance Arch */}
      <Vox kind="darkPlanks" tint="#3f242c" position={on(PLACE.sanctuary, -2.6, 2.1, -2.8)} size={[0.68, 4.2, 0.68]} />
      <Vox kind="darkPlanks" tint="#3f242c" position={on(PLACE.sanctuary, 2.6, 2.1, -2.8)} size={[0.68, 4.2, 0.68]} />
      <Vox kind="darkPlanks" tint="#4d2c35" position={on(PLACE.sanctuary, 0, 4.15, -2.8)} size={[6.2, 0.58, 0.8]} />
      {/* Blossoming pink cherry overhang crowning the arch */}
      <Block position={on(PLACE.sanctuary, 0, 4.7, -2.8)} size={[6.8, 0.72, 1.65]} color="#f5a6cc" />
      <Block position={on(PLACE.sanctuary, -2.1, 4.95, -2.7)} size={[2.0, 0.55, 1.3]} color="#ffc8e3" />
      <Block position={on(PLACE.sanctuary, 2.1, 4.95, -2.7)} size={[2.0, 0.55, 1.3]} color="#ffc8e3" />
      {/* Warm hanging gold arch lanterns */}
      <Block position={on(PLACE.sanctuary, -1.9, 3.55, -2.8)} size={[0.26, 0.34, 0.26]} color="#ffe07a" emissive="#ffb838" emissiveIntensity={1.2} />
      <Block position={on(PLACE.sanctuary, 1.9, 3.55, -2.8)} size={[0.26, 0.34, 0.26]} color="#ffe07a" emissive="#ffb838" emissiveIntensity={1.2} />
      <Glow position={on(PLACE.sanctuary, -1.9, 3.55, -2.8)} size={0.85} color="#ffe07a" opacity={0.14} />
      {/* Sanctuary wooden sign centered right under the arch */}
      <Sign position={on(PLACE.sanctuary, 0, 3.45, -2.35)} title="SAFE HOME" />
      {/* Twin friendly Iron Golems holding red poppies guarding the gate! */}
      <IronGolem position={on(PLACE.sanctuary, -3.55, 0, -2.1)} rotationY={0.28} flower armR={-0.75} scale={0.95} />
      <IronGolem position={on(PLACE.sanctuary, 3.55, 0, -2.1)} rotationY={-0.28} flower armR={-0.75} scale={0.95} />
      {/* Sanctuary perimeter picket fence & poppy beds cleanly lining outer edges */}
      <Fence from={on(PLACE.sanctuary, -6.2, 0, -2.8)} to={on(PLACE.sanctuary, -2.9, 0, -2.8)} />
      <Fence from={on(PLACE.sanctuary, 2.9, 0, -2.8)} to={on(PLACE.sanctuary, 6.2, 0, -2.8)} />
      {[
        [-3.6, 0.6, "#ff5566"], [3.6, 0.6, "#ffd84d"], [-3.8, 2.4, "#f79ec8"],
        [3.8, 2.4, "#ff5566"], [3.4, -0.8, "#ffd84d"], [-3.4, -0.8, "#ff5566"],
      ].map(([fx, fz, col], i) => (
        <group key={i} position={on(PLACE.sanctuary, fx as number, 0, fz as number)}>
          <Block position={[0, 0.14, 0]} size={[0.06, 0.28, 0.06]} color="#3a8a32" />
          <Block position={[0, 0.3, 0]} size={[0.2, 0.15, 0.2]} color={col as string} />
        </group>
      ))}
    </Zone>
  </>
);
