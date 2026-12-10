/* ============================================================================
   ACT 3 SHOT LIST — "FINDING HIM" (beats 28-50)
   The rescue is a chain of small physical events; none of them are skipped.
   Camera logic: tunnel shots stay low and tight, the reveal opens up, then
   closes back in on hands and faces for the embrace.
   ========================================================================== */

function cartRocks() {
  let o = '';
  const r = rngAt(151);
  for (let i = 0; i < 7; i++) o += ellipse(420 + r() * 220, 1205 + r() * 60, 16 + r() * 12, 10 + r() * 8, shade(P.stone, 0.8 + r() * 0.35));
  return o;
}

const SHOTS_A3 = [

/* 28. I squeezed inside with a lantern. */
{
  id: 'a3-28', beat: 28, audio: 'b28.mp3', minDur: 2.8, act: 3,
  caption: "I squeezed inside with a lantern.",
  captionBeats: [{t:0.25,text:"I SQUEEZED INSIDE"},{t:1.05,text:"WITH A LANTERN."}],
  set: (t) => setTunnel(t, { blocked: 0.2 }),
  cam: (u) => [
    { t: 0, x: 540, y: 1200, z: 1.30 },
    { t: 1, x: 540, y: 1230, z: 1.52 },
  ],
  cast: (u) => {
    const k = clamp(u, 0, 1);
    return [{ who: 'kid', x: lerp(700, 520, k), y: 1430, s: 0.92, pose: {
      face: -1, lean: 0.42, walk: 1, phase: u * 5, armR: 1.6, carry: 2, headTilt: 0.1 } }];
  },
  fx: (u, t) => motes(t, 300, 900, 500, 500, 12, 111, '#ffcf9a', 14),
},

/* 29. The blacksmith followed with wooden beams. */
{
  id: 'a3-29', beat: 29, audio: 'b29.mp3', minDur: 2.8, act: 3,
  caption: "The blacksmith followed with wooden beams.",
  captionBeats: [{t:0.25,text:"THE BLACKSMITH"},{t:0.95,text:"FOLLOWED"},{t:1.5,text:"WITH WOODEN BEAMS."}],
  set: (t) => setTunnel(t, { blocked: 0.2 }),
  cam: (u) => [
    { t: 0, x: 640, y: 1230, z: 1.34 },
    { t: 1, x: 600, y: 1250, z: 1.44 },
  ],
  cast: (u) => {
    const k = clamp(u, 0, 1);
    return [{ who: 'smith', x: lerp(900, 720, k), y: 1450, s: 1.0, pose: {
      face: -1, lean: 0.34, walk: 1, phase: u * 5, armR: 1.3, carry: 3, headTilt: 0.08 } }];
  },
  fx: () => '',
},

/* 30. The passage was almost blocked with gravel. */
{
  id: 'a3-30', beat: 30, audio: 'b30.mp3', minDur: 3.0, act: 3,
  caption: "The passage was almost blocked with gravel.",
  captionBeats: [{t:0.25,text:"THE PASSAGE WAS"},{t:1.0,text:"ALMOST BLOCKED"},{t:1.6,text:"WITH GRAVEL."}],
  set: (t) => setTunnel(t, { blocked: 0.85 }),
  cam: (u) => [
    { t: 0, x: 540, y: 1220, z: 1.40 },
    { t: 1, x: 560, y: 1250, z: 1.58 },
  ],
  cast: () => [
    { who: 'kid', x: 560, y: 1440, s: 0.9, pose: { face: -1, lean: 0.35, armR: 1.4, headTilt: 0.1 } },
  ],
  fx: (u, t) => dustBurst(t, 540, 1200, 0.5, 121),
},

/* 31. I pushed through, one block at a time. */
{
  id: 'a3-31', beat: 31, audio: 'b31.mp3', minDur: 3.2, act: 3,
  caption: "I pushed through, one block at a time.",
  captionBeats: [{t:0.25,text:"I PUSHED THROUGH,"},{t:1.15,text:"ONE BLOCK"},{t:1.7,text:"AT A TIME."}],
  set: (t, u) => setTunnel(t, { blocked: 0.85 - u * 0.55 }),
  cam: (u) => [
    { t: 0, x: 540, y: 1240, z: 1.52 },
    { t: 1, x: 540, y: 1250, z: 1.42 },
  ],
  cast: (u) => {
    const push = Math.sin(u * Math.PI * 6);
    return [{ who: 'kid', x: 540 + push * 6, y: 1440, s: 0.92, pose: {
      face: -1, lean: 0.45 + push * 0.06, armR: 1.5 + push * 0.3, brow: 0.5, mouth: 'open' } }];
  },
  fx: (u, t) => {
    let out = '';
    // a block leaves the pile on each push
    for (let i = 0; i < 4; i++) {
      const start = 0.12 + i * 0.2;
      if (u > start) {
        const k = clamp((u - start) / 0.3, 0, 1);
        const r = rngAt(130 + i);
        out += cube(lerp(700, 880, k), lerp(1200, 1380, k), 24, shade(P.stone, 0.9), {});
        out += rect(700 + r() * 60, 1220 + k * 120, 4, 5, P.dust, `opacity="${(0.6 * (1 - k)).toFixed(2)}"`);
      }
    }
    out += dustBurst(t, 620, 1250, 0.45, 131);
    return out;
  },
},

/* 32. Then I heard three taps, much closer. */
{
  id: 'a3-32', beat: 32, audio: 'b32.mp3', minDur: 3.0, act: 3,
  caption: "Then I heard three taps, much closer.",
  captionBeats: [{t:0.3,text:"THEN I HEARD"},{t:0.95,text:"THREE TAPS,"},{t:1.6,text:"MUCH CLOSER."}],
  set: (t) => setTunnel(t, { blocked: 0.4 }),
  cam: (u) => [
    { t: 0, x: 540, y: 1250, z: 1.50 },
    { t: 1, x: 540, y: 1240, z: 1.64 },
  ],
  cast: (u) => [
    { who: 'kid', x: 540, y: 1440, s: 0.92, pose: {
      face: -1, lean: 0.2, armR: 0.6, headTilt: -0.2, blink: u > 0.5 ? 0.1 : 0, brow: 0.6 } },
  ],
  fx: (u) => {
    let out = '';
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.3 + i * 0.12)) / 0.32;
      if (age > 0 && age < 1) {
        out += circle(400, 1180, 24 + age * 130, 'none',
          `stroke="#ffd9a0" stroke-width="${(4 * (1 - age)).toFixed(1)}" opacity="${(0.45 * (1 - age)).toFixed(2)}"`);
        out += circle(400, 1180, 10 + age * 60, 'none',
          `stroke="#ffd9a0" stroke-width="${(3 * (1 - age)).toFixed(1)}" opacity="${(0.3 * (1 - age)).toFixed(2)}"`);
      }
    }
    return out;
  },
},

