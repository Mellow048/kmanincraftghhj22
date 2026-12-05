// Expression overlays and Sketch_Engine elastic squash-and-stretch head bounce for 3D mobs & 2D cast cards.
import * as THREE from "three";
import type { Act } from "./acts";
import type { MobModel } from "./models";

export type MobExpr = "neutral" | "shock" | "happy" | "sad" | "angry" | "worried" | "excited";

export const EXPR_POP_SEC = 0.30;

const lerp = (a: number, b: number, u: number) => a + (b - a) * u;

/** Elastic squash-and-stretch curve ported directly from Sketch_Engine/js/character_25d.js. */
export function exprBounceScale(ageSec: number): [number, number] {
  if (ageSec < 0 || ageSec >= EXPR_POP_SEC) return [1, 1];
  if (ageSec < 0.09) {
    const u = ageSec / 0.09;
    return [lerp(1.0, 1.18, u), lerp(1.0, 0.80, u)];
  }
  if (ageSec < 0.19) {
    const u = (ageSec - 0.09) / 0.10;
    return [lerp(1.18, 0.86, u), lerp(0.80, 1.22, u)];
  }
  const u = (ageSec - 0.19) / 0.11;
  return [lerp(0.86, 1.0, u), lerp(1.22, 1.0, u)];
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

const sampleSkinHex = (tex?: THREE.Texture): string => {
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

export function buildExprPlane(model: MobModel, baseTex?: THREE.Texture): { mesh: THREE.Mesh; isPiglin: boolean; skinHex: string } | null {
  if (model.rig !== "humanoid") return null;
  const isPiglin = model.idle === "piglin";
  const w = isPiglin ? 10 : 8;
  const h = isPiglin ? 4 : 8;
  const yCenter = isPiglin ? -6 : -4;
  const geo = new THREE.PlaneGeometry(w, h);
  const mat = new THREE.MeshLambertMaterial({ transparent: true, alphaTest: 0.1, depthWrite: false, side: THREE.DoubleSide });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.position.set(0, yCenter, -4.12);
  // Flip X-unchanged, Y-inverted so canvas top aligns with -8 crown (which points UP in world space after root PI rot)
  mesh.rotation.set(Math.PI, 0, 0);
  mesh.renderOrder = 14;
  mesh.visible = false;
  return { mesh, isPiglin, skinHex: isPiglin ? "" : sampleSkinHex(baseTex) };
}

export function getExprTexture(expr: MobExpr, isPiglin: boolean, skinHex: string): THREE.CanvasTexture | null {
  if (expr === "neutral") return null;
  const key = `${expr}|${isPiglin ? "pig" : skinHex}`;
  const cached = texCache.get(key);
  if (cached) return cached;

  const cv = document.createElement("canvas");
  cv.width = isPiglin ? 20 : 16;
  cv.height = isPiglin ? 8 : 16;
  const g = cv.getContext("2d")!;
  g.clearRect(0, 0, cv.width, cv.height);

  if (isPiglin) {
    // 20x8 grid over Piglin brow/eye band (2x pixel resolution per head block pixel; eyes sit around x 2..5 and 14..17, y 4..7)
    const dot = (x: number, y: number, w: number, h: number, col: string) => {
      g.fillStyle = col;
      g.fillRect(x, y, w, h);
    };
    if (expr === "angry") {
      dot(1, 2, 4, 2, "#24110b"); dot(4, 3, 3, 2, "#24110b");
      dot(15, 2, 4, 2, "#24110b"); dot(13, 3, 3, 2, "#24110b");
      dot(2, 5, 3, 2, "#ffcf4a"); dot(15, 5, 3, 2, "#ffcf4a");
    } else if (expr === "worried" || expr === "sad") {
      dot(1, 3, 4, 2, "#3a1e14"); dot(5, 2, 2, 2, "#3a1e14");
      dot(15, 3, 4, 2, "#3a1e14"); dot(13, 2, 2, 2, "#3a1e14");
      dot(3, 5, 2, 2, "#ffffff"); dot(15, 5, 2, 2, "#ffffff");
      if (expr === "sad") { dot(2, 6, 2, 2, "#6cd4ff"); dot(16, 6, 2, 2, "#6cd4ff"); }
    } else if (expr === "shock") {
      dot(2, 1, 5, 2, "#2e1610"); dot(13, 1, 5, 2, "#2e1610");
      dot(2, 4, 4, 3, "#ffffff"); dot(3, 5, 2, 2, "#191516");
      dot(14, 4, 4, 3, "#ffffff"); dot(15, 5, 2, 2, "#191516");
    } else if (expr === "happy" || expr === "excited") {
      dot(2, 2, 4, 1, "#3a1e14"); dot(14, 2, 4, 1, "#3a1e14");
      dot(3, 5, 2, 2, "#ffe59c"); dot(15, 5, 2, 2, "#ffe59c");
      dot(1, 6, 3, 2, "rgba(255, 118, 128, 0.55)");
      dot(16, 6, 3, 2, "rgba(255, 118, 128, 0.55)");
    }
  } else {
    // 16x16 grid over 8x8 humanoid face: rows 4..5 = forehead above eyes, rows 6..7 = eyes (px 2..5 & 10..13), rows 10..13 = mouth
    const dot = (x: number, y: number, w: number, h: number, col: string) => {
      g.fillStyle = col;
      g.fillRect(x, y, w, h);
    };
    const dark = "#1d1614";
    const brow = "#4d2810";
    // Mask lower eye + mouth area cleanly with the skin tone when replacing expressions
    dot(2, 6, 12, 8, skinHex);

    if (expr === "shock") {
      dot(2, 3, 4, 1, brow); dot(10, 3, 4, 1, brow);
      dot(2, 5, 4, 3, "#ffffff"); dot(3, 6, 2, 2, dark);
      dot(10, 5, 4, 3, "#ffffff"); dot(11, 6, 2, 2, dark);
      dot(6, 10, 4, 4, "#3b1716"); dot(7, 11, 2, 2, "#732020");
    } else if (expr === "worried" || expr === "sad") {
      dot(2, 5, 3, 1, brow); dot(5, 4, 2, 1, brow);
      dot(11, 5, 3, 1, brow); dot(9, 4, 2, 1, brow);
      dot(2, 6, 4, 2, "#ffffff"); dot(4, 6, 2, 2, dark);
      dot(10, 6, 4, 2, "#ffffff"); dot(10, 6, 2, 2, dark);
      if (expr === "sad") {
        dot(2, 8, 2, 3, "#6cd4ff");
        dot(12, 8, 2, 3, "#6cd4ff");
      }
      dot(5, 12, 6, 1, dark);
      dot(4, 13, 2, 1, dark);
      dot(10, 13, 2, 1, dark);
    } else if (expr === "angry") {
      dot(2, 4, 3, 1, dark); dot(4, 5, 3, 1, dark);
      dot(11, 4, 3, 1, dark); dot(9, 5, 3, 1, dark);
      dot(2, 6, 4, 2, "#ffffff"); dot(4, 6, 2, 2, "#591313");
      dot(10, 6, 4, 2, "#ffffff"); dot(10, 6, 2, 2, "#591313");
      dot(5, 11, 6, 2, dark);
    } else if (expr === "happy" || expr === "excited") {
      dot(2, 4, 4, 1, brow); dot(10, 4, 4, 1, brow);
      if (expr === "happy") {
        // Cheerful happy ^ ^ eyes
        dot(2, 7, 1, 1, dark); dot(3, 6, 2, 1, dark); dot(5, 7, 1, 1, dark);
        dot(10, 7, 1, 1, dark); dot(11, 6, 2, 1, dark); dot(13, 7, 1, 1, dark);
      } else {
        dot(2, 6, 4, 2, "#ffffff"); dot(4, 6, 2, 2, dark); dot(2, 6, 1, 1, "#fff8cf");
        dot(10, 6, 4, 2, "#ffffff"); dot(10, 6, 2, 2, dark); dot(12, 6, 1, 1, "#fff8cf");
      }
      dot(1, 8, 3, 2, "rgba(255, 116, 124, 0.45)");
      dot(12, 8, 3, 2, "rgba(255, 116, 124, 0.45)");
      dot(4, 10, 8, 2, dark);
      dot(6, 12, 4, 1, "#e86b72");
    }
  }

  const tex = new THREE.CanvasTexture(cv);
  tex.magFilter = THREE.NearestFilter;
  tex.minFilter = THREE.NearestFilter;
  tex.generateMipmaps = false;
  tex.colorSpace = THREE.SRGBColorSpace;
  texCache.set(key, tex);
  return tex;
}
