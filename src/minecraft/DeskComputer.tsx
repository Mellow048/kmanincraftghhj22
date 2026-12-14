import React, { useMemo } from "react";
import * as THREE from "three";
import { useMcFrame } from "./mcTime";

export type ComputerSpec = {
  /** World base point resting flush on desk top (e.g. [0.4, 1.0, -3.5]) */
  at: [number, number, number];
  /** Yaw in degrees (0 faces +z toward room/camera) */
  facing?: number;
  /** Render broken keyboard with half the letter keys missing + loose keycaps beside it */
  brokenKeys?: boolean;
  /** Optional screen motif: "mc" (default: Overworld), "chat", or "off" */
  screen?: "mc" | "chat" | "off";
  /** Optional [frame, clickAmt 0..1] keys for left mouse button depression */
  click?: [number, number][];
  /** Optional chat username & message shown on monitor HUD (defaults to neutral Minecraft HUD) */
  chatUser?: string;
  chatText?: string;
  promptText?: string;
};

const evalKeys = (keys: [number, number][] | undefined, frame: number): number => {
  if (!keys?.length) return 0;
  if (frame <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [f0, v0] = keys[i - 1], [f1, v1] = keys[i];
    if (frame <= f1) {
      const t = Math.max(0, Math.min(1, (frame - f0) / Math.max(1, f1 - f0)));
      return v0 + (v1 - v0) * (t * t * (3 - 2 * t));
    }
  }
  return keys[keys.length - 1][1];
};

const makeScreenTexture = (
  mode: "mc" | "chat" | "off",
  chatUser?: string,
  chatText?: string,
  promptText?: string,
): THREE.CanvasTexture => {
  const cv = document.createElement("canvas");
  cv.width = 256;
  cv.height = 144;
  const g = cv.getContext("2d")!;
  g.imageSmoothingEnabled = false;
  if (mode === "off") {
    g.fillStyle = "#0b0e14";
    g.fillRect(0, 0, 256, 144);
  } else {
    // Pixel Minecraft window scene: twilight sky + green meadow + dirt wall + broken chat box
    const sky = g.createLinearGradient(0, 0, 0, 88);
    sky.addColorStop(0, "#1c2c52");
    sky.addColorStop(1, "#4e7ac7");
    g.fillStyle = sky;
    g.fillRect(0, 0, 256, 90);
    g.fillStyle = "#dce8ff";
    g.fillRect(28, 16, 44, 10);
    g.fillRect(166, 22, 52, 11);
    g.fillStyle = "#3a7d2c";
    g.fillRect(0, 84, 256, 60);
    g.fillStyle = "#5c3e26";
    g.fillRect(92, 52, 68, 42);
    g.fillStyle = "#7a5334";
    for (let x = 94; x < 156; x += 14) {
      for (let y = 54; y < 90; y += 12) g.fillRect(x, y, 11, 9);
    }
    // Crosshair + hotbar
    g.fillStyle = "rgba(255,255,255,0.85)";
    g.fillRect(126, 66, 4, 1);
    g.fillRect(127, 65, 2, 4);
    g.fillStyle = "rgba(20,20,24,0.8)";
    g.fillRect(58, 126, 140, 14);
    g.strokeStyle = "#888";
    g.lineWidth = 2;
    g.strokeRect(59, 127, 138, 12);
    g.fillStyle = "#7c5231";
    g.fillRect(63, 129, 10, 8);
    // Screen overlay banner (neutral gameplay HUD by default, or custom chat prompt)
    g.fillStyle = "rgba(10,12,18,0.85)";
    g.fillRect(8, 86, 122, 32);
    g.fillStyle = chatUser ? "#ffd84d" : "#e2e8f0";
    g.font = "bold 11px monospace";
    const banner = chatUser ? `<${chatUser}> ${chatText ?? "..."}` : (chatText ?? "Minecraft 1.21");
    g.fillText(banner.slice(0, 20), 12, 99);
    g.fillStyle = chatUser ? "#ff5555" : "#4ade80";
    g.fillText((promptText ?? (chatUser ? ">   _  _  ?" : "Day 1  Survival")).slice(0, 20), 12, 113);
  }
  const tex = new THREE.CanvasTexture(cv);
  tex.magFilter = THREE.NearestFilter;
  tex.minFilter = THREE.LinearFilter;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
};

const KEY_MISSING = new Set([
  "1,3", "1,4", "1,6", "1,8", "1,9", "1,11",
  "2,2", "2,4", "2,5", "2,7", "2,8", "2,10", "2,12",
  "3,3", "3,5", "3,6", "3,9", "3,11",
]);