/* 33. I tapped back. */
{
  id: 'a3-33', beat: 33, audio: 'b33.mp3', minDur: 2.8, act: 3,
  caption: "I tapped back.",
  captionBeats: [{t:0.4,text:"I TAPPED BACK."}],
  set: (t) => setTunnel(t, { blocked: 0.4 }),
  cam: (u) => [
    { t: 0, x: 560, y: 1300, z: 1.70 },
    { t: 1, x: 566, y: 1310, z: 1.86 },
  ],
  cast: (u) => {
    const hit = Math.sin(u * Math.PI * 6);
    return [{ who: 'kid', x: 560, y: 1440, s: 0.94, pose: {
      face: -1, lean: 0.2, armR: 1.2 + hit * 0.4, headTilt: -0.1, brow: 0.4 } }];
  },
  fx: (u) => {
    let out = '';
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.16 + i * 0.14)) / 0.2;
      if (age > 0 && age < 1) out += knockFX(410, 1210, age, 1, 0.75);
    }
    return out;
  },
},

/* 34. A reply came from behind a pile of stone. */
{
  id: 'a3-34', beat: 34, audio: 'b34.mp3', minDur: 3.0, act: 3,
  caption: "A reply came from behind a pile of stone.",
  captionBeats: [{t:0.3,text:"A REPLY"},{t:0.85,text:"CAME FROM BEHIND"},{t:1.6,text:"A PILE OF STONE."}],
  set: (t) => setTunnel(t, { blocked: 0.75 }),
  cam: (u) => [
    { t: 0, x: 480, y: 1250, z: 1.60 },
    { t: 1, x: 430, y: 1230, z: 1.74 },
  ],
  cast: () => [],
  fx: (u) => {
    let out = '';
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.36 + i * 0.13)) / 0.3;
      if (age > 0 && age < 1) {
        out += circle(400, 1200, 20 + age * 100, 'none',
          `stroke="#ffd9a0" stroke-width="${(3.4 * (1 - age)).toFixed(1)}" opacity="${(0.42 * (1 - age)).toFixed(2)}"`);
      }
    }
    return out;
  },
},

