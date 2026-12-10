/* ============================================================================
   SETS — six distinct places, built from blocks.
   AGENTS.md SCENE_REUSE: the bedroom is the only set we revisit, and every
   return is story-motivated (bed kept, night knock, morning return, final
   pull-back). Everything else is a different district of the same village.
   Coordinates are stage space; GROUND = 1560 for exteriors.
   ========================================================================== */

/* ---------------- shared: house exterior block --------------------------- */
function house(x, y, w, h, opts = {}) {
  const wall = opts.wall || '#c2a887';
  const roof = opts.roof || '#8a4a3a';
  const lit = opts.lit ?? false;
  const s = 34;
  let out = '';
  // body
  out += blockWall(x, y, Math.round(w / s), Math.round(h / s), s, wall, opts.seed || 11);
  // roof: stepped voxel gable
  const steps = 4;
  for (let i = 0; i < steps; i++) {
    const inset = i * s * 0.9;
    out += rect(x - s + inset, y - (i + 1) * s * 0.82, w + s * 2 - inset * 2, s * 0.86,
      shade(roof, 1 - i * 0.06));
    out += rect(x - s + inset, y - (i + 1) * s * 0.82, w + s * 2 - inset * 2, 5, shade(roof, 0.78));
  }
  // door
  const dw = s * 1.5, dh = s * 2.1;
  const dx = opts.doorX ?? (x + w * 0.5 - dw / 2);
  out += rect(dx, y + h - dh, dw, dh, '#4b3524');
  out += rect(dx + 4, y + h - dh + 4, dw - 8, dh - 4, '#6b4a2f');
  out += circle(dx + dw - 11, y + h - dh * 0.45, 3, '#d9b56a');
  // windows
  const win = (wx, wy, ww, wh) => {
    let o = rect(wx - 4, wy - 4, ww + 8, wh + 8, '#54402c');
    o += rect(wx, wy, ww, wh, lit ? '#ffcf7a' : '#22303f');
    o += rect(wx, wy, ww, wh, lit ? '#ffe6b0' : '#2b3d4f', `opacity="${lit ? 0.75 : 0.6}"`);
    o += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, '#54402c', 4);
    o += line(wx, wy + wh / 2, wx + ww, wy + wh / 2, '#54402c', 4);
    if (lit) o += lightPool(wx + ww / 2, wy + wh / 2, ww * 1.4, wh * 1.4, '#ffb066', 0.32);
    return o;
  };
  if (!opts.noWindows) {
    out += win(x + w * 0.14, y + h * 0.26, s * 1.3, s * 1.1);
    if (w > s * 5) out += win(x + w * 0.72, y + h * 0.26, s * 1.3, s * 1.1);
  }
  return out;
}

