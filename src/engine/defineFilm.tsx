import { createContext, useContext, useMemo } from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { Camera, pickShot } from "./Camera";
import { Captions } from "./Captions";
import { HudOverlay } from "./Hud";
import { CollisionProvider, SceneColliderCollector } from "./collision";
import { GlowProvider, Look } from "./Look";
import { PostFX } from "./shaders";
import type { FilmConfig, HudFilter, SceneDef, Shot } from "./types";
import { clamp01 } from "./math";

const CANVAS_FILTER_CSS: Record<HudFilter, string> = {
  sepia: "sepia(0.88) contrast(1.06) brightness(0.95)",
  bw: "grayscale(1) contrast(1.12)",
  vintage: "sepia(0.55) saturate(0.75) contrast(1.08)",
};

type SceneInfo = { id: string; title: string; index: number; duration: number; elapsed: number };

const SceneContext = createContext<SceneInfo | null>(null);

/** The shot that is on screen right now, wherever you ask from (world, scene, engine). */
export type ActiveShot = {
  shot: Shot;
  scene: SceneDef;
  sceneIndex: number;
  shotIndex: number;
  /** Seconds since this shot's cut. */
  t: number;
  /** Seconds since the scene began. */
  sceneT: number;
};

const ActiveShotContext = createContext<ActiveShot | null>(null);

/** Which shot is on screen. Works in `World`, where `useTime()` has no scene. */
export function useActiveShot(): ActiveShot | null {
  const rs = (globalThis as { __REHEARSAL_SHOT__?: ActiveShot | null }).__REHEARSAL_SHOT__;
  if (rs !== undefined) return rs;
  return useContext(ActiveShotContext);
}

/** Seconds since the start of the current scene. */
export function useTime(): number {
  const rt = (globalThis as { __REHEARSAL_TIME__?: number }).__REHEARSAL_TIME__;
  if (rt !== undefined) return rt;
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return frame / fps;
}

/** Seconds since the start of the whole film. Only valid outside a <Sequence>. */
export function useFilmTime(): number {
  return useTime();
}

/** Info about the current beat. */
export function useScene(): SceneInfo {
  const ctx = useContext(SceneContext);
  if (!ctx) throw new Error("useScene() must be called inside a scene component.");
  return ctx;
}

export const SceneMount: React.FC<{ def: SceneDef; index: number; authored?: boolean }> = ({ def, index, authored }) => {
  const elapsed = useTime();
  return (
    <SceneContext.Provider value={{ id: def.id, title: def.title, index, duration: def.duration, elapsed }}>
      <Camera shots={def.shots} duration={def.duration} sceneId={def.id} authored={authored} />
      <def.Component />
    </SceneContext.Provider>
  );
};

/** Identity helper that gives scene files autocomplete and catches typos early. */
export function defineScene(def: SceneDef): SceneDef {
  return def;
}

const Fade: React.FC<{ fadeIn?: number; fadeOut?: number; total: number }> = ({ fadeIn = 0, fadeOut = 0, total }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const inAlpha = fadeIn > 0 ? 1 - clamp01(t / fadeIn) : 0;
  const outAlpha = fadeOut > 0 ? clamp01((t - (total - fadeOut)) / fadeOut) : 0;
  const alpha = Math.max(inAlpha, outAlpha);
  if (alpha <= 0) return null;
  return <AbsoluteFill style={{ backgroundColor: "#000", opacity: alpha, pointerEvents: "none" }} />;
};