/* 35. His minecart was wedged beneath a fallen beam. */
{
  id: 'a3-35', beat: 35, audio: 'b35.mp3', minDur: 3.4, act: 3,
  caption: "His minecart was wedged beneath a fallen beam.",
  captionBeats: [{t:0.3,text:"HIS MINECART"},{t:1.05,text:"WAS WEDGED"},{t:1.65,text:"BENEATH A FALLEN BEAM."}],
  set: (t) => setMineDeep(t, { collapse: 0.55, light: 1, tremor: 0 }),
  cam: (u) => [
    { t: 0, x: 560, y: 1240, z: 0.98 },
    { t: 0.5, x: 555, y: 1270, z: 1.08 },
    { t: 1, x: 548, y: 1285, z: 1.16 },
  ],
  cast: (u, t) => [
    // the brother, pinned on his back with one arm up against the beam
    { who: 'brother', x: 560, y: 1410, s: 1.02, pose: {
        lie: 1, face: -1, armL: 2.1 + Math.sin(t * 1.6) * 0.06, brow: 0.7, mouth: 'open',
        headTilt: -0.12 } },
  ],
  fx: (u, t) => {
    // the overturned cart, one wheel still turning slowly
    const spin = t * 0.7;
    let out = '';
    out += g(
      rect(380, 1180, 300, 120, '#6e6a66') +
      rect(380, 1180, 300, 16, '#8a8682') +
      rect(380, 1290, 300, 12, '#4e4a46') +
      rect(400, 1200, 260, 80, '#3f2d21') +
      cartRocks()
    , 'transform="rotate(-16 530 1240)"');
    out += circle(420, 1310, 34, 'none', `stroke="#4e4a46" stroke-width="9" transform="rotate(${spin} 420 1310)"`);
    out += circle(640, 1310, 34, 'none', `stroke="#4e4a46" stroke-width="9" transform="rotate(${-spin} 640 1310)"`);
    // the fallen beam pinning it
    out += rect(300, 1090, 520, 60, P.beam);
    out += rect(300, 1090, 520, 14, shade(P.beam, 1.16));
    out += rect(300, 1140, 520, 12, shade(P.beam, 0.72));
    out += path('M700 1090 l-24 60 l34 20', 'none', 'stroke="#33241a" stroke-width="5"');
    return out + dustBurst(t, 520, 1200, 0.4, 141);
  },
},

/* 36. My brother was trapped behind it. */
{
  id: 'a3-36', beat: 36, audio: 'b36.mp3', minDur: 3.4, act: 3,
  caption: "My brother was trapped behind it.",
  captionBeats: [{t:0.3,text:"MY BROTHER"},{t:1.0,text:"WAS TRAPPED"},{t:1.6,text:"BEHIND IT."}],
  set: (t) => setMineDeep(t, { collapse: 1, light: 0.8, tremor: 0 }),
  cam: (u) => [
    { t: 0, x: 560, y: 1250, z: 1.34 },
    { t: 0.5, x: 585, y: 1260, z: 1.52 },
    { t: 1, x: 610, y: 1270, z: 1.66 },
  ],
  cast: (u) => {
    const weak = Math.sin(u * 4) * 0.06;
    return [{ who: 'brother', x: 700, y: 1420, s: 0.86, pose: {
      face: -1, sit: 0.6, lean: -0.3, armR: 1.1 + weak, headDrop: 0.3, mouth: 'sad', brow: -0.5,
      blink: 0.4 } }];
  },
  // a warm slit of lantern light falls on him through the gap
  fx: (u, t) => `
    ${poly([[560, 1000], [660, 1000], [760, 1450], [520, 1450]], '#ffcf9a', 'opacity=".13" filter="url(#softGlow)"')}
    ${motes(t, 540, 1050, 260, 380, 14, 161, '#ffd9a0', 9)}
  `,
},

