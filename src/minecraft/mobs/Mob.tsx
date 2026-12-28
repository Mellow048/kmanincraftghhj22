// A mob from models.ts: box geometry with the game's box UVs, its skin (a stack of textures composited into one,
// e.g. villager base + biome clothes + profession), the walk cycle and idle motion from the game's own formulas,
// and a head that turns toward a look target.
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { gaitAmt, VAN_RUN, VAN_WALK } from "../direction";
import * as THREE from "three";
import { POTION_KEY, POTION_OVERLAY, potionTex } from "../props/PotionItem";
import { CROSSBOW_TEX, PLAYER_ITEM_TEX, slotIndex, type Cube, type MobModel, type Part } from "./models";
import { geometryOf, skinMaterial, depthMaterial } from "./boxMesh";
import { actOffsets, velScaleAt, type Act, type ActOffsets } from "./acts";
import { mobLife, type BodySize } from "./life";
import { headShakeYaw, zombieLurch } from "./villager";
import { Puffs } from "./Puffs";
import { raidState, poseRaid, lookAngles, type RaidDefaults, type RaidState, type RootPose } from "./raid";
import { DISPLAY, displayed, handFrame, setDisplay, shieldItem, spriteItem } from "../props/HandItems";
import { headBanner, ominousBannerTexture } from "../props/Banner";
import { glowOutline } from "../GlowOutline";
import { itw2State, peekGlow } from "./itw2";
import { NameTag } from "../NameTag";
import { useThree } from "@react-three/fiber";
import { chickState, ghostLook } from "./chick";
import { buildThunder, piglinIdle, syncThunder } from "./thunder";
import { BLOCK_DISPLAY, blockItem, isBlockItem } from "../props/BlockItem";
import { activeBadge, badgeTexture, buildExprPlane, getExprTexture, mobExprState, sampleSkinHex } from "./expr";
import { attachWear, type WearItem } from "./accessories";

/** the joint of a bending part: mid turns half, low the full angle (about the part's x axis) */
export type Bend = { mid: THREE.Bone; low: THREE.Bone; at: number };

/** the part tree as THREE groups (named), meshes per texture slot */
/** the model-space y of the lowest point of a mob (its feet): the body is drawn up from here */
export const feetOffsetPx = (model: MobModel): number => {
  let low = 0;
  const walk = (p: Part) => {
    for (const c of p.cubes) low = Math.max(low, (p.at?.[1] ?? 0) + c.o[1] + c.s[1]);
    for (const k of p.kids ?? []) walk(k);
  };
  for (const p of model.parts) walk(p);
  // Every mob shipped before the cat was drawn against the constant 1.5 (a 24 px foot line); several
  // of them measure 25-27 px because an armor/decor cube dips lower than the boots. Only a model that
  // declares `feet` in its own model space gets a different pivot, so nothing old can shift.
  return model.feet !== undefined ? (model.feet > 8 ? model.feet : model.feet * 16) : 24;
};

export const buildMob = (model: MobModel, slotTex: THREE.Texture[], slotTint: (string | undefined)[]) => {
  const parts = new Map<string, THREE.Group>();
  const build = (p: Part): THREE.Group => {
    const grp = new THREE.Group();
    grp.name = p.name;
    if (p.at) grp.position.set(...p.at);
    grp.rotation.set(p.rot?.[0] ?? 0, p.rot?.[1] ?? 0, p.rot?.[2] ?? 0, "ZYX");
    grp.userData.base = grp.rotation.clone();
    grp.userData.basePos = grp.position.clone();
    const bySlot = new Map<number, Cube[]>();
    for (const cu of p.cubes) bySlot.set(cu.layer ?? 0, [...(bySlot.get(cu.layer ?? 0) ?? []), cu]);
    // a bending part: three bones in the part's own space (shared by its slot meshes), bound at rest
    let skeleton: THREE.Skeleton | null = null;
    if (p.bend !== undefined) {
      const root = new THREE.Bone(), mid = new THREE.Bone(), low = new THREE.Bone();
      mid.position.y = p.bend; low.position.y = p.bend;
      root.add(mid); root.add(low); grp.add(root);
      const inv = new THREE.Matrix4().makeTranslation(0, -p.bend, 0);
      skeleton = new THREE.Skeleton([root, mid, low], [new THREE.Matrix4(), inv, inv.clone()]);
      grp.userData.bend = { mid, low, at: p.bend } satisfies Bend;
    }
    // the humanoid head's outer layer (hood, hair) in its own child group: it lags a few frames on fast head turns
    if (model.rig === "humanoid" && p.name === model.head && p.cubes.some((c) => c.g) && p.cubes.some((c) => !c.g)) {
      for (const [slot, cubes] of bySlot) bySlot.set(slot, cubes.filter((c) => !c.g));
      grp.add(build({ name: `${p.name}_hat`, cubes: p.cubes.filter((c) => c.g) }));
    }
    for (const [slot, cubes] of bySlot) {
      if (!cubes.length) continue;
      const tex = slotTex[slot];
      if (!tex) continue;
      const geo = geometryOf(cubes, model.tex[0], model.tex[1], p.bend);
      let mesh: THREE.Mesh;
      if (skeleton) {
        const sm = new THREE.SkinnedMesh(geo, skinMaterial(tex, slotTint[slot]));
        sm.bind(skeleton, new THREE.Matrix4());
        sm.frustumCulled = false;
        mesh = sm;
      } else mesh = new THREE.Mesh(geo, skinMaterial(tex, slotTint[slot]));
      mesh.castShadow = true; mesh.receiveShadow = true;
      mesh.customDepthMaterial = depthMaterial(tex);
      // the texture slot, for per-frame recolours (sheep wool tint)
      (mesh.material as THREE.Material).userData.slot = slot;
      grp.add(mesh);
    }
    for (const k of p.kids ?? []) grp.add(build(k));
    parts.set(p.name, grp);
    return grp;
  };
  // model space -> world: 180 deg about x (y up, the mob faces +z), feet at 0, 1 block = 16 px
  // The pivot is the model's own lowest point, not a constant: a cat's legs are 32 px (as authored in the
  // vanilla model) where a cow's are 24, and a hardcoded 1.5 lifted the cat off the floor by half a block.
  const root = new THREE.Group();
  root.position.y = feetOffsetPx(model) / 16;
  root.rotation.x = Math.PI;
  root.scale.setScalar(1 / 16);
  for (const p of model.parts) root.add(build(p));
  return { root, parts };
};

