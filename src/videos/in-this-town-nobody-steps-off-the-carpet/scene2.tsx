import {
  AcousticRing,
  IronRaider,
  PLACE,
  Puffs,
  ROBE,
  Villager,
  WardenGiant,
  WoolBootHero,
  cam,
  ease,
  fastClock,
  moveBetween,
  on,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 3 Scene 2 (12 cues -> 24 CONTINUOUS GOLDEN-SUNSET CLIMAX CUTS, ~1.22s/cut!):
 * 4 authentic Pillager-based IronRaiders march through the gate -> Heavy iron boots clang stone ->
 * Captain laughs & mocks villagers -> Blue acoustic rings blast into the well ->
 * Three piercing shrieks -> Massive twin horns rise -> Sculpted WardenGiant climbs into the square ->
 * Thumping blue soul core -> Villagers freeze flat -> Kid slips onto stone -> SNAP! Horns lock on kid!!
 * Continuous `overworld-sunset` lighting throughout!
 * Cues: 4.dusk .. 4.snap
 */
export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The Giant Wakes",
  shots: [
    // ---- 4.dusk (2.40s) -> 2 dramatic entrance cuts: 4 Armored IronRaiders marching through Village Gate! ----
    {
      cue: "4.dusk",
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 6.8), dist: 12.6, to: 10.8, yaw: 164, pitch: 11, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "FOUR IRON RAIDERS STORMED THE GATE!", color: "#ff443a" } },
      subjects: [subActor("raid-cap0"), subActor("raid-b0")],
      note: "Cut 1: Golden sunset — 4 authentic Pillager IronRaiders with riveted helmets march straight into frame!",
      stage: (t) => {
        const wc = moveBetween(on(PLACE.town, -0.75, 0, 8.8), on(PLACE.town, -0.75, 0, 5.4), t, 0, 1.2);
        const wb = moveBetween(on(PLACE.town, 0.85, 0, 9.2), on(PLACE.town, 0.85, 0, 5.8), t, 0, 1.2);
        const w2 = moveBetween(on(PLACE.town, -2.1, 0, 9.6), on(PLACE.town, -2.1, 0, 6.6), t, 0, 1.2);
        const w3 = moveBetween(on(PLACE.town, 2.1, 0, 9.8), on(PLACE.town, 2.1, 0, 6.8), t, 0, 1.2);
        return (
          <>
            <group key="raid-cap0" position={wc.position}>
              <IronRaider chief rotationY={wc.rotationY} walk={wc.animDistance} crossbow />
            </group>
            <group key="raid-b0" position={wb.position}>
              <IronRaider n={1} rotationY={wb.rotationY} walk={wb.animDistance} crossbow />
            </group>
            <IronRaider n={2} position={w2.position} rotationY={w2.rotationY} walk={w2.animDistance} />
            <IronRaider n={3} position={w3.position} rotationY={w3.rotationY} walk={w3.animDistance} />
          </>
        );
      },
    },
    {
      cue: "4.dusk",
      cut: 1.2,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 4.8), facing: Math.PI, dist: 5.4, to: 4.3, side: 24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("raid-cap-cu")],
      note: "Cut 2: Menacing low close-up on the crimson-plumed IronRaider Captain aiming his crossbow!",
      stage: (t) => (
        <group key="raid-cap-cu" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 5)) * 0.05, 4.8)}>
          <IronRaider chief rotationY={Math.PI} armR={-1.35} crossbow talk={0.6} />
        </group>
      ),
    },

    // ---- 4.iron (2.50s) -> 2 crunchy boot-stomp cuts: Heavy iron sabatons slamming bare cobble -> acoustic ring! ----
    {
      cue: "4.iron",
      ...cam.push({ on: on(PLACE.town, 1.8, 0.95, 4.0), dist: 8.6, to: 7.2, yaw: 158, pitch: 15, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.45, amp: 0.16, dur: 0.2 }],
      hud: { banner: { text: "CLANG!! IRON BOOTS ON BARE STONE!", color: "#ff9f43" } },
      subjects: [subActor("raid-stomp1")],
      note: "Cut 1: Low front-impact shot — heavy steel boots slam straight onto bare stone sending sparks!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 1.8, 0, 5.0), on(PLACE.town, 1.8, 0, 3.2), t, 0, 1.15);
        return (
          <>
            <group key="raid-stomp1" position={w.position}>
              <IronRaider n={1} rotationY={w.rotationY} walk={w.animDistance * 1.4} crossbow />
            </group>
            <AcousticRing position={on(PLACE.town, 1.8, 0, 3.5)} progress={ramp(t, 0.2, 1.1)} maxRadius={2.2} />
          </>
        );
      },
    },
    {
      cue: "4.iron",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.town, -1.8, 0.95, 3.8), dist: 8.6, to: 7.2, yaw: -158, pitch: 15, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.4, amp: 0.16, dur: 0.2 }],
      subjects: [subActor("raid-stomp2")],
      note: "Cut 2: Second raider stomps loudly on the west cobblestone — cyan shockwave pulses out!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, -1.8, 0, 4.8), on(PLACE.town, -1.8, 0, 3.0), t, 0, 1.15);
        return (
          <>
            <group key="raid-stomp2" position={w.position}>
              <IronRaider n={2} rotationY={w.rotationY} walk={w.animDistance * 1.4} crossbow />
            </group>
            <AcousticRing position={on(PLACE.town, -1.8, 0, 3.2)} progress={ramp(t, 0.15, 1.1)} maxRadius={2.2} />
          </>
        );
      },
    },

    // ---- 4.laugh (2.43s) -> 2 cuts: Captain sneers stomping across the red carpet -> terrified villagers gasp! ----
    {
      cue: "4.laugh",
      ...cam.push({ on: on(PLACE.town, 0, 1.15, 2.6), dist: 8.2, to: 6.8, yaw: 162, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("cap-laugh")],
      note: "Cut 1: Raider Captain stomps arrogantly down the red wool straight toward camera laughing loud!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 3.8), on(PLACE.town, 0, 0, 1.8), t, 0, 1.05);
        return (
          <>
            <group key="cap-laugh" position={w.position}>
              <IronRaider chief rotationY={w.rotationY} walk={w.animDistance} cheer={w.moving ? 0 : 0.7} talk={1} />
            </group>
            <Puffs position={on(PLACE.town, 0, 0.25, 2.0)} color="#d93838" count={10} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "4.laugh",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.town, -2.8, 1.1, 0), dist: 6.8, to: 5.6, yaw: 26, pitch: 10, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("vil-gasp1"), subActor("vil-gasp2")],
      note: "Cut 2: Terrified villagers cower back on the west red carpet covering their ears!",
      stage: (t) => (
        <>
          <group key="vil-gasp1" position={on(PLACE.town, -3.4, Math.abs(Math.sin(t * 7)) * 0.05, 0)}>
            <Villager rotationY={1.4} robe={ROBE.friend} lean={0.22} hmm={1} />
          </group>
          <group key="vil-gasp2" position={on(PLACE.town, -2.2, Math.abs(Math.sin(t * 7 + 1)) * 0.05, 0)}>
            <Villager rotationY={1.4} robe={ROBE.white} lean={0.25} />
          </group>
        </>
      ),
    },

    // ---- 4.mock (2.23s) -> 2 cuts: Captain taunting "COWARDS HOPPING ON YARN!" -> Hero warns him silently! ----
    {
      cue: "4.mock",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 1.8), facing: Math.PI, dist: 5.2, to: 4.1, side: -24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: '"COWARDS HOPPING ON YARN!"', color: "#ff5548" } },
      subjects: [subActor("cap-mock")],
      note: "Cut 1: Raider Captain roars mocking the quiet town — totally oblivious to the well behind him!",
      stage: (t) => (
        <group key="cap-mock" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 6)) * 0.08, 1.8)}>
          <IronRaider chief rotationY={Math.PI} cheer={0.85} talk={1} crossbow />
        </group>
      ),
    },
    {
      cue: "4.mock",
      cut: 1.1,
      ...cam.front({ actor: on(PLACE.town, 2.8, 0, 0), facing: -1.4, dist: 5.2, to: 4.2, side: 20, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-warn")],
      note: "Cut 2: Hero watches wide-eyed from the east carpet — the raiders just woke it up!",
      stage: (t) => (
        <group key="hero-warn" position={on(PLACE.town, 2.8, Math.abs(Math.sin(t * 5)) * 0.04, 0)}>
          <WoolBootHero rotationY={-1.4} animation="panic" face="scared" time={fastClock(t, 2.2)} />
        </group>
      ),
    },

    // ---- 4.stomp (2.67s) -> 2 sweeping acoustic cuts: Bright blue rings blast straight from boots into the Well! ----
    {
      cue: "4.stomp",
      ...cam.push({ on: on(PLACE.town, 0, 0.95, 0.2), dist: 11.6, to: 10.4, yaw: 144, pitch: 15, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "BLUE SOUND RINGS HIT THE WELL!!", color: "#2ae8ff" } },
      impacts: [{ at: 0.4, amp: 0.16, dur: 0.22 }],
      subjects: [subActor("stomp-cap"), subProp("ring-wave", [0, 0.2, 0], [1.1, 0.3, 1.1])],
      note: "Cut 1: Every clanging iron boot sends bright glowing cyan shockwaves racing toward the stone well!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 1.8), on(PLACE.town, 0, 0, 0.9), t, 0, 1.2);
        return (
          <>
            <group key="stomp-cap" position={w.position}>
              <IronRaider chief rotationY={w.rotationY} walk={w.animDistance * 1.4} crossbow />
            </group>
            <group key="ring-wave" position={on(PLACE.town, 0, 0.15, 0.8 - ease(ramp(t, 0, 1.2)) * 2.1)}>
              <AcousticRing position={[0, 0, 0]} progress={ramp(t, 0, 1.2)} maxRadius={1.4} />
            </group>
          </>
        );
      },
    },
    {
      cue: "4.stomp",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.town, 0, 0.75, -4.6), dist: 8.2, to: 6.8, yaw: -16, pitch: 38, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subProp("well-ping", [0, 0.3, 0], [1.0, 0.6, 1.0])],
      note: "Cut 2: The cyan sound ring slams straight into the mossy well shaft — sculk sparks erupt!",
      stage: (t) => (
        <group key="well-ping" position={on(PLACE.town, 0, 0.45 + ease(ramp(t, 0, 1.15)) * 0.6, -4.6)}>
          <AcousticRing position={[0, 0.2, 0]} progress={ramp(t, 0, 1.1)} maxRadius={1.3} />
          <Puffs position={[0, 0.4, 0]} color="#2ae8ff" count={16} size={0.22} />
        </group>
      ),
    },

    // ---- 4.shriek (2.40s) -> 2 shake-impact cuts: THREE SHARP SHRIEKS erupt from the pit -> Raiders freeze! ----
    {
      cue: "4.shriek",
      ...cam.push({ on: on(PLACE.town, 0, 1.4, -4.6), dist: 9.8, to: 8.4, yaw: 14, pitch: 18, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.25, amp: 0.24, dur: 0.25 }, { at: 0.75, amp: 0.24, dur: 0.25 }],
      hud: { banner: { text: "SHRIEK!! SHRIEK!! SHRIEK!!", color: "#2ae8ff" } },
      subjects: [subProp("shriek-plume", [0, 0.6, 0], [1.1, 1.1, 1.1])],
      note: "Cut 1: Three piercing sculk shrieks blast upward out of the mossy stone well!",
      stage: (t) => (
        <group key="shriek-plume" position={on(PLACE.town, 0, 0.6 + ease(ramp(t, 0, 1.1)) * 1.1, -4.6)}>
          <AcousticRing position={[0, 0.2, 0]} progress={(t * 2.2) % 1} maxRadius={1.8} />
          <Puffs position={[0, 0.5, 0]} color="#38ecff" count={20} size={0.26} />
        </group>
      ),
    },
    {
      cue: "4.shriek",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 1.9), dist: 9.2, to: 7.8, yaw: 162, pitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("cap-freeze"), subActor("raid-freeze")],
      note: "Cut 2: The laughing raiders stop dead cold staring wide-eyed toward the rumbling stone well!",
      stage: (t) => (
        <>
          <group key="cap-freeze" position={on(PLACE.town, -0.8, Math.abs(Math.sin(t * 9)) * 0.05, 1.8)}>
            <IronRaider chief rotationY={Math.PI} crossbow />
          </group>
          <group key="raid-freeze" position={on(PLACE.town, 0.85, Math.abs(Math.sin(t * 9 + 1)) * 0.05, 2.0)}>
            <IronRaider n={1} rotationY={Math.PI} crossbow />
          </group>
        </>
      ),
    },

    // ---- 4.climb (2.37s) -> 2 bone-chilling reveal cuts: Twin glowing curved horns emerge -> Warden drags up! ----
    {
      cue: "4.climb",
      ...cam.push({ on: on(PLACE.town, 0, 1.4, -4.6), dist: 7.4, to: 5.8, yaw: -22, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.4, amp: 0.2, dur: 0.24 }],
      hud: { banner: { text: "TWO MASSIVE HORNS ROSE UP!!", color: "#2ae8ff" } },
      subjects: [subProp("warden-rise1", [0, 1.4, 0], [1.8, 2.4, 1.4])],
      note: "Cut 1: Two massive glowing turquoise acoustic horns burst straight up out of the stone well!",
      stage: (t) => (
        <group key="warden-rise1" position={on(PLACE.town, 0, 0, -4.6)}>
          <WardenGiant position={[0, 0, 0]} rise={0.38 + ease(ramp(t, 0, 1.15)) * 0.35} pulse={t} />
          <Puffs position={[0, 1.0, 0]} color="#2ae8ff" count={14} size={0.22} />
        </group>
      ),
    },
    {
      cue: "4.climb",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.town, 0, 1.85, -4.2), dist: 8.6, to: 7.2, yaw: 24, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subProp("warden-rise2", [0, 1.8, 0], [1.8, 3.2, 1.4])],
      note: "Cut 2: Broad sculk shoulders haul straight out of the shaft towering above the cottages!",
      stage: (t) => (
        <group key="warden-rise2" position={on(PLACE.town, 0, 0, -4.4)}>
          <WardenGiant position={[0, 0, 0]} rise={0.72 + ease(ramp(t, 0, 1.1)) * 0.28} pulse={t} />
        </group>
      ),
    },

    // ---- 4.warden (2.77s) -> 2 epic hero-monster cuts: Full towering WardenGiant steps onto sunlit square! ----
    {
      cue: "4.warden",
      ...cam.crane({ on: on(PLACE.town, 0, 1.9, -2.5), dist: 11.4, toDist: 9.2, yaw: -16, fromPitch: 18, toPitch: 6, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "THE BLIND GIANT CLIMBED OUT!!", color: "#38ecff" } },
      impacts: [{ at: 0.55, amp: 0.22, dur: 0.24 }],
      subjects: [subProp("warden-step", [0, 1.8, 0], [1.8, 3.4, 1.4])],
      note: "Cut 1: Low heroic crane-down as the colossal sculpted WardenGiant steps heavily onto the sunlit town square!",
      stage: (t) => {
        const z = -3.4 + ease(ramp(t, 0, 1.3)) * 1.4;
        return (
          <group key="warden-step" position={on(PLACE.town, 0, 0, z)}>
            <WardenGiant position={[0, 0, 0]} rise={1} pulse={t} stride={t * 1.6} />
          </group>
        );
      },
    },
    {
      cue: "4.warden",
      cut: 1.4,
      ...cam.push({ on: on(PLACE.town, 0, 1.9, -2.0), dist: 7.8, to: 6.4, yaw: 20, pitch: 4, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subProp("warden-tower", [0, 1.8, 0], [1.8, 3.4, 1.4])],
      note: "Cut 2: Dramatic low-angle gaze up at the sculpted blind giant framed against colorful HarvestBunting!",
      stage: (t) => (
        <group key="warden-tower" position={on(PLACE.town, 0, 0, -2.0)}>
          <WardenGiant position={[0, 0, 0]} rise={1} pulse={t} roar={0.25} />
        </group>
      ),
    },

    // ---- 4.heart (2.63s) -> 2 intense macro cuts: Throbbing glowing cyan soul heart inside ribcage! ----
    {
      cue: "4.heart",
      ...cam.push({ on: on(PLACE.town, 0, 1.9, -2.0), dist: 8.2, to: 6.8, yaw: -12, pitch: 5, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.35, amp: 0.14, dur: 0.16 }, { at: 0.95, amp: 0.14, dur: 0.16 }],
      hud: { banner: { text: "THUMP... THUMP... WAR DRUM!!", color: "#38ecff" } },
      subjects: [subProp("warden-heart1", [0, 1.9, 0], [1.4, 2.0, 1.1])],
      note: "Cut 1: Tight heartbeat push straight onto the Warden's glowing cyan soul ribcage pulsing like a war drum!",
      stage: (t) => (
        <group key="warden-heart1" position={on(PLACE.town, 0, 0, -2.0)}>
          <WardenGiant position={[0, 0, 0]} rise={1} pulse={t * 1.6} />
          <Puffs position={[0, 1.95, 0.55]} color="#38ecff" count={10} size={0.16} />
        </group>
      ),
    },
    {
      cue: "4.heart",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 2.2), dist: 10.6, to: 9.2, yaw: 14, pitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("raid-scared1"), subActor("raid-scared2")],
      note: "Cut 2: Even the heavily armored IronRaiders turn and scramble back trembling at the booming heartbeat!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, -0.85, 0, 1.6), on(PLACE.town, -0.95, 0, 2.7), t, 0, 1.1);
        const w2 = moveBetween(on(PLACE.town, 0.85, 0, 1.6), on(PLACE.town, 0.95, 0, 2.7), t, 0, 1.1);
        return (
          <>
            <group key="raid-scared1" position={w1.position}>
              <IronRaider chief rotationY={w1.rotationY} walk={w1.animDistance} crossbow />
            </group>
            <group key="raid-scared2" position={w2.position}>
              <IronRaider n={1} rotationY={w2.rotationY} walk={w2.animDistance} crossbow />
            </group>
          </>
        );
      },
    },

    // ---- 4.freeze (2.30s) -> 2 breathless cuts: Every villager freezes flat along the red wool carpet! ----
    {
      cue: "4.freeze",
      ...cam.push({ on: on(PLACE.town, -3.2, 1.1, 0), dist: 7.4, to: 6.2, yaw: 26, pitch: 11, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "EVERYONE FROZE DEAD SILENT!", color: "#ffe45e" } },
      subjects: [subActor("frz-v1"), subActor("frz-v2")],
      note: "Cut 1: Villagers freeze completely motionless on the red wool holding their breath!",
      stage: (t) => (
        <>
          <group key="frz-v1" position={on(PLACE.town, -3.8, Math.abs(Math.sin(t * 2)) * 0.015, 0)}>
            <Villager rotationY={1.5} robe={ROBE.friend} />
          </group>
          <group key="frz-v2" position={on(PLACE.town, -2.5, Math.abs(Math.sin(t * 2 + 1)) * 0.015, 0)}>
            <Villager rotationY={1.5} robe={ROBE.elder} />
          </group>
        </>
      ),
    },
    {
      cue: "4.freeze",
      cut: 1.15,
      ...cam.front({ actor: on(PLACE.town, 3.0, 0, 0), facing: -1.4, dist: 5.2, to: 4.2, side: -22, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-freeze")],
      note: "Cut 2: Hero holds dead still on the east carpet watching every tiny move!",
      stage: (t) => (
        <group key="hero-freeze" position={on(PLACE.town, 3.0, Math.abs(Math.sin(t * 2)) * 0.015, 0)}>
          <WoolBootHero rotationY={-1.4} animation="crouch" face="scared" time={fastClock(t, 1.5)} />
        </group>
      ),
    },

    // ---- 4.kid (2.07s) -> Heart-stopping cut: Little kid slips one tiny foot off red carpet onto bare stone! ----
    {
      cue: "4.kid",
      ...cam.push({ on: on(PLACE.town, -2.4, 0.9, 1.5), dist: 5.8, to: 4.5, yaw: 24, pitch: 16, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.65, amp: 0.14, dur: 0.18 }],
      hud: { banner: { text: "A KID SLIPPED ONTO BARE STONE!!", color: "#ff443a" } },
      subjects: [subActor("slip-kid")],
      note: "Heart-stopping slip! A little villager kid slides off the golden carpet rim onto bare stone — CLACK!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, -2.4, 0, 0.6), on(PLACE.town, -2.4, 0, 1.85), t, 0, 1.0);
        return (
          <>
            <group key="slip-kid" position={w.position}>
              <Villager rotationY={w.rotationY} robe={ROBE.brown} kid walk={w.animDistance} tilt={0.28} />
            </group>
            <AcousticRing position={on(PLACE.town, -2.4, 0, 1.85)} progress={ramp(t, 0.55, 1.8)} maxRadius={1.9} />
          </>
        );
      },
    },

    // ---- 4.snap (2.73s) -> 2 TERRIFYING WHIP CUTS: CLICK!! Massive twin horns SNAP straight toward the shaking kid! ----
    {
      cue: "4.snap",
      ...cam.dollyZoom({ on: on(PLACE.town, 0, 2.35, -2.0), dist: 6.4, to: 4.8, yaw: -16, pitch: 6, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.25, amp: 0.24, dur: 0.26 }],
      hud: { banner: { text: "CLICK!! HORNS SNAPPED AT THE KID!!", color: "#2ae8ff" } },
      subjects: [subProp("warden-snap", [0, 2.1, 0], [1.8, 2.4, 1.4])],
      note: "Cut 1: Dolly-zoom terror! CLICK — both massive cyan acoustic horns SNAP locked straight toward the kid!",
      stage: (t) => (
        <group key="warden-snap" position={on(PLACE.town, 0, 0, -2.0)}>
          <WardenGiant position={[0, 0, 0]} rise={1} headYaw={-ease(ramp(t, 0.08, 0.35)) * 0.72} pulse={t * 2.0} roar={0.45} />
          <Puffs position={[0, 2.8, 0.2]} color="#2ae8ff" count={12} size={0.18} />
        </group>
      ),
    },
    {
      cue: "4.snap",
      cut: 1.35,
      ...cam.front({ actor: on(PLACE.town, -2.4, 0, 1.85), facing: 0.5, dist: 5.0, to: 3.9, side: 20, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("kid-shake")],
      note: "Cut 2: Little villager kid trembles frozen in place as the giant's shadow falls over them!",
      stage: (t) => (
        <group key="kid-shake" position={on(PLACE.town, -2.4 + Math.sin(t * 28) * 0.03, 0, 1.85)}>
          <Villager rotationY={0.5} robe={ROBE.brown} kid lean={0.28} />
        </group>
      ),
    },
  ],
});
