// Pure Three.js bridge exposing ALL 26+ real framework mob models (+ player_slim), Java box-UVs,
// skin stacking, acts.ts articulated poses, raid.ts throw/bed roots, Blender-style per-bone pose
// overrides, bone hierarchy introspection, and real chest element atlas to tools/tester/tester.html.
// Zero React, zero Remotion, zero Mojang assets — bundled via `node tools/tester/build_rigs.mjs`.
import * as THREE from "three";
import { MOB_MODELS, modelFor, type Cube, type MobModel, type Part } from "../../src/minecraft/mobs/models";
import { geometryOf, skinMaterial } from "../../src/minecraft/mobs/boxMesh";
import { actOffsets, type Act, type ActOffsets } from "../../src/minecraft/mobs/acts";
import { headShakeYaw, zombieLurch } from "../../src/minecraft/mobs/villager";
import { raidState, poseRaid, lookAngles, type RootPose } from "../../src/minecraft/mobs/raid";
import { itw2State } from "../../src/minecraft/mobs/itw2";
import { chickState } from "../../src/minecraft/mobs/chick";
import { gaitAmt, VAN_RUN, VAN_WALK } from "../../src/minecraft/direction";
import { CHEST_ROT, CHEST_TEX, chestBottomElements, chestLidElements, type CElement } from "../../src/minecraft/geometry";

type Bend = { mid: THREE.Bone; low: THREE.Bone; at: number };

// Verified Java 1.21.10 entity texture paths for EVERY model in MOB_MODELS (+ player_slim).
export const MOB_TEX_MAP: Record<string, string> = {
  skeleton: "entity/skeleton/skeleton",
  wolf: "entity/wolf/wolf_tame",
  iron_golem: "entity/iron_golem/iron_golem",
  villager: "entity/villager/villager",
  player: "entity/player/wide/steve",
  player_slim: "entity/player/slim/alex",
  cow: "entity/cow/temperate_cow",
  pig: "entity/pig/temperate_pig",
  sheep: "entity/sheep/sheep",
  horse: "entity/horse/horse_brown",
  chicken: "entity/chicken/temperate_chicken",
  cat: "entity/cat/red",
  bat: "entity/bat",
  creeper: "entity/creeper/creeper",
  zombie: "entity/zombie/zombie",
  zombie_villager: "entity/zombie_villager/zombie_villager",
  witch: "entity/witch",
  pillager: "entity/illager/pillager",
  vindicator: "entity/illager/vindicator",
  evoker: "entity/illager/evoker",
  ravager: "entity/illager/ravager",
  vex: "entity/illager/vex",
  zombified_piglin: "entity/piglin/zombified_piglin",
  piglin: "entity/piglin/piglin",
  piglin_brute: "entity/piglin/piglin_brute",
  wandering_trader: "entity/wandering_trader",
  trader_llama: "entity/llama/creamy",
};

export interface MobCatalogEntry {
  id: string;
  mob: string;
  label: string;
  group: "People" | "Animals" | "Hostile" | "Illagers & Raids" | "Nether";
  tex: string;
  h: number;
  skin?: string;
  overlays?: string[];
}

