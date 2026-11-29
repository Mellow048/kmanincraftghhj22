import type React from "react";
import { Block, Dust, Glow, GodRay, LightPool, Torch, Tree, Vox, Zone } from "../../engine";
import {
  BannerFlag,
  Chest,
  CoinPile,
  CouncilTable,
  Crate,
  DetailedBookshelf,
  PLACE,
  Plinth,
  Signpost,
  StoneBillboard,
  CastleGateWall,
  on,
} from "./kit";

/**
 * WORLD FOR "COMPOUND INTEREST, EXPLAINED USING MINECRAFT"
 * Four grounded multi-part <Zone> sets — rich composite Minecraft props, zero bare boxes.
 *   market — sunlit square (hook + loop), field — sugarcane rows (the doubling),
 *   plaza  — day-ten chart wall, bank — the real-world rule.
 */
export const World: React.FC = () => (
  <>
    {/* ---- ZONE 1: Sunlit Market Square ---- */}
    <Zone name="market">
      <Vox kind="grass" side="dirt" position={on(PLACE.market, 0, -0.25, 0)} size={[32, 0.5, 32]} />
      <Vox kind="cobble" position={on(PLACE.market, 0, -0.22, 0.5)} size={[13, 0.5, 11]} />
      <Vox kind="planks" position={on(PLACE.market, 0, 2.0, -4.6)} size={[9.2, 4.0, 0.8]} />
      <Vox kind="darkPlanks" position={on(PLACE.market, 0, 4.35, -4.35)} size={[10.0, 0.7, 1.5]} />
      <Vox kind="stoneBrick" position={on(PLACE.market, -2.5, 1.1, -4.0)} size={[1.6, 2.2, 1.1]} />
      <Block position={on(PLACE.market, -2.5, 0.7, -3.44)} size={[0.8, 0.6, 0.04]} color="#ffb02e" emissive="#ff8a00" emissiveIntensity={1.1} />
      {/* crystal ball prop on the stall post = shop glow */}
      <Signpost text="MARKET" position={on(PLACE.market, -3.9, 0, -3.0)} rotationY={0.38} />
      {/* Felint's savings chest on a plinth, DAY 1 board above it */}
      <Plinth position={on(PLACE.market, 0, 0, -0.55)} height={0.95} width={1.0} />
      <Chest position={on(PLACE.market, 0, 0.95, -0.55)} open={0.85} gold={1} kind="gold" />
      <StoneBillboard text="DAY 1" position={on(PLACE.market, 0, 3.15, -4.15)} width={2.6} height={1.0} />
      <Crate position={on(PLACE.market, -2.8, 0, -2.5)} size={0.75} />
      <Crate position={on(PLACE.market, 3.6, 0, -2.9)} size={0.75} />
      <CoinPile position={on(PLACE.market, 1.9, 0.15, -1.2)} count={6} kind="emerald" spread={0.5} />
      <Tree position={on(PLACE.market, -7.8, 0, -2.0)} height={4.2} />
      <Tree position={on(PLACE.market, 7.6, 0, -1.6)} height={3.9} leaf="#4a8c33" />
      <Tree position={on(PLACE.market, -6.5, 0, 5.2)} height={3.6} leaf="#3f7f2d" />

      <GodRay position={on(PLACE.market, -1.2, 5.8, -1.0)} rotation={[0, 0, 0.35]} width={4.8} height={12} color="#fff3cf" opacity={0.07} />
      <LightPool position={on(PLACE.market, 0, 0.04, 0)} width={9.5} depth={8.5} color="#fff4d6" opacity={0.2} />
      <Glow position={on(PLACE.market, 0, 1.8, -0.55)} size={2.0} color="#ffe28a" opacity={0.22} />
      <Dust position={on(PLACE.market, 0, 2.2, 0)} area={[10, 4, 10]} count={32} size={0.035} color="#fff7da" opacity={0.5} seed={10} speed={0.2} />
    </Zone>

    {/* ---- ZONE 2: Felint's Sugarcane Field ---- */}
    <Zone name="field">
      <Vox kind="grass" side="dirt" position={on(PLACE.field, 0, -0.25, 0)} size={[30, 0.5, 30]} />
      {/* tilled soil rows */}
      <Vox kind="dirt" position={on(PLACE.field, -3.4, 0.06, 0.4)} size={[2.0, 0.35, 14]} tint="#4a2f1c" />
      <Vox kind="dirt" position={on(PLACE.field, 0, 0.06, 0.4)} size={[2.0, 0.35, 14]} tint="#4a2f1c" />
      <Vox kind="dirt" position={on(PLACE.field, 3.4, 0.06, 0.4)} size={[2.0, 0.35, 14]} tint="#4a2f1c" />
      {/* sugarcane columns (three growth stages) */}
      {[-3.4, 0, 3.4].flatMap((x, row) =>
        [-4.6, -2.3, 0, 2.3, 4.6].map((z, i) => (
          <group key={`${row}-${i}`}>
            <Block position={[x, 0.62 + i * 0.02, z]} size={[0.34, 0.9, 0.34]} color="#1f8a30" roughness={0.75} />
            <Block position={[x, 1.16 + i * 0.02, z]} size={[0.26, 0.32, 0.26]} color="#39b54a" roughness={0.7} />
          </group>
        ))
      )}
      {/* day sign on two posts */}
      <Vox kind="planks" position={on(PLACE.field, -1.6, 1.05, -3.4)} size={[0.22, 2.1, 0.22]} />
      <Vox kind="planks" position={on(PLACE.field, 1.6, 1.05, -3.4)} size={[0.22, 2.1, 0.22]} />
      <StoneBillboard text="DAY 7" position={on(PLACE.field, 0, 2.35, -3.4)} width={2.5} height={1.0} />
      <Torch position={on(PLACE.field, -5.6, 1.6, -2.6)} light={1.2} />
      <Torch position={on(PLACE.field, 5.6, 1.6, -2.6)} light={1.2} />
      <Tree position={on(PLACE.field, -9.5, 0, -1.0)} height={4.4} />
      <Tree position={on(PLACE.field, 9.5, 0, 0.5)} height={4.0} leaf="#4a8c33" />

      <GodRay position={on(PLACE.field, 0, 5.6, -0.5)} rotation={[0, 0, -0.3]} width={5.2} height={12} color="#fff6cf" opacity={0.08} />
      <LightPool position={on(PLACE.field, 0, 0.05, 0.4)} width={10} depth={9} color="#fff3d2" opacity={0.2} />
      <Dust position={on(PLACE.field, 0, 1.4, 0)} area={[9, 3, 9]} count={26} size={0.03} color="#fffbdd" opacity={0.45} seed={21} speed={0.25} />
    </Zone>

    {/* ---- ZONE 3: Chart Plaza (DAY 10) ---- */}
    <Zone name="plaza">
      <Vox kind="cobble" position={on(PLACE.plaza, 0, -0.25, 0)} size={[28, 0.5, 28]} />
      <CastleGateWall position={on(PLACE.plaza, 0, 0, -6.0)} width={16} height={6.0} gate={false} />
      <Vox kind="stoneBrick" position={on(PLACE.plaza, -7.2, 2.5, 0)} size={[1.2, 5.0, 14]} />
      <Vox kind="stoneBrick" position={on(PLACE.plaza, 7.2, 2.5, 0)} size={[1.2, 5.0, 14]} />
      <StoneBillboard text="DAY 10" position={on(PLACE.plaza, 0, 4.35, -5.6)} width={3.1} height={1.15} />
      <LightPool position={on(PLACE.plaza, 0, 0.04, 0)} width={9} depth={8} color="#fff3d8" opacity={0.2} />
      <Dust position={on(PLACE.plaza, 0, 2.0, 0)} area={[9, 4, 9]} count={26} size={0.035} color="#fff7da" opacity={0.48} seed={13} speed={0.18} />
    </Zone>

    {/* ---- ZONE 4: The Bank ---- */}
    <Zone name="bank">
      <Vox kind="stoneBrick" position={on(PLACE.bank, 0, -0.25, 0)} size={[20, 0.5, 20]} />
      <Vox kind="stoneBrick" position={on(PLACE.bank, 0, 3.4, -6.0)} size={[17, 6.8, 0.8]} />
      <Vox kind="stoneBrick" position={on(PLACE.bank, -7.6, 3.4, 0)} size={[0.8, 6.8, 14]} />
      <Vox kind="stoneBrick" position={on(PLACE.bank, 7.6, 3.4, 0)} size={[0.8, 6.8, 14]} />
      <StoneBillboard text="BANK" position={on(PLACE.bank, 0, 5.0, -5.5)} width={3.4} height={1.3} />

      <CouncilTable position={on(PLACE.bank, 0, 0, -1.2)} rotationY={0} messy={false} />
      <DetailedBookshelf position={on(PLACE.bank, -6.4, 0, -3.4)} rotationY={Math.PI / 2} seed={7} />
      <DetailedBookshelf position={on(PLACE.bank, 6.4, 0, -3.4)} rotationY={-Math.PI / 2} seed={8} />
      <BannerFlag position={on(PLACE.bank, -3.2, 3.6, -5.4)} emblem="gem" color="#173f5e" trim="#ffd84d" />
      <BannerFlag position={on(PLACE.bank, 3.2, 3.6, -5.4)} emblem="gem" color="#173f5e" trim="#ffd84d" />
      <CoinPile position={on(PLACE.bank, -1.8, 0.75, -1.2)} count={8} kind="emerald" spread={0.55} />
      <Torch position={on(PLACE.bank, -1.9, 2.4, -5.5)} />
      <Torch position={on(PLACE.bank, 1.9, 2.4, -5.5)} />
      <Torch position={on(PLACE.bank, 6.9, 2.4, 0.5)} />

      <LightPool position={on(PLACE.bank, 0, 0.04, 0)} width={8.5} depth={8.5} color="#fff2d0" opacity={0.22} />
      <Dust position={on(PLACE.bank, 0, 2.0, -1.0)} area={[8, 4, 8]} count={26} size={0.035} color="#fff6d4" opacity={0.46} seed={31} speed={0.18} />
    </Zone>
  </>
);
