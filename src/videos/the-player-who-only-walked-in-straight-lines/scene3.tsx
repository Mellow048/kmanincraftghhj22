import {
  Bubble,
  CitizenLead,
  DiamondArmorGift,
  FRIENDS,
  HeldGoldIngot,
  IronMinecart,
  LeoPlayer,
  MinecraftHeartBar,
  PLACE,
  Puffs,
  RexPlayer,
  ServerOwner,
  StoneBillboard,
  cam,
  ease,
  fastClock,
  minecartRidePose,
  moveBetween,
  on,
  pop,
  ramp,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 2 Scene 3 (13 cues -> 22 soaring golden-rail redemption payoff cuts):
 * Gold server alert -> 20 players rally with gold -> Overnight rail build ->
 * Gleaming Golden Powered Rails & Grounded Lanterns -> "NO MOUSE NEEDED" Sign ->
 * Leo glides round curves -> Diamond Armor shower -> Floating Hearts -> Rex's apology -> Subscribe CTA!
 * Cues: 5.ping .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "Golden Rails for Leo",
  shots: [
    // ---- 5.ping (2.23s) -> Golden server alert blasts across spawn square! ----
    {
      cue: "5.ping",
      ...cam.push({ on: on(PLACE.town, 0, 1.35, 0), dist: 8.8, to: 7.2, yaw: -18, pitch: 10, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "SERVER ALERT: BRING GOLD TO SPAWN!", color: "#ffd84d" } },
      impacts: [{ at: 0.25, amp: 0.14, dur: 0.22 }],
      subjects: [subActor("owner-ping")],
      note: "Server Owner sprints into the center of spawn raising a golden ingot skyward pulsing gold beacon rings!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.town, 0, 0, -2.0), on(PLACE.town, 0, 0, 0.4), t, 0, 0.95);
        return (
          <>
            <group key="owner-ping" position={w.position}>
              <ServerOwner rotationY={w.moving ? w.rotationY : 0.12} animation={w.moving ? "run" : "cheer"} animDistance={w.animDistance * 1.2} face="brave" time={fastClock(t, 2.3)}>
                <HeldGoldIngot scale={1.35} />
              </ServerOwner>
            </group>
            <Puffs position={on(PLACE.town, 0, 2.2, 0.4)} color="#ffd84d" count={16} size={0.24} />
          </>
        );
      },
    },

    // ---- 5.rally (2.67s) -> 2 cuts: 20 players sprint into spawn square waving glowing gold ingots! ----
    {
      cue: "5.rally",
      ...cam.crane({ on: on(PLACE.town, 0, 1.2, 0.5), dist: 14.2, toDist: 12.6, yaw: 14, fromPitch: 22, toPitch: 12, fov: 52 }),
      zone: "town",
      look: "overworld-sunset",
      hud: { banner: { text: "20 PLAYERS RALLIED WITH GOLD!", color: "#ffd84d" } },
      subjects: [subActor("rally-a"), subActor("rally-b")],
      note: "Cut 1: Sweeping sunset crane as teammates flood into Spawn Square from every road carrying gleaming gold ingots!",
      stage: (t) => {
        const wa = moveBetween(on(PLACE.town, -2.6, 0, -2.2), on(PLACE.town, -1.2, 0, 0.8), t, 0, 1.25);
        const wb = moveBetween(on(PLACE.town, 2.6, 0, -2.2), on(PLACE.town, 1.2, 0, 0.8), t, 0, 1.25);
        const wc = moveBetween(on(PLACE.town, 0, 0, -3.4), on(PLACE.town, 0, 0, -0.4), t, 0, 1.25);
        return (
          <>
            <group key="rally-a" position={wa.position}>
              <CitizenLead variant="sam" rotationY={wa.rotationY} animation="run" animDistance={wa.animDistance * 1.25} face="grin" time={fastClock(t, 2.3)}>
                <HeldGoldIngot />
              </CitizenLead>
            </group>
            <group key="rally-b" position={wb.position}>
              <CitizenLead variant="maya" rotationY={wb.rotationY} animation="run" animDistance={wb.animDistance * 1.25} face="grin" time={fastClock(t, 2.3, 0.3)}>
                <HeldGoldIngot />
              </CitizenLead>
            </group>
            <CitizenLead variant="alex" position={wc.position} rotationY={wc.rotationY} animation="run" animDistance={wc.animDistance * 1.25} face="laugh" time={fastClock(t, 2.3, 0.6)}>
              <HeldGoldIngot />
            </CitizenLead>
            <Puffs position={on(PLACE.town, 0, 1.3, 0.5)} color="#ffd84d" count={14} size={0.2} />
          </>
        );
      },
    },
    {
      cue: "5.rally",
      cut: 1.34,
      ...cam.front({ actor: on(PLACE.town, 0, 0, 0.6), facing: 0.1, dist: 7.4, to: 6.2, side: -16, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-sunset",
      subjects: [subActor("rally-rex")],
      note: "Cut 2: Even guilt-struck Rex steps forward holding out a gleaming gold bar to help build!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.town, 0, 0, -0.4), on(PLACE.town, 0, 0, 0.9), t, 0, 0.9);
        return (
          <>
            <group key="rally-rex" position={wr.position}>
              <RexPlayer rotationY={0.1} animation={wr.moving ? "walk" : "cheer"} animDistance={wr.animDistance * 1.15} face="brave" time={fastClock(t, 2.1)}>
                <HeldGoldIngot scale={1.25} />
              </RexPlayer>
            </group>
            <Bubble text="COUNT ME IN!" dark position={on(PLACE.town, 0, 2.55, 0.9)} scale={0.44 * pop(t, 0.12)} />
          </>
        );
      },
    },

    // ---- 6.build (2.23s) -> Energetic overnight rail-laying teamwork montage! ----
    {
      cue: "6.build",
      ...cam.push({ on: on(PLACE.rails, 0.1, 1.15, -0.8), dist: 14.6, to: 13.0, yaw: -8, pitch: 12, fov: 50 }),
      zone: "rails",
      look: "overworld-sunset",
      hud: { banner: { text: "BUILT TOGETHER ALL NIGHT LONG!", color: "#ffbe3b" } },
      subjects: [subActor("bld-a"), subActor("bld-b")],
      note: "Teammates sprint along the stone bridge laying sparkling golden powered rails block by block!",
      stage: (t) => {
        const wa = moveBetween(on(PLACE.rails, -1.4, 0, -3.2), on(PLACE.rails, -1.2, 0, 0.6), t, 0, 1.9);
        const wb = moveBetween(on(PLACE.rails, 1.4, 0, -2.0), on(PLACE.rails, 1.5, 0, 1.8), t, 0, 1.9);
        return (
          <>
            <group key="bld-a" position={wa.position}>
              <CitizenLead variant="builder" rotationY={wa.rotationY} animation={wa.moving ? "run" : "idle"} animDistance={wa.animDistance * 1.25} face="grin" time={fastClock(t, 2.3)}>
                <HeldGoldIngot />
              </CitizenLead>
            </group>
            <group key="bld-b" position={wb.position}>
              <ServerOwner rotationY={wb.rotationY} animation={wb.moving ? "run" : "idle"} animDistance={wb.animDistance * 1.25} face="smile" time={fastClock(t, 2.3, 0.4)}>
                <HeldGoldIngot />
              </ServerOwner>
            </group>
            <Puffs position={on(PLACE.rails, 0, 0.6, -1.0)} color="#ffd84d" count={14} size={0.22} />
          </>
        );
      },
    },

    // ---- 6.rails (2.73s) -> 2 sweeping sunrise golden-rail showcase cuts! ----
    {
      cue: "6.rails",
      ...cam.crane({ on: on(PLACE.rails, 1.0, 1.0, 1.6), dist: 12.6, toDist: 10.6, yaw: 24, fromPitch: 24, toPitch: 12, fov: 52 }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "GOLDEN POWERED RAILS EVERYWHERE!", color: "#ffd84d" } },
      subjects: [subProp("rail-spark", [0, 0.6, 0], [1.6, 1.2, 1.6])],
      note: "Breathtaking morning crane gliding over the glowing curved Golden Powered Rails across the bridge!",
      stage: (t) => (
        <>
          <group key="rail-spark" position={on(PLACE.rails, 0.4 + ease(ramp(t, 0, 2.5)) * 1.6, 0.5, -1.2 + ease(ramp(t, 0, 2.5)) * 4.5)}>
            <Puffs position={[0, 0, 0]} color="#ffd84d" count={16} size={0.22} />
          </group>
          <CitizenLead variant="maya" position={on(PLACE.rails, -2.5, 0, 2.0)} rotationY={1.1} animation="cheer" face="laugh" time={fastClock(t, 2.2)} />
        </>
      ),
    },

    // ---- 6.lamps (2.30s) -> Grounded warm Lantern Posts lining the sunny rail curve (ZERO floating lanterns!) ----
    {
      cue: "6.lamps",
      ...cam.push({ on: on(PLACE.rails, 1.2, 1.4, 2.6), dist: 10.8, to: 9.0, yaw: -26, pitch: 10, fov: 50 }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "WARM LANTERNS AT EVERY TURN!", color: "#ffe45e" } },
      subjects: [subActor("lamp-cheer")],
      note: "Friends cheer beside grounded wooden LampPosts illuminating every smooth curve from spawn to mines!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.rails, -0.4, 0, 1.2), on(PLACE.rails, 0.6, 0, 3.2), t, 0, 1.6);
        return (
          <>
            <group key="lamp-cheer" position={w.position}>
              <CitizenLead variant="sam" rotationY={w.moving ? w.rotationY : 0.4} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance * 1.15} face="laugh" time={fastClock(t, 2.2)} />
            </group>
            <Puffs position={on(PLACE.rails, 2.4, 2.4, 0.6)} color="#ffe45e" count={10} size={0.18} />
          </>
        );
      },
    },

    // ---- 6.cart (2.17s) -> Shiny Iron Minecart gleaming right outside Leo's front door! ----
    {
      cue: "6.cart",
      ...cam.push({ on: on(PLACE.rails, 0, 0.85, -4.8), dist: 6.8, to: 5.4, yaw: 20, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "A SHINY IRON MINECART WAITING!", color: "#9fd6ff" } },
      subjects: [subProp("hero-cart", [0, 0.5, 0], [1.4, 1.0, 1.1])],
      note: "Hero push onto the gleaming Iron Minecart resting squarely on the golden powered rails outside Leo's cabin door!",
      stage: (t) => (
        <>
          <group key="hero-cart" position={on(PLACE.rails, 0, Math.abs(Math.sin(t * 5)) * 0.03, -4.8)}>
            <IronMinecart scale={1.1} />
          </group>
          <Puffs position={on(PLACE.rails, 0, 0.9, -4.8)} color="#ffd84d" count={12} size={0.16} />
        </>
      ),
    },

    // ---- 6.sign (2.13s) -> Huge bold StoneBillboard reading "NO MOUSE NEEDED!" ----
    {
      cue: "6.sign",
      ...cam.push({ on: on(PLACE.rails, 0, 1.9, -4.6), dist: 9.2, to: 8.0, yaw: -8, pitch: 6, fov: 46, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "SIGN: 'NO MOUSE NEEDED!'", color: "#4ce87a" } },
      subjects: [subProp("no-mouse-sign", [0, 0, 0], [2.6, 1.2, 0.4])],
      note: "Huge unmistakable StoneBillboard gleaming above the minecart: NO MOUSE NEEDED!",
      stage: (t) => (
        <>
          <IronMinecart position={on(PLACE.rails, 0, 0, -4.8)} />
          <group key="no-mouse-sign" position={on(PLACE.rails, 0, 2.0 + Math.sin(t * 5) * 0.05, -5.0)} scale={0.9 + ease(ramp(t, 0, 0.35)) * 0.12}>
            <StoneBillboard text={"NO MOUSE\nNEEDED!"} width={2.6} height={1.15} bgColor="#163822" textColor="#7dff9c" />
          </group>
        </>
      ),
    },

    // ---- 6.join (2.53s) -> Leo steps outside his cabin gasping in pure wonder! ----
    {
      cue: "6.join",
      ...cam.front({ actor: on(PLACE.rails, -1.0, 0, -5.6), facing: 0.25, dist: 6.8, to: 5.6, side: 14, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "NEXT DAY: LEO LOGGED BACK ON!", color: "#ffd84d" } },
      subjects: [subActor("leo-join")],
      note: "Emotional reunion: Leo walks out of his cabin beside the golden rails empty-handed gasping wide-eyed!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.rails, -1.1, 0, -6.5), on(PLACE.rails, -1.05, 0, -5.4), t, 0, 1.15);
        return (
          <>
            <group key="leo-join" position={w.position}>
              <LeoPlayer rotationY={0.25} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance * 1.1} face="wow" time={fastClock(t, 2.0)} />
            </group>
            <IronMinecart position={on(PLACE.rails, 0, 0.08, -4.4)} />
            <Bubble text="FOR ME?!" dark position={on(PLACE.rails, -1.05, 2.55, -5.4)} scale={0.46 * pop(t, 0.45)} />
          </>
        );
      },
    },

    // ---- 6.ride (2.33s) -> JOYFUL MINECART GLIDE smoothly curving across the golden bridge! ----
    {
      cue: "6.ride",
      ...cam.track({ from: on(PLACE.rails, 0, 0.3, -3.5), to: on(PLACE.rails, 2.2, 0.3, 4.2), sideDist: 6.8, side: -1, height: 1.65, lead: 1.2, fov: 50 }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "ONE BUTTON = GLIDING SMOOTHLY!", color: "#4ce87a" } },
      subjects: [subActor("leo-ride")],
      note: "Pure goosebumps! Leo glides joyfully in his iron minecart along the golden curves waving with a giant grin!",
      stage: (t) => {
        const p = ease(ramp(t, 0, 2.25));
        const x = p * p * 2.5;
        const z = -3.8 + p * 8.4;
        const yaw = p * 0.52;
        return (
          <>
            <group key="leo-ride" position={on(PLACE.rails, x, 0.14, z)}>
              <IronMinecart rotationY={yaw} scale={1.08}>
                <LeoPlayer showTag rotationY={0} pose={minecartRidePose(t)} face="laugh" />
              </IronMinecart>
            </group>
            <Puffs position={on(PLACE.rails, x, 0.4, z)} color="#ffd84d" count={12} size={0.18} />
          </>
        );
      },
    },

    // ---- 6.gear (2.30s) -> Friends cheering at Spawn Square tossing fresh enchanted Diamond Armor! ----
    {
      cue: "6.gear",
      ...cam.push({ on: on(PLACE.town, 0, 1.3, 0.4), dist: 10.4, to: 8.8, yaw: -16, pitch: 10, fov: 50 }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "FRESH DIAMOND ARMOR FOR LEO!", color: "#42e3f5" } },
      subjects: [subActor("leo-gear"), subProp("dia-gift", [0, 0.6, 0], [0.9, 1.1, 0.9])],
      note: "Celebration at Spawn Square! Friends jump cheering while glowing cyan Diamond Armor spins right in front of Leo!",
      stage: (t) => (
        <>
          <group key="leo-gear" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 7)) * 0.16, 0.4)}>
            <LeoPlayer rotationY={0.1} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <group key="dia-gift" position={on(PLACE.town, 0, 1.2 + Math.sin(t * 6) * 0.14, 1.35)}>
            <DiamondArmorGift spin={t * 2.4} scale={1.0} />
          </group>
          <CitizenLead variant="sam" position={on(PLACE.town, -1.8, 0, 0.2)} rotationY={0.6} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
          <CitizenLead variant="maya" position={on(PLACE.town, 1.8, 0, 0.2)} rotationY={-0.6} animation="cheer" face="laugh" time={fastClock(t, 2.3, 0.35)} />
          <Puffs position={on(PLACE.town, 0, 1.5, 1.2)} color="#42e3f5" count={14} size={0.2} />
        </>
      ),
    },

    // ---- 6.heart (2.00s) -> Glowing 3D Minecraft Heart Bar & smiling Leo! ----
    {
      cue: "6.heart",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 0.6), facing: 0.1, dist: 6.2, to: 5.0, side: 16, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "10 / 10 HEARTS FULL!", color: "#ff5c77" } },
      subjects: [subActor("leo-hearts")],
      note: "Heart-melting close-up: Leo grins widely beneath a glowing 10/10 red MinecraftHeartBar & pink celebration puffs!",
      stage: (t) => (
        <>
          <group key="leo-hearts" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 6.5)) * 0.14, 0.6)}>
            <LeoPlayer rotationY={0.12} animation="wave" face="grin" time={fastClock(t, 2.2)} />
          </group>
          <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.town, 0, 2.42, 0.65)} rotationY={0.22} scale={0.95} pulse={t} />
          <Puffs position={on(PLACE.town, 0, 2.1, 0.6)} color="#ff5c77" count={12} size={0.18} />
        </>
      ),
    },

    // ---- 6.rex (1.90s) -> Full redemption arc: Rex walks over smiling ("ride with us bro")! ----
    {
      cue: "6.rex",
      ...cam.push({ on: on(PLACE.town, -0.1, 1.2, 0.8), dist: 9.8, to: 8.2, yaw: -10, pitch: 8, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-day",
      hud: { banner: { text: "REX: 'RIDE WITH US BRO!'", color: "#4ce87a" } },
      subjects: [subActor("rex-red"), subActor("leo-red")],
      note: "Redemption! Rex jogs warmly over beside Leo waving with a heartfelt 'ride with us bro' bubble!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.town, -1.8, 0, 0.4), on(PLACE.town, -0.85, 0, 0.8), t, 0, 0.95);
        return (
          <>
            <group key="rex-red" position={wr.position}>
              <RexPlayer rotationY={wr.moving ? wr.rotationY : 0.4} animation={wr.moving ? "walk" : "wave"} animDistance={wr.animDistance * 1.15} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="leo-red" position={on(PLACE.town, 0.85, Math.abs(Math.sin(t * 6)) * 0.12, 0.8)}>
              <LeoPlayer rotationY={-0.4} animation="cheer" face="laugh" time={fastClock(t, 2.2, 0.3)} />
            </group>
            <Bubble text="ride with us bro!" dark position={on(PLACE.town, -0.85, 2.55, 0.8)} scale={0.44 * pop(t, 0.25)} />
          </>
        );
      },
    },

    // ---- 6.cta (2.07s) -> Joyful group wave & Subscribe CTA! ----
    {
      cue: "6.cta",
      ...cam.push({ on: on(PLACE.town, 0, 1.35, 0.6), dist: 9.8, to: 8.4, yaw: 14, pitch: 9, fov: 50 }),
      zone: "town",
      look: "overworld-day",
      hud: { subscribe: true },
      subjects: [subActor("cta-leo"), subActor("cta-owner")],
      note: "Joyful SMP finale: Leo, Server Owner, Rex, and friends all wave cheering under a glowing heart bar!",
      stage: (t) => (
        <>
          <group key="cta-leo" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 7)) * 0.16, 0.8)}>
            <LeoPlayer rotationY={0.1} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
          </group>
          <group key="cta-owner" position={on(PLACE.town, -1.35, Math.abs(Math.sin(t * 7 + 1)) * 0.14, 0.4)}>
            <ServerOwner rotationY={0.28} animation="wave" face="grin" time={fastClock(t, 2.2, 0.3)} />
          </group>
          <RexPlayer position={on(PLACE.town, 1.35, Math.abs(Math.sin(t * 7 + 2)) * 0.14, 0.4)} rotationY={-0.28} animation="wave" face="grin" time={fastClock(t, 2.2, 0.6)} />
          <MinecraftHeartBar hearts={10} maxHearts={10} position={on(PLACE.town, 0, 2.55, 0.8)} rotationY={0.2} scale={0.95} pulse={t} />
        </>
      ),
    },
  ],
});
