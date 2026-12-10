/* ============================================================================
   CAST — one rig, four persistent characters.
   Blocks only; pixel faces; every limb is authored, nothing is a static card.
   AGENTS.md: never pop the cast in/out. All four are declared once and
   positioned per shot, so they are the SAME bodies in every scene.
   ========================================================================== */

/* Character definitions stay identical across the whole film. */
const CASTDEF = {
  kid: {
    name: 'kid', h: 300, skin: P.skinKid, hair: P.hair,
    shirt: '#7a5c3e', shirtDark: '#5d452e', pants: '#3f4a5a', shoes: '#2b2b2b',
    eye: '#20303f', face: 'kid', build: 1,
  },
  brother: {
    name: 'brother', h: 360, skin: P.skinTeen, hair: '#3b2314',
    shirt: '#3f6b5f', shirtDark: '#2f5249', pants: '#4a4030', shoes: '#2b2b2b',
    eye: '#20303f', face: 'teen', build: 1.04,
  },
  mum: {
    name: 'mum', h: 340, skin: P.skinMum, hair: P.hairMum,
    shirt: P.mumDress, shirtDark: '#52374a', pants: '#52374a', shoes: '#3a2b2b',
    eye: '#2b2430', face: 'mum', build: 0.96,
  },
  smith: {
    name: 'smith', h: 370, skin: P.skinSmith, hair: '#2a1c12',
    shirt: '#6b4630', shirtDark: '#4a2f20', pants: '#3a2f28', shoes: '#241c17',
    eye: '#1d1a16', face: 'smith', build: 1.12,
  },
};

/* A character occupies a 2:1 voxel-ish body built from rounded blocks.
   pose = { walk:0..1, armSwing, lean, headTilt, reach, knock, carry, ... } */
const ACTOR_SCALE = 1.85;   // one global size so marks stay readable in metres