/* 37. He was alive, but the support above him was splitting. */
{
  id: 'a3-37', beat: 37, audio: 'b37.mp3', minDur: 3.6, act: 3,
  caption: "He was alive, but the support above him was splitting.",
  captionBeats: [{t:0.25,text:"HE WAS ALIVE,"},{t:1.15,text:"BUT THE SUPPORT"},{t:1.9,text:"ABOVE HIM WAS SPLITTING."}],
  set: (t) => setMineDeep(t, { collapse: 1, light: 0.9, tremor: 0 }),
  cam: (u) => [
    { t: 0, x: 700, y: 1350, z: 1.70 },
    { t: 0.5, x: 700, y: 1150, z: 1.90 },
    { t: 1, x: 690, y: 1080, z: 1.76 },   // tilts from his face up to the cracked beam
  ],
  cast: () => [
    { who: 'brother', x: 700, y: 1420, s: 0.86, pose: {
      face: -1, sit: 0.6, lean: -0.25, armR: 1.0, headTilt: -0.3, mouth: 'open', brow: 0.4 } },
  ],
  fx: (u) => {
    // the split in the beam widens as he watches it
    const k = clamp(u * 1.4, 0, 1);
    return `
      ${path(`M640 900 l${8 + k * 6} 40 l-10 34 l${10 + k * 8} 36`, 'none', `stroke="#1d140d" stroke-width="${(4 + k * 5).toFixed(1)}" stroke-linecap="round"`)}
      ${k > 0.5 ? rect(628, 906, 4, 6, P.dust, 'opacity=".6"') : ''}
    `;
  },
},

/* 38. The blacksmith tried moving the beam. The ceiling shifted. */
{
  id: 'a3-38', beat: 38, audio: 'b38.mp3', minDur: 3.8, act: 3,
  caption: "The blacksmith tried moving the beam. The ceiling shifted.",
  captionBeats: [{t:0.25,text:"THE BLACKSMITH TRIED"},{t:1.2,text:"MOVING THE BEAM."},{t:2.1,text:"THE CEILING SHIFTED."}],
  set: (t, u) => setMineDeep(t, { collapse: 1, light: 1, tremor: clamp((u - 0.55) * 2.4, 0, 1) }),
  cam: (u) => [
    { t: 0, x: 520, y: 1200, z: 1.34 },
    { t: 0.55, x: 560, y: 1180, z: 1.46 },
    { t: 1, x: 560, y: 1160, z: 1.52, shake: 6 },
  ],
  shake: (u) => (u > 0.55 ? 7 * Math.sin(u * 40) : 0),
  cast: (u) => {
    const push = ease.inOut(clamp(u / 0.55, 0, 1));
    return [
      { who: 'smith', x: 420, y: 1450, s: 1.06, pose: {
        face: 1, lean: 0.3, armR: 1.5 + push * 0.3, brow: 0.4, mouth: 'open' } },
      { who: 'kid', x: 700, y: 1460, s: 0.9, pose: { face: -1, armR: 0.4, headTilt: -0.2, brow: 0.5 } },
    ];
  },
  fx: (u, t) => {
    let out = '';
    if (u > 0.55) {
      const k = clamp((u - 0.55) / 0.45, 0, 1);
      out += dustBurst(t, 560, 800, 1.1, 171);
      for (let i = 0; i < 10; i++) {
        const r = rngAt(180 + i);
        out += cube(220 + r() * 640, 700 + k * (300 + r() * 260), 20 + r() * 16, P.stoneDark);
      }
    }
    return out;
  },
},

/* 39. We couldn't just pull him out. */
{
  id: 'a3-39', beat: 39, audio: 'b39.mp3', minDur: 3.0, act: 3,
  caption: "We couldn't just pull him out.",
  captionBeats: [{t:0.3,text:"WE COULDN'T"},{t:0.95,text:"JUST PULL HIM OUT."}],
  set: (t) => setMineDeep(t, { collapse: 1, light: 0.85 }),
  cam: (u) => [
    { t: 0, x: 560, y: 1300, z: 1.44 },
    { t: 1, x: 566, y: 1320, z: 1.52 },
  ],
  cast: () => [
    { who: 'smith', x: 460, y: 1450, s: 1.04, pose: { face: 1, headDrop: 0.2, armR: 0.1, mouth: 'sad', brow: -0.4 } },
    { who: 'kid', x: 660, y: 1455, s: 0.9, pose: { face: -1, headDrop: 0.2, armR: 0.1, mouth: 'sad', brow: -0.4 } },
  ],
  fx: (u, t) => dustBurst(t, 560, 900, 0.4, 191),
},