export const MOB_CATALOG: MobCatalogEntry[] = [
  { id: "player_hero", mob: "player", label: "Player (Hero)", group: "People", tex: "entity/player/wide/server_hero", skin: "wide/server_hero", h: 1.8 },
  { id: "player_girl", mob: "player", label: "Player (Girl)", group: "People", tex: "entity/player/wide/itt_girl", skin: "wide/itt_girl", h: 1.8 },
  { id: "player_kid", mob: "player", label: "Player (Kid)", group: "People", tex: "entity/player/wide/itt_kid", skin: "wide/itt_kid", h: 1.45 },
  { id: "player_friend", mob: "player", label: "Player (Friend A)", group: "People", tex: "entity/player/wide/server_friend_a", skin: "wide/server_friend_a", h: 1.8 },
  { id: "player_bully", mob: "player", label: "Player (Bully)", group: "People", tex: "entity/player/wide/server_bully", skin: "wide/server_bully", h: 1.8 },
  { id: "player_steve", mob: "player", label: "Player (Wide Default)", group: "People", tex: "entity/player/wide/steve", h: 1.8 },
  { id: "player_slim", mob: "player", label: "Player (Slim Default)", group: "People", tex: "entity/player/slim/alex", h: 1.8 },
  { id: "villager", mob: "villager", label: "Villager (Plain)", group: "People", tex: "entity/villager/villager", h: 1.95 },
  { id: "villager_farmer", mob: "villager", label: "Villager (Farmer)", group: "People", tex: "entity/villager/villager", overlays: ["type/plains", "profession/farmer"], h: 1.95 },
  { id: "villager_librarian", mob: "villager", label: "Villager (Librarian)", group: "People", tex: "entity/villager/villager", overlays: ["type/plains", "profession/librarian"], h: 1.95 },
  { id: "wandering_trader", mob: "wandering_trader", label: "Wandering Trader", group: "People", tex: "entity/wandering_trader", h: 1.95 },
  { id: "iron_golem", mob: "iron_golem", label: "Iron Golem", group: "People", tex: "entity/iron_golem/iron_golem", h: 2.7 },
  { id: "wolf", mob: "wolf", label: "Wolf / Dog", group: "Animals", tex: "entity/wolf/wolf_tame", h: 0.85 },
  { id: "cat", mob: "cat", label: "Cat", group: "Animals", tex: "entity/cat/red", h: 0.7 },
  { id: "cow", mob: "cow", label: "Cow", group: "Animals", tex: "entity/cow/temperate_cow", h: 1.4 },
  { id: "pig", mob: "pig", label: "Pig", group: "Animals", tex: "entity/pig/temperate_pig", h: 0.9 },
  { id: "sheep", mob: "sheep", label: "Sheep", group: "Animals", tex: "entity/sheep/sheep", h: 1.3 },
  { id: "horse", mob: "horse", label: "Horse", group: "Animals", tex: "entity/horse/horse_brown", h: 1.6 },
  { id: "chicken", mob: "chicken", label: "Chicken", group: "Animals", tex: "entity/chicken/temperate_chicken", h: 0.7 },
  { id: "trader_llama", mob: "trader_llama", label: "Trader Llama", group: "Animals", tex: "entity/llama/creamy", h: 1.87 },
  { id: "bat", mob: "bat", label: "Bat", group: "Animals", tex: "entity/bat", h: 0.9 },
  { id: "skeleton", mob: "skeleton", label: "Skeleton", group: "Hostile", tex: "entity/skeleton/skeleton", h: 1.95 },
  { id: "zombie", mob: "zombie", label: "Zombie", group: "Hostile", tex: "entity/zombie/zombie", h: 1.95 },
  { id: "zombie_villager", mob: "zombie_villager", label: "Zombie Villager", group: "Hostile", tex: "entity/zombie_villager/zombie_villager", h: 1.95 },
  { id: "creeper", mob: "creeper", label: "Creeper", group: "Hostile", tex: "entity/creeper/creeper", h: 1.7 },
  { id: "witch", mob: "witch", label: "Witch", group: "Hostile", tex: "entity/witch", h: 1.95 },
  { id: "pillager", mob: "pillager", label: "Pillager", group: "Illagers & Raids", tex: "entity/illager/pillager", h: 1.95 },
  { id: "vindicator", mob: "vindicator", label: "Vindicator", group: "Illagers & Raids", tex: "entity/illager/vindicator", h: 1.95 },
  { id: "evoker", mob: "evoker", label: "Evoker", group: "Illagers & Raids", tex: "entity/illager/evoker", h: 1.95 },
  { id: "ravager", mob: "ravager", label: "Ravager", group: "Illagers & Raids", tex: "entity/illager/ravager", h: 2.2 },
  { id: "vex", mob: "vex", label: "Vex", group: "Illagers & Raids", tex: "entity/illager/vex", h: 0.8 },
  { id: "piglin", mob: "piglin", label: "Piglin", group: "Nether", tex: "entity/piglin/piglin", h: 1.95 },
  { id: "piglin_brute", mob: "piglin_brute", label: "Piglin Brute", group: "Nether", tex: "entity/piglin/piglin_brute", h: 1.95 },
  { id: "zombified_piglin", mob: "zombified_piglin", label: "Zombified Piglin", group: "Nether", tex: "entity/piglin/zombified_piglin", h: 1.95 },
];

const clamp = (v: number, m: number) => Math.max(-m, Math.min(m, v));
const isZombie = (m: MobModel) =>
  m.defaultTexture === "entity/zombie/zombie" || m.defaultTexture === "entity/zombie/zombified_piglin";

