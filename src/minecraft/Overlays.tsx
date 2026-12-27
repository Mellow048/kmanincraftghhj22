// Picture overlays drawn over a shot (DOM, 1080x1920): speed streaks (a fall: the world rushing up past the lens;
// or radial, a dash forward) with an optional edge darkening, and on-screen counters (altitude, speed ...).
// Everything is a pure function of the frame. Counters sit inside the Shorts safe zone (x 4-84 %, y 8-75 %).
import React from "react";
import { AbsoluteFill } from "remotion";
import * as THREE from "three";
import { useMcFrame } from "./mcTime";
import { keysAt } from "./direction";

export type SpeedLinesSpec = {
  /** [frame, strength 0..1] keys (linear) */
  keys: [number, number][];
  /** "up" (default): streaks rush up the frame (falling); "down": rising; "radial": out from the centre (a dash) */
  dir?: "up" | "down" | "radial";
  /** streak count at full strength (default 30) */
  n?: number;
  color?: string;
  /** darken the frame edges with the strength (default true) */
  vignette?: boolean;
  /** radial centre, % of the frame (default 50, 44) */
  centre?: [number, number];
};
export type HudSpec = {
  /** small caption above the number, e.g. "ALTITUDE" */
  label?: string;
  /** [frame, value] keys, counted linearly between */
  keys: [number, number][];
  /** unit after the number, e.g. "FT" */
  unit?: string;
  /** top-left corner, % of the frame (default 8, 11: inside the Shorts safe zone) */
  x?: number; y?: number;
  /** number size in px at 1080 wide (default 72) */
  size?: number;
  decimals?: number;
  /** visible from / to (frames; default the whole shot), pops in and out */
  from?: number; to?: number;
};

const W = 1080, H = 1920;
const rnd = (i: number, k: number) => { const x = Math.sin((i + 1) * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };
const c01 = (v: number) => Math.max(0, Math.min(1, v));
const backOut = (t: number) => { const s = 2.2, u = c01(t) - 1; return 1 + (s + 1) * u * u * u + s * u * u; };

export const SpeedLines: React.FC<SpeedLinesSpec> = ({ keys, dir = "up", n = 30, color = "#ffffff", vignette = true, centre = [50, 44] }) => {
  const frame = useMcFrame();
  const k = c01(keysAt(keys, frame));
  if (k <= 0.01) return null;
  const lines: React.ReactNode[] = [];
  const count = Math.round(n * (0.4 + 0.6 * k));
  if (dir === "radial") {
    const cx = (centre[0] / 100) * W, cy = (centre[1] / 100) * H, R = 1250, r0 = 300;
    for (let i = 0; i < count; i++) {
      const a = rnd(i, 1) * Math.PI * 2, sp = 45 + rnd(i, 3) * 60, len = (160 + rnd(i, 2) * 320) * (0.5 + 0.5 * k);
      const r = r0 + ((rnd(i, 4) * R + frame * sp) % R);
      const o = (0.25 + 0.55 * rnd(i, 5)) * k * c01((r - r0) / 200);
      const x1 = cx + Math.cos(a) * r, y1 = cy + Math.sin(a) * r, x2 = cx + Math.cos(a) * (r + len), y2 = cy + Math.sin(a) * (r + len);
      lines.push(<line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeOpacity={o} strokeWidth={2 + rnd(i, 6) * 4} strokeLinecap="round" />);
    }
  } else {
    for (let i = 0; i < count; i++) {
      const sp = 70 + rnd(i, 3) * 110, len = (220 + rnd(i, 2) * 520) * (0.5 + 0.5 * k), span = H + len;
      const travel = (rnd(i, 4) * span + frame * sp) % span;
      const y = dir === "up" ? H - travel : travel - len;
      const x = rnd(i, 1) * W, w = 2.5 + rnd(i, 6) * 4.5, o = (0.22 + 0.5 * rnd(i, 5)) * k;
      lines.push(<rect key={i} x={x - w / 2} y={y} width={w} height={len} rx={w / 2} fill="url(#streak)" opacity={o} />);
    }
  }
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {vignette && <AbsoluteFill style={{ background: `radial-gradient(ellipse 70% 60% at 50% 45%, rgba(0,0,0,0) 55%, rgba(6,10,20,${0.45 * k}) 100%)` }} />}
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="streak" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={color} stopOpacity={0} />
            <stop offset="0.5" stopColor={color} stopOpacity={1} />
            <stop offset="1" stopColor={color} stopOpacity={0} />
          </linearGradient>
        </defs>
        {lines}
      </svg>
    </AbsoluteFill>
  );
};

