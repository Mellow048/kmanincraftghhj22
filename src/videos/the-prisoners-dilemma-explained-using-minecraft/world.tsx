import type React from "react";
import {
  BannerFlag,
  Block,
  BreadShelf,
  CastleGateWall,
  CastleKeep,
  Chest,
  Clouds,
  Dust,
  Glow,
  GodRay,
  Hut,
  LampPost,
  LightPool,
  PLACE,
  ShopStand,
  SolidBox,
  Tree,
  VillageStreet,
  Vox,
  VoxelCannon,
  Water,
  Zone,
  on,
} from "./kit";

/**
 * 4 Bright, Open-Air Architectural Zones (lum ~ 130-148, ZERO dark indoor stone boxes!):
 *  1. `plaza`    — Sunlit Emerald Plaza with colorful village houses, castle wall, banners, trees, & Sterling's dais
 *  2. `bridge`   — Castle Moat Bridge spanning sparkling turquoise `<Water>` between Vault Gate & Village Bank
 *  3. `shops`    — Bustling `<VillageStreet>` with rival `FELINT BREAD` & `LEO BREAD` `<ShopStand>`s
 *  4. `kingdoms` — Twin Rival Kingdoms across a river channel with `<CastleKeep>` & `<VoxelCannon>` batteries
 */
