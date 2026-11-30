import {
  Block,
  HingedCabinDoor,
  LeoPlayer,
  OpenBookPage,
  OpeningChest,
  PLACE,
  RailsBackgroundLife,
  ServerCrowd,
  ServerPlayer,
  WritableBook,
  cam,
  chestPickupPose,
  clamp01,
  ease,
  irlOneHandPose,
  on,
  playerSub,
  propSub,
  storyScene,
  timing,
  travel,
  turnAngle,
} from "./kit";

/** Animated Gaming Mouse on the right side of the desk (`+0.28`) that slides when Leo's left hand moves it! */
function DeskGamingMouse({ slide = 0 }: { slide?: number }) {
  return (
    <Block
      position={on(PLACE.irl, 0.28 + slide * 0.08, 0.664, 0.54)}
      size={[0.1, 0.036, 0.15]}
      color="#2e3544"
      emissive="#ff6b4a"
      emissiveIntensity={0.6}
    />
  );
}

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Behind the Monitor: The Arm Cast Reveal & Midnight Cabin Discovery",
  shots: [
    // 4.desk (2.23s -> split at 1.12s: Front-facing IRL bedroom reveal -> Push-in past glowing monitor!)
    {
      cue: "4.desk",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0, 1.05, -0.2),
        dist: 6.2,
        distTo: 5.0,
        fromYaw: -26,
        toYaw: 20,
        pitch: 16,
        fov: 46,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "Golden-hour IRL bedroom reveal facing Leo directly across his desk — seeing his face, monitor glow, keyboard, and white cast!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0, 0, -0.28)}
            rotationY={turnAngle(-0.14, 0.14, p)}
            pose={irlOneHandPose(0, Math.abs(Math.sin(t * 7)) * 0.6)}
            face="sad"
            time={t}
          />
          <DeskGamingMouse />
        </>
      ),
    },
    {
      cue: "4.desk",
      cut: 1.12,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.05, 1.05, -0.22),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 24,
        toYaw: -16,
        pitch: 15,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "Closer reverse front angle across the desk onto Leo staring quietly at the disconnect screen.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0, 0, -0.28)}
            rotationY={turnAngle(0.18, -0.15, p)}
            pose={irlOneHandPose(0.25 * Math.sin(p * Math.PI), 0.4 * Math.sin(t * 6))}
            face="sad"
            time={t}
          />
          <DeskGamingMouse />
        </>
      ),
    },

    // 4.cast (2.20s -> split at 1.10s: Dolly-zoom onto the heavy white plaster cast -> Leo glances down at his sling!)
    {
      cue: "4.cast",
      subjects: [playerSub("leo")],
      ...cam.dollyZoom({
        on: on(PLACE.irl, 0.06, 1.04, -0.24),
        dist: 4.8,
        to: 3.7,
        fov: 38,
        yaw: 18,
        pitch: 15,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "Emotional dolly-zoom revealing Leo's right arm immobilized inside a thick white plaster cast and blue medical sling!",
      stage: (t, { p }) => (
        <>
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0, 0, -0.28)}
            rotationY={turnAngle(-0.12, 0.22, p)}
            pose={irlOneHandPose(0.2 * ease(p), 0)}
            face="sad"
            time={t}
          />
          <DeskGamingMouse />
        </>
      ),
    },
    {
      cue: "4.cast",
      cut: 1.1,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.05, 1.04, -0.22),
        dist: 4.6,
        distTo: 3.8,
        fromYaw: -22,
        toYaw: 18,
        pitch: 16,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "Leo glances down at his cast-wrapped right arm, then back toward his keyboard with determination.",
      stage: (t, { p }) => (
        <>
          <LeoPlayer
            key="leo"
            withCast
            position={on(PLACE.irl, 0, 0, -0.28)}
            rotationY={turnAngle(0.2, -0.15, p)}
            pose={irlOneHandPose(0, Math.abs(Math.sin(t * 7)) * 0.5)}
            face="worried"
            time={t}
          />
          <DeskGamingMouse />
        </>
      ),
    },

    // 4.key (1.97s) — High 3/4-front desk angle: Leo's left fingers press down on the glowing green [W] key!
    {
      cue: "4.key",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, -0.06, 1.02, -0.18),
        dist: 4.7,
        distTo: 3.8,
        fromYaw: -28,
        toYaw: 14,
        pitch: 19,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "High 3/4-front angle clearly showing Leo's working left hand pressing the glowing green [W] key to walk straight!",
      stage: (t, { p }) => {
        const tap = Math.abs(Math.sin(t * 9));
        return (
          <>
            <LeoPlayer
              key="leo"
              withCast
              position={on(PLACE.irl, 0, 0, -0.28)}
              rotationY={turnAngle(-0.1, 0.12, p)}
              pose={irlOneHandPose(0, tap)}
              face="brave"
              time={t}
            />
            <DeskGamingMouse />
          </>
        );
      },
    },

    // 4.mouse (2.10s -> split at 1.05s: Left hand physically lifts off [W] & arcs across desk to grab Mouse -> Flashback snap!)
    {
      cue: "4.mouse",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.04, 1.02, -0.18),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: 10,
        toYaw: 28,
        pitch: 19,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "REAL PHYSICAL ACTING: Leo lifts his single working left hand off [W], reaches ACROSS his body to grab the mouse, and slides it!",
      stage: (t, { p }) => {
        const reach = ease(clamp01(p * 1.55));
        const slideMouse = p > 0.55 ? Math.sin(((p - 0.55) / 0.45) * Math.PI) : 0;
        return (
          <>
            <LeoPlayer
              key="leo"
              withCast
              position={on(PLACE.irl, 0, 0, -0.28)}
              rotationY={turnAngle(0, 0.18, p)}
              pose={irlOneHandPose(reach, 0)}
              face="worried"
              time={t}
            />
            <DeskGamingMouse slide={slideMouse} />
          </>
        );
      },
    },
    {
      cue: "4.mouse",
      cut: 1.05,
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, 1.5),
        to: on(PLACE.path, 2.5, 0, 1.5),
        sideDist: 3.51,
        side: 1,
        lead: 3.86,
        height: 1.75,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      note: "Instant realization cut back to the sunlit SMP corner showing WHY Leo had to stop for 3 seconds at every turn!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, 1.5), on(PLACE.path, 2.5, 0, 1.5), p);
        return (
          <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="smile" time={t} />
        );
      },
    },

    // 4.wish (1.80s) — Warm heartfelt bedroom tracking shot as Leo steps out from his desk looking toward the window
    {
      cue: "4.wish",
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.irl, -1.2, 0, 1.15),
        to: on(PLACE.irl, 0.35, 0, 1.45),
        sideDist: 3.12,
        side: 1,
        lead: 3.43,
        height: 1.65,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      note: "Warm golden front-3/4 tracking shot as Leo walks across his bedroom wearing his arm cast.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.irl, -1.2, 0, 1.15), on(PLACE.irl, 0.35, 0, 1.45), p);
        return (
          <LeoPlayer key="leo" withCast position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} face="sad" time={t} />
        );
      },
    },

    // 5.cabin (2.43s -> split at 1.22s: Hinged cabin door swings open as Owner enters -> Crane reveal of 1-block corridor!)
    {
      cue: "5.cabin",
      subjects: [playerSub("owner")],
      ...cam.track({
        from: on(PLACE.cabin, 0, 0, 2.4),
        to: on(PLACE.cabin, 0, 0, -0.4),
        sideDist: 3.77,
        side: -1,
        lead: 4.15,
        height: 1.8,
        fov: 45,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Moonlit cabin: the Server Owner pushes open Leo's hinged oak door and walks down the narrow 1-block runner!",
      stage: (t, { p }) => {
        const doorOpen = ease(clamp01(p * 2.2));
        const w = travel(on(PLACE.cabin, 0, 0, 2.4), on(PLACE.cabin, 0, 0, -0.4), p);
        return (
          <>
            <HingedCabinDoor position={on(PLACE.cabin, 0, 0, 2.95)} rotationY={0} open={doorOpen} />
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} headYaw={Math.sin(t * 5) * 0.32} face="wow" time={t} />
          </>
        );
      },
    },
    {
      cue: "5.cabin",
      cut: 1.22,
      subjects: [playerSub("owner")],
      ...cam.streetOverview({
        from: on(PLACE.cabin, -2.0, 0, 5.4),
        to: on(PLACE.cabin, 2.0, 0, 4.4),
        on: on(PLACE.cabin, 0, 1.0, -3.2),
        onTo: on(PLACE.cabin, 0, 1.0, -1.2),
        height: 4.4,
        fov: 48,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Overhead crane revealing Leo's entire house is built as a single straight 1-block corridor so he never has to turn!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.cabin, 0, 0, -3.6), on(PLACE.cabin, 0, 0, -1.2), p);
        return (
          <>
            <OpeningChest position={on(PLACE.cabin, 0.32, 0, -4.9)} open={0} />
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.35} headYaw={Math.sin(t * 6) * 0.35} face="wow" time={t} />
          </>
        );
      },
    },

    // 5.chest (2.57s -> split at 1.28s: Owner KNEELS & swings chest lid open -> Lifts WritableBook IN HIS HAND!)
    {
      cue: "5.chest",
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, -0.15, 0.88, -4.6),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: -26,
        toYaw: 20,
        pitch: 13,
        fov: 44,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "REAL CONTACT: Server Owner kneels down right beside the wooden chest and swings its lid open with his hand!",
      stage: (t, { p }) => {
        const kneelK = ease(clamp01(p * 1.55));
        const lidOpen = ease(clamp01((p - 0.22) * 1.8));
        return (
          <>
            <ServerPlayer
              key="owner"
              role="owner"
              nameTag="Owner"
              position={on(PLACE.cabin, -0.35, 0, -4.55)}
              rotationY={0.82}
              pose={chestPickupPose(kneelK * 0.8, false)}
              face="wow"
              time={t}
            />
            <OpeningChest position={on(PLACE.cabin, 0.28, 0, -4.85)} open={lidOpen} />
          </>
        );
      },
    },
    {
      cue: "5.chest",
      cut: 1.28,
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, -0.25, 0.96, -4.5),
        dist: 5.2,
        distTo: 4.2,
        fromYaw: 26,
        toYaw: -18,
        pitch: 10,
        fov: 44,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Owner reaches into the open chest and stands back up holding Leo's signed Book & Quill in his right hand!",
      stage: (t, { p }) => {
        const rise = 1 - ease(clamp01(p * 1.55));
        return (
          <>
            <OpeningChest position={on(PLACE.cabin, 0.28, 0, -4.85)} open={1} />
            <ServerPlayer
              key="owner"
              role="owner"
              nameTag="Owner"
              position={on(PLACE.cabin, -0.35, 0, -4.55)}
              rotationY={turnAngle(0.75, 0.15, p)}
              pose={rise > 0.08 ? chestPickupPose(rise * 0.8, true) : undefined}
              animation="hold"
              face="wow"
              time={t}
            >
              <WritableBook position={[0, 0, 0.14]} scale={0.75} />
            </ServerPlayer>
          </>
        );
      },
    },

    // 5.read (2.53s -> split at 1.26s: Owner flips open book in his hands -> Snap dolly-zoom onto stunned eyes!)
    {
      cue: "5.read",
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, 0, 1.0, -3.8),
        dist: 4.8,
        distTo: 3.9,
        fromYaw: -26,
        toYaw: 18,
        pitch: 9,
        fov: 44,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Complete silence: the Owner holds Leo's signed book open in his hands under the warm lantern light.",
      stage: (t, { p }) => (
        <ServerPlayer
          key="owner"
          role="owner"
          nameTag="Owner"
          position={on(PLACE.cabin, 0, 0, -3.8)}
          rotationY={turnAngle(-0.18, 0.18, p)}
          animation="hold"
          face="wow"
          time={t}
        >
          <WritableBook position={[-0.14, 0.04, 0.18]} scale={0.82} />
        </ServerPlayer>
      ),
    },
    {
      cue: "5.read",
      cut: 1.26,
      subjects: [playerSub("owner")],
      ...cam.dollyZoom({
        on: on(PLACE.cabin, 0, 0.98, -3.8),
        dist: 4.8,
        to: 3.7,
        fov: 38,
        yaw: 18,
        pitch: 7,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Tight vertigo dolly-zoom onto the Server Owner's stunned, heartbroken eyes as he freezes completely!",
      stage: (t, { p }) => (
        <ServerPlayer
          key="owner"
          role="owner"
          nameTag="Owner"
          badge="!"
          badgePopStart={0.04}
          position={on(PLACE.cabin, 0, 0, -3.8)}
          rotationY={turnAngle(-0.1, 0.24, p)}
          animation="ache"
          face="sad"
          time={t}
        />
      ),
    },

    // 5.note (2.20s) — 3D OpenBookPage reveal beside the emotional Server Owner!
    {
      cue: "5.note",
      subjects: [propSub("book", [1.1, 1.3, 0.3], 1.15), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, -0.1, 1.06, -3.4),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -20,
        toYaw: 18,
        pitch: 9,
        fov: 46,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Sweeping reveal of Leo's handwritten 3D book page ('Right arm in cast. Must stop to turn.') beside the emotional Owner.",
      stage: (t, { p }) => (
        <>
          <group key="book" position={on(PLACE.cabin, 0.45, 0, -3.3)} rotation={[0, -0.22 + ease(p) * 0.22, 0]}>
            <OpenBookPage
              position={[0, 1.15, 0]}
              header="Leo's Note"
              lines={["Right arm in cast.", "Must stop to turn.", "Sorry I'm slow."]}
              scale={0.84}
            />
          </group>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.cabin, -0.68, 0, -3.5)} rotationY={0.25 + ease(p) * 0.2} animation="talk" face="sad" time={t} />
        </>
      ),
    },

    // 5.ping (2.23s) — Owner bursts out onto the golden plaza firing an urgent server-wide chat alert!
    {
      cue: "5.ping",
      subjects: [playerSub("owner")],
      ...cam.track({
        from: on(PLACE.rails, -1.8, 0, 1.5),
        to: on(PLACE.rails, 1.4, 0, 1.5),
        sideDist: 3.77,
        side: 1,
        lead: 4.15,
        height: 1.8,
        fov: 45,
      }),
      zone: "rails",
      look: "overworld-golden",
      hud: {
        chat: [{ sender: "Owner", text: "@everyone Bring ALL your GOLD to Leo's cabin NOW!", color: "#ffd84d" }],
      },
      note: "High-energy front-3/4 tracking shot as the Server Owner sprints out raising a golden torch and pinging everyone online!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, -1.8, 0, 1.5), on(PLACE.rails, 1.4, 0, 1.5), p);
        return (
          <>
            <ServerPlayer key="owner" role="owner" nameTag="Owner" badge="!" torch position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance * 1.4} face="brave" time={t} />
            <RailsBackgroundLife t={t} />
          </>
        );
      },
    },

    // 5.rally (2.67s -> split at 1.34s: Players sprinting in carrying gold blocks -> Stacking gleaming gold pile!)
    {
      cue: "5.rally",
      subjects: [playerSub("owner"), playerSub("kai")],
      ...cam.streetOverview({
        from: on(PLACE.rails, -2.0, 0, 9.0),
        to: on(PLACE.rails, 2.0, 0, 8.0),
        on: on(PLACE.rails, 0, 1.0, 1.8),
        height: 4.4,
        fov: 48,
      }),
      zone: "rails",
      look: "overworld-golden",
      note: "Front-facing crane as SMP players sprint toward spawn carrying gleaming gold blocks overhead!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.rails, -0.78, 0, 0.4), on(PLACE.rails, -0.78, 0, 2.2), p);
        const b = travel(on(PLACE.rails, 0.78, 0, 0.4), on(PLACE.rails, 0.78, 0, 2.2), p);
        return (
          <>
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance * 1.35} face="grin" time={t}>
              <Block position={[0, 0, 0.16]} size={[0.3, 0.3, 0.3]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.5} />
            </ServerPlayer>
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance * 1.35} face="grin" time={t}>
              <Block position={[0, 0, 0.16]} size={[0.3, 0.3, 0.3]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.5} />
            </ServerPlayer>
            <ServerCrowd
              members={[
                { role: "friendB", position: on(PLACE.rails, -2.2, 0, -0.8), rotationY: 0, animation: "cheer" },
                { role: "friendC", position: on(PLACE.rails, -0.8, 0, -1.1), rotationY: 0, animation: "cheer" },
                { role: "bully", position: on(PLACE.rails, 0.8, 0, -1.1), rotationY: 0, animation: "wave" },
                { role: "mom", position: on(PLACE.rails, 2.2, 0, -0.8), rotationY: 0, animation: "cheer" },
              ]}
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "5.rally",
      cut: 1.34,
      subjects: [playerSub("owner"), playerSub("rex")],
      ...cam.sweep({
        on: on(PLACE.rails, 0, 0.98, 1.4),
        dist: 7.4,
        distTo: 6.2,
        fromYaw: -26,
        toYaw: 20,
        pitch: 10,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-golden",
      note: "Even repentant Rex runs up placing his own gold block onto the growing gleaming stack!",
      stage: (t, { p }) => {
        const place = ease(clamp01(p * 1.6));
        return (
          <>
            <Block position={on(PLACE.rails, 0, 0.25, 1.5)} size={[0.52, 0.5, 0.52]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.45} />
            <Block position={on(PLACE.rails, 0, 0.72 + (1 - place) * 0.35, 1.5)} size={[0.46, 0.46, 0.46]} color="#ffe066" emissive="#ffb81c" emissiveIntensity={0.55} />
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -0.82, 0, 1.4)} rotationY={0.35} animation="cheer" face="grin" time={t} />
            <ServerPlayer key="rex" role="bully" nameTag="Rex" position={on(PLACE.rails, 0.82, 0, 1.4)} rotationY={-0.45} pose={chestPickupPose((1 - place) * 0.55, true)} face="smile" time={t} />
          </>
        );
      },
    },
  ],
});
