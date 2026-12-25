// Universal bone-locked head/body/hand accessories for every Minecraft mob rig.
// Model space in models.ts is in pixels, Y DOWN, mob faces -Z (1 block = 16 px).
// Anchors are derived directly from each rig's primary cube bounds so accessories
// sit flush outside outer/hat layers (never clipped inside skulls or hovering away).
import * as THREE from "three";
import type { Cube, MobModel, Part } from "./models";
import type { WearItem, WearKind, WearSlot } from "../types";

export type { WearItem, WearKind, WearSlot };

export const WEAR_DEFAULT_SLOT: Record<WearKind, WearSlot> = {
  glasses: "eyes",
  sunglasses: "eyes",
  crown: "hat",
  sun_hat: "hat",
  cap: "hat",
  beanie: "hat",
  top_hat: "hat",
  headphones: "hat",
  beard: "chin",
  mustache: "chin",
  necklace: "neck",
  bow: "neck",
  scarf: "neck",
};

export type PartBox = {
  minX: number;
  maxX: number;
  minY: number;
  maxY: number;
  minZ: number;
  maxZ: number;
  cx: number;
  cy: number;
  cz: number;
  w: number;
  h: number;
  d: number;
  outerG: number;
};

export type SlotAnchor = {
  bone: string;
  pos: [number, number, number];
  /** Reference skull/torso dimensions in model pixels (for proportional scaling across chicken/wolf/player/golem). */
  w: number;
  h: number;
  d: number;
  outerG: number;
  eyeDy: number;
};

const findPart = (parts: Part[], name: string): Part | null => {
  for (const p of parts) {
    if (p.name === name) return p;
    if (p.kids) {
      const hit = findPart(p.kids, name);
      if (hit) return hit;
    }
  }
  return null;
};

const primaryCubeBounds = (part: Part | null): PartBox | null => {
  if (!part || !part.cubes?.length) return null;
  const baseCubes = part.cubes.filter((c) => (c.layer ?? 0) === 0 && !(c.g && c.g > 0.05));
  const pool: Cube[] = baseCubes.length ? baseCubes : part.cubes;
  let best = pool[0];
  let bestVol = -1;
  for (const cu of pool) {
    const vol = Math.max(0.1, cu.s[0]) * Math.max(0.1, cu.s[1]) * Math.max(0.1, cu.s[2]);
    if (vol > bestVol) {
      bestVol = vol;
      best = cu;
    }
  }
  const outerG = part.cubes.reduce((m, c) => ((c.layer ?? 0) === 0 && (c.g ?? 0) > m && (c.g ?? 0) <= 1.2 ? c.g! : m), 0);
  const minX = best.o[0];
  const minY = best.o[1];
  const minZ = best.o[2];
  const maxX = minX + best.s[0];
  const maxY = minY + best.s[1];
  const maxZ = minZ + best.s[2];
  return {
    minX,
    maxX,
    minY,
    maxY,
    minZ,
    maxZ,
    cx: (minX + maxX) * 0.5,
    cy: (minY + maxY) * 0.5,
    cz: (minZ + maxZ) * 0.5,
    w: best.s[0],
    h: best.s[1],
    d: best.s[2],
    outerG,
  };
};

