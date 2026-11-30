import {
  Bubble,
  CitizenLead,
  DecisionConsole,
  EliteLead,
  EmeraldStack,
  Felint,
  HeldEmerald,
  IronCage,
  LeoActor,
  OpeningChest,
  PLACE,
  PayoffMatrixBoard,
  Puffs,
  cam,
  ease,
  faceTo,
  fastClock,
  leverSlamPose,
  moveBetween,
  on,
  pop,
  ramp,
  reachGrabPose,
  sadPose,
  shockRecoilPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 1 Scene 1 (16 cues -> 28 high-retention cuts):
 * Cold-open 100-emerald paradox -> Vault heist & bridge chase -> Sunlit Courthouse Booths & 4 Payoff Outcomes!
 * Cues: 1.hook .. 3.five
 */
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The 100-Emerald Trap",
  shots: [
    // ---- 1.hook (2.10s) -> 2 cuts: Frame-0 Lead Hook (<=8.5m!) on chest + twin booths -> dramatic cage slam flash! ----
    {
      cue: "1.hook",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, 0.55), dist: 8.5, to: 7.4, yaw: -8, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "THE PRISONER'S DILEMMA!", color: "#ffd84d" } },
      impacts: [{ at: 0.14, amp: 0.14, dur: 0.22 }],
      subjects: [subProp("hook-chest", [0, 0.5, 0], [1.1, 1.1, 0.9]), subActor("hook-felint"), subActor("hook-leo")],
      note: "Frame-0 visual hook: gleaming 100-emerald chest sits between Felint and Leo striding eagerly in front of twin Dilemma Booths!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.25, 0, 0.25), on(PLACE.plaza, -0.92, 0, 0.62), t, 0, 0.72);
        const wl = moveBetween(on(PLACE.plaza, 1.25, 0, 0.25), on(PLACE.plaza, 0.92, 0, 0.62), t, 0, 0.72);
        return (
          <>
            <group key="hook-chest" position={on(PLACE.plaza, 0, Math.sin(t * 6) * 0.04, 0.55)}>
              <OpeningChest open={ease(ramp(t, 0.05, 0.65))} contents="gold" scale={1.15} />
              <EmeraldStack position={[0, 0.65, 0]} count={5} scale={0.75} />
            </group>
            <group key="hook-felint" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.45} animation={wf.moving ? "run" : "point"} animDistance={wf.animDistance * 1.2} face="wow" time={fastClock(t, 2.2)} />
            </group>
            <group key="hook-leo" position={wl.position}>
              <LeoActor rotationY={wl.moving ? wl.rotationY : -0.45} animation={wl.moving ? "run" : "point"} animDistance={wl.animDistance * 1.2} face="wow" time={fastClock(t, 2.2, 0.4)} />
            </group>
            <Puffs position={on(PLACE.plaza, 0, 1.05, 0.55)} color="#1fe066" count={12} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "1.hook",
      cut: 1.05,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.45, -1.4), dist: 14.0, to: 12.6, yaw: 18, pitch: 12, fov: 50, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("felint-b"), subActor("leo-b")],
      note: "Quick wide flash of twin Courthouse Dilemma Booths framing the central 100-emerald prize!",
      stage: (t) => (
        <>
          <OpeningChest position={on(PLACE.plaza, 0, 0, -0.45)} open={1} contents="gold" />
          <group key="felint-b" position={on(PLACE.plaza, -1.95, 0 + Math.abs(Math.sin(t * 5)) * 0.08, -1.55)}>
            <Felint showNameTag rotationY={0.22} animation="lookAround" face="uneasy" time={fastClock(t, 2.0)} />
          </group>
          <group key="leo-b" position={on(PLACE.plaza, 1.95, 0 + Math.abs(Math.sin(t * 5 + 1)) * 0.08, -1.55)}>
            <LeoActor rotationY={-0.22} animation="lookAround" face="uneasy" time={fastClock(t, 2.0, 0.3)} />
          </group>
          <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} />
          <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} />
        </>
      ),
    },

    // ---- 1.fifty (2.07s) -> 2 cuts: sunlit bridge celebration sprint carrying +50 emeralds each! ----
    {
      cue: "1.fifty",
      ...cam.track({ from: on(PLACE.bridge, 0, 0.2, -2.5), to: on(PLACE.bridge, 0, 0.2, 2.2), sideDist: 7.4, side: 1, height: 1.55, lead: 1.2, fov: 50 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "COULD SPLIT: +50 EACH!", color: "#4ce87a" } },
      subjects: [subActor("f-fifty"), subActor("l-fifty")],
      note: "What SHOULD happen: Felint and Leo jog cheerfully across the sunlit castle bridge flashing +50 emeralds each!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.85, 0, -3.2), on(PLACE.bridge, -0.85, 0, 2.4), t, 0, 2.0);
        const wl = moveBetween(on(PLACE.bridge, 0.85, 0, -3.2), on(PLACE.bridge, 0.85, 0, 2.4), t, 0, 2.0);
        return (
          <>
            <group key="f-fifty" position={wf.position}>
              <Felint showNameTag rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.2} face="grin" time={fastClock(t, 2.2)}>
                <HeldEmerald scale={1.15} />
              </Felint>
            </group>
            <group key="l-fifty" position={wl.position}>
              <LeoActor rotationY={wl.rotationY} animation="run" animDistance={wl.animDistance * 1.2} face="laugh" time={fastClock(t, 2.2, 0.4)}>
                <HeldEmerald scale={1.15} />
              </LeoActor>
            </group>
            <Puffs position={on(PLACE.bridge, 0, 1.3, 0)} color="#4ce87a" count={12} size={0.18} />
          </>
        );
      },
    },

    // ---- 1.cages (2.63s) -> 2 cuts: lever slam close-up -> twin iron cages crash down! ----
    {
      cue: "1.cages",
      ...cam.push({ on: on(PLACE.plaza, -1.95, 1.25, -1.0), dist: 7.4, to: 6.2, yaw: 28, pitch: 10, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH SLAM RED!!", color: "#ff443a" } },
      impacts: [{ at: 0.55, amp: 0.18, dur: 0.24 }],
      subjects: [subActor("f-slam"), subProp("f-con", [0, 0.6, 0], [1.5, 1.2, 0.8])],
      note: "Cut 1: Felint leans hard yanking the glowing red lever down with full body weight!",
      stage: (t) => {
        const pull = ease(ramp(t, 0, 0.72));
        return (
          <>
            <group key="f-slam" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={leverSlamPose(ramp(t, 0, 0.9))} face="angry" />
            </group>
            <group key="f-con" position={on(PLACE.plaza, -1.95, 0 + Math.sin(t * 20) * 0.015 * pull, -0.65)}>
              <DecisionConsole redPulled={pull} />
            </group>
            {pull > 0.65 ? <Puffs position={on(PLACE.plaza, -1.55, 1.4, -0.65)} color="#ff3b30" count={10} size={0.18} /> : null}
          </>
        );
      },
    },
    {
      cue: "1.cages",
      cut: 1.28,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.4, -1.4), dist: 11.95, to: 11.2, yaw: -16, pitch: 10, fov: 52, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "LOCKED IN IRON CAGES!", color: "#ff443a" } },
      impacts: [{ at: 0.36, amp: 0.24, dur: 0.3 }],
      subjects: [subActor("f-caged"), subActor("l-caged")],
      note: "Cut 2: CLANG!! Heavy iron prison cages crash straight down over BOTH best friends' booths!",
      stage: (t) => {
        const drop = ease(ramp(t, 0.05, 0.42));
        return (
          <>
            <group key="f-caged" position={on(PLACE.plaza, -1.95, 0, -1.6)}>
              <Felint showNameTag rotationY={0.12} pose={shockRecoilPose(t * 1.6)} face="fear" />
            </group>
            <group key="l-caged" position={on(PLACE.plaza, 1.95, 0, -1.6)}>
              <LeoActor rotationY={-0.12} pose={shockRecoilPose(t * 1.6)} face="fear" />
            </group>
            <IronCage position={on(PLACE.plaza, -1.95, 0, -1.6)} drop={drop} width={2.35} />
            <IronCage position={on(PLACE.plaza, 1.95, 0, -1.6)} drop={drop} width={2.35} />
            {drop > 0.85 ? (
              <>
                <Puffs position={on(PLACE.plaza, -1.95, 0.4, -0.5)} color="#c8d0dc" count={10} size={0.22} />
                <Puffs position={on(PLACE.plaza, 1.95, 0.4, -0.5)} color="#c8d0dc" count={10} size={0.22} />
              </>
            ) : null}
          </>
        );
      },
    },

    // ---- 1.crazy (2.23s) -> 2 cuts: smug Sterling strutting close-up -> paradox push onto confused Felint ----
    {
      cue: "1.crazy",
      ...cam.front({ actor: on(PLACE.plaza, 0, 0, 1.4), facing: 0.12, dist: 6.2, to: 5.2, side: 20, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "NEITHER MADE A MISTAKE?!", color: "#ffe45e" } },
      subjects: [subActor("sterling-crazy")],
      note: "Low dramatic push on Mayor Sterling striding proudly forward behind his golden crown!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.plaza, -0.35, 0, 0.65), on(PLACE.plaza, 0.05, 0, 1.55), t, 0, 0.85);
        return (
          <group key="sterling-crazy" position={ws.position}>
            <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={ws.moving ? ws.rotationY : 0.14} animation={ws.moving ? "walk" : "laugh"} animDistance={ws.animDistance * 1.15} face="laugh" time={fastClock(t, 2.3)} />
          </group>
        );
      },
    },
    {
      cue: "1.crazy",
      cut: 1.12,
      ...cam.front({ actor: on(PLACE.plaza, -1.95, 0, -1.6), facing: 0.18, dist: 5.8, to: 4.9, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("felint-paradox")],
      note: "Tight close-up through the bars: Felint shrugs bewildered — pure logic caused the disaster!",
      stage: (t) => (
        <>
          <group key="felint-paradox" position={on(PLACE.plaza, -1.95, 0 + Math.abs(Math.sin(t * 5)) * 0.06, -1.6)}>
            <Felint showNameTag rotationY={0.18} animation="shrug" face="wow" time={fastClock(t, 2.0)} />
          </group>
          <IronCage position={on(PLACE.plaza, -1.95, 0, -1.6)} drop={1} width={2.35} />
          <Bubble text="HOW?!" dark position={on(PLACE.plaza, -1.95, 2.85, -1.6)} scale={0.44 * pop(t, 0.08)} />
        </>
      ),
    },

    // ---- 2.heist (2.63s) -> 2 cuts: Vault raid dash -> sprinting out holding glowing emeralds! ----
    {
      cue: "2.heist",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.4, -7.2), dist: 11.4, to: 9.8, yaw: -14, pitch: 10, fov: 50 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { clock: "10 MINUTES EARLIER · VAULT HEIST" },
      subjects: [subActor("heist-f"), subActor("heist-l")],
      note: "Flashback to Sterling's Gold Vault: Felint and Leo bolt out past the gold vault doors clutching shining emeralds!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.9, 0, -8.4), on(PLACE.bridge, -0.85, 0, -5.6), t, 0, 1.3);
        const wl = moveBetween(on(PLACE.bridge, 0.9, 0, -8.4), on(PLACE.bridge, 0.85, 0, -5.6), t, 0, 1.3);
        return (
          <>
            <group key="heist-f" position={wf.position}>
              <Felint showNameTag rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.25} face="grin" time={fastClock(t, 2.3)}>
                <HeldEmerald scale={0.85} />
              </Felint>
            </group>
            <group key="heist-l" position={wl.position}>
              <LeoActor rotationY={wl.rotationY} animation="run" animDistance={wl.animDistance * 1.25} face="grin" time={fastClock(t, 2.3, 0.35)}>
                <HeldEmerald scale={0.85} />
              </LeoActor>
            </group>
            <Puffs position={on(PLACE.bridge, 0, 1.4, -7.6)} color="#ffd84d" count={12} size={0.2} />
          </>
        );
      },
    },
    {
      cue: "2.heist",
      cut: 1.32,
      ...cam.track({ from: on(PLACE.bridge, 0, 0.2, -4.8), to: on(PLACE.bridge, 0, 0.2, -0.5), sideDist: 7.4, side: -1, height: 1.6, lead: 1.3, fov: 50 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "VAULT RAIDED: 100 EMERALDS!", color: "#ffd84d" } },
      subjects: [subActor("heist-f2"), subActor("heist-l2")],
      note: "Dynamic tracking shot down the stone castle bridge as both friends sprint full speed with guards giving chase behind!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.85, 0, -5.0), on(PLACE.bridge, -0.85, 0, -0.2), t, 0, 1.28);
        const wl = moveBetween(on(PLACE.bridge, 0.85, 0, -5.0), on(PLACE.bridge, 0.85, 0, -0.2), t, 0, 1.28);
        const wg = moveBetween(on(PLACE.bridge, 0, 0, -7.2), on(PLACE.bridge, 0, 0, -3.4), t, 0, 1.28);
        return (
          <>
            <group key="heist-f2" position={wf.position}>
              <Felint showNameTag rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.3} face="wow" time={fastClock(t, 2.4)}>
                <HeldEmerald />
              </Felint>
            </group>
            <group key="heist-l2" position={wl.position}>
              <LeoActor rotationY={wl.rotationY} animation="run" animDistance={wl.animDistance * 1.3} face="wow" time={fastClock(t, 2.4, 0.3)}>
                <HeldEmerald />
              </LeoActor>
            </group>
            <CitizenLead variant="builder" position={wg.position} rotationY={wg.rotationY} animation="run" animDistance={wg.animDistance * 1.25} face="angry" time={fastClock(t, 2.4)} />
          </>
        );
      },
    },

    // ---- 2.busted (2.40s) -> 2 cuts: Guards slam barricade across bridge -> friends freeze hands up! ----
    {
      cue: "2.busted",
      ...cam.push({ on: on(PLACE.bridge, 0, 1.2, 3.2), dist: 11.4, to: 9.8, yaw: 12, pitch: 10, fov: 50, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "BUSTED ON THE BRIDGE!!", color: "#ff443a" } },
      impacts: [{ at: 0.32, amp: 0.16, dur: 0.2 }],
      subjects: [subActor("bust-f"), subActor("bust-l"), subActor("guard-a")],
      note: "Two armored castle guards step across the south bridge arch cutting Felint and Leo dead in their tracks!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, -0.8, 0, 0.8), on(PLACE.bridge, -0.8, 0, 2.3), t, 0, 0.65);
        const wl = moveBetween(on(PLACE.bridge, 0.8, 0, 0.8), on(PLACE.bridge, 0.8, 0, 2.3), t, 0, 0.65);
        return (
          <>
            <group key="bust-f" position={wf.position}>
              <Felint showNameTag rotationY={0} animation={wf.moving ? "run" : "idle"} animDistance={wf.animDistance * 1.2} pose={wf.moving ? undefined : shockRecoilPose((t - 0.6) * 2)} face="fear" time={fastClock(t, 2.2)} />
            </group>
            <group key="bust-l" position={wl.position}>
              <LeoActor rotationY={0} animation={wl.moving ? "run" : "idle"} animDistance={wl.animDistance * 1.2} pose={wl.moving ? undefined : shockRecoilPose((t - 0.6) * 2)} face="fear" time={fastClock(t, 2.2, 0.3)} />
            </group>
            <group key="guard-a" position={on(PLACE.bridge, -1.0, Math.abs(Math.sin(t * 6)) * 0.08, 4.4)}>
              <CitizenLead variant="builder" rotationY={Math.PI} animation="point" face="angry" time={fastClock(t, 2.2)} />
            </group>
            <CitizenLead variant="builder" position={on(PLACE.bridge, 1.0, 0, 4.4)} rotationY={Math.PI} animation="point" face="angry" time={fastClock(t, 2.2, 0.4)} />
            <Bubble text="FREEZE!" dark position={on(PLACE.bridge, 0, 2.65, 4.4)} scale={0.46 * pop(t, 0.15)} />
          </>
        );
      },
    },
    {
      cue: "2.busted",
      cut: 1.2,
      ...cam.front({ actor: on(PLACE.bridge, 0, 0, 2.3), facing: 0, dist: 7.4, to: 6.2, side: -24, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "bridge",
      look: "overworld-day",
      subjects: [subActor("bust-f2"), subActor("bust-l2")],
      note: "Reaction close-up: Felint and Leo throw their hands up caught red-handed!",
      stage: (t) => (
        <>
          <group key="bust-f2" position={on(PLACE.bridge, -0.85, Math.abs(Math.sin(t * 5)) * 0.06, 2.3)}>
            <Felint showNameTag rotationY={0.1} pose={shockRecoilPose(0.5 + t * 0.6)} face="fear" />
          </group>
          <group key="bust-l2" position={on(PLACE.bridge, 0.85, Math.abs(Math.sin(t * 5 + 1)) * 0.06, 2.3)}>
            <LeoActor rotationY={-0.1} pose={shockRecoilPose(0.5 + t * 0.6)} face="fear" />
          </group>
        </>
      ),
    },

    // ---- 2.booths (2.03s) -> wide plaza march into the two separate glass booths! ----
    {
      cue: "2.booths",
      ...cam.crane({ on: on(PLACE.plaza, 0, 1.3, -1.2), dist: 14.0, toDist: 12.2, yaw: -18, fromPitch: 24, toPitch: 12, fov: 52 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "SEPARATED INTO GLASS BOOTHS!", color: "#68b5ff" } },
      subjects: [subActor("march-f"), subActor("march-l"), subActor("march-s")],
      note: "High behind-OTS sweeping crane onto the sunlit Courthouse Plaza: Sterling directs Felint into the Left Booth and Leo into the Right Booth!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.plaza, -1.2, 0, 1.8), on(PLACE.plaza, -1.95, 0, -1.5), t, 0, 1.55);
        const wl = moveBetween(on(PLACE.plaza, 1.2, 0, 1.8), on(PLACE.plaza, 1.95, 0, -1.5), t, 0, 1.55);
        return (
          <>
            <group key="march-f" position={wf.position}>
              <Felint showNameTag rotationY={wf.moving ? wf.rotationY : 0.12} animation={wf.moving ? "walk" : "idle"} animDistance={wf.animDistance * 1.15} face="uneasy" time={fastClock(t, 2.0)} />
            </group>
            <group key="march-l" position={wl.position}>
              <LeoActor rotationY={wl.moving ? wl.rotationY : -0.12} animation={wl.moving ? "walk" : "idle"} animDistance={wl.animDistance * 1.15} face="uneasy" time={fastClock(t, 2.0, 0.3)} />
            </group>
            <group key="march-s" position={on(PLACE.plaza, 0, Math.abs(Math.sin(t * 6)) * 0.08, 0.9)}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={Math.PI} animation="point" face="grin" time={fastClock(t, 2.1)} />
            </group>
          </>
        );
      },
    },

    // ---- 2.mute (2.47s) -> 2 snappy cuts: Felint waving muted -> Leo squinting across the glass! ----
    {
      cue: "2.mute",
      ...cam.front({ actor: on(PLACE.plaza, -1.95, 0, -1.55), facing: 0.25, dist: 5.8, to: 4.9, side: 20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "SERVER CHAT MUTED · NO TALKING!", color: "#ff5548" } },
      subjects: [subActor("mute-f")],
      note: "Cut 1: Felint taps the glass waving frantically trying to signal Leo — CHAT MUTED!",
      stage: (t) => (
        <>
          <group key="mute-f" position={on(PLACE.plaza, -1.95, 0 + Math.abs(Math.sin(t * 6)) * 0.08, -1.55)}>
            <Felint showNameTag rotationY={0.35} animation="wave" face="wow" time={fastClock(t, 2.3)} />
          </group>
          <Bubble text="CHAT MUTED!" dark position={on(PLACE.plaza, -1.95, 2.65, -1.55)} scale={0.44 * pop(t, 0.08)} />
        </>
      ),
    },
    {
      cue: "2.mute",
      cut: 1.24,
      ...cam.front({ actor: on(PLACE.plaza, 1.95, 0, -1.55), facing: -0.25, dist: 5.8, to: 4.9, side: -20, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("mute-l")],
      note: "Cut 2: Across the plaza, Leo shrugs helplessly behind glass — zero communication allowed!",
      stage: (t) => (
        <>
          <group key="mute-l" position={on(PLACE.plaza, 1.95, 0 + Math.abs(Math.sin(t * 5)) * 0.08, -1.55)}>
            <LeoActor rotationY={-0.35} animation="shrug" face="uneasy" time={fastClock(t, 2.1)} />
          </group>
          <Bubble text="CAN'T HEAR!" dark position={on(PLACE.plaza, 1.95, 2.65, -1.55)} scale={0.44 * pop(t, 0.08)} />
        </>
      ),
    },

    // ---- 3.chest (2.33s) -> 2 cuts: hero push on gleaming 100-emerald chest -> Sterling pitching the rules! ----
    {
      cue: "3.chest",
      ...cam.push({ on: on(PLACE.plaza, 0, 0.85, -0.45), dist: 6.4, to: 4.9, yaw: -22, pitch: 14, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "PRIZE CHEST: 100 EMERALDS!", color: "#4ce87a" } },
      subjects: [subProp("center-chest", [0, 0.55, 0], [1.2, 1.1, 1.0])],
      note: "Mouth-watering hero push onto the central oak chest brimming with 100 sparkling green emeralds!",
      stage: (t) => (
        <>
          <group key="center-chest" position={on(PLACE.plaza, 0, Math.sin(t * 5) * 0.03, -0.45)}>
            <OpeningChest open={ease(ramp(t, 0.05, 0.72))} contents="gold" scale={1.25} />
          </group>
          <Puffs position={on(PLACE.plaza, 0, 1.15, -0.45)} color="#1fe066" count={14} size={0.18} />
        </>
      ),
    },
    {
      cue: "3.chest",
      cut: 1.18,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.25, -0.9), dist: 14.0, to: 12.6, yaw: 14, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("f-stare"), subActor("l-stare")],
      note: "Both booths flank the glowing 100-emerald chest as Felint and Leo lean forward staring at the treasure!",
      stage: (t) => (
        <>
          <OpeningChest position={on(PLACE.plaza, 0, 0, -0.45)} open={1} contents="gold" scale={1.15} />
          <group key="f-stare" position={on(PLACE.plaza, -1.95, 0 + Math.abs(Math.sin(t * 5)) * 0.06, -1.55)}>
            <Felint showNameTag rotationY={0.45} animation="point" face="wow" time={fastClock(t, 2.0)} />
          </group>
          <group key="l-stare" position={on(PLACE.plaza, 1.95, 0 + Math.abs(Math.sin(t * 5 + 1)) * 0.06, -1.55)}>
            <LeoActor rotationY={-0.45} animation="point" face="wow" time={fastClock(t, 2.0, 0.3)} />
          </group>
        </>
      ),
    },

    // ---- 3.buttons (2.30s) -> 2 crisp macro cuts: GREEN BUTTON vs RED LEVER! ----
    {
      cue: "3.buttons",
      ...cam.push({ on: on(PLACE.plaza, -1.95, 1.1, -0.65), dist: 6.8, to: 5.8, yaw: -22, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "GREEN = SHARE · RED = STEAL", color: "#ffd84d" } },
      subjects: [subProp("console-macro", [0, 0.75, 0], [1.6, 1.3, 0.8])],
      note: "Macro close-up on the Decision Console: glowing Green Button on the left, gleaming Red Lever on the right!",
      stage: (t) => (
        <group key="console-macro" position={on(PLACE.plaza, -1.95, 0 + Math.sin(t * 6) * 0.02, -0.65)}>
          <DecisionConsole greenPressed={Math.max(0, Math.sin(t * 5)) * 0.5} redPulled={0} scale={0.85} />
        </group>
      ),
    },
    {
      cue: "3.buttons",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.plaza, 1.95, 1.15, -0.9), dist: 7.2, to: 6.2, yaw: 24, pitch: 14, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subActor("leo-buttons"), subProp("console-l", [0, 0.75, 0], [1.6, 1.3, 0.8])],
      note: "Cut across to Leo eyeing his identical Green Button and Red Lever anxiously!",
      stage: (t) => (
        <>
          <group key="leo-buttons" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
            <LeoActor rotationY={0} animation="lookAround" face="uneasy" time={fastClock(t, 2.2)} />
          </group>
          <group key="console-l" position={on(PLACE.plaza, 1.95, 0 + Math.sin(t * 6) * 0.02, -0.65)}>
            <DecisionConsole greenPressed={0} redPulled={Math.max(0, Math.sin(t * 4)) * 0.35} />
          </group>
        </>
      ),
    },

    // ---- 3.split (2.87s) -> 2 cuts: BOTH PRESS GREEN + Payoff Matrix Cell 0 (+50 / +50 FREE!) ----
    {
      cue: "3.split",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -0.9), dist: 14.0, to: 12.6, yaw: -16, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-day",
      hud: { banner: { text: "BOTH GREEN = +50 EACH & FREE!", color: "#4ce87a" } },
      subjects: [subActor("sp-f"), subActor("sp-l")],
      note: "Outcome 1: Felint and Leo BOTH press their glowing Green Buttons together — green celebration sparks erupt!",
      stage: (t) => {
        const gp = ease(ramp(t, 0.15, 0.55));
        return (
          <>
            <group key="sp-f" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={reachGrabPose(gp, false)} face="grin" />
            </group>
            <group key="sp-l" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={reachGrabPose(gp, false)} face="grin" />
            </group>
            <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} greenPressed={gp} />
            <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} greenPressed={gp} />
            {gp > 0.6 ? (
              <>
                <Puffs position={on(PLACE.plaza, -1.95, 1.4, -0.65)} color="#4ce87a" count={10} size={0.18} />
                <Puffs position={on(PLACE.plaza, 1.95, 1.4, -0.65)} color="#4ce87a" count={10} size={0.18} />
              </>
            ) : null}
          </>
        );
      },
    },
    {
      cue: "3.split",
      cut: 1.44,
      ...cam.push({ on: on(PLACE.plaza, 0, 1.75, 1.5), dist: 9.8, to: 8.6, yaw: 8, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-day",
      subjects: [subProp("matrix-0", [0, 1.8, 0], [2.5, 2.0, 0.4])],
      note: "2x2 Payoff Matrix lights up top-left GREEN/GREEN square (+50 EACH, BOTH FREE)!",
      stage: (t) => (
        <>
          <group key="matrix-0" position={on(PLACE.plaza, 0, 0.28 * (1 - ease(ramp(t, 0, 0.45))) + Math.sin(t * 5) * 0.06, 1.5)}>
            <PayoffMatrixBoard activeCell={0} scale={1.04} />
          </group>
          <EmeraldStack position={on(PLACE.plaza, -2.1, 0, 1.9)} count={4} scale={0.9} />
          <EmeraldStack position={on(PLACE.plaza, 2.1, 0, 1.9)} count={4} scale={0.9} />
        </>
      ),
    },

    // ---- 3.steal (1.60s) -> betrayal mismatch! Felint pulls RED while Leo hits GREEN! ----
    {
      cue: "3.steal",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -0.9), dist: 14.0, to: 12.6, yaw: 18, pitch: 11, fov: 50, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "YOU PULL RED · FRIEND PRESSES GREEN!", color: "#ff8c38" } },
      subjects: [subActor("st-f"), subActor("st-l")],
      note: "Outcome 2 setup: Felint yanks RED while loyal Leo presses GREEN!",
      stage: (t) => {
        const a = ease(ramp(t, 0.12, 0.65));
        return (
          <>
            <group key="st-f" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={leverSlamPose(ramp(t, 0, 0.78))} face="grin" />
            </group>
            <group key="st-l" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={reachGrabPose(a, false)} face="smile" />
            </group>
            <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} redPulled={a} />
            <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} greenPressed={a} />
          </>
        );
      },
    },

    // ---- 3.hundred (1.90s) -> traitor sprints free carrying ALL 100 EMERALDS across bridge! ----
    {
      cue: "3.hundred",
      ...cam.track({ from: on(PLACE.bridge, 0, 0.2, -2.2), to: on(PLACE.bridge, 0, 0.2, 2.5), sideDist: 6.4, side: -1, height: 1.5, lead: 1.3, fov: 48 }),
      zone: "bridge",
      look: "overworld-day",
      hud: { banner: { text: "YOU GRAB ALL 100 EMERALDS!", color: "#ffd84d" } },
      subjects: [subActor("f-100")],
      note: "Traitor dashes triumphantly down the sunlit bridge grabbing ALL 100 emeralds!",
      stage: (t) => {
        const wf = moveBetween(on(PLACE.bridge, 0, 0, -3.0), on(PLACE.bridge, 0, 0, 2.8), t, 0, 1.85);
        return (
          <>
            <group key="f-100" position={wf.position}>
              <Felint showNameTag rotationY={wf.rotationY} animation="run" animDistance={wf.animDistance * 1.3} face="laugh" time={fastClock(t, 2.4)}>
                <HeldEmerald scale={1.35} />
              </Felint>
            </group>
            <Puffs position={wf.position} color="#ffd84d" count={10} size={0.18} />
          </>
        );
      },
    },

    // ---- 3.ten (1.83s) -> SLAM! 10 DAYS CAGED iron cage crashes onto betrayed Leo! ----
    {
      cue: "3.ten",
      ...cam.push({ on: on(PLACE.plaza, 1.95, 1.3, -1.4), dist: 6.8, to: 5.5, yaw: -22, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BETRAYED FRIEND: 10 DAYS CAGED!", color: "#ff443a" } },
      impacts: [{ at: 0.34, amp: 0.22, dur: 0.28 }],
      subjects: [subActor("leo-ten")],
      note: "CLANG!! Heavy iron bars slam over loyal Leo — trapped 10 days with ZERO emeralds!",
      stage: (t) => {
        const drop = ease(ramp(t, 0.04, 0.38));
        return (
          <>
            <group key="leo-ten" position={on(PLACE.plaza, 1.95, 0, -1.6)}>
              <LeoActor rotationY={-0.12} pose={shockRecoilPose(t * 1.8)} face="fear" />
            </group>
            <IronCage position={on(PLACE.plaza, 1.95, 0, -1.6)} drop={drop} width={2.35} />
            <Bubble text="10 DAYS?!" dark position={on(PLACE.plaza, 1.95, 2.85, -1.6)} scale={0.46 * pop(t, 0.38)} />
          </>
        );
      },
    },

    // ---- 3.bothred (2.57s) -> 2 cuts: BOTH PULL RED -> Sterling laughs scooping all 100 emeralds! ----
    {
      cue: "3.bothred",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.35, -0.9), dist: 14.0, to: 12.6, yaw: 16, pitch: 11, fov: 50 }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH RED = STERLING KEEPS ALL 100!", color: "#ff443a" } },
      subjects: [subActor("br-f"), subActor("br-l")],
      note: "Outcome 3: Both players pull RED levers simultaneously — red alarms flash across the plaza!",
      stage: (t) => {
        const p = ease(ramp(t, 0.1, 0.65));
        return (
          <>
            <group key="br-f" position={on(PLACE.plaza, -1.95, 0, -1.55)}>
              <Felint showNameTag rotationY={0} pose={leverSlamPose(ramp(t, 0, 0.75))} face="angry" />
            </group>
            <group key="br-l" position={on(PLACE.plaza, 1.95, 0, -1.55)}>
              <LeoActor rotationY={0} pose={leverSlamPose(ramp(t, 0, 0.75))} face="angry" />
            </group>
            <DecisionConsole position={on(PLACE.plaza, -1.95, 0, -0.65)} redPulled={p} />
            <DecisionConsole position={on(PLACE.plaza, 1.95, 0, -0.65)} redPulled={p} />
          </>
        );
      },
    },
    {
      cue: "3.bothred",
      cut: 1.28,
      ...cam.front({ actor: on(PLACE.plaza, 0, 0, 0.55), facing: 0.12, dist: 6.2, to: 5.2, side: -22, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      subjects: [subActor("sterling-keep")],
      note: "Mayor Sterling marches briskly up slamming the 100-emerald chest lid shut for himself!",
      stage: (t) => {
        const ws = moveBetween(on(PLACE.plaza, -0.4, 0, 0.15), on(PLACE.plaza, 0.05, 0, 0.85), t, 0, 0.72);
        return (
          <>
            <OpeningChest position={on(PLACE.plaza, 0, 0, -0.45)} open={1 - ease(ramp(t, 0.1, 0.6))} contents="gold" />
            <group key="sterling-keep" position={ws.position}>
              <EliteLead variant="tycoon" crown nameTag="Sterling" rotationY={ws.moving ? ws.rotationY : 0.14} animation={ws.moving ? "walk" : "cheer"} animDistance={ws.animDistance * 1.15} face="laugh" time={fastClock(t, 2.3)}>
                <HeldEmerald scale={1.25} />
              </EliteLead>
            </group>
          </>
        );
      },
    },

    // ---- 3.five (2.03s) -> 2x2 Payoff Matrix highlighting bottom-right RED/RED (5 DAYS EACH!) ----
    {
      cue: "3.five",
      ...cam.push({ on: on(PLACE.plaza, 0, 1.75, 1.5), dist: 9.8, to: 8.6, yaw: -8, pitch: 6, fov: 48, ease: "outExpo" }),
      zone: "plaza",
      look: "overworld-sunset",
      hud: { banner: { text: "BOTH CAGED 5 DAYS · 0 EMERALDS!", color: "#ff443a" } },
      subjects: [subProp("matrix-3", [0, 1.8, 0], [2.5, 2.0, 0.4])],
      note: "Payoff Matrix highlights bottom-right RED/RED quadrant: 5 DAYS EACH, 0 EMERALDS while twin cages sit behind!",
      stage: (t) => (
        <>
          <group key="matrix-3" position={on(PLACE.plaza, 0, 0.28 * (1 - ease(ramp(t, 0, 0.45))) + Math.sin(t * 5) * 0.06, 1.5)}>
            <PayoffMatrixBoard activeCell={3} scale={1.04} />
          </group>
          <IronCage position={on(PLACE.plaza, -1.95, 0, -1.6)} drop={1} width={2.35} />
          <IronCage position={on(PLACE.plaza, 1.95, 0, -1.6)} drop={1} width={2.35} />
          <Felint position={on(PLACE.plaza, -1.95, 0, -1.6)} pose={sadPose(t)} face="sad" />
          <LeoActor position={on(PLACE.plaza, 1.95, 0, -1.6)} pose={sadPose(t)} face="sad" />
        </>
      ),
    },
  ],
});