/* ---------------- 1. VILLAGE STREET (dusk) ------------------------------- */
function setStreet(t, opts = {}) {
  const lanterns = opts.lanterns ?? true;
  let out = '';
  // sky: dusk gradient + moon
  out += rect(0, 0, W, GROUND + 400, '#141b2e');
  out += rect(0, 0, W, 900, '#1b2440');
  out += ellipse(W * 0.74, 380, 74, 74, P.moon, 'opacity=".95"');
  out += circle(W * 0.74, 380, 190, P.moon, 'opacity=".10" filter="url(#softGlow)"');
  out += circle(W * 0.74 - 22, 356, 15, '#93b4d8', 'opacity=".5"');
  out += circle(W * 0.74 + 18, 402, 10, '#93b4d8', 'opacity=".4"');
  // far hills
  out += poly([[0, 940], [180, 830], [420, 950], [620, 860], [860, 960], [1080, 880], [1080, 1200], [0, 1200]], '#1a2b2a');
  // distant roofs silhouette
  for (let i = 0; i < 7; i++) {
    const x = -40 + i * 170, h = 120 + (i % 3) * 40;
    out += rect(x, 1140 - h, 150, h, '#20303a');
    out += poly([[x - 8, 1140 - h], [x + 75, 1140 - h - 46], [x + 158, 1140 - h]], '#263a44');
  }
  // street ground
  out += rect(0, 1420, W, 500, '#4a4038');
  out += blockWall(0, 1420, 32, 14, 34, '#5a4e42', 77, { jitter: 0.1, speckle: false });
  out += rect(0, 1420, W, 10, '#6b5d4e');
  // cobble road band
  out += rect(0, 1600, W, 320, '#3d3630');
  for (let i = 0; i < 26; i++) {
    const r = rngAt(900 + i);
    out += ellipse(r() * W, 1620 + r() * 260, 26 + r() * 22, 9 + r() * 6, '#4a4239', 'opacity=".65"');
  }
  // houses: left cluster and right cluster, leaving the street centre open
  out += house(-60, 1180, 440, 250, { wall: '#b89a78', roof: '#7d4436', lit: true, seed: 21 });
  out += house(700, 1200, 430, 230, { wall: '#a98d70', roof: '#6f4a5a', lit: true, seed: 33, noWindows: false });
  out += house(240, 1290, 300, 160, { wall: '#c0a486', roof: '#80603a', lit: false, seed: 44, noWindows: true });
  // far well
  out += rect(520, 1470, 96, 70, '#6b6157');
  out += rect(510, 1462, 116, 14, '#8a8078');
  out += line(520, 1462, 520, 1400, '#6b4a2f', 6);
  out += line(616, 1462, 616, 1400, '#6b4a2f', 6);
  out += poly([[512, 1404], [568, 1372], [624, 1404]], '#7d4436');
  // lantern posts
  if (lanterns) {
    for (const [lx, ly] of [[120, 1200], [960, 1220], [420, 1330]]) {
      out += line(lx, ly + 120, lx, ly - 60, '#3a2f28', 9);
      out += line(lx, ly - 60, lx + 34, ly - 60, '#3a2f28', 8);
      out += lanternSprite(lx + 34, ly - 44, 13, t + lx, 1);
      out += lightPool(lx + 34, ly - 20, 190, 150, '#ffb066', 0.16);
    }
  }
  out += motes(t, 0, 900, W, 800, 22, 7, '#cfd8dc', 18);
  return out;
}

