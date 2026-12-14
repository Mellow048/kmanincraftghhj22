// Hybrid media layer for StoryTime (16:9 / 9:16): renders verified external photos ("fullscreen", "card", "split-left",
// "split-right") and short trimmed fair-use video clips (muted by default) right on top of the live Three.js world.
import React from "react";
import { AbsoluteFill, Easing, Img, Loop, OffthreadVideo, Sequence, interpolate, staticFile, useVideoConfig } from "remotion";
import { useMcFrame } from "./mcTime";

export type StoryMediaLayout = "fullscreen" | "card" | "split-left" | "split-right";
export type StoryMediaPos = "top-left" | "top-right" | "bottom-left" | "bottom-right" | "center-left" | "center-right";

export type StoryMediaSpec = {
  /** Path under projects/<slug>/media/ (staged to <base>/media/<src>) */
  src: string;
  kind: "image" | "video";
  /** Display mode over the live 3D Minecraft stage */
  layout?: StoryMediaLayout;
  /** Screen corner/edge for "card" layout (default "top-right") */
  pos?: StoryMediaPos;
  /** Short source attribution tag shown cleanly in a corner pill (e.g. "YouTube (2012)") */
  label?: string;
  /** Optional headline chip (e.g. "FIRST VIDEO AT 13") */
  caption?: string;
  /** Shot-local frame span [from, to] (defaults to full shot) */
  from?: number;
  to?: number;
  /** Video trim start offset inside the already-trimmed <=7s clip (in frames, default 0) */
  startFrom?: number;
  /** Video audio gain 0..1 (default 0: muted so YouTube voiceover stays crisp & DMCA-safe) */
  volume?: number;
  /** Set false to freeze on final frame instead of looping when durationSec < shot duration */
  loop?: boolean;
  /** Documented source duration (s) & URL checked by preflight anti-strike guard */
  durationSec?: number;
  sourceUrl?: string;
  /** Gentle Ken Burns zoom range for images (default [1.0, 1.07] fullscreen, [1.0, 1.03] card) */
  zoomFrom?: number;
  zoomTo?: number;
  /** Width fraction of frame for "card" (default 0.37 landscape, 0.56 portrait) */
  widthFrac?: number;
  /** Fair-use flag for rare brief speech quotes (preflight still enforces <= 7.5s hard limit) */
  fairUseCommentary?: boolean;
};

const clamp01 = (v: number) => Math.max(0, Math.min(1, v));

const POS_CSS: Record<StoryMediaPos, React.CSSProperties> = {
  "top-left": { left: "4.2%", top: "6.5%" },
  "top-right": { right: "4.2%", top: "6.5%" },
  "bottom-left": { left: "4.2%", bottom: "21%" },
  "bottom-right": { right: "4.2%", bottom: "21%" },
  "center-left": { left: "4.2%", top: "50%", transform: "translateY(-50%)" },
  "center-right": { right: "4.2%", top: "50%", transform: "translateY(-50%)" },
};

