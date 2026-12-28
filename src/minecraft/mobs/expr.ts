// 16 authentic Minecraft 8x8 skin-pixel facial expressions + elastic expression-change head bounce.
// Every expression auto-samples the character's REAL skin tone `(11, 12)` and eye row (`y=11` vs `y=12`),
// preserves hair/bangs/sideburns untouched, clears any baked smile before drawing, and uses hard 1x1 pixels
// (`NearestFilter`) so faces always stay 100% Minecraft-native (no round cartoon ovals or AI smudges).
import * as THREE from "three";
import type { Act } from "./acts";
import type { MobModel } from "./models";

export type MobExpr =
  | "neutral" | "happy" | "excited" | "sad" | "cry" | "happy_tears"
  | "shock" | "worried" | "angry" | "determined" | "scared" | "confused"
  | "smirk" | "blink" | "squint" | "sleep";

export const ALL_MOB_EXPRS: MobExpr[] = [
  "neutral", "happy", "excited", "sad", "cry", "happy_tears",
  "shock", "worried", "angry", "determined", "scared", "confused",
  "smirk", "blink", "squint", "sleep",
];

const EXPR_ALIASES: Record<string, MobExpr> = {
  neutral: "neutral",
  happy: "happy", grin: "happy", smile: "happy", smile_closed: "happy", joy: "happy", relief: "happy", relief_open: "happy", wink: "happy",
  excited: "excited", laugh: "excited", biggrin: "excited", aha: "excited", idea: "excited", awe: "excited",
  sad: "sad",
  cry: "cry", sob: "cry", weeping: "cry",
  happy_tears: "happy_tears", cry_happy: "happy_tears", tears_of_joy: "happy_tears",
  shock: "shock", gasp: "shock", terror: "shock", dazed: "shock",
  worried: "worried", nervous: "worried", pained: "worried", sheepish: "worried",
  angry: "angry", furious: "angry", disgust: "angry",
  determined: "determined", stern: "determined", focused: "determined",
  scared: "scared", fear: "scared",
  confused: "confused", skeptic: "confused", suspicious: "confused",
  smirk: "smirk", smug: "smirk", slygrin: "smirk",
  blink: "blink",
  squint: "squint",
  sleep: "sleep", asleep: "sleep", closed: "sleep",
};

export function normalizeMobExpr(raw?: string): MobExpr | null {
  if (!raw) return "neutral";
  return EXPR_ALIASES[raw] ?? null;
}

export const EXPR_POP_SEC = 0.38;

const lerp = (a: number, b: number, u: number) => a + (b - a) * u;

/** Crisp Minecraft Machinima elastic head bounce (0.38s) played on every expression change. */
export function exprBounceScale(ageSec: number): [number, number] {
  if (ageSec < 0 || ageSec >= EXPR_POP_SEC) return [1, 1];
  if (ageSec < 0.08) {
    const u = ageSec / 0.08;
    return [lerp(1.0, 1.14, u), lerp(1.0, 0.86, u)];
  }
  if (ageSec < 0.20) {
    const u = (ageSec - 0.08) / 0.12;
    return [lerp(1.14, 0.92, u), lerp(0.86, 1.10, u)];
  }
  if (ageSec < 0.30) {
    const u = (ageSec - 0.20) / 0.10;
    return [lerp(0.92, 1.03, u), lerp(1.10, 0.97, u)];
  }
  const u = (ageSec - 0.30) / 0.08;
  return [lerp(1.03, 1.0, u), lerp(0.97, 1.0, u)];
}