/* ---------------- 2. BEDROOM (the anchor set) ---------------------------- */
function setBedroom(t, opts = {}) {
  const night = opts.night ?? true;
  const bedKept = opts.bedKept ?? true;
  const lanternOn = opts.lanternOn ?? true;
  const dawn = opts.dawn ?? false;
  let out = '';

  const wall = night ? '#3a2a20' : (dawn ? '#5a4232' : '#4a362a');
  // back wall
  out += plankWall(0, 260, W, 1180, wall, 5, { plankH: 52 });
  // wall trim / wainscot
  out += rect(0, 1200, W, 60, shade(wall, 0.8));
  out += rect(0, 1200, W, 8, shade(wall, 1.15));
  // floor
  out += rect(0, 1260, W, 660, night ? '#2a1f18' : '#3a2b20');
  out += plankWall(0, 1300, W, 620, night ? '#33251c' : '#473324', 9, { plankH: 64 });
  out += rect(0, 1256, W, 8, shade(wall, 0.7));

  // window (cold moon / warm dawn) — the film's cold key
  const wx = 760, wy = 420, ww = 240, wh = 220;
  out += rect(wx - 12, wy - 12, ww + 24, wh + 24, '#2a1f18');
  out += rect(wx, wy, ww, wh, dawn ? '#ffcf9a' : '#20334d');
  out += rect(wx, wy, ww, wh, dawn ? '#ffd9a0' : '#2c4463', 'opacity=".9"');
  if (!dawn) {
    out += circle(wx + ww * 0.72, wy + wh * 0.3, 26, '#dbe8ff', 'opacity=".9"');
    for (let i = 0; i < 8; i++) {
      const r = rngAt(70 + i);
      out += circle(wx + r() * ww, wy + r() * wh, 1.6, '#ffffff', 'opacity=".6"');
    }
  }
  out += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, '#2a1f18', 10);
  out += line(wx, wy + wh / 2, wx + ww, wy + wh / 2, '#2a1f18', 10);
  out += rect(wx - 18, wy + wh + 10, ww + 36, 16, '#3a2b20');
  // window light spill on the floor
  out += poly([[wx - 30, wy + wh], [wx + ww + 30, wy + wh], [wx + ww + 150, 1560], [wx - 120, 1560]],
    dawn ? '#ffcf9a' : '#a9c9ff', `opacity="${dawn ? 0.10 : 0.055}" filter="url(#softGlow)"`);

  // two beds, side by side against the shared wall
  const bed = (bx, by, label, untouched) => {
    let o = '';
    // frame
    o += rect(bx - 10, by + 60, 420, 30, '#3a2b20');
    o += rect(bx, by, 400, 80, shade(P.bedWood, 0.9));
    // headboard (this is the wall the boys knock on)
    o += rect(bx - 24, by - 150, 30, 240, P.bedWood);
    o += rect(bx - 24, by - 150, 30, 240, shade(P.bedWood, 1.15), 'opacity=".5"');
    // mattress
    o += rect(bx + 20, by + 6, 360, 62, '#b9b2a4');
    // blanket: the untouched one stays perfectly flat, the used one is rumpled
    const bl = untouched ? P.blanketA : P.blanketB;
    o += rect(bx + 20, by + 18, 360, 54, bl);
    o += rect(bx + 20, by + 18, 360, 10, shade(bl, 1.16));
    o += rect(bx + 20, by + 62, 360, 10, shade(bl, 0.78));
    if (!untouched) {
      // rumpled: two soft folds, still made, not slept in
      o += rect(bx + 210, by + 24, 150, 40, shade(bl, 1.07), 'rx="12"');
      o += rect(bx + 120, by + 30, 90, 30, shade(bl, 0.94), 'rx="10"');
      o += line(bx + 60, by + 26, bx + 190, by + 26, shade(bl, 1.2), 3, 'opacity=".5"');
    } else {
      o += line(bx + 150, by + 18, bx + 150, by + 72, shade(bl, 0.84), 3, 'opacity=".75"');
      o += line(bx + 34, by + 46, bx + 128, by + 46, shade(bl, 0.88), 2, 'opacity=".5"');
    }
    // pillow
    o += rect(bx + 26, by - 6, 96, 40, P.pillow, 'rx="8"');
    o += rect(bx + 26, by + 20, 96, 12, shade(P.pillow, 0.82), 'rx="6"');
    // legs
    o += rect(bx + 4, by + 88, 16, 40, shade(P.bedWood, 0.8));
    o += rect(bx + 380, by + 88, 16, 40, shade(P.bedWood, 0.8));
    return o;
  };
  out += bed(120, 1330, 'kid', false);
  out += bed(600, 1330, 'brother', !bedKept);

  // rug between beds
  out += ellipse(560, 1600, 210, 54, '#5a3f46', 'opacity=".75"');
  out += ellipse(560, 1600, 168, 38, '#6d4c55', 'opacity=".8"');

  // the shared batten between the two beds: this is the wall they knock on
  out += rect(534, 1096, 52, 320, '#6b4a2f');
  out += rect(534, 1096, 52, 320, '#8a6440', 'opacity=".45"');
  out += rect(534, 1096, 10, 320, '#8a6440');
  out += rect(534, 1096, 52, 14, '#523a29');
  out += rect(534, 1400, 52, 16, '#523a29');
  // worn patch where two kids have tapped it for years
  out += ellipse(560, 1290, 22, 34, '#9c7550', 'opacity=".45"');
  out += line(560, 1262, 560, 1320, '#523a29', 2, 'opacity=".35"');
  // the crack above it: the source of the dust in act two
  out += path('M560 1100 l-13 -46 l15 -38 l-9 -44', 'none', 'stroke="#221a14" stroke-width="5" stroke-linecap="round"');
  out += path('M560 1100 l-13 -46 l15 -38 l-9 -44', 'none', 'stroke="#5a4433" stroke-width="1.6" stroke-linecap="round" opacity=".55"');

  // wardrobe + shelf detail (medium props)
  out += rect(40, 560, 220, 640, '#3d2c20');
  out += rect(52, 574, 196, 280, '#4a3526');
  out += rect(52, 868, 196, 300, '#4a3526');
  out += line(150, 578, 150, 1150, '#2c2018', 5);
  out += circle(138, 860, 6, '#c9a227');
  out += circle(162, 860, 6, '#c9a227');
  out += rect(40, 540, 220, 24, '#523a29');

  // lantern on a hook (the warm practical)
  out += line(940, 1240, 940, 1180, '#2a1f18', 5);
  if (lanternOn) {
    out += lanternSprite(940, 1216, 15, t, 1);
    out += lightPool(940, 1330, 330, 260, '#ffb066', 0.20);
    out += godRay(880, 1230, 120, 400, '#ffb066', 0.07, 60);
  }

  // mood: cold from window, warm from lantern
  out += rect(0, 0, W, H, '#0a1220', `opacity="${night ? 0.18 : 0}"`);
  out += motes(t, 200, 700, 700, 800, 16, 12, '#e6dcc6', 12);
  return out;
}