/** stack the skin textures (bottom first) into one canvas texture */
export const stackSkins = (texs: THREE.Texture[]): THREE.Texture => {
  if (texs.length === 1) return texs[0];
  const imgs = texs.map((t) => t.image as HTMLImageElement);
  const cv = document.createElement("canvas");
  cv.width = imgs[0].width; cv.height = imgs[0].height;
  const g = cv.getContext("2d")!;
  g.imageSmoothingEnabled = false;
  for (const im of imgs) g.drawImage(im, 0, 0, cv.width, cv.height);
  const t = new THREE.CanvasTexture(cv);
  t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 16; t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

const mudCache = new WeakMap<THREE.Texture, { full: THREE.Texture; wash: THREE.Texture; fullHex: string; washHex: string }>();
const mudVariant = (src: THREE.Texture, tier: 1 | 2): { tex: THREE.Texture; skinHex: string } => {
  let entry = mudCache.get(src);
  if (!entry) {
    const im = src.image as HTMLImageElement | HTMLCanvasElement | undefined;
    if (!im || !("width" in im) || !im.width) return { tex: src, skinHex: "#9c6844" };
    const mk = (wash: boolean): { tex: THREE.Texture; skinHex: string } => {
      const cv = document.createElement("canvas");
      cv.width = im.width; cv.height = im.height;
      const g = cv.getContext("2d")!;
      g.imageSmoothingEnabled = false;
      g.drawImage(im, 0, 0);
      const imgData = g.getImageData(0, 0, cv.width, cv.height);
      const d = imgData.data;
      const scY = cv.height / 64;
      for (let py = 0; py < cv.height; py++) {
        for (let px = 0; px < cv.width; px++) {
          const i = (py * cv.width + px) * 4;
          if (d[i + 3] < 20) continue;
          const ny = py / scY;
          // Rain wash-off leaves top/forehead green while brown mud streaks remain lower down
          const washedTop = wash && (ny < 11 || (ny < 15 && ((px * 3 + py) % 5 < 3)));
          if (washedTop) continue;
          const r = d[i], gr = d[i + 1], b = d[i + 2];
          if (gr > r + 8 && gr > b + 6) {
            const lum = (0.3 * r + 0.59 * gr + 0.11 * b) / 255;
            d[i] = Math.min(255, Math.round(lum * 355));
            d[i + 1] = Math.min(255, Math.round(lum * 238));
            d[i + 2] = Math.min(255, Math.round(lum * 155));
          } else if (((px * 7 + py * 13) % 19 === 0) && ny >= 18) {
            // Subtle muddy splatter specks on villager jacket/sleeves
            d[i] = Math.round(r * 0.65 + 94 * 0.35);
            d[i + 1] = Math.round(gr * 0.65 + 59 * 0.35);
            d[i + 2] = Math.round(b * 0.65 + 34 * 0.35);
          }
        }
      }
      g.putImageData(imgData, 0, 0);
      const out = new THREE.CanvasTexture(cv);
      out.magFilter = THREE.NearestFilter; out.minFilter = THREE.LinearMipmapLinearFilter; out.generateMipmaps = true; out.anisotropy = 16; out.colorSpace = THREE.SRGBColorSpace;
      return { tex: out, skinHex: sampleSkinHex(out) };
    };
    const full = mk(false), wash = mk(true);
    entry = { full: full.tex, wash: wash.tex, fullHex: full.skinHex, washHex: wash.skinHex };
    mudCache.set(src, entry);
  }
  return tier === 2 ? { tex: entry.full, skinHex: entry.fullHex } : { tex: entry.wash, skinHex: entry.washHex };
};

const vampireCache = new WeakMap<THREE.Texture, { tex: THREE.Texture; skinHex: string }>();
/** Pale uneven sun-shy vampire skin for villagers: chalky blotches + cool shadows on skin pixels, plus crimson irises. */
const vampireVariant = (src: THREE.Texture): { tex: THREE.Texture; skinHex: string } => {
  let entry = vampireCache.get(src);
  if (!entry) {
    const im = src.image as HTMLImageElement | HTMLCanvasElement | undefined;
    if (!im || !("width" in im) || !im.width) return { tex: src, skinHex: "#d6cddb" };
    const cv = document.createElement("canvas");
    cv.width = im.width; cv.height = im.height;
    const g = cv.getContext("2d")!;
    g.imageSmoothingEnabled = false;
    g.drawImage(im, 0, 0);
    const imgData = g.getImageData(0, 0, cv.width, cv.height);
    const d = imgData.data;
    const scX = cv.width / 64, scY = cv.height / 64;
    for (let py = 0; py < cv.height; py++) {
      for (let px = 0; px < cv.width; px++) {
        const i = (py * cv.width + px) * 4;
        if (d[i + 3] < 20) continue;
        const r = d[i], gr = d[i + 1], b = d[i + 2];
        const nx = Math.floor(px / scX), ny = Math.floor(py / scY);
        // Front face emerald eyes -> deep vampire crimson
        if (nx >= 8 && nx < 16 && ny >= 8 && ny < 16 && gr > r + 18 && gr > b + 18) {
          d[i] = 178; d[i + 1] = 28; d[i + 2] = 44;
          continue;
        }
        // Warm peach/tan villager skin pixels on head + nose UV box (`0..31, 0..17` only — never robe/legs!) -> uneven pale ash-lavender tone
        const isSkin = r > 120 && r > b + 14 && gr > b + 2 && nx < 32 && ny < 18;
        if (isSkin) {
          const lum = (0.3 * r + 0.59 * gr + 0.11 * b) / 255;
          const patch = (Math.floor(nx / 2) * 5 + Math.floor(ny / 2) * 7) % 9;
          const darkEyeShadow = (nx >= 9 && nx <= 14 && ny === 13);
          if (darkEyeShadow) {
            d[i] = 128; d[i + 1] = 114; d[i + 2] = 142;
          } else if (patch <= 2) {
            // Very pale chalk-ivory blotches
            d[i] = Math.min(255, Math.round(188 + lum * 62));
            d[i + 1] = Math.min(255, Math.round(182 + lum * 58));
            d[i + 2] = Math.min(255, Math.round(196 + lum * 54));
          } else if (patch <= 5) {
            // Sallow cool lavender-grey patches (sun-starved unevenness)
            d[i] = Math.min(255, Math.round(145 + lum * 52));
            d[i + 1] = Math.min(255, Math.round(136 + lum * 50));
            d[i + 2] = Math.min(255, Math.round(162 + lum * 54));
          } else {
            // Uneven warm-ash intermediate tone
            d[i] = Math.min(255, Math.round(166 + lum * 54));
            d[i + 1] = Math.min(255, Math.round(152 + lum * 48));
            d[i + 2] = Math.min(255, Math.round(165 + lum * 48));
          }
        }
      }
    }
    g.putImageData(imgData, 0, 0);
    const out = new THREE.CanvasTexture(cv);
    out.magFilter = THREE.NearestFilter; out.minFilter = THREE.LinearMipmapLinearFilter; out.generateMipmaps = true; out.anisotropy = 16; out.colorSpace = THREE.SRGBColorSpace;
    entry = { tex: out, skinHex: "#d6cddb" };
    vampireCache.set(src, entry);
  }
  return entry;
};

const makeupCache = new WeakMap<THREE.Texture, { full: THREE.Texture; worn: THREE.Texture; fullHex: string; wornHex: string }>();
/** Warm villager concealer makeup over vampire skin: tier 2 = full blend-in cover; tier 1 = melting/smudged revealing pale skin. */
const makeupVariant = (src: THREE.Texture, tier: 1 | 2): { tex: THREE.Texture; skinHex: string } => {
  let entry = makeupCache.get(src);
  if (!entry) {
    const im = src.image as HTMLImageElement | HTMLCanvasElement | undefined;
    if (!im || !("width" in im) || !im.width) return { tex: src, skinHex: "#dfa985" };
    const mk = (worn: boolean): { tex: THREE.Texture; skinHex: string } => {
      const cv = document.createElement("canvas");
      cv.width = im.width; cv.height = im.height;
      const g = cv.getContext("2d")!;
      g.imageSmoothingEnabled = false;
      g.drawImage(im, 0, 0);
      const imgData = g.getImageData(0, 0, cv.width, cv.height);
      const d = imgData.data;
      const scX = cv.width / 64, scY = cv.height / 64;
      for (let py = 0; py < cv.height; py++) {
        for (let px = 0; px < cv.width; px++) {
          const i = (py * cv.width + px) * 4;
          if (d[i + 3] < 20) continue;
          const r = d[i], gr = d[i + 1], b = d[i + 2];
          const nx = Math.floor(px / scX), ny = Math.floor(py / scY);
          if (nx >= 8 && nx < 16 && ny >= 8 && ny < 16 && gr > r + 18 && gr > b + 18) {
            if (worn) { d[i] = 152; d[i + 1] = 48; d[i + 2] = 60; }
            else { d[i] = 72; d[i + 1] = 112; d[i + 2] = 74; }
            continue;
          }
          // Only recolor villager head+nose skin box (`nx < 32 && ny < 18`), keeping biome robes & boots crisp
          const isSkin = r > 120 && r > b + 14 && gr > b + 2 && nx < 32 && ny < 18;
          if (isSkin) {
            const lum = (0.3 * r + 0.59 * gr + 0.11 * b) / 255;
            const patch = (Math.floor(nx / 2) * 5 + Math.floor(ny / 2) * 7) % 9;
            if (worn && patch <= 3) {
              d[i] = Math.min(255, Math.round(176 + lum * 54));
              d[i + 1] = Math.min(255, Math.round(166 + lum * 52));
              d[i + 2] = Math.min(255, Math.round(186 + lum * 50));
            } else {
              // Warm golden-peach villager concealer powder
              d[i] = Math.min(255, Math.round(lum * 305 + 12));
              d[i + 1] = Math.min(255, Math.round(lum * 228 + 8));
              d[i + 2] = Math.min(255, Math.round(lum * 168 + 6));
            }
          }
        }
      }
      g.putImageData(imgData, 0, 0);
      const out = new THREE.CanvasTexture(cv);
      out.magFilter = THREE.NearestFilter; out.minFilter = THREE.LinearMipmapLinearFilter; out.generateMipmaps = true; out.anisotropy = 16; out.colorSpace = THREE.SRGBColorSpace;
      return { tex: out, skinHex: worn ? "#cbb8be" : "#dfa985" };
    };
    const full = mk(false), worn = mk(true);
    entry = { full: full.tex, worn: worn.tex, fullHex: full.skinHex, wornHex: worn.skinHex };
    makeupCache.set(src, entry);
  }
  return tier === 2 ? { tex: entry.full, skinHex: entry.fullHex } : { tex: entry.worn, skinHex: entry.wornHex };
};

export type MobAction = "idle" | "walk" | "run";
export type MobPose = { age: number; action: MobAction; /** the cat sits (the `sit` act): tail curls, head settles */ sitting?: boolean; seed: number; look: THREE.Vector3 | null; /** bow draw 0..1 */ aim?: number;
  /** acting beats (tap, wave, talk ...) and the video frame they are keyed on */ acts?: Act[]; frame?: number;
  /** how much of the chicken's own idle peck / ruffle to keep (mc-chickenfall acts quiet it, default 1) */ idleK?: number;
  /** gaitSync: leg phase from the distance walked (replaces the time-based cycle) and the ground speed */ stride?: number; speed?: number;
  /** opt-out for velocity-coupled gait settling (e.g. walking on a literal treadmill/conveyor) */ allowTreadmill?: boolean;
  /** dir.motion "vanilla": the game's straight-limbed swing and idle (types.ts ThunderFxDir.motion) */ vanilla?: boolean;
  /** optional mud disguise 0..1 (rain wash-off reveal) */ mud?: number; makeup?: number;
  /** baby mob scale awareness (accurate headAngles eye height) */ baby?: boolean;
  /** inverted water-reflection styling */ mirror?: { alpha?: number; tint?: string };
  /** hide default thunder sword/weapon when unarmed or holding an explicit item */
  glasses?: boolean; crown?: boolean; beard?: boolean; sunHat?: boolean; vampire?: boolean; unarmed?: boolean;
  /** universal bone-locked accessories (glasses, sunglasses, crown, beard, hats, necklace, or any MC item) */
  wear?: WearItem[];
  /** Simulation topic: 2D snap-swap meme/troll face decal key (assets/faces/meme/<name>.png) */
  memeFace?: string;
  itemTex?: (name: string) => THREE.Texture | null };

const _memeFaceTexCache = new Map<string, THREE.Texture>();
const getMemeFaceTex = (name: string): THREE.Texture => {
  const hit = _memeFaceTexCache.get(name);
  if (hit) return hit;
  const loader = new THREE.TextureLoader();
  const mTex = loader.load(`/mc-assets/custom/faces/meme/${name}.png`);
  mTex.magFilter = THREE.NearestFilter;
  mTex.minFilter = THREE.NearestFilter;
  mTex.colorSpace = THREE.SRGBColorSpace;
  _memeFaceTexCache.set(name, mTex);
  return mTex;
};

const clamp = (v: number, a: number) => Math.max(-a, Math.min(a, v));
const isZombie = (model: MobModel) => model.rig === "humanoid" && model.defaultTexture.startsWith("entity/zombie");

/** the acting offsets for this moment. Humanoids get the full act set; the quadruped rigs (cat, cow, pig, sheep,
 *  chicken, horse) get the body / head channel of the same set — a crouch, a leap, a tremble, a head toss — so an
 *  animal can be directed instead of standing frozen while the narration talks about it. */
export const mobActs = (model: MobModel, parts: Map<string, THREE.Group>, at: THREE.Vector3, yawRad: number, acts: Act[] | undefined, frame: number, motion?: { speed?: number; allowTreadmill?: boolean }) => {
  if (!acts?.length) return null;
  if (model.rig === "humanoid") return actOffsets(acts, frame, at, yawRad, parts.get("right_arm")?.position.y ?? 2, isZombie(model), motion);
  if (model.rig === "quadruped" || model.rig === "cat" || model.rig === "horse" || model.rig === "creeper") {
    const o = actOffsets(QUAD_ACTS(acts), frame, at, yawRad, 2, false, motion);
    if (!o) return null;
    // limbs are the rig's own walk cycle: drop whatever the humanoid channels put there
    o.r = [0, 0, 0]; o.l = [0, 0, 0]; o.rW = 0; o.lW = 0; o.rE = 0; o.lE = 0;
    o.rLeg = [0, 0, 0]; o.lLeg = [0, 0, 0]; o.rKn = 0; o.lKn = 0; o.legW = 0; o.digits = { rThumb: 0, lThumb: 0, rFinger: 0, lFinger: 0 };
    o.sneak = 0;
    return o;
  }
  return null;
};

/** the acts an animal can honestly perform with the body it has: everything that moves the head or the whole body,
 *  and the "life" beats. Arm gestures (wave, point, reach, punch, carry, present) are dropped rather than faked. */
const QUAD_ACTS = (acts: Act[]): Act[] => acts.filter((a) => !QUAD_NO.includes(a.kind as never));
const QUAD_NO: readonly string[] = [
  "wave", "point", "reach", "punch", "place", "knock", "press", "lift", "present", "carry", "careTap",
  "frame", "hipsHands", "armsCrossed", "headGrab", "throw", "give", "handoff", "pocket", "wipe", "chalk",
  "sit", "sitTap", "fallBack",
];

/** motion "vanilla" idle head: subtle micro-glances mostly straight ahead (±8 deg max), preventing side-look spam in 9:16 */
const glance = (age: number, seed: number): [number, number] => {
  const H = 60, t = age + seed * 37, i = Math.floor(t / H), u = Math.min(1, (t - i * H) / 10), k = u * u * (3 - 2 * u);
  const r = (n: number, j: number) => { const x = Math.sin(n * 12.9898 + seed * 78.233 + j * 4.1) * 43758.5453; return x - Math.floor(x); };
  const at = (n: number): [number, number] => (r(n, 0) < 0.65 ? [0, 0] : [(r(n, 1) * 2 - 1) * 0.14, (r(n, 2) * 2 - 1) * 0.08 - 0.01]);
  const a = at(i - 1), b = at(i);
  return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
};

/** the head's yaw / pitch (rad, relative to the body) this moment: the look target or a slow look-around, the acting
 *  look (lookCam, punch) blended over it, the acting head offsets on top */
export const headAngles = (model: MobModel, at: THREE.Vector3, yawRad: number, pose: MobPose, ac: ActOffsets | null): [number, number] => {
  const { age, seed } = pose;
  // Subtle micro-life drift (never sweep ±20 deg sideways on idle actors!)
  let yaw = Math.sin(age * 0.021 + seed) * 0.05, pitch = Math.sin(age * 0.033 + seed * 2) * 0.04;
  if (pose.vanilla) [yaw, pitch] = glance(age, seed);
  if (pose.look) {
    const base = model.parts.find((p) => p.name === model.head)?.at ?? [0, 0, 0];
    const eyeH = model.defaultTexture.startsWith("entity/iron_golem") ? 2.3 : model.rig === "cat" ? 2.0 : model.rig === "bat" ? 0.55 : pose.baby ? 0.72 : 1.5;
    const eye = new THREE.Vector3(base[0] / 16, eyeH - base[1] / 16, -base[2] / 16).applyAxisAngle(new THREE.Vector3(0, 1, 0), yawRad).add(at);
    const d = pose.look.clone().sub(eye).applyAxisAngle(new THREE.Vector3(0, 1, 0), -yawRad);
    yaw = Math.atan2(d.x, d.z) + (pose.vanilla ? 0 : Math.sin(age * 0.05 + seed) * 0.03);
    pitch = -Math.atan2(d.y, Math.hypot(d.x, d.z));
  }
  if (ac?.look) { const w = ac.look.w; yaw += (ac.look.yaw - yaw) * w; pitch += (ac.look.pitch - pitch) * w; }
  return [clamp(yaw + (ac?.head[0] ?? 0), 1.25), clamp(pitch + (ac?.head[1] ?? 0), 0.8)];
};

/** set every part's rotation for this moment (age in game ticks). `ac` = the acting offsets (computed here when not
 *  given); `legComp` = body lean (rad) the legs cancel so the feet stay under the hips */
export const poseMob = (model: MobModel, parts: Map<string, THREE.Group>, at: THREE.Vector3, yawRad: number, pose: MobPose, acIn?: ActOffsets | null, legComp?: number) => {
  for (const g of parts.values()) {
    g.rotation.copy(g.userData.base as THREE.Euler);
    if (g.userData.basePos) g.position.copy(g.userData.basePos as THREE.Vector3);
    g.scale.set(1, 1, 1);
    const b = g.userData.bend as Bend | undefined;
    if (b) { b.mid.rotation.x = 0; b.low.rotation.x = 0; b.mid.rotation.z = 0; b.low.rotation.z = 0; }
  }
  const { age, seed } = pose;
  // Velocity-coupled walk/run gait: ZERO walk-in-place when horizontal speed stops (unless allowTreadmill is set).
  const velKnown = pose.speed !== undefined && !pose.allowTreadmill;
  const spd = velKnown ? Math.max(0, pose.speed!) : undefined;
  const velScale = velScaleAt(pose.speed, pose.allowTreadmill);
  const isMovingAction = pose.action === "walk" || pose.action === "run";
  const walk = isMovingAction && (!velKnown || velScale > 0.001);
  const run = walk && pose.action === "run" && (!velKnown || spd! >= 0.09);
  // walk ~35 deg leg swing (a stroll; 0.75 read as a scissor split); run: a faster, longer sprint stride
  const synced = walk && pose.stride !== undefined, van = !!pose.vanilla;
  // vanilla: the game's limb phase runs at the swing amount per tick
  const ls = !walk ? 0 : synced ? pose.stride! : van ? age * (run ? VAN_RUN : VAN_WALK) : run ? age * 0.85 : age * 0.55;
  const rawAmt = !walk ? 0 : synced ? gaitAmt(spd ?? pose.speed ?? 0, run, van) : van ? (run ? VAN_RUN : VAN_WALK) : run ? 0.82 : 0.42;
  const amt = rawAmt * velScale;
  const rx = (n: string, v: number) => { const g = parts.get(n); if (g) g.rotation.x += v; };
  const ry = (n: string, v: number) => { const g = parts.get(n); if (g) g.rotation.y += v; };
  const rz = (n: string, v: number) => { const g = parts.get(n); if (g) g.rotation.z += v; };
  /** elbow (- = forearm forward) / knee (+ = shin back) */
  const bend = (n: string, v: number) => { const b = parts.get(n)?.userData.bend as Bend | undefined; if (b) { b.mid.rotation.x = v / 2; b.low.rotation.x = v; } };
  const swing = Math.cos(ls * 0.6662), anti = Math.cos(ls * 0.6662 + Math.PI);
  const sw = Math.sin(ls * 0.6662), walkK = amt / 0.42;
  const zombie = isZombie(model);
  const ac: ActOffsets | null = acIn !== undefined ? acIn : mobActs(model, parts, at, yawRad, pose.acts, pose.frame ?? 0, { speed: pose.speed, allowTreadmill: pose.allowTreadmill });
  const lean = legComp ?? ac?.body.pitch ?? 0;
  if (model.rig === "quadruped" || model.rig === "cat" || model.rig === "creeper" || model.rig === "horse") {
    rx("right_hind_leg", swing * 1.4 * amt); rx("left_hind_leg", anti * 1.4 * amt);
    rx("right_front_leg", anti * 1.4 * amt); rx("left_front_leg", swing * 1.4 * amt);
    if (model.rig === "cat" && pose.sitting && !walk) {
      const b = parts.get("body"), hd = parts.get("head"), t1 = parts.get("tail1");
      const rh = parts.get("right_hind_leg"), lh = parts.get("left_hind_leg");
      if (b) { b.rotation.x -= 0.38; b.position.y += 0.4; }
      if (hd) { hd.position.y -= 1.6; hd.position.z += 0.8; }
      if (t1) { t1.position.y += 2.2; }
      if (rh) { rh.rotation.x -= 1.22; rh.position.y += 3.5; }
      if (lh) { lh.rotation.x -= 1.22; lh.position.y += 3.5; }
    }
  }
  if (model.rig === "horse") {
    const tail = parts.get("tail");
    if (tail) { tail.rotation.y += Math.sin(age * 0.11 + seed) * 0.25; tail.rotation.x += walk ? 0.3 : Math.sin(age * 0.05 + seed) * 0.06; }
  }
  if (model.rig === "humanoid" || model.rig === "villager" || model.rig === "illager") {
    // legs: walk swing (dropped under a pose), the knee folding as the leg swings forward, a soft idle knee; legs
    // cancel the body lean (posed against world vertical: a lean never swings the feet off the floor)
    const legK = 1 - (ac?.legW ?? 0), vk = model.legSwing ?? (model.rig !== "humanoid" ? 0.5 : 1);
    rx("right_leg", swing * 1.4 * amt * vk * legK - lean); rx("left_leg", anti * 1.4 * amt * vk * legK - lean);
    if (ac) {
      rx("right_leg", ac.rLeg[0]); ry("right_leg", ac.rLeg[1]); rz("right_leg", ac.rLeg[2]);
      rx("left_leg", ac.lLeg[0]); ry("left_leg", ac.lLeg[1]); rz("left_leg", ac.lLeg[2]);
    }
    // vanilla: straight legs (only an act bends a knee)
    bend("right_leg", (van ? 0 : (0.04 + 0.8 * walkK * Math.max(0, sw)) * legK) + (ac?.rKn ?? 0));
    bend("left_leg", (van ? 0 : (0.04 + 0.8 * walkK * Math.max(0, -sw)) * legK) + (ac?.lKn ?? 0));
  }
  if (model.rig === "humanoid") {
    const bobZ = Math.cos(age * 0.09) * 0.05 + 0.05, bobX = Math.sin(age * 0.067) * 0.05;
    if (zombie) {
      // arms forward (the acting adds the lunge wind-up / give-up drop on top)
      rx("right_arm", -1.45 + bobX + (ac?.r[0] ?? 0)); rx("left_arm", -1.45 - bobX + (ac?.l[0] ?? 0));
      ry("right_arm", ac?.r[1] ?? 0); ry("left_arm", ac?.l[1] ?? 0);
      rz("right_arm", bobZ + (ac?.r[2] ?? 0)); rz("left_arm", -bobZ + (ac?.l[2] ?? 0));
      bend("right_arm", -0.05); bend("left_arm", -0.05);
    } else {
      const k = pose.aim ?? 0;
      const rK = 1 - Math.min(1, ac?.rW ?? 0), lK = 1 - Math.min(1, ac?.lW ?? 0);
      // run: arms pump harder, elbows bent
      const pump = run && !van ? 1.25 : 1;
      rx("right_arm", ((anti * amt * pump + bobX) * (1 - k) - 1.5 * k) * rK); rx("left_arm", ((swing * amt * pump - bobX) * (1 - k) - 1.5 * k) * lK);
      ry("right_arm", -0.1 * k * rK); ry("left_arm", 0.5 * k * lK);
      rz("right_arm", bobZ * (0.4 + 0.6 * rK)); rz("left_arm", -bobZ * (0.4 + 0.6 * lK));
      // elbows: a relaxed bend that breathes, more as the arm swings forward on a walk, straight when aiming
      const runE = run ? -0.75 : 0, wE = run ? 0.25 : 0.5;
      const eR = van ? 0 : (-0.14 + runE - 0.05 * Math.sin(age * 0.067 + seed) - wE * walkK * Math.max(0, -anti)) * (1 - k);
      const eL = van ? 0 : (-0.14 + runE - 0.05 * Math.sin(age * 0.061 + seed * 1.3) - wE * walkK * Math.max(0, -swing)) * (1 - k);
      bend("right_arm", eR * rK + (ac?.rE ?? 0)); bend("left_arm", eL * lK + (ac?.lE ?? 0));
      if (ac) {
        rx("right_arm", ac.r[0]); ry("right_arm", ac.r[1]); rz("right_arm", ac.r[2]);
        rx("left_arm", ac.l[0]); ry("left_arm", ac.l[1]); rz("left_arm", ac.l[2]);
      }
    }
  }
  // head: toward the look target, or a slow look-around (never frozen), acting on top
  const head = parts.get(model.head);
  if (head) {
    head.rotation.order = "YXZ";
    const [yaw, pitch] = headAngles(model, at, yawRad, pose, ac);
    head.rotation.y += -yaw;
    head.rotation.x += pitch;
    if (ac?.headRoll) head.rotation.z += ac.headRoll;
    // mc-villager R5 headShake (any rig) + R1 the zombie villager's lurch
    head.rotation.y += headShakeYaw(pose.acts, pose.frame ?? 0);
    if (model.defaultTexture === "entity/zombie_villager/zombie_villager") {
      const [roll, pitch] = zombieLurch(pose.age, pose.action !== "idle");
      head.rotation.z += roll; head.rotation.x += pitch;
    }
    const { bounce } = mobExprState(pose.acts, pose.frame ?? 0);
    head.scale.set(bounce[0], bounce[1], bounce[0]);
  }
  const sneak = model.rig === "humanoid" ? Math.min(1, Math.max(0, ac?.sneak ?? 0)) : 0;
  if (sneak > 0.001) {
    // True Minecraft Java sneak posture: torso tilts ~30 deg forward, shoulders/head dip down, feet stay planted on y=0
    const bdy = parts.get("body"), rl = parts.get("right_leg"), ll = parts.get("left_leg");
    const ra = parts.get("right_arm"), la = parts.get("left_arm");
    if (bdy) { bdy.position.y += 2.8 * sneak; bdy.position.z -= 1.0 * sneak; bdy.rotation.x += 0.52 * sneak; }
    if (rl) { rl.position.z += 4.2 * sneak; }
    if (ll) { ll.position.z += 4.2 * sneak; }
    if (ra) { ra.position.y += 2.8 * sneak; ra.position.z -= 1.0 * sneak; ra.rotation.x -= 0.35 * sneak; }
    if (la) { la.position.y += 2.8 * sneak; la.position.z -= 1.0 * sneak; la.rotation.x -= 0.35 * sneak; }
    if (head) { head.position.y += 3.2 * sneak; head.position.z -= 1.2 * sneak; }
  }
  if (model.idle === "witch") witchIdle(model, parts, at, yawRad, pose);
  if (model.idle === "chicken") chickenIdle(parts, pose);
  if (model.idle === "piglin") piglinIdle(parts, pose);
  if (model.idle === "cat") catIdle(parts, pose);
  if (model.idle === "bat") batIdle(parts, pose);
  if (model.idle === "wolf") wolfIdle(parts, pose);
};

/** A wolf/dog's idle: a happy tail wag on the tail hinge, a slow head sway with an occasional ear twitch, and a
 *  breathing bob. Rotation-only (poseMob resets rotations every frame, never positions). */
const wolfIdle = (parts: Map<string, THREE.Group>, pose: MobPose) => {
  const { age: a, seed: s } = pose, k = pose.idleK ?? 1, walk = pose.action !== "idle";
  const tail = parts.get("tail"), head = parts.get("head");
  const er = parts.get("ear_r"), el = parts.get("ear_l");
  if (tail) {
    // tail wags side to side (around y, the tail's own hinge) with a quicker happy beat when moving
    const sp = walk ? 0.55 : 0.34, amp = walk ? 0.55 : 0.42;
    tail.rotation.y += Math.sin(a * sp + s) * amp * k;
  }
  if (head) {
    head.rotation.y += Math.sin(a * 0.045 + s * 1.3) * 0.12 * k;
    head.rotation.x += Math.sin(a * 0.07 + s) * 0.045 * k;
  }
  // ear twitch every ~4 s, offset per dog
  const u = (a + Math.abs(s) * 37) % 120, twitch = u < 7 ? Math.sin((u / 7) * Math.PI) * 0.28 * k : 0;
  if (er) er.rotation.x += twitch;
  if (el) el.rotation.x += twitch * 0.8;
};

/** 1.21 Bat flying idle: rapid dual-jointed wing flapping, forward air-tilt, and subtle altitude hover bob. */
const batIdle = (parts: Map<string, THREE.Group>, pose: MobPose) => {
  const { age: a, seed: s } = pose, walk = pose.action !== "idle";
  const flap = Math.cos(a * (walk ? 1.25 : 0.92) + s);
  const body = parts.get("body"), head = parts.get("head");
  const rw = parts.get("right_wing"), rwt = parts.get("right_wing_tip");
  const lw = parts.get("left_wing"), lwt = parts.get("left_wing_tip");
  const bob = Math.sin(a * 0.42 + s) * 0.65;
  if (body) { body.rotation.x += (walk ? 0.45 : 0.25) + Math.sin(a * 0.42 + s) * 0.08; body.position.y += bob; }
  if (head) head.position.y += bob;
  if (rw) rw.rotation.y += flap * 0.85;
  if (rwt) rwt.rotation.y += flap * 0.55;
  if (lw) lw.rotation.y -= flap * 0.85;
  if (lwt) lwt.rotation.y -= flap * 0.55;
};

/** A cat's idle — the thing that makes her read as alive instead of a prop in the corner:
 *  a slow two-joint tail sway with an occasional tip flick, an ear twitch every few seconds, a curious
 *  head tilt when she is looked at, a breathing dip, and a real blink (the eyes close, they do not vanish).
 *  All rotation-only: poseMob resets rotations every frame, never positions. */
const catIdle = (parts: Map<string, THREE.Group>, pose: MobPose) => {
  const { age: a, seed: s } = pose, k = pose.idleK ?? 1;
  const t1 = parts.get("tail1"), t2 = parts.get("tail2"), head = parts.get("head");
  const sitting = !!pose.sitting;
  if (t1) {
    // the tail comes up and sways; sitting cats curl it around the paws, walking cats hold it level and wag it more
    const base = sitting ? 1.05 : 0.42;
    t1.rotation.x += (base + 0.10 * Math.sin(a * 0.06 + s)) * k;
    t1.rotation.y += (0.30 * Math.sin(a * 0.055 + s * 1.7) + 0.07 * Math.sin(a * 0.21)) * k;
  }
  if (t2) {
    t2.rotation.x += (-0.20 + 0.16 * Math.sin(a * 0.07 + 1.2 + s)) * k;
    // a fast tip flick every ~6 s, offset per cat
    const u = (a + Math.abs(s) * 41) % 180;
    if (u < 9) t2.rotation.y += Math.sin((u / 9) * Math.PI) * 0.5 * k;
  }
  if (head) {
    // ear flicks (small, fast, rare) + a curious tilt held for a beat + a slow breathing nod
    const e = (a + Math.abs(s) * 67) % 240;
    const flick = e < 6 ? Math.sin((e / 6) * Math.PI) * 0.16 * k : 0;
    head.rotation.z += (0.05 * Math.sin(a * 0.018 + s) + flick) * k;
    head.rotation.x += 0.02 * Math.sin(a * 0.12) * k;
    // blink: 3 ticks shut every 5 s (the lid is a scale, not a texture swap, so the face keeps its shape)
    const b = (a + Math.abs(s) * 23) % 150;
    if (b < 3) head.scale.y = Math.max(0.001, 1 - 0.12 * Math.sin((b / 3) * Math.PI));
  }
};

/** a chicken's idle on the quadruped rig: a quick head bob, a peck at the ground now and then (seeded), a wing ruffle,
 *  and wings flapping on a walk / run (the game flaps them only in the air; a flutter reads better on a short) */
const chickenIdle = (parts: Map<string, THREE.Group>, pose: MobPose) => {
  const { age: a, seed: s } = pose, walk = pose.action !== "idle";
  const head = parts.get("head");
  if (head) {
    // peck: a 9-tick dip every ~70 ticks (phase per bird), two quick jabs; between pecks a jerky little bob
    const u = (a + Math.abs(s) * 53) % 70, peck = u < 9 ? Math.sin((u / 9) * Math.PI) * (1 + 0.25 * Math.sin(u * 1.4)) : 0;
    // (rotation only: poseMob resets rotations each frame, not positions)
    head.rotation.x += ((walk ? 0.12 * Math.sin(a * 0.7) : 0.85 * peck) + Math.round(Math.sin(a * 0.21 + s) * 2) * 0.05) * (pose.idleK ?? 1);
  }
  const v = (a + Math.abs(s) * 31) % 110, ruffle = v < 7 ? Math.sin((v / 7) * Math.PI) * 0.35 * (pose.idleK ?? 1) : 0;
  const flap = walk ? 0.25 + 0.25 * Math.sin(a * (pose.action === "run" ? 1.6 : 0.9)) : ruffle;
  const rw = parts.get("right_wing"), lw = parts.get("left_wing");
  if (rw) rw.rotation.z += flap;
  if (lw) lw.rotation.z -= flap;
};

/** a copy of a skin with its red pixels moved to `to` (their brightness kept): red belongs to one character */
const noRedCache = new WeakMap<THREE.Texture, THREE.Texture>();
const recolourRed = (tex: THREE.Texture, to: string): THREE.Texture => {
  const hit = noRedCache.get(tex);
  if (hit) return hit;
  const im = tex.image as HTMLImageElement | HTMLCanvasElement | undefined;
  if (!im || !im.width) return tex;
  const cv = document.createElement("canvas"); cv.width = im.width; cv.height = im.height;
  const g = cv.getContext("2d")!;
  g.imageSmoothingEnabled = false; g.drawImage(im, 0, 0);
  const d = g.getImageData(0, 0, cv.width, cv.height), px = d.data, c = new THREE.Color(to);
  for (let i = 0; i < px.length; i += 4) {
    if (px[i + 3] < 8) continue;
    const r = px[i] / 255, gg = px[i + 1] / 255, b = px[i + 2] / 255, mx = Math.max(r, gg, b), mn = Math.min(r, gg, b);
    if (mx === 0 || (mx - mn) / mx < 0.45 || mx !== r) continue;
    const h = ((gg - b) / (mx - mn)) * 60, hue = h < 0 ? h + 360 : h;
    if (hue > 14 && hue < 340) continue;
    const k = mx / 0.8;
    px[i] = Math.min(255, c.r * 255 * k); px[i + 1] = Math.min(255, c.g * 255 * k); px[i + 2] = Math.min(255, c.b * 255 * k);
  }
  g.putImageData(d, 0, 0);
  const t = new THREE.CanvasTexture(cv);
  t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 16; t.colorSpace = THREE.SRGBColorSpace;
  noRedCache.set(tex, t);
  return t;
};

/** the witch's own idle on top of the villager rig: the game's nose wiggle (livelier), a head bob and a slow cock of
 *  the head, the robe swaying from the hips (hem clear of the legs: 0.05 rad front/back, 0.03 sideways), and the hat
 *  tiers dragging behind the head's motion (2 f lag, plus a soft sway; the fill cubes hide the seams) */
const witchIdle = (model: MobModel, parts: Map<string, THREE.Group>, at: THREE.Vector3, yawRad: number, pose: MobPose) => {
  const { age: a, seed: s } = pose;
  const bob = (t: number) => Math.sin(t * 0.12 + s) * 0.045, cock = (t: number) => Math.sin(t * 0.05 + s * 2) * 0.04;
  const head = parts.get(model.head);
  if (head) { head.rotation.x += bob(a); head.rotation.z += cock(a); }
  const nose = parts.get("nose");
  if (nose) {
    const f = 0.075 + 0.02 * ((Math.abs(s) * 3.7) % 1);
    nose.rotation.x += Math.sin(a * f) * 0.1 + Math.sin(a * 0.37 + s) * 0.025;
    nose.rotation.z += Math.cos(a * f) * 0.06;
  }
  const jb = parts.get("jacket")?.userData.bend as Bend | undefined;
  if (jb) {
    const x = Math.sin(a * 0.09 + s) * 0.05, z = Math.sin(a * 0.067 + s * 1.7) * 0.03;
    jb.mid.rotation.x = x / 2; jb.mid.rotation.z = z / 2; jb.low.rotation.x = x; jb.low.rotation.z = z;
  }
  // drag: how far the head turned / nodded over the last 2 frames (game ticks: 2 f = 1.33 ticks)
  const dt = 2 * (20 / 30);
  const now = headAngles(model, at, yawRad, pose, null), was = headAngles(model, at, yawRad, { ...pose, age: a - dt }, null);
  const dP = was[1] + bob(a - dt) - (now[1] + bob(a)), dY = was[0] - now[0], dC = cock(a - dt) - cock(a);
  const cl = (v: number, m: number) => Math.max(-m, Math.min(m, v));
  const sway = parts.get("hat_sway"), h3 = parts.get("hat3"), h4 = parts.get("hat4");
  if (sway) { sway.rotation.x += cl(dP * 0.9, 0.05) + Math.sin(a * 0.1 + s) * 0.012; sway.rotation.z += cl(dY * 0.35 + dC * 0.9, 0.05) + Math.sin(a * 0.083 + s) * 0.012; }
  if (h3) { h3.rotation.x += cl(dP * 0.5, 0.03) + Math.sin(a * 0.1 + s - 0.7) * 0.012; h3.rotation.z += cl(dY * 0.2 + dC * 0.5, 0.03) + Math.sin(a * 0.083 + s - 0.7) * 0.015; }
  if (h4) { h4.rotation.x += Math.sin(a * 0.1 + s - 1.4) * 0.04; h4.rotation.z += cl(dY * 0.3, 0.05) + Math.sin(a * 0.083 + s - 1.4) * 0.05; }
};

export type HeldGrip = "tool" | "item" | "block" | "hang";
export type MobProps = {
  model: MobModel; skin: THREE.Texture[]; slots: THREE.Texture[]; at: [number, number, number]; facing: number;
  baby?: boolean; pose: MobPose; onParts?: (parts: Map<string, THREE.Group>) => void;
  /** a held prop (origin = its grip), put in the hand / arms / mouth */
  held?: THREE.Object3D | null;
  /** how a humanoid holds it: "tool" (handle in the fist, head forward and up: pickaxe, sword), "item" (a flat item,
   *  upright bottom-centre in front of the fist, facing forward), "block" (a small cube under the fist), "hang" (hangs
   *  from the fist by its handle, kept upright in the world: a bucket; `tip` tips it forward) */
  grip?: HeldGrip;
  /** held item pop-in scale (1 = normal) and tip (degrees, + = top forward) */
  heldPop?: number; tip?: number;
  /** whole-body tilt in degrees [pitch (+ = lean forward, 90 = face down), roll (+ = to its left)] about the hips */
  tilt?: [number, number];
  /** N5 creeper fuse: body scale [width/depth, height] about the feet, and the white flash 0..1 over every material */
  swell?: [number, number]; white?: number;
  /** mc-raid: the mob's standing defaults (captain banner, name tag, glowing, opacity); acts change them (mobs/raid.ts) */
  raid?: RaidDefaults;
};

/** where a held prop sits, in the holding part's pixel space (y down, forward -z): part, position, basis (item x, y) */
const HOLD: Partial<Record<MobModel["rig"], { part: string; at: [number, number, number]; x: [number, number, number]; y: [number, number, number] }>> = {
  // the hand at the end of the right arm; the item's +y (blade) forward, its +x up: tip forward and up
  humanoid: { part: "right_arm", at: [-1, 10, -1], x: [0, -1, 0], y: [0, 0, -1] },
  // standing cleanly forward of the crossed arms
  villager: { part: "arms", at: [0, 3.5, -6.2], x: [1, 0, 0], y: [0, -1, 0] },
  // across the mouth
  quadruped: { part: "head", at: [0, 3, -7], x: [0, 0, -1], y: [1, 0, 0] },
  horse: { part: "head", at: [0, -2, -10], x: [0, 0, -1], y: [1, 0, 0] },
  creeper: { part: "head", at: [0, -1.5, -5.8], x: [0, 0, -1], y: [0.45, -0.89, 0] },
  illager: { part: "right_arm", at: [-1, 10, -1], x: [0, -1, 0], y: [0, 0, -1] },
  ravager: { part: "mouth", at: [0, 1, -15], x: [0, 0, -1], y: [1, 0, 0] },
  vex: { part: "right_arm", at: [0, 3.5, 0], x: [0, -1, 0], y: [0, 0, -1] },
  bat: { part: "body", at: [0, 5.2, -1.2], x: [0, 0, -1], y: [1, 0, 0] },
};

/** a hand digit (thumb / finger): a box coloured with one skin pixel (the hand's), in the forearm bone's space */
const digit = (tex: THREE.Texture, size: [number, number, number], px: [number, number]) => {
  const geo = new THREE.BoxGeometry(...size);
  const uv = geo.getAttribute("uv") as THREE.BufferAttribute;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, (px[0] + 0.5) / 64, 1 - (px[1] + 0.5) / 64);
  const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: tex }));
  m.castShadow = true; m.visible = false;
  return m;
};

