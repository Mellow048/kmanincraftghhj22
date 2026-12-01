import * as THREE from "three";
import { hashString, mulberry32, shade } from "./math";

/**
 * Every texture in this framework is generated procedurally at runtime.
 * No image assets, no downloads, no broken paths — and everything stays
 * pixel-crisp with NearestFilter, which is what makes it read as Minecraft.
 */

const CACHE = new Map<string, THREE.CanvasTexture>();

function texture(
  key: string,
  width: number,
  height: number,
  draw: (ctx: CanvasRenderingContext2D) => void,
  repeat: [number, number] = [1, 1],
): THREE.CanvasTexture {
  const hit = CACHE.get(key);
  if (hit) return hit;

  const canvas = document.createElement("canvas");
  canvas.width = width;
  canvas.height = height;
  draw(canvas.getContext("2d")!);

  const tex = new THREE.CanvasTexture(canvas);
  tex.magFilter = THREE.NearestFilter;
  tex.minFilter = THREE.NearestMipmapLinearFilter;
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(repeat[0], repeat[1]);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  CACHE.set(key, tex);
  return tex;
}

/** Flat colour with subtle per-pixel value noise. The bread and butter of the look. */
export function pixelTex(
  base: string,
  repeat: [number, number] = [1, 1],
  opts: { jitter?: number; size?: number; seed?: number } = {},
): THREE.CanvasTexture {
  const size = opts.size ?? 8;
  const jitter = opts.jitter ?? 0.07;
  const seed = opts.seed ?? hashString(base);
  const key = `pixel|${base}|${repeat.join(",")}|${size}|${jitter}|${seed}`;

  return texture(
    key,
    size,
    size,
    (ctx) => {
      const rand = mulberry32(seed);
      for (let y = 0; y < size; y++) {
        for (let x = 0; x < size; x++) {
          ctx.fillStyle = shade(base, (rand() * 2 - 1) * jitter);
          ctx.fillRect(x, y, 1, 1);
        }
      }
    },
    repeat,
  );
}

/** Two-tone stripes, vertical or horizontal. Used for the hospital gown, wood, walls. */
export function stripeTex(
  a: string,
  b: string,
  opts: { count?: number; horizontal?: boolean; repeat?: [number, number]; seed?: number } = {},
): THREE.CanvasTexture {
  const count = opts.count ?? 4;
  const repeat = opts.repeat ?? [1, 1];
  const key = `stripes|${a}|${b}|${count}|${opts.horizontal ? "h" : "v"}|${repeat.join(",")}|${opts.seed ?? 0}`;

  return texture(
    key,
    8,
    8,
    (ctx) => {
      for (let y = 0; y < 8; y++) {
        for (let x = 0; x < 8; x++) {
          const band = Math.floor(((opts.horizontal ? y : x) / 8) * count);
          ctx.fillStyle = band % 2 === 0 ? a : b;
          ctx.fillRect(x, y, 1, 1);
        }
      }
    },
    repeat,
  );
}

/** Dark wood planks. */
export function plankTex(base = "#4a3524", repeat: [number, number] = [1, 1]): THREE.CanvasTexture {
  const key = `plank|${base}|${repeat.join(",")}`;
  return texture(
    key,
    16,
    16,
    (ctx) => {
      const rand = mulberry32(hashString(key));
      ctx.fillStyle = base;
      ctx.fillRect(0, 0, 16, 16);
      for (let y = 0; y < 16; y += 4) {
        ctx.fillStyle = shade(base, -0.18);
        ctx.fillRect(0, y, 16, 1);
        for (let x = 0; x < 16; x += 1) {
          ctx.fillStyle = shade(base, (rand() * 2 - 1) * 0.08);
          ctx.fillRect(x, y + 1, 1, 3);
        }
        ctx.fillStyle = shade(base, -0.28);
        ctx.fillRect((y * 3) % 16, y + 1, 1, 3);
      }
    },
    repeat,
  );
}

/** Red carpet with a woven border pattern. */
export function carpetTex(repeat: [number, number] = [1, 1], tone = "#6e1826"): THREE.CanvasTexture {
  const key = `carpet|${repeat.join(",")}|${tone}`;
  return texture(
    key,
    16,
    16,
    (ctx) => {
      const rand = mulberry32(88);
      const edge = shade(tone, -0.42);
      const motif = shade(tone, -0.18);
      for (let y = 0; y < 16; y++) {
        for (let x = 0; x < 16; x++) {
          const isEdge = x < 1 || x > 14 || y < 1 || y > 14;
          const isMotif = (x % 8 === 3 || x % 8 === 4) && (y % 8 === 3 || y % 8 === 4);
          const base = isEdge ? edge : isMotif ? motif : tone;
          ctx.fillStyle = shade(base, (rand() * 2 - 1) * 0.06);
          ctx.fillRect(x, y, 1, 1);
        }
      }
    },
    repeat,
  );
}