/* 40. I spotted an empty cart and spare beams. */
{
  id: 'a3-40', beat: 40, audio: 'b40.mp3', minDur: 3.2, act: 3,
  caption: "I spotted an empty cart and spare beams.",
  captionBeats: [{t:0.3,text:"I SPOTTED"},{t:0.9,text:"AN EMPTY CART"},{t:1.6,text:"AND SPARE BEAMS."}],
  set: (t) => setMineDeep(t, { collapse: 1, light: 1 }),
  cam: (u) => [
    { t: 0, x: 620, y: 1300, z: 1.40 },
    { t: 0.5, x: 760, y: 1330, z: 1.58 },
    { t: 1, x: 880, y: 1330, z: 1.64 },
  ],
  cast: (u) => [
    { who: 'kid', x: 600, y: 1460, s: 0.9, pose: { face: 1, armR: 1.2, headTilt: -0.2, brow: 0.6, mouth: 'open' } },
  ],
  fx: () => `
    <!-- the empty cart, parked and waiting -->
    ${rect(860, 1280, 200, 90, '#6e6a66')}
    ${rect(860, 1280, 200, 12, '#8a8682')}
    ${rect(876, 1296, 168, 58, '#3a2e24')}
    ${circle(896, 1376, 22, 'none', 'stroke="#4e4a46" stroke-width="7"')}
    ${circle(1024, 1376, 22, 'none', 'stroke="#4e4a46" stroke-width="7"')}
    <!-- spare supports leaning on the wall -->
    ${rect(700, 1150, 26, 300, P.beam)}
    ${rect(736, 1170, 26, 280, shade(P.beam, 1.1))}
    ${rect(772, 1190, 26, 260, shade(P.beam, 0.92))}
  `,
},

/* 41. He wedged a beam in place. I braced it with the cart. */
{
  id: 'a3-41', beat: 41, audio: 'b41.mp3', minDur: 4.0, act: 3,
  caption: "He wedged a beam in place. I braced it with the cart.",
  captionBeats: [{t:0.25,text:"HE WEDGED"},{t:0.85,text:"A BEAM IN PLACE."},{t:1.85,text:"I BRACED IT"},{t:2.45,text:"WITH THE CART."}],
  set: (t, u) => setMineDeep(t, { collapse: 1, light: 1 }),
  cam: (u) => [
    { t: 0, x: 620, y: 1200, z: 1.38 },
    { t: 0.5, x: 640, y: 1220, z: 1.46 },
    { t: 1, x: 660, y: 1240, z: 1.42 },
  ],
  cast: (u) => {
    const wedge = ease.inOut(clamp(u / 0.55, 0, 1));
    const brace = ease.out(clamp((u - 0.55) / 0.45, 0, 1));
    return [
      { who: 'smith', x: 500, y: 1450, s: 1.06, pose: {
        face: 1, lean: 0.2, armR: lerp(1.0, 1.9, wedge), brow: 0.4 } },
      { who: 'kid', x: 760, y: 1455, s: 0.9, pose: {
        face: -1, lean: 0.3, armR: lerp(0.4, 1.7, brace), brow: 0.5, mouth: 'open' } },
    ];
  },
  fx: (u, t) => {
    const wedge = clamp(u / 0.55, 0, 1);
    const brace = clamp((u - 0.55) / 0.45, 0, 1);
    return `
      ${rect(690, 700 + (1 - wedge) * 300, 34, 620, P.beam)}
      ${rect(690, 700 + (1 - wedge) * 300, 10, 620, shade(P.beam, 1.2))}
      ${rect(640, 690 + (1 - wedge) * 300, 140, 26, shade(P.beam, 1.1))}
      ${g(rect(0, 0, 190, 86, '#6e6a66') + rect(0, 0, 190, 12, '#8a8682') + circle(30, 96, 21, 'none', 'stroke="#4e4a46" stroke-width="7"') + circle(160, 96, 21, 'none', 'stroke="#4e4a46" stroke-width="7"'),
        `transform="translate(${lerp(900, 700, brace).toFixed(1)} ${lerp(1290, 1300, brace).toFixed(1)})"`)}
      ${dustBurst(t, 700, 1100, 0.4, 201)}
    `;
  },
},