/** the hand items a model can show (mc-raid): built once, switched per frame */
type HandSet = { items: Map<string, { pop: THREE.Group; disp: THREE.Group; mats: THREE.MeshLambertMaterial[]; left: boolean }>; crossbow: THREE.Group[];
  banner: { obj: THREE.Group; flag: THREE.Group } | null; woolLayer: number; vexBase: THREE.Texture | null; vexCharging: THREE.Texture | null };
const matsOf = (o: THREE.Object3D) => { const out: THREE.MeshLambertMaterial[] = []; o.traverse((x) => { const m = (x as THREE.Mesh).material as THREE.MeshLambertMaterial | undefined; if (m && (x as THREE.Mesh).isMesh) { m.userData.item = true; out.push(m); } }); return out; };
/** the totem raised: the generated display turned a quarter about its x, its face to the front */
const TOTEM_UP = { r: [90, 0, 0] as [number, number, number], t: [0, 2.5, -4] as [number, number, number], s: 0.6 };
const buildHands = (model: MobModel, parts: Map<string, THREE.Group>, slots: THREE.Texture[], skin0: THREE.Texture): HandSet => {
  const tex = (key: string) => { const i = slotIndex(model, key); return i >= 0 ? slots[i] : undefined; };
  const hs: HandSet = { items: new Map(), crossbow: [], banner: null, woolLayer: slotIndex(model, "entity/sheep/sheep_wool") + 1, vexBase: null, vexCharging: null };
  const frames: Partial<Record<"r" | "l", THREE.Group>> = {};
  const hand = (side: "r" | "l") => {
    if (frames[side]) return frames[side]!;
    const arm = parts.get(side === "r" ? "right_arm" : "left_arm");
    if (!arm) return null;
    const b = arm.userData.bend as Bend | undefined;
    let pre: THREE.Matrix4 | undefined;
    // the vex's small hands (VexModel.translateToHand); a slim player's arm is 0.5 px further in
    if (model.rig === "vex") pre = new THREE.Matrix4().makeScale(0.55, 0.55, 0.55).multiply(new THREE.Matrix4().makeTranslation(side === "r" ? 0.75 : -0.75, -2.5, 1.25));
    else if (model.rig === "humanoid" && model.defaultTexture.includes("/slim/")) pre = new THREE.Matrix4().makeTranslation(side === "r" ? 0.5 : -0.5, 0, 0);
    const f = handFrame(side === "l", b?.at ?? 0, pre);
    (b?.low ?? arm).add(f);
    frames[side] = f;
    return f;
  };
  const add = (key: string, side: "r" | "l", obj: THREE.Object3D, d: typeof DISPLAY[keyof typeof DISPLAY]) => {
    const f = hand(side);
    if (!f) return null;
    const disp = displayed(obj, d, side === "l"), pop = new THREE.Group();
    pop.add(disp); pop.visible = false; f.add(pop);
    const e = { pop, disp, mats: matsOf(obj), left: side === "l" };
    hs.items.set(`${side}|${key}`, e);
    return e;
  };
  if (model.rig === "illager" && model.arms === "crossbow") {
    for (const k of CROSSBOW_TEX) { const t = tex(k); if (t) hs.crossbow.push(add(k, "r", spriteItem(t), DISPLAY.crossbow)!.pop); }
  }
  if (model.rig === "illager" && model.arms === "axe") { const t = tex("item/iron_axe"); if (t) add("item/iron_axe", "r", spriteItem(t), DISPLAY.handheld); }
  if (model.rig === "vex") {
    const t = tex("item/iron_sword"); if (t) add("item/iron_sword", "r", spriteItem(t), DISPLAY.handheld);
    hs.vexBase = skin0; hs.vexCharging = tex("entity/illager/vex_charging") ?? null;
  }
  if (model.rig === "humanoid") {
    for (const k of PLAYER_ITEM_TEX) {
      if (k === POTION_OVERLAY) continue;   // mc-villager B1: only drawn under the bottle
      const t = k === POTION_KEY ? potionTex(tex(k), tex(POTION_OVERLAY)) : tex(k);
      if (!t) continue;
      for (const side of ["r", "l"] as const) {
        if (k.includes("shield")) { if (side === "l") add(k, side, shieldItem(t), DISPLAY.shieldL); }
        else if (isBlockItem(k)) add(k, side, blockItem(k, t)!, BLOCK_DISPLAY[k]);
        else add(k, side, spriteItem(t), /(sword|pickaxe)$/.test(k) ? DISPLAY.handheld : DISPLAY.generated);
      }
    }
  }
  // the ominous banner (a raid captain wears it on the head)
  const btex = model.rig === "illager" ? ominousBannerTexture(tex) : null, head = parts.get(model.head);
  if (btex && head) { hs.banner = headBanner(btex); hs.banner.obj.visible = false; head.add(hs.banner.obj); matsOf(hs.banner.obj); }
  return hs;
};
/** a body on its own root (bed): its feet point under the hip (as drawn), its yaw, and `up(p)`: a world point turned
 *  back by the body's pitch / roll about the hip, so a look solved for an upright body at `feet` lands right */
