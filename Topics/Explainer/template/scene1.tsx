import type { ShotSubject } from "../../engine";
import {
  Balance,
  Felint,
  CommandBoard,
  EliteLead,
  EmeraldFountain,
  FloatingItemPyramid,
  Official,
  PLACE,
  Pickaxe,
  ShopStall,
  cam,
  ease,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

/**
 * EXPLAINER STARTER SCENE (Remaster v3.5) — Physical 3D visual metaphors + seamless Frame-0 loop:
 *   - Shot 1 (`1.hook`) & Shot 4 (`4.loop`) share exact CLIMAX_CAM & ShopStall -> infinite loop!
 *   - Shot 2 (`2.problem`) stages CitizenLead ("Felint") with FloatingItemPyramid + tipping Balance scale.
 *   - Shot 3 (`3.leader`) stages EliteLead ("Sterling") + CommandBoard typewriter + EmeraldFountain explosion!
 */

const CLIMAX_CAM = { ...cam.push({
  on: on(PLACE.hall, 0, 1.35, -2.15),
  dist: 6.1,
  to: 5.5,
  yaw: 8,
  pitch: 7,
  fov: 45,
}), handheld: 0 };

const person: ShotSubject = { key: 'felint', center: [0, .89, 0], size: [.76, 1.78, .60], body: [.30, 1.66] };
const market = [person, { key: 'stall', center: [0, 1.25, 0], size: [1.4, 2.5, .85] }] satisfies ShotSubject[];
const climaxMarket = (t: number) => (
  <>
    <ShopStall key="stall" price={t > 0.7 ? 20 : 10} position={on(PLACE.hall, 0.28, 0, -2.55)} t={t} />
    <Felint key="felint"
      position={on(PLACE.hall, -0.52, 0, -1.75)}
      rotationY={0.45}
      animation={t > 0.7 ? "scared" : "point"}
      face={t > 0.7 ? "wow" : "smile"}
      lookAt={on(PLACE.hall, 0.35, 1.8, -2.45)}
      time={t}
    />
    <EmeraldFountain position={on(PLACE.hall, 0.35, 1.6, -2.45)} t={Math.max(0, t - 0.15)} count={18} />
  </>
);

const problemLook = wordAt("2.problem", "empty");
const crownWord = wordAt("3.leader", "crowns");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Cold Climax & Visual Metaphor Hook",
  shots: [
    {
      cue: "1.hook",
      subjects: market,
      ...CLIMAX_CAM,
      zone: "hall",
      note: "Frame-0 cold climax hook: ShopStall price flips 10->20 while Felint reacts and emeralds burst upward.",
      stage: (t) => climaxMarket(t),
    },
    {
      cue: "2.problem",
      subjects: [person, { key: "scale", center: [0, .75, 0], size: [1.45, 1.5, .50] }],
      ...cam.twoShot({
        a: on(PLACE.square, -0.50, 0, 0.55),
        b: on(PLACE.square, 0.42, 0, 0.05),
        facing: 0,
        dist: 6.4,
        to: 5.85,
        side: -6,
        pitch: 9,
        fov: 46,
      }),
      zone: "square",
      note: "Front 9:16 two-shot: Felint builds a FloatingItemPyramid while the Balance scale tips against him.",
      stage: (t) => {
        const walk = ease(ramp(t, 0, 0.65));
        const tip = ease(ramp(t, Math.max(0.2, problemLook - 0.1), problemLook + 0.5));
        return (
          <>
            <FloatingItemPyramid count={Math.max(1, Math.round(ramp(t, 0, 0.8) * 10))} position={on(PLACE.square, -0.50, 2.25, 0.6)} t={t} />
            <Balance key="scale"
              position={on(PLACE.square, 0.42, 0, 0.05)}
              tilt={-0.38 * tip}
              right={<Pickaxe scale={0.65} />}
            />
            <Felint key="felint"
              position={on(PLACE.square, -0.62 + walk * 0.30, 0, 0.35 + walk * 0.25)}
              rotationY={walk < 0.95 ? Math.atan2(.30, .25) : .45}
              animation={walk < 0.95 ? "walk" : "shrug"}
              animDistance={walk * Math.hypot(.30, .25)}
              face={tip > 0.4 ? "wow" : "frown"}
              lookAt={on(PLACE.square, .42, 1.2, .05)}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "3.leader",
      subjects: [{ ...person, key: "sterling" }, { ...person, key: "official" }],
      ...cam.twoShot({
        a: on(PLACE.hall, -0.9, 0, 1.2),
        b: on(PLACE.hall, 0.9, 0, 1.2),
        facing: 0,
        dist: 7.05,
        to: 6.55,
        side: 10,
        pitch: 8,
        fov: 46,
      }),
      zone: "hall",
      note: "Front 9:16 two-shot: Sterling and Official type on CommandBoard and trigger an EmeraldFountain explosion.",
      stage: (t) => {
        const burst = Math.max(0, t - Math.max(0.35, crownWord));
        return (
          <>
            <CommandBoard
              lines={["> type a command", "/give @mods emerald 1000"]}
              progress={ramp(t, 0.05, Math.max(0.4, crownWord))}
              position={on(PLACE.hall, 0, 0, -0.2)}
            />
            <EmeraldFountain position={on(PLACE.hall, 0, 1.5, 0.6)} t={burst} count={28} />
            <EliteLead key="sterling"
              variant="pres"
              nameTag="Sterling"
              crown={t >= crownWord}
              position={on(PLACE.hall, -0.9, 0, 1.2)}
              rotationY={0.2}
              animation={burst > 0 ? "cheer" : "point"}
              face="smile"
              time={t}
            />
            <Official key="official"
              role="mod"
              position={on(PLACE.hall, 0.9, 0, 1.2)}
              rotationY={-0.25}
              animation={burst > 0 ? "cheer" : "press"}
              face="grin"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "4.loop",
      subjects: market,
      ...CLIMAX_CAM,
      from: CLIMAX_CAM.to ?? CLIMAX_CAM.from,
      to: CLIMAX_CAM.from,
      zone: "hall",
      note: "Seamless loop payoff returning to the exact Frame-0 ShopStall composition mid-clause.",
      stage: (_t, { dur, p }) => climaxMarket(Math.max(0, dur * (1 - p) - .10)),
    },
  ],
});
