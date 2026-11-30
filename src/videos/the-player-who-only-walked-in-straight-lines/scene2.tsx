import {
  Bits,
  Block,
  LeoPlayer,
  ObsidianLavaPit,
  OpeningChest,
  PLACE,
  ServerChatBox,
  ServerPlayer,
  cam,
  clamp01,
  ease,
  on,
  playerSub,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const wFell = wordAt("3.burn", "fell");
const wQuit = wordAt("3.quit", "logged");
const wCast = wordAt("4.cast", "cast");
const wLet = wordAt("4.reach", "let");
const wMouse = wordAt("4.mouse", "mouse");
const wBook = wordAt("5.chest", "book");
const wOpened = wordAt("5.read", "opened");

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Cast Behind the Monitor",
  shots: [
    {
      cue: "3.late",
      subjects: [playerSub("leo")],
      ...cam.front({
        actor: on(PLACE.path, 0, 0.02, 4.9),
        facing: 0,
        height: 0.95,
        dist: 4.6,
        to: 3.9,
        side: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "path",
      look: "overworld-night",
      note: "Close front shot: orange lava light reflects across Leo's face as he freezes unable to turn away in time.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            badge="!"
            badgePopStart={0.08}
            position={on(PLACE.path, 0, 0.02, 4.9)}
            rotationY={0}
            animation="panic"
            face="fear"
            time={t}
          />
          <ObsidianLavaPit position={on(PLACE.path, 0, 0, 6.6)} size={2.2} />
        </>
      ),
    },
    {
      cue: "3.burn",
      subjects: [playerSub("leo"), playerSub("rex")],
      ...cam.push({
        on: on(PLACE.path, 0.35, 0.92, 5.7),
        dist: 7.4,
        to: 6.5,
        yaw: -20,
        pitch: 14,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-night",
      note: "Leo collapses into the glowing lava basin as his iron armor bits scatter and Rex watches beside the rim.",
      stage: (t) => {
        const sink = ease(ramp(t, Math.max(0.05, wFell - 0.1), wFell + 0.55));
        return (
          <>
            <ObsidianLavaPit position={on(PLACE.path, 0, 0, 6.0)} size={2.1} />
            <LeoPlayer
              key="leo"
              nameTag="Leo"
              position={on(PLACE.path, -0.08, 0.24 - sink * 0.16, 5.95)}
              rotationY={0.15 + sink * 0.25}
              animation={sink > 0.35 ? "collapse" : "ache"}
              face="ouch"
              time={t}
            />
            <Bits position={on(PLACE.path, 0, 0.95, 5.95)} t={Math.max(0, t - 0.15)} color="#dce4ee" count={14} power={2.0} />
            <ServerPlayer
              key="rex"
              role="bully"
              nameTag="Rex"
              position={on(PLACE.path, 0.85, 0.02, 5.15)}
              rotationY={-0.45}
              animation="scared"
              face="uneasy"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "3.chat2",
      subjects: [playerSub("leo")],
      ...cam.push({
        on: on(PLACE.path, 0, 0.98, 2.2),
        dist: 5.8,
        to: 5.0,
        yaw: 16,
        pitch: 9,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-night",
      note: "Respawned with empty hands on the dark path, Leo types 'sorry I am too slow' in chat.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            tears={0.8}
            position={on(PLACE.path, 0, 0.02, 2.2)}
            rotationY={0}
            animation="cower"
            face="sad"
            headPitch={0.22}
            time={t}
          />
          <ServerChatBox
            lines={[{ sender: "Leo", text: "sorry I am too slow", color: "#cfe8ff" }]}
            typing={clamp01(t / 1.1)}
            position={on(PLACE.path, 0, 2.48, 2.2)}
            scale={0.86}
          />
        </>
      ),
    },
    {
      cue: "3.quit",
      subjects: [{ key: "chat", center: [0, 0, 0], size: [2.1, 0.45, 0.1] }, playerSub("rex")],
      ...cam.push({
        on: on(PLACE.path, 0.25, 1.15, 2.4),
        dist: 6.8,
        to: 6.0,
        yaw: -14,
        pitch: 10,
        fov: 46,
      }),
      zone: "path",
      look: "overworld-night",
      note: "Leo vanishes as yellow system text pops in announcing 'Leo left the game' while Rex turns away guilty.",
      stage: (t, { p }) => {
        const gone = t >= Math.max(0.35, wQuit);
        const popScale = 0.84 + 0.16 * ease(p);
        return (
          <>
            {!gone ? (
              <LeoPlayer
                position={on(PLACE.path, -0.45, 0.02, 2.4)}
                rotationY={0}
                animation="cower"
                face="sad"
                time={t}
              />
            ) : null}
            <ServerPlayer
              key="rex"
              role="bully"
              nameTag="Rex"
              position={on(PLACE.path, 0.65, 0.02, 2.4)}
              rotationY={-0.35 + ease(p) * 0.35}
              animation="shrug"
              face="sad"
              headPitch={0.18}
              time={t}
            />
            <group key="chat" position={on(PLACE.path, 0.1, 2.35, 2.4)} scale={popScale}>
              <ServerChatBox
                lines={[{ text: "Leo left the game", color: "#ffeb5c" }]}
                scale={0.92}
              />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.desk",
      subjects: [playerSub("leo")],
      ...cam.crane({
        on: on(PLACE.irl, 0.1, 0.95, -0.25),
        dist: 5.8,
        toDist: 5.0,
        yaw: -26,
        fromPitch: 18,
        toPitch: 10,
        fov: 45,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Camera reveal into Leo's quiet 9:42 PM bedroom as he turns slightly beside his glowing monitor.",
      stage: (t, { p }) => (
        <LeoPlayer
          key="leo"
          withCast
          position={on(PLACE.irl, 0.18, 0, -0.22)}
          rotationY={-0.25 + ease(p) * 0.28}
          animation="talk"
          face="sad"
          headPitch={0.15}
          time={t}
        />
      ),
    },
    {
      cue: "4.cast",
      subjects: [playerSub("leo")],
      ...cam.front({
        actor: on(PLACE.irl, 0.18, 0, -0.22),
        facing: 0,
        height: 0.92,
        dist: 4.5,
        to: 3.8,
        side: 24,
        pitch: 8,
        fov: 43,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Emotional close-up camera reveal: Leo's entire right forearm sits wrapped inside a thick white plaster cast and blue sling.",
      stage: (t, { p }) => (
        <LeoPlayer
          key="leo"
          withCast
          position={on(PLACE.irl, 0.18, 0, -0.22)}
          rotationY={-0.1 + ease(p) * 0.2}
          animation="shrug"
          face={t >= wCast ? "sad" : "uneasy"}
          headPitch={0.16}
          time={t}
        />
      ),
    },
    {
      cue: "4.one",
      subjects: [playerSub("leo")],
      ...cam.orbit({
        on: on(PLACE.irl, -0.05, 0.92, -0.35),
        dist: 5.4,
        distTo: 4.7,
        yaw: -28,
        yawTo: -6,
        pitch: 12,
        fov: 45,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Front-side orbit showing Leo beside his desk working the entire game with one free left hand.",
      stage: (t, { p }) => (
        <LeoPlayer
          key="leo"
          withCast
          position={on(PLACE.irl, 0.18, 0, -0.22)}
          rotationY={-0.3 + ease(p) * 0.25}
          animation="reach"
          face="uneasy"
          time={t}
        />
      ),
    },
    {
      cue: "4.key",
      subjects: [playerSub("leo")],
      ...cam.push({
        on: on(PLACE.irl, -0.05, 0.9, -0.3),
        dist: 5.0,
        to: 4.3,
        yaw: 24,
        pitch: 13,
        fov: 44,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Leo leans toward the keyboard pressing his left fingers onto the glowing green W key.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0.16, 0, -0.22)}
            rotationY={-0.35 + ease(p) * 0.2}
            animation="reach"
            face="brave"
            headPitch={0.2}
            time={t}
          />
          <Block
            position={on(PLACE.irl, -1.55, 0.85, -0.52)}
            size={[0.11, 0.04, 0.11]}
            color="#42ff7b"
            emissive="#42ff7b"
            emissiveIntensity={1.5 + Math.sin(t * 8) * 0.4}
          />
        </>
      ),
    },
    {
      cue: "4.reach",
      subjects: [playerSub("leo")],
      ...cam.push({
        on: on(PLACE.irl, 0.1, 0.92, -0.22),
        dist: 5.0,
        to: 4.3,
        yaw: -24,
        pitch: 12,
        fov: 44,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Visual proof of the 3-second freeze: Leo lifts his left hand completely off the keyboard to switch.",
      stage: (t) => {
        const lift = ease(ramp(t, Math.max(0.05, wLet - 0.15), wLet + 0.5));
        return (
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0.16 + lift * 0.14, 0, -0.22)}
            rotationY={-0.38 + lift * 0.25}
            animation="reach"
            face="uneasy"
            headPitch={0.2}
            time={t}
          />
        );
      },
    },
    {
      cue: "4.mouse",
      subjects: [playerSub("leo")],
      ...cam.orbit({
        on: on(PLACE.irl, 0.15, 0.9, -0.22),
        dist: 5.0,
        distTo: 4.3,
        yaw: 18,
        yawTo: 36,
        pitch: 12,
        fov: 44,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Leo pivots that same left hand across the desk onto his mouse just to turn his camera.",
      stage: (t) => {
        const slide = ease(ramp(t, 0, Math.max(0.55, wMouse + 0.25)));
        return (
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0.18 + slide * 0.16, 0, -0.2)}
            rotationY={-0.14 - slide * 0.22}
            animation="reach"
            face="uneasy"
            headPitch={0.2}
            time={t}
          />
        );
      },
    },
    {
      cue: "4.wish",
      subjects: [playerSub("leo")],
      ...cam.front({
        actor: on(PLACE.irl, 0.22, 0, -0.2),
        facing: 0.05,
        height: 0.94,
        dist: 4.6,
        to: 3.9,
        side: -24,
        pitch: 7,
        fov: 43,
      }),
      zone: "irl",
      look: "lantern-night",
      note: "Held beat emotional close-up on Leo glancing wistfully toward the glowing SMP monitor wishing he could keep up.",
      stage: (t, { p }) => (
        <LeoPlayer
          key="leo"
          withCast
          tears={0.45}
          position={on(PLACE.irl, 0.22, 0, -0.2)}
          rotationY={0.02 + ease(p) * 0.18}
          animation="talk"
          face="sad"
          headYaw={-0.2 + Math.sin(t * 2.5) * 0.08}
          time={t}
        />
      ),
    },
    {
      cue: "5.cabin",
      subjects: [playerSub("owner")],
      ...cam.truck({
        on: on(PLACE.cabin, 0, 0.98, -3.8),
        by: [0, 0, 2.0],
        dist: 6.2,
        yaw: -14,
        pitch: 13,
        fov: 46,
      }),
      zone: "cabin",
      look: "lantern-night",
      note: "Front-3/4 tracking shot as the crowned Server Owner walks down Leo's torch-lit straight oak cabin.",
      stage: (t, { p }) => {
        const w = ease(p) * 2.0;
        return (
          <ServerPlayer
            key="owner"
            role="owner"
            nameTag="Owner"
            crown
            torch
            position={on(PLACE.cabin, 0, 0.06, -3.8 + w)}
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
      cue: "5.hall",
      subjects: [playerSub("owner")],
      ...cam.crane({
        on: on(PLACE.cabin, 0, 1.0, -2.6),
        dist: 6.6,
        toDist: 5.8,
        yaw: 16,
        fromPitch: 24,
        toPitch: 13,
        fov: 46,
      }),
      zone: "cabin",
      look: "lantern-night",
      note: "Camera reveal down the straight oak corridor as the Owner turns taking in every narrow straight hall.",
      stage: (t, { p }) => (
        <ServerPlayer
          key="owner"
          role="owner"
          nameTag="Owner"
          crown
          position={on(PLACE.cabin, 0, 0.06, -2.6)}
          rotationY={-0.25 + ease(p) * 0.5}
          animation="lookAround"
          face="wow"
          time={t}
        />
      ),
    },
    {
      cue: "5.chest",
      subjects: [{ key: "chest", center: [0, 0.45, 0], size: [0.9, 0.85, 0.9] }, playerSub("owner")],
      ...cam.push({
        on: on(PLACE.cabin, -0.2, 0.85, -5.5),
        dist: 6.4,
        to: 5.6,
        yaw: 16,
        pitch: 13,
        fov: 46,
      }),
      zone: "cabin",
      look: "lantern-night",
      note: "At the end of the straight hall, the Owner opens a wooden chest revealing a single glowing Book & Quill.",
      stage: (t) => {
        const open = ease(ramp(t, 0.1, Math.max(0.65, wBook + 0.25)));
        return (
          <>
            <OpeningChest
              key="chest"
              position={on(PLACE.cabin, 0.25, 0.06, -5.75)}
              open={open}
              contents="book"
            />
            <ServerPlayer
              key="owner"
              role="owner"
              nameTag="Owner"
              crown
              position={on(PLACE.cabin, -0.68, 0.06, -5.35)}
              rotationY={0.5}
              animation="reach"
              face="wow"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "5.read",
      subjects: [playerSub("owner")],
      ...cam.front({
        actor: on(PLACE.cabin, 0, 0.06, -4.6),
        facing: 0,
        height: 0.95,
        dist: 4.5,
        to: 3.8,
        side: -16,
        pitch: 7,
        fov: 43,
      }),
      zone: "cabin",
      look: "lantern-night",
      note: "Held beat in complete musical silence: close push on the Server Owner freezing as he reads Leo's signed page.",
      stage: (t, { p }) => (
        <ServerPlayer
          key="owner"
          role="owner"
          nameTag="Owner"
          crown
          badge="!"
          badgePopStart={Math.max(0.15, wOpened)}
          position={on(PLACE.cabin, 0, 0.06, -4.6)}
          rotationY={-0.1 + ease(p) * 0.2}
          animation="hold"
          face="sad"
          headPitch={0.18}
          time={t}
        />
      ),
    },
  ],
});
