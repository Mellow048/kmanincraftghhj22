import { cam, storyScene } from "../../engine";
import {
  Chest,
  Disc,
  Juke,
  Kid,
  Parcel,
  chestMark,
  ease,
  mix,
  moveBetween,
  ramp,
  recordMark,
  subActor,
  subFace,
  subProp,
  timing,
  wordAt,
} from "./kit";

const dropW = wordAt("2.cross", "dropped");
const openW = wordAt("2.disc", "black");
const slideW = wordAt("2.slide", "slid");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Across The Bridge",
  shots: [
    {
      cue: "2.route",
      subjects: [subActor("kid", false)],
      grade: "lantern-story",
      ...cam.push({
        on: [-0.2, 1.0, 2.5],
        onTo: [-0.15, 1.0, -1.0],
        dist: 4.8,
        to: 4.2,
        yaw: 158,
        pitch: 10,
        fov: 46,
        ease: "linear",
      }),
      zone: "market",
      note: "Tracking shot along the wool carpet road as the kid carries his parcel carefully down the center.",
      stage: (t) => {
        const w = moveBetween([-0.2, 0.04, 2.5], [-0.15, 0.04, -1.0], t, 0, 3.0);
        return (
          <Kid key="kid" position={w.position} rotationY={w.rotationY} time={t} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} carry={<Parcel />} face="calm" look={[-0.15, 1.0, -4.0]} />
        );
      },
    },
    {
      cue: "2.edge",
      subjects: [subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [0.2, 1.0, 2.0],
        onTo: [0.2, 1.0, 0.9],
        dist: 3.7,
        to: 3.1,
        yaw: 165,
        pitch: 12,
        fov: 44,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid halts right at the edge of the wool carpet where the broken bridge drops away.",
      stage: (t) => {
        const w = moveBetween([0.2, 0.02, 2.0], [0.2, 0.02, 0.9], t, 0, 0.9);
        return (
          <Kid key="kid" position={w.position} rotationY={Math.PI} time={t} animation={w.moving ? "walk" : "lookAround"} animDistance={w.animDistance} face="uneasy" look={chestMark} />
        );
      },
    },
    {
      cue: "2.glint",
      subjects: [subProp("chest", [0, 0.25, 0], [0.75, 0.5, 0.6])],
      grade: "lantern-story",
      ...cam.push({
        on: [chestMark[0], 0.25, chestMark[2]],
        dist: 3.1,
        to: 2.4,
        yaw: 14,
        pitch: 16,
        fov: 42,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Push across the chasm onto the chest where a bright green disc corner glints under the lid.",
      stage: (t) => (
        <group key="chest" position={[chestMark[0], 0.01 * Math.sin(t * 4), chestMark[2]]}>
          <Chest at={[0, 0, 0]} open={0.08 + 0.06 * Math.sin(t * 3)} />
        </group>
      ),
    },
    {
      cue: "2.cross",
      subjects: [subActor("kid", false)],
      grade: "lantern-story",
      ...cam.push({
        on: [1.52, 0.85, 0.7],
        onTo: [1.52, 0.85, -1.9],
        dist: 4.8,
        to: 4.2,
        yaw: -150,
        pitch: 18,
        fov: 45,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Kid drops his parcel onto the safe wool and hops from scrap to scrap across the gap.",
      stage: (t) => {
        const dropP = ease(ramp(t, 0, Math.max(0.4, dropW)));
        const hopP = ease(ramp(t, 0.35, 2.2));
        const z = mix([0, 0, 0.8], [0, 0, -2.1], hopP)[2];
        const y = 0.02 + Math.abs(Math.sin(hopP * Math.PI * 4)) * 0.22;
        return (
          <>
            <group position={[0.6, 0.15, 0.9 - 0.1 * dropP]}>
              <Parcel />
            </group>
            <Kid key="kid" position={[1.52, y, z]} rotationY={Math.PI} time={t} animation={hopP < 0.95 ? "jump" : "idle"} face="brave" look={chestMark} />
          </>
        );
      },
    },
    {
      cue: "2.disc",
      subjects: [subFace("kid"), subProp("chest", [0, 0.25, 0], [0.75, 0.55, 0.6])],
      grade: "lantern-story",
      ...cam.push({
        on: [-0.26, 0.62, -3.8],
        dist: 4.0,
        to: 3.4,
        yaw: 160,
        pitch: 16,
        fov: 45,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Chest swings open; the kid lifts the shiny black-and-green disc out of the box.",
      stage: (t) => {
        const openP = ease(ramp(t, 0.1, Math.max(0.6, openW)));
        const liftP = ease(ramp(t, openW, openW + 0.6));
        return (
          <>
            <group key="chest" position={chestMark}>
              <Chest at={[0, 0, 0]} open={1.1 * openP} />
            </group>
            <Disc at={mix([chestMark[0], 0.38, chestMark[2]], [-0.25, 0.95, -3.5], liftP)} tilt={0.3} spin={t * 2} />
            <Kid key="kid" position={[-0.35, 0.02, -3.35]} rotationY={Math.PI} time={t} animation="reach" face="wow" look={chestMark} />
          </>
        );
      },
    },
    {
      cue: "2.slide",
      subjects: [subProp("juke", [0, 0.25, 0], [0.53, 0.46, 0.53]), subFace("kid")],
      grade: "lantern-story",
      ...cam.push({
        on: [0.15, 0.85, -3.08],
        dist: 4.0,
        to: 3.4,
        yaw: 12,
        pitch: 16,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "bridge",
      note: "Close-up on the jukebox on wool as the disc slides neatly into the slot.",
      stage: (t) => {
        const slideP = ease(ramp(t, Math.max(0.2, slideW - 0.2), slideW + 0.5));
        return (
          <>
            <group key="juke" position={recordMark}>
              <Juke at={[0, 0, 0]} t={t} play={slideP > 0.85} />
            </group>
            {slideP < 0.95 && <Disc at={mix([0.52, 0.88, -3.05], [0.52, 0.49, -3.05], slideP)} tilt={Math.PI / 2} />}
            <Kid key="kid" position={[-0.15, 0.02, -3.1]} rotationY={1.45} time={t} animation="reach" face="smile" look={recordMark} />
          </>
        );
      },
    },
  ],
});