const OUTLINE = [[-4, 0], [4, 0], [0, -4], [0, 4], [-3, -3], [3, -3], [-3, 3], [3, 3]].map(([x, y]) => `${x}px ${y}px 0 #000`).join(", ") + ", 6px 8px 0 rgba(0,0,0,0.55)";

export const Hud: React.FC<HudSpec> = ({ label, keys, unit, x = 8, y = 11, size = 72, decimals = 0, from, to }) => {
  const frame = useMcFrame();
  const a = from ?? -1e9, b = to ?? 1e9;
  if (frame < a || frame > b + 6) return null;
  const pin = from !== undefined ? backOut((frame - a) / 6) : 1, pout = to !== undefined && frame > b ? 1 - c01((frame - b) / 6) : 1;
  const s = pin * pout;
  if (s <= 0.01) return null;
  const v = keysAt(keys, frame);
  const txt = v.toLocaleString("en-US", { minimumFractionDigits: decimals, maximumFractionDigits: decimals });
  return (
    <div style={{ position: "absolute", left: `${x}%`, top: `${y}%`, transform: `scale(${s})`, transformOrigin: "0 0", fontFamily: "'Arial Black', 'Segoe UI', Arial, sans-serif", color: "#fff", lineHeight: 1 }}>
      {label && <div style={{ fontSize: size * 0.38, letterSpacing: 4, textShadow: OUTLINE, marginBottom: size * 0.12 }}>{label}</div>}
      <div style={{ fontSize: size, fontVariantNumeric: "tabular-nums", textShadow: OUTLINE, whiteSpace: "nowrap" }}>
        {txt}{unit && <span style={{ fontSize: size * 0.55, marginLeft: size * 0.18 }}>{unit}</span>}
      </div>
    </div>
  );
};

export type ChatHudLine = {
  /** Frame when this chat line appears (default 0). */
  f?: number;
  /** Optional sender tag rendered inside `<sender>` (e.g. "Sunny", "Kai"). Omit for server notice / typing line. */
  sender?: string;
  senderColor?: string;
  text: string;
  color?: string;
  /** Typing reveal duration in frames (e.g. for `Amigos_`). */
  typeLen?: number;
};
export type ChatHudSpec = {
  lines: ChatHudLine[];
  from?: number;
  to?: number;
  /** Y bottom percentage (default 26% above frame bottom so it sits cleanly below middle-third captions). */
  bottomPct?: number;
};