function drawActor(who, x, y, sIn, pose = {}, t = 0) {
  const d = CASTDEF[who];
  if (!d) return { svg: '', hand: { x, y }, head: { x, y }, shoulder: { x, y } };
  const s = (sIn ?? 1) * ACTOR_SCALE;
  const walk = pose.walk || 0;               // 0..1 cycle amplitude
  const ph = pose.phase ?? 0;                // cycle phase
  const lean = pose.lean || 0;               // torso lean (rad)
  const armL = pose.armL ?? 0;               // forward/back arm angle
  const armR = pose.armR ?? 0;
  const headTilt = pose.headTilt || 0;
  const knock = pose.knock || 0;             // 0..1 arm raised to tap
  const sit = pose.sit || 0;                 // 0..1 seated (legs forward)
  const reach = pose.reach || 0;
  const carry = pose.carry || 0;
  const bodyBob = walk ? Math.sin(ph * Math.PI * 2) * 2.2 : (pose.bob || 0);

  const sgn = pose.face === -1 ? -1 : 1;     // -1 = facing left
  const H0 = d.h * s;
  const bw = 26 * s * d.build;               // body width
  const bh = 34 * s;                         // torso height
  const headS = 17 * s;                      // head half-size
  const legH = 30 * s;
  const armH = 30 * s;

  const sitAmt = clamp(sit, 0, 1);
  // sitting: the hips meet the mattress (y IS the mattress line), legs under the blanket
  const hipY = lerp(y - legH - bodyBob, y - 20 * s, sitAmt);
  const shoulderY = hipY - bh;
  const headY = shoulderY - headS - 2 * s;

  const skin = d.skin, skinDark = shade(d.skin, 0.82);
  const shirt = d.shirt, shirtDark = d.shirtDark;

  let out = '';

  /* ---------------- far arm (behind body) ---------------- */
  const farArmA = -armL * 0.9 + (walk ? Math.sin(ph * Math.PI * 2 + Math.PI) * 0.5 * walk : 0);
  out += drawArm(x - sgn * (bw * 0.55), shoulderY + 3 * s, s, farArmA - Math.PI / 2, shade(shirt, 0.86), skinDark, armH, 0.85);

  /* ---------------- legs ---------------- */
  const stepA = walk ? Math.sin(ph * Math.PI * 2) * 0.55 * walk : 0;
  const stepB = walk ? Math.sin(ph * Math.PI * 2 + Math.PI) * 0.55 * walk : 0;
  if (sitAmt > 0.55 && pose.blanket) {
    // blanket over the lap, one knee bump — reads as a kid sitting up in bed
    out += ellipse(x + sgn * bw * 0.5, y + 34 * s, bw * 0.9, 30 * s, '#8fa6b4', 'opacity=".95"');
    out += ellipse(x + sgn * bw * 0.95, y + 26 * s, bw * 0.4, 20 * s, '#9db4c2', 'opacity=".9"');
  } else if (sitAmt > 0) {
    out += drawSeatLeg(x - sgn * bw * 0.34, hipY, s, sgn, shade(d.pants, 0.88), skinDark, sitAmt, legH);
    out += drawSeatLeg(x + sgn * bw * 0.34, hipY - 2 * s, s, sgn, d.pants, skin, sitAmt, legH);
  } else {
    out += drawLeg(x - sgn * bw * 0.32, hipY, s, sgn, stepB, shade(d.pants, 0.88), skinDark, legH, d.shoes);
    out += drawLeg(x + sgn * bw * 0.32, hipY - 2 * s, s, sgn, stepA, d.pants, skin, legH, d.shoes);
  }

  /* ---------------- torso ---------------- */
  const lx = Math.sin(lean) * bh * 0.5;
  out += rect(x - bw / 2 + lx * 0.3, shoulderY, bw, bh, shirt);
  out += rect(x - bw / 2 + lx * 0.3, shoulderY, bw, 5 * s, shade(shirt, 1.12));
  out += rect(x - bw / 2 + lx * 0.3, shoulderY + bh - 6 * s, bw, 6 * s, shirtDark);
  // collar
  out += poly([
    [x - bw * 0.18 + lx * 0.3, shoulderY],
    [x + bw * 0.18 + lx * 0.3, shoulderY],
    [x + lx * 0.3, shoulderY + 8 * s],
  ], shirtDark);

  /* ---------------- near arm ---------------- */
  const nearArmA = armR - (walk ? Math.sin(ph * Math.PI * 2) * 0.5 * walk : 0);
  let nearAngle = -Math.PI / 2 + nearArmA;
  let armLen = armH;
  let shoulderX = x + sgn * bw * 0.55;
  // Knock pose: forearm up beside the head, hand against the wall
  if (knock > 0) {
    nearAngle = lerp(-Math.PI / 2 + nearArmA, -Math.PI * 0.12 * sgn, clamp(knock, 0, 1));
    armLen = armH * 1.06;
  }
  const handPos = armEnd(shoulderX, shoulderY + 3 * s, armLen, nearAngle);
  out += drawArm(shoulderX, shoulderY + 3 * s, s, nearAngle, shirt, skin, armLen, 1);

  /* ---------------- head ---------------- */
  const hx = x + Math.sin(headTilt) * 3 * s + lx * 0.5;
  const hy = headY + (pose.headDrop || 0) * s;
  out += drawHead(d, hx, hy, headS, s, sgn, t, pose);

  /* ---------------- held props ---------------- */
  if (carry === 1) {
    // pickaxe over shoulder
    const px = x + sgn * (bw * 0.7), py = shoulderY + 4 * s;
    out += line(px - sgn * 10 * s, py + 26 * s, px + sgn * 22 * s, py - 20 * s, '#8a6a44', 6 * s);
    out += path(`M${px + sgn * 18 * s} ${py - 26 * s} l${sgn * 26 * s} ${-2 * s} l${-sgn * 4 * s} ${10 * s} l${-sgn * 22 * s} ${4 * s} z`, '#9aa3ab');
  }
  if (carry === 2) {
    // lantern hanging from the near hand
    const lx2 = handPos.x, ly2 = handPos.y + 14 * s;
    out += line(handPos.x, handPos.y, lx2, ly2, '#6b5a46', 2.4 * s);
    out += lanternSprite(lx2, ly2 + 10 * s, 12 * s, t, 0.9);
  }
  if (carry === 3) {
    // bundle of wooden beams hugged to the chest
    out += rect(x - bw * 0.85, shoulderY + 8 * s, bw * 1.7, 12 * s, '#8a6440');
    out += rect(x - bw * 0.85, shoulderY + 20 * s, bw * 1.7, 10 * s, '#744f31');
    out += line(x - bw * 0.8, shoulderY + 9 * s, x + bw * 0.8, shoulderY + 9 * s, '#5c3f27', 2 * s);
  }

  /* Lying in bed: tip the whole body onto the mattress around the hip point. */
  let wrap = `translate(${(pose.shakeX || 0).toFixed(2)} ${(pose.shakeY || 0).toFixed(2)})`;
  if (pose.lie) {
    const ang = pose.lie * 82 * sgn;      // sink back onto the pillow
    wrap += ` rotate(${ang.toFixed(2)} ${(x).toFixed(2)} ${(y).toFixed(2)})`;
  }
  /* IMPORTANT: return both the art and the anchor points, separately. */
  return {
    svg: g(out, `transform="${wrap}"`),
    hand: handPos,
    head: { x: hx, y: hy - headS * 0.4 },
    shoulder: { x: shoulderX, y: shoulderY },
  };
}

