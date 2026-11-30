import React from "react";
import {
  BreadLoafProp,
  CitizenLead,
  CoinPile,
  EliteLead,
  EmeraldStack,
  Felint,
  GoldPyramid,
  HeldEmerald,
  HeldPickaxe,
  IronSwordProp,
  MysteryRecruit,
  OpeningChest,
  PLACE,
  Puffs,
  StoneBillboard,
  VARIANTS,
  cam,
  ease,
  faceTo,
  fastClock,
  moveBetween,
  on,
  pop,
  ramp,
  reachGrabPose,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Film 3 Scene 1 (14 cues -> 25 dynamic, high-retention multi-angle sub-cuts!):
 * - Physical hand-to-chest deposits (`1.pay`), physical empty-handed shock (`1.catch`),
 *   energetic 5-recruit sprint (`2.invite`), physical 25/25 emerald split (`2.split`)!
 * Cues: 1.hook .. 2.join
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The Golden Booth Trap",
  shots: [
    // ---- 1.hook (2.43s) -> 2 punchy cuts: gleaming gold pyramid + Sterling cheering -> tight Felint shock zoom! ----
    {
      cue: "1.hook",
      ...cam.push({ on: on(PLACE.city, 0, 1.6, 0.6), dist: 8.4, to: 7.2, yaw: -14, pitch: 8, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      hud: { clock: "PYRAMID SCHEME 101" },
      subjects: [subProp("hook-pyr", [0, 1.0, 0], [2.4, 2.0, 2.4]), subActor("sterling-top")],
      note: "Frame-0 viral hook: crowned Sterling cheers atop a gleaming 3D gold pyramid as green emeralds shower around him!",
      stage: (t) => (
        <>
          <group key="hook-pyr" position={on(PLACE.city, 0, Math.sin(t * 4) * 0.03, 0.6)}>
            <GoldPyramid tiers={4} highlightTier={3} scale={0.78} />
          </group>
          <group key="sterling-top" position={on(PLACE.city, 0, 1.62 + Math.abs(Math.sin(t * 6.5)) * 0.16, 0.6)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <CitizenLead variant="sam" position={on(PLACE.city, -1.9, 0, 1.8)} rotationY={0.4} animation="panic" face="fear" time={fastClock(t, 2.1)} />
          <CitizenLead variant="maya" position={on(PLACE.city, 1.9, 0, 1.8)} rotationY={-0.4} animation="cower" face="wow" time={fastClock(t, 2.1, 0.5)} />
          <Puffs position={on(PLACE.city, 0, 2.8, 0.6)} color="#1fe066" count={10} size={0.18} />
        </>
      ),
    },
    {
      cue: "1.hook",
      cut: 1.22,
      ...cam.dollyZoom({ on: on(PLACE.city, 0, 1.15, 2.5), dist: 6.2, to: 5.2, yaw: 16, pitch: 6, fov: 46 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "EXPLAINED IN MINECRAFT!", color: "#ffd84d" } },
      subjects: [subActor("felint-hook")],
      note: "Snappy dolly-zoom shock cut onto Felint stepping back startled staring up at the glittering pyramid!",
      stage: (t) => (
        <group key="felint-hook" position={on(PLACE.city, 0, Math.sin(Math.min(1, t * 2.5) * Math.PI) * 0.12, 2.5 + t * 0.25)}>
          <Felint showNameTag rotationY={0.14} pose={shockRecoilPose(t * 1.6)} face="wow" />
        </group>
      ),
    },

    // ---- 1.top (2.23s) -> 2 high-contrast cuts: rich Sterling at apex -> bottom-row citizens losing out! ----
    {
      cue: "1.top",
      ...cam.front({ actor: on(PLACE.city, 0, 1.62, 0.6), facing: 0.1, dist: 6.2, to: 5.2, side: -18, pitch: -4, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "TOP = RICH", color: "#4ce87a" } },
      subjects: [subActor("sterling-rich")],
      note: "Low triumphant angle on Sterling grinning atop gold stacks as emeralds shimmer around his top hat!",
      stage: (t) => (
        <>
          <GoldPyramid position={on(PLACE.city, 0, 0, 0.6)} tiers={4} highlightTier={3} scale={0.78} />
          <group key="sterling-rich" position={on(PLACE.city, 0, 1.62 + Math.abs(Math.sin(t * 7)) * 0.16, 0.6)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="laugh" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <EmeraldStack position={on(PLACE.city, -0.7, 1.62, 0.9)} count={5} scale={0.7} />
          <EmeraldStack position={on(PLACE.city, 0.7, 1.62, 0.9)} count={5} scale={0.7} />
        </>
      ),
    },
    {
      cue: "1.top",
      cut: 1.12,
      ...cam.push({ on: on(PLACE.city, 0, 1.05, 2.5), dist: 10.2, to: 8.8, yaw: 14, pitch: 11, fov: 50, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "BOTTOM = LOSES!", color: "#ff5548" } },
      subjects: [subActor("lose-a"), subActor("lose-b")],
      note: "Sharp visual contrast: bottom-row citizens step back startled throwing arms up with empty pockets!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.city, -1.0, 0, 1.8), on(PLACE.city, -1.0, 0, 2.8), t, 0, 0.55);
        const w2 = moveBetween(on(PLACE.city, 1.0, 0, 1.8), on(PLACE.city, 1.0, 0, 2.8), t, 0, 0.55);
        return (
          <>
            <group key="lose-a" position={w1.position}>
              <CitizenLead variant="sam" rotationY={w1.moving ? w1.rotationY : 0.25} animation={w1.moving ? "run" : "idle"} animDistance={w1.animDistance * 1.15} pose={w1.moving ? undefined : shockRecoilPose((t - 0.52) * 2)} face="fear" time={fastClock(t, 2.1)} />
            </group>
            <group key="lose-b" position={w2.position}>
              <CitizenLead variant="alex" rotationY={w2.moving ? w2.rotationY : -0.25} animation={w2.moving ? "run" : "idle"} animDistance={w2.animDistance * 1.15} pose={w2.moving ? undefined : shockRecoilPose((t - 0.52) * 2)} face="wow" time={fastClock(t, 2.1, 0.3)} />
            </group>
            <CitizenLead variant="builder" position={on(PLACE.city, 0, 0, 1.5)} rotationY={0} animation="shrug" face="frown" time={fastClock(t, 2.0)} />
          </>
        );
      },
    },

    // ---- 1.booth (2.13s) -> 2 cuts: sunlit push onto Sterling's ornate Gold Booth -> Sterling stepping across booth stage! ----
    {
      cue: "1.booth",
      ...cam.push({ on: on(PLACE.city, 0, 1.75, -4.4), dist: 10.6, to: 9.0, yaw: -14, pitch: 9, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("sterling-booth")],
      note: "Bright establishing push onto Sterling standing proudly atop his elevated Gold Booth stage with bustling townsfolk!",
      stage: (t) => {
        const p1 = moveBetween(on(PLACE.city, -2.4, 0, -1.2), on(PLACE.city, -1.5, 0, -2.4), t, 0, 1.05);
        const p2 = moveBetween(on(PLACE.city, 2.4, 0, -1.0), on(PLACE.city, 1.5, 0, -2.4), t, 0, 1.05);
        return (
          <>
            <group key="sterling-booth" position={on(PLACE.city, 0, 0.36 + Math.abs(Math.sin(t * 6)) * 0.1, -6.25)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.12} animation="wave" face="grin" time={fastClock(t, 2.1)} />
            </group>
            <CitizenLead variant="maya" position={p1.position} rotationY={p1.rotationY} animation={p1.moving ? "walk" : "idle"} animDistance={p1.animDistance * 1.1} face="wow" time={fastClock(t)} />
            <CitizenLead variant="builder" position={p2.position} rotationY={p2.rotationY} animation={p2.moving ? "walk" : "idle"} animDistance={p2.animDistance * 1.1} face="smile" time={fastClock(t, 1.9, 0.4)} />
            <CoinPile position={on(PLACE.city, 0.75, 1.34, -5.2)} count={14} />
          </>
        );
      },
    },
    {
      cue: "1.booth",
      cut: 1.06,
      ...cam.front({ actor: on(PLACE.city, 0, 0.36, -6.25), facing: 0.1, dist: 6.4, to: 5.4, side: 14, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("sterling-pitch")],
      note: "Charismatic close-up: Sterling strides behind his golden booth counter grinning wide!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.city, -0.55, 0.36, -6.25), on(PLACE.city, 0.25, 0.36, -6.25), t, 0, 0.65);
        return (
          <group key="sterling-pitch" position={ws.position}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={ws.moving ? ws.rotationY : 0.14} animation={ws.moving ? "walk" : "point"} animDistance={ws.animDistance * 1.15} face="grin" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 1.offer (1.87s) -> crisp dramatic push onto bold promise billboard (zero squishing, clean above captions)! ----
    {
      cue: "1.offer",
      ...cam.push({ on: on(PLACE.city, 0, 2.05, -3.5), dist: 8.8, to: 7.6, yaw: 6, pitch: 4, fov: 48, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "PAY 10 → WIN 50 EMERALDS!", color: "#4ce87a" } },
      subjects: [subProp("offer-board", [0, 0, 0], [3.1, 1.55, 0.4])],
      note: "Punchy sign push: gleaming golden-trimmed 2-line billboard promising PAY 10 EMERALDS / WIN 50 FAST cleanly above captions!",
      stage: (t) => (
        <>
          <group key="offer-board" position={on(PLACE.city, 0, 1.85 + Math.sin(t * 5) * 0.05, -3.5)} scale={0.94 + ease(ramp(t, 0, 0.5)) * 0.08}>
            <StoneBillboard text={"PAY 10 EMERALDS\nWIN 50 FAST!"} bgColor="#1b263b" textColor="#ffd84d" width={3.0} height={1.5} />
          </group>
          <EmeraldStack position={on(PLACE.city, -1.65, 0, -3.1)} count={4} scale={0.9} />
          <EmeraldStack position={on(PLACE.city, 1.65, 0, -3.1)} count={6} scale={1.0} />
        </>
      ),
    },

    // ---- 1.felint (2.17s) -> 2 cuts: Felint marches briskly holding Pickaxe -> close-up eyeing easy emeralds! ----
    {
      cue: "1.felint",
      ...cam.push({ on: on(PLACE.city, -0.4, 1.1, -0.4), dist: 8.6, to: 7.4, yaw: -18, pitch: 9, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("felint-walk")],
      note: "Relatable lead intro: Felint jogs briskly forward through spawn carrying his vertical iron Pickaxe after mining all week!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.city, -0.5, 0, -2.4), on(PLACE.city, -0.4, 0, 1.2), t, 0, 1.05);
        return (
          <group key="felint-walk" position={w.position}>
            <Felint showNameTag rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.2} face="smile" time={fastClock(t, 2.0)}>
              <HeldPickaxe scale={1.15} />
            </Felint>
          </group>
        );
      },
    },
    {
      cue: "1.felint",
      cut: 1.08,
      ...cam.front({ actor: on(PLACE.city, -0.4, 0, 1.2), facing: 0.14, dist: 6.0, to: 5.1, side: 18, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("felint-grin")],
      note: "Close-up temptation: Felint grins starry-eyed lifting his glowing hard-earned Emerald!",
      stage: (t) => (
        <group key="felint-grin" position={on(PLACE.city, -0.4, Math.abs(Math.sin(t * 6)) * 0.12, 1.2)}>
          <Felint showNameTag rotationY={0.18} animation="cheer" face="grin" time={fastClock(t, 2.1)}>
            <HeldEmerald scale={1.2} />
          </Felint>
        </group>
      ),
    },

    // ---- 1.pay (2.10s) -> 2 PHYSICAL CHEST-DEPOSIT CUTS (ZERO FLOATING EMERALDS!) ----
    {
      cue: "1.pay",
      ...cam.push({ on: on(PLACE.city, -0.1, 1.1, -3.5), dist: 8.6, to: 7.4, yaw: -32, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "FELINT PAYS: -10 EMERALDS", color: "#ff9f43" } },
      subjects: [subActor("felint-drop"), subProp("pay-chest", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "Physical deposit (ZERO floating gems!): Felint leans in with reachGrabPose placing his held emerald straight into Sterling's open oak chest!",
      stage: (t) => {
        const chestPos = on(PLACE.city, 0.4, 0, -4.1);
        const felPos = on(PLACE.city, -0.55, 0, -3.2);
        const p = ramp(t, 0.05, 0.98);
        const dropped = p >= 0.48;
        return (
          <>
            <group key="felint-drop" position={felPos}>
              <Felint showNameTag rotationY={faceTo(felPos, chestPos)} pose={reachGrabPose(p, false)} face="smile">
                {!dropped ? <HeldEmerald scale={1.2} /> : null}
              </Felint>
            </group>
            <group key="pay-chest" position={chestPos}>
              <OpeningChest open={1} />
            </group>
            {dropped ? <Puffs position={on(PLACE.city, 0.4, 0.9, -4.1)} color="#1fe066" count={10} size={0.16} /> : null}
            <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.city, 0.65, 0.36, -6.25)} rotationY={-0.3} animation="laugh" face="grin" time={fastClock(t, 2.0)} />
          </>
        );
      },
    },
    {
      cue: "1.pay",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.city, 0.45, 1.25, -4.8), dist: 9.2, to: 7.8, yaw: 14, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      impacts: [{ at: 0.35, amp: 0.1, dur: 0.16 }],
      subjects: [subActor("sterling-close"), subProp("pay-chest-shut", [0, 0.55, 0], [1.1, 1.1, 0.9])],
      note: "SNAP! Oak chest lid slams shut over Felint's 10 emeralds as Sterling grins behind his counter!",
      stage: (t) => (
        <>
          <group key="sterling-close" position={on(PLACE.city, 1.05, Math.abs(Math.sin(t * 6.5)) * 0.12, -3.9)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={-0.35} animation="laugh" face="laugh" time={fastClock(t, 2.2)} />
          </group>
          <group key="pay-chest-shut" position={on(PLACE.city, 0.1, 0, -4.0)}>
            <OpeningChest open={1 - ease(ramp(t, 0.08, 0.42))} />
          </group>
        </>
      ),
    },

    // ---- 1.catch (2.37s) -> 2 PHYSICAL COMEDY CUTS (ZERO SWORDS, ZERO BREAD!) ----
    {
      cue: "1.catch",
      ...cam.push({ on: on(PLACE.city, 0, 1.25, -4.5), dist: 10.6, to: 9.0, yaw: -14, pitch: 10, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "ZERO SWORDS · ZERO BREAD!", color: "#ff5548" } },
      subjects: [subActor("felint-wait"), subActor("sterling-shrug")],
      note: "Comedy beat: Felint steps in holding out empty hands while Sterling shrugs smugly behind his gold counter giving NOTHING!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.city, -1.5, 0, -2.6), on(PLACE.city, -0.85, 0, -3.4), t, 0, 0.55);
        return (
          <>
            <group key="felint-wait" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.45} animation={wf.moving ? "walk" : "idle"} animDistance={wf.animDistance * 1.15} pose={wf.moving ? undefined : shockRecoilPose((t - 0.5) * 1.8)} face="wow" time={fastClock(t, 2.0)} />
            </group>
            <group key="sterling-shrug" position={on(PLACE.city, 0.55, 0.36 + Math.abs(Math.sin(t * 5)) * 0.08, -6.25)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={-0.25} animation="shrug" face="grin" time={fastClock(t, 2.2)} />
            </group>
          </>
        );
      },
    },
    {
      cue: "1.catch",
      cut: 1.18,
      ...cam.push({ on: on(PLACE.city, 0, 1.25, -3.6), dist: 7.4, to: 6.4, yaw: 12, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      subjects: [subProp("no-sword", [0, 0.5, 0], [0.7, 1.1, 0.4]), subProp("no-bread", [0, 0.3, 0], [0.7, 0.6, 0.4])],
      note: "Macro close-up: Iron sword and golden bread loaf shake and puff grey smoke proving ZERO real items exist!",
      stage: (t) => {
        const puff = ease(ramp(t, 0.25, 0.85));
        const sc = 1.2 - puff * 0.3;
        return (
          <>
            <group key="no-sword" position={on(PLACE.city, -0.46, 0.72 + puff * 0.35, -3.6)} scale={sc}>
              <IronSwordProp rotation={[0, t * 4, 0.2]} />
            </group>
            <group key="no-bread" position={on(PLACE.city, 0.46, 0.86 + puff * 0.35, -3.6)} scale={sc * 1.15}>
              <BreadLoafProp rotation={[0, -t * 4, 0]} />
            </group>
            {puff > 0.3 ? (
              <>
                <Puffs position={on(PLACE.city, -0.46, 1.25, -3.6)} color="#b0b8c4" count={10} size={0.18} />
                <Puffs position={on(PLACE.city, 0.46, 1.25, -3.6)} color="#b0b8c4" count={10} size={0.18} />
              </>
            ) : null}
          </>
        );
      },
    },

    // ---- 1.recruit (2.43s) -> 2 cuts: tight on Sterling pitching -> DRAMATIC WIDE ZOOM-OUT spawning 5 black outlined `?` MysteryRecruits in front of the Gold Booth! ----
    {
      cue: "1.recruit",
      ...cam.front({ actor: on(PLACE.city, 0.3, 0.36, -6.25), facing: 0.1, dist: 6.2, to: 5.5, side: -14, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "RECRUIT 5 FRIENDS!", color: "#ffd84d" } },
      subjects: [subActor("sterling-order")],
      note: "Sterling leans over his gold counter grinning wickedly jabbing his finger forward before the wide reveal!",
      stage: (t) => (
        <group key="sterling-order" position={on(PLACE.city, 0.3, 0.36 + Math.abs(Math.sin(t * 7)) * 0.12, -6.25)}>
          <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.14} animation="point" face="grin" time={fastClock(t, 2.3)} />
        </group>
      ),
    },
    {
      cue: "1.recruit",
      cut: 0.72,
      ...cam.push({ on: on(PLACE.city, 0, 1.5, -3.1), dist: 9.2, to: 14.4, yaw: -8, pitch: 13, fov: 52, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "5 MYSTERY RECRUITS = 10 EACH!", color: "#ffe45e" } },
      subjects: [subActor("sterling-wide"), subActor("felint-watch")],
      note: "Wide zoom-out right in front of Sterling's Gold Booth as 5 pitch-black gold-outlined `?` MysteryRecruit silhouettes pop-spawn 1-2-3-4-5 in rhythm!",
      stage: (t) => {
        const spots: Array<[number, number, number]> = [
          [-2.1, -2.5, 0.05],
          [-1.05, -1.35, 0.22],
          [0.0, -0.75, 0.39],
          [1.05, -1.35, 0.56],
          [2.1, -2.5, 0.73],
        ];
        return (
          <>
            <group key="sterling-wide" position={on(PLACE.city, 0, 0.36 + Math.abs(Math.sin(t * 6.5)) * 0.12, -6.25)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0.08} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
            </group>
            <group key="felint-watch" position={on(PLACE.city, -1.1, Math.abs(Math.sin(t * 5.5)) * 0.08, -3.55)}>
              <Felint showNameTag rotationY={0.22} animation="wave" face="wow" time={fastClock(t, 2.0)} />
            </group>
            {spots.map(([mx, mz, spawnAt], i) => {
              const s = pop(t, spawnAt, 0.24);
              if (s <= 0.01) return null;
              return (
                <React.Fragment key={i}>
                  <group key={`mystery-${i}`} position={on(PLACE.city, mx, Math.abs(Math.sin(t * 6 + i)) * 0.07, mz)} scale={s}>
                    <MysteryRecruit
                      rotationY={mx * -0.08}
                      outlineColor="#ffe45e"
                      questionColor="#ffffff"
                      badge={`#${i + 1}`}
                      animation="wave"
                      time={fastClock(t, 2.0, i * 0.35)}
                    />
                  </group>
                  {t >= spawnAt && t < spawnAt + 0.55 ? (
                    <Puffs position={on(PLACE.city, mx, 0.95, mz)} color="#ffe45e" count={8} size={0.16} />
                  ) : null}
                </React.Fragment>
              );
            })}
          </>
        );
      },
    },

    // ---- 2.invite (1.92s) -> blazing 6-avatar sprint TOWARD Sterling's Golden Booth (3/4 front-side view with Booth + Sterling ahead!) ----
    {
      cue: "2.invite",
      ...cam.push({ on: on(PLACE.city, 0.5, 1.15, -1.2), dist: 12.6, to: 10.6, yaw: -116, pitch: 11, fov: 52 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "FELINT BRINGS 5 FRIENDS!", color: "#4ce87a" } },
      subjects: [subActor("felint-lead"), subActor("rec-1"), subActor("rec-2")],
      note: "High-energy recruiting rush TOWARD Sterling's Golden Booth: 3/4 front-side plaza shot — Felint leads 5 friends sprinting STRAIGHT UP the Emerald Exchange toward Sterling's Golden Booth ahead!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.city, 1.5, 0, 0.5), on(PLACE.city, -0.3, 0, -3.1), t, 0, 1.82);
        const offsets: [number, number][] = [[-0.85, 0.85], [0.85, 0.75], [-0.35, 1.75], [1.25, 1.7], [0.4, 2.5]];
        return (
          <>
            <group key="felint-lead" position={wf.position}>
              <Felint showNameTag rotationY={wf.rotationY} animation={wf.moving ? "run" : "idle"} animDistance={wf.animDistance * 1.25} face="grin" time={fastClock(t, 2.3)} />
            </group>
            {offsets.map(([dx, dz], i) => {
              const wr = moveBetween(on(PLACE.city, 1.5 + dx, 0, 0.5 + dz), on(PLACE.city, -0.3 + dx, 0, -3.1 + dz), t, 0.04 * i, 1.85);
              const k = i === 0 ? "rec-1" : i === 1 ? "rec-2" : `rec_${i}`;
              return (
                <group key={k} position={wr.position}>
                  <CitizenLead variant={VARIANTS[i % VARIANTS.length]} rotationY={wr.rotationY} animation={wr.moving ? "run" : "idle"} animDistance={wr.animDistance * 1.25} face="smile" time={fastClock(t, 2.2, i * 0.3)}>
                    <HeldEmerald scale={0.95} />
                  </CitizenLead>
                </group>
              );
            })}
            <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.city, 0, 0.36, -6.25)} rotationY={0.25} animation="wave" face="grin" time={fastClock(t, 2.2)} />
          </>
        );
      },
    },

    // ---- 2.fifty (1.80s) -> five recruits marching up & physically paying 50 emeralds at Sterling's booth! ----
    {
      cue: "2.fifty",
      ...cam.push({ on: on(PLACE.city, 0, 1.25, -3.2), dist: 11.8, to: 10.2, yaw: 16, pitch: 11, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "5 × 10 = 50 EMERALDS PAID!", color: "#4ce87a" } },
      subjects: [subActor("pay-a"), subActor("pay-b"), subActor("sterling-fifty")],
      note: "Five eager recruits march right up to Sterling's booth counter handing over glowing emeralds as emerald piles surge!",
      stage: (t) => {
        const wa = moveBetween(on(PLACE.city, -1.6, 0, -2.2), on(PLACE.city, -1.05, 0, -3.1), t, 0, 0.72);
        const wb = moveBetween(on(PLACE.city, 1.6, 0, -2.2), on(PLACE.city, 1.05, 0, -3.1), t, 0, 0.72);
        return (
          <>
            <group key="sterling-fifty" position={on(PLACE.city, 0, Math.abs(Math.sin(t * 7)) * 0.14, -4.1)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={0} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <group key="pay-a" position={wa.position}>
              <CitizenLead variant="sam" rotationY={wa.moving ? wa.rotationY : 0.45} animation={wa.moving ? "walk" : "idle"} animDistance={wa.animDistance * 1.15} pose={wa.moving ? undefined : reachGrabPose(ramp(t, 0.7, 1.6), false)} face="smile" time={fastClock(t, 2.0)}>
                <HeldEmerald scale={1.1} />
              </CitizenLead>
            </group>
            <group key="pay-b" position={wb.position}>
              <CitizenLead variant="maya" rotationY={wb.moving ? wb.rotationY : -0.45} animation={wb.moving ? "walk" : "idle"} animDistance={wb.animDistance * 1.15} pose={wb.moving ? undefined : reachGrabPose(ramp(t, 0.7, 1.6), false)} face="grin" time={fastClock(t, 2.0, 0.3)}>
                <HeldEmerald scale={1.1} />
              </CitizenLead>
            </group>
            <CitizenLead variant="alex" position={on(PLACE.city, -2.0, 0, -2.0)} rotationY={0.6} animation="wave" face="smile" time={fastClock(t, 2.0, 0.3)} />
            <CitizenLead variant="builder" position={on(PLACE.city, 2.0, 0, -2.0)} rotationY={-0.6} animation="wave" face="smile" time={fastClock(t, 2.0, 0.6)} />
            <EmeraldStack position={on(PLACE.city, 0, 1.35, -5.2)} count={8} scale={0.9 + ease(ramp(t, 0, 1.2)) * 0.35} />
            <Puffs position={on(PLACE.city, 0, 1.8, -4.6)} color="#1fe066" count={10} size={0.16} />
          </>
        );
      },
    },

    // ---- 2.split (2.23s) -> 2 crisp visual-math handoff cuts: Sterling pockets 25 -> slides 25 to Felint! ----
    {
      cue: "2.split",
      ...cam.push({ on: on(PLACE.city, 0.1, 1.1, -3.7), dist: 8.8, to: 7.6, yaw: -16, pitch: 9, fov: 48 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "STERLING KEEPS 25", color: "#ffd84d" } },
      subjects: [subActor("sterling-keep"), subProp("stack-s", [0, 0.35, 0], [0.85, 0.75, 0.85])],
      note: "Sterling steps in front of his booth sweeping 25 gleaming emeralds straight into his own pocket!",
      stage: (t) => (
        <>
          <group key="sterling-keep" position={on(PLACE.city, 0.75, 0, -3.75)}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={-0.45} pose={reachGrabPose(ramp(t, 0, 0.9), false)} face="laugh">
              <HeldEmerald scale={1.2} />
            </EliteLead>
          </group>
          <group key="stack-s" position={on(PLACE.city, -0.35, Math.abs(Math.sin(t * 6)) * 0.08, -3.65)}>
            <EmeraldStack count={6} scale={1.15} />
          </group>
        </>
      ),
    },
    {
      cue: "2.split",
      cut: 1.12,
      ...cam.push({ on: on(PLACE.city, -0.1, 1.1, -3.6), dist: 8.6, to: 7.4, yaw: 18, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "FELINT GETS 25!", color: "#4ce87a" } },
      subjects: [subActor("felint-get"), subProp("stack-f", [0, 0.35, 0], [0.85, 0.75, 0.85])],
      note: "Sterling slides 25 emeralds across the counter right into Felint's ecstatic hands!",
      stage: (t) => (
        <>
          <group key="felint-get" position={on(PLACE.city, -0.75, 0, -3.2)}>
            <Felint showNameTag rotationY={0.55} pose={reachGrabPose(ramp(t, 0, 0.9), false)} face="grin">
              <HeldEmerald scale={1.25} />
            </Felint>
          </group>
          <group key="stack-f" position={on(PLACE.city, 0.35, Math.abs(Math.sin(t * 7)) * 0.1, -3.7)}>
            <EmeraldStack count={6} scale={1.15} />
          </group>
          <Puffs position={on(PLACE.city, 0.35, 0.9, -3.7)} color="#1fe066" count={10} size={0.16} />
        </>
      ),
    },

    // ---- 2.win (2.60s) -> 2 celebratory cuts: Felint jumping cheering -> whole crowd staring amazed! ----
    {
      cue: "2.win",
      ...cam.front({ actor: on(PLACE.city, 0, 0, -1.8), facing: 0.12, dist: 6.2, to: 5.2, side: -16, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "10 → 25 EMERALDS!!", color: "#4ce87a" } },
      impacts: [{ at: 0.25, amp: 0.12, dur: 0.18 }],
      subjects: [subActor("felint-win")],
      note: "Pure hype hook! Felint leaps cheering high holding gleaming emeralds as green sparkles pop around him!",
      stage: (t) => (
        <>
          <group key="felint-win" position={on(PLACE.city, 0, Math.abs(Math.sin(t * 8)) * 0.36, -1.8)}>
            <Felint showNameTag rotationY={0.14} animation="cheer" face="laugh" time={fastClock(t, 2.4)}>
              <HeldEmerald scale={1.25} />
            </Felint>
          </group>
          <Puffs position={on(PLACE.city, 0, 1.8, -1.8)} color="#1fe066" count={12} size={0.18} />
        </>
      ),
    },
    {
      cue: "2.win",
      cut: 1.3,
      ...cam.push({ on: on(PLACE.city, 0, 1.15, 0.8), dist: 11.4, to: 9.8, yaw: 16, pitch: 10, fov: 50 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("crowd-a"), subActor("crowd-b")],
      note: "Word spreads fast! Citizens rush forward cheering excitedly toward Felint's green emerald windfall!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.city, -1.2, 0, -0.6), on(PLACE.city, -1.1, 0, 1.4), t, 0, 0.85);
        const w2 = moveBetween(on(PLACE.city, 1.2, 0, -0.6), on(PLACE.city, 1.1, 0, 1.4), t, 0, 0.85);
        return (
          <>
            <group key="crowd-a" position={w1.position}>
              <CitizenLead variant="sam" rotationY={w1.moving ? w1.rotationY : 0.35} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance * 1.2} face="wow" time={fastClock(t, 2.2)} />
            </group>
            <group key="crowd-b" position={w2.position}>
              <CitizenLead variant="maya" rotationY={w2.moving ? w2.rotationY : -0.35} animation={w2.moving ? "run" : "point"} animDistance={w2.animDistance * 1.2} face="grin" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <CitizenLead variant="alex" position={on(PLACE.city, 0, 0, -0.4)} rotationY={0.1} animation="jump" face="laugh" time={fastClock(t, 2.2, 0.8)} />
          </>
        );
      },
    },

    // ---- 2.real (1.80s) -> excited town rush believing the shortcut works, sprinting TOWARD Sterling's Booth! ----
    {
      cue: "2.real",
      ...cam.push({ on: on(PLACE.city, -0.2, 1.15, -0.9), dist: 12.2, to: 10.4, yaw: 116, pitch: 11, fov: 52 }),
      zone: "city",
      look: "overworld-day",
      subjects: [subActor("real-a"), subActor("real-b")],
      note: "FOMO wave running TOWARD Sterling's Golden Booth! 3/4 side-front view of eager citizens sprinting up the Emerald Exchange waving emeralds!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.city, -1.6, 0, 0.9), on(PLACE.city, -0.4, 0, -2.8), t, 0, 1.72);
        const w2 = moveBetween(on(PLACE.city, -0.2, 0, 1.2), on(PLACE.city, 0.9, 0, -2.5), t, 0, 1.72);
        const w3 = moveBetween(on(PLACE.city, -1.0, 0, 2.0), on(PLACE.city, 0.2, 0, -1.7), t, 0, 1.72);
        return (
          <>
            <group key="real-a" position={w1.position}>
              <CitizenLead variant="alex" rotationY={w1.rotationY} animation={w1.moving ? "run" : "cheer"} animDistance={w1.animDistance * 1.2} face="grin" time={fastClock(t, 2.2)}>
                <HeldEmerald scale={1.0} />
              </CitizenLead>
            </group>
            <group key="real-b" position={w2.position}>
              <CitizenLead variant="builder" rotationY={w2.rotationY} animation={w2.moving ? "run" : "cheer"} animDistance={w2.animDistance * 1.2} face="laugh" time={fastClock(t, 2.2, 0.4)}>
                <HeldEmerald scale={1.0} />
              </CitizenLead>
            </group>
            <CitizenLead variant="maya" position={w3.position} rotationY={w3.rotationY} animation={w3.moving ? "run" : "cheer"} animDistance={w3.animDistance * 1.2} face="grin" time={fastClock(t, 2.2, 0.8)} />
            <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.city, 0, 0.36, -6.25)} rotationY={-0.25} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
          </>
        );
      },
    },

    // ---- 2.join (1.85s) -> next wave sprinting eagerly TOWARD the Golden Booth! ----
    {
      cue: "2.join",
      ...cam.push({ on: on(PLACE.city, 0.2, 1.15, -2.0), dist: 11.6, to: 10.0, yaw: -106, pitch: 11, fov: 52 }),
      zone: "city",
      look: "overworld-day",
      hud: { banner: { text: "NEXT WAVE RUSHES IN!", color: "#ffd84d" } },
      subjects: [subActor("join-a"), subActor("join-b")],
      note: "Gold rush surge TOWARD Sterling's Golden Booth: five new citizens sprint up the Emerald Grand Exchange waving bright emeralds!",
      stage: (t) => {
        const positions: [number, number][] = [[1.6, 1.5], [2.8, 2.2], [0.8, 2.6], [2.1, 3.2], [1.4, 0.6]];
        return (
          <>
            {positions.map(([dx, dz], i) => {
              const w = moveBetween(on(PLACE.city, dx, 0, dz), on(PLACE.city, dx - 1.9, 0, dz - 4.0), t, 0, 1.78);
              const k = i === 0 ? "join-a" : i === 1 ? "join-b" : `jn_${i}`;
              return (
                <group key={k} position={w.position}>
                  <CitizenLead variant={VARIANTS[i % VARIANTS.length]} rotationY={w.rotationY} animation={w.moving ? "run" : "idle"} animDistance={w.animDistance * 1.25} face="grin" time={fastClock(t, 2.3, i * 0.25)}>
                    <HeldEmerald scale={1.0} />
                  </CitizenLead>
                </group>
              );
            })}
            <EliteLead variant="tycoon" crown nameTag="Sterling" position={on(PLACE.city, 0, 0.36, -6.25)} rotationY={0.25} animation="wave" face="laugh" time={fastClock(t, 2.2)} />
          </>
        );
      },
    },
  ],
});