const feetOffsetPx = (model: MobModel): number => {
  if (model.feet !== undefined) return model.feet;
  let maxY = 0;
  const walk = (p: Part, ox: number, oy: number) => {
    const py = oy + (p.at?.[1] ?? 0);
    for (const c of p.cubes) maxY = Math.max(maxY, py + c.o[1] + c.s[1]);
    for (const k of p.kids ?? []) walk(k, ox + (p.at?.[0] ?? 0), py);
  };
  for (const p of model.parts) walk(p, 0, 0);
  return maxY || 24;
};

export const stackSkins = (texs: THREE.Texture[]): THREE.Texture => {
  if (texs.length === 1) return texs[0];
  const valid = texs.filter((t) => t?.image && (t.image as HTMLImageElement).width > 0);
  if (!valid.length) return texs[0];
  if (valid.length === 1) return valid[0];
  const imgs = valid.map((t) => t.image as HTMLImageElement);
  const cv = document.createElement("canvas");
  cv.width = imgs[0].width;
  cv.height = imgs[0].height;
  const g = cv.getContext("2d")!;
  g.imageSmoothingEnabled = false;
  for (const im of imgs) g.drawImage(im, 0, 0, cv.width, cv.height);
  const t = new THREE.CanvasTexture(cv);
  t.magFilter = THREE.NearestFilter;
  t.minFilter = THREE.NearestFilter;
  t.generateMipmaps = false;
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

export interface BuiltMcMob {
  root: THREE.Group;
  modelRoot: THREE.Group;
  parts: Map<string, THREE.Group>;
  boneLinks: Array<{ parent: string | null; child: string }>;
  feetPx: number;
}

export const buildMcMob = (model: MobModel, slotTex: THREE.Texture[], slotTint: (string | undefined)[] = []): BuiltMcMob => {
  const parts = new Map<string, THREE.Group>();
  const boneLinks: Array<{ parent: string | null; child: string }> = [];
  const build = (p: Part, parentName: string | null): THREE.Group => {
    const grp = new THREE.Group();
    grp.name = p.name;
    grp.userData.boneName = p.name;
    if (p.at) grp.position.set(...p.at);
    grp.rotation.set(p.rot?.[0] ?? 0, p.rot?.[1] ?? 0, p.rot?.[2] ?? 0, "ZYX");
    grp.userData.base = grp.rotation.clone();
    grp.userData.basePos = grp.position.clone();
    boneLinks.push({ parent: parentName, child: p.name });
    const bySlot = new Map<number, Cube[]>();
    for (const cu of p.cubes) bySlot.set(cu.layer ?? 0, [...(bySlot.get(cu.layer ?? 0) ?? []), cu]);
    let skeleton: THREE.Skeleton | null = null;
    if (p.bend !== undefined) {
      const root = new THREE.Bone(), mid = new THREE.Bone(), low = new THREE.Bone();
      mid.position.y = p.bend;
      low.position.y = p.bend;
      root.add(mid);
      root.add(low);
      grp.add(root);
      const inv = new THREE.Matrix4().makeTranslation(0, -p.bend, 0);
      skeleton = new THREE.Skeleton([root, mid, low], [new THREE.Matrix4(), inv, inv.clone()]);
      grp.userData.bend = { mid, low, at: p.bend } satisfies Bend;
    }
    if (model.rig === "humanoid" && p.name === model.head && p.cubes.some((c) => c.g) && p.cubes.some((c) => !c.g)) {
      for (const [slot, cubes] of bySlot) bySlot.set(slot, cubes.filter((c) => !c.g));
      grp.add(build({ name: `${p.name}_hat`, cubes: p.cubes.filter((c) => c.g) }, p.name));
    }
    for (const [slot, cubes] of bySlot) {
      if (!cubes.length) continue;
      const tex = slotTex[slot] ?? slotTex[0];
      if (!tex) continue;
      const geo = geometryOf(cubes, model.tex[0], model.tex[1], p.bend);
      const mat = skinMaterial(tex, slotTint[slot]);
      let mesh: THREE.Mesh;
      if (skeleton) {
        const sm = new THREE.SkinnedMesh(geo, mat);
        sm.bind(skeleton, new THREE.Matrix4());
        sm.frustumCulled = false;
        mesh = sm;
      } else {
        mesh = new THREE.Mesh(geo, mat);
      }
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      mesh.userData.boneName = p.name;
      grp.add(mesh);
    }
    for (const k of p.kids ?? []) grp.add(build(k, p.name));
    parts.set(p.name, grp);
    return grp;
  };
  const modelRoot = new THREE.Group();
  const feetPx = feetOffsetPx(model);
  modelRoot.position.y = feetPx / 16;
  modelRoot.rotation.x = Math.PI;
  modelRoot.scale.setScalar(1 / 16);
  for (const p of model.parts) modelRoot.add(build(p, null));
  const outer = new THREE.Group();
  outer.add(modelRoot);
  return { root: outer, modelRoot, parts, boneLinks, feetPx };
};

const QUAD_NO: readonly string[] = [
  "wave", "point", "reach", "punch", "place", "knock", "press", "lift", "present", "carry", "careTap",
  "frame", "hipsHands", "armsCrossed", "headGrab", "throw", "give", "handoff", "pocket", "wipe", "chalk",
  "sit", "sitTap", "fallBack",
];

const mobActs = (
  model: MobModel,
  parts: Map<string, THREE.Group>,
  at: THREE.Vector3,
  yawRad: number,
  acts: Act[] | undefined,
  frame: number,
): ActOffsets | null => {
  if (!acts?.length) return null;
  if (model.rig === "humanoid") {
    return actOffsets(acts, frame, at, yawRad, parts.get("right_arm")?.position.y ?? 2, isZombie(model));
  }
  if (model.rig === "quadruped" || model.rig === "cat" || model.rig === "horse" || model.rig === "creeper") {
    const filtered = acts.filter((a) => !QUAD_NO.includes(a.kind as never));
    if (!filtered.length) return null;
    const o = actOffsets(filtered, frame, at, yawRad, 2, false);
    if (!o) return null;
    o.r = [0, 0, 0]; o.l = [0, 0, 0]; o.rW = 0; o.lW = 0; o.rE = 0; o.lE = 0;
    o.rLeg = [0, 0, 0]; o.lLeg = [0, 0, 0]; o.rKn = 0; o.lKn = 0; o.legW = 0;
    o.digits = { rThumb: 0, lThumb: 0, rFinger: 0, lFinger: 0 };
    o.sneak = 0;
    return o;
  }
  return null;
};

const ownFrame = (root: RootPose, s: number, yaw: number, roll = 0, bank = 0) => {
  const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(root.pitch, yaw, roll + bank, "YXZ"));
  const inv = q.clone().invert();
  const pivot = new THREE.Vector3(...root.hip);
  const foot = pivot.clone().add(new THREE.Vector3(0, -0.75 * s, 0).applyQuaternion(q));
  return {
    q,
    feet: foot,
    yaw,
    up: (v: THREE.Vector3) => v.clone().sub(pivot).applyQuaternion(inv).add(new THREE.Vector3(0, 0.75 * s, 0)).applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw).add(foot),
  };
};

