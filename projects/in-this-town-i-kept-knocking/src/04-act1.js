/* ============================================================================
   ACT 1 SHOT LIST — "THE SECRET KNOCK"
   Every shot declares: set, camera keys (continuous, never static), cast
   marks, and the physical action that the line describes.
   u = local progress 0..1 inside the shot. t = absolute seconds (for flicker,
   dust, water). Nothing here is a still card.
   ========================================================================== */

const SHOTS_A1 = [

/* ---- 1. My brother taught me a secret knock. ---------------------------- */
{
  id: 'a1-01',
  beat: 1,
  audio: 'b01.mp3',
  caption: "My brother taught me a secret knock.",
  captionBeats: [{t:0.30,text:"MY BROTHER"}, {t:0.95,text:"TAUGHT ME"}, {t:1.55,text:"A SECRET KNOCK."}],
  minDur: 2.6,
  set: (t, u) => setBedroom(t, { night: false, dawn: false, bedKept: true }),
  cam: [
    { t: 0.0, x: 520, y: 1310, z: 0.96 },
    { t: 0.55, x: 545, y: 1296, z: 1.04 },
    { t: 1.0, x: 560, y: 1282, z: 1.12 },
  ],
  cast: (u, t) => {
    const k = ease.inOut(clamp(u * 1.5, 0, 1));
    const lean = 0.10 * k;
    return [
      { who: 'brother', x: lerp(452, 466, k), y: 1450, s: 1.0, pose: {
          face: 1, knock: k, armR: lerp(0, 0.2, k), lean,
          headTilt: -0.06 * k, brow: 0.1, mouth: 'open',
        } },
      { who: 'kid', x: 232, y: 1462, s: 0.84, pose: {
          face: 1, lean: 0.06, headTilt: 0.16, armR: 0.1,
        } },
    ];
  },
  fx: (u, t) => {
    // the three taps: brother's knuckles against the shared wall
    const taps = [0.30, 0.42, 0.54];
    let out = '';
    for (const k of taps) {
      const age = (u - k) / 0.10;
      if (age > 0 && age < 1) {
        out += knockFX(556, 1300, age, 1, 0.85);
        out += circle(556, 1300, 22, '#ffffff', `opacity="${(0.30 * (1 - age)).toFixed(2)}" filter="url(#softGlow)"`);
      }
    }
    return out;
  },
},

/* ---- 2. Three quick taps meant, I'm here. ------------------------------- */
{
  id: 'a1-02',
  beat: 2,
  audio: 'b02.mp3',
  caption: "Three quick taps meant, I'm here.",
  captionBeats: [{t:0.20,text:"THREE QUICK TAPS"}, {t:1.05,text:"MEANT,"}, {t:1.55,text:"I'M HERE."}],
  minDur: 3.0,
  set: (t) => setBedroom(t, { night: false }),
  cam: [
    { t: 0.0, x: 420, y: 1230, z: 1.66 },
    { t: 0.6, x: 400, y: 1250, z: 1.80 },
    { t: 1.0, x: 380, y: 1265, z: 1.90 },
  ],
  cast: (u) => {
    const k = ease.inOut(clamp((u - 0.1) * 2.2, 0, 1));
    const knockUp = clamp((u - 0.25) * 6, 0, 1);
    return [
      { who: 'kid', x: 404, y: 1470, s: 0.88, pose: {
          face: 1, armR: lerp(0.1, 0.2, knockUp), knock: knockUp, headTilt: 0.08, brow: 0.15,
        } },
      { who: 'brother', x: 560, y: 1455, s: 0.98, pose: {
          face: -1, armR: -0.2, headTilt: -0.05, mouth: 'open', lean: 0.05,
        } },
    ];
  },
  fx: (u) => {
    let out = '';
    // kid taps low on the wall (two groups: kid first, brother answers)
    for (const k of [0.20, 0.30, 0.40]) {
      const age = (u - k) / 0.09;
      if (age > 0 && age < 1) out += knockFX(468, 1310, age, 1, 0.7);
    }
    for (const k of [0.62, 0.72, 0.82]) {
      const age = (u - k) / 0.09;
      if (age > 0 && age < 1) out += knockFX(540, 1310, age, -1, 0.7);
    }
    return out;
  },
},

/* ---- 3. The knocks helped us find each other. --------------------------- */
{
  id: 'a1-03',
  beat: 3,
  audio: 'b03.mp3',
  caption: "The knocks helped us find each other.",
  captionBeats: [{t:0.25,text:"THE KNOCKS"}, {t:0.95,text:"HELPED US"}, {t:1.60,text:"FIND EACH OTHER."}],
  minDur: 3.4,
  // montage: three quick sub-beats inside one shot, separated by clean cuts
  // implemented as segments that swap set state without a teleport.
  set: (t, u) => {
    if (u < 0.34) return setStreet(t, { lanterns: true });
    if (u < 0.67) return setStreet(t, { lanterns: true });
    return setStreet(t, { lanterns: true });
  },
  cam: (u) => {
    // three distinct pictures: wide separation -> running contact -> find
    if (u < 0.34) return [
      { t: 0, x: 540, y: 1180, z: 1.02 },
      { t: 1, x: 540, y: 1180, z: 1.06 },
    ];
    if (u < 0.67) return [
      { t: 0, x: 620, y: 1340, z: 1.5 },
      { t: 1, x: 700, y: 1360, z: 1.66 },
    ];
    return [
      { t: 0, x: 560, y: 1180, z: 1.30 },
      { t: 1, x: 540, y: 1210, z: 1.44 },
    ];
  },
  camEval(u) { return u; },
  cast: (u, t) => {
    if (u < 0.34) {
      // separated: kid far left small, brother far right small
      return [
        { who: 'kid', x: 170, y: 1470, s: 0.72, pose: { face: 1, knock: 0, armR: 0.2 } },
        { who: 'brother', x: 920, y: 1470, s: 0.76, pose: { face: -1, armR: 0.2 } },
      ];
    }
    if (u < 0.67) {
      const k = ease.out(clamp((u - 0.34) / 0.3, 0, 1));
      return [
        { who: 'kid', x: lerp(200, 470, k), y: 1430, s: 0.86, pose: {
            face: 1, walk: 1, phase: u * 7, armR: 0.5, lean: 0.12 } },
        { who: 'brother', x: lerp(880, 640, k), y: 1420, s: 0.94, pose: {
            face: -1, walk: 1, phase: u * 7 + 0.4, armR: 0.5, lean: 0.12 } },
      ];
    }
    const k = ease.out(clamp((u - 0.67) / 0.4, 0, 1));
    return [
      { who: 'kid', x: 490, y: 1420, s: 0.9, pose: { face: 1, armR: 0.3, headTilt: 0.1 } },
      { who: 'brother', x: 620, y: 1410, s: 0.98, pose: { face: -1, armR: lerp(0, -0.8, k), headTilt: -0.1 } },
    ];
  },
  fx: (u) => {
    let out = '';
    if (u < 0.34) {
      for (const k of [0.12, 0.20, 0.28]) {
        const age = (u - k) / 0.08;
        if (age > 0 && age < 1) out += knockFX(170, 1490, age, 1, 0.6);
      }
    }
    return out;
  },
},

/* ---- 4. Before bed, he tapped our wall. --------------------------------- */
{
  id: 'a1-04',
  beat: 4,
  audio: 'b04.mp3',
  caption: "Before bed, he tapped our wall.",
  captionBeats: [{t:0.30,text:"BEFORE BED,"}, {t:1.05,text:"HE TAPPED"}, {t:1.70,text:"OUR WALL."}],
  minDur: 2.8,
  set: (t) => setBedroom(t, { night: true, lanternOn: true }),
  cam: [
    { t: 0.0, x: 560, y: 1305, z: 1.20 },
    { t: 0.5, x: 560, y: 1310, z: 1.30 },
    { t: 1.0, x: 562, y: 1315, z: 1.36 },
  ],
  cast: (u, t) => {
    const settle = ease.out(clamp(u * 1.4, 0, 1));
    return [
      { who: 'brother', x: 720, y: 1356, s: 0.86, pose: {
          face: -1, sit: 1, blanket: true, armR: lerp(-0.2, 0.25, settle), headTilt: -0.10, blink: 0 } },
      { who: 'kid', x: 300, y: 1356, s: 0.82, pose: {
          face: 1, sit: 1, blanket: true, armR: -0.1, headTilt: 0.08, blink: u > 0.7 ? 0.85 : 0.05 } },
    ];
  },
  fx: (u) => {
    let out = '';
    for (const k of [0.42, 0.52, 0.62]) {
      const age = (u - k) / 0.10;
      if (age > 0 && age < 1) out += knockFX(588, 1320, age, -1, 0.6);
    }
    for (const k of [0.78, 0.86, 0.94]) {
      const age = (u - k) / 0.10;
      if (age > 0 && age < 1) out += knockFX(532, 1320, age, 1, 0.5);
    }
    return out;
  },
},

/* ---- 5. Then one morning, he went mining and never came home. ----------- */
{
  id: 'a1-05',
  beat: 5,
  audio: 'b05.mp3',
  caption: "Then one morning, he went mining and never came home.",
  captionBeats: [{t:0.25,text:"THEN ONE MORNING,"}, {t:1.20,text:"HE WENT MINING"}, {t:2.60,text:"AND NEVER CAME HOME."}],
  minDur: 4.2,
  set: (t, u) => (u < 0.52
    ? setPorch(t, { lit: false, night: false })
    : setMineMouth(t, { sealed: false })),
  cam: (u) => {
    if (u < 0.52) return [
      { t: 0, x: 540, y: 1200, z: 1.10 },
      { t: 1, x: 520, y: 1180, z: 1.20 },
    ];
    return [
      { t: 0, x: 520, y: 1100, z: 1.14 },
      { t: 1, x: 470, y: 1120, z: 1.00 },
    ];
  },
  cast: (u) => {
    if (u < 0.52) {
      const k = ease.inOut(clamp((u - 0.05) / 0.42, 0, 1));
      // brother walks out with pickaxe + lantern, cart waits; kid in doorway
      return [
        { who: 'brother', x: lerp(700, 300, k), y: 1400, s: 0.98, pose: {
            face: -1, walk: 1, phase: u * 9, armR: -0.2, carry: 1 } },
        { who: 'kid', x: 560, y: 1390, s: 0.9, pose: { face: -1, armR: 0.0, headTilt: 0.1 } },
      ];
    }
    const k = ease.inOut(clamp((u - 0.52) / 0.48, 0, 1));
    return [
      { who: 'brother', x: lerp(300, 470, k), y: 1320, s: 0.92, pose: {
          face: 1, walk: 1, phase: u * 12, armR: -0.15, carry: 2 } },
      { who: 'kid', x: 300, y: 1400, s: 0.8, pose: { face: 1, armR: 0.2, headTilt: 0.14 } },
    ];
  },
  fx: (u, t) => (u > 0.52
    ? motes(t, 400, 1100, 300, 400, 10, 21, '#8a8078', 22) : ''),
},

/* ---- 6. A cave-in sealed the lower shaft. ------------------------------- */
{
  id: 'a1-06',
  beat: 6,
  audio: 'b06.mp3',
  caption: "A cave-in sealed the lower shaft.",
  captionBeats: [{t:0.20,text:"A CAVE-IN"}, {t:0.85,text:"SEALED"}, {t:1.45,text:"THE LOWER SHAFT."}],
  minDur: 3.0,
  set: (t, u) => setMineDeep(t, {
    collapse: ease.out(clamp(u * 1.3, 0, 1)),
    light: 0.85,
    tremor: clamp(1 - u * 1.1, 0, 1),
  }),
  cam: [
    { t: 0.0, x: 540, y: 1100, z: 1.30, shake: 8 },
    { t: 0.4, x: 540, y: 1150, z: 1.10, shake: 14 },
    { t: 1.0, x: 540, y: 1200, z: 1.22, shake: 2 },
  ],
  cast: () => [],
  fx: (u, t) => {
    const sh = shakeXY(t, 9 * clamp(1.3 - u * 1.6, 0, 1), 3);
    let out = '';
    if (u < 0.9) {
      out += dustBurst(t, 540, 1200, 1.5, 9);
      out += dustBurst(t + 3, 700, 1100, 1.1, 12);
    }
    // falling rocks that land
    const r = rngAt(31);
    for (let i = 0; i < 16; i++) {
      const start = 0.02 + r() * 0.4;
      const life = 0.35;
      if (u > start) {
        const k = clamp((u - start) / life, 0, 1);
        const px = 220 + r() * 640;
        const py = 300 + (1 - ease.in(k)) * 0 + k * (900 + r() * 200);
        out += cube(px, 260 + py, 22 + r() * 18, P.stoneDark);
      }
    }
    out += `<g transform="translate(${sh.x.toFixed(2)} ${sh.y.toFixed(2)})"></g>`;
    return out;
  },
  shake: (u, t) => 10 * clamp(1.4 - u * 1.8, 0, 1),
},

/* ---- 7. The search party returned without him. -------------------------- */
{
  id: 'a1-07',
  beat: 7,
  audio: 'b07.mp3',
  caption: "The search party returned without him.",
  captionBeats: [{t:0.25,text:"THE SEARCH PARTY"}, {t:1.15,text:"RETURNED"}, {t:1.85,text:"WITHOUT HIM."}],
  minDur: 3.4,
  set: (t) => setMineMouth(t, { sealed: false }),
  cam: [
    { t: 0.0, x: 540, y: 1240, z: 1.22 },
    { t: 0.6, x: 560, y: 1260, z: 1.36 },
    { t: 1.0, x: 600, y: 1280, z: 1.48 },
  ],
  cast: (u, t) => {
    const k = ease.out(clamp(u * 0.9, 0, 1));
    // villagers walk out of the shaft, dusty; no brother among them
    const walkers = [
      { x: 420, y: 1330, s: 0.9, who: 'smith', off: 0 },
      { x: 520, y: 1300, s: 0.86, who: 'mum', off: 0.2 },
    ];
    return [
      ...walkers.map((w, i) => ({
        who: w.who, x: w.x, y: 1300 + i * 26, s: w.s,
        pose: { face: 1, walk: 1, phase: u * 8 + w.off * 6, armR: 0.1, lean: 0.14, headDrop: 0.2, mouth: 'sad' },
      })),
      { who: 'kid', x: 860, y: 1420, s: 0.92, pose: { face: -1, armR: 0.1, headTilt: -0.1, mouth: 'sad' } },
    ];
  },
  fx: (u, t) => dustBurst(t, 480, 1200, 0.7, 15),
},

/* ---- 8. Mum kept the porch lantern lit. --------------------------------- */
{
  id: 'a1-08',
  beat: 8,
  audio: 'b08.mp3',
  caption: "Mum kept the porch lantern lit.",
  captionBeats: [{t:0.25,text:"MUM KEPT"}, {t:0.95,text:"THE PORCH LANTERN"}, {t:1.70,text:"LIT."}],
  minDur: 3.2,
  set: (t, u) => setPorch(t, { lit: true, night: true }),
  cam: [
    { t: 0.0, x: 700, y: 1180, z: 1.60 },
    { t: 0.45, x: 660, y: 1200, z: 1.46 },
    { t: 1.0, x: 600, y: 1230, z: 1.34 },
  ],
  cast: (u) => {
    const reach = ease.inOut(clamp((u - 0.15) * 2.4, 0, 1));
    return [
      { who: 'mum', x: 700, y: 1400, s: 1.0, pose: {
          face: -1, armR: lerp(0.2, -1.5, reach), headTilt: 0.12, mouth: 'sad', headDrop: 0.1 } },
    ];
  },
  fx: (u, t) => {
    // lantern flame pulse as she lights it, then embers drift
    const ignite = clamp((u - 0.3) * 3, 0, 1);
    let out = '';
    if (ignite > 0 && ignite < 1) {
      out += circle(640, 1160, 40 + ignite * 120, '#ffd9a0', `opacity="${(0.6 * (1 - ignite)).toFixed(2)}" filter="url(#softGlow)"`);
    }
    out += motes(t, 560, 1000, 300, 500, 12, 17, '#ffd9a0', 20);
    return out;
  },
},

/* ---- 9. They said the tunnel was too dangerous. ------------------------- */
{
  id: 'a1-09',
  beat: 9,
  audio: 'b09.mp3',
  caption: "They said the tunnel was too dangerous.",
  captionBeats: [{t:0.25,text:"THEY SAID"}, {t:0.95,text:"THE TUNNEL"}, {t:1.70,text:"WAS TOO DANGEROUS."}],
  minDur: 3.4,
  set: (t, u) => setMineMouth(t, { sealed: u > 0.35 }),
  cam: [
    { t: 0.0, x: 540, y: 1200, z: 1.20 },
    { t: 0.5, x: 600, y: 1160, z: 1.34 },
    { t: 1.0, x: 640, y: 1140, z: 1.44 },
  ],
  cast: (u) => {
    const k = ease.inOut(clamp((u - 0.3) * 2.0, 0, 1));
    return [
      { who: 'smith', x: 780, y: 1360, s: 1.06, pose: {
          face: -1, armR: lerp(-0.2, -1.9, k), lean: -0.08, brow: -0.4, mouth: 'open' } },
      { who: 'kid', x: 300, y: 1420, s: 0.9, pose: { face: 1, armR: 0.1, headDrop: 0.2, mouth: 'sad' } },
    ];
  },
  fx: (u, t) => {
    let out = '';
    // hammer blows driving the barrier stakes in
    for (const k of [0.45, 0.58, 0.71, 0.84]) {
      const age = (u - k) / 0.08;
      if (age > 0 && age < 1) out += knockFX(760, 1130, age, -1, 1.2);
    }
    out += dustBurst(t, 700, 1240, 0.4, 23);
    return out;
  },
},

/* ---- 10. After a week, everyone stopped looking. ------------------------ */
{
  id: 'a1-10',
  beat: 10,
  audio: 'b10.mp3',
  caption: "After a week, everyone stopped looking.",
  captionBeats: [{t:0.25,text:"AFTER A WEEK,"}, {t:1.10,text:"EVERYONE"}, {t:1.80,text:"STOPPED LOOKING."}],
  minDur: 3.4,
  set: (t) => setStreet(t, { lanterns: true }),
  cam: [
    { t: 0.0, x: 540, y: 1200, z: 1.06 },
    { t: 0.5, x: 620, y: 1240, z: 1.18 },
    { t: 1.0, x: 700, y: 1280, z: 1.30 },
  ],
  cast: (u) => {
    // life returns to normal: villagers cross frame on their routines
    const k = clamp(u, 0, 1);
    return [
      { who: 'smith', x: lerp(980, 120, k), y: 1400, s: 0.92, pose: {
          face: -1, walk: 1, phase: u * 9, armR: 0.1, carry: 0 } },
      { who: 'mum', x: lerp(120, 1000, k * 0.9), y: 1470, s: 0.88, pose: {
          face: 1, walk: 1, phase: u * 9 + 2, armR: 0.1 } },
    ];
  },
  fx: () => '',
},

/* ---- 11. I didn't. ------------------------------------------------------ */
{
  id: 'a1-11',
  beat: 11,
  audio: 'b11.mp3',
  caption: "I didn't.",
  captionBeats: [{t:0.30,text:"I DIDN'T."}],
  minDur: 2.4,
  set: (t) => setMineMouth(t, { sealed: true }),
  cam: [
    { t: 0.0, x: 540, y: 1240, z: 1.18 },
    { t: 0.5, x: 540, y: 1240, z: 1.30 },
    { t: 1.0, x: 540, y: 1240, z: 1.34 },
  ],
  cast: () => [
    { who: 'kid', x: 540, y: 1460, s: 0.94, pose: { face: -1, armR: 0.05, headDrop: 0.05, blink: 0 } },
  ],
  fx: (u, t) => motes(t, 300, 1000, 500, 500, 14, 27, '#cfd8dc', 10),
},

/* ---- 12. I kept his bed exactly how he left it. ------------------------- */
{
  id: 'a1-12',
  beat: 12,
  audio: 'b12.mp3',
  caption: "I kept his bed exactly how he left it.",
  captionBeats: [{t:0.25,text:"I KEPT HIS BED"}, {t:1.05,text:"EXACTLY"}, {t:1.70,text:"HOW HE LEFT IT."}],
  minDur: 3.6,
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: [
    { t: 0.0, x: 760, y: 1300, z: 1.34 },
    { t: 0.55, x: 700, y: 1320, z: 1.52 },
    { t: 1.0, x: 640, y: 1340, z: 1.62 },
  ],
  cast: (u) => [
    { who: 'kid', x: 340, y: 1360, s: 0.94, pose: {
        face: 1, armR: 0.15, headTilt: 0.16, mouth: 'sad', brow: -0.3 } },
  ],
  fx: (u, t) => motes(t, 560, 1150, 420, 420, 14, 33, '#e6dcc6', 8),
},

];
