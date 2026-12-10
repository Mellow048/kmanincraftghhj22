/* ============================================================================
   ACT 2 SHOT LIST — "SOMEBODY ANSWERED" (beats 13-27)
   The floor becomes a character in this act. Every tap has a physical result:
   dust, a shiver in the rug, a stone that moves.
   ========================================================================== */

const SHOTS_A2 = [

/* 13. Every night, I tapped three times on our bedroom wall. */
{
  id: 'a2-13', beat: 13, audio: 'b13.mp3', minDur: 3.0, act: 2,
  caption: "Every night, I tapped three times on our bedroom wall.",
  captionBeats: [{t:0.3,text:"EVERY NIGHT,"},{t:1.15,text:"I TAPPED THREE TIMES"},{t:2.2,text:"ON OUR BEDROOM WALL."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 560, y: 1300, z: 1.22 },
    { t: 1, x: 566, y: 1312, z: 1.30 },
  ],
  cast: (u) => {
    const tap = clamp(Math.sin(u * Math.PI * 3), 0, 1);
    return [
      { who: 'kid', x: 300, y: 1356, s: 0.84, pose: { face: 1, sit: 1, blanket: true, armR: 0.2 + tap * 0.2, headTilt: 0.1 } },
    ];
  },
  fx: (u) => {
    let out = '';
    // three taps, once per "night" — the loop of weeks
    for (const base of [0.16, 0.46, 0.76]) {
      for (let i = 0; i < 3; i++) {
        const age = (u - (base + i * 0.055)) / 0.08;
        if (age > 0 && age < 1) out += knockFX(532, 1320, age, 1, 0.5);
      }
    }
    return out;
  },
},

/* 14. Nothing answered. */
{
  id: 'a2-14', beat: 14, audio: 'b14.mp3', minDur: 3.0, act: 2,
  caption: "Nothing answered.",
  captionBeats: [{t:0.45,text:"NOTHING"},{t:1.15,text:"ANSWERED."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 760, y: 1330, z: 1.44 },
    { t: 0.5, x: 742, y: 1332, z: 1.54 },
    { t: 1, x: 730, y: 1334, z: 1.58 },
  ],
  cast: () => [
    { who: 'kid', x: 300, y: 1356, s: 0.84, pose: { face: 1, sit: 1, blanket: true, armR: 0.12, headDrop: 0.16, mouth: 'sad', brow: -0.3 } },
  ],
  fx: (u, t) => motes(t, 600, 1150, 400, 380, 12, 41, '#e6dcc6', 5),
},

/* 15. Until one night, something tapped back. */
{
  id: 'a2-15', beat: 15, audio: 'b15.mp3', minDur: 3.2, act: 2,
  caption: "Until one night, something tapped back.",
  captionBeats: [{t:0.35,text:"UNTIL ONE NIGHT,"},{t:1.35,text:"SOMETHING"},{t:2.05,text:"TAPPED BACK."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 560, y: 1320, z: 1.40 },
    { t: 0.62, x: 556, y: 1330, z: 1.50 },
    { t: 1, x: 548, y: 1360, z: 1.72 },     // pushes down toward the floor
  ],
  cast: (u) => {
    const freeze = clamp((u - 0.25) * 5, 0, 1);
    return [
      { who: 'kid', x: 300, y: 1356, s: 0.84, pose: {
          face: 1, sit: 1, blanket: true, armR: 0.2 - freeze * 0.2, headTilt: 0.1 - freeze * 0.18,
          blink: freeze > 0.5 ? 1 : 0, brow: 0.5, mouth: 'open' } },
    ];
  },
  fx: (u, t) => {
    let out = '';
    // a shiver through the floorboards: three ripples, no source yet
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.62 + i * 0.09)) / 0.22;
      if (age > 0 && age < 1) {
        const r = 40 + age * 220;
        out += ellipse(560, 1600, r * 1.6, r * 0.4, 'none',
          `stroke="#e8dcc2" stroke-width="${(3 * (1 - age)).toFixed(2)}" opacity="${(0.30 * (1 - age)).toFixed(2)}"`);
      }
    }
    return out;
  },
},