/** Deterministic active expression + last bounce trigger frame from `acts` sorted by `f`. */
export function mobExprState(acts: Act[] | undefined, frame: number, fps = 30): { expr: MobExpr; bounce: [number, number] } {
  if (!acts?.length) return { expr: "neutral", bounce: [1, 1] };
  const sorted = acts
    .filter((a) => a.kind === "expr" || ((a.kind === "doubleTake" || a.kind === "headGrab" || a.kind === "idea") && a.bounce !== false))
    .sort((a, b) => a.f - b.f);

  let expr: MobExpr = "neutral";
  let popF = -9999;

  for (const a of sorted) {
    if (a.f > frame) break;
    if (a.kind === "expr") {
      const nextRaw = normalizeMobExpr(a.expr) ?? "neutral";
      const nextExpr: MobExpr = a.len !== undefined && frame >= a.f + a.len ? "neutral" : nextRaw;
      if (a.bounce !== false && nextRaw !== expr) {
        popF = a.f;
      }
      if (a.len !== undefined && frame >= a.f + a.len && nextExpr === "neutral" && expr !== "neutral") {
        popF = a.f + a.len;
      }
      expr = nextExpr;
    } else if (frame - a.f < EXPR_POP_SEC * fps) {
      if (a.f - popF > 4) popF = a.f;
    }
  }
  return { expr, bounce: exprBounceScale((frame - popF) / fps) };
}

function _rgbToHex(r: number, g: number, b: number): string {
  return `#${((1 << 24) + (r << 16) + (g << 8) + b).toString(16).slice(1)}`;
}

