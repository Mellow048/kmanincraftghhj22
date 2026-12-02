import { Block, cam, storyScene } from "../../engine";
import {
  Juke,
  Kid,
  Warden,
  boyFar,
  ease,
  kick,
  moveBetween,
  ramp,
  recordMark,
  subFace,
  subProp,
  subWarden,
  timing,
  wordAt,
} from "./kit";

const slipW = wordAt("3.heel", "stone");
const flashW = wordAt("3.sculk", "flashed");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "One Mistake",
  shots: [
    {
      cue: "3.music",
      subjects: [subFace("kid"), subProp("juke", [0, 0.25, 0], [0.53, 0.55, 0.53])],
      grade: "lantern-story",
      ...cam.push({
        on: [0.15, 0.88, -3.05],
        dist: 4.1,
        to: 3.5,
        yaw: -10,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid's face lights up with wonder as green music notes float out of the jukebox.",
      stage: (t) => (
        <>
          <group key="juke" position={[recordMark[0], recordMark[1] + Math.sin(t * 6) * 0.005, recordMark[2]]}>
            <Juke at={[0, 0, 0]} t={t} play />
          </group>
          <Kid key="kid" position={[-0.15, 0.02, -3.05]} rotationY={1.4} time={t} animation="idle" face="smile" look={recordMark} />
        </>
      ),
    },
    {
      cue: "3.beat",
      subjects: [subProp("juke", [0, 0.35, 0], [0.53, 0.7, 0.53])],
      grade: "lantern-story",
      ...cam.push({
        on: [recordMark[0], 0.45, recordMark[2]],
        dist: 2.5,
        to: 2.0,
        yaw: 12,
        pitch: 14,
        fov: 40,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Three bright beat pulses pop from the jukebox in the exact two-quick, one-slow rhythm of Dad's tap.",
      stage: (t) => {
        const pulse = kick(t, 0.45, 0.16) + kick(t, 0.75, 0.16) + kick(t, 1.25, 0.36);
        return (
          <group key="juke" position={[recordMark[0], recordMark[1] + pulse * 0.02, recordMark[2]]}>
            <Juke at={[0, 0, 0]} t={t} play />
            {pulse > 0.05 && (
              <Block position={[0, 0.65, 0]} size={[0.5 + pulse * 0.2, 0.06, 0.5 + pulse * 0.2]} color="#9bd781" emissive="#6eab62" emissiveIntensity={0.85} opacity={Math.min(0.85, pulse)} castShadow={false} />
            )}
          </group>
        );
      },
    },
    {
      cue: "3.want",
      subjects: [subFace("kid"), subProp("juke", [0, 0.25, 0], [0.53, 0.5, 0.53])],
      grade: "lantern-story",
      ...cam.push({
        on: [0.15, 0.9, -3.05],
        dist: 4.1,
        to: 3.5,
        yaw: 14,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid eagerly leans in to pick up the jukebox to share the song with Dad.",
      stage: (t) => (
        <>
          <group key="juke" position={recordMark}>
            <Juke at={[0, 0, 0]} t={t} play />
          </group>
          <Kid key="kid" position={[-0.15, 0.02, -3.05]} rotationY={1.5} time={t} animation="reach" face="grin" look={recordMark} />
        </>
      ),
    },
    {
      cue: "3.heel",
      subjects: [subProp("foot", [0, 0.12, 0], [0.3, 0.28, 0.38])],
      grade: "lantern-story",
      ...cam.push({
        on: [boyFar[0], 0.15, boyFar[2]],
        dist: 2.3,
        to: 1.85,
        yaw: -36,
        pitch: 22,
        fov: 40,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Close-up on the kid's shoe stepping backward off the wool carpet onto bare stone; cyan shockwave ripples out.",
      impacts: [{ at: slipW, amp: 0.04, dur: 0.28 }],
      stage: (t) => {
        const step = ease(ramp(t, Math.max(0, slipW - 0.25), slipW));
        const ring = ease(ramp(t, slipW, slipW + 0.55));
        return (
          <>
            <group key="foot" position={[boyFar[0], 0.02 + (1 - step) * 0.14, boyFar[2]]}>
              <Block position={[0, 0.08, 0]} size={[0.24, 0.16, 0.34]} color="#3b527c" />
            </group>
            {t >= slipW && (
              <Block position={[boyFar[0], 0.04, boyFar[2]]} size={[0.4 + ring * 1.4, 0.03, 0.4 + ring * 1.4]} color="#55eac5" emissive="#27adb9" emissiveIntensity={0.9} opacity={1 - ring} castShadow={false} />
            )}
          </>
        );
      },
    },
    {
      cue: "3.sculk",
      subjects: [subProp("pulse", [0, 0.1, 0], [0.7, 0.25, 0.7])],
      grade: "lantern-story",
      ...cam.push({
        on: [0, 0.25, -2.0],
        onTo: [0, 0.25, 0.8],
        dist: 5.8,
        to: 5.1,
        yaw: -16,
        pitch: 26,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Camera tracks the bright blue sculk pulse racing across the bridge toward the far side.",
      stage: (t) => {
        const travel = ease(ramp(t, Math.max(0, flashW - 0.15), flashW + 0.85));
        const pz = -2.0 + travel * 2.8;
        return (
          <group key="pulse" position={[0, 0.06, pz]}>
            <Block position={[0, 0, 0]} size={[0.95, 0.08, 0.95]} color="#55eac5" emissive="#27adb9" emissiveIntensity={1.1} opacity={0.9} castShadow={false} />
          </group>
        );
      },
    },
    {
      cue: "3.turn",
      subjects: [subWarden("dad", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [0.3, 1.75, 2.8],
        onTo: [0.15, 1.75, 1.6],
        dist: 5.6,
        to: 4.9,
        yaw: -165,
        pitch: 6,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Dad's ears flash cyan on the far side of the bridge and he charges straight toward the sound.",
      stage: (t) => {
        const w = moveBetween([0.3, 0.02, 2.9], [0.15, 0.02, 1.6], t, 0.35, 1.8);
        return (
          <group key="dad" position={w.position}>
            <Warden at={[0, 0, 0]} yaw={Math.PI} stride={w.animDistance * 3.2} crouch={0.45} alert={1} hear={t} bib="#b38a52" />
          </group>
        );
      },
    },
  ],
});