/* 42. It held just long enough. */
{
  id: 'a3-42', beat: 42, audio: 'b42.mp3', minDur: 3.2, act: 3,
  caption: "It held just long enough.",
  captionBeats: [{t:0.3,text:"IT HELD"},{t:1.0,text:"JUST LONG ENOUGH."}],
  set: (t) => setMineDeep(t, { collapse: 1, light: 1 }),
  cam: (u) => [
    { t: 0, x: 700, y: 1000, z: 1.54 },
    { t: 0.6, x: 700, y: 1020, z: 1.66 },
    { t: 1, x: 700, y: 1030, z: 1.60 },
  ],
  cast: () => [],
  fx: (u, t) => {
    // the beam bows under load, shed a little dust, then holds
    const bow = Math.sin(u * Math.PI) * 5;
    let out = `
      ${path(`M690 700 q${bow} 300 ${bow * 1.4} 620`, 'none', 'stroke="#7a5636" stroke-width="30" stroke-linecap="round"')}
      ${path(`M690 700 q${bow} 300 ${bow * 1.4} 620`, 'none', 'stroke="#8a6440" stroke-width="10" stroke-linecap="round" opacity=".7"')}
    `;
    for (let i = 0; i < 8; i++) {
      const r = rngAt(210 + i);
      out += rect(640 + r() * 120, 720 + r() * 120 + ((t * 60 + r() * 300) % 400), 3, 5, P.dust, 'opacity=".45"');
    }
    return out;
  },
},

/* 43. We cleared the stones one by one. */
{
  id: 'a3-43', beat: 43, audio: 'b43.mp3', minDur: 3.2, act: 3,
  caption: "We cleared the stones one by one.",
  captionBeats: [{t:0.25,text:"WE CLEARED"},{t:0.95,text:"THE STONES"},{t:1.5,text:"ONE BY ONE."}],
  set: (t, u) => setMineDeep(t, { collapse: Math.max(0.25, 1 - u * 0.8), light: 1 }),
  cam: (u) => [
    { t: 0, x: 560, y: 1250, z: 1.40 },
    { t: 1, x: 540, y: 1260, z: 1.50 },
  ],
  cast: (u) => [
    { who: 'smith', x: 460, y: 1450, s: 1.04, pose: { face: 1, armR: 1.5 + Math.sin(u * 22) * 0.5, lean: 0.2 } },
    { who: 'kid', x: 640, y: 1455, s: 0.9, pose: { face: -1, armR: 1.5 + Math.sin(u * 22 + 1) * 0.5, lean: 0.2 } },
  ],
  fx: (u, t) => dustBurst(t, 550, 1200, 0.5, 221),
},

/* 44. Then the whole tunnel shook again. */
{
  id: 'a3-44', beat: 44, audio: 'b44.mp3', minDur: 3.4, act: 3,
  caption: "Then the whole tunnel shook again.",
  captionBeats: [{t:0.25,text:"THEN THE WHOLE"},{t:0.95,text:"TUNNEL SHOOK"},{t:1.55,text:"AGAIN."}],
  set: (t, u) => setMineDeep(t, { collapse: 0.4, light: 0.9, tremor: clamp(u * 1.6, 0, 1) }),
  cam: (u) => [
    { t: 0, x: 560, y: 1200, z: 1.36 },
    { t: 1, x: 560, y: 1200, z: 1.30, shake: 10 },
  ],
  shake: (u) => 11 * clamp(u * 1.4, 0, 1),
  cast: () => [
    { who: 'smith', x: 440, y: 1450, s: 1.04, pose: { face: 1, armR: 0.9, headTilt: -0.3, brow: 0.6, lean: -0.2 } },
    { who: 'kid', x: 680, y: 1455, s: 0.9, pose: { face: -1, armR: 0.9, headTilt: -0.3, brow: 0.6, lean: -0.2 } },
  ],
  fx: (u, t) => {
    let out = dustBurst(t, 560, 800, 1.3, 231);
    for (let i = 0; i < 12; i++) {
      const r = rngAt(240 + i);
      out += cube(180 + r() * 720, 620 + ((t * 300 + r() * 400) % 500), 18 + r() * 14, P.stoneDark);
    }
    return out;
  },
},