/** SMP bottom-left Minecraft chat overlay (Server Lore): semi-transparent black bar matching ServerLoreReference.mp4. */
export const ChatHud: React.FC<{ spec: ChatHudSpec; f: number }> = ({ spec, f }) => {
  const a = spec.from ?? -1e9, b = spec.to ?? 1e9;
  if (f < a || f > b + 6) return null;
  const visible = spec.lines.filter((l) => f >= (l.f ?? 0));
  if (!visible.length) return null;
  const op = Math.min(spec.from !== undefined ? c01((f - a) / 5) : 1, spec.to !== undefined && f > b ? 1 - c01((f - b) / 5) : 1);
  if (op <= 0.01) return null;
  return (
    <div style={{
      position: "absolute", left: "4.5%", bottom: `${spec.bottomPct ?? 24}%`, maxWidth: "72%", opacity: op,
      background: "rgba(0, 0, 0, 0.62)", padding: "12px 16px", borderRadius: 4, pointerEvents: "none",
      fontFamily: "'Courier New', 'Consolas', monospace", fontWeight: 700, fontSize: 28, lineHeight: 1.32,
      textShadow: "2px 2px 0 #000", color: "#ffffff",
    }}>
      {visible.slice(-5).map((l, i) => {
        const dt = f - (l.f ?? 0);
        const chars = l.typeLen ? Math.max(0, Math.min(l.text.length, Math.floor((dt / l.typeLen) * l.text.length))) : l.text.length;
        const msg = l.typeLen ? l.text.slice(0, chars) + (chars < l.text.length || Math.floor(dt / 8) % 2 === 0 ? "_" : "") : l.text;
        return (
          <div key={i} style={{ whiteSpace: "nowrap", overflow: "hidden" }}>
            {l.sender ? <span style={{ color: l.senderColor ?? "#ffd84d" }}>&lt;{l.sender}&gt; </span> : null}
            <span style={{ color: l.color ?? (l.sender ? "#ffffff" : "#ffff6e") }}>{msg}</span>
          </div>
        );
      })}
    </div>
  );
};

export type WorldMarkSpec = { at: [number, number, number]; text: string; color?: string; scale?: number; from?: number; to?: number; bob?: boolean };

const _markTexCache = new Map<string, THREE.Texture>();
function _worldMarkTexture(text: string, color: string): THREE.Texture {
  const k = `${text}|${color}`;
  const hit = _markTexCache.get(k);
  if (hit) return hit;
  const cv = document.createElement("canvas");
  cv.width = Math.max(256, text.length * 140);
  cv.height = 192;
  const ctx = cv.getContext("2d")!;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.font = "900 128px 'Arial Black', 'Segoe UI', Arial, sans-serif";
  ctx.lineJoin = "round";
  ctx.lineWidth = 22;
  ctx.strokeStyle = "#101218";
  ctx.strokeText(text, cv.width / 2, cv.height / 2 + 4);
  ctx.fillStyle = color;
  ctx.fillText(text, cv.width / 2, cv.height / 2 + 4);
  const t = new THREE.CanvasTexture(cv);
  t.colorSpace = THREE.SRGBColorSpace;
  _markTexCache.set(k, t);
  return t;
}

export const WorldMarks: React.FC<{ specs: WorldMarkSpec[] }> = ({ specs }) => {
  const frame = useMcFrame();
  return (
    <>
      {specs.map((sp, i) => {
        const a = sp.from ?? -1e9, b = sp.to ?? 1e9;
        if (frame < a || frame > b + 5) return null;
        const pin = sp.from !== undefined ? backOut((frame - a) / 6) : 1;
        const pout = sp.to !== undefined && frame > b ? 1 - c01((frame - b) / 5) : 1;
        const s = Math.max(0.001, pin * pout) * (sp.scale ?? 1);
        const col = sp.color ?? (sp.text === "X" ? "#ff3b30" : sp.text === "?" ? "#ffd84d" : "#78ff68");
        const tex = _worldMarkTexture(sp.text, col);
        const dy = sp.bob !== false ? Math.sin(frame / 9 + i) * 0.08 : 0;
        const aspect = Math.max(1.3, sp.text.length * 0.73);
        return (
          <sprite key={`wm${i}`} position={[sp.at[0], sp.at[1] + dy, sp.at[2]]} scale={[0.95 * s * aspect, 0.95 * s, 1]} renderOrder={1140}>
            <spriteMaterial map={tex} transparent depthTest={true} depthFunc={THREE.LessEqualDepth} fog={false} toneMapped={false} />
          </sprite>
        );
      })}
    </>
  );
};