export type PosterOptions = {
  title: string;
  subtitle?: string;
  lines?: string[];
  bg?: string;
  fg?: string;
  accent?: string;
  /** Draw a colourful 4×3 block grid like the "MY TIMETABLE" chart. */
  grid?: boolean;
  /** 0..1, relative text size. */
  scale?: number;
  border?: boolean;
};

/** A pixelated wall poster / sign. Text is rasterised tiny and upscaled for the Minecraft look. */
export function posterTex(opts: PosterOptions): THREE.CanvasTexture {
  const {
    title,
    subtitle,
    lines = [],
    bg = "#e6dfcc",
    fg = "#1b2028",
    accent = "#c8402f",
    grid = false,
    scale = 1,
    border = true,
  } = opts;
  const key = `poster|${JSON.stringify(opts)}`;

  return texture(key, 192, 256, (ctx) => {
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, 192, 256);

    if (border) {
      ctx.strokeStyle = shade(bg, -0.35);
      ctx.lineWidth = 8;
      ctx.strokeRect(4, 4, 184, 248);
      ctx.strokeStyle = accent;
      ctx.lineWidth = 4;
      ctx.strokeRect(12, 12, 168, 232);
    }

    const fitText = (text: string, x: number, y: number, basePx: number, maxW: number) => {
      let sz = Math.max(10, Math.round(basePx));
      ctx.font = `bold ${sz}px monospace`;
      while (sz > 10 && ctx.measureText(text).width > maxW) {
        sz -= 2;
        ctx.font = `bold ${sz}px monospace`;
      }
      ctx.fillText(text, x, y, maxW);
    };

    const wrapLines = (text: string, maxChars: number): string[] => {
      if (text.includes("\n")) return text.split("\n");
      const words = text.trim().split(/\s+/);
      const out: string[] = [];
      let cur = "";
      for (const w of words) {
        if (!cur) {
          cur = w;
        } else if (cur.length + 1 + w.length <= maxChars) {
          cur += " " + w;
        } else {
          out.push(cur);
          cur = w;
        }
      }
      if (cur) out.push(cur);
      return out;
    };

    ctx.fillStyle = fg;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    // When a sign only passes `title` (no subtitle/lines/grid), wrap & center it boldly across the whole poster.
    if (!subtitle && lines.length === 0 && !grid) {
      const wrapped = wrapLines(title, 10);
      const baseSz = wrapped.length === 1 ? 28 * scale : wrapped.length === 2 ? 26 * scale : 22 * scale;
      const lineStep = Math.round(baseSz * 1.45);
      const startY = 128 - ((wrapped.length - 1) * lineStep) / 2;
      wrapped.forEach((ln, i) => {
        ctx.fillStyle = i === wrapped.length - 1 && wrapped.length > 1 ? accent : fg;
        fitText(ln, 96, startY + i * lineStep, baseSz, 152);
      });
      return;
    }

    fitText(title, 96, 44, 26 * scale, 154);

    if (subtitle) {
      ctx.fillStyle = accent;
      fitText(subtitle, 96, 70, 16 * scale, 154);
    }

    if (grid) {
      const colors = ["#3b74c4", "#d9a441", "#4a9b5c", "#b8543c", "#7a5aa6", "#3f9aa0"];
      for (let row = 0; row < 3; row++) {
        for (let col = 0; col < 4; col++) {
          ctx.fillStyle = colors[(row * 4 + col + 1) % colors.length];
          ctx.fillRect(20 + col * 40, 84 + row * 40, 36, 36);
          ctx.fillStyle = "rgba(0,0,0,0.25)";
          ctx.fillRect(20 + col * 40, 116 + row * 40, 36, 4);
        }
      }
      ctx.fillStyle = fg;
      fitText("WEEK 12", 96, 212, 14, 154);
      return;
    }

    lines.forEach((line, i) => {
      ctx.fillStyle = i === 0 ? accent : fg;
      fitText(line, 96, 98 + i * 26, 18 * scale, 152);
    });
  });
}