/* ---------------- 3. MINE MOUTH (surface, sealed) ------------------------ */
function setMineMouth(t, opts = {}) {
  const sealed = opts.sealed ?? true;
  const broken = opts.broken ?? false;
  let out = '';
  // hillside
  out += rect(0, 0, W, H, '#20262a');
  out += rect(0, 0, W, 700, '#2a3340');
  out += poly([[0, 900], [260, 700], [520, 880], [820, 690], [1080, 860], [1080, 1560], [0, 1560]], '#3d4a3a');
  out += poly([[0, 1000], [300, 820], [640, 1010], [900, 830], [1080, 980], [1080, 1560], [0, 1560]], '#4a5642');
  // rock face around the shaft
  out += blockWall(150, 700, 22, 26, 34, '#6b6560', 91, { jitter: 0.16 });
  // the arch / entrance
  const ax = 330, ay = 1010, aw = 420, ah = 420;
  out += rect(ax - 30, ay - 40, aw + 60, ah + 60, '#4a4540');
  out += rect(ax, ay, aw, ah, '#0a0c10');
  out += rect(ax + 16, ay + 16, aw - 32, ah - 32, '#131619');
  // timber portal
  out += rect(ax - 26, ay - 10, 26, ah + 30, P.beam);
  out += rect(ax + aw, ay - 10, 26, ah + 30, P.beam);
  out += rect(ax - 40, ay - 44, aw + 80, 34, shade(P.beam, 1.1));
  out += rect(ax - 40, ay - 44, aw + 80, 8, shade(P.beam, 0.8));
  // rails running into the dark
  out += line(ax + aw * 0.36, ay + ah, ax + aw * 0.30, ay + ah + 220, P.rail, 7);
  out += line(ax + aw * 0.62, ay + ah, ax + aw * 0.68, ay + ah + 220, P.rail, 7);
  for (let i = 0; i < 6; i++) {
    const yy = ay + ah + 20 + i * 36;
    const k = i / 6;
    out += rect(lerp(ax + aw * 0.36, ax + aw * 0.30, k) - 14, yy, lerp(ax + aw * 0.62, ax + aw * 0.68, k) - lerp(ax + aw * 0.36, ax + aw * 0.30, k) + 28, 9, '#5b4a3a');
  }
  if (sealed) {
    // barrier: planks + rope + warning sign
    for (let i = 0; i < 3; i++) {
      const y0 = ay + 120 + i * 110;
      out += rect(ax - 50, y0, aw + 100, 26, '#8a6440');
      out += rect(ax - 50, y0, aw + 100, 7, '#a37a4f');
      out += rect(ax - 50, y0 + 20, aw + 100, 5, '#5c3f27');
    }
    out += rect(ax + aw * 0.34, ay + 40, 110, 80, '#c9a227');
    out += rect(ax + aw * 0.34 + 6, ay + 46, 98, 68, '#e0bb45');
    out += pixelText('!', ax + aw * 0.34 + 55, ay + 54, 7, '#3a2f14');
  }
  if (broken) {
    // rubble pouring out of the mouth + hole in the barrier
    for (let i = 0; i < 26; i++) {
      const r = rngAt(400 + i);
      const rx = ax + r() * aw;
      const ry = ay + ah - 30 - r() * 160;
      const sz = 16 + r() * 26;
      out += cube(rx, ry, sz, shade(P.stoneDark, 0.9 + r() * 0.3));
    }
  }
  // ambient: cool night + one warm lantern by the sign
  out += rect(0, 0, W, H, '#0a1220', 'opacity=".22"');
  out += motes(t, 200, 900, 700, 700, 18, 31, '#cfd8dc', 14);
  return out;
}

