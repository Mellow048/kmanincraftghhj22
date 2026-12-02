import type React from "react";
import { SolidBox, useActiveShot } from "../../engine";
import {
  Block,
  BurntTree,
  Clouds,
  DeskSetup,
  Dust,
  EmberDrift,
  Glow,
  GodRay,
  LightPool,
  PLACE,
  Sign,
  Vox,
  Zone,
  on,
} from "./kit";

/** Low, distant spawn architecture. All acting and camera routes stay in the open central 20 metres. */
const SpawnBuilding: React.FC<{ position: [number, number, number]; width?: number; height?: number }> = ({
  position,
  width = 4.5,
  height = 4.0,
}) => (
  <group position={position}>
    <Vox kind="stoneBrick" position={[0, height / 2, 0]} size={[width, height, 2.6]} />
    <SolidBox name="distant-spawn-building" position={[0, height / 2, 0]} size={[width, height, 2.6]} />
    <Vox kind="darkPlanks" position={[0, height + 0.22, 0]} size={[width + 0.45, 0.44, 3.0]} />
    <Vox kind="cobble" position={[0, 0.18, 1.38]} size={[width + 0.25, 0.36, 0.35]} />
    {[-width * 0.27, width * 0.27].map((x) => (
      <group key={x}>
        <Block position={[x, 2.15, 1.315]} size={[0.92, 1.12, 0.05]} color="#7492a2" emissive="#8fb0bd" emissiveIntensity={0.12} />
        <Block position={[x, 2.15, 1.35]} size={[0.08, 1.16, 0.05]} color="#303941" />
        <Block position={[x, 2.15, 1.35]} size={[0.96, 0.08, 0.05]} color="#303941" />
      </group>
    ))}
    <Vox kind="darkPlanks" position={[0, 1.05, 1.34]} size={[0.92, 2.1, 0.12]} />
    <Block position={[0.28, 1.05, 1.42]} size={[0.08, 0.08, 0.06]} color="#c6a65a" />
  </group>
);

/**
 * Coordinate contract: every floor tops out at y=0. Spawn action occupies x=-5..5,
 * z=-5..6; buildings begin at z=-13. The IRL camera sits front-side of the monitor.
 */