/** Compute the exact bone + pixel-space surface anchor for any slot on any mob rig. */
export const slotAnchor = (model: MobModel, slot: WearSlot): SlotAnchor | null => {
  const headPart = findPart(model.parts, model.head);
  const hb = primaryCubeBounds(headPart);
  const isGolem = model.defaultTexture.startsWith("entity/iron_golem");
  const isTallVillager = model.rig === "villager" || model.rig === "illager" || model.defaultTexture.startsWith("entity/zombie_villager");

  const eyeY = hb
    ? isGolem
      ? hb.maxY - hb.h * 0.38
      : isTallVillager
        ? hb.maxY - hb.h * 0.43
        : model.rig === "humanoid"
          ? hb.maxY - hb.h * 0.58
          : hb.minY + hb.h * 0.44
    : -4.5;

  if (slot === "neck" || slot === "back") {
    const bodyPart = findPart(model.parts, "body") ?? headPart;
    const bb = primaryCubeBounds(bodyPart) ?? hb;
    if (!bodyPart || !bb) return null;
    const g = bb.outerG;
    const pos: [number, number, number] =
      slot === "neck"
        ? [bb.cx, bb.minY + Math.min(1.4, bb.h * 0.12), bb.minZ - g - 0.14]
        : [bb.cx, bb.minY + bb.h * 0.35, bb.maxZ + g + 0.22];
    return { bone: bodyPart.name, pos, w: bb.w, h: bb.h, d: bb.d, outerG: g, eyeDy: 0 };
  }

  if (slot === "hand_r" || slot === "hand_l") {
    const armName = slot === "hand_r" ? "right_arm" : "left_arm";
    const arm = findPart(model.parts, armName);
    if (!arm) return null;
    if (isGolem) {
      return { bone: armName, pos: [0, 26.5, -3.6], w: 6, h: 6, d: 6, outerG: 0, eyeDy: 0 };
    }
    return { bone: armName, pos: [slot === "hand_r" ? -1 : 1, 10, -1.2], w: 4, h: 4, d: 4, outerG: 0, eyeDy: 0 };
  }

  if (!headPart || !hb) return null;
  const g = hb.outerG;
  const zFront = hb.minZ - g - 0.08;
  switch (slot) {
    case "hat":
      return {
        bone: headPart.name,
        pos: [hb.cx, hb.minY - g * 0.35, hb.cz],
        w: hb.w,
        h: hb.h,
        d: hb.d,
        outerG: g,
        eyeDy: eyeY - (hb.minY - g * 0.35),
      };
    case "eyes":
      return { bone: headPart.name, pos: [hb.cx, eyeY, zFront], w: hb.w, h: hb.h, d: hb.d, outerG: g, eyeDy: 0 };
    case "chin":
      return { bone: headPart.name, pos: [hb.cx, hb.maxY - 0.2, zFront], w: hb.w, h: hb.h, d: hb.d, outerG: g, eyeDy: eyeY - (hb.maxY - 0.2) };
    case "ear_r":
      return { bone: headPart.name, pos: [hb.minX - g - 0.14, eyeY, hb.cz], w: hb.w, h: hb.h, d: hb.d, outerG: g, eyeDy: 0 };
    case "ear_l":
      return { bone: headPart.name, pos: [hb.maxX + g + 0.14, eyeY, hb.cz], w: hb.w, h: hb.h, d: hb.d, outerG: g, eyeDy: 0 };
  }
};

const addBox = (
  g: THREE.Group,
  w: number,
  h: number,
  d: number,
  x: number,
  y: number,
  z: number,
  mat: THREE.Material,
  renderOrder = 0,
  shadow = true,
) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  m.castShadow = shadow;
  m.receiveShadow = shadow;
  if (renderOrder) m.renderOrder = renderOrder;
  g.add(m);
  return m;
};

