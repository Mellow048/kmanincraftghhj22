import React from "react";
import { BannerFlag, VillageStreet } from "../../../Topics/Explainer";
import { Block, Clouds, Dust, Glow, GodRay, LightPool, Sign, Torch, Vox, Zone } from "../../engine";
import { BreadLoafProp, EmeraldStack, IronSwordProp, PLACE, on } from "./kit";

/**
 * Film 3 Remastered World — 4 Architecturally Enclosed Explainer Sets (ZERO empty grass void!):
 * 1. `city`:        Full `<VillageStreet />` Emerald Spawn Boulevard + Sterling's Gold Promoter Booth
 * 2. `colosseum`:   Enclosed Stonebrick & Quartz Math Amphitheater with colonnade pillars, crimson/gold banners & braziers
 * 3. `observatory`: Starlit Marble & Obsidian Planet Observatory with brass celestial arches & glowing star lanterns
 * 4. `workshop`:    Twin Real-Craft Forge & Bakery Bay vs Dark Cobwebbed Empty Scheme Vault
 */
export const World: React.FC<{ night?: boolean }> = ({ night = false }) => (
  <>
    {/* ---- ZONE 1: Emerald City Spawn Boulevard (`VillageStreet` + Gold Booth) ---- */}
    <Zone name="city">
      <VillageStreet position={PLACE.city} night={night} />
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
        <Sign position={[0, 2.9, 1.16]} title="10 → 50 EMERALDS" />
        <EmeraldStack position={[-1.1, 1.34, 0.55]} count={5} scale={0.85} />
        <EmeraldStack position={[1.1, 1.34, 0.55]} count={5} scale={0.85} />
      </group>
      <BannerFlag position={on(PLACE.city, -3.4, 0, -2.5)} color="#1ec85c" trim="#ffd84d" />
      <BannerFlag position={on(PLACE.city, 3.4, 0, -2.5)} color="#1ec85c" trim="#ffd84d" />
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
