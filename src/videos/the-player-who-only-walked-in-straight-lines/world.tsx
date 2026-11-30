import React from "react";
import {
  Block,
  Clouds,
  ComputerRoomMap,
  Dust,
  Glow,
  GodRay,
  LightPool,
  PLACE,
  Sign,
  Torch,
  Tree,
  VillageStreet,
  Vox,
  Water,
  Zone,
  on,
} from "./kit";

/**
 * PURE SERVERLORE 6-ZONE WORLD (matches `only-bought-name-tags` craft — ZERO Z-Fighting, ZERO cross-topic clones!):
 * 1. `town`:    Native `<VillageStreet />` SMP Spawn Boulevard + `"SURVIVAL SMP"` Spawn Arch
 * 2. `forest`:  Deep Spruce & Oak Wilderness Trail (non-overlapping dirt strip flush at y = 0.00!)
 * 3. `mine`:    Torchlit Stone-Brick Underground Cave Tunnel with glowing blue Diamond Ore veins!
 * 4. `bedroom`: Native `<ComputerRoomMap />` enclosed IRL Gaming Room (shot FRONT-SIDE showing Leo's face + Arm Cast!)
 * 5. `cabin`:   Cozy enclosed Dark-Oak Cabin Interior + Fireplace Hearth + Bookshelves (zero overlapping rugs!)
 * 6. `rails`:   Scenic Golden Powered Rail Trestle Valley over a crystal river lined with warm glowing lanterns!
 */