/* 16. Three tiny knocks came from beneath the floor. */
{
  id: 'a2-16', beat: 16, audio: 'b16.mp3', minDur: 3.2, act: 2,
  caption: "Three tiny knocks came from beneath the floor.",
  captionBeats: [{t:0.3,text:"THREE TINY KNOCKS"},{t:1.25,text:"CAME FROM"},{t:1.9,text:"BENEATH THE FLOOR."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 470, y: 1500, z: 2.30 },
    { t: 0.6, x: 500, y: 1520, z: 2.55 },
    { t: 1, x: 520, y: 1530, z: 2.70 },
  ],
  cast: () => [],
  fx: (u, t) => {
    let out = '';
    // floorboard close-up: the crack sheds dust on each tap
    const cx = 520, cy = 1540;
    out += rect(cx - 300, cy - 120, 600, 240, '#3a2b20');
    for (let i = 0; i < 5; i++) {
      out += rect(cx - 300, cy - 120 + i * 48, 600, 44, shade('#3a2b20', 1 + (i % 2) * 0.1));
      out += rect(cx - 300, cy - 120 + i * 48 + 44, 600, 4, '#1f160f');
    }
    out += path(`M${cx - 40} ${cy - 120} l26 60 l-34 46 l20 62`, 'none', 'stroke="#140e09" stroke-width="10" stroke-linecap="round"');
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.34 + i * 0.14)) / 0.5;
      if (age > 0 && age < 1) {
        const r = 18 + age * 90;
        out += circle(cx - 6, cy - 6, r, 'none',
          `stroke="#e8dcc2" stroke-width="${(5 * (1 - age)).toFixed(1)}" opacity="${(0.5 * (1 - age)).toFixed(2)}"`);
        for (let d = 0; d < 10; d++) {
          const rr = rngAt(500 + d + Math.floor(age * 3));
          out += rect(cx - 10 + (rr() - 0.5) * 150 * age, cy - 10 + age * (40 + rr() * 120),
            3 + rr() * 4, 3 + rr() * 4, P.dust, `opacity="${(0.8 * (1 - age)).toFixed(2)}"`);
        }
      }
    }
    return out;
  },
},

/* 17. I froze. Then it happened again. */
{
  id: 'a2-17', beat: 17, audio: 'b17.mp3', minDur: 3.2, act: 2,
  caption: "I froze. Then it happened again.",
  captionBeats: [{t:0.25,text:"I FROZE."},{t:1.15,text:"THEN IT"},{t:1.75,text:"HAPPENED AGAIN."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 420, y: 1340, z: 1.62 },
    { t: 0.5, x: 430, y: 1380, z: 1.80 },
    { t: 1, x: 440, y: 1420, z: 1.96 },
  ],
  cast: (u) => {
    const turn = clamp((u - 0.35) * 3, 0, 1);
    return [
      { who: 'kid', x: 330, y: 1356, s: 0.86, pose: {
          face: 1, sit: 1, blanket: true, armR: -0.1, headTilt: lerp(0.1, -0.5, turn), headDrop: 0.2 * turn,
          blink: u < 0.32 ? 1 : 0, brow: 0.6, mouth: 'open' } },
    ];
  },
  fx: (u, t) => {
    let out = '';
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.62 + i * 0.1)) / 0.3;
      if (age > 0 && age < 1) {
        out += circle(430, 1600, 30 + age * 160, 'none',
          `stroke="#e8dcc2" stroke-width="${(4 * (1 - age)).toFixed(1)}" opacity="${(0.4 * (1 - age)).toFixed(2)}"`);
      }
    }
    return out;
  },
},