function armEnd(x, y, len, angle) {
  return { x: x + Math.cos(angle) * len, y: y + Math.sin(angle) * len };
}

function drawArm(x, y, s, angle, sleeve, skin, len, weight) {
  const w = 11 * s * weight;
  const ex = x + Math.cos(angle) * len * 0.62, ey = y + Math.sin(angle) * len * 0.62;
  const hx = x + Math.cos(angle) * len, hy = y + Math.sin(angle) * len;
  let out = line(x, y, ex, ey, sleeve, w + 3 * s);
  out += line(ex, ey, hx, hy, shade(skin, 0.92), w * 0.86 + 2 * s);
  out += circle(hx, hy, w * 0.56, skin);
  out += rect(hx - w * 0.5, hy - w * 0.22, w * 0.34, w * 0.6, shade(skin, 0.9), 'opacity=".5"');
  return out;
}

function drawLeg(x, hipY, s, sgn, step, pants, skin, legH, shoe) {
  const kneeY = hipY + legH * 0.55;
  const footX = x + step * legH * 0.55;
  const footY = hipY + legH - Math.abs(step) * 3 * s;
  let out = line(x, hipY, lerp(x, footX, 0.55), kneeY, pants, 13 * s);
  out += line(lerp(x, footX, 0.55), kneeY, footX, footY, shade(pants, 0.92), 11 * s);
  out += rect(footX - 9 * s, footY - 2 * s, 20 * s, 8 * s, shoe);
  out += rect(footX - 9 * s, footY - 2 * s, 20 * s, 2.6 * s, shade(shoe, 1.35));
  return out;
}

function drawSeatLeg(x, hipY, s, sgn, pants, skin, amount, legH) {
  const kneeX = x + sgn * 24 * s * amount;
  const kneeY = hipY + 16 * s * amount;
  const footX = kneeX + sgn * 2 * s;
  const footY = hipY + legH - 6 * s;
  let out = line(x, hipY, kneeX, kneeY, pants, 14 * s);
  out += line(kneeX, kneeY, footX, footY, shade(pants, 0.92), 11 * s);
  out += rect(footX - 8 * s, footY - 2 * s, 17 * s, 7 * s, '#2b2b2b');
  return out;
}

