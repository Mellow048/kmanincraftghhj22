// Expression overlays and Sketch_Engine elastic squash-and-stretch head bounce for 3D mobs & 2D cast cards.
import * as THREE from "three";
import type { Act } from "./acts";
import type { MobModel } from "./models";

export type MobExpr = "neutral" | "shock" | "happy" | "happy_tears" | "sad" | "angry" | "worried" | "excited";

const EXPR_ALIASES: Record<string, MobExpr> = {
  neutral: "neutral",
  shock: "shock", terror: "shock", dazed: "shock",
  happy: "happy", grin: "happy", smile: "happy", smile_closed: "happy", joy: "happy", relief: "happy", relief_open: "happy", smug: "happy", slygrin: "happy", wink: "happy",
  happy_tears: "happy_tears", cry_happy: "happy_tears", tears_of_joy: "happy_tears",
  sad: "sad", cry: "sad",
  angry: "angry", furious: "angry", determined: "angry", stern: "angry", disgust: "angry",
  worried: "worried", nervous: "worried", fear: "worried", pained: "worried", confused: "worried", skeptic: "worried", sheepish: "worried", suspicious: "worried",
  excited: "excited", laugh: "excited", biggrin: "excited", aha: "excited", idea: "excited", awe: "excited",
};

export function normalizeMobExpr(raw?: string): MobExpr | null {
  if (!raw) return "neutral";
  return EXPR_ALIASES[raw] ?? null;
}

export const EXPR_POP_SEC = 0.30;

const lerp = (a: number, b: number, u: number) => a + (b - a) * u;

/** Elastic squash-and-stretch curve ported directly from Sketch_Engine/js/character_25d.js. */
export function exprBounceScale(ageSec: number): [number, number] {
  if (ageSec < 0 || ageSec >= EXPR_POP_SEC) return [1, 1];
  if (ageSec < 0.09) {
    const u = ageSec / 0.09;
    return [lerp(1.0, 1.035, u), lerp(1.0, 0.965, u)];
  }
  if (ageSec < 0.19) {
    const u = (ageSec - 0.09) / 0.10;
    return [lerp(1.035, 0.985, u), lerp(0.965, 1.02, u)];
  }
  const u = (ageSec - 0.19) / 0.11;
  return [lerp(0.985, 1.0, u), lerp(1.02, 1.0, u)];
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
      const nextExpr: MobExpr = a.len !== undefined && frame >= a.f + a.len ? "neutral" : (a.expr ?? "neutral");
      if (a.bounce !== false && (a.expr ?? "neutral") !== expr) {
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
    const d = g.getImageData(Math.min(img.width - 1, 11), Math.min(img.height - 1, 10), 1, 1).data;
    if (d[3] < 200) return "#efc79e";
    return `rgb(${d[0]}, ${d[1]}, ${d[2]})`;
  } catch {
    return "#efc79e";
  }
};

const texCache = new Map<string, THREE.CanvasTexture>();

/** Faces are the vanilla skin. Minecraft has no painted-on cartoon sclera / mouths / blush / tears: the skin
 *  texture IS the face. Expression beats are therefore acted with the body (head turns, looks, hops, arms,
 *  particles, camera) and the existing `expr` acts stay valid for preflight / gates, but we never paint a
 *  second face over the skin. Kept as a function so Mob.tsx / callers stay API-compatible. */
export function buildExprPlane(_model: MobModel, _baseTex?: THREE.Texture): { mesh: THREE.Mesh; isPiglin: boolean; skinHex: string } | null {
  return null;
}

/** No procedural face overlay: the vanilla skin face stays untouched. Returning null tells Mob.tsx to hide
 *  the overlay mesh. Expression names are still normalised for validation / preflight compatibility. */
export function getExprTexture(_expr: MobExpr | string, _isPiglin: boolean, _skinHex: string): THREE.CanvasTexture | null {
  return null;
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
  // Slender small wire frames strictly around the two eyes (keeps brows & mouth 100% open)
  const yc = -4.65, zf = -4.54, ew = 2.35, eh = 1.25, t = 0.20;
  for (const sx of [-2.0, 2.0]) {
    addBar(ew + t, t, t, sx, yc - eh * 0.5, zf, frameMat);
    addBar(ew + t, t, t, sx, yc + eh * 0.5, zf, frameMat);
    addBar(t, eh + t, t, sx - ew * 0.5, yc, zf, frameMat);
    addBar(t, eh + t, t, sx + ew * 0.5, yc, zf, frameMat);
    const lens = new THREE.Mesh(new THREE.PlaneGeometry(ew, eh), lensMat);
    lens.position.set(sx, yc, zf + 0.02); lens.renderOrder = 15; g.add(lens);
  }
  // Delicate short bridge between left and right lens only
  addBar(1.65, 0.22, t, 0, yc - 0.15, zf, frameMat);
  // Slim wire temple arms back to the ears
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
  // Bushy white eyebrows above eye row
  addBox(2.8, 1.0, 0.7, -2.1, -6.2, -4.3, white);
  addBox(2.8, 1.0, 0.7, 2.1, -6.2, -4.3, white);
  // Left/right side whiskers leaving center mouth gap clear for held sticks
  addBox(2.5, 1.4, 0.8, -2.45, -1.6, -4.35, shade);
  addBox(2.5, 1.4, 0.8, 2.45, -1.6, -4.35, shade);
  // Stepped flowing wizard beard hanging down across chest
  addBox(6.8, 2.2, 0.9, 0, 0.4, -4.35, white);
  addBox(5.2, 2.4, 0.9, 0, 2.5, -4.35, shade);
  addBox(3.4, 2.0, 0.9, 0, 4.4, -4.35, white);
  return g;
}

/** 3D woven straw sun hat with wide protective brim + red ribbon (casts real shade over villager/player face). */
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
  // Wide outer brim + inner darker trim casting facial shade
  addBox(15.6, 0.9, 15.6, 0, topY, 0, straw);
  addBox(16.0, 0.45, 0.7, 0, topY + 0.1, -7.7, strawShade);
  addBox(16.0, 0.45, 0.7, 0, topY + 0.1, 7.7, strawShade);
  addBox(0.7, 0.45, 15.4, -7.7, topY + 0.1, 0, strawShade);
  addBox(0.7, 0.45, 15.4, 7.7, topY + 0.1, 0, strawShade);
  // Crimson ribbon band around the crown base
  addBox(10.0, 0.95, 10.0, 0, topY - 0.85, 0, ribbon);
  // Woven dome crown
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