/* ---------------- 4. DEEP SHAFT (mine interior) -------------------------- */
function setMineDeep(t, opts = {}) {
  const collapse = opts.collapse ?? 0;     // 0..1 how blocked it is
  const lightLevel = opts.light ?? 1;
  const tremor = opts.tremor ?? 0;
  let out = '';
  // cave void
  out += rect(0, 0, W, H, '#080a0d');
  // back rock — kept low-contrast so the actors stay the brightest thing
  out += rect(-40, 300, W + 80, 1300, '#3b3835');
  out += blockWall(-40, 300, 36, 38, 34, '#43403c', 71, { jitter: 0.10, speckle: false });
  // side tunnels / depth
  out += rect(0, 900, W, 120, '#4a4540', 'opacity=".5"');
  // ceiling with rough blocks
  for (let i = 0; i < 16; i++) {
    const r = rngAt(120 + i);
    out += cube(i * 70 - 20, 250 + r() * 60, 70, shade('#4f4a46', 0.9 + r() * 0.25));
  }
  // timber supports (the ones that matter later)
  const post = (px, broken2 = false) => {
    let o = '';
    o += rect(px, 760, 34, 620, P.beam);
    o += rect(px, 760, 34, 620, shade(P.beam, 1.12), 'opacity=".35"');
    o += rect(px, 760, 34, 12, shade(P.beam, 0.75));
    if (broken2) {
      o += poly([[px + 34, 1140], [px + 120, 1230], [px + 232, 1210], [px + 250, 1150]],
        shade(P.beam, 0.95));
      o += rect(px + 34, 1100, 220, 46, shade(P.beam, 1.05));
      o += path(`M${px + 80} ${1100} l30 30 l-40 20 l34 26`, 'none', 'stroke="#3a2a1a" stroke-width="4"');
    }
    return o;
  };
  out += post(70);
  out += post(980);
  // beam across the top, visibly cracked
  out += rect(70, 740, 960, 44, P.beam);
  out += rect(70, 740, 960, 10, shade(P.beam, 1.15));
  out += path('M620 740 l24 46 l-30 18 l22 44', 'none', 'stroke="#2e2116" stroke-width="6" stroke-linecap="round"');
  out += path('M760 740 l-16 40 l26 22 l-14 42', 'none', 'stroke="#2e2116" stroke-width="5" stroke-linecap="round"');

  // rails on the floor
  out += line(120, 1420, 1000, 1380, P.rail, 8);
  out += line(120, 1462, 1000, 1422, P.rail, 8);
  for (let i = 0; i < 22; i++) {
    out += rect(110 + i * 42, 1414 + (i * -1.6), 16, 54, '#4f4032');
  }
  out += rect(0, 1400, W, 520, '#3a332c');
  out += blockWall(0, 1400, 32, 16, 34, '#4a423a', 55, { jitter: 0.14 });

  // mid-ground: a second rock plane and a broken timber, giving the space depth
  out += rect(0, 830, 300, 520, '#4a4642', 'opacity=".85"');
  out += rect(780, 830, 300, 520, '#4a4642', 'opacity=".85"');
  out += rect(0, 830, 300, 50, '#565049');
  out += rect(780, 830, 300, 50, '#565049');
  out += path('M120 1340 l24 -180 l-40 -120 l52 -160', 'none', 'stroke="#33241a" stroke-width="16" stroke-linecap="round" opacity=".9"');
  out += path('M120 1340 l24 -180 l-40 -120 l52 -160', 'none', 'stroke="#6b4a2f" stroke-width="7" stroke-linecap="round" opacity=".8"');
  // a dark foreground lip: separates the floor from the rubble mass
  out += rect(0, 1250, W, 170, '#2b2621');
  out += rect(0, 1250, W, 10, '#3f3832');
  // the collapse: a wall of rubble sealing the passage
  if (collapse > 0) {
    for (let i = 0; i < 46; i++) {
      const r = rngAt(600 + i);
      const rx = 240 + r() * 620;
      const ry = 1420 - r() * 640 * collapse;
      const sz = 16 + r() * 22;
      out += cube(rx, ry, sz, shade(r() > 0.5 ? P.stone : P.stoneDark, 0.62 + r() * 0.3));
    }
    // the pile sits in shadow, the people are lit
    out += ellipse(540, 1150, 420, 340, '#0a0c10', 'opacity=".55" filter="url(#softGlow)"');
    out += ellipse(540, 1180, 380, 300, P.dust, `opacity="${(0.08 * collapse).toFixed(2)}" filter="url(#softGlow)"`);
  }
  // lantern light from the near side
  if (lightLevel > 0) {
    out += lightPool(560, 1500, 620, 420, P.lantern, 0.22 * lightLevel);
    out += godRay(430, 760, 260, 760, P.lantern, 0.05 * lightLevel, 120);
  }
  // tremor: extra falling grit
  if (tremor > 0) {
    const r = rngAt(Math.floor(t * 12));
    for (let i = 0; i < 24; i++) {
      const px = r() * W, py = 300 + r() * 700;
      out += rect(px, py + ((t * 240) % 500), 4, 6, P.dust, `opacity="${0.5 * tremor}"`);
    }
  }
  out += motes(t, 100, 700, 800, 800, 26, 44, '#cfc4ae', 20);
  // cold rim from a crack in the roof (three-light rule: warm lantern + cold rim)
  out += godRay(760, 260, 110, 700, '#a9c9ff', 0.06, 40);
  out += ellipse(815, 300, 150, 60, '#a9c9ff', 'opacity=".10" filter="url(#softGlow)"');
  return out;
}

