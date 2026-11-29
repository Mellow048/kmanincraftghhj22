import {
  Chest,
  CitizenLead,
  Coin,
  CoinPile,
  EliteLead,
  FloatingNumber,
  PLACE,
  cam,
  ease,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";
import { CLIMAX_HOOK_OPT, renderClimaxLoop } from "./scene1";

const backWord = wordAt("7.back", "spent");
const dayWord = wordAt("7.day30", "twenty");
const firstWord = wordAt("7.first", "emerald");

export const scene6 = storyScene(timing, {
  id: "scene6",
  title: "Loop Home",
  shots: [
    {
      cue: "7.back",
      ...cam.orbit({
        on: on(PLACE.market, 0.25, 1.3, -0.3),
        dist: 6.3,
        distTo: 5.3,
        yaw: -16,
        yawTo: 16,
        pitch: 10,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: backWord, amp: 0.018, dur: 0.2 }],
      zone: "market",
      note: "Split-screen feeling: Sterling's empty chest on one side, Felint's glowing DAY 10 chest on the other.",
      stage: (t) => (
        <>
          <Chest position={on(PLACE.market, -1.05, 0.95, -0.55)} open={1} gold={0} kind="gold" />
          <Chest position={on(PLACE.market, 1.05, 0.95, -0.55)} open={1} gold={1} kind="gold" />
          <EliteLead variant="pres" position={on(PLACE.market, -1.15, 0, 0.45)} rotationY={0.55} animation="shrug" face="ouch" time={t} />
          <CitizenLead position={on(PLACE.market, 1.2, 0, 0.45)} rotationY={-0.55} animation="cheer" face="grin" time={t} />
        </>
      ),
    },
    {
      cue: "7.day30",
      ...cam.push({
        on: on(PLACE.market, 0, 1.3, -0.32),
        dist: 5.0,
        to: 4.2,
        yaw: 10,
        pitch: 6,
        fov: 45,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: dayWord, amp: 0.02, dur: 0.22 }],
      zone: "market",
      note: "Imagination shot: DAY 30 aftermath — emerald hoard filling the market stall, both leads staring.",
      stage: (t) => {
        const grow = ease(ramp(t, 0.2, 1.6));
        return (
          <>
            <CoinPile position={on(PLACE.market, 0, 0.75, -0.5)} count={Math.round(6 + grow * 18)} kind="emerald" spread={0.68} />
            <FloatingNumber text="DAY 30" color="#ffd84d" position={on(PLACE.market, 0, 1.62, -0.55)} height={0.26 * pop(t, 0.18)} />
            <EliteLead variant="pres" position={on(PLACE.market, 1.15, 0, 0.12)} rotationY={-0.65} animation="press" face="wow" time={t * 1.2} />
            <CitizenLead position={on(PLACE.market, -1.0, 0, 0.28)} rotationY={0.6} animation="reach" face="calm" time={t} />
          </>
        );
      },
    },
    {
      cue: "7.first",
      ...cam.truck({
        on: on(PLACE.market, -0.4, 1.2, 0.4),
        by: [0.9, 0, -0.6],
        dist: 5.0,
        yaw: 10,
        pitch: 9,
        fov: 46,
        screenOffset: [0, 0.07],
      }),
      impacts: [{ at: firstWord, amp: 0.016, dur: 0.18 }],
      zone: "market",
      note: "Camera eases back toward the start position — DAY 1 board resolving in frame.",
      stage: (t) => {
        return (
          <>
            <CitizenLead position={on(PLACE.market, -0.6, 0, 0.42)} rotationY={0.42} animation="reach" face="calm" time={t * 0.7} />
            <Coin position={on(PLACE.market, 0, 1.3 + Math.sin(t * 4) * 0.1, -0.55)} kind="emerald" spin={t * 5} size={0.32} />
          </>
        );
      },
    },
    {
      cue: "7.loop",
      ...cam.push(CLIMAX_HOOK_OPT),
      zone: "market",
      note: "Seamless loop payoff: exact Frame-0 staging returns — Shorts wraps cleanly into 1.hook.",
      stage: (t) => renderClimaxLoop(t),
    },
  ],
});
