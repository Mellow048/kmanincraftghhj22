import React from "react";
import {
  Block,
  Clouds,
  Dust,
  Fence,
  Glow,
  GodRay,
  HarvestBunting,
  Hut,
  LampPost,
  LightPool,
  PLACE,
  Pine,
  Sign,
  SolidBox,
  Torch,
  Tree,
  VillageBakery,
  Vox,
  Zone,
  on,
} from "./kit";

/**
 * PURE `InThisTown` 3-ZONE WORLD — 100% ZERO Z-FIGHTING & `nobody-hits-the-slimes` ARCHITECTURAL RICHNESS!!
 *
 * CRITICAL ZERO-Z-FIGHTING FLOOR CONTRACT (Zone 1 `town`):
 * - Base Grass sub-ground: top = -0.14 (deep below every square tile!)
 * - Every surface tile in Town Square (`x = -12..+12, z = -14..+14`) has `top = 0.00, bottom = -0.10`
 *   and is tiled in STRICTLY NON-OVERLAPPING RECTANGLES:
 *   - Center Red Wool Hub:   x = -1.2..+1.2, z = -1.2..+1.2 (ONE tile — NEVER crossed!)
 *   - North Red Wool Arm:    x = -1.0..+1.0, z = -14.0..-1.2
 *   - South Red Wool Arm:    x = -1.0..+1.0, z = +1.2..+14.0
 *   - West Red Wool Arm:     x = -12.0..-1.2, z = -1.0..+1.0
 *   - East Red Wool Arm:     x = +1.2..+12.0, z = -1.0..+1.0
 *   - Gold Trim Edges:       0.20m strips strictly BESIDE each carpet arm (ZERO overlap!)
 *   - 4 Cobble Quadrants:    NW/NE/SW/SE starting strictly at |x| >= 1.2, |z| >= 1.2 (ZERO overlap!)
 * -> ZERO COPLANAR OVERLAPS = MATHEMATICALLY IMPOSSIBLE TO Z-FIGHT, AND ZERO FOOT CLIPPING!
 */