/* 18. I ran to the old mineshaft. */
{
  id: 'a2-18', beat: 18, audio: 'b18.mp3', minDur: 2.8, act: 2,
  caption: "I ran to the old mineshaft.",
  captionBeats: [{t:0.25,text:"I RAN"},{t:0.8,text:"TO THE OLD"},{t:1.45,text:"MINESHAFT."}],
  set: (t, u) => (u < 0.42 ? setPorch(t, { lit: true, night: true }) : setMineMouth(t, { sealed: true })),
  cam: (u) => (u < 0.42
    ? [{ t: 0, x: 600, y: 1300, z: 1.20 }, { t: 1, x: 520, y: 1330, z: 1.10 }]
    : [{ t: 0, x: 480, y: 1250, z: 1.10 }, { t: 1, x: 520, y: 1230, z: 1.22 }]),
  cast: (u) => {
    if (u < 0.42) {
      const k = ease.out(clamp(u / 0.42, 0, 1));
      return [{ who: 'kid', x: lerp(620, 300, k), y: 1420, s: 0.88, pose: {
        face: -1, walk: 1, phase: u * 14, armR: 0.45, lean: 0.16, carry: 2, brow: 0.5 } }];
    }
    const k = ease.out(clamp((u - 0.42) / 0.5, 0, 1));
    return [{ who: 'kid', x: lerp(980, 520, k), y: 1470, s: 0.9, pose: {
      face: -1, walk: 1, phase: u * 14, armR: 0.45, lean: 0.18, carry: 2 } }];
  },
  fx: (u, t) => motes(t, 300, 1200, 500, 350, 12, 51, '#cfd8dc', 26),
},

/* 19. The entrance was buried. The rails vanished beneath rubble. */
{
  id: 'a2-19', beat: 19, audio: 'b19.mp3', minDur: 3.4, act: 2,
  caption: "The entrance was buried. The rails vanished beneath rubble.",
  captionBeats: [{t:0.25,text:"THE ENTRANCE"},{t:0.95,text:"WAS BURIED."},{t:1.95,text:"THE RAILS VANISHED"},{t:2.6,text:"BENEATH RUBBLE."}],
  set: (t) => setMineMouth(t, { sealed: true, broken: true }),
  cam: (u) => [
    { t: 0, x: 540, y: 1180, z: 1.18 },
    { t: 0.55, x: 560, y: 1300, z: 1.34 },
    { t: 1, x: 580, y: 1400, z: 1.50 },   // tilts down to the buried rails
  ],
  cast: () => [],
  fx: (u, t) => dustBurst(t, 540, 1300, 0.6, 61),
},

/* 20. I pressed my ear against the stone. */
{
  id: 'a2-20', beat: 20, audio: 'b20.mp3', minDur: 3.0, act: 2,
  caption: "I pressed my ear against the stone.",
  captionBeats: [{t:0.3,text:"I PRESSED"},{t:0.95,text:"MY EAR"},{t:1.6,text:"AGAINST THE STONE."}],
  set: (t) => setMineMouth(t, { sealed: true }),
  cam: (u) => [
    { t: 0, x: 520, y: 1300, z: 1.70 },
    { t: 0.6, x: 500, y: 1330, z: 1.86 },
    { t: 1, x: 490, y: 1350, z: 1.94 },
  ],
  cast: (u) => {
    const press = ease.inOut(clamp((u - 0.15) * 2.2, 0, 1));
    return [{ who: 'kid', x: 430, y: 1430, s: 0.9, pose: {
      face: 1, lean: 0.3 * press, headTilt: -0.45 * press, headDrop: 0.1, armR: -1.3 * press, brow: 0.4 } }];
  },
  fx: (u, t) => motes(t, 350, 1200, 450, 350, 10, 71, '#cfd8dc', 8),
},