export const World: React.FC<{ night?: boolean }> = ({ night = false }) => (
  <group name="world">
    <Clouds y={26} span={140} />

    {/* ==================== ZONE 1: SMP SPAWN BOULEVARD (`VillageStreet`) ==================== */}
    <Zone name="town">
      <VillageStreet position={PLACE.town} night={night} />
      {/* Grand SMP Spawn Arch cleanly spanning curb-to-curb (`|x| = 3.8`, zero collision with center road!) */}
      <group position={on(PLACE.town, 0, 0, -9.2)}>
        <Vox kind="darkPlanks" tint="#452c1a" position={[-3.8, 2.2, 0]} size={[0.68, 4.4, 0.68]} />
        <Vox kind="darkPlanks" tint="#452c1a" position={[3.8, 2.2, 0]} size={[0.68, 4.4, 0.68]} />
        <Vox kind="darkPlanks" tint="#543620" position={[0, 4.35, 0]} size={[8.6, 0.65, 0.85]} />
        <Sign position={[0, 3.55, 0.45]} title="SURVIVAL SMP" />
      </group>
      <GodRay position={on(PLACE.town, 0, 7.6, -4)} width={5.8} height={14} color="#fff3cf" opacity={0.07} />
      <LightPool position={on(PLACE.town, 0, 0.03, 0)} width={12} depth={18} color="#fff7dd" opacity={0.14} />
      <Glow position={on(PLACE.town, 0, 3.6, -8.8)} size={1.4} color="#ffd978" opacity={0.14} />
      <Dust position={on(PLACE.town, 0, 2.6, 0)} area={[14, 5, 18]} count={40} size={0.045} color="#fff7d6" opacity={0.4} seed={11} speed={0.2} />
    </Zone>

    {/* ==================== ZONE 2: DEEP WILDERNESS FOREST ==================== */}
    <Zone name="forest">
      {/* Sub-ground grass cleanly BELOW flush trail (top = -0.06 vs trail top = 0.00 -> ZERO Z-fighting!) */}
      <Vox kind="grass" tint="#3b6e34" position={on(PLACE.forest, 0, -0.36, 0)} size={[64, 0.6, 64]} />
      <Vox kind="planks" tint="#7a5836" position={on(PLACE.forest, 0, -0.03, 0)} size={[3.6, 0.06, 38]} />
      {[
        [-4.8, -9.0, 1.35], [4.8, -9.0, 1.35], [-7.4, -5.2, 1.5], [7.4, -5.2, 1.45],
        [-4.6, -1.8, 1.25], [4.6, -1.8, 1.3], [-7.2, 2.8, 1.45], [7.2, 2.8, 1.4],
        [-4.8, 7.2, 1.3], [4.8, 7.2, 1.3], [-2.5, -13.0, 1.55], [2.5, -13.0, 1.55],
      ].map(([tx, tz, sc], i) => (
        <Tree key={i} position={on(PLACE.forest, tx!, 0, tz!)} height={3.5 * sc!} spread={1.2 * sc!} leaf="#2b6e2f" />
      ))}
      <Dust position={on(PLACE.forest, 0, 2.5, 0)} area={[12, 4.5, 18]} count={42} size={0.05} color="#d4ffba" opacity={0.42} seed={22} speed={0.2} />
    </Zone>

    {/* ==================== ZONE 3: UNDERGROUND DIAMOND MINE TUNNEL ==================== */}
    <Zone name="mine">
      <Vox kind="cobble" tint="#4b525e" position={on(PLACE.mine, 0, -0.3, 0)} size={[24, 0.6, 34]} />
      <Vox kind="stoneBrick" tint="#3e444f" position={on(PLACE.mine, -4.4, 2.6, 0)} size={[1.8, 5.2, 30]} />
      <Vox kind="stoneBrick" tint="#3e444f" position={on(PLACE.mine, 4.4, 2.6, 0)} size={[1.8, 5.2, 30]} />
      <Vox kind="stoneBrick" tint="#343a44" position={on(PLACE.mine, 0, 2.6, -12.5)} size={[10.5, 5.2, 1.8]} />
      {/* Glowing blue diamond ore veins & oak timber mine frames */}
      {[-8.5, -3.5, 1.5, 6.5].map((mz, i) => (
        <group key={i} position={on(PLACE.mine, 0, 0, mz)}>
          <Vox kind="darkPlanks" tint="#573920" position={[-3.3, 2.2, 0]} size={[0.38, 4.4, 0.38]} />
          <Vox kind="darkPlanks" tint="#573920" position={[3.3, 2.2, 0]} size={[0.38, 4.4, 0.38]} />
          <Vox kind="darkPlanks" tint="#573920" position={[0, 4.3, 0]} size={[7.0, 0.42, 0.42]} />
          <Torch position={[-3.0, 2.4, 0.25]} />
          <Torch position={[3.0, 2.4, 0.25]} />
        </group>
      ))}
      <Block position={on(PLACE.mine, -3.45, 1.5, -6.2)} size={[0.25, 0.5, 0.5]} color="#3de6ff" emissive="#1ec2db" emissiveIntensity={0.85} />
      <Block position={on(PLACE.mine, 3.45, 1.9, -1.2)} size={[0.25, 0.5, 0.5]} color="#3de6ff" emissive="#1ec2db" emissiveIntensity={0.85} />
      <pointLight position={on(PLACE.mine, 0, 2.8, 0)} color="#ffbd6b" intensity={4.5} distance={14} decay={1.6} />
    </Zone>

    {/* ==================== ZONE 4: ENCLOSED IRL GAMING BEDROOM (`ComputerRoomMap`) ==================== */}
    <Zone name="bedroom">
      <ComputerRoomMap position={PLACE.bedroom} screenText="SMP - LEO" clockText="10:15 PM" />
      <pointLight position={on(PLACE.bedroom, 0.6, 2.2, 1.2)} color="#ffe8c4" intensity={6.5} distance={10} decay={1.6} />
      <LightPool position={on(PLACE.bedroom, 0, 0.03, -1.2)} width={5.5} depth={5.5} color="#ffd89c" opacity={0.14} />
    </Zone>

    {/* ==================== ZONE 5: COZY ENCLOSED OAK CABIN INTERIOR ==================== */}
    <Zone name="cabin">
      {/* Sub-floor cleanly separated below flush crimson rug (ZERO Z-fighting!) */}
      <Vox kind="planks" tint="#7d5530" position={on(PLACE.cabin, 0, -0.34, 0)} size={[12, 0.6, 12]} />
      {/* Non-overlapping floor strips around center rug (`x = -2.1..+2.1, z = -2.1..+1.1`) */}
      <Block position={on(PLACE.cabin, 0, -0.02, -0.5)} size={[4.2, 0.04, 3.2]} color="#b03a3c" />
      <Vox kind="darkPlanks" tint="#4f331c" position={on(PLACE.cabin, 0, 2.2, -4.4)} size={[12, 4.4, 0.4]} />
      <Vox kind="darkPlanks" tint="#462d18" position={on(PLACE.cabin, -5.8, 2.2, 0.6)} size={[0.4, 4.4, 10.4]} />
      <Vox kind="darkPlanks" tint="#462d18" position={on(PLACE.cabin, 5.8, 2.2, 0.6)} size={[0.4, 4.4, 10.4]} />
      {/* Stone fireplace hearth + bookshelves */}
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

    {/* ==================== ZONE 6: GOLDEN POWERED RAIL COASTER VALLEY (ZERO Z-FIGHTING!) ==================== */}
    <Zone name="rails">
      {/* Sub-ground lush valley grass (top = -0.10 -> zero overlap with river or bridge!) */}
      <Vox kind="grass" tint="#5ea342" position={on(PLACE.rails, 0, -0.4, 0)} size={[72, 0.6, 72]} />
      {/* Crystal valley river crossing neatly under the elevated timber trestle */}
      <Water position={on(PLACE.rails, 0, -0.14, -1.5)} size={[64, 0.06, 5.2]} />
      {/* Elevated Dark-Oak Timber Rail Trestle Deck (y = +0.10..+0.26 — zero ground Z-fighting!) */}
      <Vox kind="darkPlanks" tint="#593a1f" position={on(PLACE.rails, 0, 0.18, 0)} size={[2.5, 0.16, 36]} />
      {/* Raised Timber Sleepers cleanly at y = 0.28 + Twin Golden Powered Rails cleanly at y = 0.33 + Glowing Redstone Core! */}
      {Array.from({ length: 24 }).map((_, i) => {
        const rz = -15 + i * 1.3;
        return <Block key={i} position={on(PLACE.rails, 0, 0.28, rz)} size={[1.85, 0.04, 0.24]} color="#422a16" />;
      })}
      <Block position={on(PLACE.rails, -0.62, 0.33, 0)} size={[0.14, 0.06, 35.4]} color="#ffd84d" emissive="#e6a800" emissiveIntensity={0.65} />
      <Block position={on(PLACE.rails, 0.62, 0.33, 0)} size={[0.14, 0.06, 35.4]} color="#ffd84d" emissive="#e6a800" emissiveIntensity={0.65} />
      <Block position={on(PLACE.rails, 0, 0.315, 0)} size={[0.16, 0.03, 35.4]} color="#ff3b30" emissive="#e01e14" emissiveIntensity={0.9} />
      {/* Warm Golden Lantern Posts lining BOTH sides cleanly wide of camera paths (`|x| = 3.8`)! */}
      {[-11, -6, -1, 4, 9].map((lz, i) => (
        <React.Fragment key={i}>
          <group position={on(PLACE.rails, -3.8, 0, lz)}>
            <Vox kind="darkPlanks" tint="#452b17" position={[0, 1.5, 0]} size={[0.28, 3.0, 0.28]} />
            <Block position={[0.45, 2.85, 0]} size={[0.9, 0.2, 0.2]} color="#452b17" />
            <Block position={[0.78, 2.55, 0]} size={[0.3, 0.38, 0.3]} color="#ffe07a" emissive="#ffb838" emissiveIntensity={1.2} />
          </group>
          <group position={on(PLACE.rails, 3.8, 0, lz)}>
            <Vox kind="darkPlanks" tint="#452b17" position={[0, 1.5, 0]} size={[0.28, 3.0, 0.28]} />
            <Block position={[-0.45, 2.85, 0]} size={[0.9, 0.2, 0.2]} color="#452b17" />
            <Block position={[-0.78, 2.55, 0]} size={[0.3, 0.38, 0.3]} color="#ffe07a" emissive="#ffb838" emissiveIntensity={1.2} />
          </group>
        </React.Fragment>
      ))}
      {/* Scenic pine & oak forest hills framing left & right */}
      {[
        [-7.5, -10.5, 1.4], [7.5, -10.5, 1.4], [-8.8, -3.5, 1.5], [8.8, -3.5, 1.5],
        [-7.8, 4.5, 1.35], [7.8, 4.5, 1.35], [-9.2, 11.0, 1.45], [9.2, 11.0, 1.45],
      ].map(([tx, tz, sc], i) => (
        <Tree key={i} position={on(PLACE.rails, tx!, 0, tz!)} height={3.5 * sc!} spread={1.2 * sc!} leaf="#348036" />
      ))}
      <Dust position={on(PLACE.rails, 0, 2.4, 0)} area={[16, 4.5, 24]} count={50} size={0.055} color="#ffe794" opacity={0.58} seed={77} speed={0.24} />
    </Zone>
  </group>
);
