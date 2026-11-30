import {
  Block,
  BreadLoafProp,
  Bubble,
  KID,
  PLACE,
  Player,
  Puffs,
  ROBE,
  SculkRing,
  Villager,
  WardenGiant,
  WoodenSwordProp,
  WoolBootLeo,
  WoolSockChicken,
  cam,
  ease,
  faintPose,
  fastClock,
  moveBetween,
  on,
  pop,
  ramp,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 3 Scene 1 (14 cues -> 22 charming sunlit Carpet-Village setup cuts):
 * Red wool carpet hook -> Hopping neighbors -> Fainting baker -> Grandpa's wool boots ->
 * Wool-sock chickens -> Sneeze school -> Wooden sword dropped in well -> Snow-block trough -> Sculk well rumor!
 * Cues: 1.town .. 3.wrong
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Silent Wool Town",
  shots: [
    // ---- 1.town (1.90s) -> Frame-0 vibrant hook (<=8.5m!) on Leo striding along the red wool runner! ----
    {
      cue: "1.town",
      ...cam.push({ on: on(PLACE.square, 0, 1.2, 2.2), dist: 8.2, to: 6.7, yaw: -20, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "NOBODY STEPS OFF THE CARPET!", color: "#ff443a" } },
      subjects: [subActor("leo-hook")],
      note: "Frame-0 crisp sunlit hook: WoolBootLeo marches brightly down the gold-trimmed red wool carpet while cautious townsfolk balance on wool!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0, 0, 0.2), on(PLACE.square, 0, 0, 3.4), t, 0, 1.75);
        return (
          <>
            <group key="leo-hook" position={w.position}>
              <WoolBootLeo rotationY={w.rotationY} animation="walk" animDistance={w.animDistance * 1.15} face="grin" time={fastClock(t, 2.1)} />
            </group>
            <Villager robe={ROBE.brown} position={on(PLACE.square, -2.5, 0, 1.4)} rotationY={0.9} turn={Math.sin(t * 4) * 0.25} hmm={0.6} />
            <Villager robe={ROBE.blue} position={on(PLACE.square, 2.5, 0, 1.4)} rotationY={-0.9} turn={-Math.sin(t * 4) * 0.25} hmm={0.6} />
          </>
        );
      },
    },

    // ---- 1.hop (2.50s) -> 2 hilarious cuts: Neighbors hopping from wool square to wool square like floor is lava! ----
    {
      cue: "1.hop",
      ...cam.push({ on: on(PLACE.square, 3.6, 1.15, 0.2), dist: 10.6, to: 9.2, yaw: 18, pitch: 11, fov: 50 }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "THE STONE FLOOR IS LAVA!", color: "#ff9f43" } },
      subjects: [subActor("hop-v1"), subActor("hop-v2")],
      note: "Comedy beat: Two villagers leap awkwardly from red wool pad to red wool pad refusing to let a toe touch stone!",
      stage: (t) => {
        const j1 = Math.abs(Math.sin(t * 4.8));
        const j2 = Math.abs(Math.sin(t * 4.8 + 1.5));
        const z1 = -2.0 + ease(ramp(t, 0, 1.25)) * 1.8;
        const z2 = -0.2 + ease(ramp(t, 0.4, 1.8)) * 1.8;
        return (
          <>
            <group key="hop-v1" position={on(PLACE.square, 3.4, j1 * 0.65, z1)}>
              <Villager robe={ROBE.friend} rotationY={0} walk={z1 + 2.0} strain={0.8} nod={-0.15} />
            </group>
            <group key="hop-v2" position={on(PLACE.square, 3.8, j2 * 0.65, z2)}>
              <Villager robe={ROBE.elder} rotationY={0} walk={z2 + 0.2} strain={0.8} nod={-0.15} />
            </group>
            <Bubble text="DON'T TOUCH STONE!" dark position={on(PLACE.square, 3.6, 2.55, 0.2)} scale={0.44 * pop(t, 0.2)} />
          </>
        );
      },
    },

    // ---- 1.baker (2.77s) -> 2 physical comedy cuts: Loaf falls on stone -> Baker dramatically faints backward! ----
    {
      cue: "1.baker",
      ...cam.push({ on: on(PLACE.square, 3.1, 1.15, -1.6), dist: 7.4, to: 6.0, yaw: -22, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "DROPPED 1 LOAF -> FAINTED!!", color: "#ffe45e" } },
      impacts: [{ at: 0.72, amp: 0.14, dur: 0.18 }],
      subjects: [subActor("baker-faint"), subProp("dropped-loaf", [0, 0.18, 0], [0.6, 0.35, 0.35])],
      note: "Slapstick comedy: Village Baker drops one golden bread loaf onto bare cobblestone and immediately tips backward fainting!",
      stage: (t) => {
        const drop = ease(ramp(t, 0.1, 0.65));
        const faint = ease(ramp(t, 0.72, 1.45));
        return (
          <>
            <group key="baker-faint" position={on(PLACE.square, 3.55, 0, -1.6)}>
              <Villager robe={ROBE.white} rotationY={-1.1} lean={-1.25 * faint} strain={0.9} nod={-0.3 * faint} />
            </group>
            <group key="dropped-loaf" position={on(PLACE.square, 2.55, 1.25 * (1 - drop), -1.6)}>
              <BreadLoafProp scale={1.25} />
            </group>
            {faint > 0.3 ? <Bubble text="OH NOOO!" dark position={on(PLACE.square, 3.55, 2.2, -1.6)} scale={0.44 * pop(t, 0.78)} /> : null}
          </>
        );
      },
    },

    // ---- 1.boots (2.90s) -> 2 cuts: Proud showcase of Grandpa's chunky white wool boots -> Leo stepping boldly off carpet! ----
    {
      cue: "1.boots",
      ...cam.push({ on: on(PLACE.square, 0, 1.0, 3.0), dist: 6.8, to: 5.6, yaw: 18, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "GRANDPA'S SILENT WOOL BOOTS!", color: "#4ce87a" } },
      subjects: [subActor("leo-boots-cu")],
      note: "Cut 1: Crisp hero push onto Leo and his chunky white wool-wrapped boots stepping silently across bare stone!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0, 0, 2.4), on(PLACE.square, 0, 0, 3.4), t, 0, 1.35);
        return (
          <>
            <group key="leo-boots-cu" position={w.position}>
              <WoolBootLeo rotationY={0.14} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance * 1.15} face="grin" time={fastClock(t, 2.1)} />
            </group>
            <Puffs position={w.position} color="#ffffff" count={10} size={0.16} />
          </>
        );
      },
    },
    {
      cue: "1.boots",
      cut: 1.45,
      ...cam.front({ actor: on(PLACE.square, 1.6, 0, 3.4), facing: 0.2, dist: 6.4, to: 5.4, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      subjects: [subActor("leo-off-rug")],
      note: "Cut 2: Leo grins cheerfully stepping right off the red rug onto bare stone with ZERO noise!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0.8, 0, 3.2), on(PLACE.square, 1.8, 0, 3.6), t, 0, 1.15);
        return (
          <>
            <group key="leo-off-rug" position={w.position}>
              <WoolBootLeo rotationY={w.moving ? w.rotationY : 0.22} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance * 1.15} face="laugh" time={fastClock(t, 2.2)} />
            </group>
            <Bubble text="100% SILENT!" dark position={on(PLACE.square, 1.8, 2.55, 3.6)} scale={0.44 * pop(t, 0.3)} />
          </>
        );
      },
    },

    // ---- 2.socks (3.10s!) -> 2 adorable sight-gag cuts: Chickens strutting in tiny white wool socks! ----
    {
      cue: "2.socks",
      ...cam.push({ on: on(PLACE.school, 0, 0.55, 1.2), dist: 7.4, to: 6.0, yaw: 16, pitch: 14, fov: 48, ease: "outExpo" }),
      zone: "school",
      look: "overworld-day",
      hud: { banner: { text: "EVEN CHICKENS WEAR WOOL SOCKS!", color: "#ffe45e" } },
      subjects: [subProp("chk-a", [0, 0.4, 0], [0.6, 0.8, 0.6]), subProp("chk-b", [0, 0.4, 0], [0.6, 0.8, 0.6])],
      note: "Cut 1: Adorable low macro gag — plump Minecraft chickens strut proudly wearing tiny white wool socks!",
      stage: (t) => {
        const c1 = moveBetween(on(PLACE.school, -0.75, 0, 1.0), on(PLACE.school, -0.35, 0, 1.4), t, 0, 1.45);
        const c2 = moveBetween(on(PLACE.school, 0.75, 0, 1.4), on(PLACE.school, 0.35, 0, 1.0), t, 0, 1.45);
        return (
          <>
            <group key="chk-a" position={c1.position}>
              <WoolSockChicken rotationY={c1.rotationY} t={t} />
            </group>
            <group key="chk-b" position={c2.position}>
              <WoolSockChicken rotationY={c2.rotationY} t={t + 0.5} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.socks",
      cut: 1.55,
      ...cam.push({ on: on(PLACE.school, 0, 1.0, 1.2), dist: 8.6, to: 7.4, yaw: -22, pitch: 12, fov: 48 }),
      zone: "school",
      look: "overworld-day",
      subjects: [subActor("leo-giggle")],
      note: "Cut 2: Leo jogs past the schoolyard giggling at the sock-footed chicken parade!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.school, -1.5, 0, 2.2), on(PLACE.school, 0.4, 0, 2.4), t, 0, 1.35);
        return (
          <>
            <group key="leo-giggle" position={w.position}>
              <WoolBootLeo rotationY={w.moving ? w.rotationY : 0.2} animation={w.moving ? "walk" : "laugh"} animDistance={w.animDistance * 1.15} face="laugh" time={fastClock(t, 2.2)} />
            </group>
            <WoolSockChicken position={on(PLACE.school, -0.6, 0, 0.8)} rotationY={0.8} t={t} />
            <WoolSockChicken position={on(PLACE.school, 0.9, 0, 0.9)} rotationY={-0.6} t={t + 0.4} />
          </>
        );
      },
    },

    // ---- 2.school (2.73s) -> Strict Village Schoolhouse: one sneeze -> sent straight home! ----
    {
      cue: "2.school",
      ...cam.push({ on: on(PLACE.school, 0, 1.2, -1.5), dist: 11.2, to: 9.8, yaw: 14, pitch: 10, fov: 48 }),
      zone: "school",
      look: "overworld-day",
      hud: { banner: { text: "1 LOUD SNEEZE = SENT HOME!", color: "#ff5548" } },
      subjects: [subActor("kid-sneeze"), subActor("teacher-mad")],
      note: "Village Schoolhouse lawn: a kid lets out a big ACHOO! and the furious teacher points straight home!",
      stage: (t) => {
        const walkOff = moveBetween(on(PLACE.school, -0.85, 0, -1.8), on(PLACE.school, -1.35, 0, -0.7), t, 1.15, 2.6);
        return (
          <>
            <group key="kid-sneeze" position={walkOff.position}>
              <Player who={1} rotationY={walkOff.moving ? walkOff.rotationY : 0.45} animation={walkOff.moving ? "walk" : "idle"} animDistance={walkOff.animDistance * 1.15} pose={t < 1.1 ? shockRecoilPose(t * 2) : undefined} face="sad" time={fastClock(t, 2.0)} />
            </group>
            <group key="teacher-mad" position={on(PLACE.school, 1.0, Math.abs(Math.sin(t * 6)) * 0.08, -1.8)}>
              <Villager robe={ROBE.elder} rotationY={-0.85} strain={0.9} hmm={1} lean={0.18} />
            </group>
            <Bubble text="ACHOO!!" dark position={on(PLACE.school, -0.85, 2.45, -1.8)} scale={0.44 * pop(t, 0.1)} />
            <Bubble text="GO HOME!" dark position={on(PLACE.school, 1.0, 2.55, -1.8)} scale={0.44 * pop(t, 0.9)} />
          </>
        );
      },
    },

    // ---- 2.trip (2.13s) -> Kids teasing clumsy "Loud Feet" Leo! ----
    {
      cue: "2.trip",
      ...cam.push({ on: on(PLACE.school, 0, 1.15, 0.6), dist: 9.0, to: 7.6, yaw: -20, pitch: 10, fov: 48 }),
      zone: "school",
      look: "overworld-day",
      hud: { banner: { text: "NICKNAME: 'LOUD FEET'!", color: "#ffbe3b" } },
      subjects: [subActor("leo-trip"), subActor("tease-kid")],
      note: "Leo trips clumsily down the wool runner while a laughing schoolmate shouts LOUD FEET!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.school, -0.6, 0, -0.6), on(PLACE.school, -0.4, 0, 1.6), t, 0, 1.65);
        return (
          <>
            <group key="leo-trip" position={w.position}>
              <WoolBootLeo rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.2} face="uneasy" time={fastClock(t, 2.2)} />
            </group>
            <group key="tease-kid" position={on(PLACE.school, 1.4, Math.abs(Math.sin(t * 7)) * 0.14, 0.6)}>
              <Player who={2} rotationY={-0.8} animation="laugh" face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <Bubble text="LOUD FEET!" dark position={on(PLACE.school, 1.4, 2.5, 0.6)} scale={0.44 * pop(t, 0.15)} />
          </>
        );
      },
    },

    // ---- 2.toy (2.27s) -> Planted Chekhov's Gun: Carved Wooden Sword slipping into the deep Stone Well! ----
    {
      cue: "2.toy",
      ...cam.push({ on: on(PLACE.square, 0.3, 1.35, -2.3), dist: 8.8, to: 7.4, yaw: 16, pitch: 22, fov: 48, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "AGE 5: DROPPED MY WOODEN SWORD!", color: "#ffd84d" } },
      subjects: [subProp("drop-sword", [0, 0.5, 0], [0.5, 1.0, 0.3]), subActor("young-leo")],
      note: "Planted clue: Leo's tiny carved wooden sword tumbles over the stone well rim straight into the deep dark shaft!",
      stage: (t) => {
        const fall = ease(ramp(t, 0.25, 1.65));
        return (
          <>
            <group key="young-leo" position={on(PLACE.square, 0.85, 0, -1.5)}>
              <WoolBootLeo rotationY={-0.6} pose={shockRecoilPose(t * 1.2)} face="sad" />
            </group>
            <group key="drop-sword" position={on(PLACE.square, -0.1, 1.95 - fall * 0.72, -2.85)} rotation={[fall * 1.2, t * 4, 0.25]}>
              <WoodenSwordProp scale={1.18} />
            </group>
          </>
        );
      },
    },

    // ---- 2.left (1.27s) -> Panicked village elder pulling Leo away from the well! ----
    {
      cue: "2.left",
      ...cam.push({ on: on(PLACE.square, 0, 1.15, -1.2), dist: 8.6, to: 7.4, yaw: -22, pitch: 10, fov: 48 }),
      zone: "square",
      look: "overworld-day",
      subjects: [subActor("elder-stop"), subActor("leo-pulled")],
      note: "Terrified village elder waves Leo sharply back away from the dark stone well!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, -0.4, 0, -1.4), on(PLACE.square, -0.4, 0, -0.3), t, 0, 1.1);
        return (
          <>
            <group key="leo-pulled" position={w.position}>
              <WoolBootLeo rotationY={0} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance * 1.15} face="sad" time={fastClock(t, 2.0)} />
            </group>
            <group key="elder-stop" position={on(PLACE.square, 1.1, Math.abs(Math.sin(t * 7)) * 0.1, -1.0)}>
              <Villager robe={ROBE.brown} rotationY={-0.7} strain={1} hmm={0.9} turn={Math.sin(t * 7) * 0.2} />
            </group>
            <Bubble text="LEAVE IT!!" dark position={on(PLACE.square, 1.1, 2.55, -1.0)} scale={0.44 * pop(t, 0.1)} />
          </>
        );
      },
    },

    // ---- 2.snow (3.30s!) -> 2 setup cuts: Elders stacking bright white snow blocks into the oak trough! ----
    {
      cue: "2.snow",
      ...cam.push({ on: on(PLACE.square, -3.4, 1.1, -2.0), dist: 8.2, to: 6.8, yaw: -22, pitch: 12, fov: 48 }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "CLUE: SNOW BLOCKS BY THE WELL!", color: "#9fd6ff" } },
      subjects: [subActor("elder-snow")],
      note: "Planted Chekhov's Snow Trough: Elder hurries to stack gleaming white snow blocks inside the oak trough beside the well!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, -2.4, 0, -2.0), on(PLACE.square, -2.8, 0, -1.3), t, 0, 1.35);
        return (
          <>
            <group key="elder-snow" position={w.position}>
              <Villager robe={ROBE.blue} rotationY={w.moving ? w.rotationY : -0.4} walk={w.animDistance} gaitWeight={w.moving ? 1 : 0} hmm={0.6} />
            </group>
            <Puffs position={on(PLACE.square, -4.5, 1.6, -2.9)} color="#eef6ff" count={12} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "2.snow",
      cut: 1.65,
      ...cam.front({ actor: on(PLACE.square, -1.8, 0, -0.4), facing: -0.3, dist: 6.4, to: 5.2, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      subjects: [subActor("leo-notice-snow")],
      note: "Cut 2: Leo glances curiously at the stacked snow blocks remembering exactly where they sit!",
      stage: (t) => (
        <>
          <group key="leo-notice-snow" position={on(PLACE.square, -1.8, Math.abs(Math.sin(t * 4)) * 0.05, -0.4)}>
            <WoolBootLeo rotationY={-0.3} animation="lookAround" face="wow" time={fastClock(t, 2.0)} />
          </group>
          <Bubble text="SNOW BLOCKS?" dark position={on(PLACE.square, -1.8, 2.5, -0.4)} scale={0.44 * pop(t, 0.15)} />
        </>
      ),
    },

    // ---- 3.rule (2.70s) -> Whispering villagers spreading the terrifying underground monster rumor! ----
    {
      cue: "3.rule",
      ...cam.push({ on: on(PLACE.square, 0, 1.25, 1.4), dist: 9.2, to: 7.8, yaw: -22, pitch: 10, fov: 48 }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "RUMOR: A MONSTER SLEEPS BELOW!", color: "#38f5ff" } },
      subjects: [subActor("whisp-a"), subActor("whisp-b")],
      note: "Huddled townsfolk whisper nervously glancing back toward the stone well!",
      stage: (t) => (
        <>
          <group key="whisp-a" position={on(PLACE.square, -1.1, Math.abs(Math.sin(t * 5)) * 0.05, 1.4)}>
            <Villager robe={ROBE.brown} rotationY={0.7} turn={Math.sin(t * 4) * 0.25} hmm={0.8} lean={0.14} />
          </group>
          <group key="whisp-b" position={on(PLACE.square, 1.1, Math.abs(Math.sin(t * 5 + 1)) * 0.05, 1.4)}>
            <Villager robe={ROBE.friend} rotationY={-0.7} turn={-Math.sin(t * 4) * 0.25} strain={0.7} lean={0.14} />
          </group>
          <Bubble text="IT HEARS EVERYTHING!" dark position={on(PLACE.square, 0, 2.55, 1.4)} scale={0.44 * pop(t, 0.2)} />
        </>
      ),
    },

    // ---- 3.sensor (3.10s!) -> 2 eerie cuts peering down at the twitching cyan sculk tendrils inside the well! ----
    {
      cue: "3.sensor",
      ...cam.crane({ on: on(PLACE.square, 0, 0.9, -3.4), dist: 7.8, toDist: 6.2, yaw: 14, fromPitch: 34, toPitch: 22, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      hud: { banner: { text: "BLUE TENDRILS TWITCH AT NOISE!", color: "#38f5ff" } },
      subjects: [subProp("sculk-pulse", [0, 0.4, 0], [1.1, 0.7, 1.1])],
      note: "Dramatic crane peering straight into the stone well where bright cyan sculk tendrils pulse with acoustic rings!",
      stage: (t) => (
        <>
          <group key="sculk-pulse" position={on(PLACE.square, 0, 0.95 + Math.sin(t * 8) * 0.08, -3.4)}>
            <SculkRing progress={(t * 1.1) % 1} scale={1.1} />
          </group>
          <Puffs position={on(PLACE.square, 0, 0.9, -3.4)} color="#38f5ff" count={14} size={0.18} />
        </>
      ),
    },

    // ---- 3.thought (2.57s) -> Dramatic teaser silhouette of the blind giant! ----
    {
      cue: "3.thought",
      ...cam.push({ on: on(PLACE.square, 0, 1.6, -3.4), dist: 8.6, to: 7.2, yaw: -16, pitch: 8, fov: 48 }),
      zone: "square",
      look: "overworld-sunset",
      subjects: [subProp("warden-tease", [0, 1.4, 0], [1.8, 2.6, 1.4])],
      note: "Ominous imagination flash: the towering cyan-hearted blind Warden rising in Leo's mind!",
      stage: (t) => (
        <group key="warden-tease" position={on(PLACE.square, 0, Math.abs(Math.sin(t * 4)) * 0.08, -3.4)}>
          <WardenGiant roar={0.4 + Math.sin(t * 5) * 0.25} t={t} />
        </group>
      ),
    },

    // ---- 3.wrong (1.57s) -> Open-loop close-up onto Leo ("I couldn't have been more wrong!") ----
    {
      cue: "3.wrong",
      ...cam.front({ actor: on(PLACE.square, 0, 0, 1.8), facing: 0.14, dist: 5.8, to: 4.6, side: 18, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "square",
      look: "overworld-day",
      hud: { banner: { text: "I COULD NOT BE MORE WRONG!", color: "#ffe45e" } },
      subjects: [subActor("leo-wrong")],
      note: "Punchy retention hook: Leo turns sharply toward camera — everything he believed was backwards!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.square, 0, 0, 1.4), on(PLACE.square, 0, 0, 2.1), t, 0, 0.95);
        return (
          <group key="leo-wrong" position={w.position}>
            <WoolBootLeo rotationY={0.14} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.1)} />
          </group>
        );
      },
    },
  ],
});