/* 21. Three taps. */
{
  id: 'a2-21', beat: 21, audio: 'b21.mp3', minDur: 2.6, act: 2,
  caption: "Three taps.",
  captionBeats: [{t:0.5,text:"THREE TAPS."}],
  set: (t) => setMineMouth(t, { sealed: true }),
  cam: (u) => [
    { t: 0, x: 470, y: 1330, z: 2.60 },
    { t: 1, x: 478, y: 1336, z: 2.78 },
  ],
  cast: () => [],
  fx: (u, t) => {
    let out = '';
    // close-up: small stones shivering, then dust falling
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.16 + i * 0.16)) / 0.42;
      if (age > 0 && age < 1) {
        const j = Math.sin(age * 44) * (1 - age) * 4;
        for (let k = 0; k < 7; k++) {
          const r = rngAt(300 + k);
          out += cube(360 + r() * 260 + j, 1290 + r() * 130, 18 + r() * 16, shade(P.stone, 0.85 + r() * 0.3));
        }
        out += circle(480, 1340, 20 + age * 80, 'none',
          `stroke="#e8dcc2" stroke-width="${(4 * (1 - age)).toFixed(1)}" opacity="${(0.5 * (1 - age)).toFixed(2)}"`);
        for (let d = 0; d < 8; d++) {
          const rr = rngAt(700 + d);
          out += rect(430 + rr() * 120, 1300 + age * (60 + rr() * 140), 3, 4, P.dust,
            `opacity="${(0.7 * (1 - age)).toFixed(2)}"`);
        }
      }
    }
    return out;
  },
},

/* 22. It was him. */
{
  id: 'a2-22', beat: 22, audio: 'b22.mp3', minDur: 2.6, act: 2,
  caption: "It was him.",
  captionBeats: [{t:0.45,text:"IT WAS HIM."}],
  set: (t) => setMineMouth(t, { sealed: true }),
  cam: (u) => [
    { t: 0, x: 470, y: 1280, z: 2.20 },
    { t: 0.55, x: 470, y: 1270, z: 2.55 },
    { t: 1, x: 470, y: 1240, z: 2.35 },
  ],
  cast: (u) => {
    const k = clamp(u * 3, 0, 1);
    return [{ who: 'kid', x: 440, y: 1430, s: 0.92, pose: {
      face: 1, headTilt: lerp(-0.3, 0.05, k), blink: 0, brow: lerp(0.2, 0.9, k), mouth: 'open',
      armR: lerp(-1.2, -0.2, k) } }];
  },
  fx: (u, t) => {
    // the realisation: a warm bloom behind the eyes
    const k = clamp((u - 0.3) * 3, 0, 1);
    return k > 0 ? circle(455, 1275 - 40, 40 + k * 90, '#ffd9a0', `opacity="${(0.28 * (1 - k * 0.4)).toFixed(2)}" filter="url(#softGlow)"`) : '';
  },
},

/* 23. I ran to the blacksmith and brought him back. */
{
  id: 'a2-23', beat: 23, audio: 'b23.mp3', minDur: 3.6, act: 2,
  caption: "I ran to the blacksmith and brought him back.",
  captionBeats: [{t:0.25,text:"I RAN"},{t:0.8,text:"TO THE BLACKSMITH"},{t:1.7,text:"AND BROUGHT HIM"},{t:2.3,text:"BACK."}],
  set: (t, u) => (u < 0.5 ? setForge(t) : setMineMouth(t, { sealed: true })),
  cam: (u) => (u < 0.5
    ? [{ t: 0, x: 620, y: 1250, z: 1.16 }, { t: 1, x: 640, y: 1220, z: 1.28 }]
    : [{ t: 0, x: 560, y: 1300, z: 1.14 }, { t: 1, x: 540, y: 1270, z: 1.26 }]),
  cast: (u) => {
    if (u < 0.5) {
      const k = ease.out(clamp(u / 0.5, 0, 1));
      return [
        { who: 'kid', x: lerp(880, 420, k), y: 1420, s: 0.88, pose: { face: -1, walk: 1, phase: u * 14, armR: 0.5, lean: 0.2, brow: 0.6 } },
        { who: 'smith', x: 760, y: 1400, s: 1.04, pose: { face: -1, armR: -0.4, headTilt: 0.1 } },
      ];
    }
    const k = ease.out(clamp((u - 0.5) / 0.5, 0, 1));
    return [
      { who: 'smith', x: lerp(820, 700, k), y: 1440, s: 1.04, pose: { face: -1, walk: 1, phase: u * 9, armR: 0.2, carry: 3, lean: 0.1 } },
      { who: 'kid', x: 470, y: 1450, s: 0.9, pose: { face: 1, armR: 0.2, headTilt: 0.1 } },
    ];
  },
  fx: (u, t) => (u > 0.5 ? motes(t, 400, 1200, 500, 350, 10, 81, '#cfd8dc', 20) : ''),
},

