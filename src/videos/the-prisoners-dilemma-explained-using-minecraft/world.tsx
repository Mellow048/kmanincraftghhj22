import React from "react";
import {
  BannerFlag,
  Block,
  Clouds,
  Dust,
  EmeraldStack,
  Glow,
  GodRay,
  LightPool,
  PLACE,
  ShopStall,
  SolidBox,
  StoneBillboard,
  Torch,
  Vox,
  Water,
  Zone,
} from "./kit";

/** Sleek Explainer-channel Quartz & Sea-Lantern Plaza Pillar (ZERO reused InThisTown LampPost!). */
function PlazaLightPillar({ position }: { position: [number, number, number] }) {
  return (
    <group position={position}>
      <Block position={[0, 0.3, 0]} size={[0.7, 0.6, 0.7]} color="#272f40" />
      <Block position={[0, 2.0, 0]} size={[0.38, 2.8, 0.38]} color="#edf0f5" />
      <Block position={[0, 3.65, 0]} size={[0.56, 0.58, 0.56]} color="#9bf2ff" emissive="#5ad8f0" emissiveIntensity={0.85} />
      <Block position={[0, 4.02, 0]} size={[0.68, 0.16, 0.68]} color="#f0c43a" />
    </group>
  );
}

/** Modern Quartz, Deepslate & Cyan-Glass Explainer Tower (matches `pyramid-schemes-explained` channel identity!). */
function CourtTower({ position, height = 10.5, accent = "#1fd168", inward = 1, name }: {
  position: [number, number, number];
  height?: number;
  accent?: string;
  inward?: number;
  name: string;
}) {
  return (
    <group position={position}>
      <Block position={[0, 1.0, 0]} size={[5.6, 2.0, 7.0]} color="#262d3d" />
      <Block position={[0, 2.0 + (height - 2.0) * 0.5, 0]} size={[5.2, height - 2.0, 6.6]} color="#eff2f7" />
      {[-1.8, 0, 1.8].map((wz, wi) => (
        <Block
          key={wi}
          position={[inward * 2.64, 2.4 + (height - 3.2) * 0.5, wz]}
          size={[0.12, height - 3.4, 1.25]}
          color="#5bbcd6"
          emissive="#2e8fa8"
          emissiveIntensity={0.28}
        />
      ))}
      <Block position={[inward * 2.66, 2.25, 0]} size={[0.14, 0.34, 6.7]} color={accent} emissive={accent} emissiveIntensity={0.45} />
      <Block position={[0, height + 0.3, 0]} size={[5.8, 0.6, 7.2]} color="#252c3a" />
      <Block position={[0, height + 0.72, 0]} size={[4.6, 0.26, 6.0]} color="#f0c43a" metalness={0.35} roughness={0.35} />
      <Block position={[0, height + 1.35, 0]} size={[0.65, 1.05, 0.65]} color={accent} emissive={accent} emissiveIntensity={0.55} />
      <SolidBox name={name} position={[position[0], height * 0.5, position[2]]} size={[5.6, height, 7.0]} />
    </group>
  );
}

/** Ornate Quartz-and-Glass Dilemma Booth (ZERO floor slab -> zero Z-fighting & zero foot intersection!). */
function DilemmaBooth({ position, accent }: { position: [number, number, number]; accent: string }) {
  return (
    <group position={position}>
      {[[-0.96, -0.96], [0.96, -0.96], [-0.96, 0.96], [0.96, 0.96]].map(([x, z], i) => (
        <Block key={i} position={[x, 1.4, z]} size={[0.16, 2.8, 0.16]} color="#2a3142" />
      ))}
      <mesh position={[0, 1.4, -0.96]}>
        <boxGeometry args={[1.76, 2.55, 0.07]} />
        <meshStandardMaterial color="#8fe0ff" transparent opacity={0.32} roughness={0.12} />
      </mesh>
      <mesh position={[-0.96, 1.4, 0]}>
        <boxGeometry args={[0.07, 2.55, 1.76]} />
        <meshStandardMaterial color="#8fe0ff" transparent opacity={0.28} roughness={0.12} />
      </mesh>
      <mesh position={[0.96, 1.4, 0]}>
        <boxGeometry args={[0.07, 2.55, 1.76]} />
        <meshStandardMaterial color="#8fe0ff" transparent opacity={0.28} roughness={0.12} />
      </mesh>
      <Block position={[0, 2.88, 0]} size={[2.22, 0.2, 2.22]} color="#252c3a" />
      <Block position={[0, 3.04, 0]} size={[1.95, 0.12, 1.95]} color={accent} emissive={accent} emissiveIntensity={0.48} />
    </group>
  );
}