function _shadeHex(hex: string, factor: number): string {
  const m = hex.match(/^#([0-9a-f]{6})$/i);
  if (!m) return "#c79a72";
  const v = parseInt(m[1], 16);
  const r = Math.max(0, Math.min(255, Math.round(((v >> 16) & 255) * factor)));
  const g = Math.max(0, Math.min(255, Math.round(((v >> 8) & 255) * factor)));
  const b = Math.max(0, Math.min(255, Math.round((v & 255) * factor)));
  return _rgbToHex(r, g, b);
}

/** Sample face skin color `(11, 12)` and auto-detect eye row (`3` = row 11, `4` = row 12). */
export const sampleSkinHex = (tex?: THREE.Texture): string => {
  const img = tex?.image as HTMLImageElement | HTMLCanvasElement | undefined;
  if (!img || !("width" in img) || !img.width) return "#efc79e";
  try {
    const c = document.createElement("canvas");
    c.width = img.width;
    c.height = img.height;
    const g = c.getContext("2d");
    if (!g) return "#efc79e";
    g.drawImage(img, 0, 0);
    const sx = Math.min(img.width - 1, Math.round((11 / 64) * img.width));
    const sy = Math.min(img.height - 1, Math.round((12 / 64) * img.height));
    const d = g.getImageData(sx, sy, 1, 1).data;
    if (d[3] < 200) return "#efc79e";
    return _rgbToHex(d[0], d[1], d[2]);
  } catch {
    return "#efc79e";
  }
};

function sampleFaceLayout(tex?: THREE.Texture): { skinHex: string; eyeY: number; pupilHex: string; hairHex: string; ok: boolean } {
  const img = tex?.image as HTMLImageElement | HTMLCanvasElement | undefined;
  const fallback = { skinHex: "#efc79e", eyeY: 3, pupilHex: "#181412", hairHex: "#542d14", ok: false };
  if (!img || !("width" in img) || !img.width) return fallback;
  if (img instanceof HTMLImageElement && (!img.complete || img.naturalWidth === 0)) return fallback;
  try {
    const c = document.createElement("canvas");
    c.width = img.width;
    c.height = img.height;
    const g = c.getContext("2d");
    if (!g) return fallback;
    g.drawImage(img, 0, 0);
    const k = img.width / 64;
    const px = (x: number, y: number) => g.getImageData(Math.min(img.width - 1, Math.round(x * k)), Math.min(img.height - 1, Math.round(y * k)), 1, 1).data;
    // Sample mid-cheek skin `(11, 12)` and `(12, 12)` — never overwrites dark skin with peach fallback!
    const skinD = px(11, 12);
    const skinHex = skinD[3] >= 200 ? _rgbToHex(skinD[0], skinD[1], skinD[2]) : "#efc79e";
    const hairD = px(10, 8);
    const hairHex = hairD[3] >= 200 ? _rgbToHex(hairD[0], hairD[1], hairD[2]) : "#542d14";
    const lum = (d: Uint8ClampedArray) => (d[0] + d[1] + d[2]) / 3;
    const w11 = (lum(px(9, 11)) > 225 ? 1 : 0) + (lum(px(14, 11)) > 225 ? 1 : 0);
    const w12 = (lum(px(9, 12)) > 225 ? 1 : 0) + (lum(px(14, 12)) > 225 ? 1 : 0);
    const eyeY = w12 > w11 ? 4 : 3;
    const pd = px(10, 8 + eyeY);
    const pupilHex = lum(pd) < 120 ? _rgbToHex(pd[0], pd[1], pd[2]) : "#181412";
    return { skinHex, eyeY, pupilHex, hairHex, ok: skinD[3] >= 200 };
  } catch {
    return fallback;
  }
}

const texCache = new Map<string, THREE.CanvasTexture>();

/** Attach a crisp 8x8 Minecraft pixel face overlay strictly on humanoid player skins (`front = -z`).
 *  Uses `rotation.x = Math.PI` (NOT `rotation.y`!) because Mob root is rotated PI about X (`-Y` is UP!). */
export function buildExprPlane(model: MobModel, baseTex?: THREE.Texture): { mesh: THREE.Mesh; isPiglin: boolean; skinHex: string; eyeY: number; pupilHex: string; hairHex: string } | null {
  if (model.rig !== "humanoid" || model.head !== "head") return null;
  const dt = model.defaultTexture || "";
  if (dt.includes("skeleton") || dt.includes("zombie") || dt.includes("villager") || dt.includes("piglin") || dt.includes("witch")) return null;
  const { skinHex, eyeY, pupilHex, hairHex } = sampleFaceLayout(baseTex);
  const geo = new THREE.PlaneGeometry(8, 8);
  const mat = new THREE.MeshLambertMaterial({ transparent: true, alphaTest: 0.5, side: THREE.FrontSide });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.name = "mcExprOverlay";
  mesh.position.set(0, -4, -4.06);
  mesh.rotation.x = Math.PI; // Flips +Z -> -Z AND keeps canvas y=0 at TOP of head (zero upside-down cursed faces!)
  mesh.renderOrder = 10;
  mesh.visible = false;
  return { mesh, isPiglin: false, skinHex, eyeY, pupilHex, hairHex };
}

/** Paint ONLY modified lower-face/eye pixels onto a transparent 8x8 canvas (`NearestFilter`).
 *  Hair rows `y=0..browY-1` and side columns `x=0,7` stay 100% transparent so hair & skin NEVER change! */
export function getExprTexture(exprRaw: MobExpr | string, _isPiglin: boolean, skinHex: string, eyeY = 3, pupilHex = "#181412", hairHex = "#542d14"): THREE.CanvasTexture | null {
  const expr = normalizeMobExpr(exprRaw) ?? "neutral";
  const key = `${expr}|${skinHex}|${eyeY}|${pupilHex}|${hairHex}`;
  const hit = texCache.get(key);
  if (hit) return hit;

  const cv = document.createElement("canvas");
  cv.width = 8;
  cv.height = 8;
  const g = cv.getContext("2d")!;
  g.clearRect(0, 0, 8, 8);

  const px = (x: number, y: number, col: string, w = 1, h = 1) => {
    if (x < 0 || y < 0 || x >= 8 || y >= 8) return;
    g.fillStyle = col;
    g.fillRect(x, y, w, h);
  };

  const cheekY = Math.min(6, eyeY + 1);
  const mouthY = eyeY >= 4 ? 6 : 5;
  const skinShade = _shadeHex(skinHex, 0.78);
  const lipShade = _shadeHex(skinHex, 0.62);
  const browCol = _shadeHex(hairHex, 0.85);
  const tear = "#67c8f8";
  const tearDk = "#359be2";
  const mouthIn = "#2e1614";
  const sclera = "#fcfcfc";

  // ONLY cover mouth zone `(2..5, mouthY..6)` (NEVER erase hair, bangs, or skin outside the mouth!)
  const clearMouth = () => {
    px(2, mouthY, skinHex, 4, Math.min(2, 7 - mouthY));
  };
  const browL = (dx = 0) => px(1 + dx, eyeY - 1, browCol, 1, 1);
  const browR = (dx = 0) => px(6 - dx, eyeY - 1, browCol, 1, 1);

  switch (expr) {
    case "happy":
      // Preserve character's own vanilla face/smile untouched!
      return null;
    case "neutral":
      clearMouth();
      px(3, mouthY, lipShade, 2, 1);
      break;
    case "excited":
      clearMouth();
      px(2, mouthY, mouthIn, 4, 1);
      px(3, Math.min(7, mouthY + 1), sclera, 2, 1);
      break;
    case "sad":
      clearMouth();
      browL(1); browR(1);
      px(3, mouthY, lipShade, 2, 1);
      px(2, Math.min(7, mouthY + 1), pupilHex, 1, 1);
      px(5, Math.min(7, mouthY + 1), pupilHex, 1, 1);
      break;
    case "cry":
      clearMouth();
      browL(1); browR(1);
      px(1, cheekY, tear, 1, 2); px(6, cheekY, tearDk, 1, 2);
      px(3, mouthY, mouthIn, 2, 1);
      px(2, Math.min(7, mouthY + 1), pupilHex, 1, 1);
      px(5, Math.min(7, mouthY + 1), pupilHex, 1, 1);
      break;
    case "happy_tears":
      px(1, cheekY, tear, 1, 2); px(6, cheekY, tearDk, 1, 2);
      break;
    case "shock":
      clearMouth();
      px(3, mouthY, mouthIn, 2, Math.min(2, 7 - mouthY));
      px(1, eyeY - 1, browCol, 2, 1); px(5, eyeY - 1, browCol, 2, 1);
      break;
    case "worried":
      clearMouth();
      browL(0); browR(0);
      px(2, mouthY, lipShade, 1, 1); px(3, Math.min(7, mouthY + 1), lipShade, 2, 1); px(5, mouthY, lipShade, 1, 1);
      break;
    case "angry":
      clearMouth();
      px(2, eyeY - 1, browCol, 1, 1); px(5, eyeY - 1, browCol, 1, 1);
      px(2, mouthY, pupilHex, 4, 1);
      break;
    case "determined":
      clearMouth();
      px(1, eyeY - 1, browCol, 2, 1); px(5, eyeY - 1, browCol, 2, 1);
      px(2, mouthY, lipShade, 4, 1);
      break;
    case "scared":
      clearMouth();
      browL(0); browR(0);
      px(2, mouthY, lipShade, 1, 1); px(3, mouthY, mouthIn, 2, 1); px(5, mouthY, lipShade, 1, 1);
      break;
    case "confused":
      clearMouth();
      px(1, eyeY - 1, browCol, 2, 1);
      px(3, mouthY, pupilHex, 2, 1); px(5, mouthY, lipShade, 1, 1);
      break;
    case "smirk":
      clearMouth();
      px(2, mouthY, lipShade, 2, 1); px(4, mouthY, pupilHex, 2, 1);
      break;
    case "blink":
    case "sleep":
      clearMouth();
      px(1, eyeY, skinHex, 2, 1); px(5, eyeY, skinHex, 2, 1);
      px(1, eyeY, expr === "sleep" ? pupilHex : skinShade, 2, 1);
      px(5, eyeY, expr === "sleep" ? pupilHex : skinShade, 2, 1);
      px(3, mouthY, lipShade, 2, 1);
      break;
    case "squint":
      clearMouth();
      px(1, eyeY, skinShade, 1, 1); px(6, eyeY, skinShade, 1, 1);
      px(2, mouthY, lipShade, 4, 1);
      break;
  }

  const t = new THREE.CanvasTexture(cv);
  t.magFilter = THREE.NearestFilter;
  t.minFilter = THREE.NearestFilter;
  t.generateMipmaps = false;
  t.colorSpace = THREE.SRGBColorSpace;
  t.needsUpdate = true;
  texCache.set(key, t);
  return t;
}

/** Small 3D half-rim spectacles for Explainer Felint / Maya (mounted at y = -4.65 over eyes, z = -4.55 outside hat layer). */
export function buildGlassesMesh(): THREE.Group {
  const g = new THREE.Group();
  const frameMat = new THREE.MeshLambertMaterial({ color: "#1a1f28" });
  const lensMat = new THREE.MeshBasicMaterial({ color: "#cdeaff", transparent: true, opacity: 0.16, depthWrite: false, side: THREE.DoubleSide });
  const addBar = (w: number, h: number, d: number, x: number, y: number, z: number, mat: THREE.Material) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
    m.position.set(x, y, z); m.renderOrder = 15; g.add(m);
  };
  const yc = -4.65, zf = -4.54, ew = 2.35, eh = 1.25, t = 0.20;
  for (const sx of [-2.0, 2.0]) {
    addBar(ew + t, t, t, sx, yc - eh * 0.5, zf, frameMat);
    addBar(ew + t, t, t, sx, yc + eh * 0.5, zf, frameMat);
    addBar(t, eh + t, t, sx - ew * 0.5, yc, zf, frameMat);
    addBar(t, eh + t, t, sx + ew * 0.5, yc, zf, frameMat);
    const lens = new THREE.Mesh(new THREE.PlaneGeometry(ew, eh), lensMat);
    lens.position.set(sx, yc, zf + 0.02); lens.renderOrder = 15; g.add(lens);
  }
  addBar(1.65, 0.22, t, 0, yc - 0.15, zf, frameMat);
  addBar(t, 0.22, 3.8, -3.55, yc - 0.15, -2.7, frameMat);
  addBar(t, 0.22, 3.8, 3.55, yc - 0.15, -2.7, frameMat);
  return g;
}

