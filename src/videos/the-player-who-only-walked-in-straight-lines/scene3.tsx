import {
  Block,
  DiamondArmorStand,
  FloatingHeart,
  GoldenRailSegment,
  LeoPlayer,
  MinecartProp,
  OpenBookPage,
  PLACE,
  RedstoneLamp,
  ServerChatBox,
  ServerPlayer,
  SubscribeSign,
  cam,
  clamp01,
  ease,
  on,
  playerSub,
  pop,
  ramp,
  storyScene,
  timing,
  wordAt,
} from "./kit";

const wPing = wordAt("5.ping", "pinged");
const wGold = wordAt("5.rally", "gold");
const wSub = wordAt("6.cta", "subscribe");

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "No Mouse Needed — The Golden Rail Rally",
  shots: [
    {
      cue: "5.note",
      subjects: [{ key: "book", center: [0, 0, 0], size: [1.65, 1.95, 0.12] }],
      ...cam.push({
        on: on(PLACE.cabin, 0, 1.45, -4.2),
        dist: 4.8,
        to: 4.1,
        yaw: 8,
        pitch: 4,
        fov: 44,
      }),
      zone: "cabin",
      look: "lantern-night",
      note: "3D OpenBookPage fills the center frame revealing Leo's handwritten note: 'One arm in a cast. Must stop to turn.'",
      stage: (t) => (
        <OpenBookPage
          key="book"
          header="Signed by Leo"
          lines={["One arm in", "a cast.", "", "Must stop", "to turn."]}
          progress={0.45 + 0.55 * ease(ramp(t, 0, 1.1))}
          position={on(PLACE.cabin, 0, 1.45, -4.2)}
          scale={0.95}
        />
      ),
    },
    {
      cue: "5.ping",
      subjects: [playerSub("owner")],
      ...cam.front({
        actor: on(PLACE.rails, 0, 0, 1.2),
        facing: 0,
        height: 0.98,
        dist: 5.2,
        to: 4.4,
        side: 18,
        pitch: 8,
        fov: 45,
      }),
      zone: "rails",
      look: "lantern-night",
      note: "The Server Owner raises a torch in the plaza sending a bright golden server-wide alert to every player online.",
      stage: (t) => (
        <>
          <ServerPlayer
            key="owner"
            role="owner"
            nameTag="Owner"
            crown
            torch
            badge="!"
            badgePopStart={Math.max(0.08, wPing * 0.4)}
            position={on(PLACE.rails, 0, 0, 1.2)}
            rotationY={0}
            animation="reachUp"
            face="brave"
            time={t}
          />
          <ServerChatBox
            lines={[{ sender: "Owner", text: "EVERYONE TO SPAWN — BRING GOLD!", color: "#ffd84f" }]}
            position={on(PLACE.rails, 0, 2.75, 1.2)}
            scale={0.82}
          />
        </>
      ),
    },
    {
      cue: "5.rally",
      subjects: [playerSub("owner"), playerSub("f1"), playerSub("f2")],
      ...cam.orbit({
        on: on(PLACE.rails, 0, 0.96, 1.6),
        dist: 7.4,
        distTo: 6.6,
        yaw: -24,
        yawTo: -6,
        pitch: 11,
        fov: 46,
      }),
      zone: "rails",
      look: "lantern-night",
      note: "Players sprint in holding gleaming gold blocks around the Server Owner.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.1;
        return (
          <>
            <ServerPlayer
              key="owner"
              role="owner"
              nameTag="Owner"
              crown
              position={on(PLACE.rails, 0, 0, 1.4)}
              rotationY={0}
              animation="talk"
              face="grin"
              time={t}
            />
            <ServerPlayer
              key="f1"
              role="friendA"
              position={on(PLACE.rails, -0.78, 0, 0.7 + w)}
              rotationY={0.2}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            >
              <Block position={[0, 0.65, 0.42]} size={[0.34, 0.34, 0.34]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.4} />
            </ServerPlayer>
            <ServerPlayer
              key="f2"
              role="friendB"
              position={on(PLACE.rails, 0.78, 0, 0.75 + w)}
              rotationY={-0.2}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            >
              <Block position={[0, 0.65, 0.42]} size={[0.34, 0.34, 0.34]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.4 + 0.2 * ease(ramp(t, 0, wGold + 0.3))} />
            </ServerPlayer>
          </>
        );
      },
    },
    {
      cue: "6.build",
      subjects: [playerSub("f1"), playerSub("f2")],
      ...cam.truck({
        on: on(PLACE.rails, 0.1, 0.9, 0.8),
        by: [0, 0, 1.3],
        dist: 7.0,
        yaw: 20,
        pitch: 14,
        fov: 46,
      }),
      zone: "rails",
      look: "lantern-night",
      note: "Overnight build montage: teammates march forward laying glowing golden powered rails across the square.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.3;
        return (
          <>
            <ServerPlayer
              key="f1"
              role="friendA"
              position={on(PLACE.rails, -0.58, 0, 0.8 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="grin"
              time={t}
            />
            <ServerPlayer
              key="f2"
              role="friendC"
              position={on(PLACE.rails, 0.72, 0, 0.85 + w)}
              rotationY={0}
              animation="walk"
              animDistance={w}
              face="smile"
              time={t}
            />
          </>
        );
      },
    },
    {
      cue: "6.rails",
      subjects: [playerSub("owner")],
      ...cam.crane({
        on: on(PLACE.rails, 0, 0.95, -5.5),
        dist: 8.2,
        toDist: 7.2,
        yaw: -16,
        fromPitch: 24,
        toPitch: 13,
        fov: 47,
      }),
      zone: "rails",
      look: "overworld-golden",
      note: "Dawn crane reveal: glowing golden rails curve across green hills and straight across the wooden IslandBridge.",
      stage: (t, { p }) => {
        const w = ease(p) * 1.4;
        return (
          <ServerPlayer
            key="owner"
            role="owner"
            nameTag="Owner"
            crown
            position={on(PLACE.rails, -0.2, 0, -6.2 + w)}
            rotationY={0}
            animation="walk"
            animDistance={w}
            face="grin"
            time={t}
          />
        );
      },
    },
    {
      cue: "6.lamps",
      subjects: [playerSub("f1"), { key: "lamp", center: [0, 0, 0], size: [0.75, 0.75, 0.75] }],
      ...cam.push({
        on: on(PLACE.rails, 3.8, 0.92, -2.8),
        dist: 7.0,
        to: 6.2,
        yaw: -24,
        pitch: 12,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-golden",
      note: "Warm Redstone Lamps light up one by one along the curved golden track leading to the MineEntrance.",
      stage: (t) => (
        <>
          <ServerPlayer
            key="f1"
            role="friendB"
            position={on(PLACE.rails, 3.25, 0, -2.55)}
            rotationY={0.45}
            animation="reach"
            face="grin"
            time={t}
          />
          <group key="lamp" position={on(PLACE.rails, 4.35, 0.48, -3.05)}>
            <RedstoneLamp size={0.72} lit={0.4 + 0.6 * ease(ramp(t, 0.1, 0.7))} />
          </group>
        </>
      ),
    },
    {
      cue: "6.cart",
      subjects: [{ key: "cart", center: [0, 0.35, 0], size: [1.0, 0.68, 1.15] }],
      stillReason: "camera-reveal",
      ...cam.orbit({
        on: on(PLACE.rails, -2.8, 0.55, -3.2),
        dist: 5.4,
        distTo: 4.6,
        yaw: 32,
        yawTo: 14,
        pitch: 14,
        fov: 45,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Bright morning camera reveal: a gleaming iron Minecart waits right outside Leo's cabin door on the golden rail.",
      stage: () => (
        <MinecartProp
          key="cart"
          position={on(PLACE.rails, -2.8, 0.04, -3.2)}
          rotationY={0.62}
        />
      ),
    },
    {
      cue: "6.sign",
      subjects: [{ key: "cart", center: [0, 0.35, 0], size: [1.0, 0.68, 1.15] }, playerSub("owner")],
      ...cam.push({
        on: on(PLACE.rails, -2.65, 1.25, -3.6),
        dist: 6.8,
        to: 6.0,
        yaw: 48,
        pitch: 8,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Framing the wooden 'NO MOUSE NEEDED' sign hung right above the cabin door and waiting iron minecart.",
      stage: (t) => (
        <>
          <MinecartProp
            key="cart"
            position={on(PLACE.rails, -2.8, 0.04, -3.2)}
            rotationY={0.62}
          />
          <ServerPlayer
            key="owner"
            role="owner"
            nameTag="Owner"
            crown
            position={on(PLACE.rails, -2.2, 0, -4.3)}
            rotationY={1.15}
            animation="talk"
            face="grin"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "6.join",
      subjects: [playerSub("leo"), { key: "cart", center: [0, 0.35, 0], size: [1.0, 0.68, 1.15] }],
      ...cam.push({
        on: on(PLACE.rails, -2.85, 0.88, -3.55),
        dist: 6.4,
        to: 5.6,
        yaw: 42,
        pitch: 10,
        fov: 45,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Next morning, Leo logs back in outside his door with empty hands and gasps seeing the golden rail network.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            badge="!"
            badgePopStart={0.12}
            position={on(PLACE.rails, -3.15, 0, -4.05)}
            rotationY={0.95}
            animation="reach"
            face="wow"
            time={t}
          />
          <MinecartProp
            key="cart"
            position={on(PLACE.rails, -2.65, 0.04, -3.05)}
            rotationY={0.65}
          />
        </>
      ),
    },
    {
      cue: "6.ride",
      subjects: [{ key: "cart", center: [0, 0.85, 0], size: [0.95, 1.65, 1.1] }],
      ...cam.truck({
        on: on(PLACE.rails, -1.5, 0.95, -1.5),
        by: [3.2, 0, 1.8],
        dist: 6.4,
        yaw: -12,
        pitch: 13,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Payoff tracking shot: with one press, Leo glides effortlessly inside the iron minecart around the golden rail curve!",
      stage: (t, { p }) => {
        const k = ease(p);
        const cx = -1.6 + k * 3.4;
        const cz = -1.6 + Math.sin(k * Math.PI * 0.72) * 2.15;
        const yaw = 0.75 + k * 0.95;
        return (
          <MinecartProp key="cart" position={on(PLACE.rails, cx, 0.04, cz)} rotationY={yaw}>
            <LeoPlayer
              nameTag="Leo"
              position={[0, 0.2, 0]}
              rotationY={0}
              animation="sit"
              face="laugh"
              headYaw={Math.sin(t * 4) * 0.16}
              time={t}
            />
          </MinecartProp>
        );
      },
    },
    {
      cue: "6.gear",
      subjects: [playerSub("leo"), playerSub("f1"), { key: "armor", center: [0, 0.8, 0], size: [0.68, 1.6, 0.68] }],
      ...cam.orbit({
        on: on(PLACE.rails, 0.1, 0.95, 1.4),
        dist: 7.4,
        distTo: 6.6,
        yaw: 22,
        yawTo: 6,
        pitch: 10,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "At town square, cheering friends present Leo with a gleaming full stand of fresh cyan Diamond Armor.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={on(PLACE.rails, -0.72, 0, 1.45)}
            rotationY={0.4}
            animation="laugh"
            face="grin"
            time={t}
          />
          <DiamondArmorStand
            key="armor"
            position={on(PLACE.rails, 0.12, 0, 1.25)}
            rotationY={-0.15}
          />
          <ServerPlayer
            key="f1"
            role="friendA"
            position={on(PLACE.rails, 0.88, 0, 1.5)}
            rotationY={-0.45}
            animation="cheer"
            face="grin"
            time={t}
          />
        </>
      ),
    },
    {
      cue: "6.heart",
      subjects: [playerSub("leo"), playerSub("owner")],
      ...cam.front({
        actor: on(PLACE.rails, -0.1, 0, 1.6),
        facing: 0,
        height: 1.0,
        dist: 6.2,
        to: 5.4,
        side: -16,
        pitch: 8,
        fov: 45,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Warm front two-shot: Leo stands smiling beside the Server Owner as bright red 3D hearts float overhead.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            badge="heart"
            badgePopStart={0.1}
            position={on(PLACE.rails, -0.58, 0, 1.6)}
            rotationY={0.18}
            animation="hug"
            face="smile"
            time={t}
          />
          <ServerPlayer
            key="owner"
            role="owner"
            nameTag="Owner"
            crown
            position={on(PLACE.rails, 0.55, 0, 1.55)}
            rotationY={-0.2}
            animation="wave"
            face="grin"
            time={t}
          />
          <FloatingHeart position={on(PLACE.rails, -0.1, 2.2, 1.7)} count={5} t={t} />
        </>
      ),
    },
    {
      cue: "6.rex",
      subjects: [playerSub("rex"), playerSub("leo")],
      ...cam.push({
        on: on(PLACE.rails, 0, 0.98, 1.8),
        dist: 6.8,
        to: 6.0,
        yaw: 16,
        pitch: 9,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Character arc resolution: Rex steps up waving warmly as '<Rex> ride with us bro' appears in server chat.",
      stage: (t) => (
        <>
          <ServerPlayer
            key="rex"
            role="bully"
            nameTag="Rex"
            position={on(PLACE.rails, 0.62, 0, 1.8)}
            rotationY={-0.35}
            animation="wave"
            face="smile"
            time={t}
          />
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={on(PLACE.rails, -0.62, 0, 1.8)}
            rotationY={0.35}
            animation="talk"
            face="grin"
            time={t}
          />
          <ServerChatBox
            lines={[{ sender: "Rex", text: "ride with us bro", color: "#88ff9e" }]}
            typing={clamp01(t / 1.0)}
            position={on(PLACE.rails, 0, 2.52, 1.8)}
            scale={0.88}
          />
        </>
      ),
    },
    {
      cue: "6.cta",
      subjects: [playerSub("leo"), playerSub("owner")],
      ...cam.front({
        actor: on(PLACE.rails, -0.1, 0, 1.8),
        facing: 0,
        height: 1.0,
        dist: 7.2,
        to: 6.4,
        side: 12,
        pitch: 8,
        fov: 46,
      }),
      zone: "rails",
      look: "overworld-day",
      note: "Final front subscribe shot: Leo and the Server Owner smile beside the golden rail and 3D SubscribeSign.",
      stage: (t) => (
        <>
          <LeoPlayer
            key="leo"
            nameTag="Leo"
            position={on(PLACE.rails, -0.62, 0, 1.8)}
            rotationY={0.12}
            animation="cheer"
            face="grin"
            time={t}
          />
          <ServerPlayer
            key="owner"
            role="owner"
            nameTag="Owner"
            crown
            position={on(PLACE.rails, 0.58, 0, 1.75)}
            rotationY={-0.15}
            animation="talk"
            face="grin"
            time={t}
          />
          <SubscribeSign
            position={on(PLACE.rails, -1.55, 1.15, 1.95)}
            rotationY={0.22}
            scale={0.88 * pop(t, Math.max(0.05, wSub))}
          />
        </>
      ),
    },
  ],
});
