import type React from "react";
import { useActiveShot } from "../../engine";
import {
  Bed,
  Block,
  Clock3AM,
  Clouds,
  Dust,
  Glow,
  GodRay,
  GoldenRailSegment,
  Hut,
  IslandBridge,
  LampPost,
  LightPool,
  MineEntrance,
  PLACE,
  RedstoneLamp,
  Sign,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Zone,
  on,
  plankTex,
} from "./kit";

export const World: React.FC = () => {
  const active = useActiveShot();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";

  return (
    <group>
      {/* ---- ZONE 1: Sunlit SMP Forest & Straight Cobblestone Path ---- */}
      <Zone name="path">
        <Vox kind="grass" tint="#6da844" position={on(PLACE.path, 0, -0.34, 0)} size={[80, 0.6, 80]} />
        <Vox kind="cobble" position={on(PLACE.path, 0, -0.025, 0)} size={[3.2, 0.04, 48]} />
        <Vox kind="cobble" position={on(PLACE.path, 6.6, -0.025, 1.5)} size={[10.0, 0.04, 2.8]} />

        {/* Surrounding Oak Grove + SMP builds */}
        <Tree position={on(PLACE.path, -6.4, 0, -5.8)} height={5.2} />
        <Tree position={on(PLACE.path, 6.4, 0, -5.4)} height={5.4} />
        <Tree position={on(PLACE.path, -7.2, 0, 4.8)} height={5.0} />
        <Tree position={on(PLACE.path, 11.8, 0, 7.8)} height={5.3} />
        <Tree position={on(PLACE.path, -9.8, 0, -12.0)} height={5.6} />
        <Tree position={on(PLACE.path, 9.6, 0, -11.5)} height={5.6} />
        <Hut at={on(PLACE.path, -8.8, 0, -2.5)} w={4.4} d={4.0} h={3.5} wall="planks" roof="#7d4a26" turn={Math.PI / 2} lit={night} />
        <LampPost position={on(PLACE.path, -3.8, 0, -6.4)} seed={1} />
        <LampPost position={on(PLACE.path, 3.8, 0, -6.4)} seed={2} />

        <Vox kind="grass" position={on(PLACE.path, -11, 0.5, -20)} size={[18, 1.0, 8]} />
        <Vox kind="grass" position={on(PLACE.path, 11, 0.5, -20)} size={[18, 1.0, 8]} />
        <Vox kind="grass" position={on(PLACE.path, 0, 1.5, -23)} size={[16, 1.0, 6]} />

        <Clouds y={32} span={120} center={PLACE.path} />
        <GodRay
          position={on(PLACE.path, 0, 7.5, -5)}
          width={5.6}
          height={14}
          color={night ? "#8bb4ff" : "#fff5d6"}
          opacity={night ? 0.06 : 0.09}
        />
        <LightPool
          position={on(PLACE.path, 0, 0.04, 0)}
          width={11}
          depth={22}
          color={night ? "#7fa8ff" : "#fff8df"}
          opacity={0.16}
        />
        <Dust
          position={on(PLACE.path, 0, 2.4, 0)}
          area={[16, 4.5, 20]}
          count={40}
          size={0.04}
          color={night ? "#b8d0ff" : "#fff9df"}
          opacity={0.45}
          seed={11}
          speed={0.22}
        />
      </Zone>

      {/* ---- ZONE 2: Open-Air Sunlit Stone Quarry & Right-Angle Mine Ledge ---- */}
      <Zone name="mine">
        <Vox kind="cobble" position={on(PLACE.mine, 0, -0.34, 0)} size={[56, 0.6, 56]} />
        <MineEntrance position={on(PLACE.mine, 0, 0, -7.2)} />
        <Vox kind="stoneBrick" position={on(PLACE.mine, -4.8, 1.4, -1.0)} size={[1.2, 2.8, 14]} />
        <Vox kind="stoneBrick" position={on(PLACE.mine, 6.4, 1.4, -5.8)} size={[14, 2.8, 1.2]} />
        <Block position={on(PLACE.mine, -4.15, 1.3, -2.5)} size={[0.16, 0.75, 0.75]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.35} />
        <Block position={on(PLACE.mine, 2.6, 1.4, -5.15)} size={[0.75, 0.75, 0.16]} color="#42f0ec" emissive="#22cfc8" emissiveIntensity={0.45} />
        <Vox kind="darkPlanks" position={on(PLACE.mine, 0, -0.02, -1.5)} size={[2.2, 0.03, 7.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.mine, 2.5, -0.02, 1.6)} size={[6.4, 0.03, 2.2]} />
        <Torch position={on(PLACE.mine, -4.1, 1.9, -0.8)} />
        <Torch position={on(PLACE.mine, -4.1, 1.9, 2.4)} />
        <Torch position={on(PLACE.mine, 3.2, 1.9, -5.1)} />
        <Clouds y={30} span={110} center={PLACE.mine} />
        <pointLight position={on(PLACE.mine, 0, 4.2, 1.2)} color="#ffd58a" intensity={8} distance={20} decay={1.6} />
      </Zone>

      {/* ---- ZONE 3: Front-Facing IRL Bedroom Desk Setup (Face, White Cast, [W] Key & Mouse 100% Visible!) ---- */}
      <Zone name="irl">
        <Block position={on(PLACE.irl, 0, -0.18, 0)} size={[16, 0.34, 14]} map={plankTex("#cfa26e", [5, 5])} />
        <Block position={on(PLACE.irl, 0, 2.1, -4.6)} size={[16, 4.2, 0.32]} color="#d8e7f7" />
        <Block position={on(PLACE.irl, -6.6, 2.1, 0.8)} size={[0.32, 4.2, 11]} color="#c9ddf2" />
        <SolidBox name="irl-back" position={on(PLACE.irl, 0, 2.1, -4.6)} size={[16, 4.2, 0.36]} />
        <SolidBox name="irl-left" position={on(PLACE.irl, -6.6, 2.1, 0.8)} size={[0.36, 4.2, 11]} />

        {/* Bright golden-hour window + Creeper & Pickaxe wall posters + cozy blue bed */}
        <Block position={on(PLACE.irl, -2.2, 2.25, -4.4)} size={[3.2, 1.7, 0.08]} color="#9fe2ff" emissive="#7ed2ff" emissiveIntensity={0.65} />
        <Block position={on(PLACE.irl, -2.2, 2.25, -4.34)} size={[0.08, 1.7, 0.04]} color="#ffffff" />
        <Block position={on(PLACE.irl, 2.2, 2.3, -4.4)} size={[1.15, 1.15, 0.06]} color="#45b840" />
        <Block position={on(PLACE.irl, 0.4, 2.4, -4.4)} size={[0.9, 0.9, 0.06]} color="#38d8e8" />
        <Bed position={on(PLACE.irl, -4.1, 0, -1.6)} width={1.3} length={2.2} blanket="#3684de" />

        {/* Front-facing Gamer Desk at [0, 0, 0.58] (compact 0.46m depth, 0.62m height) so Leo at [0, 0, -0.25] has 0.6m clearance & zero occlusion! */}
        <group position={on(PLACE.irl, 0, 0, 0.58)}>
          <Block position={[0, 0.6, 0]} size={[1.85, 0.06, 0.46]} map={plankTex("#8c623d")} />
          {[
            [-0.84, -0.18],
            [0.84, -0.18],
            [-0.84, 0.18],
            [0.84, 0.18],
          ].map(([lx, lz], i) => (
            <Block key={i} position={[lx!, 0.29, lz!]} size={[0.06, 0.58, 0.06]} color="#2c3340" />
          ))}
          {/* Side-angled SMP Monitor on far-right (+X) corner */}
          <group position={[0.74, 0.64, 0.06]} rotation={[0, -0.78, 0]}>
            <Block position={[0, 0.03, 0]} size={[0.24, 0.04, 0.16]} color="#1c202a" />
            <Block position={[0, 0.28, 0]} size={[0.74, 0.44, 0.04]} color="#181c24" />
            <Block position={[0, 0.28, -0.024]} size={[0.66, 0.36, 0.015]} color="#18384c" emissive="#4be08a" emissiveIntensity={0.9} />
            <Glow position={[0, 0.28, -0.1]} size={1.15} color="#4be08a" opacity={0.28} />
          </group>
          {/* RGB Mechanical Keyboard directly in front of Leo's working left hand (-X = -0.26) */}
          <Block position={[-0.24, 0.65, -0.04]} size={[0.48, 0.028, 0.18]} color="#262b36" emissive="#4d94ff" emissiveIntensity={0.35} />
          {/* Glowing green [W] key */}
          <Block position={[-0.3, 0.675, -0.06]} size={[0.075, 0.028, 0.075]} color="#42ff7b" emissive="#42ff7b" emissiveIntensity={1.35} />
          {/* Dark Mousepad across desk on +X (+0.28) */}
          <Block position={[0.28, 0.638, -0.04]} size={[0.32, 0.012, 0.22]} color="#181b22" />
          {/* Digital desk clock */}
          <Clock3AM text="5:42 PM" position={[-0.74, 0.64, 0.06]} rotationY={0.35} scale={0.58} />
        </group>

        <Clouds y={28} span={100} center={PLACE.irl} />
        <pointLight position={on(PLACE.irl, 0.2, 3.2, 2.2)} color="#fff0c8" intensity={9.5} distance={18} decay={1.5} />
      </Zone>

      {/* ---- ZONE 4: Open-Roof Birch & Oak Straight-Corridor Cabin Cutaway ---- */}
      <Zone name="cabin">
        <Vox kind="grass" tint="#66a640" position={on(PLACE.cabin, 0, -0.34, 0)} size={[64, 0.6, 64]} />
        <Vox kind="planks" tint="#cfa06b" position={on(PLACE.cabin, 0, -0.025, -1.5)} size={[7.4, 0.04, 12.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, -3.75, 0.13, -1.5)} size={[0.32, 0.26, 12.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, 3.75, 0.13, -1.5)} size={[0.32, 0.26, 12.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, 0, 1.15, -7.4)} size={[7.8, 2.3, 0.35]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, -1.25, 0.08, -1.5)} size={[0.16, 0.16, 10.6]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, 1.25, 0.08, -1.5)} size={[0.16, 0.16, 10.6]} />
        <Block position={on(PLACE.cabin, 0, -0.01, -1.5)} size={[1.35, 0.02, 10.6]} color="#3b7ae0" />
        <Tree position={on(PLACE.cabin, -7.2, 0, -6.5)} height={5.2} />
        <Tree position={on(PLACE.cabin, 7.2, 0, -6.5)} height={5.2} />
        <LampPost position={on(PLACE.cabin, -2.8, 0, -5.2)} seed={4} />
        <LampPost position={on(PLACE.cabin, 2.8, 0, -1.2)} seed={5} />
        <Clouds y={30} span={110} center={PLACE.cabin} />
        <pointLight position={on(PLACE.cabin, 0, 3.6, -2.0)} color="#ffe09e" intensity={8.5} distance={18} decay={1.6} />
      </Zone>

      {/* ---- ZONE 5: Grand Golden Powered-Rail Network + IslandBridge + MineEntrance + Cabin Door ---- */}
      <Zone name="rails">
        <Vox kind="grass" tint="#6eb046" position={on(PLACE.rails, 0, -0.32, 4.0)} size={[72, 0.56, 36]} />
        <IslandBridge position={on(PLACE.rails, 0, 0, -14.5)} leftColor="#ffd43b" rightColor="#3b9eff" />
        <MineEntrance position={on(PLACE.rails, 8.6, 0, -5.8)} rotationY={-0.45} />

        <Hut
          at={on(PLACE.rails, -6.2, 0, -4.2)}
          w={5.4}
          d={4.8}
          h={3.9}
          wall="darkPlanks"
          tint="#6b4a2e"
          roof="#3a2416"
          turn={Math.PI / 2}
          lit={night}
          windows={[-1.1, 1.1]}
        />
        <Sign title="NO MOUSE NEEDED" position={on(PLACE.rails, -3.15, 2.45, -4.2)} rotationY={Math.PI / 2} width={2.1} height={0.48} />

        <GoldenRailSegment position={on(PLACE.rails, -2.8, -0.02, -3.2)} rotationY={0.62} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, -1.4, -0.02, -1.4)} rotationY={0.78} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 0.0, -0.02, 0.1)} rotationY={1.15} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 1.9, -0.02, 0.5)} rotationY={1.75} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 3.6, -0.02, -0.6)} rotationY={2.35} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 4.9, -0.02, -2.4)} rotationY={2.55} length={2.4} />
        <GoldenRailSegment position={on(PLACE.rails, -2.2, 0.06, -14.5)} rotationY={Math.PI / 2} length={4.2} />
        <GoldenRailSegment position={on(PLACE.rails, 2.2, 0.06, -14.5)} rotationY={Math.PI / 2} length={4.2} />

        <RedstoneLamp position={on(PLACE.rails, -1.2, 0.48, -5.2)} size={0.62} lit={1} />
        <RedstoneLamp position={on(PLACE.rails, 1.4, 0.48, -5.2)} size={0.62} lit={1} />
        <RedstoneLamp position={on(PLACE.rails, 3.8, 0.48, -4.8)} size={0.62} lit={1} />
        <LampPost position={on(PLACE.rails, -4.6, 0, -6.8)} seed={7} />
        <LampPost position={on(PLACE.rails, 4.8, 0, -6.8)} seed={8} />

        <Clouds y={32} span={130} center={PLACE.rails} />
        <GodRay position={on(PLACE.rails, 0, 7.6, -4)} width={6.2} height={14} color="#fff5d0" opacity={0.08} />
        <LightPool position={on(PLACE.rails, 0, 0.04, 0.5)} width={14} depth={14} color="#fff6d4" opacity={0.18} />
        <Dust position={on(PLACE.rails, 0, 2.4, 0)} area={[16, 4.5, 18]} count={44} size={0.045} color="#ffe89c" opacity={0.55} seed={33} speed={0.22} />
      </Zone>
    </group>
  );
};
