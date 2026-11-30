import {
  BreadLoaf,
  CarvedWoodSword,
  PLACE,
  Puffs,
  ROBE,
  Villager,
  WardenGiant,
  WoolBootHero,
  WoolSockChicken,
  cam,
  ease,
  fastClock,
  kneelPose,
  moveBetween,
  on,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 3 Scene 1 (14 cues -> 26 FAST, high-retention InThisTown cuts, ~1.34s/cut!):
 * Crisp zero-Z-fighting Red Wool Carpet Crossroads -> Neighbors hopping like floor-is-lava ->
 * Baker dropping bread beside VillageBakery & fainting -> Fluffy White Wool Boots macro ->
 * Village chickens in tiny white wool socks -> Quiet school sneeze -> "Loud Feet" trip ->
 * Wooden sword falling into mossy well -> Elders stacking snow blocks -> Glowing blue sculk tendrils!
 * Cues: 1.town .. 3.wrong
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Stay On The Carpet",
  shots: [
    // ---- 1.town (1.90s) -> Close energetic Frame-1 phone hook: Hero walking dead-center down crisp Red Wool Carpet! ----
    {
      cue: "1.town",
      ...cam.push({ on: on(PLACE.town, 0, 1.15, 2.2), dist: 7.4, to: 6.0, yaw: -20, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "NOBODY STEPS OFF THE CARPET!", color: "#ff5548" } },
      subjects: [subActor("hero-hook")],
      note: "Frame-1 phone hook: WoolBootHero tiptoes down the crisp gold-trimmed red carpet past VillageBakery!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 0.2), on(PLACE.town, 0, 0, 3.0), t, 0, 1.5);
        return (
          <>
            <group key="hero-hook" position={w.position}>
              <WoolBootHero rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="wow" time={fastClock(t, 2.2)} />
            </group>
            <Villager position={on(PLACE.town, -2.5, Math.abs(Math.sin(t * 7)) * 0.28, 0)} robe={ROBE.friend} rotationY={1.3} />
            <Villager position={on(PLACE.town, 2.5, Math.abs(Math.sin(t * 7 + 1)) * 0.28, 0)} robe={ROBE.farmer} rotationY={-1.3} />
          </>
        );
      },
    },

    // ---- 1.hop (2.50s) -> 2 fun cuts: Villagers hopping across the E-W red carpet like floor is lava! ----
    {
      cue: "1.hop",
      ...cam.push({ on: on(PLACE.town, 0, 1.05, 0.0), dist: 11.4, to: 10.0, yaw: 16, pitch: 14, fov: 48 }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "THE FLOOR IS LAVA?!", color: "#ffe45e" } },
      subjects: [subActor("hop-v1"), subActor("hop-v2")],
      note: "Cut 1: Neighbors leap frantically along the red wool strip refusing to touch bare stone!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, -1.6, 0, 0), on(PLACE.town, -0.65, 0, 0), t, 0, 1.1);
        const w2 = moveBetween(on(PLACE.town, 1.6, 0, 0), on(PLACE.town, 0.65, 0, 0), t, 0, 1.1);
        return (
          <>
            <group key="hop-v1" position={[w1.position[0], Math.abs(Math.sin(t * 8)) * 0.36, w1.position[2]]}>
              <Villager rotationY={w1.rotationY} robe={ROBE.friend} walk={w1.animDistance} />
            </group>
            <group key="hop-v2" position={[w2.position[0], Math.abs(Math.sin(t * 8 + 1.2)) * 0.36, w2.position[2]]}>
              <Villager rotationY={w2.rotationY} robe={ROBE.brown} walk={w2.animDistance} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.hop",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.town, 0, 0.75, 2.4), dist: 6.0, to: 4.8, yaw: -24, pitch: 20, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("hop-v3")],
      note: "Cut 2: Low playful push as a nervous villager hops wildly staying inside the golden trim!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 1.2), on(PLACE.town, 0, 0, 3.0), t, 0, 1.15);
        return (
          <group key="hop-v3" position={[w.position[0], Math.abs(Math.sin(t * 9)) * 0.42, w.position[2]]}>
            <Villager rotationY={w.rotationY} robe={ROBE.farmer} walk={w.animDistance} hmm={1} />
          </group>
        );
      },
    },

    // ---- 1.baker (2.77s) -> 2 comic cuts right outside VillageBakery: Loaf drops on cobble -> Baker faints flat! ----
    {
      cue: "1.baker",
      ...cam.push({ on: on(PLACE.town, -4.4, 0.9, 2.6), dist: 6.4, to: 5.2, yaw: 28, pitch: 14, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "DROPPED ONE LOAF -> FAINTED!", color: "#ff9f43" } },
      subjects: [subActor("baker-drop"), subProp("dropped-loaf", [0, 0.12, 0], [0.5, 0.25, 0.3])],
      note: "Cut 1: Outside the brick VillageBakery, our white-robed Baker drops a golden loaf onto bare cobble!",
      stage: (t) => {
        const dropY = Math.max(0, 1.05 - ease(ramp(t, 0.1, 0.75)) * 1.05);
        return (
          <>
            <group key="baker-drop" position={on(PLACE.town, -4.8, 0, 2.6)}>
              <Villager rotationY={1.3} robe={ROBE.white} nod={0.45} tilt={0.22} hmm={1} />
            </group>
            <group key="dropped-loaf" position={on(PLACE.town, -3.7, dropY, 2.6)}>
              <BreadLoaf position={[0, 0, 0]} scale={1.25} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.baker",
      cut: 1.4,
      ...cam.push({ on: on(PLACE.town, -5.4, 0.85, 2.6), dist: 9.0, to: 7.8, yaw: 26, pitch: 15, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      impacts: [{ at: 0.35, amp: 0.12, dur: 0.18 }],
      subjects: [subActor("baker-faint")],
      note: "Cut 2: THUMP! Baker tips straight over fainting in shock beside the fallen bread loaf!",
      stage: (t) => (
        <>
          <group key="baker-faint" position={on(PLACE.town, -4.8, 0, 2.6)} rotation={[0, 0, ease(ramp(t, 0, 0.5)) * 1.15]}>
            <Villager rotationY={1.3} robe={ROBE.white} />
          </group>
          <BreadLoaf position={on(PLACE.town, -3.7, 0, 2.6)} scale={1.25} />
          <Puffs position={on(PLACE.town, -4.4, 0.35, 2.6)} color="#fff3d6" count={10} size={0.16} />
        </>
      ),
    },

    // ---- 1.boots (2.90s) -> 2 cuts: Hero stepping proudly off carpet onto stone -> MACRO close-up on Fluffy White Wool Boots! ----
    {
      cue: "1.boots",
      ...cam.push({ on: on(PLACE.town, 1.4, 1.0, 2.4), dist: 7.8, to: 6.4, yaw: 34, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "GRANDPA'S WOOL-WRAPPED BOOTS!", color: "#52d1ff" } },
      subjects: [subActor("hero-boots")],
      note: "Cut 1: Hero steps boldly onto bare stone with a big proud grin — totally silent!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0.4, 0, 2.4), on(PLACE.town, 2.0, 0, 2.4), t, 0, 1.25);
        return (
          <group key="hero-boots" position={w.position}>
            <WoolBootHero rotationY={w.moving ? w.rotationY : 0.4} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },
    {
      cue: "1.boots",
      cut: 1.45,
      ...cam.push({ on: on(PLACE.town, 2.1, 0.9, 2.4), dist: 6.4, to: 5.4, yaw: 24, pitch: 16, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subActor("hero-boots-cu")],
      note: "Cut 2: Low-angle showcase of Grandpa's thick fluffy white wool-wrapped boots stepping silently!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 1.85, 0, 2.4), on(PLACE.town, 2.45, 0, 2.4), t, 0, 1.15);
        return (
          <>
            <group key="hero-boots-cu" position={w.position}>
              <WoolBootHero rotationY={w.moving ? w.rotationY : 0.35} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance * 1.4} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <Puffs position={on(PLACE.town, 2.2, 0.18, 2.4)} color="#ffffff" count={8} size={0.14} />
          </>
        );
      },
    },

    // ---- 2.socks (3.10s!) -> 2 adorable cuts: 3 village chickens hopping in tiny white wool socks -> close macro on fluffy socks! ----
    {
      cue: "2.socks",
      ...cam.push({ on: on(PLACE.town, 0, 0.55, 4.6), dist: 8.2, to: 6.8, yaw: -16, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "EVEN CHICKENS WEAR WOOL SOCKS!", color: "#ffe45e" } },
      subjects: [subProp("chk-a", [0, 0.4, 0], [0.5, 0.8, 0.6]), subProp("chk-b", [0, 0.4, 0], [0.5, 0.8, 0.6])],
      note: "Cut 1: Trio of village chickens bounce merrily across the square wearing tiny white wool socks!",
      stage: (t) => (
        <>
          <group key="chk-a" position={on(PLACE.town, -0.75 + Math.sin(t * 2) * 0.25, 0, 4.6)}>
            <WoolSockChicken position={[0, 0, 0]} rotationY={0.35} hop={t} />
          </group>
          <group key="chk-b" position={on(PLACE.town, 0.75 - Math.sin(t * 2) * 0.25, 0, 4.6)}>
            <WoolSockChicken position={[0, 0, 0]} rotationY={-0.35} hop={t + 0.5} />
          </group>
          <WoolSockChicken position={on(PLACE.town, 0, 0, 3.8)} rotationY={0.1} hop={t + 1.0} />
        </>
      ),
    },
    {
      cue: "2.socks",
      cut: 1.55,
      ...cam.push({ on: on(PLACE.town, 0, 0.45, 4.6), dist: 3.6, to: 2.7, yaw: 24, pitch: 18, fov: 44, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subProp("chk-cu", [0, 0.4, 0], [0.5, 0.8, 0.6])],
      note: "Cut 2: Adorable macro close-up on a bouncing chicken's tiny fluffy white wool socks!",
      stage: (t) => (
        <group key="chk-cu" position={on(PLACE.town, Math.sin(t * 3) * 0.15, 0, 4.6)}>
          <WoolSockChicken position={[0, 0, 0]} rotationY={0.25} hop={t * 1.2} />
        </group>
      ),
    },

    // ---- 2.school (2.73s) -> 2 cuts at Quiet Schoolhouse Porch: Kid sneezes -> Strict Elder teacher points straight home! ----
    {
      cue: "2.school",
      ...cam.push({ on: on(PLACE.school, 0, 1.1, -0.8), dist: 8.6, to: 7.2, yaw: 18, pitch: 10, fov: 48 }),
      zone: "school",
      look: "overworld-day",
      hud: { banner: { text: "ONE SNEEZE -> SENT STRAIGHT HOME!", color: "#ff9f43" } },
      subjects: [subActor("sch-kid"), subActor("sch-teacher")],
      note: "Cut 1: Outside Quiet School, a little kid lets out one loud sneeze — ACHOO!!",
      stage: (t) => (
        <>
          <group key="sch-kid" position={on(PLACE.school, -0.85, Math.abs(Math.sin(t * 8)) * 0.15, -0.4)}>
            <Villager rotationY={0.35} robe={ROBE.brown} kid nod={-0.3 + Math.sin(t * 10) * 0.25} />
          </group>
          <group key="sch-teacher" position={on(PLACE.school, 1.0, 0, -1.2)}>
            <Villager rotationY={-0.45} robe={ROBE.elder} tilt={0.2} hmm={1} />
          </group>
          <Puffs position={on(PLACE.school, -0.6, 1.0, -0.1)} color="#ffffff" count={10} size={0.16} />
        </>
      ),
    },
    {
      cue: "2.school",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.school, -0.6, 0.95, 1.2), dist: 8.6, to: 7.4, yaw: -16, pitch: 10, fov: 46 }),
      zone: "school",
      look: "overworld-day",
      subjects: [subActor("sch-sent")],
      note: "Cut 2: Head hanging low, the sneezing kid trundles straight back down the red carpet toward home!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.school, -0.6, 0, -0.2), on(PLACE.school, -0.6, 0, 2.0), t, 0, 1.25);
        return (
          <group key="sch-sent" position={w.position}>
            <Villager rotationY={w.rotationY} robe={ROBE.brown} kid walk={w.animDistance} nod={0.35} />
          </group>
        );
      },
    },

    // ---- 2.trip (2.13s) -> 2 cuts: Hero stumbling comically on school porch -> kids giggling "Loud Feet"! ----
    {
      cue: "2.trip",
      ...cam.push({ on: on(PLACE.school, 0, 1.05, 0.2), dist: 6.8, to: 5.6, yaw: 24, pitch: 11, fov: 46, ease: "outExpo" }),
      zone: "school",
      look: "overworld-day",
      hud: { banner: { text: 'NICKNAME: "LOUD FEET"!', color: "#ffe45e" } },
      subjects: [subActor("hero-trip")],
      note: "Cut 1: Clumsy Hero staggers forward tripping over his own giant wool boots!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.school, 0, 0, -0.8), on(PLACE.school, 0, 0, 0.9), t, 0, 0.95);
        return (
          <group key="hero-trip" position={w.position}>
            <WoolBootHero rotationY={w.rotationY} animation="stagger" animDistance={w.animDistance} face="wow" time={fastClock(t, 2.3)} />
          </group>
        );
      },
    },
    {
      cue: "2.trip",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.school, 0, 1.05, 0.5), dist: 7.4, to: 6.2, yaw: -22, pitch: 10, fov: 46 }),
      zone: "school",
      look: "overworld-day",
      subjects: [subActor("hero-trip2"), subActor("kid-giggle")],
      note: "Cut 2: Schoolmate giggles teasingly as our Hero shrugs embarrassed!",
      stage: (t) => (
        <>
          <group key="hero-trip2" position={on(PLACE.school, -0.75, 0, 0.6)}>
            <WoolBootHero rotationY={0.35} animation="shrug" face="sad" time={fastClock(t, 1.9)} />
          </group>
          <group key="kid-giggle" position={on(PLACE.school, 0.85, Math.abs(Math.sin(t * 7)) * 0.14, 0.4)}>
            <Villager rotationY={-0.35} robe={ROBE.friend} kid hmm={1} />
          </group>
        </>
      ),
    },

    // ---- 2.toy (2.27s) -> 2 nostalgic cuts: Little Hero beside well -> tiny Carved Wooden Sword tumbles into dark shaft! ----
    {
      cue: "2.toy",
      ...cam.push({ on: on(PLACE.town, 0.7, 1.05, -4.5), dist: 8.2, to: 6.8, yaw: -22, pitch: 34, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-golden",
      hud: { banner: { text: "AGE 5: DROPPED MY WOODEN SWORD!", color: "#ffe45e" } },
      subjects: [subActor("young-hero"), subProp("wood-sword-drop", [0, 0.25, 0], [0.4, 0.5, 0.4])],
      note: "Cut 1: Flashback! Young Hero reaches over the stone well rim as his carved wooden sword slips away!",
      stage: (t) => (
        <>
          <group key="young-hero" position={on(PLACE.town, 1.65, 0, -4.5)}>
            <WoolBootHero rotationY={-1.3} animation="reach" face="scared" time={fastClock(t, 2.0)} />
          </group>
          <group key="wood-sword-drop" position={on(PLACE.town, 0, 1.55 - ease(ramp(t, 0.05, 1.05)) * 0.55, -4.5)}>
            <CarvedWoodSword position={[0, 0, 0]} rotation={[t * 4, 0.4, 0.2]} scale={1.2} />
          </group>
        </>
      ),
    },
    {
      cue: "2.toy",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.town, 0, 0.65, -4.6), dist: 5.2, to: 4.2, yaw: 20, pitch: 40, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-golden",
      subjects: [subProp("sword-pit", [0, 0.3, 0], [0.4, 0.7, 0.4])],
      note: "Cut 2: High overhead drop-shot as the tiny wooden toy sword vanishes into the dark glowing well!",
      stage: (t) => (
        <group key="sword-pit" position={on(PLACE.town, 0, 1.0 - ease(ramp(t, 0, 1.0)) * 0.6, -4.6)}>
          <CarvedWoodSword position={[0, 0, 0]} rotation={[t * 6, 0.8, 0.4]} scale={1.15} />
          <Puffs position={[0, 0.1, 0]} color="#2ae8ff" count={8} size={0.14} />
        </group>
      ),
    },

    // ---- 2.left (1.27s) -> Elder gently pulls tearful Hero back from the mossy well rim! ----
    {
      cue: "2.left",
      ...cam.push({ on: on(PLACE.town, 0, 1.05, -2.2), dist: 9.2, to: 7.8, yaw: 14, pitch: 10, fov: 46 }),
      zone: "town",
      look: "overworld-golden",
      subjects: [subActor("hero-pulled"), subActor("elder-stop")],
      note: "Elder blocks Hero gently from fishing the wooden sword back out of the deep well!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, -0.65, 0, -2.6), on(PLACE.town, -0.65, 0, -1.8), t, 0, 1.0);
        return (
          <>
            <group key="hero-pulled" position={w.position}>
              <WoolBootHero rotationY={0.2} animation="cower" face="sad" time={fastClock(t, 1.8)} />
            </group>
            <group key="elder-stop" position={on(PLACE.town, 0.7, 0, -2.3)}>
              <Villager rotationY={-0.4} robe={ROBE.elder} nod={0.25} />
            </group>
          </>
        );
      },
    },

    // ---- 2.snow (3.30s!) -> 2 cuts: Elders stacking cold white snow blocks beside the well rim -> close-up on Snow Trough! ----
    {
      cue: "2.snow",
      ...cam.push({ on: on(PLACE.town, 3.7, 1.05, -4.8), dist: 11.2, to: 9.8, yaw: 12, pitch: 16, fov: 48 }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "ELDERS STACKED COLD SNOW BLOCKS!", color: "#9beeff" } },
      subjects: [subActor("elder-snow1"), subActor("elder-snow2")],
      note: "Cut 1: Two village elders hurry up stacking fresh snow blocks right beside the well rim!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, 2.35, 0, -5.6), on(PLACE.town, 2.35, 0, -4.3), t, 0, 1.3);
        const w2 = moveBetween(on(PLACE.town, 5.1, 0, -5.6), on(PLACE.town, 5.1, 0, -4.3), t, 0, 1.3);
        return (
          <>
            <group key="elder-snow1" position={w1.position}>
              <Villager rotationY={w1.rotationY} robe={ROBE.elder} walk={w1.animDistance} strain={0.4} />
            </group>
            <group key="elder-snow2" position={w2.position}>
              <Villager rotationY={w2.rotationY} robe={ROBE.smith} walk={w2.animDistance} strain={0.4} />
            </group>
          </>
        );
      },
    },
    {
      cue: "2.snow",
      cut: 1.65,
      ...cam.push({ on: on(PLACE.town, 3.8, 0.9, -4.5), dist: 6.6, to: 5.4, yaw: 16, pitch: 22, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      subjects: [subProp("snow-spark", [0, 0.35, 0], [0.8, 0.6, 0.8])],
      note: "Cut 2: Foreshadowing macro on the frosty white SNOW block trough gleaming beside the stone well!",
      stage: (t) => (
        <group key="snow-spark" position={on(PLACE.town, 3.8, 0.9 + Math.abs(Math.sin(t * 4)) * 0.14, -4.5)}>
          <Puffs position={[0, 0.25, 0]} color="#e0f6ff" count={12} size={0.18} />
        </group>
      ),
    },

    // ---- 3.rule (2.70s) -> 2 atmospheric dusk cuts: Villagers whispering nervously on the red carpet! ----
    {
      cue: "3.rule",
      ...cam.push({ on: on(PLACE.town, 0, 1.15, -1.0), dist: 8.6, to: 7.2, yaw: -22, pitch: 11, fov: 48 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "A MONSTER SLEPT UNDER OUR COBBLE...", color: "#38ecff" } },
      subjects: [subActor("whisp-v1"), subActor("whisp-v2")],
      note: "Cut 1: Hushed villagers huddle on the red wool whispering rumors of the giant beneath the cobble!",
      stage: (t) => (
        <>
          <group key="whisp-v1" position={on(PLACE.town, -0.75, Math.abs(Math.sin(t * 4)) * 0.03, -0.8)}>
            <Villager rotationY={0.75} robe={ROBE.friend} lean={0.18} hmm={1} />
          </group>
          <group key="whisp-v2" position={on(PLACE.town, 0.75, Math.abs(Math.sin(t * 4 + 1)) * 0.03, -0.8)}>
            <Villager rotationY={-0.75} robe={ROBE.elder} lean={0.18} nod={0.2} />
          </group>
        </>
      ),
    },
    {
      cue: "3.rule",
      cut: 1.35,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 0.8), facing: 0, dist: 5.2, to: 4.2, side: 22, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("hero-listen")],
      note: "Cut 2: Wide-eyed Hero listens nervously glancing back toward the eerie stone well!",
      stage: (t) => (
        <group key="hero-listen" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 4)) * 0.03, 0.8)}>
          <WoolBootHero rotationY={0.1} animation="lookAround" face="uneasy" time={fastClock(t, 1.9)} />
        </group>
      ),
    },

    // ---- 3.sensor (3.10s!) -> 2 eerie cuts down into the Well: Glowing Cyan Sculk Tendrils twitching at noise! ----
    {
      cue: "3.sensor",
      ...cam.push({ on: on(PLACE.town, 0, 0.6, -4.6), dist: 7.4, to: 6.2, yaw: -16, pitch: 38, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-night",
      hud: { banner: { text: "BLUE TENDRILS TWITCHED AT NOISE...", color: "#2ae8ff" } },
      subjects: [subProp("sculk-pulse", [0, 0.3, 0], [0.9, 0.6, 0.9])],
      note: "Cut 1: Looking deep inside the dark mossy well — glowing blue sculk tendrils twitch with every tiny sound!",
      stage: (t) => (
        <group key="sculk-pulse" position={on(PLACE.town, 0, 0.35 + Math.abs(Math.sin(t * 8)) * 0.16, -4.6)}>
          <Puffs position={[0, 0.35, 0]} color="#2ae8ff" count={14} size={0.18} />
        </group>
      ),
    },
    {
      cue: "3.sensor",
      cut: 1.55,
      ...cam.orbit({ on: on(PLACE.town, 0, 0.65, -4.6), dist: 6.8, yaw: 20, yawTo: -20, pitch: 36, fov: 46 }),
      zone: "town",
      look: "overworld-night",
      subjects: [subProp("sculk-pulse2", [0, 0.3, 0], [0.9, 0.6, 0.9])],
      note: "Cut 2: Sweeping overhead orbit as cyan sparks rise ominously from the deep dark shaft!",
      stage: (t) => (
        <group key="sculk-pulse2" position={on(PLACE.town, 0, 0.4 + Math.abs(Math.sin(t * 9)) * 0.18, -4.6)}>
          <Puffs position={[0, 0.45, 0]} color="#64f4ff" count={16} size={0.2} />
        </group>
      ),
    },

    // ---- 3.thought (2.57s) -> 2 ominous shadow cuts: Silhouette tease of towering blind WardenGiant! ----
    {
      cue: "3.thought",
      ...cam.push({ on: on(PLACE.town, 0, 1.9, -4.6), dist: 8.6, to: 7.2, yaw: 18, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-night",
      subjects: [subProp("warden-tease", [0, 1.7, 0], [1.8, 3.2, 1.4])],
      note: "Cut 1: Nightmarish imagination flash — the towering blind sculk giant roaring over the town!",
      stage: (t) => (
        <group key="warden-tease" position={on(PLACE.town, 0, 0, -4.6)}>
          <WardenGiant position={[0, 0, 0]} rise={0.82} pulse={t} roar={0.65} />
        </group>
      ),
    },
    {
      cue: "3.thought",
      cut: 1.3,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 1.0), facing: 0, dist: 5.0, to: 4.0, side: -20, pitch: 8, fov: 46 }),
      zone: "town",
      look: "overworld-night",
      subjects: [subActor("hero-fear")],
      note: "Cut 2: Hero shivers imagining the monster tearing up our peaceful village!",
      stage: (t) => (
        <group key="hero-fear" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 7)) * 0.05, 1.0)}>
          <WoolBootHero rotationY={0.1} animation="scared" face="fear" time={fastClock(t, 2.2)} />
        </group>
      ),
    },

    // ---- 3.wrong (1.57s) -> Bold dramatic push breaking the misconception! ----
    {
      cue: "3.wrong",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 1.6), facing: 0.12, dist: 5.4, to: 4.1, side: 20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "I COULD NOT HAVE BEEN MORE WRONG!", color: "#ffe45e" } },
      subjects: [subActor("hero-wrong")],
      note: "Sharp retention hook: warm golden sunset floods back — Hero steps forward with fierce resolve!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, 0.8), on(PLACE.town, 0, 0, 1.9), t, 0, 1.15);
        return (
          <group key="hero-wrong" position={w.position}>
            <WoolBootHero rotationY={w.moving ? w.rotationY : 0.12} animation={w.moving ? "walk" : "point"} animDistance={w.animDistance} face="brave" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },
  ],
});
