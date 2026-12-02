import { Block, cam, storyScene } from "../../engine";
import {
  Chip,
  Kid,
  Warden,
  ease,
  kick,
  ledgeMark,
  mix,
  ramp,
  subFace,
  subProp,
  subWarden,
  timing,
  wordAt,
} from "./kit";

const knock1 = wordAt("5.knock", "two");
const knock2 = wordAt("5.knock", "quick");
const knock3 = wordAt("5.knock", "slow");
const fallW = wordAt("5.turn", "fell");
const pullW = wordAt("5.save", "pulled");

export const scene5 = storyScene(timing, {
  id: "scene5",
  title: "My First Sound",
  shots: [
    {
      cue: "5.catch",
      subjects: [subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [ledgeMark[0], 0.45, ledgeMark[2]],
        dist: 3.4,
        to: 2.75,
        yaw: -115,
        pitch: 12,
        fov: 42,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid clings to the stone ledge with his feet dangling over the abyss.",
      stage: (t) => (
        <Kid key="kid" position={[ledgeMark[0], -0.68, ledgeMark[2]]} rotationY={-2.2} time={t} animation="reachUp" face="fear" look={[0, 0.5, 0.2]} />
      ),
    },
    {
      cue: "5.crack",
      subjects: [subProp("chip", [0, 0, 0], [0.22, 0.22, 0.22]), subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [ledgeMark[0] + 0.15, 0.35, ledgeMark[2]],
        dist: 3.5,
        to: 2.9,
        yaw: -155,
        pitch: 10,
        fov: 44,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "A loose stone chip falls from above past the kid's dangling boot.",
      stage: (t) => {
        const drop = ease(ramp(t, 0.2, 1.1));
        return (
          <>
            <group key="chip" position={[ledgeMark[0] + 0.3, 0.7 - drop * 1.1, ledgeMark[2] - 0.1]}>
              <Chip at={[0, 0, 0]} />
            </group>
            <Kid key="kid" position={[ledgeMark[0], -0.68, ledgeMark[2]]} rotationY={-2.2} time={t} animation="reachUp" face="wow" look={[0.1, 0.8, 0.2]} />
          </>
        );
      },
    },
    {
      cue: "5.choice",
      subjects: [subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [ledgeMark[0], 0.48, ledgeMark[2]],
        dist: 2.6,
        to: 2.1,
        yaw: -95,
        pitch: -4,
        fov: 40,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Tight close-up on the kid's face shifting from terror to resolve.",
      stage: (t) => (
        <Kid key="kid" position={[ledgeMark[0], -0.68, ledgeMark[2]]} rotationY={-2.2} time={t} animation="reachUp" face="brave" look={[0, 0.8, 0.2]} />
      ),
    },
    {
      cue: "5.knock",
      subjects: [subFace("kid"), subProp("ring", [0, 0, 0], [0.55, 0.22, 0.55])],
      grade: "lantern-story",
      ...cam.push({
        on: [ledgeMark[0], 0.15, ledgeMark[2]],
        dist: 3.6,
        to: 2.9,
        yaw: -165,
        pitch: 14,
        fov: 44,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid knocks two quick knocks and one slow one on the stone ledge; three cyan shockwaves pulse outward.",
      impacts: [
        { at: knock1, amp: 0.03, dur: 0.15 },
        { at: knock2, amp: 0.03, dur: 0.15 },
        { at: knock3, amp: 0.045, dur: 0.25 },
      ],
      stage: (t) => {
        const hit = kick(t, knock1, 0.15) + kick(t, knock2, 0.15) + kick(t, knock3, 0.34);
        return (
          <>
            <Kid key="kid" position={[ledgeMark[0], -0.68, ledgeMark[2]]} rotationY={-2.2} time={t} animation="press" face="brave" look={[ledgeMark[0], -0.5, ledgeMark[2]]} />
            <group key="ring" position={[ledgeMark[0], -0.68, ledgeMark[2]]}>
              <Block position={[0, 0, 0]} size={[0.5 + hit * 1.1, 0.05, 0.5 + hit * 1.1]} color="#55eac5" emissive="#27adb9" emissiveIntensity={0.95} opacity={Math.min(0.9, 0.15 + hit * 0.85)} castShadow={false} />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.turn",
      subjects: [subWarden("dad", true), subProp("slab", [0, 0, 0], [0.55, 0.22, 0.5])],
      grade: "lantern-story",
      ...cam.push({
        on: [0.1, 0.9, 0.25],
        dist: 6.1,
        to: 5.4,
        yaw: -145,
        pitch: 14,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Dad snaps his head toward the ledge right as the loose bridge block beside his boot drops into the void.",
      stage: (t) => {
        const drop = ease(ramp(t, Math.max(0.1, fallW - 0.1), fallW + 0.6));
        return (
          <>
            <group key="dad" position={[0.1, 0.02, 0.45]} rotation-y={-2.3 - drop * 0.1}>
              <Warden at={[0, 0, 0]} yawHead={-0.6} crouch={0.55} alert={1} hear={t} bib="#b38a52" />
            </group>
            <group key="slab" position={[-0.35, -0.08 - drop * 0.55, -0.25]}>
              <Chip at={[0, 0, 0]} wide />
            </group>
          </>
        );
      },
    },
    {
      cue: "5.save",
      subjects: [subWarden("dad", true), subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [-0.45, 1.1, 0.1],
        dist: 5.6,
        to: 4.9,
        yaw: -145,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Dad kneels at the bridge edge, reaches his huge arm down, and lifts the kid safely back onto the wool.",
      stage: (t) => {
        const pull = ease(ramp(t, Math.max(0.15, pullW - 0.2), pullW + 0.65));
        const kidPos = mix([ledgeMark[0] + 0.2, -0.55, ledgeMark[2]], [-0.45, 0.04, 0.45], pull);
        return (
          <>
            <group key="dad" position={[0.1, 0.02, 0.45]}>
              <Warden at={[0, 0, 0]} yaw={-1.8} crouch={0.7 - pull * 0.25} reach={mix([-0.85, 0.2, 0.5], [-0.55, 0.95, 0.4], pull)} bib="#b38a52" />
            </group>
            <Kid key="kid" position={kidPos} rotationY={1.2} time={t} animation={pull < 0.85 ? "reachUp" : "idle"} face={pull > 0.7 ? "smile" : "wow"} look={[0.1, 1.4, 0.45]} />
          </>
        );
      },
    },
  ],
});
