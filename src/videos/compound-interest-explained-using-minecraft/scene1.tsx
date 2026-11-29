import {
  Chest,
  CitizenLead,
  Coin,
  CompareChestPair,
  EliteLead,
  FloatingItemPyramid,
  FloatingNumber,
  PLACE,
  cam,
  ease,
  jolt,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

/** Shared Frame-0 & Final-Loop depth-stacked 9:16 composition (`1.hook` == `7.loop`). */
export const CLIMAX_HOOK_OPT = {
  on: on(PLACE.market, 0, 1.32, -0.4),
  dist: 5.4,
  to: 4.4,
  yaw: 12,
  pitch: 10,
  fov: 46,
  screenOffset: [0, 0.05] as [number, number],
};

const hookWord = wordAt("1.hook", "Minecraft");
const secretWord = wordAt("1.secret", "emerald");
const plantWord = wordAt("2.plant", "plants");
const doubleWord = wordAt("2.double", "doubles");

export const renderClimaxLoop = (t: number) => {
  const surge = ease(ramp(t, 0.1, 0.92));
  const pyramid = surge < 0.5 ? 1 : 3;
  return (
    <>
      <CitizenLead
        position={on(PLACE.market, -0.72 + surge * 0.22, 0, 0.72 - surge * 0.3)}
        rotationY={0.5}
        animation={surge < 0.45 ? "reach" : "scared"}
        blendTo="run"
        blend={ease(ramp(t, 0.2, 0.65))}
        animDistance={surge * 0.5}
        face="wow"
        lookAt={on(PLACE.market, 0, 1.2, -0.55)}
        time={t}
      />
      <EliteLead
        variant="pres"
        position={on(PLACE.market, 0.78 - surge * 0.18, 0, -0.85 + surge * 0.12)}
        rotationY={-0.38}
        animation={surge > 0.4 ? "cheer" : "press"}
        face="smug"
        time={t * 1.3}
      />
      <FloatingItemPyramid
        count={pyramid}
        position={on(PLACE.market, -0.35 - surge * 0.15, 2.15, 0.35)}
        t={t}
        scale={0.85 + surge * 0.25}
      />
      <Coin position={on(PLACE.market, 0, 1.32 + jolt(t, Math.min(0.8, hookWord), 0.35), -0.5)} kind="emerald" spin={t * 5.5} size={0.34 + surge * 0.1} />
    </>
  );
};

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Climax Opener: One Emerald, Doubling",
  shots: [
    {
      cue: "1.hook",
      ...cam.push(CLIMAX_HOOK_OPT),
      impacts: [{ at: Math.min(0.65, hookWord), amp: 0.024, dur: 0.24 }],
      zone: "market",
      note: "Frame-0 climax: Felint lunges at the open gold chest, Sterling cheers, one emerald pops above.",
      stage: (t) => renderClimaxLoop(t),
    },
    {
      cue: "1.secret",
      ...cam.orbit({
        on: on(PLACE.market, -0.5, 1.1, -0.15),
        dist: 4.6,
        distTo: 3.8,
        yaw: -14,
        yawTo: 14,
        pitch: 8,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: secretWord, amp: 0.02, dur: 0.2 }],
      zone: "market",
      note: "DAY 1 board, single emerald spinning over the open chest, pyramid of one bobbing.",
      stage: (t) => (
        <>
          <FloatingItemPyramid count={1} position={on(PLACE.market, 0, 1.95, -0.5)} t={t} scale={0.9 * pop(t, 0.12)} />
          <Coin position={on(PLACE.market, 0, 1.6 + Math.sin(t * 4.4) * 0.12, -0.48)} kind="emerald" spin={t * 6} size={0.4} />
          <CitizenLead position={on(PLACE.market, -1.0, 0, 0.3)} rotationY={0.7} animation="reach" face="calm" time={t} />
        </>
      ),
    },
    {
      cue: "1.watch",
      ...cam.push({
        on: on(PLACE.market, -0.5, 1.2, 0.45),
        dist: 4.2,
        to: 3.6,
        yaw: -16,
        pitch: 5,
        fov: 44,
        screenOffset: [0, 0.07],
      }),
      zone: "market",
      note: "Close on Felint's face as he leans into the chest, single emerald glinting.",
      stage: (t) => {
        const lean = ease(ramp(t, 0.1, 1.1));
        return (
          <>
            <CitizenLead position={on(PLACE.market, -0.15 - lean * 0.35, 0, 0.15 + lean * 0.35)} rotationY={0.35} animation="press" face="grin" time={t} />
            <Coin position={on(PLACE.market, 0, 1.35 + Math.sin(t * 5.2) * 0.1, -0.55)} kind="emerald" spin={t * 6.5} size={0.44} />
            <FloatingNumber text="1" color="#3fd46a" position={on(PLACE.market, 0, 2.35, -0.55)} height={0.34 * pop(t, 0.15)} />
          </>
        );
      },
    },
    {
      cue: "2.spend",
      ...cam.push({
        on: on(PLACE.market, 0, 1.15, 0.1),
        dist: 6.9,
        to: 5.9,
        yaw: -10,
        pitch: 8,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      zone: "market",
      note: "The choice: SPEND chest vs SAVE chest on two plinths, Felint frozen between them.",
      stage: (t) => {
        const sway = Math.sin(t * 2.4) * 0.22;
        return (
          <>
            <CompareChestPair
              position={on(PLACE.market, 0, 0, 0.1)}
              leftLabel="SPEND"
              rightLabel="SAVE"
              leftCount={10}
              rightCount={1}
            />
            <CitizenLead position={on(PLACE.market, 0, 0, 1.05)} rotationY={sway} animation="shrug" face="worried" time={t} />
          </>
        );
      },
    },
    {
      cue: "2.plant",
      ...cam.truck({
        on: on(PLACE.field, -0.7, 1.15, 1.2),
        by: [1.5, 0, 0],
        dist: 5.2,
        yaw: 18,
        pitch: 10,
        fov: 46,
        screenOffset: [0, 0.06],
      }),
      impacts: [{ at: plantWord, amp: 0.02, dur: 0.22 }],
      zone: "field",
      note: "Tracking shot across the tilled rows as Felint kneels and plants the single emerald.",
      stage: (t) => {
        const kneel = ease(ramp(t, 0.15, 1.3));
        return (
          <>
            <CitizenLead position={on(PLACE.field, -0.6 + kneel * 0.55, 0, 0.4)} rotationY={-0.35} animation="press" face="calm" time={t} />
            <Coin position={on(PLACE.field, 0.35, 0.32 + kneel * 0.05, 0.4)} kind="emerald" spin={t * 3.5} size={0.3} />
            <FloatingItemPyramid count={2} position={on(PLACE.field, -0.1, 2.45, 0.8)} t={t} scale={0.72} />
          </>
        );
      },
    },
    {
      cue: "2.double",
      ...cam.orbit({
        on: on(PLACE.field, 0.35, 1.5, 0.55),
        dist: 6.2,
        distTo: 5.2,
        yaw: -14,
        yawTo: 18,
        pitch: 13,
        fov: 45,
        screenOffset: [0, 0.08],
      }),
      impacts: [{ at: doubleWord, amp: 0.022, dur: 0.22 }],
      zone: "field",
      note: "The doubling made visible: pyramid grows one->two->four above the rows.",
      stage: (t) => {
        const step = ease(ramp(t, 0.2, 2.0));
        const count = step < 0.35 ? 2 : step < 0.7 ? 4 : 8;
        return (
          <>
            <CitizenLead position={on(PLACE.field, -1.45, 0, 1.15)} rotationY={0.7} animation="jump" face="wow" animDistance={0.5} time={t} />
            <FloatingItemPyramid count={count} position={on(PLACE.field, 0.6, 1.65, 1.0)} t={t} scale={0.6 + step * 0.35} />
            <FloatingNumber text={`x${count}`} color="#3fd46a" position={on(PLACE.field, 0.6, 1.12, 1.0)} height={0.22 * pop(t, 0.2)} />
          </>
        );
      },
    },
    {
      cue: "2.fat",
      ...cam.push({
        on: on(PLACE.field, -0.05, 1.2, 0.1),
        dist: 6.1,
        to: 5.1,
        yaw: 8,
        pitch: 10,
        fov: 45,
        screenOffset: [0, 0.06],
      }),
      zone: "field",
      note: "Day seven: the chest at the field edge bulging, Felint laughing and clapping.",
      stage: (t) => (
        <>
          <Chest position={on(PLACE.field, 0, 0, -0.8)} open={ease(ramp(t, 0.1, 1.2))} gold={0.9} kind="gold" scale={1.25} />
          <CitizenLead position={on(PLACE.field, -1.25, 0, 0.2)} rotationY={0.55} animation="cheer" face="grin" time={t} />
          <FloatingItemPyramid count={8} position={on(PLACE.field, 0.75, 1.9, 0.2)} t={t} scale={0.95} />
        </>
      ),
    },
  ],
});