const ownFrame = (root: RootPose, scale: number, yaw: number, roll: number, bank = 0) => {
  const hipY = 0.75 * scale, Y = new THREE.Vector3(0, 1, 0);
  const feet = new THREE.Vector3(root.hip[0], root.hip[1] - hipY, root.hip[2]);
  const inv = new THREE.Quaternion().setFromEuler(new THREE.Euler(root.pitch, bank, roll)).invert();
  const up = (p: THREE.Vector3) => {
    const v = p.clone().sub(feet).applyAxisAngle(Y, -yaw);
    v.y -= hipY; v.applyQuaternion(inv); v.y += hipY;
    return v.applyAxisAngle(Y, yaw).add(feet);
  };
  return { feet, yaw, up };
};
/** the eye point (world) the raid looks aim from */
const eyeOf = (model: MobModel, at: THREE.Vector3, yawRad: number, s: number) => {
  const [h, f] = model.defaultTexture.startsWith("entity/iron_golem") ? [2.3, 0] : model.rig === "ravager" ? [1.6, 1.1] : model.rig === "vex" ? [0.6, 0] : model.idle === "chicken" ? [0.62, 0.25] : [1.75, 0];
  return new THREE.Vector3(Math.sin(yawRad) * f * s, h * s, Math.cos(yawRad) * f * s).add(at);
};