/** 3D gold crown w/ front crimson ruby for ServerLore Owner (head pixel space: top of head at y = -8). */
export function buildCrownMesh(): THREE.Group {
  const g = new THREE.Group();
  const gold = new THREE.MeshLambertMaterial({ color: "#f5c83c" });
  const goldSh = new THREE.MeshLambertMaterial({ color: "#d49f1e" });
  const ruby = new THREE.MeshBasicMaterial({ color: "#e83434", toneMapped: false });
  const addBox = (w: number, h: number, d: number, x: number, y: number, z: number, mat: THREE.Material) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
    m.position.set(x, y, z); m.castShadow = true; g.add(m);
  };
  addBox(8.6, 1.2, 0.8, 0, -8.3, -4.1, gold);
  addBox(8.6, 1.2, 0.8, 0, -8.3, 4.1, gold);
  addBox(0.8, 1.2, 8.6, -4.1, -8.3, 0, goldSh);
  addBox(0.8, 1.2, 8.6, 4.1, -8.3, 0, goldSh);
  for (const [x, z, h] of [[-3.4, -4.1, 1.7], [0, -4.1, 2.1], [3.4, -4.1, 1.7], [-3.4, 4.1, 1.6], [0, 4.1, 1.9], [3.4, 4.1, 1.6]] as const) {
    addBox(1.2, h, 0.8, x, -8.9 - h * 0.5, z, gold);
  }
  addBox(1.5, 1.0, 0.4, 0, -8.5, -4.55, ruby);
  return g;
}

