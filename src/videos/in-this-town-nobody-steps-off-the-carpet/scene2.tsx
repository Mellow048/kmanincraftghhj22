import {
  Block,
  Bubble,
  IronRaider,
  PLACE,
  Player,
  Puffs,
  ROBE,
  SculkRing,
  Villager,
  WardenGiant,
  WoolBootLeo,
  cam,
  ease,
  fastClock,
  kneelPose,
  moveBetween,
  on,
  pop,
  ramp,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  throwPose,
  timing,
} from "./kit";

/**
 * Remaster 3 Scene 2 (20 cues -> 26 CONTINUOUS GOLDEN-SUNSET Action Climax cuts!):
 * Four iron-booted raiders storm the gate -> Kick red wool rugs -> Stomp triggers cyan sculk rings ->
 * TOWERING WARDEN CLIMBS FROM WELL -> Villagers freeze -> Little kid slips ->
 * Leo's Eureka! Silent wool sprint -> Snowballs CLANG off all 4 iron helmets -> Warden ROARS & chases raiders up the hill!
 * Cues: 4.dusk .. 5.flee (100% consistent `overworld-sunset` lighting — ZERO jarring day/night flips!)
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "Raiders & The Blind Giant",
  shots: [
    // ---- 4.dusk (2.40s) -> Four iron-booted raiders march menacingly through the stone village gate! ----
    {
      cue: "4.dusk",
      ...cam.push({ on: on(PLACE.hill, 0, 1.25, -2.5), dist: 11.4, to: 9.6, yaw: -16, pitch: 10, fov: 50 }),
      zone: "hill",
      look: "overworld-sunset",
      hud: { banner: { text: "4 IRON RAIDERS BREACH THE GATE!", color: "#ff443a" } },
      subjects: [subActor("raid-cap"), subActor("raid-2")],
      note: "Dramatic sunset arrival: Captain and three iron-armored raiders stride aggressively through the village stone gate!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.hill, -0.75, 0, -4.8), on(PLACE.hill, -0.75, 0, -1.2), t, 0, 2.25);
        const w2 = moveBetween(on(PLACE.hill, 0.75, 0, -4.8), on(PLACE.hill, 0.75, 0, -1.2), t, 0, 2.25);
        const w3 = moveBetween(on(PLACE.hill, -1.7, 0, -6.2), on(PLACE.hill, -1.7, 0, -2.6), t, 0, 2.25);
        const w4 = moveBetween(on(PLACE.hill, 1.7, 0, -6.2), on(PLACE.hill, 1.7, 0, -2.6), t, 0, 2.25);
        return (
          <>
            <group key="raid-cap" position={w1.position}>
              <IronRaider captain rotationY={w1.rotationY} animation="run" animDistance={w1.animDistance * 1.2} face="angry" time={fastClock(t, 2.2)} />
            </group>
            <group key="raid-2" position={w2.position}>
              <IronRaider rotationY={w2.rotationY} animation="run" animDistance={w2.animDistance * 1.2} face="angry" time={fastClock(t, 2.2, 0.3)} />
            </group>
            <IronRaider position={w3.position} rotationY={w3.rotationY} animation="run" animDistance={w3.animDistance * 1.2} face="angry" time={fastClock(t, 2.2, 0.6)} />
            <IronRaider position={w4.position} rotationY={w4.rotationY} animation="run" animDistance={w4.animDistance * 1.2} face="angry" time={fastClock(t, 2.2, 0.9)} />
          </>
        );
      },
    },

    // ---- 4.iron (2.50s) -> Low-angle tracking shot on clanking iron boots slamming bare cobble! ----
    {
      cue: "4.iron",
      ...cam.push({ on: on(PLACE.square, 0.8, 0.9, 2.4), dist: 9.2, to: 7.8, yaw: 16, pitch: 10, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "CLANG! HEAVY IRON BOOTS ON STONE!", color: "#ff8c38" } },
      impacts: [
        { at: 0.5, amp: 0.14, dur: 0.16 },
        { at: 1.2, amp: 0.14, dur: 0.16 },
      ],
      subjects: [subActor("iron-march")],
      note: "Low heroic tracking angle: Captain's heavy silver iron boots slam thunderously forward across the bare cobblestone square!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0.8, 0, 0.8), on(PLACE.square, 0.8, 0, 3.8), t, 0, 2.2);
        return (
          <>
            <group key="iron-march" position={w.position}>
              <IronRaider captain rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.2} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <SculkRing position={on(PLACE.square, 0.8, 0.08, 2.4)} progress={(t * 1.3) % 1} scale={0.9} />
            <Puffs position={w.position} color="#b8c4d4" count={8} size={0.16} />
          </>
        );
      },
    },

    // ---- 4.laugh (2.43s) -> Captain laughing & kicking a red wool rug flying! ----
    {
      cue: "4.laugh",
      ...cam.push({ on: on(PLACE.square, 0, 1.2, 2.2), dist: 10.2, to: 8.8, yaw: -16, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      impacts: [{ at: 0.65, amp: 0.16, dur: 0.2 }],
      subjects: [subActor("cap-kick"), subProp("fly-rug", [0, 0.3, 0], [1.2, 0.3, 1.2])],
      note: "Captain laughs kicking a red wool carpet square airborne across the village cobbles!",
      stage: (t) => {
        const fly = ease(ramp(t, 0.45, 1.6));
        return (
          <>
            <group key="cap-kick" position={on(PLACE.square, 0.6, Math.abs(Math.sin(t * 7)) * 0.12, 2.2)}>
              <IronRaider captain rotationY={-0.6} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <group key="fly-rug" position={on(PLACE.square, -0.35 - fly * 0.85, 0.08 + Math.sin(fly * Math.PI) * 1.1, 2.2)} rotation={[fly * 2.2, 0.4, fly * 1.8]}>
              <Block position={[0, 0, 0]} size={[1.2, 0.08, 1.2]} color="#d63636" />
            </group>
          </>
        );
      },
    },

    // ---- 4.mock (2.23s) -> Captain mocking frightened townsfolk ("COWARDS ON YARN!") ----
    {
      cue: "4.mock",
      ...cam.front({ actor: on(PLACE.square, 0.5, 0, 2.2), facing: -0.25, dist: 6.8, to: 5.6, side: 20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("cap-mock")],
      note: "Arrogant close-up: Raider Captain points jeering at the cowering villagers with a COWARDS! bubble!",
      stage: (t) => (
        <>
          <group key="cap-mock" position={on(PLACE.square, 0.5, Math.abs(Math.sin(t * 7)) * 0.12, 2.2)}>
            <IronRaider captain rotationY={-0.25} animation="point" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <Bubble text="COWARDS ON YARN!" dark position={on(PLACE.square, 0.5, 2.6, 2.2)} scale={0.44 * pop(t, 0.12)} />
        </>
      ),
    },

    // ---- 4.stomp (2.67s) -> Expanding glowing cyan Sculk Vibration Rings race straight into the Stone Well! ----
    {
      cue: "4.stomp",
      ...cam.push({ on: on(PLACE.square, 0.3, 1.15, -0.6), dist: 12.6, to: 10.8, yaw: -12, pitch: 14, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "BLUE SOUND RINGS HIT THE WELL!", color: "#38f5ff" } },
      impacts: [{ at: 0.4, amp: 0.18, dur: 0.22 }],
      subjects: [subProp("ring-travel", [0, 0.4, 0], [1.1, 0.5, 1.1]), subActor("stomp-cap")],
      note: "Every iron stomp fires glowing cyan acoustic rings gliding straight across the square into the dark stone well!",
      stage: (t) => {
        const travel = (t * 0.95) % 1;
        return (
          <>
            <group key="stomp-cap" position={on(PLACE.square, 0.8, Math.abs(Math.sin(t * 8)) * 0.14, 1.0)}>
              <IronRaider captain rotationY={0.3} animation="panic" face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="ring-travel" position={on(PLACE.square, 0.8 * (1 - travel), 0.35 + travel * 0.4, 1.0 - travel * 4.2)}>
              <SculkRing progress={travel} scale={1.1} />
            </group>
            <Puffs position={on(PLACE.square, 0, 0.95, -3.4)} color="#38f5ff" count={12} size={0.2} />
          </>
        );
      },
    },

    // ---- 4.shriek (2.40s) -> THREE SHARP SHRIEKS erupting in giant cyan pulses from the well! ----
    {
      cue: "4.shriek",
      ...cam.dollyZoom({ on: on(PLACE.square, 0, 1.1, -3.4), dist: 8.4, to: 6.4, yaw: 18, pitch: 14, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "3 SHARP SHRIEKS FROM BELOW!!", color: "#38f5ff" } },
      impacts: [
        { at: 0.3, amp: 0.16, dur: 0.18 },
        { at: 0.95, amp: 0.2, dur: 0.2 },
        { at: 1.6, amp: 0.24, dur: 0.24 },
      ],
      subjects: [subProp("shriek-ring", [0, 0.8, 0], [2.2, 1.2, 2.2])],
      note: "Terror builds! Three blinding cyan acoustic shockwaves blast upward out of the stone well shaft!",
      stage: (t) => (
        <>
          <group key="shriek-ring" position={on(PLACE.square, 0, 0.85 + ((t * 1.4) % 1) * 1.3, -3.4)}>
            <SculkRing progress={(t * 1.4) % 1} scale={1.5} />
          </group>
          <Puffs position={on(PLACE.square, 0, 1.2, -3.4)} color="#38f5ff" count={18} size={0.26} />
        </>
      ),
    },

    // ---- 4.climb (2.37s) -> MASSIVE GLOWING HORNS & SHOULDERS RISE OUT OF THE STONE WELL! ----
    {
      cue: "4.climb",
      ...cam.push({ on: on(PLACE.square, 0, 1.75, -2.0), dist: 10.6, to: 8.8, yaw: -14, pitch: 7, fov: 50, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "MASSIVE HORNS RISE FROM STONE!", color: "#38f5ff" } },
      impacts: [{ at: 1.0, amp: 0.2, dur: 0.26 }],
      subjects: [subProp("warden-rise", [0, 1.4, 0], [1.6, 2.6, 1.2])],
      note: "Goosebump reveal: twin cyan acoustic horns and giant deepslate shoulders haul themselves up over the stone well rim!",
      stage: (t) => {
        const rise = ease(ramp(t, 0.05, 2.1));
        return (
          <>
            <group key="warden-rise" position={on(PLACE.square, 0, 0.04 + rise * 0.22, -2.1)} scale={0.62 + rise * 0.42}>
              <WardenGiant kneel={1 - rise} roar={0.5} t={t} />
            </group>
            <Puffs position={on(PLACE.square, 0, 1.0, -2.8)} color="#38f5ff" count={14} size={0.24} />
          </>
        );
      },
    },

    // ---- 4.warden (2.77s) -> 2 EPIC CUTS: Towering Blind Giant slams down into the sunlit-sunset square! ----
    {
      cue: "4.warden",
      ...cam.push({ on: on(PLACE.square, 0, 1.65, -1.4), dist: 9.8, to: 8.2, yaw: 18, pitch: 4, fov: 52, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "THE BLIND GIANT HAS RISEN!!", color: "#38f5ff" } },
      impacts: [{ at: 0.45, amp: 0.26, dur: 0.34 }],
      subjects: [subProp("warden-land", [0, 1.4, 0], [1.9, 2.8, 1.4])],
      note: "BOOM!! The towering 2.8m blind Warden lands thunderously onto the village square towering above every roof!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0, 0, -2.0), on(PLACE.square, 0, 0, -0.8), t, 0, 1.8);
        return (
          <>
            <group key="warden-land" position={w.position}>
              <WardenGiant stride={w.animDistance} roar={0.85} t={t} scale={1.08} />
            </group>
            <Puffs position={on(PLACE.square, 0, 0.3, -1.2)} color="#c2cad4" count={16} size={0.26} />
          </>
        );
      },
    },

    // ---- 4.heart (2.63s) -> Dramatic close push onto the pulsing glowing CYAN SOUL-HEART CORE! ----
    {
      cue: "4.heart",
      ...cam.push({ on: on(PLACE.square, 0, 1.65, -0.8), dist: 8.0, to: 6.6, yaw: -12, pitch: 5, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "THUMP... THUMP... WAR DRUM HEART!", color: "#38f5ff" } },
      impacts: [
        { at: 0.45, amp: 0.14, dur: 0.18 },
        { at: 1.25, amp: 0.16, dur: 0.18 },
      ],
      subjects: [subProp("warden-core", [0, 1.5, 0], [1.6, 2.4, 1.1])],
      note: "Chilling close-up on the Warden's bone ribcage as its electric-cyan soul-heart beats like a giant war drum!",
      stage: (t) => (
        <group key="warden-core" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 5)) * 0.04, -0.8)}>
          <WardenGiant roar={0.6 + Math.sin(t * 7) * 0.25} t={t} scale={1.08} />
        </group>
      ),
    },

    // ---- 4.freeze (2.30s) -> Pin-drop stillness: villagers frozen statue-still along the red wool path! ----
    {
      cue: "4.freeze",
      ...cam.push({ on: on(PLACE.square, -2.6, 1.15, 1.4), dist: 8.8, to: 7.4, yaw: 20, pitch: 10, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "EVERYONE FROZE ON THE WOOL!", color: "#ffe45e" } },
      subjects: [subActor("frz-a"), subActor("frz-b")],
      note: "Every townsfolk drops frozen flat on the red wool runner holding their breath!",
      stage: (t) => (
        <>
          <group key="frz-a" position={on(PLACE.square, -3.4, Math.abs(Math.sin(t * 3)) * 0.02, 1.4)}>
            <Villager robe={ROBE.brown} rotationY={0.3} lean={0.22} strain={0.7} nod={0.15} />
          </group>
          <group key="frz-b" position={on(PLACE.square, -1.8, Math.abs(Math.sin(t * 3 + 1)) * 0.02, 1.4)}>
            <Villager robe={ROBE.friend} rotationY={0.1} lean={0.22} strain={0.7} nod={0.15} />
          </group>
          <Bubble text="SHHH!!" dark position={on(PLACE.square, -2.6, 2.4, 1.4)} scale={0.44 * pop(t, 0.12)} />
        </>
      ),
    },

    // ---- 4.kid (2.07s) -> Heart-stopping mistake: a little kid slips one foot off the red rug onto bare stone! ----
    {
      cue: "4.kid",
      ...cam.push({ on: on(PLACE.square, -1.6, 0.95, 2.8), dist: 6.4, to: 5.2, yaw: -22, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "OH NO!! A KID SLIPPED ON STONE!", color: "#ff443a" } },
      subjects: [subActor("slip-kid")],
      note: "Disaster! A terrified village kid slides one sneaker off the red carpet tapping bare cobblestone!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, -1.1, 0, 2.8), on(PLACE.square, -1.75, 0, 2.8), t, 0.2, 0.9);
        return (
          <>
            <group key="slip-kid" position={w.position}>
              <Player who={1} rotationY={0.2} animation={w.moving ? "walk" : "cower"} animDistance={w.animDistance} face="fear" time={fastClock(t, 2.0)} />
            </group>
            {t > 0.75 ? <SculkRing position={on(PLACE.square, -1.75, 0.08, 2.8)} progress={((t - 0.75) * 1.6) % 1} scale={0.95} /> : null}
          </>
        );
      },
    },

    // ---- 4.snap (2.73s) -> CLICK!! Both huge cyan horns SNAP straight toward the trembling kid! ----
    {
      cue: "4.snap",
      ...cam.push({ on: on(PLACE.square, -0.4, 1.65, -0.4), dist: 8.8, to: 7.0, yaw: 18, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "CLICK! HORNS LOCK ON THE KID!", color: "#ff443a" } },
      impacts: [{ at: 0.35, amp: 0.22, dur: 0.24 }],
      subjects: [subProp("warden-snap", [0, 1.5, 0], [1.8, 2.7, 1.4])],
      note: "Whip tension! The Warden's head & glowing cyan horns violently SNAP directly left locking onto the shaking kid!",
      stage: (t) => {
        const snap = ease(ramp(t, 0.25, 0.55));
        return (
          <>
            <group key="warden-snap" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 7)) * 0.05, -0.8)}>
              <WardenGiant rotationY={-0.35 * snap} headYaw={-0.45 * snap} roar={0.7 * snap} t={t} scale={1.08} />
            </group>
            <Puffs position={on(PLACE.square, -0.4, 2.6, -0.8)} color="#38f5ff" count={12} size={0.2} />
          </>
        );
      },
    },

    // ---- 5.small (1.80s) -> Leo glances down at his empty hands — no armor, no real sword! ----
    {
      cue: "5.small",
      ...cam.front({ actor: on(PLACE.square, 1.8, 0, 3.2), facing: -0.25, dist: 5.8, to: 4.8, side: -18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("leo-empty")],
      note: "Close-up: Leo stares anxiously at his empty hands — no iron armor, no weapon!",
      stage: (t) => (
        <group key="leo-empty" position={on(PLACE.square, 1.8, Math.abs(Math.sin(t * 5)) * 0.05, 3.2)}>
          <WoolBootLeo rotationY={-0.25} animation="shrug" face="scared" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 5.fact (2.70s) -> EUREKA LIGHTBULB! "IT'S BLIND & HUNTS THE LOUDEST SOUND!" ----
    {
      cue: "5.fact",
      ...cam.dollyZoom({ on: on(PLACE.square, 1.8, 1.25, 3.2), dist: 5.8, to: 4.5, yaw: 18, pitch: 7, fov: 46 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "EUREKA! IT HUNTS THE LOUDEST SOUND!", color: "#ffe45e" } },
      subjects: [subActor("leo-eureka")],
      note: "Genius breakthrough! Leo's eyes flash wide with determination raising one finger — he knows how to outsmart a blind giant!",
      stage: (t) => (
        <>
          <group key="leo-eureka" position={on(PLACE.square, 1.8, Math.abs(Math.sin(t * 7)) * 0.12, 3.2)}>
            <WoolBootLeo rotationY={-0.2} animation="point" face="brave" time={fastClock(t, 2.3)} />
          </group>
          <Bubble text="IT'S BLIND!!" dark position={on(PLACE.square, 1.8, 2.55, 3.2)} scale={0.46 * pop(t, 0.25)} />
          <Puffs position={on(PLACE.square, 1.8, 2.1, 3.2)} color="#ffe45e" count={10} size={0.16} />
        </>
      ),
    },

    // ---- 5.silent (2.40s) -> Whisper-quiet wool-boot sprint STRAIGHT to the Snow Trough! ----
    {
      cue: "5.silent",
      ...cam.track({ from: on(PLACE.square, 0.8, 0, 2.2), to: on(PLACE.square, -2.5, 0, -1.2), sideDist: 6.8, side: 1, height: 1.5, lead: 1.1, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "WOOL BOOTS = SILENT SPRINT!", color: "#4ce87a" } },
      subjects: [subActor("leo-sprint")],
      note: "Heroic tracking sprint: Leo races noiselessly across bare cobblestone in Grandpa's fluffy wool boots straight to the snow trough!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 1.2, 0, 2.6), on(PLACE.square, -2.6, 0, -1.4), t, 0, 2.15);
        return (
          <>
            <group key="leo-sprint" position={w.position}>
              <WoolBootLeo rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.35} face="brave" time={fastClock(t, 2.4)} />
            </group>
            <Puffs position={w.position} color="#ffffff" count={8} size={0.14} />
          </>
        );
      },
    },

    // ---- 5.grab (2.63s) -> Leo scoops up two glowing white snowballs from the oak trough! ----
    {
      cue: "5.grab",
      ...cam.push({ on: on(PLACE.square, -3.2, 1.1, -1.8), dist: 6.4, to: 5.2, yaw: 24, pitch: 12, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "SCOOPED TWO SNOWBALLS!", color: "#9fd6ff" } },
      subjects: [subActor("leo-scoop")],
      note: "Leo drops briefly in kneelPose scooping gleaming snowballs straight off the stacked snow trough!",
      stage: (t) => (
        <>
          <group key="leo-scoop" position={on(PLACE.square, -2.75, 0, -1.6)}>
            <WoolBootLeo rotationY={-1.1} pose={kneelPose(Math.sin(ramp(t, 0, 1.6) * Math.PI) * 0.85, true)} face="brave" />
          </group>
          <Puffs position={on(PLACE.square, -3.4, 1.35, -2.2)} color="#ffffff" count={14} size={0.2} />
        </>
      ),
    },

    // ---- 5.throw (1.90s) -> Fast whip-throw launching a snowball across the square! ----
    {
      cue: "5.throw",
      ...cam.push({ on: on(PLACE.square, -0.4, 1.25, 0.2), dist: 11.4, to: 9.8, yaw: -14, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subActor("leo-throw"), subProp("snowball-arc", [0, 0, 0], [0.4, 0.4, 0.4])],
      note: "Leo whips his arm forward launching a crisp white snowball straight toward the Raider Captain's silver helmet!",
      stage: (t) => {
        const fly = ease(ramp(t, 0.35, 1.75));
        return (
          <>
            <group key="leo-throw" position={on(PLACE.square, -1.8, 0, -0.8)}>
              <WoolBootLeo rotationY={0.85} pose={throwPose(ramp(t, 0, 1.2))} face="brave" />
            </group>
            <group key="snowball-arc" position={on(PLACE.square, -1.3 + fly * 1.9, 1.35 + Math.sin(fly * Math.PI) * 0.85, -0.4 + fly * 1.7)}>
              <Block position={[0, 0, 0]} size={[0.3, 0.3, 0.3]} color="#ffffff" emissive="#d0ecff" emissiveIntensity={0.4} />
            </group>
          </>
        );
      },
    },

    // ---- 5.clang (2.47s) -> CLANG!! Snowball explodes on the Captain's iron helmet sending HUGE cyan acoustic rings! ----
    {
      cue: "5.clang",
      ...cam.push({ on: on(PLACE.square, 1.6, 1.4, 1.8), dist: 6.4, to: 5.2, yaw: 24, pitch: 9, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "CLANG!! LOUDEST SOUND IN TOWN!", color: "#38f5ff" } },
      impacts: [{ at: 0.24, amp: 0.22, dur: 0.26 }],
      subjects: [subActor("cap-clang")],
      note: "BULLSEYE!! Snowball splatters dead-center off the Captain's silver iron helmet blasting giant cyan sonic rings!",
      stage: (t) => (
        <>
          <group key="cap-clang" position={on(PLACE.square, 1.6, Math.abs(Math.sin(t * 8)) * 0.08, 1.8)}>
            <IronRaider captain rotationY={-0.6} pose={shockRecoilPose(t * 1.8)} face="wow" />
          </group>
          <SculkRing position={on(PLACE.square, 1.6, 1.75, 1.8)} progress={(t * 1.4) % 1} scale={1.45} />
          <Puffs position={on(PLACE.square, 1.6, 1.75, 1.8)} color="#ffffff" count={14} size={0.22} />
          <Bubble text="CLANG!!" dark position={on(PLACE.square, 1.6, 2.75, 1.8)} scale={0.48 * pop(t, 0.14)} />
        </>
      ),
    },

    // ---- 5.turn (1.87s) -> Warden WHIPS completely away from the kid straight onto the Captain! ----
    {
      cue: "5.turn",
      ...cam.push({ on: on(PLACE.square, 0, 1.65, -0.6), dist: 8.6, to: 7.2, yaw: -16, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "GIANT LOCKS ONTO THE RAIDERS!", color: "#4ce87a" } },
      subjects: [subProp("warden-turn", [0, 1.5, 0], [1.8, 2.7, 1.4])],
      note: "Worked like magic! The Warden pivots completely off the little kid locking both cyan horns straight onto the clanging raiders!",
      stage: (t) => {
        const turn = ease(ramp(t, 0.08, 0.72));
        return (
          <group key="warden-turn" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 6)) * 0.05, -0.8)}>
            <WardenGiant rotationY={-0.4 + turn * 1.15} headYaw={turn * 0.45} roar={0.75} t={t} scale={1.08} />
          </group>
        );
      },
    },

    // ---- 5.pelt (2.57s) -> Rapid-fire snowball volley CLANGING off ALL FOUR shiny iron helmets! ----
    {
      cue: "5.pelt",
      ...cam.push({ on: on(PLACE.square, 0.4, 1.3, 1.6), dist: 12.2, to: 10.6, yaw: 16, pitch: 12, fov: 50 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "CLANG! CLANG! CLANG! ALL 4 HELMETS!", color: "#ffe45e" } },
      impacts: [
        { at: 0.4, amp: 0.12, dur: 0.14 },
        { at: 0.9, amp: 0.12, dur: 0.14 },
        { at: 1.4, amp: 0.14, dur: 0.16 },
      ],
      subjects: [subActor("leo-pelt"), subActor("r-pelt-a"), subActor("r-pelt-b")],
      note: "Rapid-fire hero volley! Leo pelts snowballs across all four shiny helmets triggering ringing cyan shockwaves!",
      stage: (t) => (
        <>
          <group key="leo-pelt" position={on(PLACE.square, -2.0, 0, 0.2)}>
            <WoolBootLeo rotationY={0.85} pose={throwPose((t * 1.6) % 1)} face="grin" />
          </group>
          <group key="r-pelt-a" position={on(PLACE.square, 1.4, Math.abs(Math.sin(t * 9)) * 0.12, 1.4)}>
            <IronRaider captain rotationY={-0.8} animation="panic" face="fear" time={fastClock(t, 2.4)} />
          </group>
          <group key="r-pelt-b" position={on(PLACE.square, 2.3, Math.abs(Math.sin(t * 9 + 1)) * 0.12, 2.4)}>
            <IronRaider rotationY={-0.8} animation="panic" face="fear" time={fastClock(t, 2.4, 0.4)} />
          </group>
          <SculkRing position={on(PLACE.square, 1.6, 1.7, 1.6)} progress={(t * 1.8) % 1} scale={1.3} />
          <Puffs position={on(PLACE.square, 1.8, 1.7, 1.8)} color="#ffffff" count={14} size={0.2} />
        </>
      ),
    },

    // ---- 5.roar (2.57s) -> THUNDEROUS WARDEN ROAR & FULL-SPEED CHARGE! ----
    {
      cue: "5.roar",
      ...cam.push({ on: on(PLACE.square, 0.3, 1.6, 0.4), dist: 12.2, to: 10.6, yaw: -14, pitch: 7, fov: 52, ease: "outExpo" }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "ROOOAAAR!! GIANT CHARGES!", color: "#38f5ff" } },
      impacts: [{ at: 0.25, amp: 0.28, dur: 0.36 }],
      subjects: [subProp("warden-charge", [0, 1.5, 0], [1.7, 2.7, 1.4])],
      note: "EARTH-SHAKING ROAR!! The towering blind giant unleashes a sonic roar and charges thunderously after the noisy raiders!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0, 0, -1.0), on(PLACE.square, 0.6, 0, 1.8), t, 0.25, 2.4);
        return (
          <>
            <group key="warden-charge" position={w.position}>
              <WardenGiant rotationY={w.rotationY} stride={w.animDistance * 1.4} roar={1} t={t} scale={1.1} />
            </group>
            <Puffs position={w.position} color="#38f5ff" count={18} size={0.28} />
          </>
        );
      },
    },

    // ---- 5.flee (2.47s) -> Hilarious triumphant chase: All 4 iron raiders sprint screaming down the escape road toward camera! ----
    {
      cue: "5.flee",
      ...cam.push({ on: on(PLACE.hill, 0, 1.35, 1.2), dist: 12.6, to: 10.6, yaw: 14, pitch: 10, fov: 50 }),
      zone: "hill",
      look: "overworld-sunset",
      hud: { banner: { text: "ALL 4 RAIDERS FLED IN PANIC!", color: "#4ce87a" } },
      subjects: [subActor("flee-1"), subActor("flee-2")],
      note: "Victory chase! All four clanking iron raiders sprint screaming face-first out past the gate with the towering Warden charging behind them!",
      stage: (t) => {
        const f1 = moveBetween(on(PLACE.hill, -0.75, 0, -2.0), on(PLACE.hill, -0.75, 0, 3.6), t, 0, 2.35);
        const f2 = moveBetween(on(PLACE.hill, 0.75, 0, -2.6), on(PLACE.hill, 0.75, 0, 3.0), t, 0, 2.35);
        const fw = moveBetween(on(PLACE.hill, 0, 0, -5.0), on(PLACE.hill, 0, 0, 0.6), t, 0, 2.35);
        return (
          <>
            <group key="flee-1" position={f1.position}>
              <IronRaider captain rotationY={f1.rotationY} animation="run" animDistance={f1.animDistance * 1.4} face="fear" time={fastClock(t, 2.6)} />
            </group>
            <group key="flee-2" position={f2.position}>
              <IronRaider rotationY={f2.rotationY} animation="run" animDistance={f2.animDistance * 1.4} face="fear" time={fastClock(t, 2.6, 0.3)} />
            </group>
            <WardenGiant position={fw.position} rotationY={0} stride={fw.animDistance * 1.3} roar={0.7} t={t} scale={1.08} />
          </>
        );
      },
    },
  ],
});