/* 45. My brother started knocking faster. */
{
  id: 'a3-45', beat: 45, audio: 'b45.mp3', minDur: 3.0, act: 3,
  caption: "My brother started knocking faster.",
  captionBeats: [{t:0.25,text:"MY BROTHER STARTED"},{t:1.1,text:"KNOCKING FASTER."}],
  set: (t) => setMineDeep(t, { collapse: 0.4, light: 0.9 }),
  cam: (u) => [
    { t: 0, x: 700, y: 1330, z: 1.62 },
    { t: 1, x: 712, y: 1330, z: 1.80 },
  ],
  cast: () => [
    { who: 'brother', x: 700, y: 1420, s: 0.9, pose: {
      face: -1, sit: 0.5, lean: -0.2, armR: 1.5, headTilt: -0.1, brow: 0.6, mouth: 'open' } },
  ],
  fx: (u) => {
    let out = '';
    // faster and faster taps
    for (let i = 0; i < 9; i++) {
      const at = 0.05 + i * 0.085 - i * i * 0.0015;
      const age = (u - at) / 0.11;
      if (age > 0 && age < 1) out += knockFX(610, 1290, age, -1, 0.42);
    }
    return out;
  },
},

/* 46. I knocked three times back. Just like always. */
{
  id: 'a3-46', beat: 46, audio: 'b46.mp3', minDur: 3.4, act: 3,
  caption: "I knocked three times back. Just like always.",
  captionBeats: [{t:0.25,text:"I KNOCKED"},{t:0.85,text:"THREE TIMES BACK."},{t:1.85,text:"JUST LIKE ALWAYS."}],
  set: (t) => setMineDeep(t, { collapse: 0.4, light: 1 }),
  cam: (u) => [
    { t: 0, x: 540, y: 1320, z: 1.60 },
    { t: 0.6, x: 560, y: 1320, z: 1.74 },
    { t: 1, x: 620, y: 1300, z: 1.60 },
  ],
  cast: () => [
    { who: 'kid', x: 560, y: 1450, s: 0.94, pose: { face: -1, armR: 1.55, lean: 0.16, brow: 0.3 } },
  ],
  fx: (u) => {
    let out = '';
    // deliberate, calm, three even taps — the same rhythm as the bedroom
    for (const at of [0.18, 0.30, 0.42]) {
      const age = (u - at) / 0.18;
      if (age > 0 && age < 1) {
        out += knockFX(470, 1300, age, 1, 0.8);
        out += circle(470, 1300, 30, '#ffd9a0', `opacity="${(0.22 * (1 - age)).toFixed(2)}" filter="url(#softGlow)"`);
      }
    }
    return out;
  },
},

/* 47. The blacksmith pulled away the last block. */
{
  id: 'a3-47', beat: 47, audio: 'b47.mp3', minDur: 3.0, act: 3,
  caption: "The blacksmith pulled away the last block.",
  captionBeats: [{t:0.25,text:"THE BLACKSMITH PULLED AWAY"},{t:1.2,text:"THE LAST BLOCK."}],
  set: (t) => setMineDeep(t, { collapse: 0.2, light: 1 }),
  cam: (u) => [
    { t: 0, x: 620, y: 1280, z: 1.50 },
    { t: 1, x: 640, y: 1260, z: 1.62 },
  ],
  cast: () => [
    { who: 'smith', x: 620, y: 1450, s: 1.06, pose: { face: 1, armR: 1.8, lean: 0.26, brow: 0.4 } },
  ],
  fx: (u) => {
    const k = clamp(u / 0.55, 0, 1);
    return `
      ${g(cube(0, 0, 58, P.stone), `transform="translate(${lerp(660, 980, ease.out(k)).toFixed(1)} ${lerp(1240, 1330, ease.out(k)).toFixed(1)}) rotate(${(k * 40).toFixed(1)})"`)}
      ${k > 0.6 ? `<rect x="640" y="1000" width="90" height="260" fill="#ffcf9a" opacity="${((k - 0.6) * 0.7).toFixed(2)}" filter="url(#softGlow)"/>` : ''}
    `;
  },
},

