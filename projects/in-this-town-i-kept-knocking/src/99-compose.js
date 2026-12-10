/* ============================================================================
   COMPOSER — assembles one SVG per frame from the shot list.
   Used both by build_frames.js (PNG/MP4 path) and by the player (live path),
   so what you watch is the exact film the renderer produces.
   ========================================================================== */

function svgFrame(shot, u, tAbs, opts = {}) {
  const camKeys = typeof shot.cam === 'function' ? shot.cam(u) : shot.cam;
  let cam = CAM.at(camKeys, u);
  const hh = handheld(tAbs, 2.4);
  const sk = shot.shake ? shot.shake(u, tAbs) : 0;
  const shk = shakeXY(tAbs, sk, 7);
  cam = { ...cam, x: cam.x + hh.x + shk.x, y: cam.y + hh.y + shk.y };
  // camera drift so even a "locked" shot breathes
  cam.z *= 1 + Math.sin(tAbs * 0.55) * 0.004;

  const setSVG = shot.set ? shot.set(tAbs, u) : '';
  let castSVG = '';
  const marks = shot.cast ? shot.cast(u, tAbs) : [];
  // depth sort: lower y draws in front
  const sorted = marks.slice().sort((a, b) => (a.y || 0) - (b.y || 0));
  const poses = [];
  for (const m of sorted) {
    const r = drawActor(m.who, m.x, m.y, m.s ?? 1, { ...m.pose, shakeX: 0, shakeY: 0 }, tAbs);
    castSVG += r.svg;
    poses.push({ who: m.who, hand: r.hand, head: r.head, shoulder: r.shoulder, x: m.x, y: m.y });
  }
  const fxSVG = shot.fx ? shot.fx(u, tAbs, poses) : '';
  const captionSVG = opts.caption === false ? '' : captionFor(shot, tAbs, opts);

  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <defs>
    <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="18" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="softBlur"><feGaussianBlur stdDeviation="6"/></filter>
    <radialGradient id="vig" cx="50%" cy="46%" r="70%">
      <stop offset="52%" stop-color="#000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000" stop-opacity="0.46"/>
    </radialGradient>
    <linearGradient id="floorFade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#04060a" stop-opacity="0"/>
      <stop offset="55%" stop-color="#04060a" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#04060a" stop-opacity="0.9"/>
    </linearGradient>
    <linearGradient id="capFade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000" stop-opacity="0.55"/>
    </linearGradient>
  </defs>
  ${rect(0, 0, W, H, '#05070a')}
  ${groupCam(cam, setSVG + castSVG + fxSVG)}
  ${rect(0, 0, W, H, 'url(#vig)')}
  ${typeof drawCaptions === 'function' && opts.captions !== false ? drawCaptions(tAbs) : captionSVG}
  ${fadeLayer(opts.fade || 0)}
</svg>`;
}

/* ---------- captions: pixel font, on-beat, upper safe zone ------------- */
function captionFor(shot, tAbs, opts) {
  if (!opts.captionText) return '';
  const words = opts.captionText.toUpperCase().split(/\s+/);
  const rows = wrapCaption(opts.captionText, 17);
  // word-pop: caption shows after its onset, one phrase at a time
  const beats = opts.captionBeats || [];
  let active = -1;
  for (let i = 0; i < beats.length; i++) {
    if (tAbs >= beats[i].t - 0.02) active = i;
  }
  if (active < 0) return '';
  const line = beats[active].text;
  const rows2 = wrapCaption(line, 17);
  const since = tAbs - beats[active].t;
  const pop = clamp(since / 0.16, 0, 1);
  const sc = 1 + (1 - ease.out(pop)) * 0.22;
  const alpha = clamp(since / 0.10, 0, 1);
  const y0 = 212 - (rows2.length - 1) * 48;
  let txt = '';
  rows2.forEach((r, i) => {
    txt += pixelText(r, W / 2, y0 + i * 96, 9, '#ffffff', { outline: 4, outlineColor: '#000000' });
  });
  return g(txt, `opacity="${alpha.toFixed(2)}" transform="translate(${W / 2} ${y0}) scale(${sc.toFixed(3)}) translate(${-W / 2} ${-y0})"`);
}
