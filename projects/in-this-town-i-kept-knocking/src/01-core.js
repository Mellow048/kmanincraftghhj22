/* ============================================================================
   I KEPT KNOCKING — core: rng, color, svg helpers, camera, pixel font
   A self-contained 2.5D voxel stage authored for the Kmanincraft
   "in-this-town" channel (1080x1920 portrait, 30fps).
   ========================================================================== */

const W = 1080, H = 1920;
const GROUND = 1560;          // ground line in stage space
const FPS = 30;

/* ---------- deterministic rng so every frame of a set is identical ------- */
function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rngAt = (seed) => mulberry32(seed * 2654435761 % 2147483647);

const lerp = (a, b, t) => a + (b - a) * t;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = {
  inOut: (t) => t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2,
  out: (t) => 1 - Math.pow(1 - t, 3),
  in: (t) => t * t * t,
  outBack: (t) => 1 + 2.2 * Math.pow(t - 1, 3) + 1.2 * Math.pow(t - 1, 2),
};
const smooth = (t) => t * t * (3 - 2 * t);

/* ---------- palette: STYLE.md "one warm, one cold" ---------------------- */
const P = {
  nightBg: '#050a14', nightFog: '#0a1424',
  wallWarm: '#3b2a1e', wallDark: '#2a1d14', plank: '#4a3524',
  floor: '#33241a', floorLit: '#4a3425',
  bedWood: '#6b4a2f', blanketA: '#5d7a8c', blanketB: '#7f9aa8',
  pillow: '#cfd8dc',
  lantern: '#ffb066', lanternHot: '#ffe0b0', lanternCool: '#a9c9ff',
  moon: '#a9c9ff', moonSoft: '#9fc6ff',
  skinKid: '#e8b78d', skinTeen: '#e0aa7d', skinMum: '#e3b892', skinSmith: '#a9724c',
  hair: '#4a2e1c', hairMum: '#6b4a2f',
  shirtA: '#7c4a3a', shirtB: '#3f6b5f', mumDress: '#6d4a63',
  smithApron: '#3a2f28',
  dust: '#c9bda6', stone: '#7b7570', stoneDark: '#57514c', stoneLit: '#948d86',
  dirt: '#6b5340', dirtDark: '#514034',
  beam: '#7a5636', beamDark: '#5b3f27',
  rail: '#8a8078', cartMetal: '#6e6a66', rust: '#8c5a3a',
  water: '#5aa0b8', grape: '#2b2b2b',
  skyIndoor: '#0e1626',
  sun: '#ffd9a0',
};

/* ---------- svg primitives ------------------------------------------------ */
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const rect = (x, y, w, h, fill, extra = '') =>
  `<rect x="${x.toFixed(2)}" y="${y.toFixed(2)}" width="${w.toFixed(2)}" height="${h.toFixed(2)}" fill="${fill}" ${extra}/>`;
const poly = (pts, fill, extra = '') =>
  `<polygon points="${pts.map(p => p.map(v => v.toFixed(2)).join(',')).join(' ')}" fill="${fill}" ${extra}/>`;
const circle = (cx, cy, r, fill, extra = '') =>
  `<circle cx="${cx.toFixed(2)}" cy="${cy.toFixed(2)}" r="${r.toFixed(2)}" fill="${fill}" ${extra}/>`;
const ellipse = (cx, cy, rx, ry, fill, extra = '') =>
  `<ellipse cx="${cx.toFixed(2)}" cy="${cy.toFixed(2)}" rx="${rx.toFixed(2)}" ry="${ry.toFixed(2)}" fill="${fill}" ${extra}/>`;
const line = (x1, y1, x2, y2, stroke, w = 3, extra = '') =>
  `<line x1="${x1.toFixed(2)}" y1="${y1.toFixed(2)}" x2="${x2.toFixed(2)}" y2="${y2.toFixed(2)}" stroke="${stroke}" stroke-width="${w}" stroke-linecap="round" ${extra}/>`;
const path = (d, fill, extra = '') => `<path d="${d}" fill="${fill}" ${extra}/>`;
const g = (inner, extra = '') => `<g ${extra}>${inner}</g>`;
const op = (o) => `opacity="${o.toFixed(3)}"`;

/* ---------- cube: the unit of the world ---------------------------------- */
/* A cube is a front face + lit top + shaded side. Everything in a set is
   built from these so the whole film reads as one voxel material. */
function cube(x, y, s, face, opts = {}) {
  const top = opts.top || shade(face, 1.18);
  const side = opts.side || shade(face, 0.72);
  const d = s * 0.22;
  return (
    poly([[x, y], [x + d, y - d * 0.55], [x + s + d, y - d * 0.55], [x + s, y]], top) +
    poly([[x + s, y], [x + s + d, y - d * 0.55], [x + s + d, y + s - d * 0.55], [x + s, y + s]], side) +
    rect(x, y, s, s, face)
  );
}

