import {
  Block,
  LeoPlayer,
  OpenBookPage,
  OpeningChest,
  PLACE,
  ServerCrowd,
  ServerPlayer,
  WritableBook,
  cam,
  clamp01,
  ease,
  on,
  playerSub,
  propSub,
  storyScene,
  timing,
  travel,
} from "./kit";

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Sunlit Bedroom Cast Reveal & Server Owner Rally",
  shots: [
    // 4.desk (2.50s -> split at 1.25s: Wide golden bedroom sweep -> Closer desk push!)
    {
      cue: "4.desk",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.15, 1.05, -0.25),
        dist: 6.2,
        distTo: 5.0,
        fromYaw: 32,
        toYaw: -18,
        pitch: 12,
        fov: 46,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { banner: { text: "BEHIND HIS MONITOR...", color: "#ffd84d" } },
      note: "Bright golden-hour bedroom reveal: sweeping around Leo standing beside his glowing RGB gaming desk.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" withCast position={on(PLACE.irl, 0.15, 0, -0.25)} rotationY={-0.65 + ease(p) * 0.35} animation="ache" face="sad" time={t} />
      ),
    },
    {
      cue: "4.desk",
      cut: 1.25,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.15, 1.02, -0.25),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -24,
        toYaw: 22,
        pitch: 8,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { clock: "REAL LIFE · 5:42 PM" },
      note: "Reverse sweep across the sunlit bedroom framing both the SMP monitor and Leo.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" withCast position={on(PLACE.irl, 0.15, 0, -0.25)} rotationY={-0.35 + ease(p) * 0.4} animation="shrug" face="sad" time={t} />
      ),
    },

    // 4.cast (2.27s -> split at 1.15s: Plaster cast reveal -> Close punch-in on sling!)
    {
      cue: "4.cast",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.15, 0.98, -0.25),
        dist: 4.4,
        distTo: 3.5,
        fromYaw: 28,
        toYaw: -20,
        pitch: 6,
        fov: 42,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { stamp: { text: "BROKEN RIGHT ARM!", color: "#ff3b30", at: 0.14 } },
      note: "Emotional reveal of Leo's right arm wrapped inside a thick white plaster cast and blue medical sling!",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" withCast position={on(PLACE.irl, 0.15, 0, -0.25)} rotationY={-0.15 + ease(p) * 0.35} animation="ache" face="sad" time={t} />
      ),
    },
    {
      cue: "4.cast",
      cut: 1.15,
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, 0.15, 1.0, -0.25),
        dist: 3.9,
        distTo: 3.2,
        fromYaw: -22,
        toYaw: 18,
        pitch: 5,
        fov: 40,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { banner: { text: "PLAYING WITH ONE HAND!", color: "#52a8ff" } },
      note: "Tight front sweep keeping Leo's cast and determined expression crisp in golden window light.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" withCast position={on(PLACE.irl, 0.15, 0, -0.25)} rotationY={0.15 - ease(p) * 0.3} animation="lookAround" face="worried" time={t} />
      ),
    },

    // 4.key (1.83s) — Left hand reaches out to press the glowing green 'W' key!
    {
      cue: "4.key",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, -0.15, 0.98, -0.38),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: 34,
        toYaw: -18,
        pitch: 12,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { banner: { text: "LEFT HAND → HOLD [W] TO WALK", color: "#4ce87a" } },
      note: "52-degree sweep showing Leo reaching with his left hand to hold the glowing green W key on his keyboard.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" withCast position={on(PLACE.irl, 0.15, 0, -0.25)} rotationY={-0.85 + ease(p) * 0.25} animation="reach" face="neutral" time={t} />
      ),
    },

    // 4.mouse (2.10s -> split at 1.05s: Left hand shifts to mouse -> Cross-cut to in-game 90° snap!)
    {
      cue: "4.mouse",
      subjects: [playerSub("leo")],
      ...cam.sweep({
        on: on(PLACE.irl, -0.15, 0.98, -0.38),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: -24,
        toYaw: 24,
        pitch: 12,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { banner: { text: "RELEASE [W] → MOVE HAND TO MOUSE!", color: "#ffd84d" } },
      note: "Leo shifts his single working hand off the keyboard over to his mouse just to turn.",
      stage: (t, { p }) => (
        <LeoPlayer key="leo" withCast position={on(PLACE.irl, 0.15, 0, -0.25)} rotationY={-0.55 - ease(p) * 0.35} animation="point" face="worried" time={t} />
      ),
    },
    {
      cue: "4.mouse",
      cut: 1.05,
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.path, 0, 0, 1.5),
        to: on(PLACE.path, 2.2, 0, 1.5),
        sideDist: 5.4,
        side: 1,
        lead: 0.9,
        height: 1.75,
        fov: 45,
      }),
      zone: "path",
      look: "overworld-day",
      hud: { stamp: { text: "THAT'S WHY HE FROZE!", color: "#4ce87a", at: 0.08 } },
      note: "Flash-cut back to the sunlit SMP road showing why Leo had to stop for 3 seconds at every corner!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.path, 0, 0, 1.5), on(PLACE.path, 2.2, 0, 1.5), p);
        return (
          <LeoPlayer key="leo" nameTag="Leo" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="smile" time={t} />
        );
      },
    },

    // 4.wish (1.80s) — Warm heartfelt bedroom tracking shot as Leo steps forward
    {
      cue: "4.wish",
      subjects: [playerSub("leo")],
      ...cam.track({
        from: on(PLACE.irl, 0.15, 0, -0.25),
        to: on(PLACE.irl, 0.45, 0, 0.75),
        sideDist: 4.8,
        side: 1,
        lead: 0.8,
        height: 1.7,
        fov: 44,
      }),
      zone: "irl",
      look: "overworld-golden",
      hud: { banner: { text: "JUST WANTED TO PLAY WITH FRIENDS", color: "#ffd84d" } },
      note: "Warm golden tracking shot as Leo walks slowly across his bright bedroom.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.irl, 0.15, 0, -0.25), on(PLACE.irl, 0.45, 0, 0.75), p);
        return (
          <LeoPlayer key="leo" withCast position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="sad" time={t} />
        );
      },
    },

    // 5.cabin (2.43s -> split at 1.22s: Server Owner walks straight cabin hall -> High crane reveal!)
    {
      cue: "5.cabin",
      subjects: [playerSub("owner")],
      ...cam.track({
        from: on(PLACE.cabin, 0, 0, -2.4),
        to: on(PLACE.cabin, 0, 0, 1.2),
        sideDist: 5.8,
        side: 1,
        lead: 0.9,
        height: 1.9,
        fov: 45,
      }),
      zone: "cabin",
      look: "overworld-night",
      hud: { clock: "THAT NIGHT · LEO'S CABIN" },
      note: "Moonlit open-air cutaway tracking the Server Owner walking straight down Leo's 1-block-wide corridor.",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.cabin, 0, 0, -2.4), on(PLACE.cabin, 0, 0, 1.2), p);
        return (
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="wow" time={t} />
        );
      },
    },
    {
      cue: "5.cabin",
      cut: 1.22,
      subjects: [playerSub("owner")],
      ...cam.streetOverview({
        from: on(PLACE.cabin, -2.0, 0, 5.8),
        to: on(PLACE.cabin, 2.0, 0, 4.8),
        on: on(PLACE.cabin, 0, 1.0, -3.2),
        onTo: on(PLACE.cabin, 0, 1.0, -1.0),
        height: 4.4,
        fov: 48,
      }),
      zone: "cabin",
      look: "overworld-night",
      hud: { banner: { text: "EVEN HIS HOUSE WAS ONE STRAIGHT LINE!", color: "#52a8ff" } },
      note: "Overhead crane revealing Leo's entire cabin is built as one straight 1-block runner!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.cabin, 0, 0, -3.2), on(PLACE.cabin, 0, 0, -1.0), p);
        return (
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={w.position} rotationY={w.rotationY} animation="walk" animDistance={w.animDistance} face="wow" time={t} />
        );
      },
    },

    // 5.chest (2.57s -> split at 1.28s: Wooden chest opens -> Signed Book & Quill glows!)
    {
      cue: "5.chest",
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, -0.5, 1.02, -4.5),
        dist: 5.8,
        distTo: 4.7,
        fromYaw: -24,
        toYaw: 20,
        pitch: 12,
        fov: 45,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Owner reaches beside the wooden chest at the end of the corridor as its lid swings open.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.cabin, -0.5, 0, -4.5)} rotationY={0.8 - ease(p) * 0.35} animation="reach" face="wow" time={t} />
          <OpeningChest position={on(PLACE.cabin, 0.35, 0, -4.9)} open={ease(clamp01(p * 1.8))} />
        </>
      ),
    },
    {
      cue: "5.chest",
      cut: 1.28,
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, -0.45, 1.05, -4.5),
        dist: 5.4,
        distTo: 4.4,
        fromYaw: 24,
        toYaw: -18,
        pitch: 10,
        fov: 45,
      }),
      zone: "cabin",
      look: "overworld-night",
      hud: { banner: { text: "1 SIGNED BOOK & QUILL", color: "#ffd84d" } },
      note: "Glowing WritableBook rises above the open chest as the Owner picks it up.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.cabin, -0.45, 0, -4.5)} rotationY={0.4 + ease(p) * 0.3} animation="point" face="wow" time={t} />
          <OpeningChest position={on(PLACE.cabin, 0.35, 0, -4.9)} open={1} />
          <WritableBook position={on(PLACE.cabin, 0.35, 0.95 + ease(p) * 0.25, -4.9)} scale={1.15} />
        </>
      ),
    },

    // 5.read (2.53s -> split at 1.26s: Owner turns page in silence -> Emotional push onto shocked face!)
    {
      cue: "5.read",
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, 0, 1.05, -3.8),
        dist: 4.8,
        distTo: 3.8,
        fromYaw: -26,
        toYaw: 20,
        pitch: 8,
        fov: 44,
      }),
      zone: "cabin",
      look: "overworld-night",
      note: "Complete musical silence: Owner opens Leo's signed book in the lantern light.",
      stage: (t, { p }) => (
        <>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.cabin, 0, 0, -3.8)} rotationY={-0.2 + ease(p) * 0.4} animation="hold" face="wow" time={t} />
          <WritableBook position={on(PLACE.cabin, 0, 1.15, -3.25)} scale={1.1} />
        </>
      ),
    },
    {
      cue: "5.read",
      cut: 1.26,
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, 0, 0.96, -3.8),
        dist: 4.6,
        distTo: 3.8,
        fromYaw: 22,
        toYaw: -18,
        pitch: 7,
        fov: 44,
      }),
      zone: "cabin",
      look: "overworld-night",
      hud: { stamp: { text: "COMPLETELY FROZE.", color: "#ffd84d", at: 0.12 } },
      note: "Tight emotional sweep onto the Server Owner's stunned eyes.",
      stage: (t, { p }) => (
        <ServerPlayer key="owner" role="owner" nameTag="Owner" badge="!" badgePopStart={0.05} position={on(PLACE.cabin, 0, 0, -3.8)} rotationY={0.15 - ease(p) * 0.3} animation="ache" face="sad" time={t} />
      ),
    },

    // 5.note (2.20s) — 3D OpenBookPage + crisp HUD quote of Leo's handwritten note!
    {
      cue: "5.note",
      subjects: [propSub("book", [1.1, 1.3, 0.3], 1.15), playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.cabin, 0, 1.08, -3.4),
        dist: 7.8,
        distTo: 6.6,
        fromYaw: -20,
        toYaw: 18,
        pitch: 9,
        fov: 46,
      }),
      zone: "cabin",
      look: "overworld-night",
      hud: { banner: { text: "\"ONE ARM IN A CAST. MUST STOP TO TURN.\"", color: "#ffd84d" } },
      note: "Sweeping reveal of Leo's signed book page beside the emotional Server Owner.",
      stage: (t, { p }) => (
        <>
          <group key="book" position={on(PLACE.cabin, 0.45, 0, -3.3)} rotation={[0, -0.25 + ease(p) * 0.25, 0]}>
            <OpenBookPage
              position={[0, 1.15, 0]}
              header="Leo's Note"
              lines={["Right arm in cast.", "Must stop to turn.", "Sorry I'm slow."]}
              scale={0.82}
            />
          </group>
          <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.cabin, -0.65, 0, -3.5)} rotationY={0.25 + ease(p) * 0.25} animation="point" face="sad" time={t} />
        </>
      ),
    },

    // 5.ping (2.23s) — Owner sprints onto golden plaza & fires a GOLD SERVER ALERT!
    {
      cue: "5.ping",
      subjects: [playerSub("owner")],
      ...cam.track({
        from: on(PLACE.rails, -1.8, 0, 1.5),
        to: on(PLACE.rails, 1.2, 0, 1.5),
        sideDist: 5.8,
        side: 1,
        lead: 0.9,
        height: 1.85,
        fov: 45,
      }),
      zone: "rails",
      look: "overworld-golden",
      hud: {
        banner: { text: "@EVERYONE · EMERGENCY SERVER PING!", color: "#ffd84d" },
        chat: [{ sender: "Owner", text: "[ALERT] Bring ALL your GOLD to Leo's cabin NOW!", color: "#ffd84d" }],
      },
      note: "High-energy tracking shot as the Server Owner sprints out raising a golden server-wide alert!",
      stage: (t, { p }) => {
        const w = travel(on(PLACE.rails, -1.8, 0, 1.5), on(PLACE.rails, 1.2, 0, 1.5), p);
        return (
          <ServerPlayer key="owner" role="owner" nameTag="Owner" badge="!" position={w.position} rotationY={w.rotationY} animation="run" animDistance={w.animDistance} face="angry" time={t} />
        );
      },
    },

    // 5.rally (2.67s -> split at 1.34s: Players sprint in -> Checklist of the overnight plan!)
    {
      cue: "5.rally",
      subjects: [playerSub("owner"), playerSub("kai")],
      ...cam.streetOverview({
        from: on(PLACE.rails, -2.0, 0, 9.2),
        to: on(PLACE.rails, 2.0, 0, 8.2),
        on: on(PLACE.rails, 0, 1.0, 1.8),
        height: 4.4,
        fov: 48,
      }),
      zone: "rails",
      look: "overworld-golden",
      hud: {
        counter: { from: 1, to: 20, suffix: " PLAYERS ONLINE!", label: "GOLD RALLY", color: "#ffd84d", dur: 1.1 },
      },
      note: "Sweeping crane as SMP players sprint into spawn carrying gleaming gold blocks!",
      stage: (t, { p }) => {
        const a = travel(on(PLACE.rails, -0.78, 0, 0.8), on(PLACE.rails, -0.78, 0, 2.0), p);
        const b = travel(on(PLACE.rails, 0.78, 0, 0.8), on(PLACE.rails, 0.78, 0, 2.0), p);
        return (
          <>
            <ServerPlayer key="owner" role="owner" nameTag="Owner" position={a.position} rotationY={a.rotationY} animation="run" animDistance={a.animDistance} face="grin" time={t} />
            <ServerPlayer key="kai" role="friendA" nameTag="Kai" position={b.position} rotationY={b.rotationY} animation="run" animDistance={b.animDistance} face="grin" time={t} />
            <ServerCrowd
              members={[
                { role: "friendB", position: on(PLACE.rails, -2.2, 0, 3.6), rotationY: Math.PI, animation: "cheer" },
                { role: "friendC", position: on(PLACE.rails, -0.8, 0, 3.8), rotationY: Math.PI, animation: "cheer" },
                { role: "friendA", position: on(PLACE.rails, 0.8, 0, 3.8), rotationY: Math.PI, animation: "cheer" },
                { role: "mom", position: on(PLACE.rails, 2.2, 0, 3.6), rotationY: Math.PI, animation: "cheer" },
              ]}
              time={t}
            />
            <Block position={on(PLACE.rails, 0, 0.32, 1.0)} size={[0.62, 0.62, 0.62]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.45} />
          </>
        );
      },
    },
    {
      cue: "5.rally",
      cut: 1.34,
      subjects: [playerSub("owner")],
      ...cam.sweep({
        on: on(PLACE.rails, -0.6, 1.05, 1.4),
        dist: 4.9,
        distTo: 3.9,
        fromYaw: -28,
        toYaw: 20,
        pitch: 9,
        fov: 44,
      }),
      zone: "rails",
      look: "overworld-golden",
      hud: {
        checklist: {
          title: "OPERATION: LEO",
          rows: [
            { text: "Smelt 500 Gold Rails", done: true },
            { text: "Curve every corner", done: true },
            { text: "Zero mouse needed!", done: true },
          ],
        },
      },
      note: "Crisp Minecraft HUD checklist stamps in as the Owner rallies the whole server.",
      stage: (t, { p }) => (
        <ServerPlayer key="owner" role="owner" nameTag="Owner" position={on(PLACE.rails, -0.6, 0, 1.4)} rotationY={-0.15 + ease(p) * 0.4} animation="cheer" face="grin" time={t} />
      ),
    },
  ],
});
