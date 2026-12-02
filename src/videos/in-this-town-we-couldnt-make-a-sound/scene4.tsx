import { cam, storyScene } from "../../engine";
import {
  Disc,
  Juke,
  Kid,
  Warden,
  boyEdge,
  ease,
  ledgeMark,
  mix,
  moveBetween,
  ramp,
  recordMark,
  subActor,
  subFace,
  subProp,
  subWarden,
  timing,
  wordAt,
} from "./kit";

const yankW = wordAt("4.stop", "disc");
const jumpW = wordAt("4.jump", "jumped");

export const scene4 = storyScene(timing, {
  id: "scene4",
  title: "The Broken Gap",
  shots: [
    {
      cue: "4.stop",
      subjects: [subFace("kid"), subProp("juke", [0, 0.25, 0], [0.53, 0.46, 0.53])],
      grade: "lantern-story",
      ...cam.push({
        on: [0.1, 0.85, -2.8],
        dist: 4.2,
        to: 3.6,
        yaw: -14,
        pitch: 12,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid yanks the disc out and backs away from the jukebox in panic.",
      stage: (t) => {
        const yank = ease(ramp(t, Math.max(0, yankW - 0.15), yankW + 0.35));
        const back = ease(ramp(t, yankW + 0.2, yankW + 0.9));
        return (
          <>
            <group key="juke" position={recordMark}>
              <Juke at={[0, 0, 0]} t={t} play={false} />
            </group>
            <Disc at={mix([0.52, 0.49, -3.05], [-0.15, 0.85, -2.6], yank)} tilt={Math.PI / 2} />
            <Kid key="kid" position={mix([-0.15, 0.02, -3.0], [-0.25, 0.02, -2.45], back)} rotationY={0.2} time={t} animation="scared" face="fear" look={recordMark} />
          </>
        );
      },
    },
    {
      cue: "4.gap",
      subjects: [subWarden("dad", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [0.1, 1.55, 1.55],
        onTo: [0.1, 1.55, 0.5],
        dist: 5.8,
        to: 5.0,
        yaw: 145,
        pitch: 14,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Side-front angle showing Dad charging blindly toward the open drop of the broken bridge.",
      stage: (t) => {
        const w = moveBetween([0.15, 0.02, 1.6], [0.1, 0.02, 0.45], t, 0, 1.7);
        return (
          <group key="dad" position={w.position}>
            <Warden at={[0, 0, 0]} yaw={Math.PI} stride={w.animDistance * 3.0} crouch={0.4} alert={1} bib="#b38a52" />
          </group>
        );
      },
    },
    {
      cue: "4.wave",
      subjects: [subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [boyEdge[0], 1.2, boyEdge[2]],
        dist: 3.1,
        to: 2.45,
        yaw: 22,
        pitch: 6,
        fov: 42,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid waves both arms wildly, then drops them in horror realizing Dad cannot see.",
      stage: (t) => (
        <Kid key="kid" position={boyEdge} rotationY={0.1} time={t} animation={t < 1.0 ? "wave" : "scared"} face="fear" look={[0.1, 1.5, 0.4]} />
      ),
    },
    {
      cue: "4.ledge",
      subjects: [subProp("ledge", [0, 0, 0], [0.85, 0.4, 0.78])],
      grade: "lantern-story",
      ...cam.push({
        on: ledgeMark,
        dist: 3.5,
        to: 2.8,
        yaw: -125,
        pitch: 18,
        fov: 44,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Camera pushes onto the narrow stone ledge from the chasm side, unobstructed beneath Dad's side of the bridge.",
      stage: (t) => <group key="ledge" position={[ledgeMark[0], ledgeMark[1] + Math.sin(t * 2) * 0.004, ledgeMark[2]]} />,
    },
    {
      cue: "4.jump",
      subjects: [subActor("kid", false)],
      grade: "lantern-story",
      ...cam.push({
        on: [boyEdge[0], 1.1, boyEdge[2]],
        onTo: [ledgeMark[0] + 0.15, 0.85, ledgeMark[2] - 0.3],
        dist: 5.8,
        to: 5.1,
        yaw: -45,
        pitch: 14,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid drops the jukebox onto the bridge and leaps across the chasm toward the lower stone ledge.",
      stage: (t) => {
        const leapP = ease(ramp(t, 0.05, Math.max(0.95, jumpW + 0.45)));
        const pos = mix(boyEdge, [ledgeMark[0] + 0.15, 0.15, ledgeMark[2] - 0.3], leapP);
        pos[1] += Math.sin(leapP * Math.PI) * 0.75;
        return (
          <>
            <Juke at={[-0.2, 0.02, -2.0]} t={t} play={false} />
            <Kid key="kid" position={pos} rotationY={-0.35} time={t} animation={leapP > 0.05 && leapP < 0.92 ? "jump" : "idle"} face="brave" look={ledgeMark} />
          </>
        );
      },
    },
  ],
});