export const StoryMedia: React.FC<{ specs?: StoryMediaSpec[]; base: string }> = ({ specs, base }) => {
  const frame = useMcFrame();
  const { width, height, fps } = useVideoConfig();
  if (!specs?.length) return null;

  const isLandscape = width >= height;
  return (
    <>
      {specs.map((spec, idx) => {
        const a = spec.from ?? 0;
        const b = spec.to ?? 1e6;
        if (frame < a || frame > b) return null;

        const layout: StoryMediaLayout = spec.layout ?? "card";
        const span = Math.max(1, Math.min(b, a + 600) - a);
        const fadeIn = clamp01((frame - a) / 6);
        const fadeOut = b < 1e5 ? clamp01((b - frame) / 5) : 1;
        const opacity = Math.min(fadeIn, fadeOut);
        if (opacity <= 0.01) return null;

        const rel = clamp01((frame - a) / span);
        const defaultZoomTo = layout === "fullscreen" ? 1.07 : 1.03;
        const zoom = interpolate(rel, [0, 1], [spec.zoomFrom ?? 1.0, spec.zoomTo ?? defaultZoomTo], {
          easing: Easing.inOut(Easing.ease),
        });
        const relSrc = spec.src.includes("/") ? spec.src : `media/${spec.src}`;
        const url = staticFile(`${base}/${relSrc}`);
        const seqLen = Math.max(1, Math.round(b < 1e5 ? b - a + 1 : fps * 10));
        const clipFrames = spec.durationSec ? Math.max(1, Math.round(spec.durationSec * fps)) : 0;
        const videoNode = (
          <OffthreadVideo
            src={url}
            startFrom={spec.startFrom ?? 0}
            volume={spec.volume ?? 0}
            style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${zoom})` }}
          />
        );
        const needLoop = clipFrames > 0 && clipFrames < seqLen && spec.loop !== false;
        const mediaEl =
          spec.kind === "video" ? (
            <Sequence from={a} durationInFrames={seqLen} layout="none">
              {needLoop ? <Loop durationInFrames={clipFrames}>{videoNode}</Loop> : videoNode}
            </Sequence>
          ) : (
            <Img
              src={url}
              style={{
                width: "100%",
                height: "100%",
                objectFit: layout === "fullscreen" ? "contain" : "cover",
                transform: `scale(${zoom})`,
              }}
            />
          );

        const labelPill = spec.label ? (
          <div
            style={{
              position: "absolute",
              left: 14,
              bottom: 12,
              background: "rgba(8, 10, 16, 0.78)",
              border: "1px solid rgba(255,255,255,0.22)",
              color: "#e8edf7",
              padding: "5px 12px",
              borderRadius: 6,
              fontFamily: "'Segoe UI', system-ui, sans-serif",
              fontWeight: 700,
              fontSize: isLandscape ? 20 : 18,
              letterSpacing: 0.4,
              textShadow: "0 1px 2px #000",
            }}
          >
            {spec.label}
          </div>
        ) : null;

        const captionPill = spec.caption ? (
          <div
            style={{
              position: "absolute",
              left: 14,
              top: 12,
              background: "rgba(255, 212, 72, 0.94)",
              color: "#111318",
              padding: "5px 12px",
              borderRadius: 6,
              fontFamily: "'Arial Black', 'Segoe UI', sans-serif",
              fontWeight: 900,
              fontSize: isLandscape ? 22 : 20,
              letterSpacing: 0.5,
              boxShadow: "0 4px 12px rgba(0,0,0,0.45)",
            }}
          >
            {spec.caption}
          </div>
        ) : null;

        if (layout === "fullscreen") {
          return (
            <AbsoluteFill
              key={`${idx}-${spec.src}`}
              style={{
                background: "#07090e",
                opacity,
                pointerEvents: "none",
              }}
            >
              {/* Subtle dimmed blurred mirror fill so portrait/4:3 photos never leave dead black pillars */}
              {spec.kind === "image" ? (
                <Img
                  src={url}
                  style={{
                    position: "absolute",
                    inset: "-6%",
                    width: "112%",
                    height: "112%",
                    objectFit: "cover",
                    filter: "blur(26px) brightness(0.36) saturate(0.9)",
                  }}
                />
              ) : null}
              <div
                style={{
                  position: "absolute",
                  inset: isLandscape ? "3.5% 6%" : "8% 4%",
                  borderRadius: 14,
                  overflow: "hidden",
                  boxShadow: "0 22px 60px rgba(0,0,0,0.75)",
                  border: "2px solid rgba(255,255,255,0.14)",
                }}
              >
                {mediaEl}
                {captionPill}
                {labelPill}
              </div>
            </AbsoluteFill>
          );
        }

        if (layout === "split-left" || layout === "split-right") {
          const isLeft = layout === "split-left";
          return (
            <AbsoluteFill key={`${idx}-${spec.src}`} style={{ pointerEvents: "none", opacity }}>
              <div
                style={{
                  position: "absolute",
                  top: "6%",
                  bottom: isLandscape ? "19%" : "22%",
                  left: isLeft ? "3.2%" : undefined,
                  right: isLeft ? undefined : "3.2%",
                  width: isLandscape ? "44%" : "92%",
                  borderRadius: 16,
                  overflow: "hidden",
                  background: "#0b0e16",
                  border: "3px solid rgba(255,255,255,0.28)",
                  boxShadow: "0 20px 55px rgba(0,0,0,0.72)",
                }}
              >
                {mediaEl}
                {captionPill}
                {labelPill}
              </div>
            </AbsoluteFill>
          );
        }

        // Default "card" PiP over active live Minecraft 3D recreation
        const wFrac = spec.widthFrac ?? (isLandscape ? 0.37 : 0.56);
        const pop = interpolate(fadeIn, [0, 1], [0.91, 1.0], { easing: Easing.out(Easing.back(1.8)) });
        const posStyle = POS_CSS[spec.pos ?? "top-right"];
        const existingTf = posStyle.transform ? `${posStyle.transform} ` : "";
        return (
          <AbsoluteFill key={`${idx}-${spec.src}`} style={{ pointerEvents: "none", opacity }}>
            <div
              style={{
                position: "absolute",
                width: `${Math.round(wFrac * 100)}%`,
                aspectRatio: "16 / 9",
                borderRadius: 14,
                overflow: "hidden",
                background: "#0c1018",
                border: "3px solid rgba(255,255,255,0.34)",
                boxShadow: "0 18px 46px rgba(0,0,0,0.72)",
                ...posStyle,
                transform: `${existingTf}scale(${pop})`,
              }}
            >
              {mediaEl}
              {captionPill}
              {labelPill}
            </div>
          </AbsoluteFill>
        );
      })}
    </>
  );
};