export interface TesterPoseInput {
  at: [number, number, number];
  facing: number;
  scale?: number;
  look?: [number, number, number] | null;
  action: "idle" | "walk" | "run";
  /** Optional distance-driven walk cycle phase (radians) for zero-slip Digital Puppetry A->B walks. */
  walkPhase?: number;
  /** Optional continuous swing amplitude (0..VAN_RUN) proportional to travel speed. */
  walkAmt?: number;
  aim?: number;
  acts?: Act[];
  frame: number;
  age: number;
  seed: number;
  /** Blender-style per-bone additive Euler overrides in degrees `[rx, ry, rz]`. */
  boneOffsets?: Record<string, [number, number, number]> | null;
}

export const poseMcMob = (model: MobModel, rigObj: BuiltMcMob, p: TesterPoseInput) => {
  const { root, modelRoot, parts, feetPx } = rigObj;
  const atV = new THREE.Vector3(...p.at);
  const yawRad = (-p.facing * Math.PI) / 180;
  const scale = (model.scale ?? 1) * (p.scale ?? 1);
  const frame = p.frame;
  const age = p.age;
  const seed = p.seed;

  for (const g of parts.values()) {
    g.rotation.copy(g.userData.base as THREE.Euler);
    if (g.userData.basePos) g.position.copy(g.userData.basePos as THREE.Vector3);
    g.scale.set(1, 1, 1);
    const b = g.userData.bend as Bend | undefined;
    if (b) { b.mid.rotation.x = 0; b.low.rotation.x = 0; b.mid.rotation.z = 0; b.low.rotation.z = 0; }
  }

  const ac = mobActs(model, parts, atV, yawRad, p.acts, frame);
  const rs = raidState(model, p.acts, frame, age, seed, p.at, yawRad, scale, undefined);
  const i2 = itw2State(p.acts, frame, scale);
  const ck = chickState(
    p.acts,
    frame,
    p.at,
    yawRad,
    scale,
    seed,
    model.rig === "humanoid",
    model.rig === "humanoid" ? 1.62 : (feetPx / 16) * 0.85,
  );
  const rp = rs.root ?? i2.root ?? ck.root;
  const body = { dy: 0, pitch: 0, roll: 0, yaw: 0, fwd: 0, lat: 0, ...(ac?.body ?? {}) };
  if (model.rig !== "humanoid") body.dy = Math.max(-0.08, body.dy);
  body.yaw += ck.yaw;
  body.fwd += ck.fwd * scale;
  const hasWalkAmt = p.walkAmt !== undefined;
  const walk = p.action === "walk" || p.action === "run" || (hasWalkAmt && p.walkAmt! > 0.01);
  const run = p.action === "run";
  const amt = hasWalkAmt ? p.walkAmt! : run ? VAN_RUN : walk ? VAN_WALK : 0;
  const moveBlend = Math.min(1, amt / Math.max(0.01, VAN_WALK));
  if (run && model.rig === "humanoid") {
    const ph = p.walkPhase !== undefined ? p.walkPhase : age * 0.85 * 0.6662;
    body.pitch += 0.22 * moveBlend;
    body.dy += 0.05 * Math.abs(Math.sin(ph)) * moveBlend;
    body.roll += 0.04 * Math.sin(ph) * moveBlend;
  } else if (moveBlend < 0.99) {
    const ib = 1 - moveBlend;
    body.roll += Math.sin(age * 0.055 + seed) * 0.02 * ib;
    body.dy += Math.sin(age * 0.14 + seed) * 0.01 * ib;
    body.pitch += Math.sin(age * 0.11 + seed + 1) * 0.012 * ib;
  }
  body.dy += rs.body.dy; body.pitch += rs.body.pitch; body.roll += rs.body.roll; body.yaw += rs.body.yaw; body.fwd += rs.body.fwd;

  const own = rp?.own ? ownFrame(rp, scale, rp.yaw ?? yawRad + body.yaw, body.roll * 0.3) : null;
  const ls = run ? age * 0.85 : walk ? age * 0.55 : 0;
  const phaseAng = p.walkPhase !== undefined ? p.walkPhase : ls * 0.6662;
  const swing = Math.cos(phaseAng), anti = Math.cos(phaseAng + Math.PI);
  const sw = Math.sin(phaseAng), walkK = amt / 0.42;
  const lean = rp ? -rp.legRel : body.pitch;
  const zombie = isZombie(model);
  const rx = (n: string, v: number) => { const g = parts.get(n); if (g) g.rotation.x += v; };
  const ry = (n: string, v: number) => { const g = parts.get(n); if (g) g.rotation.y += v; };
  const rz = (n: string, v: number) => { const g = parts.get(n); if (g) g.rotation.z += v; };
  const bend = (n: string, v: number) => { const b = parts.get(n)?.userData.bend as Bend | undefined; if (b) { b.mid.rotation.x = v / 2; b.low.rotation.x = v; } };

  if (model.rig === "quadruped" || model.rig === "cat" || model.rig === "creeper" || model.rig === "horse" || model.rig === "ravager") {
    rx("right_hind_leg", swing * 1.4 * amt); rx("left_hind_leg", anti * 1.4 * amt);
    rx("right_front_leg", anti * 1.4 * amt); rx("left_front_leg", swing * 1.4 * amt);
  }
  if (model.rig === "humanoid" || model.rig === "villager" || model.rig === "illager") {
    const legK = 1 - (ac?.legW ?? 0), vk = model.rig !== "humanoid" ? (model.legSwing ?? 0.5) : 1;
    rx("right_leg", swing * 1.4 * amt * vk * legK - lean); rx("left_leg", anti * 1.4 * amt * vk * legK - lean);
    if (ac) {
      rx("right_leg", ac.rLeg[0]); ry("right_leg", ac.rLeg[1]); rz("right_leg", ac.rLeg[2]);
      rx("left_leg", ac.lLeg[0]); ry("left_leg", ac.lLeg[1]); rz("left_leg", ac.lLeg[2]);
    }
    bend("right_leg", (0.04 + 0.8 * walkK * Math.max(0, sw)) * legK + (ac?.rKn ?? 0));
    bend("left_leg", (0.04 + 0.8 * walkK * Math.max(0, -sw)) * legK + (ac?.lKn ?? 0));
  }
  if (model.rig === "humanoid") {
    const bobZ = Math.cos(age * 0.09) * 0.05 + 0.05, bobX = Math.sin(age * 0.067) * 0.05;
    if (zombie) {
      rx("right_arm", -1.45 + bobX + (ac?.r[0] ?? 0)); rx("left_arm", -1.45 - bobX + (ac?.l[0] ?? 0));
      ry("right_arm", ac?.r[1] ?? 0); ry("left_arm", ac?.l[1] ?? 0);
      rz("right_arm", bobZ + (ac?.r[2] ?? 0)); rz("left_arm", -bobZ + (ac?.l[2] ?? 0));
      bend("right_arm", -0.05); bend("left_arm", -0.05);
    } else {
      const k = p.aim ?? 0;
      const rK = 1 - Math.min(1, ac?.rW ?? 0), lK = 1 - Math.min(1, ac?.lW ?? 0);
      const pump = run ? 1.25 : 1;
      rx("right_arm", ((anti * amt * pump + bobX) * (1 - k) - 1.5 * k) * rK);
      rx("left_arm", ((swing * amt * pump - bobX) * (1 - k) - 1.5 * k) * lK);
      ry("right_arm", -0.1 * k * rK); ry("left_arm", 0.5 * k * lK);
      rz("right_arm", bobZ * (0.4 + 0.6 * rK)); rz("left_arm", -bobZ * (0.4 + 0.6 * lK));
      const runE = run ? -0.75 : 0, wE = run ? 0.25 : 0.5;
      bend("right_arm", (-0.14 + runE - 0.05 * Math.sin(age * 0.067 + seed) - wE * walkK * Math.max(0, -anti)) * (1 - k) * rK + (ac?.rE ?? 0));
      bend("left_arm", (-0.14 + runE - 0.05 * Math.sin(age * 0.061 + seed * 1.3) - wE * walkK * Math.max(0, -swing)) * (1 - k) * lK + (ac?.lE ?? 0));
      if (ac) {
        rx("right_arm", ac.r[0]); ry("right_arm", ac.r[1]); rz("right_arm", ac.r[2]);
        rx("left_arm", ac.l[0]); ry("left_arm", ac.l[1]); rz("left_arm", ac.l[2]);
      }
    }
  }
  const head = parts.get(model.head);
  if (head) {
    head.rotation.order = "YXZ";
    let hy = Math.sin(age * 0.021 + seed) * 0.05;
    let hx = Math.sin(age * 0.033 + seed * 2) * 0.04;
    if (p.look) {
      const lookV = own ? own.up(new THREE.Vector3(...p.look)) : new THREE.Vector3(...p.look);
      const base = model.parts.find((pt) => pt.name === model.head)?.at ?? [0, 0, 0];
      const eyeH = model.defaultTexture.startsWith("entity/iron_golem") ? 2.3 : 1.5;
      const eye = new THREE.Vector3(base[0] / 16, eyeH - base[1] / 16, -base[2] / 16)
        .applyAxisAngle(new THREE.Vector3(0, 1, 0), own?.yaw ?? yawRad)
        .add(own?.feet ?? atV);
      const d = lookV.sub(eye).applyAxisAngle(new THREE.Vector3(0, 1, 0), -(own?.yaw ?? yawRad));
      hy = Math.atan2(d.x, d.z);
      hx = -Math.atan2(d.y, Math.hypot(d.x, d.z));
    }
    if (ac?.look) { hy += (ac.look.yaw - hy) * ac.look.w; hx += (ac.look.pitch - hx) * ac.look.w; }
    hy = clamp(hy + (ac?.head[0] ?? 0), 1.25);
    hx = clamp(hx + (ac?.head[1] ?? 0), 0.8);
    head.rotation.y += -hy;
    head.rotation.x += hx;
    if (ac?.headRoll) head.rotation.z += ac.headRoll;
    head.rotation.y += headShakeYaw(p.acts, frame);
    if (model.defaultTexture === "entity/zombie_villager/zombie_villager") {
      const [rl, pt] = zombieLurch(age, p.action !== "idle");
      head.rotation.z += rl; head.rotation.x += pt;
    }
    if (rs.look && rs.look.w > 0) {
      const base = model.parts.find((pt) => pt.name === model.head)?.at ?? [0, 0, 0];
      const eye = new THREE.Vector3(base[0] / 16, 1.5 - base[1] / 16, -base[2] / 16).applyAxisAngle(new THREE.Vector3(0, 1, 0), own?.yaw ?? yawRad).add(own?.feet ?? atV);
      const [ty, tp] = lookAngles(eye, own?.yaw ?? yawRad + body.yaw, rs.look.at);
      head.rotation.y += -clamp(ty, 1.1) * rs.look.w * 0.5;
      head.rotation.x += clamp(tp, 0.7) * rs.look.w * 0.5;
    }
  }
  const sneak = model.rig === "humanoid" ? Math.min(1, Math.max(0, ac?.sneak ?? 0)) : 0;
  if (sneak > 0.001) {
    const bdy = parts.get("body"), rl = parts.get("right_leg"), ll = parts.get("left_leg");
    const ra = parts.get("right_arm"), la = parts.get("left_arm");
    if (bdy) { bdy.position.y += 2.8 * sneak; bdy.position.z -= 1.0 * sneak; bdy.rotation.x += 0.52 * sneak; }
    if (rl) rl.position.z += 4.2 * sneak;
    if (ll) ll.position.z += 4.2 * sneak;
    if (ra) { ra.position.y += 2.8 * sneak; ra.position.z -= 1.0 * sneak; ra.rotation.x -= 0.35 * sneak; }
    if (la) { la.position.y += 2.8 * sneak; la.position.z -= 1.0 * sneak; la.rotation.x -= 0.35 * sneak; }
    if (head) { head.position.y += 3.2 * sneak; head.position.z -= 1.2 * sneak; }
  }
  if (model.idle === "wolf") {
    const tail = parts.get("tail"), hd = parts.get("head"), er = parts.get("ear_r"), el = parts.get("ear_l");
    if (tail) tail.rotation.y += Math.sin(age * (walk ? 0.55 : 0.34) + seed) * (walk ? 0.55 : 0.42);
    if (hd) { hd.rotation.y += Math.sin(age * 0.045 + seed * 1.3) * 0.12; hd.rotation.x += Math.sin(age * 0.07 + seed) * 0.045; }
    const u = (age + Math.abs(seed) * 37) % 120, twitch = u < 7 ? Math.sin((u / 7) * Math.PI) * 0.28 : 0;
    if (er) er.rotation.x += twitch;
    if (el) el.rotation.x += twitch * 0.8;
  }
  if (model.idle === "cat") {
    const t1 = parts.get("tail1"), t2 = parts.get("tail2");
    if (t1) { t1.rotation.x += 0.42 + 0.1 * Math.sin(age * 0.06 + seed); t1.rotation.y += 0.3 * Math.sin(age * 0.055 + seed * 1.7); }
    if (t2) t2.rotation.x += -0.2 + 0.16 * Math.sin(age * 0.07 + 1.2 + seed);
  }
  if (model.idle === "bat") {
    const flap = Math.cos(age * 1.0 + seed);
    const rw = parts.get("right_wing"), lw = parts.get("left_wing");
    if (rw) rw.rotation.y += flap * 0.85;
    if (lw) lw.rotation.y -= flap * 0.85;
  }
  if (model.idle === "chicken") {
    const rw = parts.get("right_wing"), lw = parts.get("left_wing");
    const flap = walk ? 0.25 + 0.25 * Math.sin(age * 0.9) : 0.06 * Math.sin(age * 0.2 + seed);
    if (rw) rw.rotation.z += flap;
    if (lw) lw.rotation.z -= flap;
  }
  poseRaid(model, parts, rs, age, seed, p.action);

  // Blender-style additive bone overrides (degrees -> radians) applied on top of procedural animation
  if (p.boneOffsets) {
    const D2R = Math.PI / 180;
    for (const [bName, deg] of Object.entries(p.boneOffsets)) {
      const part = parts.get(bName);
      if (part && Array.isArray(deg) && deg.length === 3) {
        part.rotation.x += (deg[0] || 0) * D2R;
        part.rotation.y += (deg[1] || 0) * D2R;
        part.rotation.z += (deg[2] || 0) * D2R;
      }
    }
  }

  if (rp) {
    root.position.set(rp.hip[0], rp.hip[1], rp.hip[2]);
    root.rotation.order = "YXZ";
    root.rotation.set(rp.pitch, rp.yaw ?? yawRad + body.yaw, body.roll * 0.3);
    root.scale.setScalar(scale);
    modelRoot.position.set(0, feetPx / 16 - 0.75, 0);
  } else {
    const fwdX = Math.sin(yawRad) * body.fwd + Math.cos(yawRad) * (body.lat ?? 0);
    const fwdZ = Math.cos(yawRad) * body.fwd - Math.sin(yawRad) * (body.lat ?? 0);
    root.position.set(p.at[0] + fwdX, p.at[1] + body.dy, p.at[2] + fwdZ);
    root.rotation.order = "YXZ";
    root.rotation.set(body.pitch, yawRad + body.yaw, body.roll);
    root.scale.setScalar(scale);
    modelRoot.position.set(0, feetPx / 16, 0);
  }
  if (rp && head && rp.lie > 0) {
    const hb = head.userData.base as THREE.Euler | undefined;
    if (hb) {
      const d = 1 - 0.75 * rp.lie;
      head.rotation.y = hb.y + (head.rotation.y - hb.y) * d;
      head.rotation.x = hb.x + (head.rotation.x - hb.x) * d;
    }
  }
};