/* ---------------- 5. FORGE (blacksmith) ---------------------------------- */
function setForge(t) {
  let out = '';
  out += plankWall(0, 200, W, 1240, '#3a2a20', 17, { plankH: 56 });
  out += rect(0, 1240, W, 680, '#2c211a');
  out += plankWall(0, 1280, W, 640, '#382a20', 23, { plankH: 60 });
  // forge hearth with living coals
  out += blockWall(600, 940, 12, 9, 40, '#5a5048', 133, { jitter: 0.18 });
  out += rect(600, 940, 480, 360, '#3a342e');
  const fire = 0.8 + 0.2 * Math.sin(t * 7.3);
  out += rect(640, 1180, 400, 90, '#2a1a12');
  for (let i = 0; i < 16; i++) {
    const r = rngAt(700 + i);
    out += ellipse(660 + r() * 360, 1200 + r() * 50, 12 + r() * 18, 8 + r() * 10,
      mix('#ff6a1e', '#ffd166', r()), `opacity="${(0.55 + 0.45 * fire).toFixed(2)}"`);
  }
  out += lightPool(840, 1180, 460, 360, '#ff8a3c', 0.36 * fire);
  out += godRay(700, 900, 260, 640, '#ff8a3c', 0.10 * fire, 90);
  // anvil
  out += rect(220, 1300, 180, 26, '#4a4a4e');
  out += rect(250, 1326, 120, 70, '#3c3c40');
  out += poly([[220, 1300], [180, 1288], [188, 1316], [220, 1316]], '#5a5a60');
  out += rect(240, 1396, 140, 34, '#2e2e32');
  // hung tools
  for (let i = 0; i < 4; i++) {
    const x = 120 + i * 90;
    out += line(x, 420, x, 640, '#4a3a2a', 5);
    out += poly([[x - 16, 640], [x + 16, 640], [x + 10, 740], [x - 10, 740]], '#6b6b70');
  }
  // workbench with spare beams (they matter later)
  out += rect(60, 1180, 300, 30, '#6b4a2f');
  out += rect(80, 1210, 24, 180, '#5a3f27');
  out += rect(316, 1210, 24, 180, '#5a3f27');
  out += rect(84, 1150, 250, 30, '#8a6440');
  out += rect(90, 1120, 230, 30, '#744f31');
  // window for a cold rim
  out += rect(820, 320, 190, 170, '#22303f');
  out += rect(820, 320, 190, 170, '#2c4463', 'opacity=".85"');
  out += line(915, 320, 915, 490, '#3a2a20', 8);
  out += poly([[820, 490], [1010, 490], [1060, 780], [770, 780]], '#a9c9ff', 'opacity=".07" filter="url(#softGlow)"');
  out += motes(t, 100, 600, 800, 700, 18, 66, '#e8dcc2', 22);
  return out;
}

