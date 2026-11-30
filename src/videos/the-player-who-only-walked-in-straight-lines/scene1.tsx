import {
  Bits,
  Block,
  Bubble,
  IronAxeProp,
  LeoPlayer,
  ObsidianLavaPit,
  PLACE,
  ServerChatBox,
  ServerPlayer,
  Vox,
  cam,
  clamp01,
  ease,
  on,
  playerSub,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const wFroze = wordAt("1.stop", "froze");
const wLaughs = wordAt("1.chat", "laughs");
const wBot = wordAt("1.bot", "robot");
const wTruth = wordAt("1.open", "truth");
const wChopped = wordAt("2.chop", "chopped");
const wTurn = wordAt("2.pause", "turn");
const wSorry = wordAt("2.sorry", "sorry");
const wLava = wordAt("3.dig", "lava");

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Broken Robot Mystery",
  shots: [
    {
      cue: "1.hook",
      subjects: [playerSub("leo"), playerSub("f1")],
      grade: "vibrant-day",
      ...cam.truck({
        on: on(PLACE.path, -0.05, 0.95, -0.8),
        by: [0, 0, 1.8],
        dist: 6.8,
        yaw: -18,
        pitch: 11,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Bright Frame-0 SMP hook: Leo marches laser-straight down the cobblestone road while a puzzled friend watches with a '?' badge.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.8;
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -0.52, 0.02, -0.9 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smile"
              time={t}
            />
            <ServerPlayer
              key="f1"
              role="friendA"
              badge="?"
              position={on(PLACE.path, 0.62, 0.02, 0.1 + w * 0.6)}
              rotationY={0}
              animation="walk"
              animDistance={w * 0.6}
              face="wow"
              headYaw={-0.35}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "1.stop",
      subjects: [playerSub("leo")],
      ...cam.orbit({
        on: on(PLACE.path, 0, 0.94, 1.5),
        dist: 5.2,
        distTo: 4.5,
        yaw: 26,
        yawTo: 8,
        pitch: 10,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { clock: "STOP: 3.0s" },
      note: "Leo stops completely rigid at the corner for three seconds, then snaps a crisp 90 degrees East.",
      stage: (t) => {
        const snap = ease(ramp(t, Math.max(1.1, wFroze + 0.75), Math.max(1.35, wFroze + 0.95)));
        return (
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={on(PLACE.path, 0, 0.02, 1.5)}
            rotationY={snap * (Math.PI / 2)}
            animation="idle"
            face="uneasy"
            headYaw={0}
            time={t}
          />
        );
      },
    },
    {
      cue: "1.chat",
      subjects: [playerSub("f1"), playerSub("f2")],
      ...cam.push({
        on: on(PLACE.path, 0, 1.0, 1.2),
        dist: 7.0,
        to: 6.2,
        yaw: -16,
        pitch: 9,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Two SMP players burst out laughing as 3D server chat fills with question marks above them.",
      stage: (t) => (
        <>
          <ServerPlayer
            key="f1"
            role="friendA"
            position={on(PLACE.path, -0.68, 0.02, 1.2)}
            rotationY={0.35}
            animation="laugh"
            face="laugh"
            time={t}
          />
          <ServerPlayer
            key="f2"
            role="bully"
            position={on(PLACE.path, 0.68, 0.02, 1.25)}
            rotationY={-0.35}
            animation="shrug"
            face="smug"
            time={t}
          />
          <ServerChatBox
            lines={[
              { sender: "Rex", text: "why did he freeze lol??", color: "#ffeb5c" },
              { sender: "Kai", text: "????", color: "#8be0ff" },
            ]}
            position={on(PLACE.path, 0, 2.55, 1.2)}
            scale={0.85 * (0.85 + 0.15 * ease(ramp(t, 0, Math.max(0.35, wLaughs))))}
          />
        </>
      ),
    },
    {
      cue: "1.bot",
      subjects: [playerSub("leo"), playerSub("rex")],
      ...cam.push({
        on: on(PLACE.path, 0.05, 0.95, 2.0),
        dist: 6.8,
        to: 6.0,
        yaw: 20,
        pitch: 9,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Rex laughs beside Leo while a 'BROKEN ROBOT!' speech bubble pops overhead.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.1;
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -0.58, 0.02, 1.5 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="frown"
              time={t}
            />
            <ServerPlayer
              key="rex"
              role="bully"
              nameTag="Rex"
              position={on(PLACE.path, 0.65, 0.02, 2.0)}
              rotationY={-0.45}
              animation="laugh"
              face="smug"
              time={t}
            />
            {t >= wBot * 0.4 ? (
              <Bubble
                text="ROBOT!"
                position={on(PLACE.path, 0.68, 2.45, 2.0)}
                rotationY={0.18}
                scale={0.8 * pop(t, Math.max(0.05, wBot * 0.4))}
              />
            ) : null}
          </>
        );
      },
    },
    {
      cue: "1.open",
      subjects: [playerSub("leo")],
      ...cam.front({
        actor: on(PLACE.path, 0, 0.02, 2.6),
        facing: 0,
        height: 0.95,
        dist: 4.8,
        to: 4.0,
        side: -22,
        pitch: 7,
        fov: 43,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Close 3/4 portrait push on Leo's quiet, determined eyes as the open-loop hook lands on 'the truth'.",
      stage: (t) => (
        <LeoPlayer
          key="leo"
          nameTag="Leo"
          position={on(PLACE.path, 0, 0.02, 2.6)}
          rotationY={0}
          animation="talk"
          face={t >= wTruth ? "sad" : "uneasy"}
          headYaw={Math.sin(t * 3) * 0.1}
          time={t}
        />
      ),
    },
    {
      cue: "2.tree",
      subjects: [playerSub("leo")],
      ...cam.push({
        on: on(PLACE.path, -1.8, 1.0, -1.2),
        dist: 6.6,
        to: 5.8,
        yaw: 24,
        pitch: 12,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "In the forest, Leo walks straight up to an oak trunk blocking his line instead of stepping around it.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.25;
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -1.8, 0, -2.5 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="brave"
              time={t}
            />
            {/* Oak trunk directly in Leo's straight line */}
            <Vox kind="log" position={on(PLACE.path, -1.8, 1.35, -0.45)} size={[0.76, 2.7, 0.76]} />
            <Block position={on(PLACE.path, -1.8, 3.15, -0.45)} size={[2.5, 1.3, 2.5]} color="#4c9636" />
          </>
        );
      },
    },
    {
      cue: "2.chop",
      subjects: [playerSub("leo")],
      ...cam.orbit({
        on: on(PLACE.path, -1.8, 1.0, -0.75),
        dist: 5.8,
        distTo: 5.0,
        yaw: -26,
        yawTo: -8,
        pitch: 11,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Leo chops straight through the middle log block with an iron axe and marches right through the gap.",
      stage: (t) => {
        const broken = t >= Math.max(0.45, wChopped + 0.2);
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -1.8, 0, -1.15)}
              rotationY={0.2}
              animation="push"
              face="brave"
              time={t}
            >
              <IronAxeProp position={[0.25, 0.75, 0.35]} rotation={[Math.sin(t * 14) * 0.55, 0, 0]} />
            </LeoPlayer>
            {/* Bottom & top log blocks; middle block shatters on 'chopped'! */}
            <Vox kind="log" position={on(PLACE.path, -1.8, 0.38, -0.35)} size={[0.76, 0.76, 0.76]} />
            {!broken ? (
              <Vox kind="log" position={on(PLACE.path, -1.8, 1.18, -0.35)} size={[0.76, 0.8, 0.76]} />
            ) : (
              <Bits position={on(PLACE.path, -1.8, 1.18, -0.35)} t={t - Math.max(0.45, wChopped + 0.2)} color="#8c6239" count={14} power={2.2} />
            )}
            <Vox kind="log" position={on(PLACE.path, -1.8, 2.15, -0.35)} size={[0.76, 1.1, 0.76]} />
          </>
        );
      },
    },
    {
      cue: "2.mine",
      subjects: [playerSub("leo")],
      ...cam.truck({
        on: on(PLACE.mine, 0, 0.95, -2.2),
        by: [0, 0, 2.2],
        dist: 6.4,
        yaw: 18,
        pitch: 12,
        fov: 46,
      }),
      zone: "mine",
      look: "lantern-night",
      note: "Down inside the torch-lit mine entrance, Leo marches in a crisp straight line like a chess rook.",
      stage: (t, { p }) => {
        const w = ease(p) * 2.2;
        return (
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            torch
            position={on(PLACE.mine, 0, 0.04, -2.2 + w)}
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
      cue: "2.pause",
      subjects: [playerSub("leo")],
      ...cam.crane({
        on: on(PLACE.mine, 0.6, 0.95, 1.6),
        dist: 6.2,
        toDist: 5.5,
        yaw: -14,
        fromPitch: 24,
        toPitch: 14,
        fov: 46,
      }),
      zone: "mine",
      look: "lantern-night",
      note: "High mine angle showing the exact rook rhythm: walk forward, stop dead, snap 90 degrees right, walk again.",
      stage: (t, { p }) => {
        const leg1 = clamp01(p / 0.35);
        const leg2 = clamp01((p - 0.65) / 0.35);
        const turned = t >= Math.max(0.75, wTurn);
        const moving = p < 0.35 || p > 0.65;
        const dist = leg1 * 0.9 + leg2 * 1.1;
        return (
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            torch
            position={on(PLACE.mine, leg2 * 1.1, 0.04, 0.7 + leg1 * 0.9)}
            rotationY={turned ? Math.PI / 2 : 0}
            animation={moving ? "walk" : "idle"}
            animDistance={moving ? dist : undefined}
            face="uneasy"
            time={t}
          />
        );
      },
    },
    {
      cue: "2.sorry",
      subjects: [playerSub("leo"), playerSub("f1")],
      ...cam.push({
        on: on(PLACE.path, 0, 0.98, 0.8),
        dist: 6.8,
        to: 6.0,
        yaw: -18,
        pitch: 9,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Leo pauses apologetically on the path as '<Leo> sorry guys' types into server chat.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={on(PLACE.path, -0.62, 0.02, 0.8)}
            rotationY={0.35}
            animation="shrug"
            face="sad"
            time={t}
          />
          <ServerPlayer
            key="f1"
            role="friendB"
            position={on(PLACE.path, 0.65, 0.02, 0.85)}
            rotationY={-0.4}
            animation="talk"
            face="uneasy"
            time={t}
          />
          <ServerChatBox
            lines={[{ sender: "Leo", text: "sorry guys", color: "#cfe8ff" }]}
            typing={clamp01(t / Math.max(0.6, wSorry + 0.45))}
            position={on(PLACE.path, 0, 2.48, 0.8)}
            scale={0.88}
          />
        </>
      ),
    },
    {
      cue: "2.mock",
      subjects: [playerSub("leo"), playerSub("rex"), playerSub("b2")],
      ...cam.orbit({
        on: on(PLACE.path, 0, 0.96, 1.5),
        dist: 7.4,
        distTo: 6.6,
        yaw: 24,
        yawTo: 8,
        pitch: 10,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Two bullies laugh behind Leo at the corner intersection.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={on(PLACE.path, -0.75, 0.02, 1.65)}
            rotationY={0.2}
            animation="cower"
            face="sad"
            time={t}
          />
          <ServerPlayer
            key="rex"
            role="bully"
            nameTag="Rex"
            position={on(PLACE.path, 0.15, 0.02, 1.35)}
            rotationY={-0.35}
            animation="laugh"
            face="smug"
            time={t}
          />
          <ServerPlayer
            key="b2"
            role="griefer"
            position={on(PLACE.path, 0.82, 0.02, 1.55)}
            rotationY={-0.5}
            animation="laugh"
            face="laugh"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "3.night",
      subjects: [playerSub("rex")],
      grade: "warm-sunset",
      ...cam.truck({
        on: on(PLACE.path, 0, 0.95, 2.2),
        by: [0, 0, 2.0],
        dist: 5.8,
        yaw: -20,
        pitch: 11,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-golden",
      note: "At dusk, Rex sprints ahead down the straight cobblestone road with a smug grin.",
      stage: (t, { p }) => {
        const run = ease(p) * 2.0;
        return (
          <ServerPlayer
            key="rex"
            role="bully"
            nameTag="Rex"
            position={on(PLACE.path, 0, 0.02, 2.2 + run)}
            rotationY={0}
            animation="run"
            animDistance={run}
            face="smug"
            time={t}
          />
        );
      },
    },
    {
      cue: "3.dig",
      subjects: [playerSub("rex"), { key: "pit", center: [0, 0.25, 0], size: [1.15, 0.45, 1.15] }],
      ...cam.push({
        on: on(PLACE.path, 0.25, 0.85, 5.55),
        dist: 7.6,
        to: 6.8,
        yaw: 18,
        pitch: 15,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-night",
      note: "Rex finishes digging a wide glowing obsidian-and-lava trench straight across Leo's cobblestone path.",
      stage: (t) => {
        const show = 0.85 + 0.15 * ease(ramp(t, 0, Math.max(0.4, wLava)));
        return (
          <>
            <group key="pit" position={on(PLACE.path, 0, 0, 6.0)} scale={show}>
              <ObsidianLavaPit size={2.0} />
            </group>
            <ServerPlayer
              key="rex"
              role="bully"
              nameTag="Rex"
              position={on(PLACE.path, 0.72, 0.02, 4.9)}
              rotationY={-0.35}
              animation="laugh"
              face="smug"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "3.march",
      subjects: [playerSub("leo"), { key: "pit", center: [0, 0.25, 0], size: [1.15, 0.45, 1.15] }],
      ...cam.truck({
        on: on(PLACE.path, -0.05, 0.88, 4.5),
        by: [0, 0, 1.1],
        dist: 7.6,
        yaw: -14,
        pitch: 13,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-night",
      note: "Tension tracking shot: Leo walks straight forward down the cobble line right toward the glowing lava trench.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.4;
        return (
          <>
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -0.18, 0.02, 3.2 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="uneasy"
              time={t}
            />
            <group key="pit" position={on(PLACE.path, 0, 0, 6.0)}>
              <ObsidianLavaPit size={2.0} />
            </group>
          </>
        );
      },
    },
  ],
});
