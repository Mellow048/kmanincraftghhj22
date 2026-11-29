import {
  Chest,
  CitizenLead,
  EliteLead,
  ExplainerCrowd,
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

const laughWord = wordAt("3.laugh", "spent");
const zeroWord = wordAt("3.zero", "empty");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Sterling, the Richest Spender",
  shots: [
    {
      cue: "3.sterling",
      ...cam.truck({
        on: on(PLACE.market, -1.2, 1.25, 0.3),
        by: [2.1, 0, 0],
        dist: 5.6,
        yaw: 16,
        pitch: 10,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      zone: "market",
      note: "Wide tracking entrance: Sterling strides in gold, crowd parting for him.",
      stage: (t) => {
        const stride = ease(ramp(t, 0.05, 1.4));
        return (
          <>
            <EliteLead
              variant="pres"
              position={on(PLACE.market, -1.7 + stride * 1.5, 0, 0.5 - stride * 0.35)}
              rotationY={0.9}
              animation={stride < 0.85 ? "walk" : "cheer"}
              animDistance={stride * 1.7}
              face="smug"
              time={t * 1.25}
            />
            <ExplainerCrowd
              positions={[on(PLACE.market, 2.3, 0, -0.9), on(PLACE.market, 2.7, 0, 1.1), on(PLACE.market, -2.6, 0, 1.6)]}
              rotationY={-0.5}
              animation="cheer"
              seed={3}
            />
            <FloatingNumber text="STERLING" color="#ffd84d" position={on(PLACE.market, 0.2, 2.6, 0.2)} height={0.22 * pop(t, 0.15)} />
          </>
        );
      },
    },
    {
      cue: "3.laugh",
      ...cam.push({
        on: on(PLACE.market, 0, 1.3, -0.1),
        dist: 6.3,
        to: 5.3,
        yaw: -10,
        pitch: 8,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: laughWord, amp: 0.02, dur: 0.2 }],
      zone: "market",
      note: "Two-shot: Sterling mid-laugh, Felint still gripping his single emerald.",
      stage: (t) => (
        <>
          <CitizenLead position={on(PLACE.market, -0.95, 0, 0.45)} rotationY={0.65} animation="shrug" face="worried" time={t} />
          <EliteLead variant="pres" position={on(PLACE.market, 0.95, 0, 0.1)} rotationY={-0.6} animation="cheer" face="smug" time={t * 1.4} />
          <FloatingNumber text="HA!" color="#ffd84d" position={on(PLACE.market, 0.95, 2.1, 0.1)} height={0.24 * pop(t, 0.25)} />
        </>
      ),
    },
    {
      cue: "3.burn",
      ...cam.orbit({
        on: on(PLACE.market, 0, 1.2, -0.2),
        dist: 5.6,
        distTo: 4.7,
        yaw: 14,
        yawTo: -14,
        pitch: 9,
        fov: 45,
        screenOffset: [0, 0.07],
      }),
      zone: "market",
      note: "Sterling tears a bill across the plinth, emerald dust falling.",
      stage: (t) => {
        const rip = ease(ramp(t, 0.15, 1.0));
        return (
          <>
            <EliteLead variant="pres" position={on(PLACE.market, 0.55, 0, -0.1)} rotationY={-0.5} animation="press" face="smug" time={t * 1.2} />
            <FloatingNumber text="SPENT" color="#ff4f42" position={on(PLACE.market, 0.55, 2.3 + rip * 0.2, -0.1)} height={0.22 * pop(t, 0.22)} />
            <CitizenLead position={on(PLACE.market, -1.0, 0, 0.7)} rotationY={0.7} animation="reach" face="ouch" time={t} />
          </>
        );
      },
    },
    {
      cue: "3.zero",
      ...cam.push({
        on: on(PLACE.market, 0, 0.95, -0.5),
        dist: 5.6,
        to: 4.6,
        yaw: 12,
        pitch: 11,
        fov: 44,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: zeroWord, amp: 0.024, dur: 0.26 }],
      zone: "market",
      note: "Sterling's own chest: lid open, completely empty except for dust.",
      stage: (t) => (
        <>
          <Chest position={on(PLACE.market, 0, 0.95, -0.55)} open={1} gold={0} kind="gold" scale={1.2} />
          <FloatingNumber text="ZERO" color="#ff4f42" position={on(PLACE.market, 0, 2.15, -0.55)} height={0.3 * pop(t, 0.15)} />
          <EliteLead variant="pres" position={on(PLACE.market, 1.1, 0, 0.35)} rotationY={-0.75} animation="shrug" face="ouch" time={t} />
          <CitizenLead position={on(PLACE.market, -1.15, 0, 0.35)} rotationY={0.75} animation="shrug" face="grin" time={t} />
        </>
      ),
    },
  ],
});
