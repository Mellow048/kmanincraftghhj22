import {
  Arrow,
  Balance,
  Bar,
  CitizenLead,
  EliteLead,
  BarChart,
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

const chartWord = wordAt("5.chart", "chart");
const flatWord = wordAt("5.flat", "stays");
const reasonWord = wordAt("5.reason", "earnings");

export const scene4 = storyScene(timing, {
  id: "scene4",
  title: "Day Ten: The Chart Wall",
  shots: [
    {
      cue: "5.chart",
      ...cam.push({
        on: on(PLACE.plaza, 0.4, 1.6, -0.4),
        dist: 7.8,
        to: 6.3,
        yaw: -14,
        pitch: 7,
        fov: 46,
        screenOffset: [0, 0.05],
      }),
      impacts: [{ at: chartWord, amp: 0.024, dur: 0.24 }],
      zone: "plaza",
      note: "BarChart slams up: bars for days one to ten, the last bar piercing the gate.",
      stage: (t) => {
        const grow = ease(ramp(t, 0.15, 2.1));
        return (
          <>
            <BarChart
              position={on(PLACE.plaza, 0, 0.15, -4.2)}
              values={[1, 2, 4, 8, 16, 1024]}
              grow={[grow, grow, grow, grow, grow, Math.max(0.06, grow)]}
              labels={["D1", "D2", "D3", "D4", "D5", "D10"]}
              colors={["#58a6ff", "#58a6ff", "#58d66a", "#58d66a", "#ffd24a", "#2ee06e"]}
              width={0.52}
              gap={0.3}
            />
            <Arrow dir="up" position={on(PLACE.plaza, 2.15, 2.2, -2.5)} length={1.6} grow={grow} color="#2ee06e" />
            <CitizenLead position={on(PLACE.plaza, -2.0, 0, 0.2)} rotationY={0.5} animation="jump" face="wow" animDistance={0.5} time={t} />
          </>
        );
      },
    },
    {
      cue: "5.flat",
      ...cam.orbit({
        on: on(PLACE.plaza, 0.1, 1.15, -1.1),
        dist: 6.1,
        distTo: 5.1,
        yaw: -10,
        yawTo: 10,
        pitch: 8,
        fov: 45,
        screenOffset: [0, 0.08],
      }),
      impacts: [{ at: flatWord, amp: 0.018, dur: 0.2 }],
      zone: "plaza",
      note: "Sterling's line drawn as one ruler-flat bar against Felint's skyline spike.",
      stage: (t) => (
        <>
          <Bar position={on(PLACE.plaza, 1.0, 0.15, -1.6)} width={0.85} height={Math.max(0.12, ramp(t, 0.1, 1.0) * 0.55)} color="#ff7a4a" />
          <FloatingNumber text="FLAT" color="#ff4f42" position={on(PLACE.plaza, 1.0, 1.15, -1.6)} height={0.2 * pop(t, 0.2)} />
          <EliteLead variant="pres" position={on(PLACE.plaza, 1.9, 0, 0.15)} rotationY={-0.7} animation="shrug" face="ouch" time={t} />
          <CitizenLead position={on(PLACE.plaza, -1.3, 0, 0.25)} rotationY={0.65} animation="cheer" face="grin" time={t} />
        </>
      ),
    },
    {
      cue: "5.reason",
      ...cam.push({
        on: on(PLACE.plaza, 0, 1.15, -1.0),
        dist: 6.6,
        to: 5.5,
        yaw: 10,
        pitch: 9,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: reasonWord, amp: 0.02, dur: 0.22 }],
      zone: "plaza",
      note: "The machine of it: Balance tipping toward Felint's chest, emeralds raining on it.",
      stage: (t) => {
        const tip = ease(ramp(t, 0.15, 1.8)) * -0.85;
        return (
          <>
            <Balance position={on(PLACE.plaza, 0, 0, -1.5)} tilt={tip} scale={1.15} />
            <CitizenLead position={on(PLACE.plaza, -1.15, 0, 0.15)} rotationY={0.55} animation="reach" face="smile" time={t} />
            <EliteLead variant="pres" position={on(PLACE.plaza, 1.35, 0, 0.15)} rotationY={-0.55} animation="press" face="smug" time={t * 1.2} />
          </>
        );
      },
    },
    {
      cue: "5.small",
      ...cam.orbit({
        on: on(PLACE.plaza, -0.5, 1.3, -0.8),
        dist: 5.1,
        distTo: 4.2,
        yaw: 12,
        yawTo: -12,
        pitch: 9,
        fov: 45,
        screenOffset: [0, 0.07],
      }),
      zone: "plaza",
      note: "Visual arithmetic of doubling: 1 -> 2 -> 4 morphing numerals over the wall.",
      stage: (t) => {
        const seq = ["1", "2", "4", "8"][Math.min(3, Math.floor(ease(ramp(t, 0.15, 1.9)) * 4))];
        return (
          <>
            <FloatingNumber text={seq} color="#ffd84d" position={on(PLACE.plaza, -0.2, 2.0, -1.4)} height={0.5} />
            <Arrow dir="right" position={on(PLACE.plaza, 1.0, 2.0, -1.4)} length={1.1} grow={ramp(t, 0.2, 1.3)} color="#ffd84d" />
            <CitizenLead position={on(PLACE.plaza, -1.7, 0, 0.75)} rotationY={0.72} animation="reach" face="calm" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.rule",
      ...cam.truck({
        on: on(PLACE.plaza, 0.45, 1.4, -0.6),
        by: [-1.7, 0, 0],
        dist: 6.6,
        yaw: -14,
        pitch: 12,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      zone: "plaza",
      note: "Pull-back reveal: the whole gate wall is one giant x2 equation.",
      stage: (t) => {
        const flash = pop(t, 0.15);
        return (
          <>
            <FloatingNumber text="x2" color="#ffd84d" position={on(PLACE.plaza, 0, 2.45, -1.3)} height={0.55 * flash} />
            <CitizenLead position={on(PLACE.plaza, -0.95, 0, 0.15)} rotationY={Math.PI / 2} animation="cheer" face="grin" time={t} />
            <EliteLead variant="pres" position={on(PLACE.plaza, 1.1, 0, 0.25)} rotationY={-0.6} animation="reach" face="worried" time={t} />
          </>
        );
      },
    },
  ],
});
