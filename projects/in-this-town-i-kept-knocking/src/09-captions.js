/* ============================================================================
   CAPTIONS — mc-pixel bitmap, uppercase, y = 0.715 (channel standard).
   Word-synced from audio/words.json (repo pipeline), one phrase at a time,
   with a short scale/lift accent on each onset and a release into silence.
   Nothing is keyed off scene time: only the aligned word onsets.
   ========================================================================== */

/* phrase grouping: how many words ride together on one caption card */
const CAPTION_WORDS_PER_CARD = 3;
const CAPTION_MAX_CHARS = 15;
const CAPTION_Y = Math.round(H * 0.715);   // 1368 on a 1920 frame

let CAPTION_INDEX = null;   // built once from WORDS, absolute seconds

function buildCaptionIndex() {
  if (CAPTION_INDEX) return CAPTION_INDEX;
  CAPTION_INDEX = [];
  if (typeof WORDS === 'undefined' || !Array.isArray(WORDS)) return CAPTION_INDEX;

  // group words into short cards that respect punctuation and length
  let card = { words: [], start: 0, end: 0 };
  const flush = () => {
    if (!card.words.length) return;
    CAPTION_INDEX.push({
      text: card.words.map(w => w.w).join(' ').replace(/\s+([,.!?])/g, '$1'),
      t: card.start,
      e: card.end,
    });
    card = { words: [], start: 0, end: 0 };
  };

  for (const w of WORDS) {
    if (!card.words.length) { card.start = w.s; }
    const joined = card.words.concat([w]).map(x => x.w).join(' ');
    card.words.push(w);
    card.end = w.e;
    const endsSentence = /[.!?]["')\]]?$/.test(w.w);
    const tooMany = card.words.length >= CAPTION_WORDS_PER_CARD;
    const tooLong = joined.replace(/\s+/g, ' ').length > CAPTION_MAX_CHARS;
    if (endsSentence || tooMany || tooLong) flush();
  }
  flush();

  // no dead air: each card holds until the next one starts
  for (let i = 0; i < CAPTION_INDEX.length; i++) {
    if (i < CAPTION_INDEX.length - 1) CAPTION_INDEX[i].e = CAPTION_INDEX[i + 1].t;
  }
  return CAPTION_INDEX;
}

function captionAt(tAbs) {
  const idx = buildCaptionIndex();
  if (!idx.length) return null;
  let lo = 0, hi = idx.length - 1, hit = null;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    const c = idx[mid];
    if (tAbs < c.t) hi = mid - 1;
    else if (tAbs >= c.e) lo = mid + 1;
    else { hit = c; break; }
  }
  return hit;
}

const PIXEL = 9;

function drawCaptions(tAbs) {
  const card = captionAt(tAbs);
  if (!card) return '';
  const rows = wrapCaption(card.text, 17);
  const since = tAbs - card.t;
  // accent: quick scale + lift, then settle (motion: "on-beat")
  const pop = clamp(since / 0.14, 0, 1);
  const sc = 1 + (1 - ease.out(pop)) * 0.16;
  const alpha = clamp(since / 0.07, 0, 1);
  const y0 = CAPTION_Y - (rows.length - 1) * 46;
  let txt = '';
  rows.forEach((r, i) => {
    txt += pixelText(r, W / 2, y0 + i * 92, PIXEL, '#ffffff', { outline: 4, outlineColor: '#000000' });
  });
  return `<g opacity="${alpha.toFixed(2)}" transform="translate(${W / 2} ${(y0 + 40).toFixed(1)}) scale(${sc.toFixed(3)}) translate(${-W / 2} ${(-(y0 + 40)).toFixed(1)})">${txt}</g>`;
}