/* 48. My brother crawled out, covered in dust. */
{
  id: 'a3-48', beat: 48, audio: 'b48.mp3', minDur: 3.6, act: 3,
  caption: "My brother crawled out, covered in dust.",
  captionBeats: [{t:0.25,text:"MY BROTHER"},{t:0.85,text:"CRAWLED OUT,"},{t:1.6,text:"COVERED IN DUST."}],
  set: (t) => setMineDeep(t, { collapse: 0.2, light: 1 }),
  cam: (u) => [
    { t: 0, x: 640, y: 1300, z: 1.46 },
    { t: 0.5, x: 620, y: 1320, z: 1.54 },
    { t: 1, x: 600, y: 1330, z: 1.48 },
  ],
  cast: (u) => {
    const k = ease.out(clamp(u / 0.7, 0, 1));
    return [{ who: 'brother', x: lerp(720, 600, k), y: 1440, s: 0.94, pose: {
      face: -1, lean: 0.5 * (1 - k) + 0.1, walk: 1, phase: u * 4, armR: 0.9, headDrop: 0.25,
      blink: 0.3, mouth: 'sad' } }];
  },
  fx: (u, t) => dustBurst(t, 640, 1380, 0.6, 251),
},

/* 49. I ran straight to him. */
{
  id: 'a3-49', beat: 49, audio: 'b49.mp3', minDur: 2.8, act: 3,
  caption: "I ran straight to him.",
  captionBeats: [{t:0.3,text:"I RAN"},{t:0.75,text:"STRAIGHT TO HIM."}],
  set: (t) => setMineDeep(t, { collapse: 0.2, light: 1 }),
  cam: (u) => [
    { t: 0, x: 600, y: 1320, z: 1.44 },
    { t: 0.6, x: 620, y: 1340, z: 1.62 },
    { t: 1, x: 620, y: 1340, z: 1.50 },
  ],
  cast: (u) => {
    const k = ease.out(clamp(u / 0.6, 0, 1));
    return [
      { who: 'kid', x: lerp(330, 570, k), y: 1450, s: 0.98, pose: {
        face: 1, walk: 1, phase: u * 16, armR: 0.8, lean: 0.24, mouth: 'open' } },
      { who: 'brother', x: 680, y: 1440, s: 0.94, pose: {
        face: -1, armR: 0.6, lean: 0.1, mouth: 'sad', blink: 0.2 } },
    ];
  },
  fx: (u, t) => dustBurst(t, 500, 1420, 0.4, 261),
},

/* 50. He leaned his head against mine. */
{
  id: 'a3-50', beat: 50, audio: 'b50.mp3', minDur: 4.2, act: 3,
  caption: "He leaned his head against mine.",
  captionBeats: [{t:0.35,text:"HE LEANED"},{t:1.0,text:"HIS HEAD"},{t:1.55,text:"AGAINST MINE."}],
  set: (t) => setMineDeep(t, { collapse: 0.2, light: 0.95 }),
  cam: (u) => [
    { t: 0, x: 620, y: 1330, z: 1.70 },
    { t: 0.55, x: 620, y: 1345, z: 1.94 },
    { t: 1, x: 620, y: 1350, z: 2.06 },     // slow push in, let the embrace breathe
  ],
  cast: (u) => {
    const k = ease.inOut(clamp((u - 0.05) / 0.5, 0, 1));
    return [
      { who: 'kid', x: 566, y: 1450, s: 0.98, pose: {
        face: 1, armR: 1.1, lean: lerp(0.1, 0.34, k), headTilt: lerp(0.05, 0.4, k),
        mouth: 'sad', blink: 0.35 } },
      { who: 'brother', x: 690, y: 1442, s: 0.96, pose: {
        face: -1, armR: lerp(0.4, 1.0, k), lean: lerp(0.1, 0.3, k), headTilt: lerp(0, -0.34, k),
        mouth: 'sad', blink: 0.3, headDrop: 0.06 } },
    ];
  },
  fx: (u, t) => `
    ${lightPool(628, 1250, 300, 240, '#ffcf9a', 0.16)}
    ${motes(t, 480, 1100, 320, 380, 12, 271, '#ffd9a0', 7)}
  `,
},

];
