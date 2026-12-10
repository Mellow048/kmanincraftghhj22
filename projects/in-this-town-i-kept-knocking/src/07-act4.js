/* ============================================================================
   ACT 4 SHOT LIST — "THE ANSWER" (beats 51-56) + the final pull-back.
   The last act pays off the props: the porch lantern, the untouched bed, and
   the same wall. No new information — only resolution.
   ========================================================================== */

const SHOTS_A4 = [

/* 51. We finally went home. */
{
  id: 'a4-51', beat: 51, audio: 'b51.mp3', minDur: 3.2, act: 4,
  caption: "We finally went home.",
  captionBeats: [{t:0.35,text:"WE FINALLY"},{t:1.0,text:"WENT HOME."}],
  set: (t) => setStreet(t, { lanterns: true }),
  cam: (u) => [
    { t: 0, x: 540, y: 1300, z: 1.10 },
    { t: 0.6, x: 540, y: 1290, z: 1.16 },
    { t: 1, x: 540, y: 1280, z: 1.22 },
  ],
  cast: (u) => {
    const k = clamp(u, 0, 1);
    return [
      { who: 'brother', x: lerp(420, 500, k), y: 1440, s: 0.96, pose: {
        face: 1, walk: 1, phase: u * 7, armR: 0.2, headDrop: 0.12, lean: 0.06 } },
      { who: 'kid', x: lerp(320, 400, k), y: 1452, s: 0.88, pose: {
        face: 1, walk: 1, phase: u * 7 + 0.6, armR: 0.2, lean: 0.06 } },
    ];
  },
  fx: (u, t) => motes(t, 200, 1000, 700, 500, 14, 281, '#cfd8dc', 12),
},

/* 52. Mum was waiting. She ran to him. */
{
  id: 'a4-52', beat: 52, audio: 'b52.mp3', minDur: 3.8, act: 4,
  caption: "Mum was waiting. She ran to him.",
  captionBeats: [{t:0.25,text:"MUM WAS WAITING."},{t:1.35,text:"SHE RAN"},{t:1.85,text:"TO HIM."}],
  set: (t) => setPorch(t, { lit: true, night: true }),
  cam: (u) => [
    { t: 0, x: 540, y: 1290, z: 1.26 },
    { t: 0.5, x: 600, y: 1300, z: 1.36 },
    { t: 1, x: 640, y: 1310, z: 1.30 },
  ],
  cast: (u) => {
    const run = ease.out(clamp((u - 0.25) / 0.5, 0, 1));
    return [
      { who: 'mum', x: lerp(760, 640, run), y: 1420, s: 0.98, pose: {
        face: -1, walk: run > 0.02 ? 1 : 0, phase: u * 12, armR: 0.6, lean: 0.14, mouth: 'open' } },
      { who: 'brother', x: 500, y: 1440, s: 0.96, pose: {
        face: 1, armR: 0.5, lean: 0.1, mouth: 'sad' } },
      { who: 'kid', x: 340, y: 1452, s: 0.88, pose: { face: 1, armR: 0.2 } },
    ];
  },
  fx: (u, t) => lightPool(640, 1250, 420, 340, '#ffb066', 0.22) + motes(t, 400, 1000, 500, 500, 12, 291, '#ffd9a0', 12),
},

/* 53. His bed was still where we left it. */
{
  id: 'a4-53', beat: 53, audio: 'b53.mp3', minDur: 3.4, act: 4,
  caption: "His bed was still where we left it.",
  captionBeats: [{t:0.25,text:"HIS BED WAS STILL"},{t:1.15,text:"WHERE WE LEFT IT."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 720, y: 1320, z: 1.36 },
    { t: 0.55, x: 700, y: 1330, z: 1.48 },
    { t: 1, x: 680, y: 1335, z: 1.54 },
  ],
  cast: () => [
    { who: 'brother', x: 820, y: 1450, s: 0.94, pose: {
      face: -1, armR: 0.15, headDrop: 0.2, mouth: 'sad', blink: 0.2 } },
  ],
  fx: (u, t) => motes(t, 560, 1150, 420, 400, 12, 301, '#e6dcc6', 6),
},

/* 54. That night, I heard three taps from the bed beside mine. */
{
  id: 'a4-54', beat: 54, audio: 'b54.mp3', minDur: 3.6, act: 4,
  caption: "That night, I heard three taps from the bed beside mine.",
  captionBeats: [{t:0.25,text:"THAT NIGHT,"},{t:0.95,text:"I HEARD THREE TAPS"},{t:1.85,text:"FROM THE BED BESIDE MINE."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 560, y: 1310, z: 1.24 },
    { t: 0.5, x: 560, y: 1320, z: 1.34 },
    { t: 1, x: 562, y: 1326, z: 1.40 },
  ],
  cast: () => [
    { who: 'brother', x: 720, y: 1356, s: 0.86, pose: {
      face: -1, sit: 1, blanket: true, armR: 0.3, headTilt: -0.08 } },
    { who: 'kid', x: 300, y: 1356, s: 0.82, pose: {
      face: 1, sit: 1, blanket: true, armR: 0.15, headTilt: 0.08 } },
  ],
  fx: (u) => {
    let out = '';
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.38 + i * 0.11)) / 0.2;
      if (age > 0 && age < 1) out += knockFX(640, 1330, age, -1, 0.55);
    }
    return out;
  },
},

