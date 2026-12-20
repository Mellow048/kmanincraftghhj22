// Wave B (mc-cobblegen) request: chests. A set's `chest` blocks compile with no elements (the game draws chests as a
// block entity), so this layer draws every chest cell of the set (facing north, toward the -z cameras) plus any
// direction `chests` entries (another facing, or a chest the set does not have, popping in). Geometry: geometry.ts
// chestElements (the entity atlas `entity/chest/normal`, staged with the shared fx textures).
import React, { useMemo } from "react";
import * as THREE from "three";
import { useMcFrame } from "./mcTime";
import { blockObject } from "./Actors";
import { popScale } from "./Build";
import { CHEST_ROT, CHEST_TEX, chestBottomElements, chestLidElements } from "./geometry";
import type { FxTex } from "./fxTextures";
import type { LoadedWorld } from "./VoxelWorld";
import type { CBlock, ChestSpec } from "./types";

const K = (x: number, y: number, z: number) => `${x},${y},${z}`;
const protoParts: { base?: THREE.Group; lid?: THREE.Group } = {};
export const chestParts = (fx: FxTex) => {
  if (!protoParts.base) {
    const mk = (key: string, elements: ReturnType<typeof chestBottomElements>) => {
      const b: CBlock = { key, id: "chest", shape: "model", layer: "cutout", tint: null, rotX: 0, rotY: 0, light: 0, positions: [], elements };
      return blockObject(b, fx.tex);
    };
    protoParts.base = mk("wb:chest:base", chestBottomElements());
    protoParts.lid = mk("wb:chest:lid", chestLidElements());
  }
  return { base: protoParts.base.clone(), lid: protoParts.lid!.clone() };
};

const evalOpen = (open: ChestSpec["open"], frame: number): number => {
  if (open === undefined) return 0;
  if (typeof open === "number") return Math.max(0, Math.min(1, open));
  if (!open.length) return 0;
  if (frame <= open[0][0]) return open[0][1];
  for (let i = 1; i < open.length; i++) {
    const [f0, v0] = open[i - 1], [f1, v1] = open[i];
    if (frame <= f1) {
      const t = Math.max(0, Math.min(1, (frame - f0) / Math.max(1, f1 - f0)));
      const sm = t * t * (3 - 2 * t);
      return v0 + (v1 - v0) * sm;
    }
  }
  return open[open.length - 1][1];
};

/** the chests to draw: the set's chest cells, then the spec entries (an entry on a set cell replaces it) */
export const chestList = (lw: LoadedWorld, specs: ChestSpec[] | undefined): ChestSpec[] => {
  const out = new Map<string, ChestSpec>();
  for (const b of lw.world.blocks) {
    if (b.id !== "chest") continue;
    for (let i = 0; i < b.positions.length; i += 3) { const at: [number, number, number] = [b.positions[i], b.positions[i + 1], b.positions[i + 2]]; out.set(K(...at), { at }); }
  }
  for (const s of specs ?? []) out.set(K(...s.at), s);
  return [...out.values()];
};

const evalVec3 = (keys: [number, [number, number, number]][] | undefined, frame: number, fallback: [number, number, number]): [number, number, number] => {
  if (!keys?.length) return fallback;
  if (frame <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [f0, v0] = keys[i - 1], [f1, v1] = keys[i];
    if (frame <= f1) {
      const t = Math.max(0, Math.min(1, (frame - f0) / Math.max(1, f1 - f0)));
      const sm = t * t * (3 - 2 * t);
      return [v0[0] + (v1[0] - v0[0]) * sm, v0[1] + (v1[1] - v0[1]) * sm, v0[2] + (v1[2] - v0[2]) * sm];
    }
  }
  return keys[keys.length - 1][1];
};

export const Chests: React.FC<{ lw: LoadedWorld; specs?: ChestSpec[]; fx: FxTex }> = ({ lw, specs, fx }) => {
  const frame = useMcFrame();
  const list = useMemo(() => chestList(lw, specs), [lw, specs]);
  const parts = useMemo(() => (fx.tex[CHEST_TEX] ? list.map(() => chestParts(fx)) : []), [list, fx]);
  if (!parts.length) return null;
  return (
    <>
      {list.map((c, i) => {
        const sc0 = c.pop === undefined ? 1 : popScale(frame - c.pop);
        const sc = sc0 * (c.scale ?? 1);
        if (sc <= 0) return null;
        const openAmt = evalOpen(c.open, frame);
        const basePos: [number, number, number] = [c.at[0] + 0.5, c.at[1], c.at[2] + 0.5];
        const pos = evalVec3(c.pos, frame, basePos);
        const rDeg = evalVec3(c.rot, frame, [0, 0, 0]);
        const yaw = -(CHEST_ROT[c.facing ?? "north"] * Math.PI) / 180 + (rDeg[1] * Math.PI) / 180;
        const p = parts[i];
        return (
          <group key={i} position={pos} rotation={[(rDeg[0] * Math.PI) / 180, yaw, (rDeg[2] * Math.PI) / 180]} scale={sc}>
            <primitive object={p.base} />
            <group position={[0, 9 / 16, -7 / 16]} rotation={[-openAmt * Math.PI * 0.44, 0, 0]}>
              <group position={[0, -9 / 16, 7 / 16]}>
                <primitive object={p.lid} />
              </group>
            </group>
          </group>
        );
      })}
    </>
  );
};