/* 24. At first, he wouldn't let me dig. */
{
  id: 'a2-24', beat: 24, audio: 'b24.mp3', minDur: 3.8, act: 2,
  caption: "At first, he wouldn't let me dig.",
  captionBeats: [{t:0.25,text:"AT FIRST,"},{t:0.8,text:"HE WOULDN'T"},{t:1.4,text:"LET ME DIG."}],
  set: (t) => setMineMouth(t, { sealed: true }),
  cam: (u) => [
    { t: 0, x: 560, y: 1320, z: 1.42 },
    { t: 0.5, x: 545, y: 1330, z: 1.56 },
    { t: 1, x: 560, y: 1290, z: 1.70 },   // pushes up to his face when he freezes
  ],
  cast: (u) => {
    const stop = ease.out(clamp((u - 0.12) * 3, 0, 1));
    const listen = ease.out(clamp((u - 0.6) * 3, 0, 1));
    return [
      { who: 'kid', x: 430, y: 1440, s: 0.9, pose: {
        face: 1, lean: 0.1, armR: lerp(0.2, 1.35, stop), brow: 0.3, mouth: 'sad' } },
      { who: 'smith', x: 660, y: 1445, s: 1.06, pose: {
        face: -1, lean: -0.16, armR: lerp(-0.3, -1.5, stop), headTilt: lerp(0, -0.35, listen),
        brow: -0.5, mouth: listen > 0.4 ? 'open' : 'sad' } },
    ];
  },
  fx: (u, t) => {
    let out = '';
    // three taps from behind the barrier: the smith hears them for the first time
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.66 + i * 0.1)) / 0.2;
      if (age > 0 && age < 1) out += knockFX(560, 1290, age, 1, 0.55);
    }
    return out;
  },
},

/* 25. The ceiling kept cracking. Digging could bury us too. */
{
  id: 'a2-25', beat: 25, audio: 'b25.mp3', minDur: 3.6, act: 2,
  caption: "The ceiling kept cracking. Digging could bury us too.",
  captionBeats: [{t:0.25,text:"THE CEILING"},{t:0.9,text:"KEPT CRACKING."},{t:1.9,text:"DIGGING COULD"},{t:2.5,text:"BURY US TOO."}],
  set: (t) => setMineMouth(t, { sealed: true, broken: true }),
  cam: (u) => [
    { t: 0, x: 520, y: 900, z: 1.30 },     // tilts up at the rock face
    { t: 0.5, x: 540, y: 1000, z: 1.42 },
    { t: 1, x: 560, y: 1240, z: 1.30 },    // then down to the people
  ],
  cast: () => [
    { who: 'smith', x: 700, y: 1460, s: 1.04, pose: { face: -1, headTilt: -0.4, armR: -1.2, brow: -0.4 } },
    { who: 'kid', x: 430, y: 1450, s: 0.9, pose: { face: 1, headTilt: -0.35, armR: 0.1, mouth: 'sad' } },
  ],
  fx: (u, t) => {
    let out = '';
    for (let i = 0; i < 6; i++) {
      const r = rngAt(900 + i);
      const start = i / 7 + 0.05;
      if (u > start) {
        const k = clamp((u - start) / 0.28, 0, 1);
        out += rect(300 + r() * 480, 640 + r() * 120 + k * 320, 5, 7, P.dust, `opacity="${(0.75 * (1 - k * 0.6)).toFixed(2)}"`);
      }
    }
    out += dustBurst(t, 520, 700, 0.5, 93);
    return out;
  },
},

