import {
  Balance,
  Block,
  Bubble,
  CellLeverPair,
  CoinPile,
  CoinStack,
  EliteLead,
  Felint,
  FloatingNumber,
  PLACE,
  PartnerLeo,
  StoneBillboard,
  actorSub,
  cam,
  ease,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const wZero = wordAt("4.win1", "zero");
const wWins = wordAt("4.always", "wins");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Dominant Strategy & The Nash Trap",
  shots: [
    {
      cue: "4.think",
      subjects: [actorSub("felint")],
      ...cam.front({
        actor: on(PLACE.cells, -0.78, 0, 0.05),
        facing: 0,
        height: 0.95,
        dist: 4.8,
        to: 4.1,
        side: -22,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Step inside Felint's cell: Felint paces forward calculating every possible move.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.65;
        return (
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.78, 0, -0.35 + w)}
            rotationY={0}
            animation="walk"
            animDistance={w}
            face="uneasy"
            time={t}
          />
        );
      },
    },
    {
      cue: "4.case1",
      subjects: [actorSub("leo"), { key: "levR", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }],
      ...cam.push({
        on: on(PLACE.cells, 0.92, 0.85, 0.38),
        dist: 5.4,
        to: 4.6,
        yaw: 20,
        pitch: 12,
        fov: 45,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Case 1: loyal Leo smiles and pulls his bright emerald-green QUIET lever.",
      stage: (t, { p }) => (
        <>
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.65, 0, 0.2)}
            rotationY={0.35 - ease(p) * 0.18}
            animation="push"
            face="smile"
            time={t}
          />
          <CellLeverPair key="levR" position={on(PLACE.cells, 1.18, 0, 0.55)} rotationY={-0.28} greenPull={ease(p)} />
        </>
      ),
    },
    {
      cue: "4.win1",
      subjects: [actorSub("felint")],
      ...cam.orbit({
        on: on(PLACE.cells, -0.78, 0.95, 0.3),
        dist: 5.2,
        distTo: 4.5,
        yaw: -26,
        yawTo: -8,
        pitch: 10,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Pulling RED drops Felint's jail number from 1 straight down to bright green 0!",
      stage: (t, { p }) => {
        const zero = t >= Math.max(0.35, wZero * 0.65);
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.78, 0, 0.25)}
              rotationY={-0.2 + ease(p) * 0.28}
              animation="push"
              face="grin"
              time={t}
            />
            <CellLeverPair position={on(PLACE.cells, -1.25, 0, 0.62)} rotationY={0.3} redPull={ease(p)} />
            <FloatingNumber
              text={zero ? "0 NIGHTS!" : "1 NIGHT"}
              color={zero ? "#54f088" : "#ffe066"}
              position={on(PLACE.cells, -0.78, 2.28, 0.25)}
              height={0.5}
            />
          </>
        );
      },
    },
    {
      cue: "4.case2",
      subjects: [actorSub("leo"), { key: "levR", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }],
      ...cam.push({
        on: on(PLACE.cells, 0.92, 0.85, 0.38),
        dist: 5.4,
        to: 4.6,
        yaw: -22,
        pitch: 12,
        fov: 45,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Case 2: panicked Leo slams his crimson-red SNITCH lever instead!",
      stage: (t, { p }) => (
        <>
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.65, 0, 0.2)}
            rotationY={0.35 - ease(p) * 0.22}
            animation="push"
            face="fear"
            time={t}
          />
          <CellLeverPair key="levR" position={on(PLACE.cells, 1.18, 0, 0.55)} rotationY={-0.28} redPull={ease(p)} />
        </>
      ),
    },
    {
      cue: "4.lose2",
      subjects: [actorSub("felint")],
      ...cam.push({
        on: on(PLACE.cells, -0.78, 0.98, 0.25),
        dist: 5.2,
        to: 4.5,
        yaw: 22,
        pitch: 9,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Staying green traps Felint under a giant crimson '10 NIGHTS!' penalty.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.78, 0, 0.25)}
            rotationY={0.18 - ease(p) * 0.25}
            animation="panic"
            face="fear"
            time={t}
          />
          <FloatingNumber text="10!" color="#ff453a" position={on(PLACE.cells, -0.78, 2.28, 0.25)} height={0.62 * pop(t, 0.08)} />
        </>
      ),
    },
    {
      cue: "4.lose2",
      cut: 1.15,
      subjects: [actorSub("felint")],
      ...cam.front({
        actor: on(PLACE.cells, -0.78, 0, 0.25),
        facing: 0,
        height: 0.95,
        dist: 4.4,
        to: 3.8,
        side: -20,
        pitch: 7,
        fov: 43,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Tight reaction push as Felint shakes his head refusing a 10-night trap.",
      stage: (t, { p }) => (
        <Felint
          key="felint"
          position={on(PLACE.cells, -0.78, 0, 0.25)}
          rotationY={-0.14 + ease(p) * 0.28}
          animation="cower"
          face="ouch"
          time={t}
        />
      ),
    },
    {
      cue: "4.win2",
      subjects: [actorSub("felint")],
      ...cam.orbit({
        on: on(PLACE.cells, -0.78, 0.95, 0.25),
        dist: 5.2,
        distTo: 4.5,
        yaw: 24,
        yawTo: 6,
        pitch: 10,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Pulling red cuts Felint's sentence in half from 10 down to 5!",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.78, 0, 0.25)}
            rotationY={0.22 - ease(p) * 0.22}
            animation="push"
            face="brave"
            time={t}
          />
          <CellLeverPair position={on(PLACE.cells, -1.25, 0, 0.62)} rotationY={0.3} redPull={ease(p)} />
          <FloatingNumber text="10 -> 5" color="#ffd84d" position={on(PLACE.cells, -0.78, 2.28, 0.25)} height={0.5} />
        </>
      ),
    },
    {
      cue: "4.win2",
      cut: 1.15,
      subjects: [actorSub("felint")],
      ...cam.push({
        on: on(PLACE.cells, -0.78, 0.95, 0.25),
        dist: 4.7,
        to: 4.0,
        yaw: -18,
        pitch: 8,
        fov: 43,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Close confirmation push as Felint locks in the math.",
      stage: (t, { p }) => (
        <Felint
          key="felint"
          position={on(PLACE.cells, -0.78, 0, 0.25)}
          rotationY={-0.16 + ease(p) * 0.24}
          animation="talk"
          face="smug"
          time={t}
        />
      ),
    },
    {
      cue: "4.scale",
      subjects: [{ key: "scale", center: [0, 1.0, 0], size: [2.2, 1.9, 0.7] }],
      stillReason: "camera-reveal",
      ...cam.push({
        on: on(PLACE.cells, 0, 1.05, 1.4),
        dist: 6.4,
        to: 5.6,
        yaw: 16,
        pitch: 10,
        fov: 45,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "3D Balance scale tips decisively toward the crimson RED block over the green block.",
      stage: (t) => (
        <Balance
          key="scale"
          position={on(PLACE.cells, 0, 0, 1.4)}
          tilt={0.78 * ease(ramp(t, 0.05, 0.85))}
          left={<Block position={[0, 0.18, 0]} size={[0.34, 0.34, 0.34]} color="#42f578" emissive="#2ce062" emissiveIntensity={0.4} />}
          right={<Block position={[0, 0.22, 0]} size={[0.42, 0.42, 0.42]} color="#ff453a" emissive="#ff2d20" emissiveIntensity={0.65} />}
        />
      ),
    },
    {
      cue: "4.always",
      subjects: [actorSub("felint")],
      ...cam.front({
        actor: on(PLACE.cells, -0.78, 0, 0.25),
        facing: 0,
        height: 0.96,
        dist: 4.7,
        to: 4.0,
        side: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Dominant strategy punchline: 'RED WINS!' bubble pops above Felint.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.78, 0, 0.25)}
            rotationY={0.14 - ease(p) * 0.24}
            animation="talk"
            face="grin"
            time={t}
          />
          <Bubble
            text="RED WINS!"
            position={on(PLACE.cells, -0.72, 2.32, 0.25)}
            scale={0.82 * pop(t, Math.max(0.05, wWins * 0.4))}
          />
        </>
      ),
    },
    {
      cue: "5.mirror",
      subjects: [actorSub("leo")],
      ...cam.front({
        actor: on(PLACE.cells, 0.78, 0, 0.25),
        facing: 0,
        height: 0.96,
        dist: 4.7,
        to: 4.0,
        side: -22,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Next door, smart Leo runs the exact same dominant-strategy math.",
      stage: (t, { p }) => (
        <PartnerLeo
          key="leo"
          position={on(PLACE.cells, 0.78, 0, 0.25)}
          rotationY={-0.18 + ease(p) * 0.26}
          animation="talk"
          face="smug"
          time={t}
        />
      ),
    },
    {
      cue: "5.mirror",
      cut: 1.1,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 0.98, 0.25),
        dist: 6.8,
        to: 6.0,
        yaw: 16,
        pitch: 11,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Symmetrical two-shot as both players stride forward toward their red levers.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.62;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.76, 0, -0.25 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smug"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.cells, 0.76, 0, -0.25 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smug"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "5.pull",
      subjects: [actorSub("felint"), actorSub("leo")],
      grade: "warm-sunset",
      ...cam.orbit({
        on: on(PLACE.cells, 0, 0.98, 0.28),
        dist: 7.0,
        distTo: 6.2,
        yaw: -24,
        yawTo: -6,
        pitch: 12,
        fov: 46,
      }),
      zone: "cells",
      look: "overworld-golden",
      note: "Sub-shot A: At sunset, both friends slam down their crimson SNITCH levers together!",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.76, 0, 0.22)}
            rotationY={-0.3 + ease(p) * 0.2}
            animation="push"
            face="angry"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.76, 0, 0.22)}
            rotationY={0.3 - ease(p) * 0.2}
            animation="push"
            face="angry"
            time={t}
          />
          <CellLeverPair position={on(PLACE.cells, -1.25, 0, 0.62)} rotationY={0.32} redPull={ease(p)} />
          <CellLeverPair position={on(PLACE.cells, 1.25, 0, 0.62)} rotationY={-0.32} redPull={ease(p)} />
        </>
      ),
    },
    {
      cue: "5.pull",
      cut: 1.18,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 1.0, 0.22),
        dist: 6.6,
        to: 5.8,
        yaw: 20,
        pitch: 9,
        fov: 45,
      }),
      zone: "cells",
      look: "overworld-golden",
      note: "Sub-shot B: Instant realization shock as both friends see the red lights flash.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.74, 0, 0.22)}
            rotationY={0.3 - ease(p) * 0.2}
            animation="panic"
            face="wow"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.74, 0, 0.22)}
            rotationY={-0.3 + ease(p) * 0.2}
            animation="panic"
            face="wow"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "5.five",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.crane({
        on: on(PLACE.cells, 0, 1.05, 0.22),
        dist: 7.0,
        toDist: 6.2,
        yaw: -16,
        fromPitch: 20,
        toPitch: 11,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: CLANG! Twin crimson '5 NIGHTS!' numbers slam above both trapped friends.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.74, 0, 0.22)}
            rotationY={0.2 - ease(p) * 0.22}
            animation="ache"
            face="ouch"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.74, 0, 0.22)}
            rotationY={-0.2 + ease(p) * 0.22}
            animation="ache"
            face="ouch"
            time={t}
          />
          <FloatingNumber text="5!" color="#ff453a" position={on(PLACE.cells, -0.74, 2.28, 0.22)} height={0.58 * pop(t, 0.05)} />
          <FloatingNumber text="5!" color="#ff453a" position={on(PLACE.cells, 0.74, 2.28, 0.22)} height={0.58 * pop(t, 0.1)} />
        </>
      ),
    },
    {
      cue: "5.five",
      cut: 1.18,
      subjects: [actorSub("felint")],
      ...cam.front({
        actor: on(PLACE.cells, -0.74, 0, 0.22),
        facing: 0,
        height: 0.94,
        dist: 4.5,
        to: 3.8,
        side: 22,
        pitch: 7,
        fov: 43,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Close slump on Felint realizing 1 night just became 5.",
      stage: (t, { p }) => (
        <Felint
          key="felint"
          position={on(PLACE.cells, -0.74, 0, 0.22)}
          rotationY={0.14 - ease(p) * 0.24}
          animation="cower"
          face="sad"
          time={t}
        />
      ),
    },
    {
      cue: "5.laugh",
      subjects: [actorSub("sterling")],
      ...cam.front({
        actor: on(PLACE.cells, 0, 0.96, -1.75),
        facing: 0,
        height: 0.98,
        dist: 5.0,
        to: 4.3,
        side: -20,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sterling strolls forward counting gleaming emerald stacks on his dais without lifting a finger.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.55;
        return (
          <>
            <EliteLead
              key="sterling"
              variant="tycoon"
              nameTag="Sterling"
              position={on(PLACE.cells, 0, 0.96, -2.05 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smug"
              time={t}
            />
            <CoinStack position={on(PLACE.cells, -0.58, 0.96, -1.45)} count={10} kind="emerald" />
            <CoinStack position={on(PLACE.cells, 0.58, 0.96, -1.45)} count={12} kind="emerald" />
          </>
        );
      },
    },
    {
      cue: "5.name",
      subjects: [{ key: "title", center: [0, 0, 0], size: [2.15, 0.68, 0.25] }, actorSub("felint")],
      ...cam.push({
        on: on(PLACE.cells, -0.25, 1.32, 0.55),
        dist: 7.6,
        to: 6.8,
        yaw: 12,
        pitch: 9,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "3D StoneBillboard stamps the official concept name: 'PRISONER DILEMMA'.",
      stage: (t, { p }) => (
        <>
          <group key="title" position={on(PLACE.cells, -0.1, 1.88, 0.85)}>
            <StoneBillboard
              text="PRISONER DILEMMA"
              width={2.15}
              height={0.62}
              bgColor="#1c2436"
              textColor="#ffd84d"
            />
          </group>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.72, 0, 0.2)}
            rotationY={0.22 - ease(p) * 0.2}
            animation="shrug"
            face="uneasy"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "5.why",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.orbit({
        on: on(PLACE.cells, 0, 0.98, 0.25),
        dist: 7.0,
        distTo: 6.2,
        yaw: -22,
        yawTo: -6,
        pitch: 11,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Both players slump on opposite sides of the stone divider.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.74, 0, 0.25)}
            rotationY={0.2 - ease(p) * 0.25}
            animation="shrug"
            face="sad"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.74, 0, 0.25)}
            rotationY={-0.2 + ease(p) * 0.25}
            animation="shrug"
            face="sad"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "5.why",
      cut: 1.32,
      subjects: [actorSub("sterling")],
      ...cam.push({
        on: on(PLACE.cells, 0, 1.85, -1.8),
        dist: 5.0,
        to: 4.3,
        yaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Individual self-interest leaves both players worse off while Sterling wins.",
      stage: (t, { p }) => (
        <EliteLead
          key="sterling"
          variant="tycoon"
          nameTag="Sterling"
          position={on(PLACE.cells, 0, 0.96, -1.8)}
          rotationY={0.14 - ease(p) * 0.24}
          animation="talk"
          face="smug"
          time={t}
        />
      ),
    },
  ],
});
