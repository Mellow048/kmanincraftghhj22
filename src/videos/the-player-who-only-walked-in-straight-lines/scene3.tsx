import {
  ChatToast,
  DiamondGiftPile,
  FloatingHearts,
  IronMinecart,
  PLACE,
  Puffs,
  ServerPlayer,
  Sign,
  cam,
  ease,
  fastClock,
  moveBetween,
  on,
  ramp,
  rideCartPose,
  storyScene,
  subActor,
  subProp,
  timing,
} from "./kit";

/**
 * Remaster 2 Scene 3 (11 cues -> 18 JOYFUL, HIGH-RETENTION GOLDEN COASTER FINALE CUTS!):
 * Zero rail/lantern occlusions, clean 9:16 portrait margins, pure ServerLore cast!
 * Cues: 6.build .. 6.cta
 */
export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "No Mouse Needed",
  shots: [
    // ---- 6.build (2.23s) -> 2 cuts: Whole server building golden powered rails together through the night! ----
    {
      cue: "6.build",
      ...cam.push({ on: on(PLACE.rails, 0, 1.2, 0.5), dist: 12.2, to: 10.6, yaw: 18, pitch: 14, fov: 48 }),
      zone: "rails",
      look: "overworld-night",
      hud: { banner: { text: "ALL NIGHT LONG, EVERYONE BUILT!", color: "#ffd84d" } },
      subjects: [subActor("bld-own"), subActor("bld-fA")],
      note: "Cut 1: Under moonlight, Owner & SMP friends lay glowing golden rails down the elevated trestle!",
      stage: (t) => {
        const wo = moveBetween(on(PLACE.rails, -1.75, 0, -0.8), on(PLACE.rails, -1.75, 0, 1.2), t, 0, 1.05);
        const wa = moveBetween(on(PLACE.rails, 1.75, 0, 1.2), on(PLACE.rails, 1.75, 0, -0.8), t, 0, 1.05);
        return (
          <>
            <group key="bld-own" position={wo.position}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={wo.rotationY} animation={wo.moving ? "walk" : "push"} animDistance={wo.animDistance} face="grin" time={fastClock(t, 2.3)} />
            </group>
            <group key="bld-fA" position={wa.position}>
              <ServerPlayer role="friendA" rotationY={wa.rotationY} animation={wa.moving ? "walk" : "push"} animDistance={wa.animDistance} face="grin" time={fastClock(t, 2.3, 0.3)} />
            </group>
            <Puffs position={on(PLACE.rails, 0, 0.65, 0.5)} color="#ffd84d" count={14} size={0.18} />
          </>
        );
      },
    },
    {
      cue: "6.build",
      cut: 1.1,
      ...cam.push({ on: on(PLACE.rails, 0, 1.2, 3.2), dist: 11.8, to: 10.2, yaw: -18, pitch: 13, fov: 48, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-night",
      subjects: [subActor("bld-fB"), subActor("bld-rex")],
      note: "Cut 2: Even Rex steps in hammering glowing gold rails right alongside friendB!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.rails, -1.75, 0, 2.6), on(PLACE.rails, -1.75, 0, 3.6), t, 0, 0.95);
        const w2 = moveBetween(on(PLACE.rails, 1.75, 0, 2.6), on(PLACE.rails, 1.75, 0, 3.6), t, 0, 0.95);
        return (
          <>
            <group key="bld-fB" position={w1.position}>
              <ServerPlayer role="friendB" rotationY={w1.moving ? w1.rotationY : 1.3} animation={w1.moving ? "walk" : "push"} animDistance={w1.animDistance} face="grin" time={fastClock(t, 2.6)} />
            </group>
            <group key="bld-rex" position={w2.position}>
              <ServerPlayer role="bully" nameTag="Rex" rotationY={w2.moving ? w2.rotationY : -1.3} animation={w2.moving ? "walk" : "push"} animDistance={w2.animDistance} face="brave" time={fastClock(t, 2.6, 0.4)} />
            </group>
            <Puffs position={on(PLACE.rails, 0, 0.65, 3.2)} color="#ffea75" count={12} size={0.18} />
          </>
        );
      },
    },

    // ---- 6.rails (2.73s) -> 2 sweeping golden sunrise cuts: Scenic river trestle -> glowing golden track! ----
    {
      cue: "6.rails",
      ...cam.crane({ on: on(PLACE.rails, 0, 0.9, -1.0), dist: 13.8, toDist: 11.6, yaw: 16, fromPitch: 24, toPitch: 13, fov: 50 }),
      zone: "rails",
      look: "overworld-golden",
      hud: { banner: { text: "GOLDEN POWERED RAILS EVERYWHERE!", color: "#ffd84d" } },
      subjects: [subProp("rail-spark", [0, 0.45, 0], [1.4, 0.8, 2.0])],
      note: "Cut 1: Golden sunrise crane sweeping down the gleaming redstone-powered rail bridge over the river!",
      stage: (t) => (
        <group key="rail-spark" position={on(PLACE.rails, 0, 0.4, -2.5 + ease(ramp(t, 0, 1.3)) * 3.0)}>
          <Puffs position={[0, 0.2, 0]} color="#ffd84d" count={14} size={0.22} />
        </group>
      ),
    },
    {
      cue: "6.rails",
      cut: 1.35,
      ...cam.push({ on: on(PLACE.rails, 0, 0.9, 3.5), dist: 10.6, to: 8.6, yaw: -16, pitch: 15, fov: 48, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-golden",
      subjects: [subProp("rail-glint", [0, 0.45, 0], [1.4, 0.8, 2.0])],
      note: "Cut 2: Low track-level glide skimming straight over the zero-Z-fighting golden rails!",
      stage: (t) => (
        <group key="rail-glint" position={on(PLACE.rails, 0, 0.4, 2.4 + ease(ramp(t, 0, 1.3)) * 2.2)}>
          <Puffs position={[0, 0.2, 0]} color="#ff9933" count={12} size={0.2} />
        </group>
      ),
    },

    // ---- 6.lamps (2.30s) -> 2 warm sunrise cuts: Lantern posts glowing -> Owner & friend checking turns! ----
    {
      cue: "6.lamps",
      ...cam.push({ on: on(PLACE.rails, -1.75, 1.25, 3.8), dist: 8.4, to: 7.0, yaw: 20, pitch: 10, fov: 48 }),
      zone: "rails",
      look: "overworld-golden",
      hud: { banner: { text: "WARM LANTERNS AT EVERY TURN!", color: "#ffe07a" } },
      subjects: [subActor("own-lamp")],
      note: "Cut 1: Owner walks along the lantern-lined golden rail checking every glowing curve!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.rails, -1.75, 0, 2.6), on(PLACE.rails, -1.75, 0, 4.8), t, 0, 1.1);
        return (
          <group key="own-lamp" position={w.position}>
            <ServerPlayer role="owner" nameTag="Owner" rotationY={w.rotationY} animation={w.moving ? "walk" : "idle"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.0)} />
          </group>
        );
      },
    },
    {
      cue: "6.lamps",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.rails, 1.75, 1.25, 5.8), dist: 8.4, to: 7.0, yaw: -20, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-golden",
      subjects: [subActor("fA-lamp")],
      note: "Cut 2: Cheerful server friend waves proudly beside the glowing golden lantern posts!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.rails, 1.75, 0, 4.8), on(PLACE.rails, 1.75, 0, 6.4), t, 0, 0.95);
        return (
          <group key="fA-lamp" position={w.position}>
            <ServerPlayer role="friendA" rotationY={w.moving ? w.rotationY : -0.4} animation={w.moving ? "walk" : "wave"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.2)} />
          </group>
        );
      },
    },

    // ---- 6.cart (2.17s) -> 2 cuts: Gleaming Iron Minecart waiting -> sparkling orbital showcase! ----
    {
      cue: "6.cart",
      ...cam.push({ on: on(PLACE.rails, 0, 0.75, 8.2), dist: 6.4, to: 5.2, yaw: 20, pitch: 18, fov: 46, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "SHINY MINECART WAITING OUTSIDE!", color: "#52d1ff" } },
      subjects: [subProp("wait-cart", [0, 0.45, 0], [1.3, 0.9, 1.5])],
      note: "Cut 1: Brand-new shiny Iron Minecart sitting ready on the golden tracks!",
      stage: (t) => (
        <group key="wait-cart" position={on(PLACE.rails, 0, 0.36 + Math.abs(Math.sin(t * 5)) * 0.02, 8.2)}>
          <IronMinecart position={[0, 0, 0]} />
          <Puffs position={[0, 0.65, 0]} color="#9beeff" count={10} size={0.16} />
        </group>
      ),
    },
    {
      cue: "6.cart",
      cut: 1.1,
      ...cam.orbit({ on: on(PLACE.rails, 0, 0.75, 8.2), dist: 6.0, yaw: -22, yawTo: 22, pitch: 18, fov: 46 }),
      zone: "rails",
      look: "overworld-day",
      subjects: [subProp("wait-cart2", [0, 0.45, 0], [1.3, 0.9, 1.5])],
      note: "Cut 2: Smooth orbital reveal around Leo's custom coaster cart!",
      stage: (t) => (
        <group key="wait-cart2" position={on(PLACE.rails, 0, 0.36 + Math.abs(Math.sin(t * 5)) * 0.02, 8.2)}>
          <IronMinecart position={[0, 0, 0]} />
        </group>
      ),
    },

    // ---- 6.sign (2.13s) -> ICONIC SIGN MACRO: "NO MOUSE NEEDED"! ----
    {
      cue: "6.sign",
      ...cam.push({ on: on(PLACE.rails, 0, 1.45, 7.2), dist: 5.8, to: 4.8, yaw: -10, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-golden",
      hud: { banner: { text: "SIGN: NO MOUSE NEEDED!!", color: "#4ce87a" } },
      subjects: [subProp("sign-nmn", [0, 1.35, 0], [1.4, 0.9, 0.3])],
      note: "Iconic tear-jerker reveal: crisp wooden oak sign pops up reading 'NO MOUSE NEEDED'!",
      stage: (t) => (
        <group key="sign-nmn" position={on(PLACE.rails, 0, -0.25 + ease(ramp(t, 0, 0.55)) * 0.25, 7.2)}>
          <Sign position={[0, 1.4, 0]} title={"NO MOUSE\nNEEDED"} />
          <Puffs position={[0, 1.55, 0.2]} color="#ffd84d" count={10} size={0.16} />
        </group>
      ),
    },

    // ---- 6.join (2.53s) -> 2 cuts: Leo logs back on smiling in amazement -> walks cleanly beside trestle to cart! ----
    {
      cue: "6.join",
      ...cam.front({ actor: on(PLACE.rails, -1.85, 0, 8.2), facing: 0.35, dist: 5.4, to: 4.3, side: -24, pitch: 8, fov: 46, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-day",
      hud: { banner: { text: "NEXT DAY: LEO LOGGED BACK ON!", color: "#52d1ff" } },
      subjects: [subActor("leo-join")],
      note: "Cut 1: Morning sunlight — cobalt-blue Leo logs back in and gasps seeing the golden rails!",
      stage: (t) => (
        <>
          <group key="leo-join" position={on(PLACE.rails, -1.85, Math.abs(Math.sin(t * 5)) * 0.06, 8.2)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0.35} animation="lookAround" face="wow" time={fastClock(t, 2.0)} />
          </group>
          <ChatToast position={on(PLACE.rails, -1.85, 2.45, 8.2)} sender="Server" text="Leo joined the game." />
        </>
      ),
    },
    {
      cue: "6.join",
      cut: 1.25,
      ...cam.push({ on: on(PLACE.rails, -0.8, 1.0, 8.2), dist: 9.6, to: 8.2, yaw: 16, pitch: 12, fov: 48 }),
      zone: "rails",
      look: "overworld-day",
      subjects: [subActor("leo-to-cart"), subProp("cart-join", [0, 0.45, 0], [1.3, 0.9, 1.5])],
      note: "Cut 2: Leo steps up right alongside the timber trestle cheering beside his gleaming Iron Minecart!",
      stage: (t) => {
        const w = moveBetween(on(PLACE.rails, -1.85, 0, 7.2), on(PLACE.rails, -1.75, 0, 8.2), t, 0, 1.0);
        return (
          <>
            <group key="leo-to-cart" position={w.position}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={w.moving ? w.rotationY : 1.1} animation={w.moving ? "walk" : "cheer"} animDistance={w.animDistance} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="cart-join" position={on(PLACE.rails, 0, 0.36, 8.2)}>
              <IronMinecart position={[0, 0, 0]} />
            </group>
          </>
        );
      },
    },

    // ---- 6.ride (2.33s) -> 2 THRILLING COASTER CUTS: Leo rockets smoothly down the golden powered track! ----
    {
      cue: "6.ride",
      ...cam.push({ on: on(PLACE.rails, 0, 1.2, 1.5), dist: 11.4, to: 9.4, yaw: -18, pitch: 12, fov: 48, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-golden",
      hud: { banner: { text: "ONE BUTTON -> PURE FREEDOM!!", color: "#ffd84d" } },
      subjects: [subActor("leo-ride1")],
      note: "Cut 1: Joyful coaster rush — Leo glides fast down the golden powered rails with both hands raised!",
      stage: (t) => {
        const z = -1.5 + ease(ramp(t, 0, 1.15)) * 5.2;
        return (
          <group key="leo-ride1" position={on(PLACE.rails, 0, 0.36, z)}>
            <IronMinecart position={[0, 0, 0]} />
            <group position={[0, 0.35, 0]}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={0} pose={rideCartPose(t)} face="laugh" />
            </group>
            <Puffs position={[0, 0.25, -0.7]} color="#ffd84d" count={10} size={0.16} />
          </group>
        );
      },
    },
    {
      cue: "6.ride",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.rails, 0, 1.2, 5.8), dist: 10.6, to: 8.8, yaw: 18, pitch: 11, fov: 48, ease: "outExpo" }),
      zone: "rails",
      look: "overworld-golden",
      subjects: [subActor("leo-ride2")],
      note: "Cut 2: Reverse tracking thrill shot — Leo zooms right past glowing lanterns laughing out loud!",
      stage: (t) => {
        const z = 3.5 + ease(ramp(t, 0, 1.15)) * 4.5;
        return (
          <group key="leo-ride2" position={on(PLACE.rails, 0, 0.36, z)}>
            <IronMinecart position={[0, 0, 0]} />
            <group position={[0, 0.35, 0]}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={0} pose={rideCartPose(t + 0.5)} face="laugh" />
            </group>
            <FloatingHearts position={[0, 2.2, 0]} time={t} />
          </group>
        );
      },
    },

    // ---- 6.gear (2.30s) -> 2 celebration cuts: Town Square cheering crowd -> tossing fresh Diamond Armor! ----
    {
      cue: "6.gear",
      ...cam.push({ on: on(PLACE.town, 0, 1.25, 2.2), dist: 11.4, to: 9.8, yaw: -16, pitch: 10, fov: 48 }),
      zone: "town",
      look: "overworld-golden",
      hud: { banner: { text: "FRESH DIAMOND ARMOR FOR LEO!", color: "#3de6ff" } },
      subjects: [subActor("leo-gear"), subActor("own-gear"), subActor("fA-gear")],
      note: "Cut 1: Town Square erupts in cheers as friends rush up tossing shiny cyan diamond armor!",
      stage: (t) => {
        const w1 = moveBetween(on(PLACE.town, -1.75, 0, 1.4), on(PLACE.town, -1.25, 0, 2.4), t, 0, 0.95);
        const w2 = moveBetween(on(PLACE.town, 1.75, 0, 1.4), on(PLACE.town, 1.25, 0, 2.4), t, 0, 0.95);
        return (
          <>
            <group key="leo-gear" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 7)) * 0.14, 2.2)}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={0.05} animation="cheer" face="laugh" time={fastClock(t, 2.3)} />
            </group>
            <group key="own-gear" position={w1.position}>
              <ServerPlayer role="owner" nameTag="Owner" rotationY={w1.moving ? w1.rotationY : 0.4} animation={w1.moving ? "walk" : "cheer"} animDistance={w1.animDistance} face="grin" time={fastClock(t, 2.2)} />
            </group>
            <group key="fA-gear" position={w2.position}>
              <ServerPlayer role="friendA" rotationY={w2.moving ? w2.rotationY : -0.4} animation={w2.moving ? "walk" : "cheer"} animDistance={w2.animDistance} face="grin" time={fastClock(t, 2.2, 0.35)} />
            </group>
            <DiamondGiftPile position={on(PLACE.town, 0, 0.12, 3.1)} spin={t * 2.8} />
          </>
        );
      },
    },
    {
      cue: "6.gear",
      cut: 1.15,
      ...cam.push({ on: on(PLACE.town, 0, 0.55, 3.1), dist: 4.8, to: 3.8, yaw: 22, pitch: 22, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-golden",
      subjects: [subProp("dia-cu", [0, 0.3, 0], [0.9, 0.6, 0.7])],
      note: "Cut 2: Sparkling macro on the gleaming cyan Diamond Armor pile gifted to Leo!",
      stage: (t) => (
        <group key="dia-cu" position={on(PLACE.town, 0, 0.1 + Math.abs(Math.sin(t * 6)) * 0.04, 3.1)}>
          <DiamondGiftPile position={[0, 0, 0]} spin={t * 3.2} />
          <Puffs position={[0, 0.45, 0]} color="#42e3f5" count={12} size={0.18} />
        </group>
      ),
    },

    // ---- 6.heart (2.00s) -> Radiant front close-up on smiling Leo under floating red Minecraft hearts! ----
    {
      cue: "6.heart",
      ...cam.front({ actor: on(PLACE.town, 0, 0, 2.2), facing: 0.08, dist: 5.2, to: 4.0, side: -18, pitch: 7, fov: 46, ease: "outExpo" }),
      zone: "town",
      look: "overworld-golden",
      subjects: [subActor("leo-hearts")],
      note: "Pure wholesome warmth: Leo smiles wide as bright red Minecraft hearts float overhead!",
      stage: (t) => (
        <>
          <group key="leo-hearts" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 5)) * 0.1, 2.2)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0.08} animation="wave" face="laugh" time={fastClock(t, 2.1)} />
          </group>
          <FloatingHearts position={on(PLACE.town, 0, 2.25, 2.2)} time={t} />
        </>
      ),
    },

    // ---- 6.rex (1.90s) -> Redemption beat: Rex walks up waving warmly — "ride with us bro"! ----
    {
      cue: "6.rex",
      ...cam.push({ on: on(PLACE.town, 0, 1.25, 2.2), dist: 8.6, to: 7.2, yaw: 20, pitch: 9, fov: 48, ease: "outExpo" }),
      zone: "town",
      look: "overworld-golden",
      subjects: [subActor("rex-redemp"), subActor("leo-redemp")],
      note: "Redemption arc! Rex walks up waving beside Leo — chat pops: 'ride with us bro'!",
      stage: (t) => {
        const wr = moveBetween(on(PLACE.town, -1.7, 0, 1.2), on(PLACE.town, -0.95, 0, 2.2), t, 0, 1.0);
        return (
          <>
            <group key="rex-redemp" position={wr.position}>
              <ServerPlayer role="bully" nameTag="Rex" rotationY={wr.moving ? wr.rotationY : 0.35} animation={wr.moving ? "walk" : "wave"} animDistance={wr.animDistance} face="grin" time={fastClock(t, 2.1)} />
            </group>
            <group key="leo-redemp" position={on(PLACE.town, 0.95, Math.abs(Math.sin(t * 6)) * 0.08, 2.2)}>
              <ServerPlayer role="hero" nameTag="Leo" rotationY={-0.35} animation="wave" face="laugh" time={fastClock(t, 2.2, 0.3)} />
            </group>
            <ChatToast position={on(PLACE.town, 0, 2.55, 2.2)} sender="Rex" text="ride with us bro!" />
          </>
        );
      },
    },

    // ---- 6.cta (2.07s) -> Grand joyful golden sunset crane over Leo, Owner, Rex & Friends + Subscribe! ----
    {
      cue: "6.cta",
      ...cam.crane({ on: on(PLACE.town, 0, 1.25, 2.4), dist: 10.6, toDist: 8.8, yaw: -14, fromPitch: 16, toPitch: 9, fov: 48 }),
      zone: "town",
      look: "overworld-golden",
      hud: { subscribe: true },
      subjects: [subActor("cta-leo"), subActor("cta-own"), subActor("cta-rex")],
      note: "Finale: Leo, crowned Owner, redeemed Rex & friends cheer together under floating hearts + Subscribe!",
      stage: (t) => (
        <>
          <group key="cta-leo" position={on(PLACE.town, 0, Math.abs(Math.sin(t * 7)) * 0.15, 2.4)}>
            <ServerPlayer role="hero" nameTag="Leo" rotationY={0} animation="cheer" face="laugh" time={fastClock(t, 2.4)} />
          </group>
          <group key="cta-own" position={on(PLACE.town, -1.35, Math.abs(Math.sin(t * 7 + 1)) * 0.14, 2.1)}>
            <ServerPlayer role="owner" nameTag="Owner" rotationY={0.22} animation="cheer" face="grin" time={fastClock(t, 2.3, 0.3)} />
          </group>
          <group key="cta-rex" position={on(PLACE.town, 1.35, Math.abs(Math.sin(t * 7 + 2)) * 0.14, 2.1)}>
            <ServerPlayer role="bully" nameTag="Rex" rotationY={-0.22} animation="wave" face="grin" time={fastClock(t, 2.3, 0.6)} />
          </group>
          <FloatingHearts position={on(PLACE.town, 0, 2.4, 2.4)} time={t} />
        </>
      ),
    },
  ],
});