/* Pixel-face heads: 8x8 grid feel, but built from rects so it stays crisp. */
function drawHead(d, x, y, hs, s, sgn, t, pose) {
  let out = '';
  const skin = d.skin, skinDark = shade(d.skin, 0.86);
  const px = hs * 2 / 8;                        // one "pixel" unit

  // ears / hair mass behind
  out += rect(x - hs - 3 * s, y - hs - 2 * s, hs * 2 + 6 * s, hs * 2, d.hair);
  // face plate
  out += rect(x - hs + 1 * s, y - hs + 1 * s, hs * 2 - 2 * s, hs * 2 - 1 * s, skin);
  // jaw shade
  out += rect(x - hs + 1 * s, y + hs - hs * 0.34, hs * 2 - 2 * s, hs * 0.34 - 1 * s, skinDark);

  // hair fringe per character
  if (d.face === 'kid') {
    out += rect(x - hs - 1 * s, y - hs - 2 * s, hs * 2 + 2 * s, hs * 0.62, d.hair);
    out += rect(x - hs - 1 * s, y - hs + hs * 0.2, hs * 0.5, hs * 0.9, d.hair);
  } else if (d.face === 'teen') {
    out += rect(x - hs - 1 * s, y - hs - 3 * s, hs * 2 + 2 * s, hs * 0.75, d.hair);
    out += rect(x + hs * 0.2, y - hs + hs * 0.4, hs * 0.8, hs * 0.35, d.hair);
  } else if (d.face === 'mum') {
    out += rect(x - hs - 2 * s, y - hs - 4 * s, hs * 2 + 4 * s, hs * 0.8, d.hair);
    out += rect(x - hs - 4 * s, y - hs * 0.4, hs * 0.9, hs * 1.5, d.hair);
    out += rect(x + hs * 0.6, y - hs * 0.4, hs * 0.9, hs * 1.5, d.hair);
  } else if (d.face === 'smith') {
    out += rect(x - hs - 1 * s, y - hs - 2 * s, hs * 2 + 2 * s, hs * 0.4, d.hair);
    out += rect(x - hs + 1 * s, y + hs * 0.34, hs * 2 - 2 * s, hs * 0.5, shade(d.hair, 1.2), 'opacity=".75"'); // beard
  }

  // eyes — pixel style, both visible because the camera is always on the face
  const eyeY = y - hs * 0.16;
  const eyeDX = hs * 0.42;
  const blink = pose.blink || 0;
  const eyeH = clamp(px * 2 * (1 - blink), px * 0.35, px * 2);
  for (const e of [-1, 1]) {
    const exx = x + e * eyeDX;
    if (pose.lookX) { /* unused hook for eyelines */ }
    out += rect(exx - px, eyeY - eyeH / 2, px * 2, eyeH, '#f7f2e8');
    if (eyeH > px * 0.8) {
      out += rect(exx - px * 0.5, eyeY - eyeH / 2, px, eyeH, d.eye);
      out += rect(exx - px * 0.5, eyeY - eyeH / 2, px * 0.5, eyeH * 0.4, '#ffffff', 'opacity=".85"');
    }
  }
  // brows
  const browY = eyeY - px * 2.3;
  const browTilt = pose.brow || 0;
  out += rect(x - eyeDX - px * 1.4, browY + browTilt * px, px * 2.6, px * 0.9, shade(d.hair, 0.9));
  out += rect(x + eyeDX - px * 1.2, browY + browTilt * px, px * 2.6, px * 0.9, shade(d.hair, 0.9));

  // mouth
  const mouthY = y + hs * 0.44;
  if (pose.mouth === 'open') {
    out += rect(x - px * 1.6, mouthY, px * 3.2, px * 1.6, '#4a2b2b');
  } else if (pose.mouth === 'sad') {
    out += path(`M${x - px * 1.8} ${mouthY + px * 0.9} q${px * 1.8} ${-px * 1.4} ${px * 3.6} 0`, 'none', `stroke="#6b3f3f" stroke-width="${px * 0.8}"`);
  } else {
    out += rect(x - px * 1.4, mouthY, px * 2.8, px * 0.7, '#8a5a4a', 'opacity=".8"');
  }
  // cheek warmth
  out += rect(x - hs * 0.9, y + hs * 0.12, px * 1.4, px * 1.1, '#d98d6a', 'opacity=".22"');
  out += rect(x + hs * 0.5, y + hs * 0.12, px * 1.4, px * 1.1, '#d98d6a', 'opacity=".22"');
  return out;
}