/**
 * PURE EXPLAINER-CHANNEL 4-ZONE WORLD (ZERO InThisTown Huts/Villagers, ZERO Z-Fighting, ZERO Foot Clipping!):
 * Every floor tile is non-overlapping in X/Z with top STRICTLY at `y = 0.00` (sub-ground strictly at `top = -0.10`)!
 */
export function World() {
  return (
    <group name="world">
      <Clouds y={18} span={140} />

      {/* ==================== ZONE 1: EMERALD COURT PLAZA ==================== */}
      <Zone name="plaza">
        <group position={PLACE.plaza}>
          {/* Sub-ground warm sandstone foundation (top = -0.12, strictly below ALL tiles!) */}
          <Block position={[0, -0.42, 0]} size={[84, 0.6, 84]} color="#cbb589" />
          {/* NON-OVERLAPPING MOSAIC DECK (every tile top = 0.00, bottom = -0.10 -> ZERO Z-fighting & ZERO foot clipping!) */}
          {/* Center Deepslate Runway: x = -2.6..+2.6 */}
          <Block position={[0, -0.05, 0]} size={[5.2, 0.1, 36]} color="#293142" />
          {/* Flanking Emerald Accent Strips strictly beside runway: x = -3.0..-2.6 & +2.6..+3.0 */}
          <Block position={[-2.8, -0.05, 0]} size={[0.4, 0.1, 36]} color="#1fd168" emissive="#129947" emissiveIntensity={0.42} />
          <Block position={[2.8, -0.05, 0]} size={[0.4, 0.1, 36]} color="#1fd168" emissive="#129947" emissiveIntensity={0.42} />
          {/* Outer Quartz Promenade wings strictly outside emerald rails: x = -13..-3.0 & +3.0..+13 */}
          <Block position={[-8.0, -0.05, 0]} size={[10.0, 0.1, 36]} color="#ece6d8" />
          <Block position={[8.0, -0.05, 0]} size={[10.0, 0.1, 36]} color="#ece6d8" />

          {/* Twin Glass Dilemma Booths tightly staged at x = ±1.62 for bold 9:16 portrait framing! */}
          <DilemmaBooth position={[-1.62, 0, 0.25]} accent="#e86a3a" />
          <DilemmaBooth position={[1.62, 0, 0.25]} accent="#24b8c8" />

          {/* Grand Quartz, Deepslate & Gold Emerald Court Building (z = -9.6) */}
          <group position={[0, 0, -9.6]}>
            <Block position={[0, 3.2, -1.8]} size={[20, 6.4, 3.6]} color="#eff2f7" />
            <Block position={[0, 0.6, 0.4]} size={[18, 1.2, 1.8]} color="#272e3d" />
            {[-7.2, -4.2, -1.4, 1.4, 4.2, 7.2].map((cx, i) => (
              <group key={i} position={[cx, 1.2, 0.4]}>
                <Block position={[0, 2.5, 0]} size={[0.85, 5.0, 0.85]} color="#f4efe4" />
                <Block position={[0, 5.12, 0]} size={[1.15, 0.26, 1.15]} color="#f0c43a" />
              </group>
            ))}
            <Block position={[0, 6.8, -0.4]} size={[20.8, 0.7, 5.2]} color="#252c3a" />
            <Block position={[0, 7.45, -0.4]} size={[13.6, 0.65, 3.4]} color="#f0c43a" metalness={0.35} roughness={0.35} />
            <Block position={[0, 8.75, -0.4]} size={[1.4, 1.8, 0.7]} color="#25e874" emissive="#16b856" emissiveIntensity={0.65} />
            <StoneBillboard position={[0, 5.15, 1.1]} text={"EMERALD COURT\n100 EMERALD DEAL"} width={5.6} height={1.4} bgColor="#121a2b" textColor="#ffd84d" />
            <BannerFlag position={[-6.4, 4.4, 1.05]} color="#1fd168" />
            <BannerFlag position={[6.4, 4.4, 1.05]} color="#1fd168" />
          </group>

          {/* Six Modern Quartz & Cyan-Glass Exchange Towers (ZERO wooden huts!) */}
          <CourtTower position={[-12.8, 0, -6.5]} height={11.0} accent="#1fd168" inward={1} name="plaza-tower-nw" />
          <CourtTower position={[-12.8, 0, 2.5]} height={12.5} accent="#24a8d8" inward={1} name="plaza-tower-w" />
          <CourtTower position={[-12.8, 0, 11.0]} height={10.0} accent="#f0c43a" inward={1} name="plaza-tower-sw" />
          <CourtTower position={[12.8, 0, -6.5]} height={11.5} accent="#24a8d8" inward={-1} name="plaza-tower-ne" />
          <CourtTower position={[12.8, 0, 2.5]} height={12.0} accent="#1fd168" inward={-1} name="plaza-tower-e" />
          <CourtTower position={[12.8, 0, 11.0]} height={10.5} accent="#f0c43a" inward={-1} name="plaza-tower-se" />

          {/* Sleek Sea-Lantern Plaza Light Pillars */}
          <PlazaLightPillar position={[-7.6, 0, -4.8]} />
          <PlazaLightPillar position={[7.6, 0, -4.8]} />
          <PlazaLightPillar position={[-7.6, 0, 6.2]} />
          <PlazaLightPillar position={[7.6, 0, 6.2]} />

          {/* Mandatory Volumetric Atmosphere */}
          <GodRay position={[0, 8.8, -3.5]} rotation={[0, 0, 0.14]} width={6.4} height={15} color="#fff5d4" opacity={0.07} />
          <LightPool position={[0, 0.04, 0.4]} width={15} depth={15} color="#fff6d6" opacity={0.14} />
          <Glow position={[0, 2.4, -7.8]} size={1.8} color="#1fd168" opacity={0.14} />
          <Dust position={[0, 2.8, 0]} area={[16, 5.5, 16]} count={45} size={0.045} color="#a8ffcf" opacity={0.42} seed={17} speed={0.2} />
        </group>
      </Zone>

      {/* ==================== ZONE 2: OCEAN DRAWBRIDGE & STERLING'S GOLD VAULT CASTLE ==================== */}
      <Zone name="bridge">
        <group position={PLACE.bridge}>
          <Block position={[0, -0.85, 0]} size={[84, 0.6, 84]} color="#1f4c70" />
          <Water position={[0, -0.22, 0]} size={[72, 0.08, 22]} />
          {/* North Castle Island (z = -24..-8.8, top = 0.00) */}
          <Vox position={[0, -0.32, -16.4]} size={[34, 0.64, 15.2]} kind="stoneBrick" />
          {/* South Landing Island (z = +8.8..+24, top = 0.00) */}
          <Block position={[0, -0.32, 16.4]} size={[34, 0.64, 15.2]} color="#cbb589" />
          {/* NON-OVERLAPPING Bridge Deck (z = -8.8..+8.8, top = 0.00): Center Deepslate Runner + Left/Right Stone Edges */}
          <Block position={[0, -0.18, 0]} size={[3.4, 0.36, 17.6]} color="#293142" />
          <Vox position={[-2.75, -0.18, 0]} size={[2.1, 0.36, 17.6]} kind="stoneBrick" />
          <Vox position={[2.75, -0.18, 0]} size={[2.1, 0.36, 17.6]} kind="stoneBrick" />
          {[-7.4, 7.4].map((z, i) => (
            <group key={i}>
              <Vox position={[-3.6, 0.45, z]} size={[0.56, 0.9, 0.56]} kind="stoneBrick" />
              <Vox position={[3.6, 0.45, z]} size={[0.56, 0.9, 0.56]} kind="stoneBrick" />
              <Torch position={[-3.6, 0.94, z]} />
              <Torch position={[3.6, 0.94, z]} />
            </group>
          ))}
          <Block position={[-3.6, 0.12, 0]} size={[0.3, 0.24, 14.2]} color="#6f7885" />
          <Block position={[3.6, 0.12, 0]} size={[0.3, 0.24, 14.2]} color="#6f7885" />

          {/* Mayor Sterling's Gilded Emerald Vault Castle */}
          <group position={[0, 0, -14.2]}>
            <Vox position={[0, 3.8, 0]} size={[15.5, 7.6, 5.2]} kind="stoneBrick" />
            <Vox position={[-7.8, 5.2, 0.6]} size={[3.4, 10.4, 3.8]} kind="stoneBrick" />
            <Vox position={[7.8, 5.2, 0.6]} size={[3.4, 10.4, 3.8]} kind="stoneBrick" />
            <Block position={[-7.8, 10.6, 0.6]} size={[3.8, 0.45, 4.2]} color="#f0c43a" />
            <Block position={[7.8, 10.6, 0.6]} size={[3.8, 0.45, 4.2]} color="#f0c43a" />
            <Block position={[0, 1.9, 2.68]} size={[3.8, 3.8, 0.26]} color="#141822" />
            <Block position={[0, 3.9, 2.74]} size={[4.2, 0.36, 0.34]} color="#f0c43a" />
            <EmeraldStack position={[0, 0.08, 2.35]} scale={1.55} />
            <StoneBillboard position={[0, 5.8, 2.72]} text={"MAYOR STERLING\nGOLD VAULT"} width={5.2} height={1.2} bgColor="#162135" textColor="#ffd84d" />
            <BannerFlag position={[-4.5, 4.6, 2.75]} color="#f0c43a" />
            <BannerFlag position={[4.5, 4.6, 2.75]} color="#f0c43a" />
          </group>
        </group>
      </Zone>

      {/* ==================== ZONE 3: SLEEK QUARTZ RIVAL BAKERY BAZAAR ==================== */}
      <Zone name="market">
        <group position={PLACE.market}>
          <Block position={[0, -0.42, 0]} size={[80, 0.6, 80]} color="#cbb589" />
          {/* NON-OVERLAPPING Bazaar Deck (top = 0.00 everywhere!) */}
          <Block position={[0, -0.05, 0]} size={[4.2, 0.1, 28]} color="#2b3242" />
          <Block position={[-6.6, -0.05, 0]} size={[9.0, 0.1, 28]} color="#ece6d8" />
          <Block position={[6.6, -0.05, 0]} size={[9.0, 0.1, 28]} color="#ece6d8" />
          <ShopStall position={[-3.3, 0, -2.0]} rotationY={0.22} price="2" />
          <ShopStall position={[3.3, 0, -2.0]} rotationY={-0.22} price="1" />
          <StoneBillboard position={[-3.3, 3.35, -1.6]} text={"BAKER A\n2 EMERALDS"} width={2.8} height={0.85} bgColor="#182236" textColor="#ffd84d" />
          <StoneBillboard position={[3.3, 3.35, -1.6]} text={"BAKER B\n1 EMERALD!"} width={2.8} height={0.85} bgColor="#3d1414" textColor="#ff8c66" />
          <CourtTower position={[-11.2, 0, -2.5]} height={9.5} accent="#f0c43a" inward={1} name="mkt-tower-l" />
          <CourtTower position={[11.2, 0, -2.5]} height={9.5} accent="#24a8d8" inward={-1} name="mkt-tower-r" />
          <Block position={[0, 3.4, -10.5]} size={[22, 6.8, 3.4]} color="#edf0f5" />
          <Block position={[0, 7.0, -10.5]} size={[22.8, 0.5, 3.8]} color="#272e3d" />
          <StoneBillboard position={[0, 4.8, -8.7]} text={"PRICE WAR MARKET\nPROFITS = ZERO"} width={5.2} height={1.2} bgColor="#162135" textColor="#ff7b6b" />
        </group>
      </Zone>

      {/* ==================== ZONE 4: RIVAL KINGDOM CANNON RIVER ==================== */}
      <Zone name="river">
        <group position={PLACE.river}>
          <Block position={[0, -0.76, 0]} size={[80, 0.6, 80]} color="#1f4c70" />
          <Water position={[0, -0.18, 0]} size={[6.0, 0.08, 34]} />
          <Vox position={[-16.5, -0.26, 0]} size={[27.0, 0.52, 34]} kind="stoneBrick" />
          <Vox position={[16.5, -0.26, 0]} size={[27.0, 0.52, 34]} kind="stoneBrick" />
          <Vox position={[-9.5, 2.8, -4.5]} size={[6.2, 5.6, 12.5]} kind="stoneBrick" />
          <Vox position={[9.5, 2.8, -4.5]} size={[6.2, 5.6, 12.5]} kind="stoneBrick" />
          <BannerFlag position={[-6.3, 4.4, -2.0]} color="#e04338" />
          <BannerFlag position={[6.3, 4.4, -2.0]} color="#2b82d6" />
          <Torch position={[-6.0, 2.2, 0.5]} />
          <Torch position={[6.0, 2.2, 0.5]} />
          <Block position={[0, 2.4, -14]} size={[34, 4.8, 3.2]} color="#273142" />
        </group>
      </Zone>
    </group>
  );
}
