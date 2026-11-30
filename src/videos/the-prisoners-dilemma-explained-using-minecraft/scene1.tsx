import {
  Bubble,
  CellLeverPair,
  CoinPile,
  EliteLead,
  Felint,
  FloatingNumber,
  Official,
  PLACE,
  PartnerLeo,
  PayoffBoard,
  actorSub,
  cam,
  climaxCellStage,
  ease,
  on,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const wBetray = wordAt("1.slam", "betray");
const wFree = wordAt("3.free", "free");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Caught Outside the Vault & The Three Cell Rules",
  shots: [
    {
      cue: "1.hook",
      subjects: [actorSub("felint"), actorSub("leo"), actorSub("sterling")],
      grade: "vibrant-day",
      from: on(PLACE.cells, 0, 2.15, 7.0),
      to: on(PLACE.cells, 0, 2.0, 6.2),
      target: on(PLACE.cells, 0, 1.25, -0.2),
      fov: 46,
      ease: "inOutSine",
      zone: "cells",
      look: "lantern-night",
      note: "Seamless Frame-0 climax hook matching [8.loop]: Felint and Leo stand in twin cells before red levers while Sterling laughs above.",
      stage: (t) => climaxCellStage(t, 0.25 + 0.75 * ease(ramp(t, 0.2, 1.2))),
    },
    {
      cue: "1.slam",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.orbit({
        on: on(PLACE.cells, 0, 1.0, 0.25),
        dist: 7.0,
        distTo: 6.2,
        yaw: -24,
        yawTo: -6,
        pitch: 12,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Both best friends slam down their glowing crimson SNITCH levers at the exact same instant.",
      stage: (t) => {
        const pull = ease(ramp(t, 0.05, Math.max(0.55, wBetray)));
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.78, 0, 0.15)}
              rotationY={-0.35 + pull * 0.25}
              animation="push"
              face="angry"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.cells, 0.78, 0, 0.15)}
              rotationY={0.35 - pull * 0.25}
              animation="push"
              face="angry"
              time={t}
            />
            <CellLeverPair position={on(PLACE.cells, -1.25, 0, 0.65)} rotationY={0.35} redPull={pull} />
            <CellLeverPair position={on(PLACE.cells, 1.25, 0, 0.65)} rotationY={-0.35} redPull={pull} />
          </>
        );
      },
    },
    {
      cue: "1.drop",
      subjects: [actorSub("sterling")],
      ...cam.front({
        actor: on(PLACE.cells, 0, 0.96, -1.8),
        facing: 0,
        height: 1.0,
        dist: 5.0,
        to: 4.2,
        side: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Close front push on Sterling laughing smugly beside a glittering pile of gold coins.",
      stage: (t, { p }) => (
        <>
          <EliteLead
            key="sterling"
            variant="tycoon"
            nameTag="Sterling"
            position={on(PLACE.cells, 0, 0.96, -1.8)}
            rotationY={-0.12 + ease(p) * 0.24}
            animation="laugh"
            face="smug"
            time={t}
          />
          <CoinPile position={on(PLACE.cells, 0.65, 0.96, -1.45)} count={18} kind="gold" spread={0.45} />
        </>
      ),
    },
    {
      cue: "2.raid",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.truck({
        on: on(PLACE.vault, 0, 0.95, -1.2),
        by: [0, 0, 1.8],
        dist: 7.0,
        yaw: -18,
        pitch: 11,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Flashback outside Sterling's sunlit vault: Felint and Leo sprint forward from the open gold chests.",
      stage: (t, { p }) => {
        const run = ease(p) * 1.8;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.vault, -0.62, 0.02, -1.2 + run)}
              rotationY={0}
              animation="run"
              animDistance={run}
              face="grin"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.vault, 0.62, 0.02, -1.35 + run)}
              rotationY={0}
              animation="run"
              animDistance={run}
              face="grin"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "2.caught",
      subjects: [actorSub("felint"), actorSub("leo"), actorSub("guard")],
      ...cam.push({
        on: on(PLACE.vault, 0, 0.95, 1.2),
        dist: 7.4,
        to: 6.5,
        yaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Vault guards step in halting Felint and Leo right outside the stone courtyard gate.",
      stage: (t, { p }) => {
        const step = ease(p) * 0.65;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.vault, -0.72, 0.02, 1.1)}
              rotationY={0.25 + ease(p) * 0.15}
              animation="scared"
              face="wow"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.vault, 0.05, 0.02, 1.0)}
              rotationY={0.2}
              animation="cower"
              face="fear"
              time={t}
            />
            <Official
              key="guard"
              position={on(PLACE.vault, 0.82, 0.02, 1.85 - step)}
              rotationY={Math.PI}
              animation="walk"
              animDistance={step}
              face="angry"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "2.split",
      subjects: [actorSub("felint"), actorSub("leo"), actorSub("sterling")],
      ...cam.crane({
        on: on(PLACE.cells, 0, 1.15, -0.2),
        dist: 7.4,
        toDist: 6.6,
        yaw: -16,
        fromPitch: 22,
        toPitch: 12,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "High crane showing Felint and Leo marching into opposite sides of the thick stone-brick cell wall.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.85;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.78, 0, -0.55 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="uneasy"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.cells, 0.78, 0, -0.55 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="uneasy"
              time={t}
            />
            <EliteLead
              key="sterling"
              variant="tycoon"
              nameTag="Sterling"
              position={on(PLACE.cells, 0, 0.96, -1.8)}
              rotationY={0}
              animation="talk"
              face="smug"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "2.mute",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 0.96, 0.2),
        dist: 6.8,
        to: 6.0,
        yaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Felint and Leo press toward the soundproof stone divider — 'NO CHAT!' bubble pops above.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.72, 0, 0.2)}
            rotationY={0.45 - ease(p) * 0.2}
            animation="shrug"
            face="sad"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.72, 0, 0.2)}
            rotationY={-0.45 + ease(p) * 0.2}
            animation="shrug"
            face="sad"
            time={t}
          />
          <Bubble
            text="NO CHAT!"
            position={on(PLACE.cells, 0, 2.25, 0.2)}
            scale={0.82 * pop(t, 0.1)}
          />
        </>
      ),
    },
    {
      cue: "2.levers",
      subjects: [{ key: "levers", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }, actorSub("felint")],
      ...cam.orbit({
        on: on(PLACE.cells, -0.92, 0.78, 0.35),
        dist: 5.6,
        distTo: 4.8,
        yaw: -24,
        yawTo: -8,
        pitch: 14,
        fov: 45,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Close reveal inside Felint's cell as he walks up to the glowing emerald-green and crimson-red floor levers.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.68;
        return (
          <>
            <CellLeverPair
              key="levers"
              position={on(PLACE.cells, -1.18, 0, 0.55)}
              rotationY={0.28}
              scale={1.08}
            />
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.62, 0, -0.4 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="wow"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "2.choice",
      subjects: [actorSub("felint"), { key: "levers", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }],
      ...cam.push({
        on: on(PLACE.cells, -0.92, 0.82, 0.38),
        dist: 5.2,
        to: 4.5,
        yaw: 22,
        pitch: 12,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Felint gestures toward the bright green QUIET lever.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.62, 0, 0.2)}
            rotationY={-0.45 + ease(p) * 0.2}
            animation="reach"
            face="smile"
            time={t}
          />
          <CellLeverPair key="levers" position={on(PLACE.cells, -1.2, 0, 0.55)} rotationY={0.28} greenPull={0.55 * ease(p)} />
        </>
      ),
    },
    {
      cue: "2.choice",
      cut: 1.15,
      subjects: [actorSub("leo"), { key: "leversR", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }],
      ...cam.push({
        on: on(PLACE.cells, 0.92, 0.82, 0.38),
        dist: 5.2,
        to: 4.5,
        yaw: -22,
        pitch: 12,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Fast reverse cut to Leo eyeing the glowing red SNITCH lever.",
      stage: (t, { p }) => (
        <>
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.62, 0, 0.2)}
            rotationY={0.45 - ease(p) * 0.2}
            animation="reach"
            face="smug"
            time={t}
          />
          <CellLeverPair key="leversR" position={on(PLACE.cells, 1.2, 0, 0.55)} rotationY={-0.28} redPull={0.65 * ease(p)} />
        </>
      ),
    },
    {
      cue: "3.board",
      subjects: [{ key: "board", center: [0, 1.35, 0], size: [2.15, 2.25, 0.45] }],
      stillReason: "camera-reveal",
      ...cam.push({
        on: on(PLACE.cells, 0, 1.38, 1.2),
        dist: 7.6,
        to: 6.8,
        yaw: -12,
        pitch: 8,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A camera reveal: Sterling's giant 3D stone PayoffBoard rises in the center of the hall.",
      stage: () => <PayoffBoard key="board" position={on(PLACE.cells, 0, 0, 1.2)} />,
    },
    {
      cue: "3.board",
      cut: 1.08,
      subjects: [actorSub("sterling")],
      ...cam.front({
        actor: on(PLACE.cells, 0, 0.96, -1.8),
        facing: 0,
        height: 0.98,
        dist: 4.8,
        to: 4.1,
        side: -20,
        pitch: 7,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Sterling grins explaining the three rules.",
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
    {
      cue: "3.bothg",
      subjects: [{ key: "board", center: [0, 1.35, 0], size: [2.15, 2.25, 0.45] }],
      stillReason: "camera-reveal",
      ...cam.orbit({
        on: on(PLACE.cells, 0, 1.38, 1.2),
        dist: 7.6,
        distTo: 6.8,
        yaw: 14,
        yawTo: -2,
        pitch: 8,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Row 1 lights bright emerald green — 'BOTH GREEN: 1 YR'.",
      stage: () => <PayoffBoard key="board" position={on(PLACE.cells, 0, 0, 1.2)} activeRow={0} />,
    },
    {
      cue: "3.bothg",
      cut: 1.18,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 0.98, 0.2),
        dist: 6.8,
        to: 6.0,
        yaw: -18,
        pitch: 10,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Both friends nod happily at a light 1-night slap on the wrist.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.72, 0, 0.2)}
            rotationY={0.25 - ease(p) * 0.2}
            animation="talk"
            face="grin"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.72, 0, 0.2)}
            rotationY={-0.25 + ease(p) * 0.2}
            animation="talk"
            face="grin"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "3.snitch",
      subjects: [{ key: "board", center: [0, 1.35, 0], size: [2.15, 2.25, 0.45] }],
      stillReason: "camera-reveal",
      ...cam.push({
        on: on(PLACE.cells, 0, 1.38, 1.2),
        dist: 7.6,
        to: 6.8,
        yaw: -12,
        pitch: 8,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Row 2 lights bright gold — 'RED/GREEN: 0 / 10'.",
      stage: () => <PayoffBoard key="board" position={on(PLACE.cells, 0, 0, 1.2)} activeRow={1} />,
    },
    {
      cue: "3.free",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 1.0, 0.25),
        dist: 7.0,
        to: 6.2,
        yaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Visual contrast: Felint steps forward free ('0') while '10!' looms in red over Leo.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.75;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.72, 0, 0.1 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.cells, 0.75, 0, 0.15)}
              rotationY={-0.2}
              animation="panic"
              face="fear"
              time={t}
            />
            <FloatingNumber text="0" color="#54f088" position={on(PLACE.cells, -0.72, 2.25, 0.4)} height={0.55 * pop(t, 0.08)} />
            <FloatingNumber text="10!" color="#ff5548" position={on(PLACE.cells, 0.75, 2.25, 0.15)} height={0.58 * pop(t, Math.max(0.15, wFree))} />
          </>
        );
      },
    },
    {
      cue: "3.bothr",
      subjects: [{ key: "board", center: [0, 1.35, 0], size: [2.15, 2.25, 0.45] }],
      stillReason: "camera-reveal",
      ...cam.orbit({
        on: on(PLACE.cells, 0, 1.35, 1.2),
        dist: 7.6,
        distTo: 6.8,
        yaw: -14,
        yawTo: 2,
        pitch: 8,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot A: Row 3 flashes crimson — 'BOTH RED: 5 YRS!'.",
      stage: () => <PayoffBoard key="board" position={on(PLACE.cells, 0, 0, 1.2)} activeRow={2} />,
    },
    {
      cue: "3.bothr",
      cut: 1.45,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 1.0, 0.2),
        dist: 6.8,
        to: 6.0,
        yaw: 16,
        pitch: 10,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Sub-shot B: Twin red '5' counters pop over both nervous prisoners.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.72, 0, 0.2)}
            rotationY={0.2 - ease(p) * 0.25}
            animation="scared"
            face="uneasy"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.cells, 0.72, 0, 0.2)}
            rotationY={-0.2 + ease(p) * 0.25}
            animation="scared"
            face="uneasy"
            time={t}
          />
          <FloatingNumber text="5" color="#ff5548" position={on(PLACE.cells, -0.72, 2.25, 0.2)} height={0.55 * pop(t, 0.08)} />
          <FloatingNumber text="5" color="#ff5548" position={on(PLACE.cells, 0.72, 2.25, 0.2)} height={0.55 * pop(t, 0.14)} />
        </>
      ),
    },
  ],
});