/* ---------- props that recurringly matter -------------------------------- */
function lanternSprite(x, y, r, t, o = 1) {
  const flick = 0.82 + 0.18 * Math.sin(t * 9.1) + 0.06 * Math.sin(t * 23.3);
  return g(
    ellipse(x, y, r * 6, r * 6, P.lantern, `opacity="${(0.16 * flick * o).toFixed(3)}" filter="url(#softGlow)"`) +
    ellipse(x, y, r * 3.2, r * 3.2, P.lantern, `opacity="${(0.22 * flick * o).toFixed(3)}" filter="url(#softGlow)"`) +
    rect(x - r * 0.62, y - r * 0.9, r * 1.24, r * 1.7, '#2c2a28') +
    rect(x - r * 0.46, y - r * 0.72, r * 0.92, r * 1.34, P.lanternHot, `opacity="${(0.92 * flick).toFixed(3)}"`) +
    rect(x - r * 0.3, y - r * 0.5, r * 0.36, r * 0.9, '#fffbe8', `opacity="${flick.toFixed(3)}"`) +
    line(x - r * 0.62, y - r * 0.9, x + r * 0.62, y - r * 0.9, '#3a3634', r * 0.34) +
    line(x - r * 0.4, y - r * 1.1, x + r * 0.4, y - r * 1.1, '#3a3634', r * 0.22)
  );
}

/* The three-tap motif: impact rings + falling dust, reused everywhere. */
function knockFX(x, y, age, dir = 0, scale = 1) {
  if (age < 0 || age > 1) return '';
  let out = '';
  const a = clamp(age, 0, 1);
  for (let i = 0; i < 3; i++) {
    const r = (14 + a * 46 + i * 9) * scale;
    out += circle(x, y, r, 'none', `stroke="#e8dcc2" stroke-width="${(3.2 * (1 - a) * scale).toFixed(2)}" opacity="${(0.55 * (1 - a)).toFixed(2)}"`);
  }
  const rnd = rngAt(Math.floor(x * 7 + y));
  for (let i = 0; i < 9; i++) {
    const vx = (rnd() - 0.5) * 90 * scale + dir * 30 * scale;
    const vy = 40 * scale + rnd() * 70 * scale;
    const px = x + vx * a;
    const py = y + vy * a * a + rnd() * 10;
    out += rect(px, py, (2 + rnd() * 3) * scale, (2 + rnd() * 3) * scale, P.dust,
      `opacity="${(0.85 * (1 - a)).toFixed(2)}"`);
  }
  return out;
}

/* Dust cloud for cave-ins / tremors. */
function dustBurst(t, x, y, power = 1, seed = 5, color = P.dust) {
  const rnd = rngAt(seed);
  let out = '';
  for (let i = 0; i < 22; i++) {
    const ph = rnd() * 1.2;
    const life = 0.9 + rnd() * 0.8;
    const k = ((t * 0.75 + ph) % life) / life;
    const ang = rnd() * Math.PI * 2;
    const dist = (30 + rnd() * 120) * power * ease.out(k);
    const px = x + Math.cos(ang) * dist;
    const py = y + Math.sin(ang) * dist * 0.55 - k * 40;
    const r = (8 + rnd() * 22) * power * (0.5 + k * 1.4);
    out += circle(px, py, r, color, `opacity="${(0.30 * (1 - k)).toFixed(2)}" filter="url(#softGlow)"`);
  }
  return out;
}