/** Soft radial white glow. Used for light pools, lamp falloff, dust sprites. Uses LinearFilter so pools never band. */
export function glowTex(): THREE.CanvasTexture {
  const key = "glow";
  const tex = texture(key, 64, 64, (ctx) => {
    const g = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
    g.addColorStop(0, "rgba(255,255,255,1)");
    g.addColorStop(0.35, "rgba(255,255,255,0.5)");
    g.addColorStop(1, "rgba(255,255,255,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 64, 64);
  });
  tex.magFilter = THREE.LinearFilter;
  tex.minFilter = THREE.LinearMipmapLinearFilter;
  return tex;
}

/** Soft vertical shaft, used for volumetric god-rays. Uses LinearFilter for smooth falloff. */
export function beamTex(): THREE.CanvasTexture {
  const key = "beam";
  const tex = texture(key, 64, 128, (ctx) => {
    const v = ctx.createLinearGradient(0, 0, 0, 128);
    v.addColorStop(0, "rgba(255,255,255,0.85)");
    v.addColorStop(0.55, "rgba(255,255,255,0.3)");
    v.addColorStop(1, "rgba(255,255,255,0)");
    ctx.fillStyle = v;
    ctx.fillRect(0, 0, 64, 128);

    const h = ctx.createLinearGradient(0, 0, 64, 0);
    h.addColorStop(0, "rgba(0,0,0,0)");
    h.addColorStop(0.3, "rgba(255,255,255,1)");
    h.addColorStop(0.7, "rgba(255,255,255,1)");
    h.addColorStop(1, "rgba(0,0,0,0)");
    ctx.globalCompositeOperation = "destination-in";
    ctx.fillStyle = h;
    ctx.fillRect(0, 0, 64, 128);
  });
  tex.magFilter = THREE.LinearFilter;
  tex.minFilter = THREE.LinearMipmapLinearFilter;
  return tex;
}

/** Emissive window pane with a faint cross-bar pattern. */
export function windowTex(warm = false): THREE.CanvasTexture {
  const key = `window|${warm}`;
  return texture(key, 32, 32, (ctx) => {
    const rand = mulberry32(warm ? 12 : 9);
    for (let y = 0; y < 32; y++) {
      for (let x = 0; x < 32; x++) {
        const edge = x < 2 || x > 29 || y < 2 || y > 29;
        const bar = Math.abs(x - 15) < 1 || Math.abs(y - 15) < 1;
        const base = edge ? "#1a2233" : bar ? "#2b3852" : warm ? "#ffd9a0" : "#bcd8ff";
        ctx.fillStyle = edge || bar ? base : shade(base, (rand() * 2 - 1) * 0.09);
        ctx.fillRect(x, y, 1, 1);
      }
    }
  });
}

/** Acoustic ceiling tile: off-white with a pinhole grid and a dark recess edge. */
export function tileCeilingTex(repeat: [number, number] = [1, 1]): THREE.CanvasTexture {
  const key = `ceiling|${repeat.join(",")}`;
  return texture(
    key,
    16,
    16,
    (ctx) => {
      const rand = mulberry32(hashString(key));
      ctx.fillStyle = "#a7b0ba";
      ctx.fillRect(0, 0, 16, 16);
      for (let y = 0; y < 16; y++) {
        for (let x = 0; x < 16; x++) {
          const hole = (x % 3 === 1 && y % 3 === 1) || (x % 5 === 2 && y % 4 === 2);
          const edge = x === 0 || y === 0;
          if (hole) ctx.fillStyle = shade("#a7b0ba", -0.22);
          else if (edge) ctx.fillStyle = shade("#a7b0ba", -0.34);
          else ctx.fillStyle = shade("#a7b0ba", (rand() * 2 - 1) * 0.04);
          ctx.fillRect(x, y, 1, 1);
        }
      }
    },
    repeat,
  );
}

/** Night sky with a moon, stars and a rooftop silhouette. This is the hero window. */
export function moonWindowTex(): THREE.CanvasTexture {
  const key = "moonwindow";
  return texture(key, 48, 48, (ctx) => {
    const rand = mulberry32(2024);

    // sky gradient
    for (let y = 0; y < 48; y++) {
      const k = y / 47;
      const r = Math.round(10 + (26 - 10) * k);
      const g = Math.round(16 + (38 - 16) * k);
      const b = Math.round(34 + (74 - 34) * k);
      ctx.fillStyle = `rgb(${r},${g},${b})`;
      ctx.fillRect(0, y, 48, 1);
    }

    // stars
    for (let i = 0; i < 70; i++) {
      const x = Math.floor(rand() * 48);
      const y = Math.floor(rand() * 34);
      const bright = rand();
      ctx.fillStyle = bright > 0.92 ? "#ffffff" : `rgba(220,235,255,${0.25 + bright * 0.5})`;
      ctx.fillRect(x, y, 1, 1);
    }

    // moon with craters
    const mx = 31;
    const my = 12;
    const mr = 7;
    for (let y = -mr; y <= mr; y++) {
      for (let x = -mr; x <= mr; x++) {
        if (x * x + y * y > mr * mr) continue;
        const d = Math.sqrt(x * x + y * y) / mr;
        const crater = (x + 2) ** 2 + (y - 1) ** 2 < 7 || (x - 3) ** 2 + (y + 3) ** 2 < 5;
        ctx.fillStyle = crater ? "#b9c6d8" : shade("#f2f6ff", -d * 0.22);
        ctx.fillRect(mx + x, my + y, 1, 1);
      }
    }
    // halo
    for (let y = -mr - 3; y <= mr + 3; y++) {
      for (let x = -mr - 3; x <= mr + 3; x++) {
        const d = Math.sqrt(x * x + y * y);
        if (d > mr && d <= mr + 3) {
          ctx.fillStyle = `rgba(190,215,255,${(1 - (d - mr) / 3) * 0.22})`;
          ctx.fillRect(mx + x, my + y, 1, 1);
        }
      }
    }

    // drifting cloud
    for (let i = 0; i < 3; i++) {
      const cx = 4 + i * 15;
      const cy = 8 + (i % 2) * 6;
      ctx.fillStyle = "rgba(120,150,195,0.32)";
      for (let k = 0; k < 9; k++) ctx.fillRect(cx + k, cy + (k % 3 === 0 ? -1 : 0), 2, 2);
    }

    // rooftop silhouette with a water tower and chimneys
    ctx.fillStyle = "#070c16";
    ctx.fillRect(0, 38, 48, 10);
    ctx.fillRect(3, 34, 8, 4);
    ctx.fillRect(5, 32, 2, 2);
    ctx.fillRect(18, 35, 10, 3);
    ctx.fillRect(20, 30, 3, 5);
    ctx.fillRect(30, 33, 6, 5);
    ctx.fillRect(38, 36, 9, 2);
    // a couple of lit windows far away
    ctx.fillStyle = "#ffcf7a";
    ctx.fillRect(21, 31, 1, 1);
    ctx.fillRect(32, 34, 1, 1);
  });
}

export type CrayonDrawingOptions = {
  /** "shadow" draws the tall black figure; "family" draws a house and people. */
  kind?: "shadow" | "family";
  paper?: string;
  seed?: number;
};

/** A child's crayon drawing on paper. The shadow variant is the story hook. */
export function crayonDrawingTex(options: CrayonDrawingOptions = {}): THREE.CanvasTexture {
  const { kind = "shadow", paper = "#f4eedd", seed = 5 } = options;
  const key = `crayon|${kind}|${paper}|${seed}`;
  return texture(key, 64, 64, (ctx) => {
    const rand = mulberry32(seed * 7919 + 13);

    ctx.fillStyle = paper;
    ctx.fillRect(0, 0, 64, 64);

    // paper grain
    for (let y = 0; y < 64; y++) {
      for (let x = 0; x < 64; x++) {
        if (rand() > 0.86) {
          ctx.fillStyle = shade(paper, -0.06);
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }

    const stroke = (color: string, x: number, y: number, w: number, h: number) => {
      ctx.fillStyle = color;
      ctx.fillRect(x, y, w, h);
      // crayon raggedness: nibble the edges and let the paper show through
      for (let i = 0; i < w * h * 0.2; i++) {
        const rx = x + Math.floor(rand() * w);
        const ry = y + Math.floor(rand() * h);
        if (rand() > 0.45) {
          ctx.fillStyle = paper;
          ctx.fillRect(rx, ry, 1, 1);
        } else {
          ctx.fillStyle = shade(color, (rand() * 2 - 1) * 0.12);
          ctx.fillRect(rx, ry, 1, 1);
        }
      }
    };

    if (kind === "shadow") {
      // sun
      stroke("#e8c33c", 4, 4, 9, 9);
      // grass
      stroke("#5a9b4a", 0, 50, 64, 10);
      // house on the right: walls, roof, door, window
      stroke("#c8503c", 38, 24, 20, 24);
      for (let i = 0; i < 11; i++) {
        ctx.fillStyle = i % 2 === 0 ? "#8a2f26" : "#a83a2e";
        ctx.fillRect(36 + i, 24 - i, 24 - i * 2, 2);
      }
      stroke("#6d4526", 45, 36, 6, 12);
      stroke("#e8c33c", 40, 28, 5, 5);

      // the tall black figure — the thing he keeps drawing
      const blob = (cx: number, cy: number, r: number) => {
        for (let y = -r; y <= r; y++) {
          for (let x = -r; x <= r; x++) {
            if (x * x + y * y > r * r) continue;
            ctx.fillStyle = shade("#12161f", (rand() * 2 - 1) * 0.28);
            ctx.fillRect(cx + x, cy + y, 1, 1);
          }
        }
      };
      blob(16, 10, 7); // head
      stroke("#12161f", 11, 17, 10, 24); // torso
      stroke("#12161f", 4, 19, 8, 3); // left arm
      stroke("#12161f", 22, 19, 8, 3); // right arm
      stroke("#12161f", 11, 40, 4, 10); // left leg
      stroke("#12161f", 17, 40, 4, 10); // right leg
      // long fingers
      for (let i = 0; i < 4; i++) {
        ctx.fillStyle = "#12161f";
        ctx.fillRect(3, 19 + i, 2, 1);
        ctx.fillRect(30, 19 + i, 2, 1);
      }
      // two white eyes — the only bright thing in the drawing
      ctx.fillStyle = "#f7fbff";
      ctx.fillRect(13, 8, 3, 3);
      ctx.fillRect(18, 8, 3, 3);
      // a few crayon scrapes under the figure, like he kept going over it
      for (let i = 0; i < 40; i++) {
        ctx.fillStyle = shade("#12161f", (rand() * 2 - 1) * 0.3);
        ctx.fillRect(9 + Math.floor(rand() * 14), 42 + Math.floor(rand() * 8), 2, 1);
      }
    } else {
      // family drawing: house, sun, three stick people
      stroke("#e8c33c", 4, 4, 8, 8);
      stroke("#5a9b4a", 0, 52, 64, 8);
      stroke("#c8503c", 34, 24, 22, 24);
      stroke("#3f6fa8", 40, 12, 10, 10);
      stroke("#8a5a34", 46, 36, 6, 12);
      const people: Array<[number, string]> = [
        [8, "#d96a3c"],
        [20, "#3f6fa8"],
        [28, "#4a9b5c"],
      ];
      for (const [x, color] of people) {
        stroke(color, x, 22, 4, 4); // head
        stroke(color, x, 26, 4, 12); // body
        stroke(color, x - 4, 28, 4, 2); // arm
        stroke(color, x + 4, 28, 4, 2); // arm
        stroke(color, x, 38, 2, 10); // leg
        stroke(color, x + 2, 38, 2, 10); // leg
      }
    }
  });
}

/** A patient chart: grid paper, red header, an ECG trace and a scrawled note. */
export function chartTex(): THREE.CanvasTexture {
  const key = "chart";
  return texture(key, 64, 64, (ctx) => {
    ctx.fillStyle = "#e9eef4";
    ctx.fillRect(0, 0, 64, 64);
    ctx.fillStyle = "#c8402f";
    ctx.fillRect(0, 0, 64, 8);
    ctx.fillStyle = "#ffffff";
    ctx.font = "bold 5px monospace";
    ctx.fillText("WARD 9 · BED 2", 3, 6);

    // grid
    ctx.strokeStyle = "rgba(90,120,160,0.35)";
    ctx.lineWidth = 1;
    for (let y = 12; y < 64; y += 6) {
      ctx.beginPath();
      ctx.moveTo(0, y + 0.5);
      ctx.lineTo(64, y + 0.5);
      ctx.stroke();
    }

    // ECG trace
    ctx.strokeStyle = "#1d8a4a";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    for (let x = 0; x < 60; x++) {
      const beat = x % 12;
      let y = 26;
      if (beat === 5) y = 18;
      else if (beat === 6) y = 34;
      else if (beat === 7) y = 24;
      if (x === 0) ctx.moveTo(2 + x, y);
      else ctx.lineTo(2 + x, y);
    }
    ctx.stroke();

    // scrawl
    ctx.strokeStyle = "#2a3340";
    ctx.lineWidth = 1;
    for (let row = 0; row < 3; row++) {
      ctx.beginPath();
      const y = 42 + row * 7;
      ctx.moveTo(3, y);
      for (let x = 0; x < 22; x++) {
        ctx.lineTo(3 + x * 2, y + Math.sin(x * 1.7 + row) * 1.6);
      }
      ctx.stroke();
    }
  });
}

/** Yellow wet-floor caution sign face. */
export function wetFloorTex(): THREE.CanvasTexture {
  const key = "wetfloor";
  return texture(key, 24, 32, (ctx) => {
    ctx.fillStyle = "#f2c61a";
    ctx.fillRect(0, 0, 24, 32);
    ctx.fillStyle = "#1b1f26";
    ctx.fillRect(0, 0, 24, 2);
    ctx.fillRect(0, 30, 24, 2);
    // triangle
    ctx.fillStyle = "#1b1f26";
    for (let i = 0; i < 12; i++) {
      ctx.fillRect(12 - i, 6 + i, i * 2, 1);
    }
    ctx.fillStyle = "#f2c61a";
    ctx.fillRect(11, 8, 2, 5);
    ctx.fillRect(11, 15, 2, 2);
    ctx.fillStyle = "#1b1f26";
    ctx.font = "bold 4px monospace";
    ctx.fillText("WET", 6, 24);
    ctx.fillText("FLOOR", 4, 29);
  });
}

/** A strip of wet footprints, used as a floor decal. */
export function footprintTex(): THREE.CanvasTexture {
  const key = "footprints";
  return texture(key, 32, 64, (ctx) => {
    ctx.clearRect(0, 0, 32, 64);
    const print = (cx: number, cy: number, flip: boolean) => {
      ctx.fillStyle = "rgba(120,160,205,0.5)";
      // sole
      ctx.fillRect(cx - 3, cy - 6, 6, 9);
      // heel
      ctx.fillRect(cx - 2, cy + 3, 4, 4);
      // toes
      for (let i = 0; i < 4; i++) {
        ctx.fillRect(cx - 4 + i * 2 + (flip ? 1 : 0), cy - 9, 1, 2);
      }
    };
    print(9, 18, false);
    print(22, 38, true);
    print(9, 58, false);
  });
}

/** Green illuminated EXIT sign. */
export function exitSignTex(): THREE.CanvasTexture {
  const key = "exit";
  return texture(key, 48, 20, (ctx) => {
    ctx.fillStyle = "#0d3a22";
    ctx.fillRect(0, 0, 48, 20);
    ctx.fillStyle = "#16a057";
    ctx.fillRect(1, 1, 46, 18);
    ctx.fillStyle = "#eafff2";
    ctx.font = "bold 11px monospace";
    ctx.fillText("EXIT", 12, 15);
    // arrow
    ctx.fillRect(36, 8, 8, 4);
    ctx.fillRect(42, 6, 3, 8);
  });
}

/** Small room-number plate. */
export function doorPlateTex(label = "9"): THREE.CanvasTexture {
  const key = `plate|${label}`;
  return texture(key, 32, 16, (ctx) => {
    ctx.fillStyle = "#1d2b45";
    ctx.fillRect(0, 0, 32, 16);
    ctx.fillStyle = "#c8402f";
    ctx.fillRect(0, 0, 32, 2);
    ctx.fillStyle = "#e8eef7";
    ctx.font = "bold 10px monospace";
    ctx.fillText(label, 11, 13);
  });
}

/** Cork notice board with pinned memos. */
export function noticeBoardTex(seed = 3): THREE.CanvasTexture {
  const key = `notice|${seed}`;
  return texture(key, 64, 48, (ctx) => {
    const rand = mulberry32(seed * 331 + 7);
    ctx.fillStyle = "#8a6a44";
    ctx.fillRect(0, 0, 64, 48);
    for (let y = 0; y < 48; y++) {
      for (let x = 0; x < 64; x++) {
        if (rand() > 0.8) {
          ctx.fillStyle = shade("#8a6a44", (rand() * 2 - 1) * 0.2);
          ctx.fillRect(x, y, 1, 1);
        }
      }
    }
    const notes = 8;
    for (let i = 0; i < notes; i++) {
      const w = 8 + Math.floor(rand() * 8);
      const h = 8 + Math.floor(rand() * 8);
      const x = 3 + Math.floor(rand() * (64 - w - 6));
      const y = 3 + Math.floor(rand() * (48 - h - 6));
      ctx.fillStyle = ["#f2ecd8", "#dfe8f2", "#f6d9d2", "#e4f0d8"][i % 4];
      ctx.fillRect(x, y, w, h);
      ctx.fillStyle = "#c8402f";
      ctx.fillRect(x + w / 2, y - 1, 2, 2);
      ctx.fillStyle = "rgba(40,50,70,0.6)";
      for (let l = 0; l < Math.floor(h / 3); l++) {
        ctx.fillRect(x + 1, y + 2 + l * 3, w - 2, 1);
      }
    }
  });
}

/** Vertical fabric folds for curtains. */
export function curtainTex(base = "#2b4a7a", repeat: [number, number] = [1, 1]): THREE.CanvasTexture {
  const key = `curtain|${base}|${repeat.join(",")}`;
  return texture(
    key,
    16,
    16,
    (ctx) => {
      for (let x = 0; x < 16; x++) {
        const fold = Math.sin((x / 16) * Math.PI * 4);
        ctx.fillStyle = shade(base, fold * 0.16 - 0.06);
        ctx.fillRect(x, 0, 1, 16);
      }
    },
    repeat,
  );
}

/** Dull institutional vinyl wall with a scuff band and a rail groove. */
export function wardWallTex(base = "#3a5a72", repeat: [number, number] = [1, 1]): THREE.CanvasTexture {
  const key = `wardwall|${base}|${repeat.join(",")}`;
  return texture(
    key,
    16,
    16,
    (ctx) => {
      const rand = mulberry32(hashString(key));
      for (let y = 0; y < 16; y++) {
        for (let x = 0; x < 16; x++) {
          let amount = (rand() * 2 - 1) * 0.05;
          if (y === 0 || y === 15) amount -= 0.18;
          ctx.fillStyle = shade(base, amount);
          ctx.fillRect(x, y, 1, 1);
        }
      }
    },
    repeat,
  );
}

/** Speckled vinyl composite floor tile, the stuff every hospital corridor uses. */
export function floorTex(base = "#4a5a63", repeat: [number, number] = [1, 1]): THREE.CanvasTexture {
  const key = `floor|${base}|${repeat.join(",")}`;
  return texture(
    key,
    16,
    16,
    (ctx) => {
      const rand = mulberry32(hashString(key));
      for (let y = 0; y < 16; y++) {
        for (let x = 0; x < 16; x++) {
          const speckle = rand();
          let color = shade(base, (rand() * 2 - 1) * 0.04);
          if (speckle > 0.94) color = shade(base, 0.18);
          else if (speckle < 0.06) color = shade(base, -0.15);
          ctx.fillStyle = color;
          ctx.fillRect(x, y, 1, 1);
        }
      }
      ctx.fillStyle = shade(base, -0.2);
      ctx.fillRect(0, 0, 16, 1);
      ctx.fillRect(0, 0, 1, 16);
    },
    repeat,
  );
}

/**
 * A strip of standing wheat, one metre wide: stalks with pale ears, and nothing between them.
 * It is a CUTOUT: put it on a plane with `alphaTest`, the way Minecraft draws its crops.
 */
export function wheatTex(stalk = "#9a8f3e", ear = "#e3cf78", seed = 1): THREE.CanvasTexture {
  const N = 16;
  return texture(`wheat|${stalk}|${ear}|${seed}`, N, N, (ctx) => {
    const rand = mulberry32(seed * 977 + 13);
    ctx.clearRect(0, 0, N, N);
    for (let x = 0; x < N; x++) {
      if (rand() < 0.14) continue; // a gap: you can see through the row
      const h = 10 + Math.floor(rand() * 6);
      const tone = (rand() * 2 - 1) * 0.12;
      for (let y = 0; y < h; y++) {
        const isEar = h - y <= 3;
        ctx.fillStyle = isEar ? shade(ear, tone + (rand() * 2 - 1) * 0.06) : shade(stalk, tone - 0.2 * (1 - y / h));
        ctx.fillRect(x, N - 1 - y, 1, 1);
      }
    }
  });
}

// ---------------------------------------------------------------------------
// Minecraft blocks: 16×16 tiles, one tile per metre. Used by <Vox> in blocks.tsx.
// ---------------------------------------------------------------------------

export type BlockKind =
  | "grass"
  | "dirt"
  | "path"
  | "cobble"
  | "mossy"
  | "stone"
  | "stoneBrick"
  | "planks"
  | "darkPlanks"
  | "log"
  | "leaves"
  | "bricks"
  | "wool"
  | "sand"
  | "snow"
  | "hay"
  | "basalt"
  | "obsidian"
  | "magma"
  | "lava"
  | "water";

export const BLOCK_COLORS: Record<BlockKind, string> = {
  grass: "#5fa03c",
  dirt: "#7a5536",
  path: "#b79d63",
  cobble: "#8b8b8b",
  mossy: "#8b8b8b",
  stone: "#8e8e8e",
  stoneBrick: "#878787",
  planks: "#b48d52",
  darkPlanks: "#5c3f24",
  log: "#5d4428",
  leaves: "#3f7f2d",
  bricks: "#9c5240",
  wool: "#e9e9e9",
  sand: "#dccf9a",
  snow: "#e1edf3",
  hay: "#c9a53a",
  basalt: "#3d3944",
  obsidian: "#1e172b",
  magma: "#2b1c1c",
  lava: "#ff7a14",
  water: "#2d7ee6",
};

/** A tileable 16×16 block face. `tint` replaces the block's base colour (dyed wool, autumn leaves). */
export function blockTex(kind: BlockKind, tint?: string): THREE.CanvasTexture {
  const base = tint ?? BLOCK_COLORS[kind];
  const N = 16;
  return texture(`block|${kind}|${base}`, N, N, (ctx) => {
    const rand = mulberry32(hashString(kind) * 31 + 7);
    const put = (x: number, y: number, color: string) => {
      ctx.fillStyle = color;
      ctx.fillRect(((x % N) + N) % N, ((y % N) + N) % N, 1, 1);
    };
    const noise = (amount: number, colour = base) => {
      for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) put(x, y, shade(colour, (rand() * 2 - 1) * amount));
    };
    const speckle = (count: number, amount: number, colour = base) => {
      for (let i = 0; i < count; i++) put(Math.floor(rand() * N), Math.floor(rand() * N), shade(colour, amount));
    };
    /** Rounded stones with dark joints: each pixel belongs to its nearest seed, wrapping at the edges. */
    const stones = (seeds: number, joint: string, fill: (seed: number) => string) => {
      const pts = Array.from({ length: seeds }, () => [rand() * N, rand() * N, rand()] as const);
      const owner = (x: number, y: number) => {
        let best = 0;
        let bestD = 1e9;
        pts.forEach(([px, py], i) => {
          const dx = Math.min(Math.abs(x - px), N - Math.abs(x - px));
          const dy = Math.min(Math.abs(y - py), N - Math.abs(y - py));
          const d = dx * dx + dy * dy * 1.6;
          if (d < bestD) {
            bestD = d;
            best = i;
          }
        });
        return best;
      };
      for (let y = 0; y < N; y++) {
        for (let x = 0; x < N; x++) {
          const o = owner(x, y);
          const edge = owner(x + 1, y) !== o || owner(x, y + 1) !== o;
          put(x, y, edge ? joint : shade(fill(o), (rand() * 2 - 1) * 0.05 + (pts[o][2] - 0.5) * 0.22));
        }
      }
    };

    switch (kind) {
      case "grass":
        noise(0.13);
        speckle(26, 0.22);
        speckle(22, -0.24);
        break;
      case "leaves":
        noise(0.16);
        speckle(40, -0.42);
        speckle(18, 0.25);
        break;
      case "dirt":
        noise(0.1);
        speckle(20, -0.25);
        speckle(10, 0.2);
        break;
      case "path":
        noise(0.08);
        speckle(18, -0.18);
        speckle(10, 0.16);
        break;
      case "sand":
        noise(0.06);
        speckle(14, -0.12);
        break;
      case "snow":
        noise(0.035);
        speckle(14, 0.052);
        for (let i = 0; i < 11; i++) {
          const x = Math.floor(rand() * N), y = Math.floor(rand() * N);
          put(x, y, shade(base, -0.105));
          if (i % 2 === 0) put(x + 1, y, shade(base, -0.068));
        }
        break;
      case "wool":
        noise(0.05);
        for (let y = 0; y < N; y += 4) for (let x = 0; x < N; x++) if (rand() > 0.35) put(x, y + (x % 2), shade(base, -0.1));
        break;
      case "stone":
        noise(0.06);
        for (let i = 0; i < 12; i++) {
          const x = Math.floor(rand() * N);
          const y = Math.floor(rand() * N);
          const len = 2 + Math.floor(rand() * 4);
          for (let k = 0; k < len; k++) put(x + k, y, shade(base, -0.16));
        }
        break;
      case "basalt":
        noise(0.1);
        for (let x = 0; x < N; x++) if (rand() > 0.55) for (let y = 0; y < N; y++) if (rand() > 0.3) put(x, y, shade(base, -0.28));
        break;
      case "obsidian":
        noise(0.12);
        speckle(16, 0.3, "#5b3f8c");
        break;
      case "cobble":
        stones(9, shade(base, -0.5), () => base);
        break;
      case "mossy":
        stones(9, shade(base, -0.5), (seed) => (seed % 3 === 0 ? "#5c8a3a" : base));
        speckle(22, 0, "#6a9a40");
        break;
      case "magma":
        stones(8, "#ff8a1e", () => base);
        speckle(10, 0, "#ffd04a");
        break;
      case "stoneBrick":
        for (let y = 0; y < N; y++) {
          for (let x = 0; x < N; x++) {
            const row = Math.floor(y / 8);
            const mortar = y % 8 === 7 || (x + row * 8) % 16 === 15;
            const top = y % 8 === 0;
            put(x, y, mortar ? shade(base, -0.42) : shade(base, (rand() * 2 - 1) * 0.05 + (top ? 0.12 : 0)));
          }
        }
        break;
      case "bricks":
        for (let y = 0; y < N; y++) {
          for (let x = 0; x < N; x++) {
            const row = Math.floor(y / 4);
            const mortar = y % 4 === 3 || (x + (row % 2) * 4) % 8 === 7;
            put(x, y, mortar ? "#c9bcae" : shade(base, (rand() * 2 - 1) * 0.09));
          }
        }
        break;
      case "planks":
      case "darkPlanks": {
        const joints = [3, 11, 7, 14];
        for (let y = 0; y < N; y++) {
          const row = Math.floor(y / 4);
          const tone = (((row * 7) % 5) - 2) * 0.03;
          for (let x = 0; x < N; x++) {
            const seam = y % 4 === 3 || x === joints[row % 4];
            put(x, y, seam ? shade(base, -0.34) : shade(base, tone + (rand() * 2 - 1) * 0.045));
          }
        }
        break;
      }
      case "log":
        for (let x = 0; x < N; x++) {
          const column = (rand() * 2 - 1) * 0.2;
          for (let y = 0; y < N; y++) put(x, y, shade(base, column + (rand() * 2 - 1) * 0.06 - (rand() > 0.9 ? 0.25 : 0)));
        }
        break;
      case "hay":
        for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) put(x, y, shade(base, (y % 3 === 0 ? -0.2 : 0.05) + (rand() * 2 - 1) * 0.08));
        break;
      case "lava":
        for (let y = 0; y < N; y++) {
          for (let x = 0; x < N; x++) {
            const a = (x / N) * Math.PI * 2;
            const b = (y / N) * Math.PI * 2;
            const v = Math.sin(a + Math.sin(b) * 1.3) + Math.sin(b * 2 + Math.cos(a) * 1.1) + (rand() - 0.5) * 0.5;
            put(x, y, v > 1.0 ? "#ffe066" : v > 0.3 ? "#ffab1e" : v > -0.7 ? "#f5700f" : "#c93c08");
          }
        }
        break;
      case "water":
        for (let y = 0; y < N; y++) {
          for (let x = 0; x < N; x++) {
            const a = (x / N) * Math.PI * 2;
            const b = (y / N) * Math.PI * 2;
            const ripple = Math.sin(a * 2 + b) * 0.5 + Math.cos(b * 2 - a) * 0.5;
            const foam = ripple > 0.65 && rand() > 0.4;
            put(x, y, foam ? shade(base, 0.38) : shade(base, ripple * 0.16 + (rand() - 0.5) * 0.08));
          }
        }
        break;
    }
  });
}
