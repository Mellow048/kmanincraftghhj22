import {
  Bubble,
  GiantBookReveal,
  HeldIronAxe,
  IrlGamingDesk,
  LavaTrench,
  LeoPlayer,
  MinecraftFire,
  OpeningChest,
  PLACE,
  Puffs,
  RexPlayer,
  ServerOwner,
  cam,
  ease,
  fastClock,
  irlDeskPose,
  moveBetween,
  on,
  openChestPose,
  pop,
  ramp,
  sadPose,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 2 Scene 2 (16 cues -> 26 gut-punch emotional turning point cuts):
 * Rex's cruel lava trap -> Leo falls & apologizes -> Quiet disconnect ->
 * SUNLIT IRL BEDROOM REVEAL (White Plaster Cast + One Hand sliding W -> Mouse, ZERO leg clipping!) ->
 * Warm Lantern-Lit Cabin & Giant Crystal-Clear Signed Book ("ONE ARM IN A CAST. MUST STOP TO TURN.")!
 * Cues: 3.night .. 5.note
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Lava Trap & The Truth",
  shots: [
    // ---- 3.night (2.00s) -> Golden-sunset sprint as Rex races ahead on the cobble road! ----
    {
      cue: "3.night",
      ...cam.track({ from: on(PLACE.town, 0, 0, -2.0), to: on(PLACE.town, 0, 0, 2.2), sideDist: 6.8, side: 1, height: 1.5, lead: 1.1, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { clock: "THAT EVENING · SUNSET" },
      subjects: [subActor("rex-sprint")],
      note: "Dramatic sunset tracking shot: Rex sprints wickedly ahead down the cobblestone avenue clutching a pickaxe!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.town, 0, 0, -2.8), on(PLACE.town, 0, 0, 2.4), t, 0, 1.9);
        return (
          <group key="rex-sprint" position={wr.position}>
            <RexPlayer rotationY={wr.rotationY} animation="run" animDistance={wr.animDistance * 1.3} face="grin" time={fastClock(t, 2.4)}>
              <HeldIronAxe />
            </RexPlayer>
          </group>
        );
      },
    },

    // ---- 3.dig (1.83s) -> Glowing Lava Trench rips open across the cobble road! ----
    {
      cue: "3.dig",
      ...cam.push({ on: on(PLACE.town, 0.2, 0.85, 1.8), dist: 12.2, to: 10.6, yaw: -10, pitch: 14, fov: 50, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "REX DUG A LAVA TRENCH!", color: "#ff443a" } },
      impacts: [{ at: 0.65, amp: 0.14, dur: 0.2 }],
      subjects: [subActor("rex-dig"), subProp("lava-pit", [0, 0.2, 0], [3.6, 0.6, 2.0])],
      note: "Cruel prank: Rex steps back grinning as molten orange lava pours across the entire cobblestone road!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.town, 0.2, 0, 2.8), on(PLACE.town, 1.65, 0, 3.4), t, 0, 1.2);
        return (
          <>
            <group key="lava-pit" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 8)) * 0.02, 1.4)}>
              <LavaTrench t={t} />
            </group>
            <group key="rex-dig" position={wr.position}>
              <RexPlayer rotationY={wr.moving ? wr.rotationY : -0.6} animation={wr.moving ? "run" : "laugh"} animDistance={wr.animDistance * 1.2} face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <Puffs position={on(PLACE.town, 0, 0.6, 1.4)} color="#ff7722" count={12} size={0.22} />
          </>
        );
      },
    },

    // ---- 3.march (2.33s) -> 2 heart-pounding cuts: Leo marching straight toward lava -> close-up unaware! ----
    {
      cue: "3.march",
      ...cam.push({ on: on(PLACE.town, 0, 1.0, 0.6), dist: 12.2, to: 10.6, yaw: 10, pitch: 12, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "LEO WALKS STRAIGHT TOWARD IT!", color: "#ff8c38" } },
      subjects: [subActor("leo-march"), subProp("lava-pit2", [0, 0.2, 0], [3.6, 0.6, 2.0])],
      note: "Cut 1: Unaware Leo marches steadily along his straight line right toward the glowing lava trench!",
      stage: (t) => {
        const wl = moveBetween(on(PLACE.town, 0, 0, -2.6), on(PLACE.town, 0, 0, -0.3), t, 0, 1.15);
        return (
          <>
            <group key="leo-march" position={wl.position}>
              <LeoPlayer rotationY={wl.rotationY} animation="walk" animDistance={wl.animDistance * 1.15} face="smile" time={fastClock(t, 2.0)} />
            </group>
            <group key="lava-pit2" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 8)) * 0.02, 1.4)}>
              <LavaTrench t={t} />
            </group>
          </>
        );
      },
    },
    {
      cue: "3.march",
      cut: 1.18,
      ...cam.front({ actor: on(PLACE.town, 0, 0, -0.2), facing: 0, dist: 5.6, to: 4.5, side: -18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("leo-spot")],
      note: "Cut 2: Leo's eyes go wide spotting the bright orange magma glow right beneath his boots!",
      stage: (t) => {
        const wl = moveBetween(on(PLACE.town, 0, 0, -0.4), on(PLACE.town, 0, 0, 0.2), t, 0, 0.9);
        return (
          <>
            <group key="leo-spot" position={wl.position}>
              <LeoPlayer rotationY={0} animation={wl.moving ? "walk" : "idle"} animDistance={wl.animDistance} face="fear" time={fastClock(t, 2.2)} />
            </group>
            <Bubble text="WAIT — NO!!" dark position={on(PLACE.town, 0, 2.55, 0.2)} scale={0.46 * pop(t, 0.12)} />
          </>
        );
      },
    },

    // ---- 3.late (1.67s) -> Can't turn his camera in time! ----
    {
      cue: "3.late",
      ...cam.dollyZoom({ on: on(PLACE.town, 0, 1.2, 0.35), dist: 5.8, to: 4.5, yaw: 18, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "COULDN'T TURN IN TIME!", color: "#ff443a" } },
      subjects: [subActor("leo-late")],
      note: "Dramatic dolly-zoom: Leo freezes desperately trying to turn his camera away right at the lava brink!",
      stage: (t) => (
        <>
          <group key="leo-late" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 9)) * 0.08, 0.35)}>
            <LeoPlayer rotationY={0} pose={shockRecoilPose(t * 1.6)} face="fear" />
          </group>
          <LavaTrench position={on(PLACE.town, 0, 0, 1.4)} t={t} />
        </>
      ),
    },

    // ---- 3.burn (2.07s) -> 2 cuts: Falling into lava & sparks flying! ----
    {
      cue: "3.burn",
      ...cam.push({ on: on(PLACE.town, 0, 0.95, 1.4), dist: 7.8, to: 6.4, yaw: -24, pitch: 14, fov: 50, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "LOST ALL HIS IRON GEAR!", color: "#ff443a" } },
      impacts: [{ at: 0.42, amp: 0.22, dur: 0.28 }],
      subjects: [subActor("leo-burn")],
      note: "Heartbreaking plunge: Leo tumbles into the magma trench as bright orange sparks and iron smoke burst upward!",
      stage: (t) => {
        const fall = ease(ramp(t, 0.05, 0.75));
        return (
          <>
            <LavaTrench position={on(PLACE.town, 0, 0, 1.4)} t={t} />
            <group key="leo-burn" position={on(PLACE.town, 0, 0.1 + Math.sin(fall * Math.PI) * 0.3, 0.55 + fall * 0.85)}>
              <LeoPlayer rotationY={0} pose={shockRecoilPose(1)} face="fear" />
            </group>
            <MinecraftFire position={on(PLACE.town, 0, 0.4, 1.4)} scale={1.15} t={t} />
            <Puffs position={on(PLACE.town, 0, 1.0, 1.4)} color="#ff7722" count={16} size={0.25} />
          </>
        );
      },
    },

    // ---- 3.chat2 (2.10s) -> Heartbreaking humble chat apology ----
    {
      cue: "3.chat2",
      ...cam.front({ actor: on(PLACE.town, 0, 0, -3.5), facing: 0.1, dist: 6.0, to: 5.0, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "'SORRY I AM TOO SLOW'", color: "#9fd6ff" } },
      subjects: [subActor("leo-apology")],
      note: "Respawned empty-handed at spawn square, Leo hangs his head typing 'sorry I am too slow' without blaming anyone!",
      stage: (t) => (
        <>
          <group key="leo-apology" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 3)) * 0.03, -3.5)}>
            <LeoPlayer rotationY={0.12} pose={sadPose(t)} face="sad" />
          </group>
          <Bubble text="sorry I am too slow" dark position={on(PLACE.town, 0, 2.5, -3.5)} scale={0.44 * pop(t, 0.12)} />
        </>
      ),
    },

    // ---- 3.quit (1.80s) -> Leo quietly logs off in golden dust ----
    {
      cue: "3.quit",
      ...cam.push({ on: on(PLACE.town, 0, 1.15, -3.5), dist: 6.4, to: 8.6, yaw: -16, pitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "LEO LEFT THE GAME", color: "#ffbe3b" } },
      subjects: [subProp("quit-puff", [0, 0.9, 0], [1.2, 1.6, 1.2])],
      note: "Poignant pullback: Leo fades out and disconnects leaving only quiet swirling dust on the empty spawn tiles!",
      stage: (t) => {
        const gone = t > 0.72;
        return (
          <>
            {!gone ? (
              <group position={on(PLACE.town, 0, 0, -3.5)} scale={1 - ramp(t, 0.45, 0.72) * 0.35}>
                <LeoPlayer rotationY={0.1} pose={sadPose(t)} face="sad" />
              </group>
            ) : null}
            <group key="quit-puff" position={on(PLACE.town, 0, 0.9 + ramp(t, 0.5, 1.7) * 0.4, -3.5)}>
              <Puffs position={[0, 0, 0]} color="#cfd8e6" count={14} size={0.22} />
            </group>
          </>
        );
      },
    },

    // ---- 4.desk (2.50s) -> 2 cuts: WARM SUNLIT IRL BEDROOM REVEAL (ZERO leg clipping!) ----
    {
      cue: "4.desk",
      ...cam.push({ on: on(PLACE.bedroom, 0.0, 1.15, -1.0), dist: 9.2, to: 7.8, yaw: 16, pitch: 12, fov: 48 }),
      zone: "bedroom",
      look: "warm-room",
      hud: { clock: "REAL LIFE · LEO'S BEDROOM" },
      subjects: [subActor("irl-leo"), subProp("irl-desk", [0, 0.8, 0], [2.4, 1.6, 1.1])],
      note: "Emotional behind/OTS real-life transition: inside a warm golden-hour bedroom, Leo sits cleanly at his wooden desk facing his glowing Minecraft monitor!",
      stage: (t) => (
        <>
          <group key="irl-desk" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 4)) * 0.006, -1.65)}>
            <IrlGamingDesk wGlow={1} mouseGlow={0} />
          </group>
          <group key="irl-leo" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 3.5)) * 0.02, -0.35)}>
            <LeoPlayer showTag={false} armCast rotationY={Math.PI} pose={irlDeskPose(0)} face="smile" />
          </group>
        </>
      ),
    },
    {
      cue: "4.desk",
      cut: 1.26,
      ...cam.push({ on: on(PLACE.bedroom, 0.1, 1.1, -0.7), dist: 6.2, to: 5.2, yaw: -26, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      subjects: [subActor("irl-leo-side")],
      note: "Cut 2: 3/4 OTS bedroom angle gently revealing Leo's quiet concentration behind the monitor!",
      stage: (t) => (
        <>
          <IrlGamingDesk position={on(PLACE.bedroom, 0, 0, -1.65)} wGlow={1} mouseGlow={0} />
          <group key="irl-leo-side" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 3.5)) * 0.02, -0.35)}>
            <LeoPlayer showTag={false} armCast rotationY={Math.PI} pose={irlDeskPose(0.1)} face="smile" />
          </group>
        </>
      ),
    },

    // ---- 4.cast (2.27s) -> 2 unmistakable cuts revealing Leo's HEAVY WHITE PLASTER ARM CAST! ----
    {
      cue: "4.cast",
      ...cam.front({ actor: on(PLACE.bedroom, 0, 0, -0.35), facing: Math.PI, dist: 4.5, to: 3.7, side: -32, pitch: 9, fov: 44, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "RIGHT ARM IN A HEAVY CAST!", color: "#ffe45e" } },
      subjects: [subActor("leo-cast-cu")],
      note: "THE REVEAL: tight side-front push right onto Leo's right arm immobilized inside a thick white plaster cast & blue sling!",
      stage: (t) => (
        <>
          <IrlGamingDesk position={on(PLACE.bedroom, 0, 0, -1.65)} wGlow={0.6} mouseGlow={0} />
          <group key="leo-cast-cu" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 4)) * 0.02, -0.35)}>
            <LeoPlayer showTag={false} armCast rotationY={Math.PI} pose={irlDeskPose(0)} face="sad" />
          </group>
          <Bubble text="BROKEN ARM!" dark position={on(PLACE.bedroom, 0.35, 2.05, -0.35)} scale={0.42 * pop(t, 0.14)} />
        </>
      ),
    },

    // ---- 4.key (1.83s) -> Left fingers pressing the glowing GREEN W KEY! ----
    {
      cue: "4.key",
      ...cam.push({ on: on(PLACE.bedroom, -0.1, 0.9, -0.8), dist: 6.8, to: 5.6, yaw: 20, pitch: 18, fov: 48, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "LEFT HAND: PRESSES 'W' FORWARD", color: "#4ce87a" } },
      subjects: [subActor("leo-key")],
      note: "Close OTS desk angle: Leo's left hand rests on the glowing green W key walking forward in Minecraft!",
      stage: (t) => (
        <>
          <IrlGamingDesk position={on(PLACE.bedroom, 0, 0, -1.65)} wGlow={1} mouseGlow={0} />
          <group key="leo-key" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 5)) * 0.02, -0.35)}>
            <LeoPlayer showTag={false} armCast rotationY={Math.PI} pose={irlDeskPose(0)} face="smile" />
          </group>
        </>
      ),
    },

    // ---- 4.mouse (2.10s) -> Left hand physically slides ALL THE WAY across the desk to the mouse! ----
    {
      cue: "4.mouse",
      ...cam.push({ on: on(PLACE.bedroom, 0.15, 0.9, -0.8), dist: 6.8, to: 5.6, yaw: -20, pitch: 18, fov: 48, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "MUST MOVE SAME HAND TO MOUSE!", color: "#ffd84d" } },
      subjects: [subActor("leo-mouse")],
      note: "Aha OTS moment: Leo lifts his left hand off W and slides it all the way across the desk onto his glowing mouse to turn!",
      stage: (t) => {
        const slide = ease(ramp(t, 0.12, 1.25));
        return (
          <>
            <IrlGamingDesk position={on(PLACE.bedroom, 0, 0, -1.65)} wGlow={1 - slide} mouseGlow={slide} />
            <group key="leo-mouse" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 4)) * 0.02, -0.35)}>
              <LeoPlayer showTag={false} armCast rotationY={Math.PI} pose={irlDeskPose(slide)} face="smile" />
            </group>
          </>
        );
      },
    },

    // ---- 4.wish (1.80s) -> Tender warm portrait of Leo smiling gently (ZERO chair clipping!) ----
    {
      cue: "4.wish",
      ...cam.front({ actor: on(PLACE.bedroom, 0, 0, -0.35), facing: Math.PI, dist: 4.5, to: 3.8, side: 20, pitch: 8, fov: 44, ease: "outExpo" }),
      zone: "bedroom",
      look: "warm-room",
      hud: { banner: { text: "JUST WANTED TO PLAY WITH FRIENDS", color: "#ff99b6" } },
      subjects: [subActor("leo-wish")],
      note: "Heartwarming close-up: Leo looks softly at his friends on screen with a kind gentle smile — zero bitterness!",
      stage: (t) => (
        <>
          <IrlGamingDesk position={on(PLACE.bedroom, 0, 0, -1.65)} wGlow={0.8} mouseGlow={0.3} />
          <group key="leo-wish" position={on(PLACE.bedroom, 0, Math.abs(Math.sin(t * 3.5)) * 0.02, -0.35)}>
            <LeoPlayer showTag={false} armCast rotationY={Math.PI} pose={irlDeskPose(0.2)} face="smile" />
          </group>
        </>
      ),
    },

    // ---- 5.cabin (2.43s) -> Warm torch-lit cabin interior as Server Owner walks in! ----
    {
      cue: "5.cabin",
      ...cam.push({ on: on(PLACE.cabin, 0, 1.2, -0.8), dist: 7.4, to: 6.0, yaw: -18, pitch: 9, fov: 48 }),
      zone: "cabin",
      look: "warm-room",
      hud: { clock: "THAT NIGHT · LEO'S CABIN" },
      subjects: [subActor("owner-walk")],
      note: "Behind/OTS warm lantern-lit interior (full timber walls & ceiling!): Server Owner walks gently inside Leo's tidy oak cabin!",
      stage: (t) => {
        const wo = moveBetween(on(PLACE.cabin, -0.5, 0, 2.2), on(PLACE.cabin, -0.2, 0, -0.5), t, 0, 1.85);
        return (
          <>
            <group key="owner-walk" position={wo.position}>
              <ServerOwner rotationY={wo.moving ? wo.rotationY : Math.PI} animation={wo.moving ? "walk" : "idle"} animDistance={wo.animDistance * 1.1} face="uneasy" time={fastClock(t, 1.8)} />
            </group>
            <OpeningChest position={on(PLACE.cabin, 0, 0, -2.0)} open={0} contents="book" scale={1.1} />
          </>
        );
      },
    },

    // ---- 5.chest (2.57s) -> 2 cuts: Owner physically opens chest -> Glowing Signed Book inside! ----
    {
      cue: "5.chest",
      ...cam.push({ on: on(PLACE.cabin, 0, 1.0, -1.5), dist: 6.4, to: 5.2, yaw: 24, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      hud: { banner: { text: "ONE SIGNED BOOK INSIDE!", color: "#ffd84d" } },
      subjects: [subActor("owner-open"), subProp("cabin-chest", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "Physical chest-lift: Server Owner leans forward gripping the wooden latch revealing one glowing Signed Book!",
      stage: (t) => {
        const p = ease(ramp(t, 0.15, 1.25));
        return (
          <>
            <group key="owner-open" position={on(PLACE.cabin, 0, 0, -0.75)}>
              <ServerOwner rotationY={Math.PI} pose={openChestPose(p)} face="wow" />
            </group>
            <group key="cabin-chest" position={on(PLACE.cabin, 0, Math.abs(Math.sin(t * 5)) * 0.015, -1.95)}>
              <OpeningChest open={p} contents="book" scale={1.15} />
            </group>
            {p > 0.5 ? <Puffs position={on(PLACE.cabin, 0, 1.05, -1.95)} color="#ffd84d" count={10} size={0.16} /> : null}
          </>
        );
      },
    },

    // ---- 5.read (2.53s) -> COMPLETE MUSICAL SILENCE BREATH: Owner freezes wide-eyed! ----
    {
      cue: "5.read",
      ...cam.front({ actor: on(PLACE.cabin, 0, 0, -0.75), facing: 0.1, dist: 5.2, to: 4.1, side: -16, pitch: 8, fov: 44, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      subjects: [subActor("owner-freeze")],
      note: "Spine-tingling held breath in silence: Server Owner turns toward camera frozen with wide emotional eyes!",
      stage: (t) => (
        <group key="owner-freeze" position={on(PLACE.cabin, 0, Math.abs(Math.sin(t * 3)) * 0.03, -0.75)}>
          <ServerOwner rotationY={0.12} pose={shockRecoilPose(0.35 + t * 0.25)} face="wow" />
        </group>
      ),
    },

    // ---- 5.note (2.20s) -> HUGE BRIGHT CRYSTAL-CLEAR SIGNED BOOK REVEAL! ----
    {
      cue: "5.note",
      ...cam.push({ on: on(PLACE.cabin, 0, 1.55, -1.2), dist: 8.6, to: 7.4, yaw: 4, pitch: 4, fov: 46, ease: "outExpo" }),
      zone: "cabin",
      look: "warm-room",
      hud: { banner: { text: "'ONE ARM IN A CAST. MUST STOP TO TURN.'", color: "#ffe45e" } },
      subjects: [subProp("giant-book", [0, 0, 0], [2.4, 1.6, 0.3])],
      note: "Unmistakable sunlit-parchment 3D Open Book filling the phone screen cleanly — 100% readable in warm bright light!",
      stage: (t) => (
        <>
          <group key="giant-book" position={on(PLACE.cabin, 0, 1.55 + Math.sin(t * 4) * 0.05, -1.2)} scale={0.9 + ease(ramp(t, 0, 0.45)) * 0.12}>
            <GiantBookReveal scale={1.0} />
          </group>
          <Puffs position={on(PLACE.cabin, 0, 1.55, -1.1)} color="#ffe45e" count={10} size={0.16} />
        </>
      ),
    },
  ],
});
