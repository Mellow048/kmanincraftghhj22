import { Block, cam, storyScene } from "../../engine";
import {
  Disc,
  Juke,
  Kid,
  Warden,
  add,
  ease,
  kick,
  moveBetween,
  ramp,
  roomBox,
  subActor,
  subFace,
  subProp,
  subWarden,
  timing,
  wordAt,
} from "./kit";

const tap1 = wordAt("6.tap", "two");
const tap2 = wordAt("6.tap", "quick");
const tap3 = wordAt("6.tap", "slow");
const replyAt = wordAt("6.reply", "tapped");
const mumPlay = wordAt("6.mum", "put");

export const scene6 = storyScene(timing, {
  id: "scene6",
  title: "The Listening Room",
  shots: [
    {
      cue: "6.tap",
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
      note: "Callback to the opening: Dad taps the kid's wrist—two quick taps, one slow one.",
      stage: (t) => {
        const tap = kick(t, tap1, 0.16) + kick(t, tap2, 0.16) + kick(t, tap3, 0.34);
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
    {
      cue: "6.reply",
      subjects: [subFace("kid"), subWarden("dad", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [-0.05, 1.35, -1.1],
        dist: 5.2,
        to: 4.5,
        yaw: -14,
        pitch: 6,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "market",
      note: "Payoff of the relationship: the kid reaches up and taps Dad's huge wrist back; Dad's chest glows softly.",
      stage: (t) => {
        const rep = ease(ramp(t, Math.max(0.1, replyAt - 0.15), replyAt + 0.5));
        return (
          <>
            <Kid key="kid" position={[-0.4, 0.04, -0.75]} rotationY={1.2} time={t} animation={rep > 0.1 ? "reach" : "idle"} face="smile" look={[0.35, 1.3, -1.35]} />
            <group key="dad" position={[0.35, 0.04, -1.4]}>
              <Warden at={[0, 0, 0]} yaw={-0.6} yawHead={-0.25} crouch={0.55} alert={0.45 * rep} bib="#b38a52" reach={[-0.45, 0.95, 0.65]} />
            </group>
          </>
        );
      },
    },
    {
      cue: "6.carry",
      subjects: [subActor("kid", false), subWarden("dad", true)],
      grade: "lantern-story",
      ...cam.push({
        on: [0.0, 1.3, 1.9],
        onTo: [0.0, 1.3, -1.0],
        dist: 5.8,
        to: 5.1,
        yaw: 174,
        pitch: 8,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "market",
      note: "Father and son walk side-by-side down the wool road carrying the jukebox and bundled wool.",
      stage: (t) => {
        const wk = moveBetween([-0.35, 0.04, 1.9], [-0.35, 0.04, -1.2], t, 0, 2.0);
        const wd = moveBetween([0.35, 0.04, 1.9], [0.35, 0.04, -1.2], t, 0, 2.0);
        return (
          <>
            <Kid key="kid" position={wk.position} rotationY={wk.rotationY} time={t} animation={wk.moving ? "walk" : "idle"} animDistance={wk.animDistance} face="grin" carry={<Block position={[0, 0.1, 0.2]} size={[0.35, 0.28, 0.32]} color="#c8aa83" />} />
            <group key="dad" position={wd.position}>
              <Warden at={[0, 0, 0]} yaw={Math.PI} stride={wd.animDistance * 2.5} crouch={0.1} bib="#b38a52" reach={[0.45, 1.15, 0.65]} />
            </group>
          </>
        );
      },
    },
    {
      cue: "6.room",
      subjects: [subProp("juke", [0, 0.25, 0], [0.53, 0.46, 0.53]), subFace("kid")],
      grade: "warm-sunset",
      ...cam.push({
        on: [-0.15, 1.0, -0.6],
        dist: 4.8,
        to: 4.1,
        yaw: -14,
        pitch: 10,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "room",
      note: "Warm lantern-lit room lined head-to-toe in colorful wool blocks; Dad sets the jukebox on the table.",
      stage: (t) => (
        <>
          <group key="juke" position={roomBox}>
            <Juke at={[0, 0, 0]} t={t} play={false} />
          </group>
          <Kid key="kid" position={[-0.55, 0.04, -0.45]} rotationY={1.2} time={t} animation="cheer" face="grin" look={roomBox} />
          <Warden at={[0.9, 0.04, -1.35]} yaw={-0.45} crouch={0.15} bib="#b38a52" />
        </>
      ),
    },
    {
      cue: "6.mum",
      subjects: [subWarden("mum", true), subProp("juke", [0, 0.25, 0], [0.53, 0.55, 0.53])],
      grade: "warm-sunset",
      ...cam.push({
        on: [-0.1, 1.25, -0.95],
        dist: 5.5,
        to: 4.8,
        yaw: 10,
        pitch: 8,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "room",
      note: "Mum steps up to the table, drops the disc back into the jukebox, and all three sway happily to the music.",
      stage: (t) => {
        const playOn = t >= mumPlay;
        return (
          <>
            <group key="juke" position={roomBox}>
              <Juke at={[0, 0, 0]} t={t} play={playOn} />
            </group>
            {!playOn && <Disc at={add(roomBox, [0, 0.62, 0])} tilt={Math.PI / 2} />}
            <group key="mum" position={[-0.45, 0.04, -1.25]} rotation-y={0.65 + (playOn ? 0.05 : 0)}>
              <Warden at={[0, 0, 0]} crouch={0.25} bib="#b36553" coat="#514544" scale={0.9} reach={playOn ? undefined : [0.55, 1.0, 0.65]} alert={playOn ? 0.3 : 0} />
            </group>
            <Kid key="kid" position={[-1.35, 0.04, -0.25]} rotationY={1.1} time={t} animation={playOn ? "idle" : "lookAround"} face="smile" look={roomBox} />
          </>
        );
      },
    },
    {
      cue: "6.sub",
      subjects: [subFace("kid"), subWarden("dad", true)],
      grade: "warm-sunset",
      ...cam.push({
        on: [-0.1, 1.3, -0.8],
        dist: 5.4,
        to: 4.7,
        yaw: -12,
        pitch: 6,
        fov: 46,
        ease: "inOutSine",
      }),
      zone: "room",
      note: "Warm final beat: Dad and kid listen together beside the glowing jukebox.",
      stage: (t) => (
        <>
          <Juke at={roomBox} t={t} play />
          <Kid key="kid" position={[-0.45, 0.04, -0.35]} rotationY={0.4} time={t} animation="wave" face="grin" look={[0, 1.2, 2.5]} />
          <group key="dad" position={[0.35, 0.04, -1.25]}>
            <Warden at={[0, 0, 0]} yaw={-0.35} crouch={0.35} alert={0.35} bib="#b38a52" />
          </group>
        </>
      ),
    },
  ],
});