/** Build a single accessory group placed in anchor-local pixel space (Y down, -Z front). */
export const buildWearMesh = (
  spec: WearItem,
  anchor: SlotAnchor,
  itemTex?: THREE.Texture | null,
): THREE.Group | null => {
  const kind = spec.kind;
  const g = new THREE.Group();
  g.name = `wear:${kind ?? spec.item ?? "custom"}`;
  const wf = anchor.w / 8;
  const df = anchor.d / 8;
  const pad = anchor.outerG * 0.85;
  const hw = anchor.w * 0.5 + pad;
  const hd = anchor.d * 0.5 + pad;

  if (kind === "glasses" || kind === "sunglasses") {
    const dark = kind === "sunglasses";
    const frameMat = new THREE.MeshLambertMaterial({ color: spec.color ?? (dark ? "#111318" : "#1a1f28") });
    const lensMat = new THREE.MeshBasicMaterial({
      color: dark ? "#10141e" : "#cdeaff",
      transparent: true,
      opacity: dark ? 0.9 : 0.18,
      depthWrite: false,
      side: THREE.DoubleSide,
    });
    const ew = 2.35 * wf;
    const eh = (dark ? 1.45 : 1.25) * wf;
    const t = Math.max(0.18, 0.22 * wf);
    const ex = 2.0 * wf;
    for (const sx of [-ex, ex]) {
      addBox(g, ew + t, t, t, sx, -eh * 0.5, 0, frameMat, 15, false);
      addBox(g, ew + t, t, t, sx, eh * 0.5, 0, frameMat, 15, false);
      addBox(g, t, eh + t, t, sx - ew * 0.5, 0, 0, frameMat, 15, false);
      addBox(g, t, eh + t, t, sx + ew * 0.5, 0, 0, frameMat, 15, false);
      const lens = new THREE.Mesh(new THREE.PlaneGeometry(ew, eh), lensMat);
      lens.position.set(sx, 0, 0.02);
      lens.renderOrder = 15;
      g.add(lens);
      if (dark) {
        const glint = new THREE.Mesh(
          new THREE.PlaneGeometry(ew * 0.26, eh * 0.72),
          new THREE.MeshBasicMaterial({ color: "#b6e3ff", transparent: true, opacity: 0.42, depthWrite: false, side: THREE.DoubleSide }),
        );
        glint.position.set(sx - ew * 0.22, -eh * 0.04, -0.02);
        glint.rotation.z = 0.25;
        glint.renderOrder = 16;
        g.add(glint);
      }
    }
    addBox(g, Math.max(0.6, ex * 2 - ew), t, t, 0, -0.15 * wf, 0, frameMat, 15, false);
    const armLen = Math.max(2.2, anchor.d * 0.55);
    addBox(g, t, t, armLen, -(hw + 0.06), -0.12 * wf, armLen * 0.5, frameMat, 15, false);
    addBox(g, t, t, armLen, hw + 0.06, -0.12 * wf, armLen * 0.5, frameMat, 15, false);
  } else if (kind === "crown") {
    const gold = new THREE.MeshLambertMaterial({ color: spec.color ?? "#f5c83c" });
    const goldSh = new THREE.MeshLambertMaterial({ color: "#d49f1e" });
    const ruby = new THREE.MeshBasicMaterial({ color: "#e83434", toneMapped: false });
    const bw = (hw * 2) + 0.6;
    const bd = (hd * 2) + 0.6;
    addBox(g, bw, 1.2 * wf, 0.8 * df, 0, -0.4, -hd - 0.1, gold);
    addBox(g, bw, 1.2 * wf, 0.8 * df, 0, -0.4, hd + 0.1, gold);
    addBox(g, 0.8 * wf, 1.2 * wf, bd, -hw - 0.1, -0.4, 0, goldSh);
    addBox(g, 0.8 * wf, 1.2 * wf, bd, hw + 0.1, -0.4, 0, goldSh);
    const pts: [number, number, number][] = [
      [-0.78 * hw, -hd - 0.1, 1.7],
      [0, -hd - 0.1, 2.2],
      [0.78 * hw, -hd - 0.1, 1.7],
      [-0.78 * hw, hd + 0.1, 1.6],
      [0, hd + 0.1, 1.9],
      [0.78 * hw, hd + 0.1, 1.6],
    ];
    for (const [x, z, h] of pts) {
      addBox(g, 1.2 * wf, h * wf, 0.8 * df, x, -1.0 * wf - h * wf * 0.5, z, gold);
    }
    addBox(g, 1.5 * wf, 1.0 * wf, 0.45, 0, -0.6 * wf, -hd - 0.45, ruby, 0, false);
  } else if (kind === "beard") {
    const white = new THREE.MeshLambertMaterial({ color: spec.color ?? "#f3f5f8" });
    const shade = new THREE.MeshLambertMaterial({ color: "#cfd6e0" });
    addBox(g, 2.8 * wf, 1.0 * wf, 0.7, -2.1 * wf, anchor.eyeDy - 1.55 * wf, 0.04, white);
    addBox(g, 2.8 * wf, 1.0 * wf, 0.7, 2.1 * wf, anchor.eyeDy - 1.55 * wf, 0.04, white);
    addBox(g, 2.5 * wf, 1.4 * wf, 0.8, -2.45 * wf, -1.4 * wf, 0, shade);
    addBox(g, 2.5 * wf, 1.4 * wf, 0.8, 2.45 * wf, -1.4 * wf, 0, shade);
    addBox(g, 6.8 * wf, 2.2 * wf, 0.9, 0, 0.6 * wf, 0, white);
    addBox(g, 5.2 * wf, 2.4 * wf, 0.9, 0, 2.7 * wf, 0, shade);
    addBox(g, 3.4 * wf, 2.0 * wf, 0.9, 0, 4.6 * wf, 0, white);
  } else if (kind === "mustache") {
    const hair = new THREE.MeshLambertMaterial({ color: spec.color ?? "#4b3525" });
    addBox(g, 2.2 * wf, 1.05 * wf, 0.85, -1.35 * wf, -1.35 * wf, -0.1, hair);
    addBox(g, 2.2 * wf, 1.05 * wf, 0.85, 1.35 * wf, -1.35 * wf, -0.1, hair);
    addBox(g, 1.1 * wf, 0.75 * wf, 0.8, -2.85 * wf, -0.9 * wf, -0.1, hair);
    addBox(g, 1.1 * wf, 0.75 * wf, 0.8, 2.85 * wf, -0.9 * wf, -0.1, hair);
  } else if (kind === "sun_hat") {
    const straw = new THREE.MeshLambertMaterial({ color: spec.color ?? "#e8c468" });
    const strawShade = new THREE.MeshLambertMaterial({ color: "#c29438" });
    const ribbon = new THREE.MeshLambertMaterial({ color: "#b83228" });
    const bw = anchor.w * 1.95;
    const bd = anchor.d * 1.95;
    addBox(g, bw, 0.9 * wf, bd, 0, 0.1, 0, straw);
    addBox(g, bw + 0.4, 0.45 * wf, 0.7 * df, 0, 0.2, -bd * 0.49, strawShade);
    addBox(g, bw + 0.4, 0.45 * wf, 0.7 * df, 0, 0.2, bd * 0.49, strawShade);
    addBox(g, 0.7 * wf, 0.45 * wf, bd - 0.2, -bw * 0.49, 0.2, 0, strawShade);
    addBox(g, 0.7 * wf, 0.45 * wf, bd - 0.2, bw * 0.49, 0.2, 0, strawShade);
    addBox(g, (hw * 2) + 1.2, 0.95 * wf, (hd * 2) + 1.2, 0, -0.75 * wf, 0, ribbon);
    addBox(g, (hw * 2) + 0.8, 2.2 * wf, (hd * 2) + 0.8, 0, -2.1 * wf, 0, straw);
    addBox(g, anchor.w * 0.9, 0.8 * wf, anchor.d * 0.9, 0, -3.4 * wf, 0, strawShade);
  } else if (kind === "cap") {
    const main = new THREE.MeshLambertMaterial({ color: spec.color ?? "#2563eb" });
    const trim = new THREE.MeshLambertMaterial({ color: "#1e3a8a" });
    const cw = hw * 2 + 0.7;
    const cd = hd * 2 + 0.7;
    addBox(g, cw, 2.6 * wf, cd, 0, -1.0 * wf, 0, main);
    addBox(g, anchor.w * 0.96, 0.85 * wf, anchor.d * 0.96, 0, -2.65 * wf, 0, main);
    addBox(g, cw * 0.98, 0.65 * wf, 4.2 * df, 0, 0.05, -hd - 2.1 * df, trim);
  } else if (kind === "beanie") {
    const main = new THREE.MeshLambertMaterial({ color: spec.color ?? "#dc2626" });
    const cuff = new THREE.MeshLambertMaterial({ color: "#f8fafc" });
    const cw = hw * 2 + 0.8;
    const cd = hd * 2 + 0.8;
    addBox(g, cw + 0.4, 1.5 * wf, cd + 0.4, 0, -0.25 * wf, 0, cuff);
    addBox(g, cw, 2.8 * wf, cd, 0, -2.2 * wf, 0, main);
    addBox(g, cw * 0.78, 1.2 * wf, cd * 0.78, 0, -3.9 * wf, 0, main);
    addBox(g, 2.1 * wf, 2.1 * wf, 2.1 * wf, 0, -5.2 * wf, 0, cuff);
  } else if (kind === "top_hat") {
    const black = new THREE.MeshLambertMaterial({ color: spec.color ?? "#18181b" });
    const band = new THREE.MeshLambertMaterial({ color: "#dc2626" });
    const cw = hw * 2 + 0.6;
    const cd = hd * 2 + 0.6;
    addBox(g, anchor.w * 1.65, 0.7 * wf, anchor.d * 1.65, 0, 0.05, 0, black);
    addBox(g, cw + 0.2, 1.1 * wf, cd + 0.2, 0, -0.8 * wf, 0, band);
    addBox(g, cw, 5.8 * wf, cd, 0, -4.1 * wf, 0, black);
  } else if (kind === "headphones") {
    const shell = new THREE.MeshLambertMaterial({ color: spec.color ?? "#1f2937" });
    const accent = new THREE.MeshLambertMaterial({ color: "#38bdf8" });
    const span = hw + 0.55;
    addBox(g, span * 2 + 0.8, 0.9 * wf, 1.6 * df, 0, -0.95 * wf, 0, shell);
    const drop = Math.max(2.0, anchor.eyeDy + 0.4);
    addBox(g, 0.75 * wf, drop, 1.2 * df, -span, drop * 0.5 - 0.6 * wf, 0, shell);
    addBox(g, 0.75 * wf, drop, 1.2 * df, span, drop * 0.5 - 0.6 * wf, 0, shell);
    addBox(g, 1.3 * wf, 2.8 * wf, 2.8 * df, -span - 0.3, anchor.eyeDy, 0, shell);
    addBox(g, 1.3 * wf, 2.8 * wf, 2.8 * df, span + 0.3, anchor.eyeDy, 0, shell);
    addBox(g, 0.4, 1.6 * wf, 1.6 * df, -span - 0.95, anchor.eyeDy, 0, accent);
    addBox(g, 0.4, 1.6 * wf, 1.6 * df, span + 0.95, anchor.eyeDy, 0, accent);
  } else if (kind === "necklace") {
    const chain = new THREE.MeshLambertMaterial({ color: spec.color ?? "#f5c83c" });
    const gem = new THREE.MeshBasicMaterial({ color: "#38bdf8", toneMapped: false });
    addBox(g, anchor.w * 0.72, 0.55 * wf, 0.45, 0, 0.5 * wf, 0.1, chain);
    addBox(g, 0.55 * wf, 2.2 * wf, 0.45, -anchor.w * 0.33, 1.45 * wf, 0.06, chain);
    addBox(g, 0.55 * wf, 2.2 * wf, 0.45, anchor.w * 0.33, 1.45 * wf, 0.06, chain);
    addBox(g, 1.5 * wf, 1.6 * wf, 0.6, 0, 2.75 * wf, -0.1, gem, 0, false);
  } else if (kind === "bow") {
    const fab = new THREE.MeshLambertMaterial({ color: spec.color ?? "#dc2626" });
    const knot = new THREE.MeshLambertMaterial({ color: "#991b1b" });
    addBox(g, 1.9 * wf, 1.7 * wf, 0.75, -1.35 * wf, 0.8 * wf, -0.18, fab);
    addBox(g, 1.9 * wf, 1.7 * wf, 0.75, 1.35 * wf, 0.8 * wf, -0.18, fab);
    addBox(g, 1.05 * wf, 1.15 * wf, 0.95, 0, 0.8 * wf, -0.25, knot);
  } else if (kind === "scarf") {
    const fab = new THREE.MeshLambertMaterial({ color: spec.color ?? "#dc2626" });
    const trim = new THREE.MeshLambertMaterial({ color: "#fef2f2" });
    const sw = hw * 2 + 0.75;
    const sd = hd * 2 + 0.75;
    addBox(g, sw, 1.7 * wf, sd, 0, 0.15 * wf, hd + 0.14, fab);
    addBox(g, 1.75 * wf, 4.8 * wf, 0.7, 1.4 * wf, 2.9 * wf, -0.18, fab);
    addBox(g, 1.8 * wf, 0.7 * wf, 0.75, 1.4 * wf, 5.1 * wf, -0.18, trim);
  } else if (spec.item) {
    if (itemTex) {
      const sz = (spec.slot === "ear_l" || spec.slot === "ear_r" ? anchor.w * 0.48 : spec.slot === "hat" ? anchor.w * 0.78 : anchor.w * 0.56);
      const mat = new THREE.MeshBasicMaterial({ map: itemTex, alphaTest: 0.1, side: THREE.DoubleSide });
      const plane = new THREE.Mesh(new THREE.PlaneGeometry(sz, sz), mat);
      // Model space is Y-down; flip upright in world space and offset slightly up on hats.
      plane.rotation.x = Math.PI;
      plane.position.set(0, spec.slot === "hat" ? -sz * 0.48 : 0, 0);
      g.add(plane);
    } else {
      addBox(g, 2.2 * wf, 2.2 * wf, 1.2, 0, spec.slot === "hat" ? -1.1 * wf : 0, 0, new THREE.MeshLambertMaterial({ color: spec.color ?? "#f5c83c" }));
    }
  } else {
    return null;
  }

  const off = spec.offset ?? [0, 0, 0];
  g.position.set(anchor.pos[0] + off[0], anchor.pos[1] + off[1], anchor.pos[2] + off[2]);
  if (spec.rot) {
    const r = Math.PI / 180;
    g.rotation.set(spec.rot[0] * r, spec.rot[1] * r, spec.rot[2] * r);
  }
  if (spec.scale && Number.isFinite(spec.scale)) {
    g.scale.setScalar(spec.scale);
  }
  return g;
};

/** Attach every accessory directly to its target bone so it tracks head turns, nods, walk bob, crouch & scale. */
export const attachWear = (
  parts: Map<string, THREE.Group>,
  model: MobModel,
  wear: WearItem[] | undefined,
  itemTex?: (name: string) => THREE.Texture | null,
): THREE.Group[] => {
  const attached: THREE.Group[] = [];
  if (!wear?.length) return attached;
  for (const w of wear) {
    const slot: WearSlot = w.slot ?? (w.kind ? WEAR_DEFAULT_SLOT[w.kind] : "hat");
    const anc = slotAnchor(model, slot);
    if (!anc) continue;
    const targetBone = parts.get(anc.bone);
    if (!targetBone) continue;
    const tex = w.item && itemTex ? itemTex(w.item) : null;
    const grp = buildWearMesh({ ...w, slot }, anc, tex);
    if (!grp) continue;
    targetBone.add(grp);
    attached.push(grp);
  }
  return attached;
};
