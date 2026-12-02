import { Block, cam, storyScene } from "../../engine";
import type { Vec3 } from "../../engine";
import {
  Kid,
  Parcel,
  Warden,
  ease,
  kick,
  mix,
  ramp,
  subFace,
  subProp,
  subWarden,
  timing,
  wordAt,
} from "./kit";

const dropAt = wordAt("1.town", "sound");
const tap1 = wordAt("1.pattern", "Two");
const tap2 = wordAt("1.pattern", "quick");
const tap3 = wordAt("1.pattern", "slow");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "A Town Of Wardens",
  shots: [
    {
      cue: "1.town",
      subjects: [subFace("kid"), subWarden("dad", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [0.15, 1.45, -0.9],
        onTo: [0.15, 1.5, -1.05],
        dist: 6.2,
        to: 5.4,
        yaw: 8,
        pitch: 7,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "market",
      note: "Frame-0 premise: yellow-hoodie kid on wool road surrounded by towering Wardens; a dropped parcel hits stone and every Warden head snaps toward it.",
      stage: (t) => {
        const snap = ease(ramp(t, dropAt - 0.05, dropAt + 0.25));
        const parcelDrop = ease(ramp(t, Math.max(0, dropAt - 0.35), dropAt + 0.05));
        return (
          <>
            <Kid key="kid" position={[-0.2, 0.04, 0.2]} rotationY={0.15} time={t} face={t >= dropAt ? "wow" : "smile"} look={[0.8, 0.2, -0.4]} animation={t >= dropAt ? "scared" : "wave"} />
            <group key="parcel" position={mix([0.9, 1.05, -0.35], [1.15, 0.16, -0.35], parcelDrop)} rotation={[parcelDrop * 0.4, 0.2, parcelDrop * 0.3]}>
              <Parcel />
            </group>
            <Warden at={[-1.0, 0.04, -1.8]} yaw={0.25 + snap * 0.55} yawHead={snap * 0.45} crouch={0.2 + snap * 0.35} alert={snap} hear={t >= dropAt ? t - dropAt : -1} bib="#b38a52" />
            <group key="dad" position={[0.45, 0.04, -1.9]} rotation-y={-0.25 - snap * 0.35}>
              <Warden at={[0, 0, 0]} yawHead={-snap * 0.35} crouch={0.25 + snap * 0.3} alert={snap} hear={t >= dropAt ? t - dropAt - 0.06 : -1} bib="#b36553" coat="#514544" scale={0.92} />
            </group>
            <Warden at={[-2.2, 0.04, -3.5]} yaw={0.4 + snap * 0.4} alert={snap * 0.8} bib="#67898c" scale={0.85} />
            <Warden at={[2.3, 0.04, -3.6]} yaw={-0.4 - snap * 0.4} alert={snap * 0.8} bib="#69845f" scale={0.88} />
          </>
        );
      },
    },
    {
      cue: "1.dad",
      subjects: [subWarden("dad-cu", true), subWarden("mum-cu", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [0.12, 1.85, -1.55],
        dist: 6.0,
        to: 5.3,
        yaw: -8,
        pitch: 4,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "market",
      note: "Close two-shot on towering Dad and aproned Mum leaning gently over the market stall.",
      stage: (t) => {
        const lean = ease(ramp(t, 0.1, 0.9));
        return (
          <>
            <group key="dad-cu" position={[-0.35, 0.04, -1.4]} rotation-y={0.35 + lean * 0.04}>
              <Warden at={[0, 0, 0]} yawHead={0.18} crouch={0.35 + 0.15 * lean} bib="#b38a52" />
            </group>
            <group key="mum-cu" position={[0.58, 0.04, -1.8]} rotation-y={-0.3 - lean * 0.04}>
              <Warden at={[0, 0, 0]} yawHead={-0.15} crouch={0.28 + 0.1 * lean} scale={0.88} bib="#b36553" coat="#514544" trade={0.3 * lean} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.tap",
      subjects: [subFace("kid"), subWarden("dad", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [0.05, 1.4, -1.15],
        onTo: [0.05, 1.35, -1.1],
        dist: 5.2,
        to: 4.5,
        yaw: 14,
        pitch: 8,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "market",
      note: "Dad kneels and reaches his huge hand toward the kid's wrist before he leaves.",
      stage: (t) => {
        const reachP = ease(ramp(t, 0.15, 0.85));
        const dadPos: Vec3 = [0.35, 0.04, -1.55];
        return (
          <>
            <Kid key="kid" position={[-0.3, 0.04, -0.75]} rotationY={2.4} time={t} face="smile" look={[0.35, 1.4, -1.55]} animation="idle" />
            <group key="dad" position={dadPos} rotation-y={-0.45 - reachP * 0.05}>
              <Warden at={[0, 0, 0]} yawHead={-0.2} crouch={0.45 + 0.25 * reachP} bib="#b38a52" reach={mix([-0.7, 1.1, 0.2], [-0.45, 0.82, 0.85], reachP)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.pattern",
      subjects: [subProp("wrist", [-0.15, 0, 0], [0.36, 0.2, 0.2])],
      grade: "lantern-story",
      ...cam.push({
        on: [-0.35, 0.96, -2.9],
        dist: 2.3,
        to: 1.9,
        yaw: 12,
        pitch: 14,
        fov: 40,
        ease: "inOutSine",
      }),
      zone: "market",
      note: "Tight close-up on the wrist: Dad's huge green-teal finger taps two quick taps and one slow one.",
      stage: (t) => {
        const tap = kick(t, tap1, 0.16) + kick(t, tap2, 0.16) + kick(t, tap3, 0.36);
        return (
          <>
            <group key="wrist" position={[-0.22, 0.96 - 0.06 * tap, -2.9]}>
              <Block position={[-0.08, 0, 0]} size={[0.28, 0.13, 0.15]} color="#e7ad83" />
              <Block position={[-0.25, 0, 0]} size={[0.18, 0.145, 0.16]} color="#cf8443" />
            </group>
            <Block position={[-0.12, 1.18 - 0.13 * tap, -2.9]} size={[0.16, 0.26, 0.18]} color="#426568" />
          </>
        );
      },
    },
  ],
});