const ComputerUnit: React.FC<{ spec: ComputerSpec }> = ({ spec }) => {
  const frame = useMcFrame();
  const mode = spec.screen ?? "mc";
  const screenTex = useMemo(
    () => makeScreenTexture(mode, spec.chatUser, spec.chatText, spec.promptText),
    [mode, spec.chatUser, spec.chatText, spec.promptText],
  );
  const yaw = ((spec.facing ?? 0) * Math.PI) / 180;
  const clickK = evalKeys(spec.click, frame);

  const keycaps = useMemo(() => {
    const out: { x: number; z: number; missing: boolean }[] = [];
    for (let r = 0; r < 5; r++) {
      for (let c = 0; c < 14; c++) {
        const missing = !!spec.brokenKeys && KEY_MISSING.has(`${r},${c}`);
        out.push({ x: -0.275 + c * 0.042, z: -0.072 + r * 0.036, missing });
      }
    }
    return out;
  }, [spec.brokenKeys]);

  return (
    <group position={spec.at} rotation={[0, yaw, 0]}>
      {/* Monitor stand + neck */}
      <mesh position={[-0.08, 0.015, -0.06]} castShadow receiveShadow>
        <boxGeometry args={[0.38, 0.03, 0.22]} />
        <meshStandardMaterial color="#252830" roughness={0.65} />
      </mesh>
      <mesh position={[-0.08, 0.16, -0.10]} rotation={[-0.08, 0, 0]} castShadow>
        <boxGeometry args={[0.09, 0.28, 0.06]} />
        <meshStandardMaterial color="#2d313b" roughness={0.6} />
      </mesh>
      {/* Monitor frame + backplate */}
      <group position={[-0.08, 0.45, -0.08]} rotation={[-0.04, 0, 0]}>
        <mesh castShadow receiveShadow>
          <boxGeometry args={[0.98, 0.56, 0.055]} />
          <meshStandardMaterial color="#191b22" roughness={0.5} />
        </mesh>
        {/* Glowing screen plane */}
        <mesh position={[0, 0, 0.029]}>
          <planeGeometry args={[0.90, 0.48]} />
          <meshBasicMaterial map={screenTex} toneMapped={false} />
        </mesh>
        {mode !== "off" && (
          <pointLight position={[0, -0.05, 0.45]} color="#68a8ff" intensity={0.85} distance={3.0} decay={1.6} />
        )}
      </group>

      {/* PC Tower on right side of desk */}
      <group position={[0.62, 0.23, -0.04]}>
        <mesh castShadow receiveShadow>
          <boxGeometry args={[0.26, 0.46, 0.44]} />
          <meshStandardMaterial color="#1f232c" roughness={0.55} />
        </mesh>
        {/* Glowing RGB / power stripe */}
        <mesh position={[-0.08, 0, 0.222]}>
          <boxGeometry args={[0.022, 0.38, 0.008]} />
          <meshBasicMaterial color="#38d4ff" toneMapped={false} />
        </mesh>
        <mesh position={[0.04, 0.14, 0.222]}>
          <boxGeometry args={[0.03, 0.03, 0.01]} />
          <meshBasicMaterial color="#55ff55" toneMapped={false} />
        </mesh>
      </group>

      {/* Mechanical Keyboard */}
      <group position={[-0.14, 0.022, 0.24]} rotation={[0.09, 0, 0]}>
        <mesh castShadow receiveShadow>
          <boxGeometry args={[0.64, 0.036, 0.21]} />
          <meshStandardMaterial color="#181a20" roughness={0.6} />
        </mesh>
        {keycaps.map((k, idx) =>
          k.missing ? (
            <mesh key={idx} position={[k.x, 0.017, k.z]}>
              <boxGeometry args={[0.026, 0.006, 0.024]} />
              <meshBasicMaterial color="#6e1e26" toneMapped={false} />
            </mesh>
          ) : (
            <mesh key={idx} position={[k.x, 0.024, k.z]} castShadow>
              <boxGeometry args={[0.031, 0.018, 0.026]} />
              <meshStandardMaterial color={idx % 14 === 0 ? "#475569" : "#d8dee9"} roughness={0.5} />
            </mesh>
          )
        )}
      </group>

      {/* Loose popped keycaps lying beside broken keyboard */}
      {spec.brokenKeys && (
        <group position={[-0.52, 0.012, 0.26]}>
          <mesh rotation={[0.4, 0.6, 0.2]} castShadow>
            <boxGeometry args={[0.032, 0.018, 0.028]} />
            <meshStandardMaterial color="#d8dee9" roughness={0.5} />
          </mesh>
          <mesh position={[0.07, 0.0, 0.06]} rotation={[-0.2, 1.1, 0.5]} castShadow>
            <boxGeometry args={[0.032, 0.018, 0.028]} />
            <meshStandardMaterial color="#cbd5e1" roughness={0.5} />
          </mesh>
        </group>
      )}

      {/* Mousepad + 3D Mouse */}
      <group position={[0.35, 0.005, 0.25]}>
        <mesh receiveShadow>
          <boxGeometry args={[0.26, 0.01, 0.28]} />
          <meshStandardMaterial color="#272c36" roughness={0.85} />
        </mesh>
        <group position={[0, 0.022 - clickK * 0.008, 0]}>
          <mesh castShadow>
            <boxGeometry args={[0.10, 0.036, 0.16]} />
            <meshStandardMaterial color="#2f3542" roughness={0.4} />
          </mesh>
          <mesh position={[0, 0.018, -0.035]}>
            <boxGeometry args={[0.018, 0.012, 0.036]} />
            <meshBasicMaterial color="#38d4ff" toneMapped={false} />
          </mesh>
        </group>
      </group>
    </group>
  );
};

export const DeskComputers: React.FC<{ specs?: ComputerSpec[] }> = ({ specs }) => {
  if (!specs?.length) return null;
  return (
    <>
      {specs.map((s, i) => (
        <ComputerUnit key={i} spec={s} />
      ))}
    </>
  );
};
