import React, { useMemo } from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { autoKeywordColor, beatFrames, captionBeat, captionPixel, type CaptionSettings, type CaptionStyle, type CaptionWord } from "./caption-beat";
import { GLYPH_ROWS, wordBitmap } from "./pixelfont";

export type { CaptionSettings, CaptionStyle, CaptionWord };

const clamp01 = (v: number) => Math.max(0, Math.min(1, v));

/**
 * One word (or short phrase) on screen at a time, cut to the voice.
 *
 * Rendered as a crisp 2D overlay OUTSIDE <ThreeCanvas> so PostFX (Bloom / N8AO / DOF / grade)
 * NEVER blurs or smears the subtitles.
 * Supports three channel-distinct styles:
 *   - "mc-pixel"   (InThisTown): 5x7 blocky Minecraft bit-font, all-caps white + crisp border (y ~ 0.60 foveal focus)
 *   - "clean-sans" (Explainer):  modern rounded sans-serif matching natural case + soft halo (y ~ 0.60)
 *   - "smp-pixel"  (ServerLore): compact all-caps pixel bitmap w/ solid drop shadow (y ~ 0.58)
 */
export function captionText(word: string, letterCase: "upper" | "lower" | "keep" = "upper"): string {
  const clean = word.replace(letterCase === "keep" ? /[^A-Za-z0-9'\-.,!?]/g : /[^A-Za-z0-9'\-]/g, "").replace(/^['-]+|['-]+$/g, "");
  if (letterCase === "keep") return clean;
  return letterCase === "upper" ? clean.toUpperCase() : clean.toLowerCase();
}

/** The word being spoken at `t`, or null in a pause. */
export function activeWord(words: CaptionWord[], t: number): CaptionWord | null {
  let lo = 0;
  let hi = words.length - 1;
  let hit = -1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (words[mid].s <= t) {
      hit = mid;
      lo = mid + 1;
    } else hi = mid - 1;
  }
  if (hit < 0) return null;
  const word = words[hit];
  const next = words[hit + 1];
  const holdUntil = next ? Math.min(next.s, word.e + 0.45) : word.e + 0.45;
  return t < holdUntil ? word : null;
}

type WordPaths = { w: number; h: number; outlineD: string; glyphD: string };
const PATH_CACHE = new Map<string, WordPaths>();

function wordSvgPaths(text: string): WordPaths {
  const hit = PATH_CACHE.get(text);
  if (hit) return hit;

  const { width, rows } = wordBitmap(text);
  const pad = 2;
  const w = width + pad * 2;
  const h = GLYPH_ROWS + pad * 2;
  const lit = (x: number, y: number) => x >= 0 && y >= 0 && x < width && y < GLYPH_ROWS && rows[y][x] === 1;

  const outlineParts: string[] = [];
  const glyphParts: string[] = [];

  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const gx = x - pad;
      const gy = y - pad;
      if (lit(gx, gy)) {
        glyphParts.push(`M${x},${y}h1v1h-1z`);
      } else {
        let black = false;
        outer: for (let dy = -1; dy <= 1; dy++) {
          for (let dx = -1; dx <= 1; dx++) {
            if (lit(gx + dx, gy + dy)) {
              black = true;
              break outer;
            }
          }
        }
        if (!black && (lit(gx - 2, gy - 2) || lit(gx - 1, gy - 2) || lit(gx - 2, gy - 1))) {
          black = true;
        }
        if (black) outlineParts.push(`M${x},${y}h1v1h-1z`);
      }
    }
  }

  const result: WordPaths = { w, h, outlineD: outlineParts.join(""), glyphD: glyphParts.join("") };
  PATH_CACHE.set(text, result);
  return result;
}