/* ---------- color maths -------------------------------------------------- */
function hex2rgb(h) {
  h = h.replace('#', '');
  if (h.length === 3) h = h.split('').map(c => c + c).join('');
  return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
}
function rgb2hex(r, g, b) {
  const f = (v) => clamp(Math.round(v), 0, 255).toString(16).padStart(2, '0');
  return '#' + f(r) + f(g) + f(b);
}
function shade(hex, k) {
  const [r, gg, b] = hex2rgb(hex);
  return k >= 1 ? rgb2hex(r * k, gg * k, b * k) : rgb2hex(r * k, gg * k, b * k);
}
function mix(a, b, t) {
  const A = hex2rgb(a), B = hex2rgb(b);
  return rgb2hex(lerp(A[0], B[0], t), lerp(A[1], B[1], t), lerp(A[2], B[2], t));
}

/* ---------- block wall builders ----------------------------------------- */
/* Minecraft-ish 16px texture: a few random darker/lighter pixels per block. */
function blockFace(x, y, s, base, seed, opts = {}) {
  const rnd = rngAt(seed | 0);
  let out = rect(x, y, s, s, base);
  const n = opts.speckle === false ? 0 : Math.max(2, Math.round(s * s / 220));
  for (let i = 0; i < n; i++) {
    const px = Math.floor(rnd() * 8) / 8 * s + x;
    const py = Math.floor(rnd() * 8) / 8 * s + y;
    const k = rnd() > 0.5 ? 1.1 : 0.86;
    out += rect(px, py, s / 8, s / 8, shade(base, k));
  }
  // mortar line bottom-right keeps the grid readable
  out += rect(x, y + s - 2, s, 2, shade(base, 0.78));
  out += rect(x + s - 2, y, 2, s, shade(base, 0.84));
  return out;
}

function blockWall(x, y, cols, rows, s, base, seed, opts = {}) {
  let out = '';
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      const jitter = (rngAt(seed + r * 31 + c * 7)() - 0.5) * (opts.jitter ?? 0.14);
      const col = shade(base, 1 + jitter);
      const ox = (r % 2) * s * (opts.offset ?? 0.42);
      out += blockFace(x + c * s + ox, y + r * s, s, col, seed + r * 97 + c * 13, opts);
    }
  }
  return out;
}

function plankWall(x, y, w, h, base, seed, opts = {}) {
  let out = '';
  const ph = opts.plankH || 46;
  for (let i = 0; i * ph < h; i++) {
    const y0 = y + i * ph;
    const k = 1 + (rngAt(seed + i * 17)() - 0.5) * 0.18;
    out += rect(x, y0, w, Math.min(ph, h - i * ph), shade(base, k));
    out += rect(x, y0 + ph - 3, w, 3, shade(base, 0.74));
    // grain
    const rnd = rngAt(seed + i * 91);
    for (let j = 0; j < 4; j++) {
      const gx = x + rnd() * w, gw = 20 + rnd() * 70;
      out += rect(gx, y0 + 6 + rnd() * (ph - 16), Math.min(gw, x + w - gx), 2, shade(base, 0.86));
    }
  }
  return out;
}

/* ---------- light: additive pools, the three-light rule ----------------- */
function lightPool(cx, cy, rx, ry, color, strength = 0.5, rot = 0) {
  return ellipse(cx, cy, rx, ry, color,
    `opacity="${strength}" transform="rotate(${rot} ${cx} ${cy})" filter="url(#softGlow)"`);
}
function godRay(x, y, w, h, color, o = 0.18, skew = 90) {
  return poly([[x, y], [x + w, y], [x + w + skew, y + h], [x + skew, y + h]], color,
    `opacity="${o}" filter="url(#softGlow)"`);
}
function lanternGlow(x, y, r = 90, o = 0.55) {
  return ellipse(x, y, r, r * 0.9, P.lantern, `opacity="${o}" filter="url(#softGlow)"`) +
    ellipse(x, y, r * 2.1, r * 1.8, P.lantern, `opacity="${o * 0.34}" filter="url(#softGlow)"`);
}

