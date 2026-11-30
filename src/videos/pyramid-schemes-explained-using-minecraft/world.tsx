import React from "react";
import { BannerFlag, StoneBillboard } from "../../../Topics/Explainer";
import { Block, Clouds, Dust, Glow, GodRay, LightPool, Sign, SolidBox, Torch, Vox, Zone } from "../../engine";
import { BreadLoafProp, EmeraldStack, IronSwordProp, PLACE, on } from "./kit";

/**
 * Original 100%-Custom Minecraft "Emerald Grand Exchange Plaza" (ZERO reused VillageStreet!):
 * Sleek Sandstone & Quartz trading promenade, Deepslate & Glowing Emerald trade lanes,
 * towering modern Quartz/Deepslate/Cyan-Glass Exchange Towers, Triumphal Emerald Arch,
 * Sea-Lantern Obsidian Pillars, and manicured Emerald Planters!
 */
const EmeraldGrandExchange: React.FC<{ base: [number, number, number]; night?: boolean }> = ({
  base,
  night = false,
}) => {
  const towerPositions: Array<[number, number, number, string]> = [
    [-13.4, -10.5, 11.5, "#19b868"],
    [-13.4, -0.5, 13.5, "#24a8d8"],
    [-13.4, 9.5, 10.5, "#e8b434"],
    [13.4, -10.5, 12.0, "#24a8d8"],
    [13.4, -0.5, 13.0, "#19b868"],
    [13.4, 9.5, 11.0, "#e8b434"],
  ];

  return (
    <group position={base}>
      {/* Sub-ground warm sandstone foundation (top safely <= -0.008 so avatars never Z-fight!) */}
      <Block position={[0, -0.32, 0]} size={[76, 0.56, 76]} color="#cbb589" />
      {/* Grand Quartz & Polished Sandstone Plaza Promenade (x = -10.5..+10.5, z = -16..+20) */}
      <Block position={[0, -0.05, 1]} size={[21, 0.08, 38]} color="#ece6d8" />
      {/* Sleek Polished Deepslate Central Trade Carpet running straight north to Sterling's Gold Booth */}
      <Block position={[0, -0.015, 2]} size={[5.8, 0.02, 34]} color="#2b3242" />
      {/* Glowing Emerald Accent Trade Rails flanking the central boulevard */}
      <Block position={[-3.15, -0.014, 2]} size={[0.42, 0.02, 34]} color="#1fd168" emissive="#129947" emissiveIntensity={0.35} />
      <Block position={[3.15, -0.014, 2]} size={[0.42, 0.02, 34]} color="#1fd168" emissive="#129947" emissiveIntensity={0.35} />
      {/* Crisp Quartz Checkered Cross-Tiles along the Exchange Boulevard */}
      {[-12, -8, -4, 0, 4, 8, 12].map((cz) => (
        <React.Fragment key={cz}>
          <Block position={[-6.4, -0.014, cz]} size={[3.6, 0.02, 2.2]} color="#dfd5c0" />
          <Block position={[6.4, -0.014, cz]} size={[3.6, 0.02, 2.2]} color="#dfd5c0" />
          <Block position={[0, -0.012, cz]} size={[2.2, 0.012, 0.35]} color="#f0c846" />
        </React.Fragment>
      ))}

      {/* Grand Quartz, Deepslate & Emerald Triumphal Exchange Arch enclosing the north skyline (z = -15.2) */}
      <group position={[0, 0, -15.2]}>
        <Block position={[-6.4, 4.2, 0]} size={[2.4, 8.4, 2.4]} color="#edf0f5" />
        <Block position={[6.4, 4.2, 0]} size={[2.4, 8.4, 2.4]} color="#edf0f5" />
        <Block position={[-6.4, 4.2, 1.24]} size={[0.55, 7.2, 0.14]} color="#1fd168" emissive="#10a84e" emissiveIntensity={0.4} />
        <Block position={[6.4, 4.2, 1.24]} size={[0.55, 7.2, 0.14]} color="#1fd168" emissive="#10a84e" emissiveIntensity={0.4} />
        <Block position={[0, 8.4, 0]} size={[15.8, 1.65, 2.6]} color="#272e3d" />
        <Block position={[0, 9.45, 0]} size={[16.4, 0.45, 2.9]} color="#f2c43a" metalness={0.35} roughness={0.35} />
        {/* Glowing Giant Emerald Exchange Crest atop the Triumphal Arch */}
        <Block position={[0, 10.6, 0]} size={[1.4, 1.9, 0.7]} color="#25e874" emissive="#16b856" emissiveIntensity={0.65} />
        <Block position={[0, 10.6, 0.38]} size={[0.8, 1.25, 0.15]} color="#8affb8" emissive="#52f592" emissiveIntensity={0.7} castShadow={false} />
        {/* Low perimeter quartz balustrade closing off north horizon */}
        <Block position={[-11.5, 2.2, -1.2]} size={[9.5, 4.4, 1.2]} color="#dce2eb" />
        <Block position={[11.5, 2.2, -1.2]} size={[9.5, 4.4, 1.2]} color="#dce2eb" />
        <Block position={[0, 2.0, -5.0]} size={[26, 4.0, 1.4]} color="#c9d3e0" />
      </group>

      {/* Six Towering Modern Quartz, Deepslate & Cyan-Glass Financial Exchange Towers (x = ±13.4) */}
      {towerPositions.map(([tx, tz, th, accent], idx) => {
        const inward = tx < 0 ? 1 : -1;
        return (
          <group key={idx} position={[tx, 0, tz]}>
            {/* Polished deepslate podium */}
            <Block position={[0, 1.1, 0]} size={[6.0, 2.2, 7.6]} color="#2c3342" />
            {/* Sleek white quartz tower body */}
            <Block position={[0, 2.2 + (th - 2.2) * 0.5, 0]} size={[5.6, th - 2.2, 7.2]} color="#eff2f7" />
            {/* Vertical cyan-tinted skyscraper glass curtain bays facing the plaza */}
            {[-2.0, 0, 2.0].map((wz, wi) => (
              <Block
                key={wi}
                position={[inward * 2.83, 2.4 + (th - 3.2) * 0.5, wz]}
                size={[0.12, th - 3.6, 1.35]}
                color={night ? "#4ad8ff" : "#5bbcd6"}
                emissive={night ? "#2ab8e6" : "#2e8fa8"}
                emissiveIntensity={night ? 0.85 : 0.25}
              />
            ))}
            {/* Horizontal gold & emerald financial ticker bands */}
            <Block position={[inward * 2.86, 2.35, 0]} size={[0.14, 0.34, 7.3]} color={accent} emissive={accent} emissiveIntensity={0.45} />
            <Block position={[0, th + 0.3, 0]} size={[6.2, 0.6, 7.8]} color="#252c3a" />
            <Block position={[0, th + 0.72, 0]} size={[5.0, 0.28, 6.6]} color="#f0c43a" metalness={0.35} roughness={0.35} />
            {/* Rooftop emerald/gold spire */}
            <Block position={[0, th + 1.45, 0]} size={[0.7, 1.2, 0.7]} color={accent} emissive={accent} emissiveIntensity={0.55} />
            <SolidBox name={`exchange-tower-${idx}`} position={[tx + base[0], th * 0.5, tz + base[2]]} size={[6.0, th, 7.6]} />
          </group>
        );
      })}

      {/* Sleek Obsidian & Sea-Lantern Plaza Lamp Pillars (wide open central sightline z = -5..+2!) */}
      {[
        [-7.6, -10.5],
        [7.6, -10.5],
        [-7.6, 3.6],
        [7.6, 3.6],
        [-7.6, 11.5],
        [7.6, 11.5],
      ].map(([lx, lz], i) => (
        <group key={i} position={[lx!, 0, lz!]}>
          <Block position={[0, 0.25, 0]} size={[0.88, 0.5, 0.88]} color="#282f3d" />
          <Block position={[0, 2.2, 0]} size={[0.38, 3.6, 0.38]} color="#3b4354" />
          <Block position={[0, 4.25, 0]} size={[0.56, 0.56, 0.56]} color="#aef8ff" emissive="#6ae8ff" emissiveIntensity={night ? 1.5 : 0.75} />
          <Block position={[0, 4.65, 0]} size={[0.72, 0.22, 0.72]} color="#f0c43a" />
          {/* Manicured quartz planter beside outer tower */}
          <Block position={[lx! < 0 ? -1.45 : 1.45, 0.38, 0]} size={[1.4, 0.76, 2.2]} color="#e6e9f0" />
          <Block position={[lx! < 0 ? -1.45 : 1.45, 0.92, 0]} size={[1.1, 0.52, 1.85]} color="#2f9e44" />
        </group>
      ))}

      {/* South Emerald Fountain Monument closing any reverse south angle cleanly */}
      <group position={[0, 0, 17.5]}>
        <Block position={[0, 0.4, 0]} size={[5.8, 0.8, 5.8]} color="#e8ecf2" />
        <Block position={[0, 0.72, 0]} size={[4.8, 0.2, 4.8]} color="#35b8e8" emissive="#1c8cb8" emissiveIntensity={0.3} />
        <Block position={[0, 1.8, 0]} size={[1.2, 2.6, 1.2]} color="#2a3140" />
        <Block position={[0, 3.5, 0]} size={[1.1, 1.45, 1.1]} color="#25e874" emissive="#16b856" emissiveIntensity={0.65} />
      </group>

      <LightPool position={[0, 0.02, -3]} width={15} depth={18} color="#fff7d6" opacity={0.14} />
      <GodRay position={[0, 9.5, -6]} width={6.8} height={16} color="#fff3cc" opacity={0.07} />
      <Dust position={[0, 3.4, -2]} area={[18, 6, 20]} count={45} size={0.05} color="#a8ffcf" opacity={0.42} seed={31} speed={0.22} />
    </group>
  );
};