export const EndToast: React.FC<{ spec: { f?: number; text?: string; to?: number }; f: number }> = ({ spec, f }) => {
  const a = spec.f ?? 0, b = spec.to ?? 1e9;
  if (f < a || f > b + 5) return null;
  const s = Math.min(1, backOut((f - a) / 7));
  return (
    <div style={{
      position: "absolute", left: "50%", top: "48%", transform: `translate(-50%, -50%) scale(${s})`,
      background: "#ffffff", color: "#111111", borderRadius: 999, padding: "12px 26px",
      fontFamily: "'Segoe UI', Arial, sans-serif", fontWeight: 800, fontSize: 30,
      boxShadow: "0 8px 24px rgba(0,0,0,0.45)", display: "flex", alignItems: "center", gap: 10, pointerEvents: "none",
    }}>
      <span>✓</span><span>{spec.text ?? "Subscribed"}</span>
    </div>
  );
};

export const SimToasts: React.FC<{ specs: import("./direction").SimToastSpec[]; f: number }> = ({ specs, f }) => {
  const active = specs.filter((st) => f >= st.f && f <= (st.to ?? st.f + 95));
  if (!active.length) return null;
  return (
    <>
      {active.map((st, idx) => {
        const isChal = st.kind === "challenge", isGoal = st.kind === "goal";
        const hdr = isChal ? "Challenge Complete!" : isGoal ? "Goal Reached!" : "Advancement Made!";
        const col = isChal ? "#e066ff" : isGoal ? "#55ffff" : "#ffff55";
        const slide = backOut((f - st.f) / 7);
        const out = st.to !== undefined && f > st.to - 8 ? 1 - c01((f - (st.to - 8)) / 8) : 1;
        return (
          <div key={idx} style={{
            position: "absolute", right: "2.5%", top: `${4 + idx * 10}%`,
            transform: `translateX(${(1 - slide) * 115}%)`, opacity: out,
            background: "#212121", border: "4px solid #555555", outline: "3px solid #000000", borderRadius: 6,
            padding: "12px 22px", fontFamily: "'Courier New', 'Consolas', monospace", pointerEvents: "none",
            boxShadow: "0 8px 24px rgba(0,0,0,0.65)", minWidth: 320,
          }}>
            <div style={{ color: col, fontWeight: 800, fontSize: 24, lineHeight: 1.2, textShadow: "2px 2px 0 #000" }}>{hdr}</div>
            <div style={{ color: "#ffffff", fontWeight: 700, fontSize: 22, lineHeight: 1.25, textShadow: "2px 2px 0 #000" }}>{st.title}</div>
            {st.subtitle ? <div style={{ color: "#cccccc", fontSize: 16, marginTop: 2 }}>{st.subtitle}</div> : null}
          </div>
        );
      })}
    </>
  );
};

export const SimSidebar: React.FC<{ spec: import("./direction").SimSidebarSpec; f: number }> = ({ spec, f }) => {
  const a = spec.f ?? 0, b = spec.to ?? 1e9;
  if (f < a || f > b || !spec.rows?.length) return null;
  return (
    <div style={{
      position: "absolute", right: "1.8%", top: "45%", transform: "translateY(-50%)",
      background: "rgba(0, 0, 0, 0.56)", padding: "10px 16px", borderRadius: 4, pointerEvents: "none",
      fontFamily: "'Courier New', 'Consolas', monospace", fontSize: 22, lineHeight: 1.4, minWidth: 210,
      textShadow: "2px 2px 0 #000",
    }}>
      <div style={{ color: "#ffff55", fontWeight: 800, textAlign: "center", marginBottom: 4 }}>{spec.title}</div>
      {spec.rows.map((row, idx) => (
        <div key={idx} style={{ display: "flex", justifyContent: "space-between", gap: 24, color: "#ffffff" }}>
          <span>{row[0]}</span>
          <span style={{ color: "#ff5555", fontWeight: 700 }}>{String(row[1])}</span>
        </div>
      ))}
    </div>
  );
};
