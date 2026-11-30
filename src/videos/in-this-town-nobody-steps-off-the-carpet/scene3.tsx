import {
  AcousticRing,
  BreadLoaf,
  GuardianGiftPile,
  IronRaider,
  PLACE,
  Puffs,
  ROBE,
  SnowballProp,
  Villager,
  WardenGiant,
  WoolBootHero,
  cam,
  ease,
  faceTo,
  fastClock,
  kneelPose,
  moveBetween,
  on,
  ramp,
  storyScene,
  subActor,
  subProp,
  throwSnowballPose,
  timing,
} from "./kit";

/**
 * Remaster 3 Scene 3 (19 cues -> 30 HEROIC CLIMAX & HEARTWARMING GUARDIAN FINALE CUTS, ~1.48s/cut!):
 * Hero's "Wait — it's blind!" realization -> Silent wool-boot sprint to snow trough ->
 * Scoops white snowballs -> Throws snowball hard -> CLANG!! Captain's iron helmet rings! ->
 * Warden spins right on cue -> Pelting all 4 helmets -> Giant ROAR & charge! ->
 * Raiders drop crossbows & flee up sunset hill -> Dead silent return -> Sniffs wool boots ->
 * Slowly kneels placing 3 bright blue diamonds + tiny carved wooden sword ->
 * Red carpet leads to well rim -> Peaceful bread-sharing guardian finale + Subscribe!
 * Continuous warm `overworld-sunset` lighting throughout!
 * Cues: 5.small .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Our Silent Guardian",
  shots: [
    // ---- 5.small (1.80s) -> Determined Hero holds up empty hands — no armor, no sword! ----
    {
      cue: "5.small",
      ...cam.front({ actor: on(PLACE.town, 3.0, 0, 0), facing: -1.4, dist: 5.2, to: 4.1, side: 22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-small")],
      note: "Hero glances down at empty hands — no iron armor, no real sword, just quick wits!",
      stage: (t) => (
        <group key="hero-small" position={on(PLACE.town, 3.0, Math.abs(Math.sin(t * 5)) * 0.04, 0)}>
          <WoolBootHero rotationY={-1.4} animation="shrug" face="brave" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 5.fact (2.70s) -> 2 clever lightbulb cuts: Hero snaps eyes onto SNOW trough -> Warden's glowing ears! ----
    {
      cue: "5.fact",
      ...cam.front({ actor: on(PLACE.town, 3.0, 0, 0), facing: -1.4, dist: 4.8, to: 3.9, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "WAIT — IT HUNTS THE LOUDEST SOUND!", color: "#ffe45e" } },
      subjects: [subActor("hero-idea")],
      note: "Cut 1: EUREKA! Hero points sharply — that giant is blind and chases the loudest clang!",
      stage: (t) => (
        <group key="hero-idea" position={on(PLACE.town, 3.0, Math.abs(Math.sin(t * 6)) * 0.08, 0)}>
          <WoolBootHero rotationY={-1.8} animation="point" face="grin" time={fastClock(t, 2.2)} />
        </group>
      ),
    },
    {
      cue: "5.fact",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.town, 3.8, 0.9, -4.5), dist: 6.8, to: 5.6, yaw: -16, pitch: 22, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subProp("snow-target", [0, 0.35, 0], [0.8, 0.6, 0.8])],
      note: "Cut 2: Whip-push straight onto the elders' white SNOW block trough gleaming beside the well!",
      stage: (t) => (
        <group key="snow-target" position={on(PLACE.town, 3.8, 0.9 + Math.abs(Math.sin(t * 6)) * 0.14, -4.5)}>
          <Puffs position={[0, 0.25, 0]} color="#e0f6ff" count={12} size={0.18} />
        </group>
      ),
    },

    // ---- 5.silent (2.40s) -> 2 action sprint cuts: Hero sprints dead-silently in wool boots straight across stone! ----
    {
      cue: "5.silent",
      ...cam.push({ on: on(PLACE.town, 2.5, 1.05, -1.6), dist: 8.6, to: 7.2, yaw: -146, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "SILENT WOOL-BOOT SPRINT!", color: "#52d1ff" } },
      subjects: [subActor("hero-sprint")],
      note: "Cut 1: Soft wool muffles every step — Hero dashes silently across bare cobble straight toward the snow trough!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 2.5, 0, -0.2), on(PLACE.town, 2.5, 0, -2.9), t, 0, 1.15);
        return (
          <group key="hero-sprint" position={w.position}>
            <WoolBootHero rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.4} face="brave" time={fastClock(t, 2.6)} />
          </group>
        );
      },
    },
    {
      cue: "5.silent",
      cut: 1.2,
      ...cam.push({ on: on(PLACE.town, 2.5, 0.95, -3.1), dist: 7.2, to: 6.0, yaw: -178, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-boots-run")],
      note: "Cut 2: Low kinetic front-angle on the fluffy white wool boots gliding silently over stone!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 2.5, 0, -2.5), on(PLACE.town, 2.5, 0, -3.7), t, 0, 1.05);
        return (
          <group key="hero-boots-run" position={w.position}>
            <WoolBootHero rotationY={w.rotationY} animation={w.moving ? "run" : "crouch"} animDistance={w.animDistance * 1.3} face="brave" time={fastClock(t, 2.5)} />
          </group>
        );
      },
    },

    // ---- 5.grab (2.63s) -> 2 cuts: Hero kneels scooping snowballs -> stands up armed with snowballs in BOTH hands! ----
    {
      cue: "5.grab",
      ...cam.push({ on: on(PLACE.town, 3.0, 0.95, -3.9), dist: 6.8, to: 5.6, yaw: 26, pitch: 15, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-scoop"), subProp("scoop-ball", [0, 0.15, 0], [0.35, 0.35, 0.35])],
      note: "Cut 1: Hero drops down beside the trough scooping bright white snowballs from the frosty snow pile!",
      stage: (t) => {
        const k = 0.15 + ease(ramp(t, 0, 0.9)) * 0.75;
        return (
          <>
            <group key="hero-scoop" position={on(PLACE.town, 2.55, 0, -3.8)}>
              <WoolBootHero rotationY={1.1} pose={kneelPose(k, true)} face="brave" />
            </group>
            <group key="scoop-ball" position={on(PLACE.town, 3.25 - ease(ramp(t, 0.3, 1.1)) * 0.45, 0.8 + ease(ramp(t, 0.3, 1.1)) * 0.55, -4.15)}>
              <SnowballProp position={[0, 0, 0]} scale={1.2} />
            </group>
            <Puffs position={on(PLACE.town, 3.5, 0.95, -4.4)} color="#ffffff" count={12} size={0.16} />
          </>
        );
      },
    },
    {
      cue: "5.grab",
      cut: 1.3,
      ...cam.front({ actor: on(PLACE.town, 2.6, 0, -3.2), facing: -0.45, dist: 5.2, to: 4.2, side: -24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-armed")],
      note: "Cut 2: Hero spins back toward the raiders gripping bright white snowballs ready to launch!",
      stage: (t) => (
        <>
          <group key="hero-armed" position={on(PLACE.town, 2.6, Math.abs(Math.sin(t * 6)) * 0.05, -3.2)}>
            <WoolBootHero rotationY={-0.45} animation="cheer" face="brave" time={fastClock(t, 2.2)} />
          </group>
          <SnowballProp position={on(PLACE.town, 2.2, 1.55, -2.9)} scale={1.15} />
          <SnowballProp position={on(PLACE.town, 2.9, 1.55, -2.9)} scale={1.15} />
        </>
      ),
    },

    // ---- 5.throw (1.90s) -> Athletic pitch! White snowball streaks across the sunset square! ----
    {
      cue: "5.throw",
      ...cam.push({ on: on(PLACE.town, 1.3, 1.25, -0.8), dist: 12.8, to: 11.4, yaw: 18, pitch: 12, fov: 50, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "DIRECT SNOWBALL PITCH!!", color: "#9beeff" } },
      subjects: [subActor("hero-pitch"), subProp("snow-fly", [0, 0.12, 0], [0.4, 0.4, 0.4])],
      note: "Hero winds back and fires a crisp white snowball straight at the Raider Captain's shiny iron helmet!",
      stage: (t) => {
        const fly = ease(ramp(t, 0.4, 1.6));
        return (
          <>
            <group key="hero-pitch" position={on(PLACE.town, 2.4, 0, -2.8)}>
              <WoolBootHero rotationY={faceTo([2.4, 0, -2.8], [0, 0, 2.0])} pose={throwSnowballPose(ramp(t, 0, 1.2))} face="brave" />
            </group>
            <group key="snow-fly" position={on(PLACE.town, 2.1 - fly * 1.9, 1.65 + Math.sin(fly * Math.PI) * 0.55, -2.4 + fly * 3.8)}>
              <SnowballProp position={[0, 0, 0]} scale={1.25} />
            </group>
          </>
        );
      },
    },

    // ---- 5.clang (2.47s) -> 2 BULLSEYE IMPACT CUTS: CLANG!! Helmet flashes bright gold -> Giant cyan ring blasts! ----
    {
      cue: "5.clang",
      ...cam.push({ on: on(PLACE.town, 0, 1.05, 2.2), dist: 7.4, to: 6.2, yaw: 160, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.25, amp: 0.24, dur: 0.26 }],
      hud: { banner: { text: "CLANG!! LOUD METAL RANG OUT!!", color: "#ffd84d" } },
      subjects: [subActor("cap-clang")],
      note: "Cut 1: BULLSEYE!! Snowball smacks the Captain's iron helmet — bright sparks & loud metal CLANG!",
      stage: (t) => (
        <>
          <group key="cap-clang" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 10)) * 0.06, 2.2)}>
            <IronRaider chief rotationY={Math.PI} clangGlow={1 - ramp(t, 0.2, 1.1)} lean={-0.18} />
          </group>
          <AcousticRing position={on(PLACE.town, 0, 1.6, 2.2)} progress={ramp(t, 0.15, 1.15)} maxRadius={2.0} />
          <Puffs position={on(PLACE.town, 0, 1.85, 2.2)} color="#ffe875" count={16} size={0.22} />
        </>
      ),
    },
    {
      cue: "5.clang",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.town, 0, 1.2, 0.4), dist: 11.6, to: 10.2, yaw: 16, pitch: 14, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subProp("clang-wave", [0, 0.3, 0], [1.2, 0.4, 1.2])],
      note: "Cut 2: Huge echoing sound ring blasts straight from the clanging helmet back toward the Warden!",
      stage: (t) => (
        <group key="clang-wave" position={on(PLACE.town, 0, 0.85, 1.8 - ease(ramp(t, 0, 1.1)) * 3.4)}>
          <AcousticRing position={[0, 0, 0]} progress={ramp(t, 0, 1.1)} maxRadius={1.6} />
        </group>
      ),
    },

    // ---- 5.turn (1.87s) -> RIGHT ON CUE!! Warden snaps away from the kid locking straight onto the raiders! ----
    {
      cue: "5.turn",
      ...cam.push({ on: on(PLACE.town, 0, 2.1, -2.0), dist: 7.4, to: 5.8, yaw: -20, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.35, amp: 0.18, dur: 0.22 }],
      hud: { banner: { text: "THE GIANT SPUN RIGHT ON CUE!!", color: "#4ce87a" } },
      subjects: [subProp("warden-spin", [0, 1.8, 0], [1.8, 3.2, 1.4])],
      note: "YES!! Warden whips its giant horns away from the shaking kid and locks straight onto the raiders!",
      stage: (t) => (
        <group key="warden-spin" position={on(PLACE.town, 0, 0, -2.0)}>
          <WardenGiant position={[0, 0, 0]} rise={1} headYaw={-0.72 + ease(ramp(t, 0.1, 0.55)) * 0.72} pulse={t * 2.2} roar={0.55} />
          <Puffs position={[0, 2.7, 0.3]} color="#2ae8ff" count={12} size={0.18} />
        </group>
      ),
    },

    // ---- 5.pelt (2.57s) -> 2 fast comic action cuts: Rapid snowball barrage -> all 4 iron helmets clanging! ----
    {
      cue: "5.pelt",
      ...cam.push({ on: on(PLACE.town, 2.4, 1.2, -2.2), dist: 6.2, to: 5.0, yaw: 26, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "CLANG! CLANG! ALL FOUR HELMETS!!", color: "#ffd84d" } },
      subjects: [subActor("hero-rapid")],
      note: "Cut 1: Hero rapid-fires white snowballs across the square like a baseball pitcher!",
      stage: (t) => (
        <>
          <group key="hero-rapid" position={on(PLACE.town, 2.85, 0, -3.0)}>
            <WoolBootHero rotationY={faceTo([2.85, 0, -3.0], [0, 0, 2.2])} pose={throwSnowballPose((t * 1.9) % 1)} face="grin" />
          </group>
          <SnowballProp position={on(PLACE.town, 2.0 - ((t * 2) % 1) * 2.2, 1.65, -2.2 + ((t * 2) % 1) * 4.2)} scale={1.15} />
        </>
      ),
    },
    {
      cue: "5.pelt",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.town, 0, 1.35, 2.4), dist: 10.6, to: 9.0, yaw: -16, pitch: 11, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.2, amp: 0.16, dur: 0.16 }, { at: 0.65, amp: 0.16, dur: 0.16 }],
      subjects: [subActor("pelt-r1"), subActor("pelt-r2")],
      note: "Cut 2: CLANG! CLANG! All four shiny Pillager iron helmets ring like church bells!",
      stage: (t) => (
        <>
          <group key="pelt-r1" position={on(PLACE.town, -1.2, Math.abs(Math.sin(t * 11)) * 0.08, 2.4)}>
            <IronRaider chief rotationY={Math.PI} clangGlow={Math.sin(t * 14) > 0 ? 1 : 0.2} />
          </group>
          <group key="pelt-r2" position={on(PLACE.town, 1.2, Math.abs(Math.sin(t * 11 + 1)) * 0.08, 2.4)}>
            <IronRaider n={1} rotationY={Math.PI} clangGlow={Math.sin(t * 14 + 1.5) > 0 ? 1 : 0.2} />
          </group>
          <IronRaider n={2} position={on(PLACE.town, -2.5, 0, 3.2)} rotationY={Math.PI} clangGlow={0.8} />
          <IronRaider n={3} position={on(PLACE.town, 2.5, 0, 3.2)} rotationY={Math.PI} clangGlow={0.8} />
          <Puffs position={on(PLACE.town, 0, 1.85, 2.4)} color="#ffe875" count={16} size={0.22} />
        </>
      ),
    },

    // ---- 5.roar (2.57s) -> 2 TITANIC ACTION CUTS: Warden unleashes giant ROAR -> charges straight at the raiders! ----
    {
      cue: "5.roar",
      ...cam.dollyZoom({ on: on(PLACE.town, 0, 2.0, -1.8), dist: 8.6, to: 6.8, yaw: 18, pitch: 7, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      impacts: [{ at: 0.25, amp: 0.28, dur: 0.32 }],
      hud: { banner: { text: "ROOOAAARRR!! CHARGE!!", color: "#2ae8ff" } },
      subjects: [subProp("warden-roar", [0, 1.8, 0], [1.8, 3.4, 1.4])],
      note: "Cut 1: Titanic dolly-zoom! Warden throws both arms skyward roaring a shockwave across Town Square!",
      stage: (t) => (
        <group key="warden-roar" position={on(PLACE.town, 0, 0, -1.8)}>
          <WardenGiant position={[0, 0, 0]} rise={1} pulse={t * 2.5} roar={1} />
          <AcousticRing position={[0, 1.8, 0.6]} progress={ramp(t, 0.1, 1.15)} maxRadius={2.6} />
          <Puffs position={[0, 2.3, 0.5]} color="#38ecff" count={20} size={0.26} />
        </group>
      ),
    },
    {
      cue: "5.roar",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.town, 0, 1.75, 0.2), dist: 12.6, to: 11.0, yaw: -16, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subProp("warden-charge", [0, 1.8, 0], [1.6, 3.2, 1.3])],
      note: "Cut 2: Ground-shaking charge! The towering blind giant thunders straight down the square!",
      stage: (t) => {
        const z = -1.6 + ease(ramp(t, 0, 1.2)) * 3.2;
        return (
          <group key="warden-charge" position={on(PLACE.town, 0, 0, z)}>
            <WardenGiant position={[0, 0, 0]} rise={1} pulse={t * 2.4} roar={0.7} stride={t * 3.2} />
          </group>
        );
      },
    },

    // ---- 5.flee (2.47s) -> 2 triumphant comedy cuts on Sunset Hill: All 4 raiders drop crossbows & bolt up the hill! ----
    {
      cue: "5.flee",
      ...cam.push({ on: on(PLACE.hill, 0, 1.2, 0.2), dist: 12.6, to: 11.0, yaw: 162, pitch: 11, fov: 50 }),
      zone: "hill",
      look: "overworld-sunset",
      hud: { banner: { text: "ALL FOUR RAIDERS FLED IN TERROR!!", color: "#4ce87a" } },
      subjects: [subActor("flee-r1"), subActor("flee-r2")],
      note: "Cut 1: Sunset hill road — all four panicking IronRaiders ditch their crossbows and sprint straight past camera!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.hill, -0.9, 0, 2.2), on(PLACE.hill, -0.9, 0, -2.0), t, 0, 1.2);
        const w2 = moveBetween(on(PLACE.hill, 0.9, 0, 2.5), on(PLACE.hill, 0.9, 0, -1.7), t, 0, 1.2);
        return (
          <>
            <group key="flee-r1" position={w1.position}>
              <IronRaider chief rotationY={w1.rotationY} walk={w1.animDistance * 1.8} crossbow={false} cheer={0.8} />
            </group>
            <group key="flee-r2" position={w2.position}>
              <IronRaider n={1} rotationY={w2.rotationY} walk={w2.animDistance * 1.8} crossbow={false} cheer={0.8} />
            </group>
            <Puffs position={on(PLACE.hill, 0, 0.35, 1.0)} color="#e8d8b5" count={14} size={0.22} />
          </>
        );
      },
    },
    {
      cue: "5.flee",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.hill, 0, 1.2, -2.8), dist: 12.6, to: 11.0, yaw: -162, pitch: 11, fov: 50 }),
      zone: "hill",
      look: "overworld-sunset",
      subjects: [subActor("flee-r3"), subActor("flee-r4")],
      note: "Cut 2: Trailing two raiders scramble right behind them never looking back!",
      stage: (t) => {
        const w3 = moveBetween(on(PLACE.hill, -0.85, 0, -1.0), on(PLACE.hill, -0.85, 0, -4.4), t, 0, 1.2);
        const w4 = moveBetween(on(PLACE.hill, 0.85, 0, -0.7), on(PLACE.hill, 0.85, 0, -4.1), t, 0, 1.2);
        return (
          <>
            <group key="flee-r3" position={w3.position}>
              <IronRaider n={2} rotationY={w3.rotationY} walk={w3.animDistance * 1.8} crossbow={false} cheer={0.7} />
            </group>
            <group key="flee-r4" position={w4.position}>
              <IronRaider n={3} rotationY={w4.rotationY} walk={w4.animDistance * 1.8} crossbow={false} cheer={0.7} />
            </group>
          </>
        );
      },
    },

    // ---- 6.back (2.53s) -> 2 breathless quiet cuts: Dead silence falls -> Giant walks slowly back toward Hero! ----
    {
      cue: "6.back",
      ...cam.push({ on: on(PLACE.town, 0, 1.65, 0.0), dist: 12.6, to: 11.0, yaw: 16, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "DEAD SILENCE... IT WALKED BACK...", color: "#9beeff" } },
      subjects: [subProp("warden-ret", [0, 1.8, 0], [1.6, 3.0, 1.3])],
      note: "Cut 1: Golden sunset hush — the colossal Warden turns around and walks calmly back into the square!",
      stage: (t) => {
        const z = 1.4 - ease(ramp(t, 0, 1.25)) * 2.4;
        return (
          <group key="warden-ret" position={on(PLACE.town, 0, 0, z)}>
            <WardenGiant position={[0, 0, 0]} rotationY={Math.PI} rise={1} pulse={t * 0.9} stride={t * 1.3} />
          </group>
        );
      },
    },
    {
      cue: "6.back",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.town, 0, 0, -2.8), facing: 0, dist: 5.2, to: 4.1, side: -20, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-stand")],
      note: "Cut 2: Brave Hero stands steady on the red carpet beside the well waiting quietly!",
      stage: (t) => (
        <group key="hero-stand" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 2.5)) * 0.02, -2.8)}>
          <WoolBootHero rotationY={0} animation="idle" face="brave" time={fastClock(t, 1.5)} />
        </group>
      ),
    },

    // ---- 6.stop (2.03s) -> Tender awe-inspiring beat: Warden stops 2 blocks from Hero and sniffs the wool boots! ----
    {
      cue: "6.stop",
      ...cam.push({ on: on(PLACE.town, 0, 1.4, -1.6), dist: 11.2, to: 9.8, yaw: 18, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-sniff"), subProp("warden-sniff", [0, 1.6, 0], [1.5, 2.8, 1.2])],
      note: "Breathless wonder: the towering blind giant halts two blocks away and tilts down sniffing Hero's wool boots!",
      stage: (t) => (
        <>
          <group key="hero-sniff" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 2.5)) * 0.02, -2.8)}>
            <WoolBootHero rotationY={0} animation="idle" face="wow" time={fastClock(t, 1.5)} />
          </group>
          <group key="warden-sniff" position={on(PLACE.town, 0, 0, -0.7)}>
            <WardenGiant position={[0, 0, 0]} rotationY={Math.PI} rise={1} kneel={0.25 * ease(ramp(t, 0.2, 1.4))} pulse={t * 0.8} />
          </group>
        </>
      ),
    },

    // ---- 6.kneel (2.30s) -> Heart-melting slow kneel right beside the stone well rim! ----
    {
      cue: "6.kneel",
      ...cam.push({ on: on(PLACE.town, 0, 1.35, -1.8), dist: 11.2, to: 9.6, yaw: -16, pitch: 11, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-kneel-w"), subProp("warden-kneel", [0, 1.4, 0], [1.5, 2.4, 1.2])],
      note: "Pure goosebumps: slowly, gently, the giant lowers onto its knees beside the mossy well rim!",
      stage: (t) => (
        <>
          <group key="hero-kneel-w" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 2.5)) * 0.02, -2.9)}>
            <WoolBootHero rotationY={0} animation="idle" face="wow" time={fastClock(t, 1.5)} />
          </group>
          <group key="warden-kneel" position={on(PLACE.town, 0, 0, -0.8)}>
            <WardenGiant position={[0, 0, 0]} rotationY={Math.PI} rise={1} kneel={0.25 + ease(ramp(t, 0, 1.8)) * 0.7} pulse={t * 0.7} />
          </group>
        </>
      ),
    },

    // ---- 6.gift (2.47s) -> 2 magical cuts: Warden gently places 3 bright glowing blue diamonds onto the red wool! ----
    {
      cue: "6.gift",
      ...cam.push({ on: on(PLACE.town, 0, 0.65, -2.0), dist: 5.2, to: 3.9, yaw: 22, pitch: 22, fov: 44, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "THREE BRIGHT BLUE DIAMONDS!!", color: "#3ef2ff" } },
      subjects: [subProp("gift-dia", [0, 0.25, 0], [1.0, 0.5, 0.7])],
      note: "Cut 1: Sparkling macro — three luminous cyan diamonds gleam brightly on the crimson wool rug!",
      stage: (t) => (
        <group key="gift-dia" position={on(PLACE.town, 0, 0.02 + Math.abs(Math.sin(t * 5)) * 0.03, -2.0)}>
          <GuardianGiftPile position={[0, 0, 0]} showSword={false} spin={t * 2.4} />
          <Puffs position={[0, 0.4, 0]} color="#3ef2ff" count={12} size={0.16} />
        </group>
      ),
    },
    {
      cue: "6.gift",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.town, 0, 0, -2.9), facing: 0, dist: 5.0, to: 4.0, side: -22, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-gift-wow")],
      note: "Cut 2: Hero's jaw drops beaming with wonder at the guardian's sparkling gift!",
      stage: (t) => (
        <group key="hero-gift-wow" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 5)) * 0.06, -2.9)}>
          <WoolBootHero rotationY={0} animation="wave" face="wow" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 6.sword (2.57s) -> 2 TEAR-JERKER CALLBACK CUTS: Tiny carved wooden sword placed right on top! ----
    {
      cue: "6.sword",
      ...cam.push({ on: on(PLACE.town, 0, 0.55, -2.0), dist: 4.4, to: 3.2, yaw: -18, pitch: 24, fov: 44, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "MY TINY CARVED WOODEN SWORD!!", color: "#ffd84d" } },
      subjects: [subProp("gift-sword", [0, 0.3, 0], [1.0, 0.6, 0.7])],
      note: "Cut 1: Payoff callback to age 5! Hero's tiny carved wooden sword rests right atop the three glowing diamonds!",
      stage: (t) => (
        <group key="gift-sword" position={on(PLACE.town, 0, 0.02 + Math.abs(Math.sin(t * 4)) * 0.03, -2.0)}>
          <GuardianGiftPile position={[0, 0, 0]} showSword spin={t * 2.0} />
          <Puffs position={[0, 0.5, 0]} color="#ffd84d" count={12} size={0.18} />
        </group>
      ),
    },
    {
      cue: "6.sword",
      cut: 1.3,
      ...cam.front({ actor: on(PLACE.town, 0, 0, -2.9), facing: 0, dist: 4.8, to: 3.9, side: 20, pitch: 7, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-tears-joy")],
      note: "Cut 2: Happy tears shine as Hero clutches his chest smiling wide!",
      stage: (t) => (
        <group key="hero-tears-joy" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 5)) * 0.08, -2.9)}>
          <WoolBootHero rotationY={0} animation="cheer" face="laugh" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 6.truth (2.63s) -> 2 heartwarming cuts: Whole town steps gently forward realizing it guarded them all along! ----
    {
      cue: "6.truth",
      ...cam.crane({ on: on(PLACE.town, 0, 1.35, -1.6), dist: 14.2, toDist: 12.6, yaw: 12, fromPitch: 18, toPitch: 11, fov: 50 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "IT GUARDED EVERYONE WHO WALKED SOFTLY!", color: "#4ce87a" } },
      subjects: [subActor("tr-hero"), subActor("tr-v1"), subProp("tr-warden", [0, 1.4, 0], [1.6, 2.5, 1.2])],
      note: "Cut 1: Sweeping warm sunset crane — grateful villagers walk gently up around their silent protector!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, -2.0, 0, -0.2), on(PLACE.town, -1.5, 0, -1.3), t, 0, 1.2);
        const w2 = moveBetween(on(PLACE.town, 2.0, 0, -0.2), on(PLACE.town, 1.5, 0, -1.3), t, 0, 1.2);
        return (
          <>
            <group key="tr-hero" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 5)) * 0.06, -2.9)}>
              <WoolBootHero rotationY={0} animation="wave" face="grin" time={fastClock(t, 2.0)} />
            </group>
            <group key="tr-v1" position={w1.position}>
              <Villager rotationY={w1.rotationY} robe={ROBE.friend} walk={w1.animDistance} />
            </group>
            <Villager position={w2.position} rotationY={w2.rotationY} robe={ROBE.elder} walk={w2.animDistance} />
            <group key="tr-warden" position={on(PLACE.town, 0, 0, -0.8)}>
              <WardenGiant position={[0, 0, 0]} rotationY={Math.PI} rise={1} kneel={0.85} pulse={t * 0.6} />
            </group>
          </>
        );
      },
    },
    {
      cue: "6.truth",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.town, 0, 1.15, -1.6), dist: 10.6, to: 9.2, yaw: -14, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("tr-v2"), subActor("tr-kid")],
      note: "Cut 2: Even the little kid smiles waving happily toward the gentle blue giant!",
      stage: (t) => (
        <>
          <group key="tr-v2" position={on(PLACE.town, -1.0, Math.abs(Math.sin(t * 5)) * 0.06, -1.6)}>
            <Villager rotationY={0.45} robe={ROBE.white} nod={0.2} />
          </group>
          <group key="tr-kid" position={on(PLACE.town, 1.0, Math.abs(Math.sin(t * 6)) * 0.14, -1.6)}>
            <Villager rotationY={-0.45} robe={ROBE.brown} kid />
          </group>
        </>
      ),
    },

    // ---- 6.now (2.17s) -> Crisp leading-line glide straight down the crimson-and-gold carpet to the well rim! ----
    {
      cue: "6.now",
      ...cam.push({ on: on(PLACE.town, 0, 1.1, -0.8), dist: 9.2, to: 7.6, yaw: -135, pitch: 14, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "NOW CARPET LEADS RIGHT TO THE WELL!", color: "#ffe45e" } },
      subjects: [subActor("hero-now")],
      note: "Hero walks happily straight up the gleaming red carpet carrying fresh warm loaves toward the well!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 0.8), on(PLACE.town, 0, 0, -2.2), t, 0, 1.8);
        return (
          <>
            <group key="hero-now" position={w.position}>
              <WoolBootHero rotationY={w.rotationY} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.0)} />
            </group>
            <BreadLoaf position={on(PLACE.town, 0, 0.96, -3.5)} scale={1.15} />
          </>
        );
      },
    },

    // ---- 6.lunch (2.50s) -> 2 cozy afternoon cuts: Sharing golden bread with our gentle Guardian beside the well! ----
    {
      cue: "6.lunch",
      ...cam.push({ on: on(PLACE.town, 0, 1.3, -2.5), dist: 11.4, to: 10.0, yaw: -16, pitch: 11, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-lunch"), subProp("warden-lunch", [0, 1.4, 0], [1.5, 2.4, 1.2])],
      note: "Cut 1: Wholesome afternoon ritual — Hero shares warm bakery bread beside our kneeling guardian!",
      stage: (t) => (
        <>
          <group key="hero-lunch" position={on(PLACE.town, -1.05, Math.abs(Math.sin(t * 4)) * 0.04, -2.6)}>
            <WoolBootHero rotationY={0.55} animation="wave" face="laugh" time={fastClock(t, 1.9)} />
          </group>
          <group key="warden-lunch" position={on(PLACE.town, 0.85, 0, -2.4)}>
            <WardenGiant position={[0, 0, 0]} rotationY={-0.65} rise={1} kneel={0.9} pulse={t * 0.55} />
          </group>
          <BreadLoaf position={on(PLACE.town, -0.2, 0.08, -2.6)} scale={1.25} />
        </>
      ),
    },
    {
      cue: "6.lunch",
      cut: 1.25,
      ...cam.front({ actor: on(PLACE.town, -1.05, 0, -2.6), facing: 0.3, dist: 4.8, to: 3.9, side: 20, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-lunch-smile")],
      note: "Cut 2: Warm glowing sunset smile on our Hero enjoying afternoon bread with a giant friend!",
      stage: (t) => (
        <group key="hero-lunch-smile" position={on(PLACE.town, -1.05, Math.abs(Math.sin(t * 4)) * 0.05, -2.6)}>
          <WoolBootHero rotationY={0.3} animation="cheer" face="laugh" time={fastClock(t, 2.0)} />
        </group>
      ),
    },

    // ---- 6.cta (2.17s) -> Grand joyful golden sunset village finale + Subscribe! ----
    {
      cue: "6.cta",
      ...cam.crane({ on: on(PLACE.town, 0, 1.35, -1.9), dist: 12.8, toDist: 11.2, yaw: 12, fromPitch: 16, toPitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { subscribe: true },
      subjects: [subActor("cta-hero"), subProp("cta-warden", [0, 1.4, 0], [1.5, 2.4, 1.2])],
      note: "Heartwarming finale: Hero, kneeling Guardian & joyful townsfolk celebrate in golden sunset + Subscribe!",
      stage: (t) => (
        <>
          <group key="cta-hero" position={on(PLACE.town, -1.0, Math.abs(Math.sin(t * 7)) * 0.14, -2.2)}>
            <WoolBootHero rotationY={0.22} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <group key="cta-warden" position={on(PLACE.town, 0.9, 0, -2.1)}>
            <WardenGiant position={[0, 0, 0]} rotationY={-0.35} rise={1} kneel={0.85} pulse={t * 0.65} />
          </group>
          <Villager position={on(PLACE.town, -2.4, Math.abs(Math.sin(t * 6)) * 0.12, -1.2)} rotationY={0.45} robe={ROBE.friend} />
          <Villager position={on(PLACE.town, 2.4, Math.abs(Math.sin(t * 6 + 1)) * 0.12, -1.2)} rotationY={-0.45} robe={ROBE.elder} />
          <GuardianGiftPile position={on(PLACE.town, -0.1, 0.02, -1.5)} showSword spin={t * 2.0} />
        </>
      ),
    },
  ],
});
