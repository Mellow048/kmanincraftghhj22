import {
  Chest,
  CitizenLead,
  CoinPile,
  EliteLead,
  FloatingItemPyramid,
  FloatingNumber,
  OrbitingItemRing,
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

const bankWord = wordAt("6.bank", "banks");
const snowWord = wordAt("6.again", "snowballs");
const lateWord = wordAt("6.late", "late");

export const scene5 = storyScene(timing, {
  id: "scene5",
  title: "The Bank Rule",
  shots: [
    {
      cue: "6.bank",
      ...cam.push({
        on: on(PLACE.bank, 0, 1.45, -0.7),
        dist: 5.4,
        to: 4.4,
        yaw: -12,
        pitch: 10,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: bankWord, amp: 0.02, dur: 0.22 }],
      zone: "bank",
      note: "Wide bank hall: CouncilTable counter, Sterling (pres) as the teller, BANK board above.",
      stage: (t) => (
        <>
          <EliteLead variant="pres" position={on(PLACE.bank, 0.15, 0, -1.25)} rotationY={0} animation="press" face="smug" time={t * 1.1} />
          <CitizenLead position={on(PLACE.bank, -0.85, 0, 0.85)} rotationY={0.4} animation="reach" face="worried" time={t} />
          <FloatingNumber text="BANK" color="#ffd84d" position={on(PLACE.bank, 0, 2.9, -1.3)} height={0.26 * pop(t, 0.15)} />
        </>
      ),
    },
    {
      cue: "6.safe",
      ...cam.orbit({
        on: on(PLACE.bank, -0.4, 1.2, -0.5),
        dist: 5.5,
        distTo: 4.5,
        yaw: 14,
        yawTo: -12,
        pitch: 8,
        fov: 45,
        screenOffset: [0, 0.07],
      }),
      zone: "bank",
      note: "The deal made physical: CoinPile on the counter, teller slides a promissory note across.",
      stage: (t) => {
        const slide = ease(ramp(t, 0.15, 1.5));
        return (
          <>
            <CoinPile position={on(PLACE.bank, -0.4 + slide * 0.35, 0.82, -1.15 + slide * 0.25)} count={5} kind="emerald" spread={0.4} />
            <CitizenLead position={on(PLACE.bank, -1.0, 0, 0.5)} rotationY={0.55} animation="reach" face="calm" time={t} />
            <EliteLead variant="pres" position={on(PLACE.bank, 0.9, 0, -0.75)} rotationY={-0.45} animation="press" face="smug" time={t * 1.15} />
          </>
        );
      },
    },
    {
      cue: "6.again",
      ...cam.push({
        on: on(PLACE.bank, 0, 1.35, -0.4),
        dist: 4.4,
        to: 3.5,
        yaw: 10,
        pitch: 11,
        fov: 45,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: snowWord, amp: 0.02, dur: 0.22 }],
      zone: "bank",
      note: "Pay earns pay: OrbitingItemRing of emeralds orbiting Felint's chest, snowball growing.",
      stage: (t) => (
        <>
          <Chest position={on(PLACE.bank, 0.55, 0, -0.55)} open={ease(ramp(t, 0.1, 1.1))} gold={ease(ramp(t, 0.3, 1.8))} kind="gold" scale={1.15} />
          <OrbitingItemRing count={9} radius={0.68} position={on(PLACE.bank, 0.55, 1.6, -0.35)} t={t} />
          <FloatingItemPyramid count={6} position={on(PLACE.bank, 0.55, 1.75, -0.5)} t={t} scale={0.85} />
          <CitizenLead position={on(PLACE.bank, -0.95, 0, 0.35)} rotationY={0.6} animation="cheer" face="grin" time={t} />
        </>
      ),
    },
    {
      cue: "6.late",
      ...cam.truck({
        on: on(PLACE.bank, -0.9, 1.25, 0.3),
        by: [1.6, 0, 0],
        dist: 5.7,
        yaw: 14,
        pitch: 8,
        fov: 46,
        screenOffset: [0, 0.07],
      }),
      impacts: [{ at: lateWord, amp: 0.018, dur: 0.2 }],
      zone: "bank",
      note: "The regret shot: two stools, one snowball already rolling, one tiny pebble left.",
      stage: (t) => {
        const late = ease(ramp(t, 0.15, 1.9));
        return (
          <>
            <OrbitingItemRing count={10} radius={0.66} position={on(PLACE.bank, -0.72, 1.35, 0.3)} t={t * (1 + late * 1.5)} scale={1 + late * 0.22} />
            <OrbitingItemRing count={3} radius={0.36} position={on(PLACE.bank, 0.95, 1.15, 0.15)} t={t * 0.6} scale={0.6 - late * 0.28} />
            <EliteLead variant="pres" position={on(PLACE.bank, 0.95, 0, 0.3)} rotationY={-0.5} animation="shrug" face="ouch" time={t} />
            <CitizenLead position={on(PLACE.bank, -0.85, 0, 0.6)} rotationY={0.6} animation="cheer" animDistance={0.35} face="smile" time={t * 0.8} />
          </>
        );
      },
    },
    {
      cue: "6.age",
      ...cam.push({
        on: on(PLACE.bank, -0.35, 1.35, -0.2),
        dist: 5.6,
        to: 4.6,
        yaw: -46,
        pitch: 10,
        fov: 45,
        screenOffset: [0, 0.06],
      }),
      zone: "bank",
      note: "Felint at his age: full chest, hands relaxed — time did the heavy lifting.",
      stage: (t) => (
        <>
          <Chest position={on(PLACE.bank, 0.75, 0, -0.5)} open={1} gold={1} kind="gold" scale={1.3} />
          <CitizenLead position={on(PLACE.bank, -0.95, 0, 0.35)} rotationY={0.65} animation="cheer" face="smile" time={t} />
          <FloatingNumber text="TIME" color="#ffd84d" position={on(PLACE.bank, 0, 2.35, -0.4)} height={0.24 * pop(t, 0.2)} />
        </>
      ),
    },
  ],
});