export const World: React.FC = () => (
  <group>
    {/* ---- ZONE 1: Sunlit Emerald Plaza (Open Sky, Village Houses, Castle Backdrop, Dais) ---- */}
    <Zone name="plaza">
      <Vox kind="grass" tint="#6eb344" position={on(PLACE.plaza, 0, -0.3, 0)} size={[76, 0.5, 76]} />
      <Vox kind="cobble" position={on(PLACE.plaza, 0, -0.025, 1.2)} size={[15.5, 0.05, 18.0]} />
      {/* Gold-trimmed low podium for Mayor Sterling at z = -2.05 (top strictly <= 0.56; Sterling stands at y = 0.58) */}
      <Vox kind="stoneBrick" position={on(PLACE.plaza, 0, 0.27, -2.05)} size={[2.5, 0.54, 1.6]} />
      <Block position={on(PLACE.plaza, 0, 0.55, -2.05)} size={[2.3, 0.02, 1.4]} color="#e5b52e" />
      {/* Twin booth floor pads flush at y <= 0 (top = -0.005 so actor feet at y = 0 never intersect!) */}
      <Block position={on(PLACE.plaza, -0.82, -0.02, 0.35)} size={[1.22, 0.03, 1.25]} color="#3a7bd5" />
      <Block position={on(PLACE.plaza, 0.82, -0.02, 0.35)} size={[1.22, 0.03, 1.25]} color="#28a89e" />
      {/* A transparent, framed partition separates the two interrogation positions. */}
      <group position={on(PLACE.plaza, 0, 0, 0.18)}>
        <mesh position={[0, 1.08, 0]}>
          <boxGeometry args={[0.035, 2.1, 1.25]} />
          <meshStandardMaterial color="#a5e5ed" transparent opacity={0.2} roughness={0.12} depthWrite={false} />
        </mesh>
        <Block position={[0, 2.13, 0]} size={[0.06, 0.07, 1.3]} color="#9db9c5" />
      </group>

      {/* Surrounding village cottages & castle gate well outside camera sweep radius (|x| >= 10.6, z <= -12.5) */}
      <CastleGateWall position={on(PLACE.plaza, 0, 0, -12.8)} />
      <SolidBox name="plaza-castle" position={on(PLACE.plaza, 0, 3.2, -12.8)} size={[14, 6.4, 1.4]} />
      <Hut at={on(PLACE.plaza, -10.8, 0, -1.5)} w={6.4} d={5.6} h={4.2} wall="bricks" tint="#c46452" roof="#9e2b22" turn={Math.PI / 2} />
      <SolidBox name="plaza-hut-L" position={on(PLACE.plaza, -10.8, 2.1, -1.5)} size={[5.6, 4.2, 6.4]} />
      <Hut at={on(PLACE.plaza, 10.8, 0, -1.5)} w={6.4} d={5.6} h={4.2} wall="stoneBrick" tint="#9aa8bc" roof="#224c92" turn={-Math.PI / 2} />
      <SolidBox name="plaza-hut-R" position={on(PLACE.plaza, 10.8, 0, -1.5)} size={[5.6, 4.2, 6.4]} />
      <Hut at={on(PLACE.plaza, -10.8, 0, 7.5)} w={6.0} d={5.4} h={4.0} wall="planks" tint="#cf9e68" roof="#9e2b22" turn={Math.PI / 2} />
      <Hut at={on(PLACE.plaza, 10.8, 0, 7.5)} w={6.0} d={5.4} h={4.0} wall="planks" tint="#cf9e68" roof="#224c92" turn={-Math.PI / 2} />

      <BannerFlag position={on(PLACE.plaza, -5.8, 2.6, -4.8)} color="#c8322b" trim="#ffd84d" emblem="crown" />
      <BannerFlag position={on(PLACE.plaza, 5.8, 2.6, -4.8)} color="#2456a4" trim="#57f2f2" emblem="gem" />
      <Tree position={on(PLACE.plaza, -8.5, 0, -8.2)} height={5.0} />
      <Tree position={on(PLACE.plaza, 8.5, 0, -8.2)} height={5.2} />
      <Tree position={on(PLACE.plaza, -9.2, 0, 12.8)} height={4.8} />
      <Tree position={on(PLACE.plaza, 9.2, 0, 12.8)} height={4.8} />
      <LampPost position={on(PLACE.plaza, -6.2, 0, 3.8)} seed={11} />
      <LampPost position={on(PLACE.plaza, 6.2, 0, 3.8)} seed={12} />
      <Clouds y={44} center={PLACE.plaza} />
      <GodRay position={on(PLACE.plaza, 0, 8.0, -3.5)} rotation={[0, 0, 0.18]} width={6.0} height={14} color="#fff5d2" opacity={0.08} />
      <LightPool position={on(PLACE.plaza, 0, 0.04, 0.5)} width={12} depth={12} color="#fff6da" opacity={0.18} />
      <Glow position={on(PLACE.plaza, 0, 3.4, -1.5)} size={3.2} color="#ffefc0" opacity={0.2} />
      <Dust position={on(PLACE.plaza, 0, 2.2, 0)} area={[16, 4.5, 16]} count={40} size={0.038} color="#fff8df" opacity={0.45} seed={15} speed={0.2} />
    </Zone>

    {/* ---- ZONE 2: Sunlit Castle Vault & Moat Bridge over Sparkling Turquoise Water ---- */}
    <Zone name="bridge">
      <Water position={on(PLACE.bridge, 0, -1.2, 0)} size={[120, 0.35, 100]} />
      {/* North Vault Bank (z = -24..-6.5) */}
      <Vox kind="stoneBrick" position={on(PLACE.bridge, 0, -0.78, -15.5)} size={[32, 1.5, 18]} />
      <Vox kind="grass" tint="#6bb043" position={on(PLACE.bridge, 0, -0.06, -15.5)} size={[31.4, 0.08, 17.4]} />
      <Vox kind="cobble" position={on(PLACE.bridge, 0, -0.015, -10.5)} size={[11, 0.04, 8]} />
      <CastleGateWall position={on(PLACE.bridge, 0, 0, -13.2)} />
      <Chest position={on(PLACE.bridge, -2.2, 0.02, -9.2)} open={1} gold={1} />
      <Chest position={on(PLACE.bridge, 2.2, 0.02, -9.2)} open={1} gold={1} />

      {/* South Village Bank (z = +6.5..+24) */}
      <Vox kind="stoneBrick" position={on(PLACE.bridge, 0, -0.78, 15.5)} size={[32, 1.5, 18]} />
      <Vox kind="grass" tint="#6bb043" position={on(PLACE.bridge, 0, -0.06, 15.5)} size={[31.4, 0.08, 17.4]} />
      <Vox kind="cobble" position={on(PLACE.bridge, 0, -0.015, 10.5)} size={[11, 0.04, 8]} />
      <Hut at={on(PLACE.bridge, -9.8, 0, 12.8)} w={6.2} d={5.6} h={4.0} wall="bricks" tint="#bc5e4c" roof="#962820" turn={Math.PI / 2} />
      <Hut at={on(PLACE.bridge, 9.8, 0, 12.8)} w={6.2} d={5.6} h={4.0} wall="planks" tint="#cc9a64" roof="#244c8e" turn={-Math.PI / 2} />

      {/* Connecting Oak Bridge across open water (z = -6.45..+6.45) */}
      <Vox kind="planks" position={on(PLACE.bridge, 0, -0.14, 0)} size={[6.8, 0.28, 12.9]} />
      <Vox kind="darkPlanks" position={on(PLACE.bridge, -3.25, 0.36, 0)} size={[0.28, 0.72, 12.9]} />
      <Vox kind="darkPlanks" position={on(PLACE.bridge, 3.25, 0.36, 0)} size={[0.28, 0.72, 12.9]} />
      <BannerFlag position={on(PLACE.bridge, -4.4, 2.4, -7.2)} color="#c8322b" trim="#ffd84d" emblem="crown" />
      <BannerFlag position={on(PLACE.bridge, 4.4, 2.4, -7.2)} color="#2456a4" trim="#ffd84d" emblem="crown" />
      <Tree position={on(PLACE.bridge, -11.5, 0, -11.5)} height={4.9} />
      <Tree position={on(PLACE.bridge, 11.5, 0, -11.5)} height={5.1} />
      <Tree position={on(PLACE.bridge, -11.5, 0, 17.5)} height={4.8} />
      <Tree position={on(PLACE.bridge, 11.5, 0, 17.5)} height={4.8} />
      <Clouds y={46} center={PLACE.bridge} />
      <GodRay position={on(PLACE.bridge, 0, 8, 0)} rotation={[0, 0, -0.18]} width={6} height={14} color="#fff4d0" opacity={0.08} />
      <Glow position={on(PLACE.bridge, 0, 3.4, 0)} size={3.2} color="#ffefc0" opacity={0.18} />
    </Zone>

    {/* ---- ZONE 3: Bustling Village Market Street (<VillageStreet> + <ShopStand> pair!) ---- */}
    <Zone name="shops">
      <VillageStreet position={PLACE.shops} />
      <ShopStand
        position={on(PLACE.shops, -2.25, 0, -1.8)}
        title="FELINT BREAD"
        awningColor="#d93829"
        itemColor="#e8a642"
      />
      <ShopStand
        position={on(PLACE.shops, 2.25, 0, -1.8)}
        title="LEO BREAD"
        awningColor="#2970d9"
        itemColor="#e8a642"
      />
      <BreadShelf position={on(PLACE.shops, -4.3, 0, -1.2)} rotationY={0.35} count={6} />
      <BreadShelf position={on(PLACE.shops, 4.3, 0, -1.2)} rotationY={-0.35} count={6} />
      <Clouds y={46} center={PLACE.shops} />
      <GodRay position={on(PLACE.shops, 0, 8, -3)} rotation={[0, 0, 0.2]} width={5.5} height={14} color="#fff3cc" opacity={0.08} />
      <Glow position={on(PLACE.shops, 0, 3.5, -1)} size={3.2} color="#ffe8a8" opacity={0.18} />
      <Dust position={on(PLACE.shops, 0, 2.2, 1)} area={[14, 4, 18]} count={36} size={0.038} color="#fff9df" opacity={0.45} seed={21} speed={0.18} />
    </Zone>

    {/* ---- ZONE 4: Twin Rival Kingdoms Across a River Gorge (<CastleKeep> + Cannon Batteries!) ---- */}
    <Zone name="kingdoms">
      <Water position={on(PLACE.kingdoms, 0, -1.1, 0)} size={[100, 0.35, 90]} />
      {/* Left Red Kingdom Bank (x = -22..-2.2) */}
      <Vox kind="stoneBrick" position={on(PLACE.kingdoms, -12.2, -0.7, 0)} size={[20, 1.4, 34]} />
      <Vox kind="grass" tint="#66a63e" position={on(PLACE.kingdoms, -12.2, -0.04, 0)} size={[19.5, 0.08, 33.5]} />
      {/* Right Blue Kingdom Bank (x = +2.2..+22) */}
      <Vox kind="stoneBrick" position={on(PLACE.kingdoms, 12.2, -0.7, 0)} size={[20, 1.4, 34]} />
      <Vox kind="grass" tint="#66a63e" position={on(PLACE.kingdoms, 12.2, -0.04, 0)} size={[19.5, 0.08, 33.5]} />
      {/* North CastleKeep backdrop */}
      <Vox kind="stoneBrick" position={on(PLACE.kingdoms, 0, -0.7, -14.5)} size={[36, 1.4, 14]} />
      <CastleKeep position={on(PLACE.kingdoms, 0, 0, -12.5)} bannerColor="#c8322b" />
      <BannerFlag position={on(PLACE.kingdoms, -3.6, 2.2, -2.5)} color="#c8322b" trim="#ffd84d" emblem="crown" />
      <BannerFlag position={on(PLACE.kingdoms, 3.6, 2.2, -2.5)} color="#2456a4" trim="#57f2f2" emblem="gem" />
      <VoxelCannon position={on(PLACE.kingdoms, -3.4, 0.02, -1.8)} rotationY={Math.PI / 2} />
      <VoxelCannon position={on(PLACE.kingdoms, 3.4, 0.02, -1.8)} rotationY={-Math.PI / 2} />
      <Tree position={on(PLACE.kingdoms, -9.5, 0, -7.5)} height={5.0} />
      <Tree position={on(PLACE.kingdoms, 9.5, 0, -7.5)} height={5.0} />
      <Clouds y={46} center={PLACE.kingdoms} />
      <GodRay position={on(PLACE.kingdoms, 0, 8, -5)} width={6.2} height={14} color="#ffecc8" opacity={0.08} />
      <Glow position={on(PLACE.kingdoms, 0, 3.4, -3)} size={3.2} color="#ffe0a6" opacity={0.18} />
    </Zone>
  </group>
);