export const Captions: React.FC<CaptionSettings> = ({
  words,
  style = "mc-pixel",
  y,
  size,
  letterCase,
  motion = "on-beat",
  accentColor = "#ffd84d",
  highlightWords,
  dangerColor = "#ff4f42",
  dangerWords,
  wordColors,
  autoColor,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const baseW = Math.min(width, height);
  const t = frame / fps;
  const resolvedCase = letterCase ?? (style === "clean-sans" ? "keep" : "upper");
  const resolvedY = y ?? (style === "clean-sans" ? 0.59 : style === "smp-pixel" ? 0.575 : 0.60);
  const resolvedSize = size ?? (style === "smp-pixel" ? 0.88 : style === "clean-sans" ? 1.0 : 1.05);

  const colorLookup = useMemo(() => {
    const map = new Map<string, string>();
    const put = (w: string, c: string) => {
      map.set(captionText(w, resolvedCase), c);
      map.set(captionText(w, "upper"), c);
    };
    if (highlightWords) for (const w of highlightWords) put(w, accentColor);
    if (dangerWords) for (const w of dangerWords) put(w, dangerColor);
    if (wordColors) for (const [w, hex] of Object.entries(wordColors)) put(w, hex);
    return map;
  }, [highlightWords, accentColor, dangerWords, dangerColor, wordColors, resolvedCase]);

  const starts = useMemo(() => (motion === "on-beat" ? beatFrames(words, fps) : null), [motion, words, fps]);
  const beat = starts ? captionBeat(words, starts, frame, fps) : null;
  const word = motion === "on-beat" ? beat?.word : activeWord(words, t);
  const text = word ? captionText(word.w, resolvedCase) : "";

  if (!word || text.length === 0) return null;

  const pop = beat?.scale ?? 1 + 0.16 * Math.pow(1 - clamp01((t - word.s) / 0.1), 2);
  const topPct = (resolvedY - (beat?.lift ?? 0)) * 100;
  const resolvedAutoColor = autoColor ?? style === "mc-pixel";
  const wordHex =
    colorLookup.get(text) ??
    colorLookup.get(text.toUpperCase()) ??
    (resolvedAutoColor ? autoKeywordColor(text) : null) ??
    "#ffffff";

  if (style === "clean-sans") {
    const fontPx = Math.round((baseW / 12.2) * resolvedSize);
    return (
      <AbsoluteFill style={{ pointerEvents: "none" }}>
        <div
          style={{
            position: "absolute",
            left: "50%",
            top: `${topPct}%`,
            maxWidth: "86%",
            transform: `translate(-50%, -50%) scale(${pop})`,
            transformOrigin: "center center",
            fontFamily: "'Arial Rounded MT Bold', 'Nunito', 'Segoe UI', system-ui, sans-serif",
            fontWeight: 900,
            fontSize: `${fontPx}px`,
            lineHeight: 1.05,
            color: wordHex,
            textAlign: "center",
            WebkitTextStroke: `${Math.max(4, Math.round(fontPx * 0.08))}px rgba(10, 12, 18, 0.92)`,
            paintOrder: "stroke fill",
            textShadow: "0 4px 14px rgba(0,0,0,0.68), 0 2px 3px rgba(0,0,0,0.9)",
            whiteSpace: "nowrap",
          }}
        >
          {text}
        </div>
      </AbsoluteFill>
    );
  }

  const { w: texW, h: texH, outlineD, glyphD } = wordSvgPaths(text);
  const px = captionPixel(baseW, texW, resolvedSize, !!beat);
  const svgW = texW * px;
  const svgH = texH * px;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: `${topPct}%`,
          transform: `translate(-50%, -50%) scale(${pop})`,
          transformOrigin: "center center",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          filter: style === "smp-pixel" ? "drop-shadow(0px 6px 0px rgba(0,0,0,0.75))" : undefined,
        }}
      >
        <svg
          width={svgW}
          height={svgH}
          viewBox={`0 0 ${texW} ${texH}`}
          shapeRendering="crispEdges"
          style={{ display: "block", overflow: "visible" }}
        >
          <path d={outlineD} fill="#000000" />
          <path d={glyphD} fill={wordHex} />
        </svg>
      </div>
    </AbsoluteFill>
  );
};