/* ---------------- 6. PORCH (mum + lantern) ------------------------------- */
function setPorch(t, opts = {}) {
  const lit = opts.lit ?? true;
  const night = opts.night ?? true;
  let out = '';
  out += rect(0, 0, W, H, night ? '#11203a' : '#2a3550');
  out += circle(180, 300, 70, '#dbe8ff', 'opacity=".16" filter="url(#softGlow)"');
  // house facade
  out += house(60, 620, 960, 780, {
    wall: '#b89a78', roof: '#7d4436', lit: lit, seed: 141, doorX: 470,
  });
  // porch deck + posts
  out += rect(0, 1400, W, 240, '#5a4632');
  for (let i = 0; i < 20; i++) out += line(i * 60, 1400, i * 60, 1640, '#4a3a2a', 3);
  out += rect(90, 1080, 30, 320, '#6b4a2f');
  out += rect(960, 1080, 30, 320, '#6b4a2f');
  out += rect(60, 1050, 960, 40, '#7a5636');
  // steps down to the road
  out += rect(300, 1640, 480, 30, '#6b5a46');
  out += rect(340, 1670, 400, 30, '#5d4e3c');
  out += rect(380, 1700, 320, 30, '#4f4234');
  // the lantern by the door — the film's warmest object
  const lx = 640, ly = 1160;
  out += line(lx - 40, 1120, lx + 10, 1120, '#3a2f28', 7);
  out += line(lx - 40, 1120, lx - 40, 1150, '#3a2f28', 6);
  if (lit) {
    out += lanternSprite(lx, ly, 20, t, 1.15);
    out += lightPool(lx, ly + 120, 460, 380, '#ffb066', 0.30);
    out += lightPool(lx, ly + 260, 300, 200, '#ffb066', 0.16);
    out += godRay(lx - 120, ly, 240, 620, '#ffb066', 0.07, 80);
  }
  // little bench by the door (mum sits/wait here)
  out += rect(760, 1300, 240, 24, '#6b4a2f');
  out += rect(780, 1324, 18, 90, '#5a3f27');
  out += rect(962, 1324, 18, 90, '#5a3f27');
  out += motes(t, 100, 700, 800, 800, 16, 88, '#e8dcc2', 12);
  return out;
}

/* ---------------- 7. DRAINAGE TUNNEL ------------------------------------- */
function setTunnel(t, opts = {}) {
  const blocked = opts.blocked ?? 0;    // 0..1 gravel in the way
  const beam = opts.beam ?? 0;          // 0..1 new support added
  let out = '';
  out += rect(0, 0, W, H, '#07090c');
  // narrowing perspective: nested frames
  for (let i = 0; i < 5; i++) {
    const k = i / 5;
    const inset = 60 + i * 92;
    const col = mix('#4a443e', '#14100d', k * 0.7);
    out += rect(inset, 480 + i * 66, W - inset * 2, 980 - i * 90, col);
    out += rect(inset + 14, 496 + i * 66, W - inset * 2 - 28, 950 - i * 90, mix('#332c26', '#0c0a08', k));
  }
  // centre void where the passage continues
  out += rect(390, 900, 300, 420, '#05070a');
  // wet floor
  out += rect(0, 1420, W, 500, '#2a2622');
  out += ellipse(540, 1520, 380, 70, P.water, 'opacity=".16"');
  // dripping water (the clue!)
  const drip = (t * 0.9) % 1;
  out += ellipse(300, 900 + drip * 560, 6, 9, '#9fd4e6', `opacity="${(0.7 * (1 - drip)).toFixed(2)}"`);
  out += circle(300, 1466, 6 + drip * 14, 'none', `stroke="#9fd4e6" stroke-width="2" opacity="${(0.5 * (1 - drip)).toFixed(2)}"`);
  out += ellipse(300, 1400, 60, 16, P.water, 'opacity=".10"');
  // gravel blocking the way
  if (blocked > 0) {
    for (let i = 0; i < 40; i++) {
      const r = rngAt(800 + i);
      const px = 330 + r() * 420;
      const py = 1400 - r() * 520 * blocked;
      const sz = 14 + r() * 22;
      out += cube(px, py, sz, shade(r() > 0.5 ? P.stone : P.dirtDark, 0.8 + r() * 0.45));
    }
  }
  if (beam > 0) {
    out += rect(430, 900, 30, 520, mix(P.beam, '#8a6440', 0.3), `opacity="${beam.toFixed(2)}"`);
    out += rect(650, 900, 30, 520, mix(P.beam, '#8a6440', 0.3), `opacity="${beam.toFixed(2)}"`);
    out += rect(410, 880, 300, 30, mix(P.beam, '#9a7048', 0.3), `opacity="${beam.toFixed(2)}"`);
  }
  out += lightPool(540, 1200, 520, 420, P.lantern, 0.24);
  out += motes(t, 200, 700, 700, 700, 20, 99, '#cfc4ae', 16);
  return out;
}

/* ---------------- overlays ----------------------------------------------- */
function chapterCard(num, label, alpha) {
  if (alpha <= 0.002) return '';
  return g(
    rect(0, 0, W, H, '#05070a', `opacity="${(0.55 * alpha).toFixed(3)}"`) +
    pixelText(`ACT ${num}`, W / 2, 880, 11, '#ffd84d', `opacity="${alpha.toFixed(2)}"`) +
    pixelText(label, W / 2, 1000, 7, '#e8dcc2', `opacity="${alpha.toFixed(2)}"`)
  );
}