/* 55. I tapped back. */
{
  id: 'a4-55', beat: 55, audio: 'b55.mp3', minDur: 2.8, act: 4,
  caption: "I tapped back.",
  captionBeats: [{t:0.4,text:"I TAPPED BACK."}],
  set: (t) => setBedroom(t, { night: true, bedKept: true }),
  cam: (u) => [
    { t: 0, x: 420, y: 1320, z: 1.62 },
    { t: 1, x: 420, y: 1330, z: 1.74 },
  ],
  cast: () => [
    { who: 'kid', x: 300, y: 1356, s: 0.86, pose: { face: 1, sit: 1, blanket: true, armR: 0.35, headTilt: 0.06 } },
    { who: 'brother', x: 720, y: 1356, s: 0.86, pose: { face: -1, sit: 1, blanket: true, armR: 0.2 } },
  ],
  fx: (u) => {
    let out = '';
    for (let i = 0; i < 3; i++) {
      const age = (u - (0.2 + i * 0.12)) / 0.18;
      if (age > 0 && age < 1) out += knockFX(536, 1330, age, 1, 0.55);
    }
    return out;
  },
},

/* 56. This time, I didn't have to wonder who was answering. */
{
  id: 'a4-56', beat: 56, audio: 'b56.mp3', minDur: 4.4, act: 4,
  caption: "This time, I didn't have to wonder who was answering.",
  captionBeats: [{t:0.3,text:"THIS TIME,"},{t:1.05,text:"I DIDN'T HAVE TO WONDER"},{t:2.1,text:"WHO WAS ANSWERING."}],
  set: (t, u) => setBedroom(t, { night: true, bedKept: true, lanternOn: u > 0.7 ? false : true }),
  cam: (u) => [
    { t: 0, x: 540, y: 1300, z: 1.30 },
    { t: 0.6, x: 540, y: 1300, z: 1.22 },
    { t: 1, x: 540, y: 1290, z: 1.10 },     // starts to pull away
  ],
  cast: (u) => [
    { who: 'brother', x: 760, y: 1342, s: 0.86, pose: {
      face: -1, sit: 1, blanket: true, lie: 1, blink: 1, mouth: 'sad' } },
    { who: 'kid', x: 330, y: 1342, s: 0.82, pose: {
      face: 1, sit: 1, blanket: true, lie: 1, blink: 1 } },
  ],
  fx: (u, t) => {
    // the lantern dims over the last beat
    const dim = clamp((u - 0.6) / 0.4, 0, 1);
    return `
      ${lightPool(940, 1300, 340 * (1 - dim * 0.75), 280 * (1 - dim * 0.75), '#ffb066', 0.20 * (1 - dim * 0.8))}
      ${motes(t, 200, 900, 700, 600, 12, 311, '#e6dcc6', 4)}
    `;
  },
},

/* FINAL SHOT — no narration: slow pull-back, both brothers home, fade out. */
{
  id: 'a4-final', beat: 57, audio: null, minDur: 6.4, act: 4,
  caption: "", captionBeats: [],
  set: (t, u) => setBedroom(t, { night: true, bedKept: true, lanternOn: u < 0.55 }),
  cam: [
    { t: 0.0, x: 540, y: 1300, z: 1.10 },
    { t: 0.55, x: 530, y: 1250, z: 0.86 },
    { t: 1.0, x: 520, y: 1200, z: 0.66 },
  ],
  cast: () => [
    { who: 'brother', x: 700, y: 1400, s: 0.9, pose: { face: -1, sit: 1, blanket: true, lie: 0.92, blink: 1 } },
    { who: 'kid', x: 268, y: 1400, s: 0.86, pose: { face: 1, sit: 1, blanket: true, lie: 0.92, blink: 1 } },
  ],
  fx: (u, t) => {
    const dim = clamp((u - 0.2) / 0.6, 0, 1);
    return `
      ${lightPool(940, 1300, 340 * (1 - dim * 0.8), 280 * (1 - dim * 0.8), '#ffb066', 0.18 * (1 - dim * 0.85))}
      ${motes(t, 200, 900, 700, 600, 14, 321, '#e6dcc6', 3)}
    `;
  },
  fade: (u) => clamp((u - 0.74) / 0.22, 0, 1),
},

];