/* 26. Then I noticed water dripping behind a wall. */
{
  id: 'a2-26', beat: 26, audio: 'b26.mp3', minDur: 3.4, act: 2,
  caption: "Then I noticed water dripping behind a wall.",
  captionBeats: [{t:0.3,text:"THEN I NOTICED"},{t:1.15,text:"WATER DRIPPING"},{t:1.9,text:"BEHIND A WALL."}],
  set: (t) => setMineMouth(t, { sealed: true }),
  cam: (u) => [
    { t: 0, x: 540, y: 1200, z: 1.24 },
    { t: 0.45, x: 760, y: 1240, z: 1.44 },
    { t: 1, x: 800, y: 1260, z: 1.76 },    // ends tight on the seeping crack
  ],
  cast: (u) => [
    { who: 'kid', x: 620, y: 1450, s: 0.9, pose: { face: 1, headTilt: -0.3, armR: 1.2, brow: 0.4 } },
  ],
  fx: (u, t) => {
    const drip = (t * 1.1) % 1;
    let out = '';
    // the sidewall crack with water coming through
    out += path('M800 1180 l-18 90 l16 70 l-14 80', 'none', 'stroke="#1b2733" stroke-width="12" stroke-linecap="round"');
    out += path('M800 1180 l-18 90 l16 70 l-14 80', 'none', 'stroke="#5aa0b8" stroke-width="5" stroke-linecap="round" opacity=".75"');
    out += ellipse(800, 1420 + drip * 40, 10, 14, '#9fd4e6', `opacity="${(0.75 * (1 - drip)).toFixed(2)}"`);
    out += circle(800, 1430 + drip * 40, 4 + drip * 16, 'none', `stroke="#9fd4e6" stroke-width="2" opacity="${(0.4 * (1 - drip)).toFixed(2)}"`);
    for (let i = 0; i < 3; i++) {
      const k = ((t * 0.7 + i / 3) % 1);
      out += rect(786 + i * 10, 1200 + k * 220, 4, 8, '#bfe6f7', `opacity="${(0.6 * (1 - k)).toFixed(2)}"`);
    }
    return out;
  },
},

/* 27. My brother showed me a drainage tunnel years ago. */
{
  id: 'a2-27', beat: 27, audio: 'b27.mp3', minDur: 3.6, act: 2,
  caption: "My brother showed me a drainage tunnel years ago.",
  captionBeats: [{t:0.3,text:"MY BROTHER SHOWED ME"},{t:1.3,text:"A DRAINAGE TUNNEL"},{t:2.1,text:"YEARS AGO."}],
  set: (t) => setTunnel(t, { blocked: 0, beam: 0 }),
  cam: (u) => [
    { t: 0, x: 540, y: 1250, z: 1.10 },
    { t: 0.5, x: 540, y: 1270, z: 1.24 },
    { t: 1, x: 540, y: 1280, z: 1.32 },
  ],
  // flashback: both boys younger, smaller, crawling ahead of us
  cast: (u) => {
    const k = clamp(u, 0, 1);
    return [
      { who: 'brother', x: lerp(560, 470, k), y: 1420, s: 0.72, pose: {
        face: -1, lean: 0.55, walk: 1, phase: u * 6, armR: 0.9, headTilt: 0.2 } },
      { who: 'kid', x: lerp(760, 660, k), y: 1440, s: 0.64, pose: {
        face: -1, lean: 0.5, walk: 1, phase: u * 6 + 1, armR: 0.9, headTilt: 0.2 } },
    ];
  },
  // memory grade: desaturated + vignette + soft white bloom
  fx: (u, t) => `
    <rect width="${W}" height="${H}" fill="#e8dcc2" opacity=".10"/>
    <rect width="${W}" height="${H}" fill="#2a3a4a" opacity=".14"/>
    ${motes(t, 200, 800, 700, 600, 16, 101, '#fff6e0', 10)}
  `,
},

];