const buildElementsGroup = (els: CElement[], tex: THREE.Texture) => {
  const grp = new THREE.Group();
  const faceDefs: { side: keyof CElement["faces"]; n: [number, number, number]; corners: (x0: number, y0: number, z0: number, x1: number, y1: number, z1: number) => [number, number, number][] }[] = [
    { side: "south", n: [0, 0, 1],  corners: (x0, y0, _z0, x1, y1, z1) => [[x0, y1, z1], [x1, y1, z1], [x1, y0, z1], [x0, y0, z1]] },
    { side: "north", n: [0, 0, -1], corners: (x0, y0, z0, x1, y1) => [[x1, y1, z0], [x0, y1, z0], [x0, y0, z0], [x1, y0, z0]] },
    { side: "east",  n: [1, 0, 0],  corners: (_x0, y0, z0, x1, y1, z1) => [[x1, y1, z1], [x1, y1, z0], [x1, y0, z0], [x1, y0, z1]] },
    { side: "west",  n: [-1, 0, 0], corners: (x0, y0, z0, _x1, y1, z1) => [[x0, y1, z0], [x0, y1, z1], [x0, y0, z1], [x0, y0, z0]] },
    { side: "up",    n: [0, 1, 0],  corners: (x0, _y0, z0, x1, y1, z1) => [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]] },
    { side: "down",  n: [0, -1, 0], corners: (x0, y0, z0, x1, _y1, z1) => [[x0, y0, z1], [x1, y0, z1], [x1, y0, z0], [x0, y0, z0]] },
  ];
  const pos: number[] = [], nrm: number[] = [], uvs: number[] = [];
  for (const el of els) {
    const [x0, y0, z0] = el.from.map((v) => v / 16 - 0.5);
    const [x1, y1, z1] = el.to.map((v) => v / 16 - 0.5);
    for (const fd of faceDefs) {
      const f = el.faces[fd.side];
      if (!f) continue;
      const pts = fd.corners(x0, y0 + 0.5, z0, x1, y1 + 0.5, z1);
      const [u0, v0, u1, v1] = f.uv ?? [0, 0, 16, 16];
      const fuv: [number, number][] = [
        [u0 / 16, 1 - v0 / 16],
        [u1 / 16, 1 - v0 / 16],
        [u1 / 16, 1 - v1 / 16],
        [u0 / 16, 1 - v1 / 16],
      ];
      for (const i of [0, 3, 2, 0, 2, 1]) {
        pos.push(...pts[i]);
        nrm.push(...fd.n);
        uvs.push(fuv[i][0], fuv[i][1]);
      }
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute("normal", new THREE.Float32BufferAttribute(nrm, 3));
  geo.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
  const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: tex, alphaTest: 0.1, side: THREE.DoubleSide }));
  m.castShadow = true;
  m.receiveShadow = true;
  grp.add(m);
  return grp;
};

export const buildMcChest = (tex: THREE.Texture) => {
  const root = new THREE.Group();
  const base = buildElementsGroup(chestBottomElements(CHEST_TEX), tex);
  const lidMesh = buildElementsGroup(chestLidElements(CHEST_TEX), tex);
  const lidPivot = new THREE.Group();
  lidPivot.position.set(0, 9 / 16, -7 / 16);
  lidMesh.position.set(0, -9 / 16, 7 / 16);
  lidPivot.add(lidMesh);
  root.add(base, lidPivot);
  return { root, lidPivot };
};

(window as unknown as Record<string, unknown>).__MC_RIGS__ = {
  MOB_MODELS,
  MOB_TEX_MAP,
  MOB_CATALOG,
  modelFor,
  buildMcMob,
  stackSkins,
  poseMcMob,
  buildMcChest,
  CHEST_ROT,
};
