import type React from "react";
import { Glow } from "../../engine";
import {
  Bell,
  Block,
  Clouds,
  Dust,
  FireLight,
  ForestEdge,
  GodRay,
  HarvestBunting,
  Hut,
  LampPost,
  LightPool,
  NoSlimeSign,
  PLACE,
  Pine,
  Sign,
  Smoke,
  SolidBox,
  SpreadingHouseFires,
  Stall,
  Torch,
  TownWell,
  Tree,
  VillageBakery,
  VillageStreet,
  Vox,
  Zone,
  on,
  useActiveShot,
  useFilmTime,
} from "./kit";

/**
 * REMASTERED 4-Zone Enclosed Minecraft World for "In This Town, Nobody Hits The Slimes"
 * - Real VillageBakery with wooden door, awning, bread window & "BAKERY" sign right on Main Street!
 * - Festive HarvestBunting colorful triangle garlands strung house-to-house across the Village & Fair Square!
 * - SpreadingHouseFires with authentic Minecraft pixel-art flames spreading across cottages during the panic!
 */
export const World: React.FC = () => {
  const active = useActiveShot();
  const filmTime = useFilmTime();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";
  const cue = active?.shot.cue ?? "";
  const houseFireLevel =
    cue === "3.smoke"
      ? 0.48
      : cue === "3.bucket" || cue === "3.stuck"
        ? 0.72
        : cue === "3.yell" ||
            cue === "3.fire" ||
            cue === "4.look" ||
            cue === "4.rule2" ||
            cue === "4.swing" ||
            cue === "4.two" ||
            cue === "4.worse" ||
            cue === "4.four" ||
            cue === "4.eight" ||
            cue === "4.free"
          ? 1.0
          : cue === "5.splash"
            ? 0.45
            : 0;

  return (
    <group>
      {/* ---- ZONE 1: Full Main Village Street + REAL Bakery + Market Stall + Bell Tower + Festive Bunting ---- */}
      <Zone name="street">
        <VillageStreet position={PLACE.street} night={night} />
        {/* Real Village Bakery with wooden door, bread window, awning & "BAKERY" sign right at street curb! */}
        <VillageBakery position={on(PLACE.street, -6.35, 0, 2.4)} night={night} />
        <SolidBox name="street-bakery" position={on(PLACE.street, -6.35, 2.1, 2.4)} size={[4.0, 4.2, 5.8]} />
        {/* Colorful Harvest Festival triangle pennant garlands connecting houses high across Main Street */}
        <HarvestBunting from={on(PLACE.street, -6.0, 5.65, -3.5)} to={on(PLACE.street, 6.0, 5.65, -5.5)} sag={0.48} count={11} seed={0} />
        <HarvestBunting from={on(PLACE.street, -6.0, 5.65, 7.5)} to={on(PLACE.street, 6.0, 5.65, 5.5)} sag={0.48} count={11} seed={3} />
        <Bell position={on(PLACE.street, 2.95, 0, -4.5)} />
        <Stall position={on(PLACE.street, -3.5, 0, -11.5)} />
        <Sign position={on(PLACE.street, -3.5, 1.85, -10.6)} title="MELON STALL" />
        <NoSlimeSign position={on(PLACE.street, 3.15, 0, -0.8)} rotationY={-0.35} />
        <NoSlimeSign position={on(PLACE.street, -3.15, 0, -7.2)} rotationY={0.35} />
        <Clouds y={48} center={PLACE.street} />
        {night ? (
          <>
            <pointLight position={on(PLACE.street, 0, 5.0, 4)} color="#ffcf80" intensity={10} distance={24} decay={1.6} />
            <pointLight position={on(PLACE.street, 0, 4.8, -8)} color="#ffc475" intensity={9} distance={22} decay={1.6} />
          </>
        ) : null}
      </Zone>

      {/* ---- ZONE 2: Blacksmith Holt's Stonebrick Forge Yard (Fully Enclosed!) ---- */}
      <Zone name="forge">
        <Vox kind="grass" position={on(PLACE.forge, 0, -0.28, 0)} size={[64, 0.5, 64]} />
        <Vox kind="cobble" position={on(PLACE.forge, 0, -0.025, 1.5)} size={[15, 0.05, 18]} />
        {/* North Blacksmith Stonebrick Workshop + Glowing Lava Hearth */}
        <Vox kind="stoneBrick" position={on(PLACE.forge, 0, 2.2, -6.2)} size={[11.6, 4.4, 3.6]} />
        <SolidBox name="forge-smithy-N" position={on(PLACE.forge, 0, 2.2, -6.2)} size={[11.6, 4.4, 3.6]} />
        <Vox kind="darkPlanks" position={on(PLACE.forge, 0, 4.55, -6.0)} size={[12.4, 0.4, 4.4]} />
        {/* Glowing Forge Furnace Hearth built into the right facade */}
        <Vox kind="cobble" position={on(PLACE.forge, 3.2, 1.1, -4.1)} size={[2.2, 2.2, 1.2]} />
        <Block position={on(PLACE.forge, 3.2, 0.72, -3.45)} size={[1.15, 0.85, 0.08]} color="#ff6a14" emissive="#ff5200" emissiveIntensity={1.6} />
        <Glow position={on(PLACE.forge, 3.2, 0.82, -3.35)} size={0.9} color="#ff9933" opacity={0.14} />
        <FireLight position={on(PLACE.forge, 3.2, 1.0, -3.1)} />
        <Smoke position={on(PLACE.forge, 3.2, 4.9, -4.1)} color="#54565e" />
        {/* Blacksmith Iron Anvil in foreground-right of smithy */}
        <Block position={on(PLACE.forge, 1.85, 0.16, -2.5)} size={[0.72, 0.32, 0.48]} color="#3b3e47" />
        <Block position={on(PLACE.forge, 1.85, 0.48, -2.5)} size={[0.38, 0.34, 0.34]} color="#4a4e59" />
        <Block position={on(PLACE.forge, 1.85, 0.82, -2.5)} size={[0.88, 0.36, 0.56]} color="#5a5f6b" />
        {/* Wooden picket fence on left where tiny shoebox slime hops */}
        <Vox kind="planks" position={on(PLACE.forge, -3.2, 0.55, -2.6)} size={[3.6, 0.16, 0.16]} />
        <Vox kind="planks" position={on(PLACE.forge, -3.2, 0.95, -2.6)} size={[3.6, 0.16, 0.16]} />
        {[-4.8, -3.2, -1.6].map((fx) => (
          <Vox key={fx} kind="log" position={on(PLACE.forge, fx, 0.58, -2.6)} size={[0.2, 1.16, 0.2]} />
        ))}
        {/* Flanking colored neighbor cottages so EVERY camera yaw sees dense village architecture! */}
        <Hut at={on(PLACE.forge, -10.4, 0, 2.0)} w={6.2} d={5.8} h={4.0} wall="planks" tint="#c9955d" roof="#3d5e80" turn={Math.PI / 2} lit={night} />
        <SolidBox name="forge-hut-L" position={on(PLACE.forge, -10.4, 2.0, 2.0)} size={[5.8, 4.0, 6.2]} />
        <Hut at={on(PLACE.forge, 10.4, 0, 2.0)} w={6.2} d={5.8} h={4.0} wall="bricks" tint="#b55d4a" roof="#5a3322" turn={-Math.PI / 2} lit={night} />
        <SolidBox name="forge-hut-R" position={on(PLACE.forge, 10.4, 2.0, 2.0)} size={[5.8, 4.0, 6.2]} />
        <Hut at={on(PLACE.forge, -9.2, 0, 12.2)} w={5.8} d={5.4} h={3.8} wall="stoneBrick" tint="#9aa0a8" roof="#386641" turn={Math.PI / 2} lit={night} />
        <Hut at={on(PLACE.forge, 9.2, 0, 12.2)} w={5.8} d={5.4} h={3.8} wall="planks" tint="#cfa976" roof="#7a3b2a" turn={-Math.PI / 2} lit={night} />
        <Tree position={on(PLACE.forge, -8.5, 0, -7.2)} height={5.0} />
        <Tree position={on(PLACE.forge, 8.5, 0, -7.2)} height={5.2} />
        <LampPost position={on(PLACE.forge, -5.6, 0, 5.2)} seed={11} />
        <LampPost position={on(PLACE.forge, 5.6, 0, 5.2)} seed={12} />
        <Torch position={on(PLACE.forge, -1.6, 2.4, -4.3)} light={3.5} seed={15} />
        <Clouds y={48} center={PLACE.forge} />
        <GodRay position={on(PLACE.forge, 0, 7.5, -1)} rotation={[0, 0, 0.18]} width={5.5} height={13} color="#fff2cc" opacity={0.07} />
        <LightPool position={on(PLACE.forge, 0, 0.06, 1)} width={12} depth={12} color="#fff2d2" opacity={0.16} />
        <Dust position={on(PLACE.forge, 0, 2.1, 1)} area={[15, 4.5, 15]} count={40} size={0.036} color="#fff4d0" opacity={0.45} seed={21} speed={0.18} />
        <pointLight position={on(PLACE.forge, 0, 4.8, 3)} color="#ffe4b5" intensity={night ? 10 : 5} distance={22} decay={1.6} />
      </Zone>

      {/* ---- ZONE 3: Harvest Fair Town Square + Central Water Well (Surrounded by Cottages & Lanterns!) ---- */}
      <Zone name="square">
        <Vox kind="grass" position={on(PLACE.square, 0, -0.28, 0)} size={[72, 0.5, 72]} />
        <Vox kind="cobble" position={on(PLACE.square, 0, -0.025, 0)} size={[18, 0.05, 22]} />
        <TownWell position={on(PLACE.square, 0, 0, -2.5)} />
        <SolidBox name="square-well" position={on(PLACE.square, 0, 0.48, -2.5)} size={[2.2, 0.96, 2.2]} />
        {/* Dense colorful village perimeter enclosing the square on ALL flanks */}
        <Hut at={on(PLACE.square, -11.4, 0, -4.0)} w={6.4} d={5.8} h={4.2} wall="bricks" tint="#b55d4a" roof="#5a3122" turn={Math.PI / 2} lit={night} />
        <SolidBox name="sq-hut-L1" position={on(PLACE.square, -11.4, 2.1, -4.0)} size={[5.8, 4.2, 6.4]} />
        <Hut at={on(PLACE.square, 11.4, 0, -4.0)} w={6.4} d={5.8} h={4.2} wall="planks" tint="#c9955d" roof="#3d5e80" turn={-Math.PI / 2} lit={night} />
        <SolidBox name="sq-hut-R1" position={on(PLACE.square, 11.4, 2.1, -4.0)} size={[5.8, 4.2, 6.4]} />
        <Hut at={on(PLACE.square, -11.4, 0, 6.5)} w={6.2} d={5.6} h={4.0} wall="stoneBrick" tint="#9aa0a8" roof="#356e4b" turn={Math.PI / 2} lit={night} />
        <Hut at={on(PLACE.square, 11.4, 0, 6.5)} w={6.2} d={5.6} h={4.0} wall="planks" tint="#d4b483" roof="#7a3b2a" turn={-Math.PI / 2} lit={night} />
        <Hut at={on(PLACE.square, -6.5, 0, -13.5)} w={6.8} d={5.8} h={4.4} wall="planks" tint="#c48d52" roof="#2e4f73" lit={night} />
        <Hut at={on(PLACE.square, 6.5, 0, -13.5)} w={6.8} d={5.8} h={4.4} wall="bricks" tint="#a85244" roof="#5e3622" lit={night} />
        {/* Terraced green hills rising behind the north square gap */}
        <Vox kind="grass" position={on(PLACE.square, 0, 0.5, -22)} size={[26, 1.0, 10]} />
        <Vox kind="grass" position={on(PLACE.square, 0, 1.5, -26)} size={[16, 1.0, 8]} />
        <Tree position={on(PLACE.square, -12.5, 0, -13.0)} height={5.2} />
        <Tree position={on(PLACE.square, 12.5, 0, -13.0)} height={5.4} />
        <LampPost position={on(PLACE.square, -6.8, 0, -6.8)} seed={31} />
        <LampPost position={on(PLACE.square, 6.8, 0, -6.8)} seed={32} />
        <LampPost position={on(PLACE.square, -6.8, 0, 5.5)} seed={33} />
        <LampPost position={on(PLACE.square, 6.8, 0, 5.5)} seed={34} />
        {/* Festive Harvest Fair colorful triangle bunting ropes crisscrossing cottage-to-cottage! */}
        <HarvestBunting from={on(PLACE.square, -8.4, 5.45, -4.0)} to={on(PLACE.square, 8.4, 5.45, -4.0)} sag={0.55} count={15} seed={1} />
        <HarvestBunting from={on(PLACE.square, -8.4, 5.1, -4.0)} to={on(PLACE.square, -8.4, 5.1, 6.2)} sag={0.5} count={11} seed={4} />
        <HarvestBunting from={on(PLACE.square, 8.4, 5.1, -4.0)} to={on(PLACE.square, 8.4, 5.1, 6.2)} sag={0.5} count={11} seed={3} />
        <HarvestBunting from={on(PLACE.square, -8.4, 5.3, -4.0)} to={on(PLACE.square, -6.0, 5.4, -10.6)} sag={0.42} count={9} seed={2} />
        <HarvestBunting from={on(PLACE.square, 8.4, 5.3, -4.0)} to={on(PLACE.square, 6.0, 5.4, -10.6)} sag={0.42} count={9} seed={5} />
        <HarvestBunting from={on(PLACE.square, -6.4, 5.35, -10.6)} to={on(PLACE.square, 6.4, 5.35, -10.6)} sag={0.48} count={13} seed={0} />
        {/* Spreading authentic pixel-art Minecraft flames engulfing cottages around Harvest Square during the panic! */}
        <SpreadingHouseFires base={PLACE.square} level={houseFireLevel} time={filmTime} />
        <NoSlimeSign position={on(PLACE.square, -4.6, 0, -3.5)} rotationY={0.45} />
        <Clouds y={48} center={PLACE.square} />
        <LightPool position={on(PLACE.square, 0, 0.06, 0)} width={16} depth={16} color={night ? "#ffc978" : "#fff5d4"} opacity={night ? 0.24 : 0.16} />
        <Dust position={on(PLACE.square, 0, 2.2, 0)} area={[16, 4.5, 16]} count={42} size={0.036} color="#fff4cf" opacity={0.45} seed={39} speed={0.18} />
        <pointLight position={on(PLACE.square, 0, 5.2, 2)} color={night ? "#ffca80" : "#fff0d0"} intensity={night ? 11 : 5} distance={26} decay={1.6} />
      </Zone>

      {/* ---- ZONE 4: Terraced Green Hills Above Village (for the Giant King Slime rolling down!) ---- */}
      <Zone name="hills">
        <Vox kind="grass" position={on(PLACE.hills, 0, -0.28, 4)} size={[64, 0.5, 64]} />
        <Vox kind="path" position={on(PLACE.hills, 0, -0.025, 4)} size={[5.5, 0.05, 16]} />
        {/* Stepped dramatic Minecraft green hillside descending from z = -12 to z = -2 */}
        <Vox kind="grass" position={on(PLACE.hills, 0, 0.45, -5.5)} size={[28, 0.9, 5]} />
        <Vox kind="grass" position={on(PLACE.hills, 0, 1.35, -10.0)} size={[26, 0.9, 5]} />
        <Vox kind="grass" position={on(PLACE.hills, 0, 2.25, -14.5)} size={[24, 0.9, 6]} />
        <ForestEdge from={on(PLACE.hills, -14, 2.7, -16)} to={on(PLACE.hills, 14, 2.7, -16)} depth={6} count={12} seed={42} />
        <Pine position={on(PLACE.hills, -7.8, 0.9, -6.5)} height={6.2} spread={1.9} />
        <Pine position={on(PLACE.hills, 7.8, 0.9, -6.5)} height={6.4} spread={1.9} />
        <Hut at={on(PLACE.hills, -9.8, 0, 5.5)} w={6.0} d={5.4} h={4.0} wall="planks" tint="#c9955d" roof="#5a3122" turn={Math.PI / 2} lit={night} />
        <Hut at={on(PLACE.hills, 9.8, 0, 5.5)} w={6.0} d={5.4} h={4.0} wall="bricks" tint="#b55d4a" roof="#3d5e80" turn={-Math.PI / 2} lit={night} />
        <LampPost position={on(PLACE.hills, -4.0, 0, 3.2)} seed={51} />
        <LampPost position={on(PLACE.hills, 4.0, 0, 3.2)} seed={52} />
        <Clouds y={48} center={PLACE.hills} />
        <pointLight position={on(PLACE.hills, 0, 5.2, 4)} color="#ffc475" intensity={9} distance={24} decay={1.6} />
      </Zone>
    </group>
  );
};
