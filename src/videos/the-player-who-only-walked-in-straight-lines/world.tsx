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
        <Vox kind="grass" tint="#6da844" position={on(PLACE.path, 0, -0.32, 0)} size={[80, 0.6, 80]} />
        {/* Straight cobblestone road down Z (top at +0.02, grass at -0.02 -> zero z-fighting) */}
        <Vox kind="cobble" position={on(PLACE.path, 0, -0.01, 0)} size={[3.2, 0.06, 48]} />
        {/* Right-angle spur road heading East (+X) at z = 1.5 */}
        <Vox kind="cobble" position={on(PLACE.path, 6.6, -0.01, 1.5)} size={[10.0, 0.06, 2.8]} />

        {/* Surrounding Oak & Cherry Blossom Grove (kept outside x = ±5.5 so cameras stay 100% clear) */}
        <Tree position={on(PLACE.path, -6.4, 0, -5.8)} height={5.2} />
        <Tree position={on(PLACE.path, 6.4, 0, -5.4)} height={5.4} />
        <Tree position={on(PLACE.path, -7.2, 0, 4.8)} height={5.0} />
        <Tree position={on(PLACE.path, 7.2, 0, 5.6)} height={5.3} />
        <Tree position={on(PLACE.path, -9.8, 0, -12.0)} height={5.6} />
        <Tree position={on(PLACE.path, 9.6, 0, -11.5)} height={5.6} />
        <LampPost position={on(PLACE.path, -2.5, 0, -3.2)} seed={1} />
        <LampPost position={on(PLACE.path, 2.5, 0, 3.6)} seed={2} />

        {/* Stepped Minecraft hills on north horizon */}
        <Vox kind="grass" position={on(PLACE.path, -11, 0.5, -20)} size={[18, 1.0, 8]} />
        <Vox kind="grass" position={on(PLACE.path, 11, 0.5, -20)} size={[18, 1.0, 8]} />
        <Vox kind="grass" position={on(PLACE.path, 0, 1.5, -23)} size={[16, 1.0, 6]} />

        <Clouds y={32} span={120} center={PLACE.path} />
        <GodRay
          position={on(PLACE.path, 0, 7.5, -5)}
          width={5.6}
          height={14}
          color={night ? "#8bb4ff" : "#fff5d6"}
          opacity={night ? 0.05 : 0.08}
        />
        <LightPool
          position={on(PLACE.path, 0, 0.04, 0)}
          width={11}
          depth={22}
          color={night ? "#7fa8ff" : "#fff8df"}
          opacity={0.14}
        />
        <Dust
          position={on(PLACE.path, 0, 2.4, 0)}
          area={[16, 4.5, 20]}
          count={38}
          size={0.04}
          color={night ? "#b8d0ff" : "#fff9df"}
          opacity={0.45}
          seed={11}
          speed={0.18}
        />
      </Zone>

      {/* ---- ZONE 2: Torch-Lit Cave & Right-Angle Mine Corridor ---- */}
      <Zone name="mine">
        <Vox kind="cobble" position={on(PLACE.mine, 0, -0.32, 0)} size={[48, 0.6, 48]} />
        <MineEntrance position={on(PLACE.mine, 0, 0, -6.2)} />
        {/* Stone-brick mine walls framing a clean 90-degree chess-rook corner */}
        <Vox kind="stoneBrick" position={on(PLACE.mine, -4.6, 2.2, -1.0)} size={[1.0, 4.4, 14]} />
        <Vox kind="stoneBrick" position={on(PLACE.mine, 6.2, 2.2, -5.8)} size={[14, 4.4, 1.0]} />
        {/* Coal, Gold & Diamond ore veins embedded in cave wall */}
        <Block position={on(PLACE.mine, -4.05, 1.4, -2.5)} size={[0.16, 0.75, 0.75]} color="#ffd43b" emissive="#ffb81c" emissiveIntensity={0.25} />
        <Block position={on(PLACE.mine, 2.6, 1.6, -5.25)} size={[0.75, 0.75, 0.16]} color="#42f0ec" emissive="#22cfc8" emissiveIntensity={0.35} />
        {/* Straight cobble floor runner + 90-degree turn East */}
        <Vox kind="darkPlanks" position={on(PLACE.mine, 0, 0.015, -1.5)} size={[2.2, 0.04, 7.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.mine, 2.5, 0.015, 1.6)} size={[6.4, 0.04, 2.2]} />
        <Torch position={on(PLACE.mine, -4.0, 2.1, -0.8)} />
        <Torch position={on(PLACE.mine, -4.0, 2.1, 2.4)} />
        <Torch position={on(PLACE.mine, 3.2, 2.1, -5.2)} />
        <pointLight position={on(PLACE.mine, 0, 3.6, 1.2)} color="#ffbe6b" intensity={7} distance={18} decay={1.8} />
      </Zone>

      {/* ---- ZONE 3: Late-Night IRL Bedroom (Angled Desk so Face + Cast + Keyboard + Mouse all read cleanly!) ---- */}
      <Zone name="irl">
        <Block position={on(PLACE.irl, 0, -0.18, 0)} size={[14, 0.34, 12]} map={plankTex("#7d5938", [5, 5])} />
        {/* Back & left bedroom walls (open +Z & +X for 3/4 front cameras) */}
        <Block position={on(PLACE.irl, 0, 2.2, -4.2)} size={[14, 4.4, 0.35]} color="#223b54" />
        <Block position={on(PLACE.irl, -6.2, 2.2, 0.8)} size={[0.35, 4.4, 10]} color="#1b3046" />
        <SolidBox name="irl-back" position={on(PLACE.irl, 0, 2.2, -4.2)} size={[14, 4.4, 0.4]} />
        <SolidBox name="irl-left" position={on(PLACE.irl, -6.2, 2.2, 0.8)} size={[0.4, 4.4, 10]} />

        {/* Moonlit window + green Creeper poster on back wall */}
        <Block position={on(PLACE.irl, -2.6, 2.35, -3.98)} size={[2.0, 1.4, 0.08]} color="#8fd4ff" emissive="#6ec0ff" emissiveIntensity={0.45} />
        <Block position={on(PLACE.irl, 2.4, 2.35, -3.98)} size={[1.1, 1.1, 0.06]} color="#3ea83a" />
        <Bed position={on(PLACE.irl, -3.8, 0, -1.2)} width={1.3} length={2.2} blanket="#3678c9" />

        {/* Open-side Gamer Desk placed at [-1.48, 0, -0.72] angled toward Leo at [0.15, 0, -0.25] so ZERO geometry ever crosses or intersects Leo! */}
        <group position={on(PLACE.irl, -1.48, 0, -0.72)} rotation={[0, 0.65, 0]}>
          {/* Warm oak tabletop */}
          <Block position={[0, 0.74, 0]} size={[1.85, 0.08, 0.86]} map={plankTex("#5c3f27")} />
          {[
            [-0.84, -0.35],
            [0.84, -0.35],
            [-0.84, 0.35],
            [0.84, 0.35],
          ].map(([lx, lz], i) => (
            <Block key={i} position={[lx!, 0.35, lz!]} size={[0.07, 0.7, 0.07]} color="#1f232c" />
          ))}
          {/* Glowing SMP Monitor on back-left edge */}
          <group position={[-0.15, 0.78, -0.22]}>
            <Block position={[0, 0.04, 0]} size={[0.32, 0.04, 0.22]} color="#1c202a" />
            <Block position={[0, 0.36, 0]} size={[0.98, 0.58, 0.05]} color="#181c24" />
            <Block position={[0, 0.36, 0.028]} size={[0.88, 0.48, 0.015]} color="#122838" emissive="#4be08a" emissiveIntensity={0.78} />
            <Glow position={[0, 0.36, 0.1]} size={1.35} color="#4be08a" opacity={0.2} />
          </group>
          {/* RGB Mechanical Keyboard + glowing green 'W' key */}
          <Block position={[-0.1, 0.795, 0.16]} size={[0.56, 0.03, 0.2]} color="#262b36" emissive="#4d94ff" emissiveIntensity={0.32} />
          <Block position={[-0.22, 0.818, 0.14]} size={[0.07, 0.025, 0.07]} color="#42ff7b" emissive="#42ff7b" emissiveIntensity={1.2} />
          {/* Gaming Mouse on right side of desk */}
          <Block position={[0.42, 0.79, 0.16]} size={[0.3, 0.012, 0.26]} color="#181b22" />
          <Block position={[0.42, 0.81, 0.16]} size={[0.11, 0.038, 0.16]} color="#2e3544" emissive="#ff6b4a" emissiveIntensity={0.4} />
          {/* Digital desk clock */}
          <Clock3AM text="9:42 PM" position={[-0.68, 0.78, -0.18]} rotationY={0.25} scale={0.68} />
        </group>

        <pointLight position={on(PLACE.irl, 0.2, 2.8, 1.6)} color="#ffd89a" intensity={6.5} distance={14} decay={1.7} />
        <pointLight position={on(PLACE.irl, -1.8, 2.4, 2.2)} color="#9ec4ff" intensity={3.5} distance={12} decay={1.8} />
      </Zone>

      {/* ---- ZONE 4: Leo's Straight-Corridor Oak Cabin Cutaway ---- */}
      <Zone name="cabin">
        <Vox kind="grass" tint="#5e963a" position={on(PLACE.cabin, 0, -0.32, 0)} size={[64, 0.6, 64]} />
        {/* Straight narrow oak corridor cutaway (wide outer walls at ±3.8 clear of cameras; low inner wainscot rails show the narrow 2.4m straight hall!) */}
        <Vox kind="planks" tint="#9e7142" position={on(PLACE.cabin, 0, 0.02, -1.5)} size={[7.4, 0.08, 12.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, -3.75, 1.85, -1.5)} size={[0.32, 3.7, 12.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, 3.75, 1.85, -1.5)} size={[0.32, 3.7, 12.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, 0, 1.85, -7.4)} size={[7.8, 3.7, 0.35]} />
        <SolidBox name="cabin-back" position={on(PLACE.cabin, 0, 1.85, -7.4)} size={[7.8, 3.7, 0.4]} />
        {/* Low oak corridor guide rails framing the straight narrow hall */}
        <Vox kind="darkPlanks" position={on(PLACE.cabin, -1.35, 0.24, -1.5)} size={[0.16, 0.36, 10.6]} />
        <Vox kind="darkPlanks" position={on(PLACE.cabin, 1.35, 0.24, -1.5)} size={[0.16, 0.36, 10.6]} />
        {/* Straight runner carpet down center */}
        <Block position={on(PLACE.cabin, 0, 0.07, -1.5)} size={[1.35, 0.02, 10.6]} color="#3468b2" />
        <Torch position={on(PLACE.cabin, -3.4, 2.1, -5.2)} />
        <Torch position={on(PLACE.cabin, 3.4, 2.1, -5.2)} />
        <Torch position={on(PLACE.cabin, -3.4, 2.1, -1.2)} />
        <Torch position={on(PLACE.cabin, 3.4, 2.1, -1.2)} />
        <pointLight position={on(PLACE.cabin, 0, 3.2, -2.0)} color="#ffd084" intensity={6.5} distance={14} decay={1.7} />
      </Zone>

      {/* ---- ZONE 5: Grand Golden Powered-Rail Network + IslandBridge + MineEntrance + Cabin Door ---- */}
      <Zone name="rails">
        <Vox kind="grass" tint="#6eb046" position={on(PLACE.rails, 0, -0.3, 4.0)} size={[72, 0.56, 36]} />
        {/* Real IslandBridge spanning water in background (-13.5 Z) + MineEntrance on right hillside */}
        <IslandBridge position={on(PLACE.rails, 0, 0, -14.5)} leftColor="#ffd43b" rightColor="#3b9eff" />
        <MineEntrance position={on(PLACE.rails, 8.6, 0, -5.8)} rotationY={-0.45} />

        {/* Leo's dark-oak cabin doorway on the left side of the plaza */}
        <Hut
          at={on(PLACE.rails, -6.2, 0, -4.2)}
          w={5.4}
          d={4.8}
          h={3.9}
          wall="darkPlanks"
          tint="#543822"
          roof="#2d1c12"
          turn={Math.PI / 2}
          lit={night}
          windows={[-1.1, 1.1]}
        />
        <Sign title="NO MOUSE NEEDED" position={on(PLACE.rails, -3.15, 2.45, -4.2)} rotationY={Math.PI / 2} width={2.35} height={0.5} />

        {/* Sweeping Golden Powered Rail S-curve connecting cabin door (-3.2, -4.2) -> center plaza (0, 0.8) -> bridge/mine (+3.4, -2.5) */}
        <GoldenRailSegment position={on(PLACE.rails, -2.8, 0.01, -3.2)} rotationY={0.62} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, -1.4, 0.01, -1.4)} rotationY={0.78} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 0.0, 0.01, 0.1)} rotationY={1.15} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 1.9, 0.01, 0.5)} rotationY={1.75} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 3.6, 0.01, -0.6)} rotationY={2.35} length={2.2} />
        <GoldenRailSegment position={on(PLACE.rails, 4.9, 0.01, -2.4)} rotationY={2.55} length={2.4} />
        {/* Powered rail spur straight across the IslandBridge! */}
        <GoldenRailSegment position={on(PLACE.rails, -2.2, 0.06, -14.5)} rotationY={Math.PI / 2} length={4.2} />
        <GoldenRailSegment position={on(PLACE.rails, 2.2, 0.06, -14.5)} rotationY={Math.PI / 2} length={4.2} />

        {/* Warm glowing Redstone Lamps & Lanterns lining every curve */}
        <RedstoneLamp position={on(PLACE.rails, -2.6, 0.48, -1.2)} size={0.62} lit={1} />
        <RedstoneLamp position={on(PLACE.rails, 0.2, 0.48, -1.3)} size={0.62} lit={1} />
        <RedstoneLamp position={on(PLACE.rails, 2.8, 0.48, -1.5)} size={0.62} lit={1} />
        <LampPost position={on(PLACE.rails, -3.8, 0, 2.2)} seed={7} />
        <LampPost position={on(PLACE.rails, 4.2, 0, 2.2)} seed={8} />

        <Clouds y={32} span={130} center={PLACE.rails} />
        <GodRay position={on(PLACE.rails, 0, 7.6, -4)} width={6.2} height={14} color="#fff5d0" opacity={0.08} />
        <LightPool position={on(PLACE.rails, 0, 0.04, 0.5)} width={14} depth={14} color="#fff6d4" opacity={0.18} />
        <Dust position={on(PLACE.rails, 0, 2.4, 0)} area={[16, 4.5, 18]} count={44} size={0.045} color="#ffe89c" opacity={0.55} seed={33} speed={0.2} />
      </Zone>
    </group>
  );
};