/**
 * Film 3 Remastered World — 4 100%-Original Architecturally Enclosed Explainer Sets (ZERO reused VillageStreet!):
 * 1. `city`:        Original Emerald Grand Exchange Financial Plaza + Sterling's Gold Promoter Booth
 * 2. `colosseum`:   Enclosed Stonebrick & Quartz Math Amphitheater with colonnade pillars, crimson/gold banners & braziers
 * 3. `observatory`: Starlit Marble & Obsidian Planet Observatory with brass celestial arches & glowing star lanterns
 * 4. `workshop`:    Twin Real-Craft Forge & Bakery Bay vs Dark Cobwebbed Empty Scheme Vault
 */
export const World: React.FC<{ night?: boolean }> = ({ night = false }) => (
  <>
    {/* ---- ZONE 1: Original Emerald Grand Exchange Plaza + Gold Promoter Booth ---- */}
    <Zone name="city">
      <EmeraldGrandExchange base={PLACE.city} night={night} />
      {/* Sterling's Golden Promoter Booth cleanly positioned north on the plaza */}
      <group position={on(PLACE.city, 0, 0, -5.8)}>
        <Vox kind="stoneBrick" position={[0, 0.18, 0]} size={[4.2, 0.36, 2.4]} />
        {/* Gold block counter + trim */}
        <Block position={[0, 0.8, 0.55]} size={[3.6, 0.9, 0.85]} color="#e6b83a" metalness={0.35} roughness={0.35} />
        <Block position={[0, 1.28, 0.55]} size={[3.8, 0.12, 0.98]} color="#ffd859" />
        {/* Four gilded columns & crimson-gold awning */}
        {[-1.65, 1.65].map((x) => (
          <React.Fragment key={x}>
            <Block position={[x, 1.9, 0.7]} size={[0.26, 3.1, 0.26]} color="#f0c438" metalness={0.35} roughness={0.35} />
            <Block position={[x, 1.9, -0.7]} size={[0.26, 3.1, 0.26]} color="#d4a428" />
          </React.Fragment>
        ))}
        <Block position={[0, 3.55, 0]} size={[4.3, 0.34, 2.3]} color="#c92e2e" />
        <Block position={[0, 3.8, 0]} size={[3.9, 0.24, 1.9]} color="#ffd24a" />
        <StoneBillboard position={[0, 4.55, 0.75]} text={"10 EMERALDS\nWIN 50 FAST!"} width={3.6} height={1.15} bgColor="#1b263b" textColor="#ffd84d" />
        <EmeraldStack position={[-1.1, 1.34, 0.55]} count={5} scale={0.85} />
        <EmeraldStack position={[1.1, 1.34, 0.55]} count={5} scale={0.85} />
      </group>
      <BannerFlag position={on(PLACE.city, -3.9, 0, -5.4)} color="#1ec85c" trim="#ffd84d" />
      <BannerFlag position={on(PLACE.city, 3.9, 0, -5.4)} color="#1ec85c" trim="#ffd84d" />
      <Clouds y={48} center={PLACE.city} />
    </Zone>

    {/* ---- ZONE 2: Enclosed Stonebrick & Quartz Math Colosseum ---- */}
    <Zone name="colosseum">
      {/* Sub-ground grass + flush quartz/stonebrick arena floor (top at y = 0.0) */}
      <Vox kind="grass" tint="#4e803a" position={on(PLACE.colosseum, 0, -0.34, 0)} size={[72, 0.56, 72]} />
      <Vox kind="stoneBrick" position={on(PLACE.colosseum, 0, -0.05, 0)} size={[22, 0.1, 22]} />
      <Block position={on(PLACE.colosseum, 0, -0.01, 0)} size={[11.6, 0.02, 11.6]} color="#dce2ea" />
      {/* Enclosing stepped amphitheater ring walls (north, east, west) closing off horizon completely! */}
      <Vox kind="stoneBrick" position={on(PLACE.colosseum, 0, 2.4, -11.2)} size={[24, 4.8, 1.4]} />
      <Vox kind="stoneBrick" position={on(PLACE.colosseum, -11.2, 2.4, 0)} size={[1.4, 4.8, 23]} />
      <Vox kind="stoneBrick" position={on(PLACE.colosseum, 11.2, 2.4, 0)} size={[1.4, 4.8, 23]} />
      {/* Elevated stepped quartz seats along back & sides */}
      <Block position={on(PLACE.colosseum, 0, 0.6, -9.5)} size={[21, 1.2, 2.2]} color="#cfd6df" />
      <Block position={on(PLACE.colosseum, 0, 1.5, -10.2)} size={[21.5, 1.2, 1.6]} color="#dfe5ed" />
      <Block position={on(PLACE.colosseum, -9.5, 0.6, 0)} size={[2.2, 1.2, 18]} color="#cfd6df" />
      <Block position={on(PLACE.colosseum, 9.5, 0.6, 0)} size={[2.2, 1.2, 18]} color="#cfd6df" />
      {/* Colonnade quartz pillars & crimson/gold banners */}
      {[-8.2, -4.1, 0, 4.1, 8.2].map((px, i) => (
        <group key={i} position={on(PLACE.colosseum, px, 0, -9.6)}>
          <Block position={[0, 3.4, 0]} size={[0.85, 6.8, 0.85]} color="#ebeef4" />
          <Block position={[0, 6.9, 0]} size={[1.25, 0.45, 1.25]} color="#f5c63a" />
          {i % 2 === 1 ? <BannerFlag position={[0, 0, 0.7]} color="#c42b2b" trim="#ffd84d" /> : null}
        </group>
      ))}
      {[-5.5, 0, 5.5].map((pz, i) => (
        <React.Fragment key={i}>
          <Block position={on(PLACE.colosseum, -9.6, 3.2, pz)} size={[0.85, 6.4, 0.85]} color="#ebeef4" />
          <Block position={on(PLACE.colosseum, 9.6, 3.2, pz)} size={[0.85, 6.4, 0.85]} color="#ebeef4" />
        </React.Fragment>
      ))}
      {/* Glowing fire braziers lighting the arena */}
      {[-6.5, 6.5].map((bx) => (
        <group key={bx} position={on(PLACE.colosseum, bx, 0, -6.5)}>
          <Vox kind="stoneBrick" position={[0, 0.6, 0]} size={[1.1, 1.2, 1.1]} />
          <Block position={[0, 1.35, 0]} size={[0.65, 0.35, 0.65]} color="#ff8a24" emissive="#ff6e14" emissiveIntensity={1.2} />
          <Glow position={[0, 1.6, 0]} size={1.0} color="#ffaa44" opacity={0.14} />
        </group>
      ))}
      <LightPool position={on(PLACE.colosseum, 0, 0.02, 0)} width={14} depth={14} color="#fff2c8" opacity={0.14} />
      <GodRay position={on(PLACE.colosseum, 0, 8, -4)} width={6.8} height={14} color="#ffefc8" opacity={0.07} />
      <Dust position={on(PLACE.colosseum, 0, 3.2, 0)} area={[16, 6, 16]} count={48} size={0.05} color="#ffe79e" opacity={0.45} seed={19} speed={0.2} />
      <Clouds y={48} center={PLACE.colosseum} />
    </Zone>

    {/* ---- ZONE 3: Starlit Marble & Obsidian Planet Observatory ---- */}
    <Zone name="observatory">
      {/* Dark starlit obsidian floor + crisp white quartz celestial ring */}
      <Block position={on(PLACE.observatory, 0, -0.25, 0)} size={[42, 0.5, 42]} color="#101524" />
      <Block position={on(PLACE.observatory, 0, -0.02, 0)} size={[13.5, 0.04, 13.5]} color="#1d2842" />
      {/* Enclosing obsidian & gold astronomical wall columns */}
      <Block position={on(PLACE.observatory, 0, 3.4, -10.5)} size={[24, 6.8, 0.8]} color="#141b2e" />
      <Block position={on(PLACE.observatory, -10.5, 3.4, 0)} size={[0.8, 6.8, 22]} color="#141b2e" />
      <Block position={on(PLACE.observatory, 10.5, 3.4, 0)} size={[0.8, 6.8, 22]} color="#141b2e" />
      {[-6.5, -2.6, 2.6, 6.5].map((px, i) => (
        <group key={i} position={on(PLACE.observatory, px, 0, -9.2)}>
          <Block position={[0, 3.4, 0]} size={[0.75, 6.8, 0.75]} color="#dce4f0" />
          <Block position={[0, 6.5, 0]} size={[1.1, 0.35, 1.1]} color="#f0c438" />
          <Block position={[0, 3.8, 0.42]} size={[0.24, 0.32, 0.14]} color="#78d4ff" emissive="#4ebcff" emissiveIntensity={1.2} />
        </group>
      ))}
      {/* Glowing starlight constellations along the observatory dome wall */}
      {[
        [-8, 5.2], [-5, 4.4], [-1.5, 5.8], [1.8, 4.9], [4.6, 5.5], [7.8, 4.6],
        [-6.5, 2.6], [-3.2, 3.2], [3.5, 2.8], [6.8, 3.4], [0, 4.2],
      ].map(([sx, sy], i) => (
        <Block key={i} position={on(PLACE.observatory, sx!, sy!, -9.95)} size={[0.16, 0.16, 0.08]} color="#fff5c8" emissive="#ffe999" emissiveIntensity={1.4} castShadow={false} />
      ))}
      <Dust position={on(PLACE.observatory, 0, 3.2, -1)} area={[16, 6, 16]} count={72} size={0.055} color="#8ed8ff" opacity={0.62} seed={88} speed={0.22} />
    </Zone>

    {/* ---- ZONE 4: Twin Real-Craft Workshop vs Cobwebbed Empty Vault ---- */}
    <Zone name="workshop">
      <Vox kind="planks" tint="#7a5634" position={on(PLACE.workshop, -4.5, -0.18, 0)} size={[9, 0.36, 14]} />
      <Vox kind="cobble" tint="#42464f" position={on(PLACE.workshop, 4.5, -0.18, 0)} size={[9, 0.36, 14]} />
      {/* Enclosing back & side walls split cleanly into warm timber vs dark stone vault */}
      <Vox kind="darkPlanks" tint="#593a1e" position={on(PLACE.workshop, -4.5, 2.4, -5.8)} size={[9, 4.8, 0.5]} />
      <Vox kind="stoneBrick" tint="#383c45" position={on(PLACE.workshop, 4.5, 2.4, -5.8)} size={[9, 4.8, 0.5]} />
      <Vox kind="darkPlanks" tint="#52351b" position={on(PLACE.workshop, -8.8, 2.4, 0)} size={[0.5, 4.8, 13]} />
      <Vox kind="stoneBrick" tint="#343840" position={on(PLACE.workshop, 8.8, 2.4, 0)} size={[0.5, 4.8, 13]} />
      {/* Left Bay: Warm glowing bakery & smithing craft workbench */}
      <Vox kind="planks" tint="#9e6d3b" position={on(PLACE.workshop, -4.2, 0.48, -3.4)} size={[2.8, 0.96, 1.1]} />
      <BreadLoafProp position={on(PLACE.workshop, -4.8, 0.96, -3.4)} scale={1.15} />
      <BreadLoafProp position={on(PLACE.workshop, -4.1, 0.96, -3.35)} scale={1.15} />
      <IronSwordProp position={on(PLACE.workshop, -3.3, 0.96, -3.4)} rotation={[0, 0.3, -0.3]} scale={1.1} />
      <Sign position={on(PLACE.workshop, -4.2, 2.35, -5.45)} title="REAL ITEMS" />
      <Torch position={on(PLACE.workshop, -6.4, 2.2, -5.4)} />
      {/* Right Bay: Dusty cobwebbed empty vault shelves */}
      <Vox kind="stoneBrick" position={on(PLACE.workshop, 4.2, 0.48, -3.4)} size={[2.8, 0.96, 1.1]} />
      <Block position={on(PLACE.workshop, 3.6, 1.35, -3.35)} size={[0.75, 0.75, 0.04]} color="#dce2ea" opacity={0.42} castShadow={false} />
      <Block position={on(PLACE.workshop, 4.8, 1.25, -3.35)} size={[0.65, 0.65, 0.04]} color="#dce2ea" opacity={0.38} castShadow={false} />
      <Sign position={on(PLACE.workshop, 4.2, 2.35, -5.45)} title="ZERO PRODUCT" />
      <Torch position={on(PLACE.workshop, 6.4, 2.2, -5.4)} />
    </Zone>
  </>
);