/** 3D blocky snow-white elder beard + bushy eyebrows (head pixel space: y down, -z front face). */
export function buildBeardMesh(): THREE.Group {
  const g = new THREE.Group();
  const white = new THREE.MeshLambertMaterial({ color: "#f3f5f8" });
  const shade = new THREE.MeshLambertMaterial({ color: "#cfd6e0" });
  const addBox = (w: number, h: number, d: number, x: number, y: number, z: number, mat: THREE.Material) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
    m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; g.add(m);
  };
  addBox(2.8, 1.0, 0.7, -2.1, -6.2, -4.3, white);
  addBox(2.8, 1.0, 0.7, 2.1, -6.2, -4.3, white);
  addBox(2.5, 1.4, 0.8, -2.45, -1.6, -4.35, shade);
  addBox(2.5, 1.4, 0.8, 2.45, -1.6, -4.35, shade);
  addBox(6.8, 2.2, 0.9, 0, 0.4, -4.35, white);
  addBox(5.2, 2.4, 0.9, 0, 2.5, -4.35, shade);
  addBox(3.4, 2.0, 0.9, 0, 4.4, -4.35, white);
  return g;
}

/** 3D woven straw sun hat with wide protective brim + red ribbon. */
export function buildSunHatMesh(tallHead = false): THREE.Group {
  const g = new THREE.Group();
  const straw = new THREE.MeshLambertMaterial({ color: "#e8c468" });
  const strawShade = new THREE.MeshLambertMaterial({ color: "#c29438" });
  const ribbon = new THREE.MeshLambertMaterial({ color: "#b83228" });
  const addBox = (w: number, h: number, d: number, x: number, y: number, z: number, mat: THREE.Material) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
    m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; g.add(m);
  };
  const topY = tallHead ? -9.5 : -7.5;
  addBox(15.6, 0.9, 15.6, 0, topY, 0, straw);
  addBox(16.0, 0.45, 0.7, 0, topY + 0.1, -7.7, strawShade);
  addBox(16.0, 0.45, 0.7, 0, topY + 0.1, 7.7, strawShade);
  addBox(0.7, 0.45, 15.4, -7.7, topY + 0.1, 0, strawShade);
  addBox(0.7, 0.45, 15.4, 7.7, topY + 0.1, 0, strawShade);
  addBox(10.0, 0.95, 10.0, 0, topY - 0.85, 0, ribbon);
  addBox(9.6, 2.2, 9.6, 0, topY - 2.2, 0, straw);
  addBox(7.2, 0.8, 7.2, 0, topY - 3.5, 0, strawShade);
  return g;
}

