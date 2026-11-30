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
  LampPost,
  LightPool,
  PLACE,
  ShopStand,
  SolidBox,
  Torch,
  Tree,
  Vox,
  VoxelCannon,
  Zone,
  on,
} from "./kit";

export const World: React.FC = () => (
  <group>
    {/* ---- ZONE 1: Twin Soundproof Stone-Brick Interrogation Cells & Sterling's Dais ---- */}
    <Zone name="cells">
      <Vox kind="stoneBrick" position={on(PLACE.cells, 0, -0.32, 0)} size={[48, 0.6, 48]} />
      {/* Back fortress wall & Sterling's raised gold-trimmed balcony dais at y = 0.95, z = -1.8 */}
      <Vox kind="stoneBrick" position={on(PLACE.cells, 0, 2.8, -3.4)} size={[16, 5.6, 0.6]} />
      <SolidBox name="cells-back" position={on(PLACE.cells, 0, 2.8, -3.4)} size={[16, 5.6, 0.65]} />
      <Vox kind="stoneBrick" position={on(PLACE.cells, 0, 0.46, -1.8)} size={[2.2, 0.92, 1.4]} />
      <Block position={on(PLACE.cells, 0, 0.94, -1.8)} size={[1.95, 0.04, 1.15]} color="#d4a428" />

      {/* Thick waist-high stone-brick cell divider between Felint (-X) and Leo (+X) so Sterling on the y=0.95 dais is 100% unobstructed! */}
      <Vox kind="stoneBrick" position={on(PLACE.cells, 0, 0.45, 0.05)} size={[0.32, 0.9, 1.45]} />

      {/* Outer iron-bar cage walls on far left (-2.35) and far right (+2.35) + high overhead iron lintel */}
      {[-2.35, 2.35].map((x) => (
        <group key={x} position={on(PLACE.cells, x, 0, 0.1)}>
          <Vox kind="stoneBrick" position={[0, 1.5, -1.1]} size={[0.38, 3.0, 0.38]} />
          <Vox kind="stoneBrick" position={[0, 1.5, 1.1]} size={[0.38, 3.0, 0.38]} />
          {[-0.65, -0.22, 0.22, 0.65].map((z, i) => (
            <Block key={i} position={[0, 1.45, z]} size={[0.07, 2.8, 0.07]} color="#8e98a6" metalness={0.5} roughness={0.35} />
          ))}
        </group>
      ))}
      {/* Overhead iron-bar cell transom (y = 2.85, completely above actor heads!) */}
      <Vox kind="darkPlanks" position={on(PLACE.cells, 0, 2.95, 0.2)} size={[5.1, 0.22, 0.32]} />

      <BannerFlag position={on(PLACE.cells, -3.6, 2.2, -3.0)} color="#27549c" trim="#ffd84d" emblem="gem" width={0.7} height={1.6} />
      <BannerFlag position={on(PLACE.cells, 3.6, 2.2, -3.0)} color="#b5332a" trim="#ffd84d" emblem="gem" width={0.7} height={1.6} />
      <Torch position={on(PLACE.cells, -2.5, 2.3, -2.95)} />
      <Torch position={on(PLACE.cells, 2.5, 2.3, -2.95)} />
      <Glow position={on(PLACE.cells, 0, 2.35, -2.8)} size={1.6} color="#ffcf78" opacity={0.22} />
      <LightPool position={on(PLACE.cells, 0, 0.03, 0.4)} width={9} depth={8} color="#ffeabf" opacity={0.18} />
    </Zone>

    {/* ---- ZONE 2: Sunlit Treasury Vault Courtyard & Repeated-Games Plaza ---- */}
    <Zone name="vault">
      <Vox kind="grass" tint="#6eb046" position={on(PLACE.vault, 0, -0.32, 0)} size={[72, 0.6, 72]} />
      <Vox kind="stoneBrick" position={on(PLACE.vault, 0, -0.01, 0.5)} size={[9.5, 0.06, 12.0]} />
      <CastleGateWall position={on(PLACE.vault, 0, 0, -4.8)} />
      <Chest position={on(PLACE.vault, -1.9, 0.02, -3.2)} open={1} gold={1} />
      <Chest position={on(PLACE.vault, 1.9, 0.02, -3.2)} open={1} gold={1} />
      <Tree position={on(PLACE.vault, -7.2, 0, -2.5)} height={5.2} />
      <Tree position={on(PLACE.vault, 7.2, 0, -2.5)} height={5.4} />
      <LampPost position={on(PLACE.vault, -4.4, 0, 1.5)} seed={3} />
      <LampPost position={on(PLACE.vault, 4.4, 0, 1.5)} seed={4} />
      <Clouds y={30} span={120} center={PLACE.vault} />
      <GodRay position={on(PLACE.vault, 0, 7.2, -2)} width={5.8} height={13} color="#fff6d6" opacity={0.08} />
    </Zone>

    {/* ---- ZONE 3: Rival Bread Market Street (<ShopStand> pair!) ---- */}
    <Zone name="shops">
      <Vox kind="grass" tint="#6da844" position={on(PLACE.shops, 0, -0.32, 0)} size={[72, 0.6, 72]} />
      <Vox kind="cobble" position={on(PLACE.shops, 0, -0.01, 1.0)} size={[12.0, 0.06, 10.0]} />
      <ShopStand
        position={on(PLACE.shops, -2.35, 0, -2.4)}
        title="FELINT BREAD"
        awningColor="#d93829"
        itemColor="#e8a642"
      />
      <ShopStand
        position={on(PLACE.shops, 2.35, 0, -2.4)}
        title="LEO BREAD"
        awningColor="#2970d9"
        itemColor="#e8a642"
      />
      <BreadShelf position={on(PLACE.shops, -4.5, 0, -1.8)} rotationY={0.35} count={6} />
      <BreadShelf position={on(PLACE.shops, 4.5, 0, -1.8)} rotationY={-0.35} count={6} />
      <Tree position={on(PLACE.shops, -7.5, 0, -4.5)} height={5.2} />
      <Tree position={on(PLACE.shops, 7.5, 0, -4.5)} height={5.2} />
      <Clouds y={30} span={120} center={PLACE.shops} />
      <Dust position={on(PLACE.shops, 0, 2.2, 0)} area={[14, 4, 12]} count={32} size={0.04} color="#fff8df" opacity={0.45} seed={21} speed={0.18} />
    </Zone>

    {/* ---- ZONE 4: Twin Rival Kingdoms & Siege Cannon Arms Race (<CastleKeep>!) ---- */}
    <Zone name="kingdoms">
      <Vox kind="grass" tint="#649c3e" position={on(PLACE.kingdoms, 0, -0.32, 0)} size={[80, 0.6, 80]} />
      <Vox kind="cobble" position={on(PLACE.kingdoms, 0, -0.01, 0)} size={[14.0, 0.06, 12.0]} />
      <CastleKeep position={on(PLACE.kingdoms, 0, 0, -7.6)} bannerColor="#c8322b" />
      <BannerFlag position={on(PLACE.kingdoms, -3.8, 1.8, -2.2)} color="#c8322b" trim="#ffd84d" emblem="gem" width={0.72} height={1.6} />
      <BannerFlag position={on(PLACE.kingdoms, 3.8, 1.8, -2.2)} color="#27549c" trim="#ffd84d" emblem="gem" width={0.72} height={1.6} />
      {/* Background extra siege cannons lining the rampart */}
      <VoxelCannon position={on(PLACE.kingdoms, -2.8, 0.02, -1.6)} rotationY={0.45} />
      <VoxelCannon position={on(PLACE.kingdoms, 2.8, 0.02, -1.6)} rotationY={-0.45} />
      <Clouds y={32} span={130} center={PLACE.kingdoms} />
      <GodRay position={on(PLACE.kingdoms, 0, 7.5, -4)} width={6.2} height={14} color="#ffecc8" opacity={0.08} />
    </Zone>
  </group>
);