/* ---------- dust motes: the town's signature little particles ---------- */
function motes(t, x, y, w, h, n = 26, seed = 3, color = '#d8cbb4', speed = 26) {
  const rnd = rngAt(seed);
  let out = '';
  for (let i = 0; i < n; i++) {
    const px = x + rnd() * w;
    const py = y + rnd() * h;
    const ph = rnd() * 6.28;
    const sp = 0.5 + rnd();
    const yy = py - ((t * speed * sp + ph * 30) % (h + 40));
    const xx = px + Math.sin(t * 0.7 * sp + ph) * 12;
    const r = 1.2 + rnd() * 2.2;
    const a = 0.20 + 0.4 * (0.5 + 0.5 * Math.sin(t * 2 * sp + ph));
    out += circle(xx, yy < y ? y + h : yy, r, color, `opacity="${a.toFixed(2)}"`);
  }
  return out;
}

/* ---------- pixel font (channel captions) -------------------------------- */
const GLYPHS = {
  A: ['.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
  B: ['####.', '#...#', '#...#', '####.', '#...#', '#...#', '####.'],
  C: ['.####', '#....', '#....', '#....', '#....', '#....', '.####'],
  D: ['####.', '#...#', '#...#', '#...#', '#...#', '#...#', '####.'],
  E: ['#####', '#....', '#....', '####.', '#....', '#....', '#####'],
  F: ['#####', '#....', '#....', '####.', '#....', '#....', '#....'],
  G: ['.####', '#....', '#....', '#.###', '#...#', '#...#', '.####'],
  H: ['#...#', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
  I: ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '#####'],
  J: ['..###', '...#.', '...#.', '...#.', '...#.', '#..#.', '.##..'],
  K: ['#...#', '#..#.', '#.#..', '##...', '#.#..', '#..#.', '#...#'],
  L: ['#....', '#....', '#....', '#....', '#....', '#....', '#####'],
  M: ['#...#', '##.##', '#.#.#', '#...#', '#...#', '#...#', '#...#'],
  N: ['#...#', '##..#', '#.#.#', '#..##', '#...#', '#...#', '#...#'],
  O: ['.###.', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
  P: ['####.', '#...#', '#...#', '####.', '#....', '#....', '#....'],
  Q: ['.###.', '#...#', '#...#', '#...#', '#.#.#', '#..#.', '.##.#'],
  R: ['####.', '#...#', '#...#', '####.', '#.#..', '#..#.', '#...#'],
  S: ['.####', '#....', '#....', '.###.', '....#', '....#', '####.'],
  T: ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
  U: ['#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
  V: ['#...#', '#...#', '#...#', '#...#', '#...#', '.#.#.', '..#..'],
  W: ['#...#', '#...#', '#...#', '#.#.#', '#.#.#', '##.##', '#...#'],
  X: ['#...#', '#...#', '.#.#.', '..#..', '.#.#.', '#...#', '#...#'],
  Y: ['#...#', '#...#', '.#.#.', '..#..', '..#..', '..#..', '..#..'],
  Z: ['#####', '....#', '...#.', '..#..', '.#...', '#....', '#####'],
  0: ['.###.', '#...#', '#..##', '#.#.#', '##..#', '#...#', '.###.'],
  1: ['..#..', '.##..', '..#..', '..#..', '..#..', '..#..', '.###.'],
  2: ['.###.', '#...#', '....#', '...#.', '..#..', '.#...', '#####'],
  3: ['####.', '....#', '....#', '.###.', '....#', '....#', '####.'],
  4: ['#...#', '#...#', '#...#', '#####', '....#', '....#', '....#'],
  5: ['#####', '#....', '####.', '....#', '....#', '#...#', '.###.'],
  6: ['.###.', '#....', '#....', '####.', '#...#', '#...#', '.###.'],
  7: ['#####', '....#', '...#.', '..#..', '.#...', '.#...', '.#...'],
  8: ['.###.', '#...#', '#...#', '.###.', '#...#', '#...#', '.###.'],
  9: ['.###.', '#...#', '#...#', '.####', '....#', '....#', '.###.'],
  '.': ['.....', '.....', '.....', '.....', '.....', '.##..', '.##..'],
  ',': ['.....', '.....', '.....', '.....', '.##..', '..#..', '.#...'],
  "'": ['..#..', '..#..', '.....', '.....', '.....', '.....', '.....'],
  '!': ['..#..', '..#..', '..#..', '..#..', '..#..', '.....', '..#..'],
  '?': ['.###.', '#...#', '....#', '...#.', '..#..', '.....', '..#..'],
  '-': ['.....', '.....', '.....', '#####', '.....', '.....', '.....'],
  ':': ['.....', '.##..', '.##..', '.....', '.##..', '.##..', '.....'],
};

/* Draws one line of pixel text anchored at (x, y) = centre top. */
function pixelText(str, cx, y, px = 9, color = '#ffffff', opts = {}) {
  const text = String(str).toUpperCase();
  const adv = 6 * px;
  const widths = text.split('').map(c => (c === ' ' ? 3 * px : adv));
  const total = widths.reduce((a, b) => a + b, 0) - px;
  let x = cx - total / 2;
  let out = '';
  const outline = opts.outline ?? 3;
  let body = '';
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    const glyph = GLYPHS[ch];
    if (glyph) {
      for (let r = 0; r < 7; r++) {
        for (let c = 0; c < 5; c++) {
          if (glyph[r][c] === '#') body += rect(x + c * px, y + r * px, px, px, color);
        }
      }
    }
    x += widths[i];
  }
  if (outline) {
    // cheap but effective: draw the same shape offset in 8 directions
    let o = '';
    const offs = [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, -1], [-1, 1], [1, 1]];
    let xx = cx - total / 2;
    for (let i = 0; i < text.length; i++) {
      const glyph = GLYPHS[text[i]];
      if (glyph) for (const [dx, dy] of offs) {
        for (let r = 0; r < 7; r++) for (let c = 0; c < 5; c++) {
          if (glyph[r][c] === '#') o += rect(xx + c * px + dx * outline, y + r * px + dy * outline, px, px, opts.outlineColor || '#000000');
        }
      }
      xx += widths[i];
    }
    out += o;
  }
  return out + body;
}

/* Word-wrap a caption line into 1-2 rows that fit the frame. */
function wrapCaption(text, maxChars = 16) {
  const words = text.toUpperCase().split(/\s+/);
  const rows = [];
  let cur = '';
  for (const w of words) {
    if ((cur + ' ' + w).trim().length > maxChars && cur) { rows.push(cur); cur = w; }
    else cur = (cur + ' ' + w).trim();
  }
  if (cur) rows.push(cur);
  return rows.slice(0, 2);
}

/* ---------- camera ------------------------------------------------------- */
/* Continuous choreography: every shot declares a camera object of keyframes
   { t, x, y, z } and we lerp between them, so nothing is ever a static card. */
const CAM = {
  mk(keys) { return keys; },
  at(keys, u) {
    if (!keys || !keys.length) return { x: W / 2, y: H * 0.52, z: 1 };
    if (u <= keys[0].t) return keys[0];
    if (u >= keys[keys.length - 1].t) return keys[keys.length - 1];
    let i = 0;
    while (i < keys.length - 1 && keys[i + 1].t < u) i++;
    const a = keys[i], b = keys[i + 1];
    const raw = (u - a.t) / Math.max(1e-6, b.t - a.t);
    const k = (b.ease || smooth)(raw);
    return {
      x: lerp(a.x, b.x, k), y: lerp(a.y, b.y, k), z: lerp(a.z, b.z, k),
      rot: lerp(a.rot || 0, b.rot || 0, k),
      shake: lerp(a.shake || 0, b.shake || 0, k),
    };
  },
  apply(cam, inner, extra = '') {
    return groupCam(cam, inner) + extra;
  },
};

function groupCam(cam, inner) {
  const { x, y, z, rot = 0 } = cam;
  // camera looks at (x,y); scaling z is the zoom. Rotate is used sparingly.
  const tx = W / 2, ty = H / 2;
  return `<g transform="translate(${tx} ${ty}) rotate(${(rot).toFixed(2)}) scale(${z.toFixed(4)}) translate(${(-x).toFixed(2)} ${(-y).toFixed(2)})">${inner}</g>`;
}

/* handheld: never a dead frame, but never seasick either */
function handheld(t, amp = 3.2) {
  const x = Math.sin(t * 1.7) * amp + Math.sin(t * 3.9 + 1.1) * amp * 0.35;
  const y = Math.cos(t * 1.31 + 0.6) * amp * 0.8 + Math.sin(t * 2.7) * amp * 0.25;
  return { x, y };
}

/* camera shake for impacts (cave-in, tremors) */
function shakeXY(t, amt, seed = 2) {
  if (amt <= 0) return { x: 0, y: 0 };
  const r = rngAt(Math.floor(t * 30) + seed * 991);
  return { x: (r() - 0.5) * amt * 2, y: (r() - 0.5) * amt * 2 };
}

/* ---------- vignette + grain + letterbox --------------------------------- */
function postFX(t, opts = {}) {
  const v = opts.vignette ?? 0.42;
  return `
    <defs>
      <radialGradient id="vig" cx="50%" cy="46%" r="72%">
        <stop offset="55%" stop-color="#000" stop-opacity="0"/>
        <stop offset="100%" stop-color="#000" stop-opacity="${v}"/>
      </radialGradient>
    </defs>
    <rect width="${W}" height="${H}" fill="url(#vig)" pointer-events="none"/>`;
}

function fadeLayer(alpha) {
  if (alpha <= 0.001) return '';
  return `<rect width="${W}" height="${H}" fill="#000" opacity="${alpha.toFixed(3)}"/>`;
}