export const Mob: React.FC<MobProps> = ({ model, skin, slots, at, facing, baby, pose, onParts, held, grip, heldPop, tip, tilt, swell, white, raid }) => {
  const wearKey = JSON.stringify(pose.wear ?? []);
  const built = useMemo(() => {
    const base = stackSkins(skin);
    const tex = [model.noRed ? recolourRed(base, model.noRed) : base, ...slots];
    const tints = [undefined, ...(model.slots ?? []).map((s) => s.tint)];
    const b = buildMob(model, tex, tints);
    // the body's rest size (blocks, before the model / baby scale): half width incl. arms, height incl. hat
    b.root.updateMatrixWorld(true);
    const box = new THREE.Box3();
    b.root.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && m.geometry) { m.geometry.computeBoundingBox(); if (m.geometry.boundingBox) box.union(m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld)); } });
    const size: BodySize = box.isEmpty() ? { hw: 0.3, h: 1.8 } : { hw: Math.max(Math.abs(box.min.x), Math.abs(box.max.x)), h: box.max.y };
    // thumbs (thumbsUp) and index fingers (idea) on a player's hands, hidden until an act raises them
    const digits: Record<string, THREE.Mesh> = {};
    if (model.rig === "humanoid" && model.tex[1] === 64 && !isZombie(model)) {
      const rLow = (b.parts.get("right_arm")?.userData.bend as Bend | undefined)?.low, lLow = (b.parts.get("left_arm")?.userData.bend as Bend | undefined)?.low;
      if (rLow && lLow) {
        digits.rThumb = digit(tex[0], [1.8, 1.8, 3.2], [45, 31]); rLow.add(digits.rThumb);
        digits.rFinger = digit(tex[0], [1.2, 2.6, 1.2], [45, 31]); rLow.add(digits.rFinger);
        digits.lThumb = digit(tex[0], [1.8, 1.8, 3.2], [37, 63]); lLow.add(digits.lThumb);
        digits.lFinger = digit(tex[0], [1.2, 2.6, 1.2], [37, 63]); lLow.add(digits.lFinger);
      }
    }
    const hands = buildHands(model, b.parts, slots, tex[0]);
    // mc-thunder: the piglin's sword, the charged creeper's swirl shell
    const thunder = buildThunder(model, b.parts, slots);
    const exprOverlay = buildExprPlane(model, tex[0]);
    if (exprOverlay) b.parts.get(model.head)?.add(exprOverlay.mesh);
    const wearList: WearItem[] = [...(pose.wear ?? [])];
    const hasKind = (k: string) => wearList.some((w) => w.kind === k);
    if (pose.glasses && !hasKind("glasses") && !hasKind("sunglasses")) wearList.push({ kind: "glasses", slot: "eyes" });
    if (pose.crown && !hasKind("crown")) wearList.push({ kind: "crown", slot: "hat" });
    if (pose.beard && !hasKind("beard")) wearList.push({ kind: "beard", slot: "chin" });
    if (pose.sunHat && !hasKind("sun_hat")) wearList.push({ kind: "sun_hat", slot: "hat" });
    attachWear(b.parts, model, wearList, pose.itemTex);
    return { ...b, digits, size, hands, thunder, exprOverlay, tex0: tex[0] };
  }, [model, skin, slots, !!pose.glasses, !!pose.crown, !!pose.beard, !!pose.sunHat, wearKey]);
  const yawRad = (-facing * Math.PI) / 180;
  const atV = useMemo(() => new THREE.Vector3(...at), [at]);
  const outer = useRef<THREE.Group>(null);
  const frame = pose.frame ?? 0;
  const ac = mobActs(model, built.parts, atV, yawRad, pose.acts, frame, { speed: pose.speed, allowTreadmill: pose.allowTreadmill });
  // spawn / hurt / poof (mobs/life.ts): visibility, scale-in, red overlay, death roll, knockback, particles
  const life = mobLife(pose.acts, frame, at, yawRad, built.size, model.rig === "humanoid", pose.seed);
  const ms0 = model.scale ?? 1, bs0 = (baby ? 0.5 : 1) * ms0;
  // mc-raid: the raid mobs' state (items, banner, tag, glow, motes, a body off its path: bed, throw, rear)
  const rs: RaidState = raidState(model, pose.acts, frame, pose.age, pose.seed, at, yawRad, bs0, raid);
  // itw-02: tumble (a body off its path), sneeze dust, the see-through peek glow (mobs/itw2.ts)
  const i2 = itw2State(pose.acts, frame, bs0);
  // mc-chickenfall: the fall rig's body, head snaps, chicken acting, the far read and the ghost look (mobs/chick.ts)
  const ck = chickState(pose.acts, frame, at, yawRad, bs0, pose.seed, model.rig === "humanoid", model.idle === "chicken" ? 0.62 : model.rig === "humanoid" ? 1.62 : built.size.h * 0.85);
  // whole-body motion: the acting body offsets, a sprint lean and bob, and an idle sway / breath (never frozen); a
  // baby's acting drops and steps are its own size (a sitting baby sits on the floor)
  const acBody = ac?.body ? (
    baby ? { ...ac.body, dy: ac.body.dy * bs0, fwd: ac.body.fwd * bs0, lat: (ac.body.lat ?? 0) * bs0 }
      : model.rig !== "humanoid" ? { ...ac.body, dy: Math.max(-0.08, ac.body.dy) }
      : ac.body
  ) : {};
  const body = { dy: 0, pitch: 0, roll: 0, yaw: 0, fwd: 0, lat: 0, ...acBody };
  body.yaw += ck.yaw; body.fwd += ck.fwd * bs0;
  const velScale = velScaleAt(pose.speed, pose.allowTreadmill);
  if (model.rig === "humanoid") {
    const a = pose.age, sd = pose.seed;
    if (pose.vanilla) { /* the game: body upright, no sprint lean or bob, no idle sway */ }
    else if (pose.action === "run" && velScale > 0.001) {
      const ph = a * 0.85 * 0.6662;
      body.pitch += 0.22 * velScale;
      body.dy += 0.05 * Math.abs(Math.sin(ph)) * velScale;
      body.roll += 0.04 * Math.sin(ph) * velScale;
    } else if (pose.action === "idle" || velScale <= 0.001) {
      body.roll += Math.sin(a * 0.055 + sd) * 0.024;
      body.dy += Math.sin(a * 0.14 + sd) * 0.012;
      body.pitch += Math.sin(a * 0.11 + sd + 1) * 0.014;
    }
  } else if ((pose.action === "idle" || velScale <= 0.001) && !pose.vanilla) {
    // Organic weight shift & breathing across non-humanoid rigs (villagers, creepers, golems, cats) so pauses never freeze into plastic statues
    const a = pose.age, sd = pose.seed;
    const isCatSit = model.rig === "cat" && pose.acts?.some((x) => x.kind === "sit" && frame >= x.f - 4);
    if (!isCatSit) {
      body.roll += Math.sin(a * 0.055 + sd) * 0.022;
      body.dy += Math.sin(a * 0.14 + sd) * 0.011;
      body.pitch += Math.sin(a * 0.11 + sd + 1) * 0.014;
    } else {
      body.dy += Math.sin(a * 0.16 + sd) * 0.008;
    }
  }
  body.dy += rs.body.dy; body.pitch += rs.body.pitch; body.roll += rs.body.roll; body.yaw += rs.body.yaw; body.fwd += rs.body.fwd;
  if (life) { body.dy += life.hop; body.pitch -= life.recoil; }
  const root = rs.root ?? i2.root ?? ck.root;
  const bank = root && root === ck.root ? ck.root.bank : 0;
  // pose before this frame renders (layout effect: same commit as the frame)
  useLayoutEffect(() => {
    // a body placed by its own root (bed): the head looks from that body as drawn (feet under its hip, its yaw, the
    // look target turned back by its pitch / roll), never from the path keys, and the legs do not walk
    const own = root?.own ? ownFrame(root, bs0 * (life?.scale ?? 1), root.yaw ?? yawRad + body.yaw, body.roll * 0.3, bank) : null;
    const lookPose0: MobPose = own ? { ...pose, action: "idle", look: pose.look ? own.up(pose.look) : null } : pose;
    const sitting = !!pose.acts?.some((a) => a.kind === "sit" && frame >= a.f - 4);
    const lookPose: MobPose = { ...(ck.idleK < 1 ? { ...lookPose0, idleK: ck.idleK } : lookPose0), sitting };
    poseMob(model, built.parts, own?.feet ?? atV, own?.yaw ?? yawRad, lookPose, ac, root ? -root.legRel : body.pitch);
    const headG = built.parts.get(model.head), hb = headG?.userData.base as THREE.Euler | undefined;
    // a raid look (aim, swing, bite, cast at a target) blended over the head's own look
    if (headG && hb && rs.look && rs.look.w > 0) {
      const lookAt = own ? (own.up(new THREE.Vector3(...rs.look.at)).toArray() as [number, number, number]) : rs.look.at;
      const [ty, tpch] = lookAngles(eyeOf(model, own?.feet ?? atV, own?.yaw ?? yawRad, bs0), own?.yaw ?? yawRad + body.yaw, lookAt), w = Math.min(1, rs.look.w);
      const cy = -(headG.rotation.y - hb.y), cp = headG.rotation.x - hb.x;
      headG.rotation.y = hb.y - (cy + (clamp(ty, 1.1) - cy) * w); headG.rotation.x = hb.x + cp + (clamp(tpch, 0.7) - cp) * w;
    }
    // mc-chickenfall: a head snap (same blend), then the chicken's own acting (wings, peck) on top
    if (headG && hb && ck.look && ck.look.w > 0) {
      const lookAt = own ? (own.up(new THREE.Vector3(...ck.look.at)).toArray() as [number, number, number]) : ck.look.at;
      const [ty, tpch] = lookAngles(eyeOf(model, own?.feet ?? atV, own?.yaw ?? yawRad + body.yaw, bs0), own?.yaw ?? yawRad + body.yaw, lookAt), w = Math.min(1, ck.look.w);
      const cy = -(headG.rotation.y - hb.y), cp = headG.rotation.x - hb.x;
      headG.rotation.y = hb.y - (cy + (clamp(ty, 1.15) - cy) * w); headG.rotation.x = hb.x + cp + (clamp(tpch, 0.8) - cp) * w;
    }
    if (model.idle === "chicken") {
      if (headG) headG.rotation.x += ck.headX;
      const rw = built.parts.get("right_wing"), lw = built.parts.get("left_wing");
      if (rw) rw.rotation.z += ck.wing;
      if (lw) lw.rotation.z -= ck.wing;
    }
    // lying down: the head mostly rests
    if (headG && hb && root && root.lie > 0) { const d = 1 - 0.75 * root.lie; headG.rotation.y = hb.y + (headG.rotation.y - hb.y) * d; headG.rotation.x = hb.x + (headG.rotation.x - hb.x) * d; }
    if (built.exprOverlay) {
      const { expr, bounce } = mobExprState(pose.acts, frame);
      const { mesh, isPiglin, skinHex, eyeY, pupilHex, hairHex } = built.exprOverlay;
      const mVal = pose.mud ?? 0, mkVal = pose.makeup ?? 0;
      const mudTier = mVal >= 0.65 ? 2 : mVal > 0.15 ? 1 : 0;
      const makeupTier = mkVal >= 0.65 ? 2 : mkVal > 0.15 ? 1 : 0;
      const effHex = mudTier ? mudVariant(built.tex0, mudTier as 1 | 2).skinHex : (pose.vampire && makeupTier) ? makeupVariant(built.tex0, makeupTier as 1 | 2).skinHex : pose.vampire ? vampireVariant(built.tex0).skinHex : skinHex;
      const exTex = getExprTexture(expr, isPiglin, effHex, eyeY, pupilHex, hairHex);
      const mat = mesh.material as THREE.MeshLambertMaterial;
      if (mat.map !== exTex) { mat.map = exTex; mat.needsUpdate = true; }
      mesh.visible = !!exTex && !pose.memeFace;
      if (headG) {
        if (headG.userData._exprBaseY === undefined) headG.userData._exprBaseY = headG.position.y;
        headG.scale.set(bounce[0], bounce[1], bounce[0]);
        headG.position.y = (headG.userData._exprBaseY as number) + (bounce[1] - 1) * 4.5;
        if (bounce[1] !== 1) {
          headG.rotation.x += (1 - bounce[1]) * 1.15;
        }
      }
    }
    // Simulation topic: 2D snap-swap meme/troll face decal over villager/actor head (hides nose while active)
    const headForMeme = built.parts.get(model.head);
    if (headForMeme) {
      const mName = pose.memeFace || "";
      const prevMeme = headForMeme.userData._memeFaceName as string | undefined;
      if (prevMeme !== mName) {
        headForMeme.userData._memeFaceName = mName;
        const oldDecal = headForMeme.getObjectByName("memeFaceDecal");
        if (oldDecal) {
          headForMeme.remove(oldDecal);
          if ((oldDecal as THREE.Mesh).geometry) (oldDecal as THREE.Mesh).geometry.dispose();
          const om = (oldDecal as THREE.Mesh).material;
          if (Array.isArray(om)) om.forEach((m) => m.dispose());
          else if (om) om.dispose();
        }
        const nosePart = built.parts.get("nose") ?? headForMeme.getObjectByName("nose");
        if (nosePart) nosePart.visible = !mName;
        if (mName) {
          const mTex = getMemeFaceTex(mName);
          const mMat = new THREE.MeshBasicMaterial({ map: mTex, transparent: true, alphaTest: 0.05, side: THREE.DoubleSide });
          const mDecal = new THREE.Mesh(new THREE.PlaneGeometry(8.2, 8.2), mMat);
          mDecal.name = "memeFaceDecal";
          const isGolemHead = model.defaultTexture.startsWith("entity/iron_golem");
          const isVillagerHead = model.rig === "villager" || model.defaultTexture.startsWith("entity/zombie_villager");
          // Sit strictly outside outer hat layers (villager/zombie_villager hat g=0.51 -> z=-4.51; humanoid hat g=0.5 -> z=-4.50; golem front z=-5.5).
          mDecal.position.set(0, isGolemHead ? -7.0 : isVillagerHead ? -5.0 : -4.0, isGolemHead ? -5.65 : isVillagerHead ? -4.60 : -4.58);
          // Model space is rotated PI about X on root (Y down, -Z forward); rotate plane PI about X so top stays UP and left/right match viewer.
          mDecal.rotation.x = Math.PI;
          mDecal.renderOrder = 30;
          headForMeme.add(mDecal);
        }
      }
    }
    poseRaid(model, built.parts, rs, pose.age, pose.seed, pose.action);
    // a villager sitting / lying in bed: the robe's skirt follows the legs (over the lap)
    if (root && model.rig === "villager") {
      const jb = built.parts.get("jacket")?.userData.bend as Bend | undefined;
      if (jb) { jb.mid.rotation.x = root.legRel / 2; jb.low.rotation.x = root.legRel; }
    }
    // hand items: crossbow sprite, axe, sword, the player's act items (pop-in scale, the shield's block blend)
    const hs = built.hands;
    hs.crossbow.forEach((g, i) => { g.visible = rs.armed && rs.crossbow === i; g.scale.setScalar(1); });
    for (const [key, e] of hs.items) {
      const [side, item] = key.split("|");
      if (item.startsWith("item/crossbow")) continue;
      let k = 0;
      if (item === "item/iron_axe") k = rs.armed ? 1 : 0;
      else if (model.rig === "vex") k = 1;
      else { const h = rs.hands[side as "r" | "l"]; k = h && h.key === item ? h.k : 0; }
      e.pop.visible = k > 0.01; e.pop.scale.setScalar(Math.max(0.001, k));
      if (item.includes("shield")) setDisplay(e.disp, DISPLAY.shieldL, DISPLAY.shieldBlockL, Math.min(1, rs.block), e.left);
      // the totem held up turns its face to the front (a held sprite is side-on to the camera the game's way)
      if (item.includes("totem")) setDisplay(e.disp, DISPLAY.generated, TOTEM_UP, Math.min(1, rs.totem * 1.5), e.left);
      const glowK = item.includes("totem") ? 0.25 * rs.totem : item.includes("shield") ? 0.3 * rs.flash : 0;
      for (const m of e.mats) m.emissive.setScalar(glowK);
    }
    if (hs.banner) {
      hs.banner.obj.visible = rs.captain;
      // BannerRenderer's flag sway, plus a little drag from the walk
      const tt = pose.age / 100;
      hs.banner.flag.rotation.x = (-0.0125 + 0.01 * Math.cos(2 * Math.PI * tt)) * Math.PI + (pose.action !== "idle" ? 0.05 * Math.sin(pose.age * 0.37) : 0);
    }
    glowOutline(built.root, rs.glow * (life ? (life.visible ? 1 : 0) : 1), rs.glowPx);
    peekGlow(built.root, i2.peek, i2.peekColor);
    // digits grow out of the fist with their act
    const dg = ac?.digits;
    for (const [k, m] of Object.entries(built.digits)) {
      const w = dg ? dg[k as keyof typeof dg] : 0;
      m.visible = w > 0.02;
      if (!m.visible) continue;
      const left = k[0] === "l";
      // thumb out of the fist's front face (inner side); finger out of the fist's end
      if (k.endsWith("Thumb")) { m.scale.set(1, 1, w); m.position.set(left ? -0.3 : 0.3, 5, -2 - 1.6 * w); }   // 3.2 px thumb: reads at MCU distance
      else { m.scale.set(1, w, 1); m.position.set(left ? -0.2 : 0.2, 6 + 1.3 * w, -1.2); }
    }
    // hood / hair drag: the outer head layer trails the head by 2 frames on fast turns, a pure rotation lag of at
    // most ~2.3 deg about the head's own centre (no positional offset: the layer never separates from the head)
    const hat = built.parts.get(`${model.head}_hat`);
    if (hat && model.rig === "humanoid") {
      const LAG = 2, MAX = 0.04;
      const prevPose = { ...pose, age: pose.age - LAG * (20 / 30), frame: frame - LAG };
      const acPrev = mobActs(model, built.parts, atV, yawRad, pose.acts, frame - LAG, { speed: pose.speed, allowTreadmill: pose.allowTreadmill });
      const now = headAngles(model, atV, yawRad, pose, ac), was = headAngles(model, atV, yawRad, prevPose, acPrev);
      const dYaw = (was[0] + (acPrev?.body.yaw ?? 0)) - (now[0] + body.yaw), dPitch = (was[1] - (acPrev?.body.pitch ?? 0)) - (now[1] - body.pitch);
      hat.rotation.set(clamp(dPitch, MAX), -clamp(dYaw, MAX), 0, "ZYX");
      let c = hat.userData.centre as THREE.Vector3 | undefined;
      if (!c) {
        const box = new THREE.Box3();
        hat.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && m.geometry) { m.geometry.computeBoundingBox(); if (m.geometry.boundingBox) box.union(m.geometry.boundingBox); } });
        c = box.isEmpty() ? new THREE.Vector3() : box.getCenter(new THREE.Vector3());
        hat.userData.centre = c;
      }
      hat.position.copy(c).sub(c.clone().applyEuler(hat.rotation));
    }
  });
  useLayoutEffect(() => { onParts?.(built.parts); }, [built, onParts]);
  const g: HeldGrip = grip ?? "tool";
  useLayoutEffect(() => {
    const h = HOLD[model.rig], arm = held && h ? built.parts.get(h.part) : null;
    if (!held || !arm || !h) return;
    // a bending arm: the prop rides the forearm (the lower bone sits at the elbow)
    const b = arm.userData.bend as Bend | undefined, part: THREE.Object3D = b?.low ?? arm;
    const by = b?.at ?? 0;
    const isGolem = model.defaultTexture.startsWith("entity/iron_golem");
    if (isGolem) {
      if (g === "block") {
        held.position.set(0, 26.5 - by, -4.8); held.rotation.set(0, 0.45, 0); held.scale.setScalar(1.62);
      } else if (g === "hang") {
        // Iron Golem arm spans y=-2.5..27.5, z=-3..3; hang clearly from front-bottom of fist instead of inside upper arm
        held.position.set(0, 27.2 - by, -4.4); held.rotation.set(0, 0, 0); held.scale.setScalar(1.62);
      } else {
        const x = new THREE.Vector3(...h.x), y = new THREE.Vector3(...h.y);
        held.matrix.makeBasis(x, y, x.clone().cross(y)).setPosition(0, 26.5 - by, -4.4);
        held.matrix.decompose(held.position, held.quaternion, held.scale);
        held.scale.multiplyScalar(1.58);
      }
    } else if (model.rig === "humanoid" && g === "block") {
      // a small cube just past the fist (its base against the fist's end), a little forward, turned to read as a cube
      held.position.set(-1, 10.15 - by, -1.2); held.rotation.set(0, 0.45, 0); held.scale.setScalar(1);
    } else if (model.rig === "humanoid" && g === "hang") {
      held.position.set(-1, 10.2 - by, -0.2); held.rotation.set(0, 0, 0); held.scale.setScalar(1);
    } else if (model.rig === "humanoid" && g === "item") {
      // upright flat item anchored at the fist; per-frame effect offsets it cleanly forward in mob/outer space
      const x = new THREE.Vector3(1, 0, 0), y = new THREE.Vector3(0, -1, 0);
      held.matrix.makeBasis(x, y, x.clone().cross(y)).setPosition(-1, 10 - by, 0);
      held.matrix.decompose(held.position, held.quaternion, held.scale);
      held.userData.itemFist = new THREE.Vector3(-1, 10 - by, 0);
    } else {
      delete held.userData.itemFist;
      const x = new THREE.Vector3(...h.x), y = new THREE.Vector3(...h.y);
      held.matrix.makeBasis(x, y, x.clone().cross(y)).setPosition(h.at[0], h.at[1] - by, h.at[2]);
      held.matrix.decompose(held.position, held.quaternion, held.scale);
      if (model.rig === "bat") held.scale.multiplyScalar(0.65);
    }
    held.userData.baseScale = held.scale.x;
    part.add(held);
    return () => { part.remove(held); };
  }, [built, held, model.rig, g]);
  // per frame: pop-in scale, and a hanging item kept upright in the world (tipped forward by `tip`)
  useLayoutEffect(() => {
    if (built.thunder.sword) built.thunder.sword.visible = !pose.unarmed && !rs.hands.r;
    if (held) held.visible = !rs.hands.r;
    if (held) held.scale.setScalar((held.userData.baseScale ?? 1) * (heldPop ?? 1));
    if (!held || model.rig !== "humanoid") return;
    if ((g !== "hang" && g !== "item") || !held.parent) return;
    // the forearm's rotation in the world: outer (yaw + twist) . tilt (pitch, roll) . root (180 about x) . parts
    let q = new THREE.Quaternion();
    for (let o: THREE.Object3D | null = held.parent; o && o !== built.root; o = o.parent) q = o.quaternion.clone().multiply(q);
    // (a body on its own root, the tumble: its drawn pitch and yaw)
    const tp = root ? root.pitch : ((tilt?.[0] ?? 0) * Math.PI) / 180 + body.pitch, tr = root ? body.roll * 0.3 : ((tilt?.[1] ?? 0) * Math.PI) / 180 + body.roll;
    const world = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, root?.yaw ?? yawRad + body.yaw, 0))
      .multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(tp, bank, tr)))
      .multiply(built.root.quaternion).multiply(q);
    // hang: upright, turned 35 deg off forward, tipped forward about the mob's side axis.
    // item: upright, facing the mob's forward even when the arm is raised (lookHands, reach, patChest).
    const want = g === "item"
      ? new THREE.Quaternion().setFromEuler(new THREE.Euler(0, root?.yaw ?? (yawRad + body.yaw), 0))
      : new THREE.Quaternion().setFromEuler(new THREE.Euler(0, root?.yaw ?? yawRad, 0))
          .multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler((((tip ?? 0) + i2.swing) * Math.PI) / 180, 0, 0)))
          .multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0.6, 0)));
    held.quaternion.copy(world.invert().multiply(want));
    if (g === "item") {
      // world/outer-space forward offset so raised arms (patChest, lookHands, reach) never pull the item back into the chest
      const fist = held.userData.itemFist as THREE.Vector3 | undefined;
      if (fist) held.position.copy(fist).add(new THREE.Vector3(0, -0.4, 2.6).applyQuaternion(held.quaternion));
    }
  });
  // the fuse flash: every material glows white (the game's white overlay), off again between flashes; the hurt
  // overlay pulls every skin toward red; a spawning mob fades in (transparent only while it fades)
  const red = life?.red ?? 0, mirAlpha = pose.mirror?.alpha ?? 1;
  const opacity = (life?.opacity ?? 1) * rs.opacity * (ck.ghost ? 1 - Math.min(1, ck.ghost.w) : 1) * mirAlpha;
  const wool = rs.wool, charging = rs.vexCharge > 0.5;
  const mudVal = pose.mud ?? 0, mudTier = mudVal >= 0.65 ? 2 : mudVal > 0.15 ? 1 : 0;
  const makeupVal = pose.makeup ?? 0, makeupTier = makeupVal >= 0.65 ? 2 : makeupVal > 0.15 ? 1 : 0;
  const mirTint = pose.mirror?.tint ?? "";
  const vampFlag = pose.vampire ? 1 : 0;
  useLayoutEffect(() => {
    const w = white ?? 0;
    const key = `${w}|${red}|${opacity}|${wool?.map((v) => v.toFixed(3)).join(",") ?? ""}|${charging}|${mudTier}|${makeupTier}|${mirTint}|${vampFlag}`;
    if (key === (built.root.userData.fxKey ?? "0|0|1||false|0|0||0")) return;
    built.root.userData.fxKey = key;
    const wantSkin0 = mudTier ? mudVariant(built.tex0, mudTier as 1 | 2).tex : (pose.vampire && makeupTier) ? makeupVariant(built.tex0, makeupTier as 1 | 2).tex : pose.vampire ? vampireVariant(built.tex0).tex : built.tex0;
    const mt = mirTint ? new THREE.Color(mirTint) : null;
    built.root.traverse((o) => {
      if (mirTint) (o as THREE.Mesh).castShadow = false;
      const m = (o as THREE.Mesh).material as THREE.MeshLambertMaterial | THREE.MeshLambertMaterial[] | undefined;
      for (const x of m ? (Array.isArray(m) ? m : [m]) : []) {
        if (!x.emissive || x.userData.item) continue;
        // the vex's charging face
        if (built.hands.vexCharging && x.userData.slot === 0) { const want = charging ? built.hands.vexCharging : built.hands.vexBase; if (want && x.map !== want) { x.map = want; x.needsUpdate = true; } }
        else if (x.userData.slot === 0 && x.map !== wantSkin0) { x.map = wantSkin0; x.needsUpdate = true; }
        // the game's hurt overlay: the skin keeps its pixels, pulled toward red (not a flat red fill)
        x.emissive.setRGB(w + 0.07 * red, w, w); x.emissiveIntensity = 1;
        const base = (x.userData.baseColor ??= x.color.clone()) as THREE.Color;
        // sheep wool dyed (the wool slot multiplied by the dye colour)
        const dye = wool && x.userData.slot === built.hands.woolLayer ? wool : [1, 1, 1];
        const mR = mt ? mt.r : 1, mG = mt ? mt.g : 1, mB = mt ? mt.b : 1;
        x.color.setRGB(base.r * dye[0] * mR * (1 + 0.25 * red), base.g * dye[1] * mG * (1 - 0.55 * red), base.b * dye[2] * mB * (1 - 0.55 * red));
        const tr = opacity < 0.999;
        if (x.transparent !== tr) { x.transparent = tr; x.needsUpdate = true; }
        if (mirTint) x.depthWrite = false;
        x.opacity = opacity;
      }
    });
  });
  const bs = bs0, ls = life?.scale ?? 1;
  const sc: [number, number, number] = swell ? [bs * ls * swell[0], bs * ls * swell[1], bs * ls * swell[0]] : [bs * ls, bs * ls, bs * ls];
  const hip = 0.75, tp = root ? root.pitch : ((tilt?.[0] ?? 0) * Math.PI) / 180 + body.pitch, tr = root ? body.roll * 0.3 : ((tilt?.[1] ?? 0) * Math.PI) / 180 + body.roll;
  // knockback (mob-local x / z) into the world
  const [shx, shz] = life?.shove ?? [0, 0], cy = Math.cos(yawRad), sy = Math.sin(yawRad);
  const ox = shx * cy + shz * sy, oz = -shx * sy + shz * cy;
  const pos: [number, number, number] = root ? [root.hip[0], root.hip[1] - hip * bs * ls, root.hip[2]]
    : [at[0] + ox + Math.sin(yawRad) * body.fwd + cy * body.lat, at[1] + body.dy, at[2] + oz + Math.cos(yawRad) * body.fwd - sy * body.lat];
  const yawOut = root?.yaw ?? yawRad + body.yaw;
  // landing squash about the floor under the hips (throw, jump out of bed)
  const q = root?.squash ?? 0, sq: [number, number, number] = [1 + 0.1 * q, 1 - 0.18 * q, 1 + 0.1 * q];
  const sqAt: [number, number, number] = root ? [root.hip[0], root.floor, root.hip[2]] : [0, 0, 0];
  // (a chicken's peck / lunge tilts it forward about its front toes)
  const rear = rs.rear ?? (ck.tilt ? { pitch: ck.tilt, py: 0, pz: 0.12 } : { pitch: 0, py: 0, pz: 0 });
  const shown = life ? life.visible : true;
  // the name tag: above the banner on a captain, else the game's height + 0.5
  const far = ck.far;
  const tagY = rs.captain && built.hands.banner ? 3.7 * bs + 0.25 : root ? 0.9 : far && far.tagPx ? built.size.h * bs : built.size.h * bs + 0.5;
  const tagAt: [number, number, number] = root ? [root.hip[0], root.hip[1] + tagY, root.hip[2]] : [pos[0], pos[1] + tagY, pos[2]];
  const light = (pose.acts ?? []).some((a) => a.kind === "drink" || a.kind === "totem");
  // death roll about the body's side edge on the floor (so it lies ON the floor, not half through it)
  const side = life?.rollSide ?? -1, pivX = side * built.size.hw, rollZ = -side * (life?.roll ?? 0);
  // mc-chickenfall far read: the whole mob (and its tag) scaled about its centre so it is at least minPx tall on
  // screen, or moved to a screen point `dist` in front of the lens (the camera is posed earlier in the same commit)
  const { camera } = useThree();
  const farG = useRef<THREE.Group>(null);
  const farC = [pos[0], pos[1] + (built.size.h * bs * ls) / 2, pos[2]];
  useLayoutEffect(() => {
    const g = farG.current;
    if (!g) return;
    const pc = camera as THREE.PerspectiveCamera;
    if (!far || far.w <= 0 || !pc.isPerspectiveCamera) { g.position.set(0, 0, 0); g.scale.setScalar(1); return; }
    const C = new THREE.Vector3(...farC), cp = pc.position.clone(), q = pc.quaternion;
    const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(q), right = new THREE.Vector3(1, 0, 0).applyQuaternion(q), up = new THREE.Vector3(0, 1, 0).applyQuaternion(q);
    const th = Math.tan((pc.fov * Math.PI) / 360);
    let T = C, d = Math.max(0.5, C.clone().sub(cp).dot(fwd));
    if (far.screen) {
      d = far.dist;
      const nx = (2 * far.screen[0]) / 100 - 1, ny = 1 - (2 * far.screen[1]) / 100;
      T = cp.clone().addScaledVector(fwd, d).addScaledVector(right, nx * d * th * pc.aspect).addScaledVector(up, ny * d * th);
    }
    const wpp = (2 * d * th) / 1920, hh = built.size.h * bs * ls;
    const sc = Math.max(1, far.minPx > 0 ? (far.minPx * wpp) / hh : 1), w = Math.min(1, far.w);
    const s1 = 1 + (sc - 1) * w;
    // X -> s1 * X + P, with the centre landing on C + w (T - C)
    const P = C.clone().addScaledVector(T.clone().sub(C), w).sub(C.clone().multiplyScalar(s1));
    g.position.copy(P); g.scale.setScalar(s1); g.updateMatrixWorld();
  });
  // the ghost look (pale, see-through, front faces only)
  useLayoutEffect(() => { ghostLook(built.root, ck.ghost); });
  // mc-thunder R4: the charged swirl (scroll, pulse)
  useLayoutEffect(() => { syncThunder(built.thunder, pose.acts, frame, pose.age); });
  return (
    <group ref={farG}>
      <group position={sqAt} scale={sq}><group position={[-sqAt[0], -sqAt[1], -sqAt[2]]}>
        <group ref={outer} position={pos} rotation={[0, yawOut, 0]} scale={sc} visible={shown}>
          <group position={[0, rear.py, rear.pz]} rotation={[rear.pitch, 0, 0]}><group position={[0, -rear.py, -rear.pz]}>
            <group position={[pivX, 0, 0]} rotation={[0, 0, rollZ]}><group position={[-pivX, 0, 0]}>
              <group position={[0, hip, 0]} rotation={[tp, bank, tr]}><group position={[0, -hip, 0]}><group visible={!raid?.pov}><primitive object={built.root} /></group></group></group>
            </group></group>
          </group></group>
          {light && <pointLight position={[0, 1.75, 0.55]} color={rs.totem > rs.faceLight ? "#ffd75a" : "#a54cff"} intensity={2.6 * Math.max(rs.faceLight, rs.totem)} distance={3} decay={1.6} />}
        </group>
      </group></group>
      {life && life.puffs.length > 0 && (
        <group position={[at[0] + ox, at[1], at[2] + oz]} rotation={[0, yawRad, 0]} scale={bs}><Puffs puffs={life.puffs} /></group>
      )}
      {(rs.motes.length > 0 || i2.motes.length > 0) && (
        <group position={pos} rotation={[0, yawOut, 0]} scale={bs}><Puffs puffs={i2.motes.length ? [...rs.motes, ...i2.motes] : rs.motes} /></group>
      )}
      {rs.tag && shown && !raid?.pov && <NameTag text={rs.tag.text} size={rs.tag.size} opacity={Math.min(1, rs.tag.k)} at={tagAt}
        px={far && far.tagPx ? far.tagPx : undefined} gapPx={far && far.tagPx ? 8 : 0} />}
      {(() => {
        const bg = shown && !raid?.pov ? activeBadge(pose.acts, frame) : null;
        if (!bg) return null;
        return (
          <sprite position={[tagAt[0], tagAt[1] + (rs.tag ? 0.56 : 0.25), tagAt[2]]} scale={[0.45 * bg.pop, 0.45 * bg.pop, 1]} renderOrder={1120}>
            <spriteMaterial map={badgeTexture(bg.kind)} transparent depthTest={false} fog={false} toneMapped={false} />
          </sprite>
        );
      })()}
    </group>
  );
};