const badgeCache = new Map<string, THREE.CanvasTexture>();
export function badgeTexture(kind: string): THREE.CanvasTexture {
  const hit = badgeCache.get(kind);
  if (hit) return hit;
  const cv = document.createElement("canvas"); cv.width = 48; cv.height = 48;
  const g = cv.getContext("2d")!;
  const bg = kind === "!" ? "rgba(210, 38, 38, 0.92)" : kind === "?" ? "rgba(235, 165, 28, 0.92)" : "rgba(220, 45, 78, 0.92)";
  g.fillStyle = "#11131a"; g.fillRect(0, 0, 48, 48);
  g.fillStyle = bg; g.fillRect(4, 4, 40, 40);
  g.fillStyle = "#ffffff";
  g.font = "900 32px monospace"; g.textAlign = "center"; g.textBaseline = "middle";
  const glyph = kind === "heart" ? "♥" : kind === "broken" ? "💔" : kind;
  g.fillText(glyph, 24, 25);
  const t = new THREE.CanvasTexture(cv);
  t.magFilter = THREE.NearestFilter; t.colorSpace = THREE.SRGBColorSpace;
  badgeCache.set(kind, t);
  return t;
}

export function activeBadge(acts: Act[] | undefined, frame: number): { kind: string; pop: number } | null {
  for (const a of acts ?? []) {
    if (a.kind !== "badge" || !a.badge) continue;
    const len = a.len ?? 30, dt = frame - a.f;
    if (dt < 0 || dt > len) continue;
    const p = dt < 5 ? 1.18 - 0.18 * (1 - dt / 5) : 1;
    return { kind: a.badge, pop: p };
  }
  return null;
}