export const World: React.FC<{ night?: boolean }> = ({ night = false }) => (
  <group name="world">
    <Clouds y={22} span={140} />

    {/* ==================== ZONE 1: CARPET TOWN SQUARE + VILLAGE BAKERY + SCULK WELL ==================== */}
    <Zone name="town">
      <group position={PLACE.town}>
        {/* Sub-ground lush grass strictly below town tiles (`top = -0.14`) */}
        <Vox kind="grass" tint="#5fa341" position={[0, -0.44, 0]} size={[84, 0.6, 84]} />

        {/* ---- STRICTLY NON-OVERLAPPING MOSAIC TOWN SQUARE FLOOR (top = 0.00 everywhere!) ---- */}
        {/* 1. Center Red Wool Carpet Hub (`x = -1.2..+1.2, z = -1.2..+1.2`) */}
        <Block position={[0, -0.05, 0]} size={[2.4, 0.1, 2.4]} color="#c42424" />
        {/* 2. North & South Red Wool Arms (`x = -1.0..+1.0`, outside center hub `|z| >= 1.2`) */}
        <Block position={[0, -0.05, -7.6]} size={[2.0, 0.1, 12.8]} color="#c42424" />
        <Block position={[0, -0.05, 7.6]} size={[2.0, 0.1, 12.8]} color="#c42424" />
        {/* 3. West & East Red Wool Arms (`z = -1.0..+1.0`, outside center hub `|x| >= 1.2`) */}
        <Block position={[-6.6, -0.05, 0]} size={[10.8, 0.1, 2.0]} color="#c42424" />
        <Block position={[6.6, -0.05, 0]} size={[10.8, 0.1, 2.0]} color="#c42424" />
        {/* 4. Gold Wool Trim Strips strictly beside each arm (`0.20m` wide — ZERO overlap!) */}
        <Block position={[-1.1, -0.05, -7.6]} size={[0.2, 0.1, 12.8]} color="#e8b82e" />
        <Block position={[1.1, -0.05, -7.6]} size={[0.2, 0.1, 12.8]} color="#e8b82e" />
        <Block position={[-1.1, -0.05, 7.6]} size={[0.2, 0.1, 12.8]} color="#e8b82e" />
        <Block position={[1.1, -0.05, 7.6]} size={[0.2, 0.1, 12.8]} color="#e8b82e" />
        <Block position={[-6.6, -0.05, -1.1]} size={[10.8, 0.1, 0.2]} color="#e8b82e" />
        <Block position={[-6.6, -0.05, 1.1]} size={[10.8, 0.1, 0.2]} color="#e8b82e" />
        <Block position={[6.6, -0.05, -1.1]} size={[10.8, 0.1, 0.2]} color="#e8b82e" />
        <Block position={[6.6, -0.05, 1.1]} size={[10.8, 0.1, 0.2]} color="#e8b82e" />
        {/* 5. Four Cobblestone Quadrants strictly filling outer corners (`|x| = 1.2..12.0, |z| = 1.2..14.0`) */}
        <Vox kind="cobble" tint="#9a9c99" position={[-6.6, -0.05, -7.6]} size={[10.8, 0.1, 12.8]} />
        <Vox kind="cobble" tint="#9a9c99" position={[6.6, -0.05, -7.6]} size={[10.8, 0.1, 12.8]} />
        <Vox kind="cobble" tint="#9a9c99" position={[-6.6, -0.05, 7.6]} size={[10.8, 0.1, 12.8]} />
        <Vox kind="cobble" tint="#9a9c99" position={[6.6, -0.05, 7.6]} size={[10.8, 0.1, 12.8]} />

        {/* ---- CENTRAL MOSSY STONE-BRICK TOWN WELL (`[0, 0, -4.6]`) WITH DEEP SCULK GLOW ---- */}
        <group position={[0, 0, -4.6]}>
          <Vox kind="stoneBrick" position={[0, 0.45, -1.1]} size={[2.6, 0.9, 0.4]} />
          <Vox kind="stoneBrick" position={[0, 0.45, 1.1]} size={[2.6, 0.9, 0.4]} />
          <Vox kind="stoneBrick" position={[-1.1, 0.45, 0]} size={[0.4, 0.9, 1.8]} />
          <Vox kind="stoneBrick" position={[1.1, 0.45, 0]} size={[0.4, 0.9, 1.8]} />
          {/* Deep dark sculk pit floor + glowing cyan sculk sensor tendrils inside the well! */}
          <Block position={[0, 0.08, 0]} size={[1.8, 0.12, 1.8]} color="#08141a" />
          <Block position={[-0.4, 0.28, 0.2]} size={[0.14, 0.34, 0.14]} color="#2ae8ff" emissive="#12c4d9" emissiveIntensity={1.1} />
          <Block position={[0.45, 0.32, -0.25]} size={[0.14, 0.4, 0.14]} color="#2ae8ff" emissive="#12c4d9" emissiveIntensity={1.1} />
          <Block position={[0.05, 0.24, 0.4]} size={[0.14, 0.28, 0.14]} color="#18b4c9" emissive="#0d8c9e" emissiveIntensity={0.9} />
          {/* Timber Well Canopy Posts & Roof (high & open for clear Warden rise sightline!) */}
          <Vox kind="darkPlanks" position={[-1.1, 1.9, -1.1]} size={[0.26, 2.8, 0.26]} />
          <Vox kind="darkPlanks" position={[1.1, 1.9, -1.1]} size={[0.26, 2.8, 0.26]} />
          <Vox kind="darkPlanks" position={[0, 3.35, -1.1]} size={[2.8, 0.26, 0.65]} />
          <SolidBox name="town-well" position={[0, 0.45, -4.6]} size={[2.6, 0.9, 2.6]} />
        </group>

        {/* Cold White Snow Block Trough stacked right beside the well (`[3.8, 0, -4.5]`) — clear of carpet & well walk! */}
        <group position={[3.8, 0, -4.5]}>
          <Block position={[0, 0.38, 0]} size={[1.35, 0.76, 1.1]} color="#eef8ff" />
          <Block position={[-0.25, 0.92, -0.15]} size={[0.62, 0.36, 0.62]} color="#ffffff" />
          <Block position={[0.3, 0.88, 0.18]} size={[0.52, 0.28, 0.52]} color="#e6f5ff" />
          <Sign position={[0, 1.48, -0.56]} title="SNOW" />
        </group>

        {/* ---- RICH `nobody-hits-the-slimes`-TIER VILLAGE ARCHITECTURE (ZERO Explainer billboards!) ---- */}
        {/* Real Brick Village Bakery with Striped Awning & Bread Window on West Edge! */}
        <VillageBakery position={[-8.6, 0, 2.6]} night={night} />
        <SolidBox name="village-bakery" position={[-8.6, 2.2, 2.6]} size={[4.2, 4.4, 6.0]} />

        {/* Charming Multi-Colored Timber & Stone Cottages framing all 4 sides of Town Square */}
        <Hut at={[-8.6, 0, -6.2]} w={5.6} d={5.2} h={4.2} wall="planks" tint="#c79e63" roof="#7a3e28" turn={Math.PI / 2} lit={night} windows={[-1.2, 1.2]} />
        <Hut at={[8.6, 0, -6.2]} w={5.8} d={5.2} h={4.4} wall="stoneBrick" tint="#c4c0b4" roof="#3c5478" turn={-Math.PI / 2} lit={night} windows={[-1.2, 1.2]} />
        <Hut at={[8.6, 0, 3.2]} w={5.6} d={5.4} h={4.2} wall="bricks" tint="#b56c54" roof="#4f3524" turn={-Math.PI / 2} lit={night} windows={[-1.2, 1.2]} />
        <Hut at={[-5.2, 0, -12.6]} w={5.4} d={4.6} h={4.0} wall="planks" tint="#b58d56" roof="#6e3c26" turn={0} lit={night} windows={[-1.1, 1.1]} />
        <Hut at={[5.2, 0, -12.6]} w={5.4} d={4.6} h={4.0} wall="planks" tint="#c9a56e" roof="#495e3a" turn={0} lit={night} windows={[-1.1, 1.1]} />

        {/* Wooden Village Entrance Gate & Native Wooden Sign at South (`z = +14.5`, wide open & clear of cameras!) */}
        <group position={[0, 0, 14.5]}>
          <Vox kind="darkPlanks" position={[-3.6, 2.1, 0]} size={[0.55, 4.2, 0.55]} />
          <Vox kind="darkPlanks" position={[3.6, 2.1, 0]} size={[0.55, 4.2, 0.55]} />
          <Vox kind="darkPlanks" position={[0, 4.05, 0]} size={[8.0, 0.5, 0.7]} />
          <Sign position={[0, 3.35, -0.38]} rotationY={Math.PI} title={"STAY ON\nTHE CARPET!"} />
        </group>

        {/* Festive Colorful Village Bunting Pennants high along cottage eaves (well clear of cameras!) */}
        <HarvestBunting from={[-6.4, 5.2, -5.8]} to={[6.4, 5.2, -5.8]} sag={0.48} count={13} seed={1} />
        <HarvestBunting from={[-6.4, 5.1, -5.8]} to={[-6.4, 5.1, 3.2]} sag={0.45} count={11} seed={3} />
        <HarvestBunting from={[6.4, 5.1, -5.8]} to={[6.4, 5.1, 3.2]} sag={0.45} count={11} seed={5} />

        {/* Warm Lamp Posts & Lush Village Trees on outer corners (clear of all sightlines!) */}
        <LampPost position={[-5.8, 0, -2.5]} seed={1} />
        <LampPost position={[5.8, 0, -2.5]} seed={2} />
        <LampPost position={[-5.8, 0, 6.8]} seed={3} />
        <LampPost position={[5.8, 0, 6.8]} seed={4} />
        <Tree position={[-11.8, 0, -11.5]} height={4.5} spread={1.5} leaf="#3c8a36" />
        <Tree position={[11.8, 0, -11.5]} height={4.4} spread={1.5} leaf="#42943b" />
        <Pine position={[-12.5, 0, 9.5]} height={5.2} />
        <Pine position={[12.5, 0, 9.5]} height={5.2} />

        {/* Mandatory Volumetric Atmosphere */}
        <GodRay position={[0, 8.2, -4.5]} width={6.2} height={14} color="#fff4d2" opacity={0.07} />
        <LightPool position={[0, 0.04, 0]} width={14} depth={16} color="#fff7dd" opacity={0.14} />
        <Glow position={[0, 0.8, -4.6]} size={1.6} color="#2ae8ff" opacity={0.16} />
        <Dust position={[0, 2.6, 0]} area={[16, 5.5, 18]} count={48} size={0.048} color="#fff6d6" opacity={0.45} seed={19} speed={0.2} />
      </group>
    </Zone>

    {/* ==================== ZONE 2: QUIET VILLAGE SCHOOLHOUSE PORCH ==================== */}
    <Zone name="school">
      <group position={PLACE.school}>
        <Vox kind="grass" tint="#5fa341" position={[0, -0.44, 0]} size={[64, 0.6, 64]} />
        {/* Non-overlapping Red Carpet School Porch + Surrounding Cobble */}
        <Block position={[0, -0.05, 0]} size={[3.6, 0.1, 14]} color="#c42424" />
        <Vox kind="cobble" tint="#9a9c99" position={[-5.3, -0.05, 0]} size={[7.0, 0.1, 14]} />
        <Vox kind="cobble" tint="#9a9c99" position={[5.3, -0.05, 0]} size={[7.0, 0.1, 14]} />
        {/* Warm Timber Schoolhouse Facade behind porch (`z = -5.6`) */}
        <Hut at={[0, 0, -7.2]} w={10.8} d={5.6} h={4.8} wall="planks" tint="#bf955a" roof="#733924" turn={0} lit={night} windows={[-2.8, 2.8]} />
        <Sign position={[0, 3.6, -4.3]} title={"QUIET SCHOOL\nNO SNEEZING!"} />
        <Fence from={[-4.5, 0, 2.6]} to={[-1.9, 0, 2.6]} />
        <Fence from={[1.9, 0, 2.6]} to={[4.5, 0, 2.6]} />
        <Tree position={[-7.2, 0, -2.5]} height={4.2} spread={1.4} leaf="#3b8a36" />
        <Tree position={[7.2, 0, -2.5]} height={4.2} spread={1.4} leaf="#42943b" />
        <Torch position={[-2.2, 2.2, -4.3]} />
        <Torch position={[2.2, 2.2, -4.3]} />
      </group>
    </Zone>

    {/* ==================== ZONE 3: SUNSET HILLTOP ROAD (RAIDER ESCAPE!) ==================== */}
    <Zone name="hill">
      <group position={PLACE.hill}>
        <Vox kind="grass" tint="#55943b" position={[0, -0.44, 0]} size={[72, 0.6, 72]} />
        <Vox kind="planks" tint="#8a6842" position={[0, -0.05, 0]} size={[4.2, 0.1, 32]} />
        <Fence from={[-2.5, 0, -10]} to={[-2.5, 0, 10]} />
        <Fence from={[2.5, 0, -10]} to={[2.5, 0, 10]} />
        {[
          [-6.2, -8.5], [6.2, -8.5], [-7.5, -1.5], [7.5, -1.5], [-6.4, 5.5], [6.4, 5.5],
        ].map(([px, pz], i) => (
          <Pine key={i} position={[px!, 0, pz!]} height={5.0 + (i % 2) * 0.8} />
        ))}
        <Dust position={[0, 2.4, 0]} area={[14, 4.5, 20]} count={40} size={0.05} color="#ffd996" opacity={0.45} seed={55} speed={0.22} />
      </group>
    </Zone>
  </group>
);