export const World: React.FC = () => {
  const active = useActiveShot();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";

  return (
    <group>
      <Zone name="spawn">
        <Vox kind="stoneBrick" position={on(PLACE.spawn, 0, -0.28, 0)} size={[30, 0.56, 30]} />
        {/* Inlaid tile seams sit above, never coplanar with, the foundation. */}
        {[-10, -5, 0, 5, 10].map((v) => (
          <group key={v}>
            <Block position={on(PLACE.spawn, v, 0.009, 0)} size={[0.055, 0.018, 29.5]} color="#59616a" />
            <Block position={on(PLACE.spawn, 0, 0.010, v)} size={[29.5, 0.018, 0.055]} color="#59616a" />
          </group>
        ))}
        <Vox kind="cobble" position={on(PLACE.spawn, 0, 0.12, -9.5)} size={[7.5, 0.24, 0.65]} />
        <Sign position={on(PLACE.spawn, 0, 1.55, -9.25)} width={3.3} height={1.15} title="SERVER SPAWN" subtitle="PLEASE SHARE THE SQUARE" bg="#aeb6b9" fg="#273039" accent="#526c5a" />
        <SpawnBuilding position={on(PLACE.spawn, -8.5, 0, -14) as [number, number, number]} width={5.2} height={4.3} />
        <SpawnBuilding position={on(PLACE.spawn, 0, 0, -15) as [number, number, number]} width={5.8} height={5.0} />
        <SpawnBuilding position={on(PLACE.spawn, 8.8, 0, -14) as [number, number, number]} width={5.0} height={3.8} />
        {/* Side silhouettes are well outside every camera and actor route. */}
        <Vox kind="stoneBrick" position={on(PLACE.spawn, -14, 1.8, -3)} size={[2.4, 3.6, 12]} />
        <Vox kind="stoneBrick" position={on(PLACE.spawn, 14, 1.8, -3)} size={[2.4, 3.6, 12]} />
        <Clouds y={42} center={PLACE.spawn} color={night ? "#9aa9c4" : "#ffffff"} />
        <GodRay position={on(PLACE.spawn, 0, 7, -3)} rotation={[0, 0, 0.20]} width={5.5} height={13} color={night ? "#8eacff" : "#fff1c5"} opacity={night ? 0.05 : 0.09} />
        <LightPool position={on(PLACE.spawn, 0, 0.035, 1)} width={10} depth={10} color={night ? "#7998d0" : "#fff0c4"} opacity={0.15} />
        <Glow position={on(PLACE.spawn, 0, 3.5, -4)} size={3.5} color={night ? "#769cff" : "#ffe1a0"} opacity={0.16} />
        <Dust position={on(PLACE.spawn, 0, 2.1, 0)} area={[17, 4.2, 17]} count={44} size={0.034} color={night ? "#b7c8ef" : "#fff4d4"} opacity={0.42} seed={412} speed={0.16} />
        <pointLight position={on(PLACE.spawn, 1.5, 6.0, 4)} color={night ? "#a7bcff" : "#ffe4b0"} intensity={night ? 8 : 5} distance={25} decay={1.6} />
      </Zone>

      <Zone name="memory">
        <Vox kind="grass" tint="#6e6242" position={on(PLACE.memory, 0, -0.25, 0)} size={[26, 0.5, 26]} />
        {/* Burned home shells remain behind the family's open escape route. */}
        <Vox kind="darkPlanks" position={on(PLACE.memory, -3.5, 1.6, -9)} size={[5.0, 3.2, 0.45]} />
        <Vox kind="darkPlanks" position={on(PLACE.memory, -5.8, 1.6, -6.8)} size={[0.45, 3.2, 4.8]} />
        <Vox kind="log" tint="#3b2b22" position={on(PLACE.memory, -3.5, 3.35, -7.4)} size={[5.6, 0.34, 4.0]} />
        <Vox kind="darkPlanks" position={on(PLACE.memory, 4.2, 1.25, -10)} size={[4.6, 2.5, 0.42]} />
        <Vox kind="log" tint="#3b2b22" position={on(PLACE.memory, 4.2, 2.7, -9)} size={[5.0, 0.32, 2.6]} />
        <BurntTree position={on(PLACE.memory, -4.4, 0, -3.5)} />
        <BurntTree position={on(PLACE.memory, 4.5, 0, -4.2)} />
        <BurntTree position={on(PLACE.memory, 0.5, 0, -7.0)} />
        <EmberDrift position={on(PLACE.memory, 0, 0.3, -3)} area={[12, 4, 11]} count={38} color="#ff9b48" speed={0.36} />
        <Glow position={on(PLACE.memory, -2, 2.2, -6)} size={5} color="#ff6b32" opacity={0.28} />
        <LightPool position={on(PLACE.memory, 0, 0.045, -1)} width={10} depth={9} color="#e39150" opacity={0.18} />
        <Dust position={on(PLACE.memory, 0, 2, -2)} area={[14, 4, 13]} count={34} size={0.045} color="#d5b18b" opacity={0.38} seed={9} speed={0.12} />
        <pointLight position={on(PLACE.memory, -2, 3.4, -4)} color="#ff8a4a" intensity={9} distance={18} decay={1.7} />
      </Zone>

      <Zone name="irl">
        <Block position={on(PLACE.irl, 0, -0.16, 0)} size={[16, 0.32, 15]} color="#614831" />
        <Block position={on(PLACE.irl, 0, 2.5, -8)} size={[16, 5, 0.35]} color="#24344b" />
        <SolidBox name="irl-back-wall" position={on(PLACE.irl, 0, 2.5, -8)} size={[16, 5, 0.4]} />
        <Block position={on(PLACE.irl, -6.5, 2.5, -0.5)} size={[0.35, 5, 15]} color="#1c2b40" />
        <SolidBox name="irl-left-wall" position={on(PLACE.irl, -6.5, 2.5, -0.5)} size={[0.4, 5, 15]} />
        <Block position={on(PLACE.irl, 3.2, 2.8, -7.79)} size={[2.3, 1.5, 0.06]} color="#385d88" emissive="#527ead" emissiveIntensity={0.28} />
        <Block position={on(PLACE.irl, 3.2, 2.8, -7.73)} size={[0.09, 1.55, 0.05]} color="#182434" />
        <Block position={on(PLACE.irl, 3.2, 2.8, -7.73)} size={[2.35, 0.09, 0.05]} color="#182434" />
        <DeskSetup position={on(PLACE.irl, 0, 0, -1.5)} screenText="DISCORD · #SERVER" screenColor="#7c8cff" clockText="11:59 PM" lampOn />
        <Sign position={on(PLACE.irl, -2.4, 2.4, -7.78)} width={1.4} height={1.6} title="ONE TREE" subtitle="EVERY DAY" bg="#d5c39d" fg="#3c4436" accent="#5d774c" />
        <Glow position={on(PLACE.irl, 0.6, 2.1, -1.6)} size={2.8} color="#819cff" opacity={0.20} />
        <LightPool position={on(PLACE.irl, 0, 0.035, -0.5)} width={7} depth={7} color="#8fa9e8" opacity={0.16} />
        <Dust position={on(PLACE.irl, 0, 1.8, -1)} area={[8, 3.4, 8]} count={30} size={0.03} color="#c7d4ff" opacity={0.35} seed={66} speed={0.12} />
        <pointLight position={on(PLACE.irl, 2.8, 3.5, -2.5)} color="#a9bcff" intensity={7} distance={14} decay={1.7} />
        <pointLight position={on(PLACE.irl, -2.8, 3.0, 1.5)} color="#ffd19a" intensity={5} distance={12} decay={1.7} />
      </Zone>
    </group>
  );
};
