import {
  Block,
  Bubble,
  CellLeverPair,
  CoinStack,
  EliteLead,
  Felint,
  FloatingNumber,
  Official,
  PLACE,
  PartnerLeo,
  PriceTag,
  StoneBillboard,
  VoxelCannon,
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

const wZero = wordAt("6.shops", "zero");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Real-World Price Wars, Tit-for-Tat & Seamless Loop",
  shots: [
    {
      cue: "6.real",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.truck({
        on: on(PLACE.shops, 0, 0.98, -0.2),
        by: [0, 0, 1.4],
        dist: 7.4,
        yaw: -18,
        pitch: 11,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      note: "Bright market street reveal: Felint and Leo walk out in front of their rival bread ShopStands.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.4;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.shops, -0.72, 0.02, -0.3 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="brave"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.shops, 0.72, 0.02, -0.3 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="brave"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.shops",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.shops, 0, 1.0, 0.4),
        dist: 7.2,
        to: 6.4,
        yaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      note: "Sub-shot A: Rival bread shopkeepers aggressively undercut prices from 5 down toward 1.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.shops, -0.75, 0.02, 0.4)}
            rotationY={0.25 - ease(p) * 0.2}
            animation="push"
            face="angry"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.shops, 0.75, 0.02, 0.4)}
            rotationY={-0.25 + ease(p) * 0.2}
            animation="push"
            face="angry"
            time={t}
          />
          <PriceTag text="2" position={on(PLACE.shops, -0.75, 2.45, 0.4)} swing={Math.sin(t * 6) * 0.15} color="#ffd84d" />
          <PriceTag text="1" position={on(PLACE.shops, 0.75, 2.45, 0.4)} swing={-Math.sin(t * 6) * 0.15} color="#ffd84d" />
        </>
      ),
    },
    {
      cue: "6.shops",
      cut: 1.15,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.orbit({
        on: on(PLACE.shops, 0, 1.0, 0.4),
        dist: 7.0,
        distTo: 6.2,
        yaw: -22,
        yawTo: -6,
        pitch: 10,
        fov: 46,
      }),
      zone: "shops",
      look: "overworld-day",
      note: "Sub-shot B: Both bread prices hit red '0 PROFIT!' leaving both stalls broke.",
      stage: (t, { p }) => {
        const hitZero = t >= Math.max(0.05, wZero - 1.15);
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.shops, -0.75, 0.02, 0.4)}
              rotationY={0.2 - ease(p) * 0.22}
              animation="shrug"
              face="sad"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.shops, 0.75, 0.02, 0.4)}
              rotationY={-0.2 + ease(p) * 0.22}
              animation="shrug"
              face="sad"
              time={t}
            />
            <FloatingNumber
              text={hitZero ? "0!" : "1"}
              color="#ff453a"
              position={on(PLACE.shops, -0.75, 2.25, 0.4)}
              height={0.55}
            />
            <FloatingNumber
              text={hitZero ? "0!" : "1"}
              color="#ff453a"
              position={on(PLACE.shops, 0.75, 2.25, 0.4)}
              height={0.55}
            />
          </>
        );
      },
    },
    {
      cue: "6.castles",
      subjects: [actorSub("kingA"), actorSub("kingB"), { key: "canA", center: [0, 0.45, 0], size: [0.9, 0.85, 1.4] }],
      ...cam.crane({
        on: on(PLACE.kingdoms, 0, 0.98, 1.2),
        dist: 7.8,
        toDist: 6.9,
        yaw: 16,
        fromPitch: 20,
        toPitch: 11,
        fov: 46,
      }),
      zone: "kingdoms",
      look: "overworld-golden",
      note: "In front of the CastleKeep, two rival generals march forward beside heavy iron siege cannons.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.85;
        return (
          <>
            <EliteLead
              key="kingA"
              variant="general"
              crown
              position={on(PLACE.kingdoms, -0.92, 0.02, 0.65 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="angry"
              time={t}
            />
            <VoxelCannon key="canA" position={on(PLACE.kingdoms, 0, 0.02, 1.35)} rotationY={0.15} />
            <Official
              key="kingB"
              position={on(PLACE.kingdoms, 0.92, 0.02, 0.65 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="angry"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.fear",
      subjects: [actorSub("kingA"), actorSub("kingB")],
      ...cam.push({
        on: on(PLACE.kingdoms, 0, 1.0, 1.4),
        dist: 7.0,
        to: 6.2,
        yaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "kingdoms",
      look: "overworld-golden",
      note: "Sub-shot A: Both commanders stare nervously across the cannons afraid to disarm first.",
      stage: (t, { p }) => (
        <>
          <EliteLead
            key="kingA"
            variant="general"
            crown
            position={on(PLACE.kingdoms, -0.78, 0.02, 1.4)}
            rotationY={0.35 - ease(p) * 0.2}
            animation="guard"
            face="uneasy"
            time={t}
          />
          <Official
            key="kingB"
            position={on(PLACE.kingdoms, 0.78, 0.02, 1.4)}
            rotationY={-0.35 + ease(p) * 0.2}
            animation="guard"
            face="uneasy"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "6.fear",
      cut: 1.12,
      subjects: [actorSub("kingA")],
      ...cam.front({
        actor: on(PLACE.kingdoms, -0.78, 0.02, 1.4),
        facing: 0.2,
        height: 0.98,
        dist: 4.6,
        to: 3.9,
        side: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "kingdoms",
      look: "overworld-golden",
      note: "Sub-shot B: Tight push on the sweating general refusing to drop his guard first.",
      stage: (t, { p }) => (
        <EliteLead
          key="kingA"
          variant="general"
          crown
          position={on(PLACE.kingdoms, -0.78, 0.02, 1.4)}
          rotationY={0.1 + ease(p) * 0.2}
          animation="scared"
          face="uneasy"
          time={t}
        />
      ),
    },
    {
      cue: "7.fix",
      subjects: [actorSub("felint")],
      ...cam.front({
        actor: on(PLACE.vault, 0, 0.02, 1.4),
        facing: 0,
        height: 0.95,
        dist: 4.7,
        to: 4.0,
        side: -20,
        pitch: 8,
        fov: 44,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Pattern interrupt question in sunlit plaza: how do players escape the Prisoner's Dilemma?",
      stage: (t, { p }) => (
        <Felint
          key="felint"
          position={on(PLACE.vault, 0, 0.02, 1.4)}
          rotationY={-0.14 + ease(p) * 0.26}
          animation="talk"
          face="wow"
          time={t}
        />
      ),
    },
    {
      cue: "7.repeat",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.truck({
        on: on(PLACE.vault, 0, 0.96, 0.6),
        by: [0, 0, 1.3],
        dist: 6.8,
        yaw: 18,
        pitch: 11,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Felint and Leo walk forward side-by-side into Round 2 — meeting again tomorrow changes the math!",
      stage: (t, { p }) => {
        const w = ease(p) * 1.3;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.vault, -0.62, 0.02, 0.6 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.vault, 0.62, 0.02, 0.6 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "7.rule",
      subjects: [{ key: "tft", center: [0, 0, 0], size: [2.05, 0.65, 0.25] }, actorSub("felint")],
      ...cam.push({
        on: on(PLACE.vault, -0.2, 1.25, 1.6),
        dist: 7.6,
        to: 6.8,
        yaw: -12,
        pitch: 9,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Sub-shot A: 3D StoneBillboard announces the winning tournament strategy: 'TIT FOR TAT'.",
      stage: (t, { p }) => (
        <>
          <group key="tft" position={on(PLACE.vault, -0.05, 1.88, 1.5)}>
            <StoneBillboard text="TIT FOR TAT" width={2.05} height={0.58} bgColor="#1d5e34" textColor="#ffffff" />
          </group>
          <Felint
            key="felint"
            position={on(PLACE.vault, -0.68, 0.02, 1.65)}
            rotationY={0.22 - ease(p) * 0.2}
            animation="talk"
            face="grin"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "7.rule",
      cut: 1.18,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.vault, 0, 0.96, 1.6),
        dist: 6.8,
        to: 6.0,
        yaw: 20,
        pitch: 10,
        fov: 45,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Sub-shot B: Felint and Leo stride forward to the round levers ready to test the winning rule.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.7;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.vault, -0.68, 0.02, 1.15 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smile"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.vault, 0.68, 0.02, 1.15 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smile"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "7.nice",
      subjects: [actorSub("felint"), { key: "lev", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }],
      ...cam.orbit({
        on: on(PLACE.vault, -0.45, 0.85, 2.0),
        dist: 5.4,
        distTo: 4.6,
        yaw: -24,
        yawTo: -6,
        pitch: 12,
        fov: 45,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Step 1 ('NICE'): Felint starts Round 1 by pulling the bright green COOPERATE lever.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.vault, -0.78, 0.02, 1.9)}
            rotationY={0.35 - ease(p) * 0.18}
            animation="push"
            face="grin"
            time={t}
          />
          <CellLeverPair key="lev" position={on(PLACE.vault, -0.15, 0.02, 2.15)} greenPull={ease(p)} />
        </>
      ),
    },
    {
      cue: "7.copy",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.vault, 0, 0.96, 1.9),
        dist: 6.8,
        to: 6.0,
        yaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Step 2 ('COPY'): Next round, both players mirror each other's green move and earn emeralds.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.vault, -0.72, 0.02, 1.9)}
            rotationY={0.3 - ease(p) * 0.2}
            animation="push"
            face="grin"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.vault, 0.72, 0.02, 1.9)}
            rotationY={-0.3 + ease(p) * 0.2}
            animation="push"
            face="grin"
            time={t}
          />
          <Block position={on(PLACE.vault, 0, 1.15 + ease(p) * 0.2, 2.1)} size={[0.36, 0.36, 0.36]} color="#42f578" emissive="#2ce062" emissiveIntensity={0.6} />
        </>
      ),
    },
    {
      cue: "7.forgive",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.vault, 0, 0.96, 1.9),
        dist: 6.8,
        to: 6.0,
        yaw: -20,
        pitch: 10,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Sub-shot A: Punish betrayal once firmly so cheaters cannot exploit you.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.vault, -0.72, 0.02, 1.9)}
            rotationY={0.3 - ease(p) * 0.2}
            animation="guard"
            face="brave"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.vault, 0.72, 0.02, 1.9)}
            rotationY={-0.3 + ease(p) * 0.2}
            animation="shrug"
            face="uneasy"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "7.forgive",
      cut: 1.38,
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.orbit({
        on: on(PLACE.vault, 0, 0.96, 1.9),
        dist: 6.6,
        distTo: 5.8,
        yaw: 22,
        yawTo: 6,
        pitch: 10,
        fov: 45,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Sub-shot B: Then forgive right away as soon as your partner returns to green!",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.vault, -0.65, 0.02, 1.9)}
            rotationY={0.35 - ease(p) * 0.2}
            animation="hug"
            face="smile"
            time={t}
          />
          <PartnerLeo
            key="leo"
            position={on(PLACE.vault, 0.65, 0.02, 1.9)}
            rotationY={-0.35 + ease(p) * 0.2}
            animation="wave"
            face="grin"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "7.trust",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.vault, 0, 1.0, 1.6),
        dist: 7.0,
        to: 6.2,
        yaw: -16,
        pitch: 9,
        fov: 46,
      }),
      zone: "vault",
      look: "overworld-day",
      note: "Repeated rounds: both trusting teammates walk forward toward tall emerald stacks.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.72;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.vault, -0.72, 0.02, 1.15 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.vault, 0.72, 0.02, 1.15 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
            <CoinStack position={on(PLACE.vault, -0.25, 0.02, 2.35)} count={12} kind="emerald" />
            <CoinStack position={on(PLACE.vault, 0.25, 0.02, 2.35)} count={12} kind="emerald" />
          </>
        );
      },
    },
    {
      cue: "8.you",
      subjects: [actorSub("felint"), actorSub("leo")],
      ...cam.push({
        on: on(PLACE.cells, 0, 1.0, 0.1),
        dist: 7.0,
        to: 6.2,
        yaw: 18,
        pitch: 10,
        fov: 46,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Viewer dilemma: both prisoners pace forward inside the twin soundproof cells.",
      stage: (t, { p }) => {
        const w = ease(p) * 0.68;
        return (
          <>
            <Felint
              key="felint"
              position={on(PLACE.cells, -0.76, 0, -0.35 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="uneasy"
              time={t}
            />
            <PartnerLeo
              key="leo"
              position={on(PLACE.cells, 0.76, 0, -0.35 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="uneasy"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "8.one",
      subjects: [actorSub("felint"), { key: "gems", center: [0, 0.45, 0], size: [0.65, 0.85, 0.65] }],
      ...cam.orbit({
        on: on(PLACE.cells, -0.45, 0.92, 0.4),
        dist: 5.6,
        distTo: 4.8,
        yaw: -24,
        yawTo: -6,
        pitch: 11,
        fov: 45,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "One round only — ten gleaming emeralds stacked high on the line.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.82, 0, 0.25)}
            rotationY={0.3 - ease(p) * 0.2}
            animation="reach"
            face="wow"
            time={t}
          />
          <group key="gems" position={on(PLACE.cells, -0.05, 0, 0.58)}>
            <CoinStack count={10} kind="emerald" radius={0.2} />
            <FloatingNumber text="10" color="#54f088" position={[0, 0.95, 0]} height={0.42} />
          </group>
        </>
      ),
    },
    {
      cue: "8.ask",
      subjects: [{ key: "levers", center: [0, 0.35, 0], size: [0.85, 0.72, 0.45] }, actorSub("felint")],
      ...cam.push({
        on: on(PLACE.cells, -0.92, 0.82, 0.42),
        dist: 5.2,
        to: 4.5,
        yaw: 20,
        pitch: 13,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Close choice shot: Felint hovers his hand between glowing GREEN and crimson RED.",
      stage: (t) => (
        <>
          <CellLeverPair
            key="levers"
            position={on(PLACE.cells, -1.18, 0, 0.58)}
            rotationY={0.28}
            greenPull={0.3 + Math.sin(t * 5) * 0.2}
            redPull={0.3 - Math.sin(t * 5) * 0.2}
            scale={1.08}
          />
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.62, 0, 0.22)}
            rotationY={-0.38 + Math.sin(t * 4) * 0.18}
            animation="reach"
            face="uneasy"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "8.comment",
      subjects: [actorSub("felint")],
      ...cam.front({
        actor: on(PLACE.cells, -0.76, 0, 0.22),
        facing: 0,
        height: 0.96,
        dist: 4.7,
        to: 4.0,
        side: -18,
        pitch: 8,
        fov: 44,
      }),
      zone: "cells",
      look: "lantern-night",
      note: "Direct-to-viewer engagement beat: 'GREEN OR RED?' bubble pops above Felint.",
      stage: (t, { p }) => (
        <>
          <Felint
            key="felint"
            position={on(PLACE.cells, -0.76, 0, 0.22)}
            rotationY={-0.12 + ease(p) * 0.24}
            animation="point"
            face="grin"
            time={t}
          />
          <Bubble text="GREEN OR RED?" position={on(PLACE.cells, -0.7, 2.32, 0.22)} scale={0.78 * pop(t, 0.08)} />
        </>
      ),
    },
    {
      cue: "8.loop",
      subjects: [actorSub("felint"), actorSub("leo"), actorSub("sterling")],
      from: on(PLACE.cells, 0, 2.3, 7.8),
      to: on(PLACE.cells, 0, 2.15, 7.0),
      target: on(PLACE.cells, 0, 1.25, -0.2),
      fov: 46,
      ease: "inOutSine",
      zone: "cells",
      look: "lantern-night",
      note: "Seamless loop bridge: dollies smoothly into the exact Frame-0 [1.hook] camera & climaxCellStage!",
      stage: (t, { p }) => climaxCellStage(t, 0.25 * ease(p)),
    },
  ],
});