const FilmView: React.FC<{ config: FilmConfig }> = ({ config }) => {
  const { fps, width, height } = useVideoConfig();
  const frame = useCurrentFrame();

  // Lay the scenes out in FRAMES, not seconds. Rounding each scene's start and
  // length independently can leave a one-frame gap or overlap between scenes
  // (scene N ends on frame 101, scene N+1 starts on frame 102). Accumulating
  // frames keeps every scene butt-joined to the previous one.
  const sequences = useMemo(() => {
    let cursorFrames = 0;
    return config.scenes.map((scene, index) => {
      const from = cursorFrames;
      const durationInFrames = Math.max(1, Math.round(scene.duration * fps));
      cursorFrames += durationInFrames;
      return { scene, index, from, durationInFrames };
    });
  }, [config.scenes, fps]);

  // The shot on screen at this frame. The world, the lighting and the captions
  // sit outside the scene <Sequence>s, so they get it from here.
  const active = useMemo<ActiveShot>(() => {
    const seq =
      sequences.find((s) => frame >= s.from && frame < s.from + s.durationInFrames) ?? sequences[sequences.length - 1];
    const sceneT = (frame - seq.from) / fps;
    const shot = pickShot(seq.scene.shots, sceneT);
    return {
      shot,
      scene: seq.scene,
      sceneIndex: seq.index,
      shotIndex: seq.scene.shots.indexOf(shot),
      t: sceneT - shot.at,
      sceneT,
    };
  }, [sequences, frame, fps]);

  const canvasFilter = active.shot.hud?.filter ? CANVAS_FILTER_CSS[active.shot.hud.filter] : undefined;

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill style={canvasFilter ? { filter: canvasFilter } : undefined}>
        <ThreeCanvas
          width={width}
          height={height}
          shadows
          dpr={1}
          camera={{
            fov: 38,
            near: 0.22,
            far: 140,
            position: [0, 1.5, 5],
          }}
          gl={{
            antialias: true,
            alpha: false,
            toneMapping: THREE.ACESFilmicToneMapping,
            toneMappingExposure: 1.05,
          }}
        >
          <CollisionProvider>
          {!config.pictureCheck ? <SceneColliderCollector /> : null}
          <GlowProvider value={config.post?.bloom ?? 1}>
          <ActiveShotContext.Provider value={active}>
            <Look preset={active.shot.look ?? config.look} post={config.post} focus={active.shot.target} />
            {(active.shot.grade || config.post?.shaders) ? <PostFX settings={active.shot.grade ?? config.post?.shaders} /> : null}
            {config.World ? <config.World /> : null}

            {sequences.map(({ scene, index, from, durationInFrames }) => (
            <Sequence
              key={scene.id}
              from={from}
              durationInFrames={durationInFrames}
              layout="none"
              name={`${scene.id} · ${scene.title}`}
            >
                <SceneMount def={scene} index={index} authored={Boolean(config.pictureCheck)} />
              </Sequence>
            ))}
          </ActiveShotContext.Provider>
          </GlowProvider>
          </CollisionProvider>
        </ThreeCanvas>
      </AbsoluteFill>
      <HudOverlay hud={active.shot.hud} localT={active.t} />
      {config.captions ? <Captions {...config.captions} /> : null}

      {config.audio ? (
        <Audio src={staticFile(config.audio.src)} volume={config.audio.volume ?? 1} />
      ) : null}
      {config.audioCues?.map((cue, index) => (
        <Sequence
          key={`audio-${index}`}
          from={Math.round(cue.at * fps)}
          durationInFrames={Math.max(1, Math.round((cue.duration ?? config.scenes.reduce((a, s) => a + s.duration, 0) - cue.at) * fps))}
          layout="none"
        >
          <Audio src={staticFile(cue.src)} volume={cue.volume ?? 1} />
        </Sequence>
      ))}

      <Fade fadeIn={config.fadeIn} fadeOut={config.fadeOut} total={config.scenes.reduce((a, s) => a + s.duration, 0)} />
    </AbsoluteFill>
  );
};

export type Film = FilmConfig & {
  Component: React.FC;
  durationInFrames: number;
  fps: number;
  width: number;
  height: number;
  totalSeconds: number;
};

/**
 * Turns a film config into a Remotion composition. One film = one folder =
 * one MP4. The folder name should be the slug of the title.
 */
export function defineFilm(config: FilmConfig): Film {
  const fps = config.fps ?? 30;
  const width = config.width ?? 1080;
  const height = config.height ?? 1920;

  if (!config.id.match(/^[a-z0-9]+(-[a-z0-9]+)*$/)) {
    throw new Error(`Film id "${config.id}" must be kebab-case, e.g. "the-schedule".`);
  }
  if (config.pictureCheck && !config.World) {
    throw new Error(`Picture-checked film "${config.id}" must mount its set: pass World to defineFilm.`);
  }
  if (config.scenes.length === 0) throw new Error("A film needs at least one scene.");

  const ids = new Set<string>();
  for (const scene of config.scenes) {
    if (ids.has(scene.id)) throw new Error(`Duplicate scene id "${scene.id}".`);
    ids.add(scene.id);
    if (scene.duration <= 0) throw new Error(`Scene "${scene.id}" needs a positive duration.`);
    if (scene.shots.length === 0) throw new Error(`Scene "${scene.id}" has no shots.`);
    for (const shot of scene.shots) {
      if (shot.cameraWindow) {
        const [start, end] = shot.cameraWindow;
        if (!Number.isFinite(start) || !Number.isFinite(end) || start < 0 || end <= start || end > shot.dur + 1e-6 || shot.locked) {
          throw new Error(`Camera window for "${config.id}/${scene.id}/${shot.cue ?? shot.at}" must fit inside a moving shot.`);
        }
      }
      if (!shot.note) throw new Error(`A shot in "${scene.id}" is missing its storytelling note.`);
    }
  }

  const totalSeconds = config.scenes.reduce((a, s) => a + s.duration, 0);
  const durationInFrames = Math.max(1, Math.round(totalSeconds * fps));

  const Component: React.FC = () => <FilmView config={config} />;

  return { ...config, fps, width, height, totalSeconds, durationInFrames, Component };
}
