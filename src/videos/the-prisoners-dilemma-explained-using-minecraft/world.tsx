import { Dust, Glow, GodRay, LightPool } from "../../engine";
import {
  Block,
  Clouds,
  EmeraldStack,
  Hut,
  LampPost,
  PLACE,
  Pine,
  ShopStall,
  StoneBillboard,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
} from "./kit";

/** Ornate glass-and-oak Dilemma Booth used on the Courthouse Plaza (flush floor so ZERO foot intersections!). */
function DilemmaBooth({ position, accent }: { position: [number, number, number]; accent: string }) {
  return (
    <group position={position}>
      <Vox position={[0, -0.025, 0]} size={[2.3, 0.04, 2.3]} kind="stoneBrick" />
      {[[-1.08, -1.08], [1.08, -1.08], [-1.08, 1.08], [1.08, 1.08]].map(([x, z], i) => (
        <Block key={i} position={[x, 1.4, z]} size={[0.18, 2.8, 0.18]} color="#5e3e22" />
      ))}
      <mesh position={[0, 1.4, -1.08]}>
        <boxGeometry args={[2.0, 2.55, 0.08]} />
        <meshStandardMaterial color="#a6dcff" transparent opacity={0.34} roughness={0.12} />
      </mesh>
      <mesh position={[-1.08, 1.4, 0]}>
        <boxGeometry args={[0.08, 2.55, 2.0]} />
        <meshStandardMaterial color="#a6dcff" transparent opacity={0.28} roughness={0.12} />
      </mesh>
      <mesh position={[1.08, 1.4, 0]}>
        <boxGeometry args={[0.08, 2.55, 2.0]} />
        <meshStandardMaterial color="#a6dcff" transparent opacity={0.28} roughness={0.12} />
      </mesh>
      <Block position={[0, 2.86, 0]} size={[2.5, 0.22, 2.5]} color="#3a4252" />
      <Block position={[0, 3.02, 0]} size={[2.2, 0.14, 2.2]} color={accent} />
      <Torch position={[0, 2.6, 1.05]} />
    </group>
  );
}

/**
 * Rich 4-Zone World for "The Prisoner's Dilemma, Explained Using Minecraft":
 *  - `plaza`: Grand Sunlit Emerald Courthouse Plaza with twin glass booths, sandstone colonnade & village backdrop
 *  - `bridge`: Mayor Sterling's gilded Vault Fortress & stone Castle Drawbridge over bright blue water
 *  - `market`: Cozy Village Street with rival Blue & Red Minecraft Bakeries facing each other
 *  - `gorge`: Twin Rival Kingdom Stone Fortresses across a rushing river gorge
 */
export function World() {
  return (
    <group name="world">
      <Clouds y={16} span={120} />

      {/* ==================== ZONE 1: GRAND EMERALD COURTHOUSE PLAZA ==================== */}
      <Zone name="plaza">
        <group position={PLACE.plaza}>
          <Block position={[0, -0.32, 0]} size={[76, 0.58, 76]} color="#5ea343" />
          <Vox position={[0, -0.05, 0]} size={[18, 0.06, 16]} kind="stoneBrick" />
          <Vox position={[0, -0.032, 0]} size={[13, 0.04, 11]} kind="sand" />
          <Vox position={[0, -0.02, -0.4]} size={[4.2, 0.024, 3.6]} kind="cobble" />

          {/* Twin glass Dilemma Booths (tight portrait spacing at x = ±1.95!) */}
          <DilemmaBooth position={[-1.95, 0, -1.6]} accent="#3a86ff" />
          <DilemmaBooth position={[1.95, 0, -1.6]} accent="#ffbe0b" />

          {/* Grand Courthouse Colonnade along North edge */}
          <Vox position={[0, 0.32, -7.8]} size={[18, 0.65, 3.6]} kind="stoneBrick" />
          <Vox position={[0, 3.25, -8.4]} size={[16, 5.2, 2.2]} kind="sand" />
          {[-6.4, -3.2, 0, 3.2, 6.4].map((x, i) => (
            <group key={i} position={[x, 0.65, -6.5]}>
              <Block position={[0, 2.4, 0]} size={[0.85, 4.8, 0.85]} color="#d9c89e" />
              <Block position={[0, 4.92, 0]} size={[1.15, 0.28, 1.15]} color="#f5c638" />
            </group>
          ))}
          <Block position={[0, 5.85, -7.4]} size={[18.6, 0.55, 4.4]} color="#2a3242" />
          <Block position={[0, 6.45, -7.4]} size={[12.5, 0.7, 3.0]} color="#c99316" />
          <StoneBillboard position={[0, 4.85, -6.1]} text={"EMERALD COURT\n100 EMERALD DEAL"} width={5.2} height={1.35} bgColor="#162135" textColor="#ffd84d" />

          {/* Flanking Village Houses + Lantern Posts + Lush Horizon Trees */}
          <Hut at={[-10.5, 0, -2.5]} w={4.6} h={3.8} d={4.6} roof="#9c3f34" />
          <Hut at={[10.5, 0, -2.5]} w={4.6} h={3.8} d={4.6} roof="#34689c" />
          <Hut at={[-11.5, 0, 5.5]} w={4.4} h={3.5} d={4.4} roof="#7a4c2a" />
          <Hut at={[11.5, 0, 5.5]} w={4.4} h={3.5} d={4.4} roof="#8c582b" />

          <LampPost position={[-6.2, 0, 2.8]} />
          <LampPost position={[6.2, 0, 2.8]} />
          <LampPost position={[-6.2, 0, -4.4]} />
          <LampPost position={[6.2, 0, -4.4]} />

          {[[-14, -10], [-9, -13], [-3, -14], [4, -14], [10, -13], [15, -10], [-16, 0], [16, 0], [-14, 11], [-7, 13], [7, 13], [14, 11]].map(([x, z], i) =>
            i % 2 === 0 ? <Tree key={i} position={[x, 0, z]} height={4.5} /> : <Pine key={i} position={[x, 0, z]} height={5.2} />,
          )}

          {/* Mandatory volumetric atmosphere: GodRay + LightPool + Glow + Dust */}
          <GodRay position={[0, 8.2, -3.5]} rotation={[0, 0, 0.14]} width={6.2} height={14} color="#fff4cf" opacity={0.07} />
          <LightPool position={[0, 0.03, 0.2]} width={15} depth={15} color="#fff5d4" opacity={0.14} />
          <Glow position={[0, 2.2, -6.2]} size={1.6} color="#ffd84d" opacity={0.14} />
          <Dust position={[0, 2.8, 0]} area={[16, 5.5, 16]} count={45} size={0.045} color="#fff3cc" opacity={0.42} seed={17} speed={0.2} />
        </group>
      </Zone>

      {/* ==================== ZONE 2: CASTLE VAULT & OCEAN BRIDGE ==================== */}
      <Zone name="bridge">
        <group position={PLACE.bridge}>
          <Block position={[0, -0.5, 0]} size={[72, 0.5, 72]} color="#2f6690" />
          <Water position={[0, -0.18, 0]} size={[54, 0.08, 24]} />
          {/* North fortress island (flush top at y=-0.01!) */}
          <Vox position={[0, -0.26, -12.5]} size={[28, 0.5, 11]} kind="stoneBrick" />
          {/* South landing island (flush top at y=-0.01!) */}
          <Vox position={[0, -0.26, 12.5]} size={[28, 0.5, 11]} kind="grass" />
          {/* Central Stone Castle Drawbridge (flush top at y=-0.01, wide open sightlines!) */}
          <Vox position={[0, -0.14, 0]} size={[7.6, 0.26, 17.5]} kind="stoneBrick" />
          <Vox position={[0, -0.025, 0]} size={[4.6, 0.04, 17.2]} kind="cobble" />
          {[-7.2, 7.2].map((z, i) => (
            <group key={i}>
              <Vox position={[-3.7, 0.42, z]} size={[0.55, 0.84, 0.55]} kind="stoneBrick" />
              <Vox position={[3.7, 0.42, z]} size={[0.55, 0.84, 0.55]} kind="stoneBrick" />
              <Torch position={[-3.7, 0.88, z]} />
              <Torch position={[3.7, 0.88, z]} />
            </group>
          ))}
          {/* Low stone edge curbs along bridge (never occludes actors!) */}
          <Block position={[-3.7, 0.1, 0]} size={[0.32, 0.2, 13.8]} color="#6f7885" />
          <Block position={[3.7, 0.1, 0]} size={[0.32, 0.2, 13.8]} color="#6f7885" />

          {/* Mayor Sterling's Gilded Vault Castle at North End of Bridge (behind z=-11) */}
          <Vox position={[0, 2.7, -12.8]} size={[8.6, 5.4, 3.6]} kind="stoneBrick" />
          <Block position={[0, 1.7, -10.95]} size={[2.6, 3.4, 0.24]} color="#d4a020" />
          <Block position={[0, 1.7, -10.82]} size={[1.8, 2.8, 0.16]} color="#252930" />
          <Vox position={[-5.2, 3.2, -12.8]} size={[3.2, 6.4, 3.2]} kind="stoneBrick" />
          <Vox position={[5.2, 3.2, -12.8]} size={[3.2, 6.4, 3.2]} kind="stoneBrick" />
          <Block position={[-5.2, 6.6, -12.8]} size={[3.5, 0.45, 3.5]} color="#d4a020" />
          <Block position={[5.2, 6.6, -12.8]} size={[3.5, 0.45, 3.5]} color="#d4a020" />
          <StoneBillboard position={[0, 4.9, -10.6]} text={"STERLING'S\nGOLD VAULT"} width={4.2} height={1.25} bgColor="#22190b" textColor="#ffd84d" />

          {[[-10, 13.5], [-5.5, 15.5], [5.5, 15.5], [10, 13.5], [-11, -15], [11, -15]].map(([x, z], i) =>
            i % 2 === 0 ? <Pine key={i} position={[x, 0, z]} height={5.6} /> : <Tree key={i} position={[x, 0, z]} height={4.4} />,
          )}
        </group>
      </Zone>

      {/* ==================== ZONE 3: RIVAL BAKERY MARKET STREET ==================== */}
      <Zone name="market">
        <group position={PLACE.market}>
          <Block position={[0, -0.32, 0]} size={[72, 0.58, 72]} color="#5ea343" />
          <Vox position={[0, -0.05, 0]} size={[18, 0.06, 18]} kind="cobble" />
          <Vox position={[0, -0.025, 0]} size={[4.2, 0.036, 18]} kind="sand" />

          {/* Left Rival Bakery (Blue Roof) */}
          <Hut at={[-5.4, 0, -1.8]} w={5.0} h={4.0} d={5.4} roof="#2b78e4" />
          <ShopStall position={[-2.5, 0, -1.6]} rotationY={Math.PI / 2} />
          <StoneBillboard position={[-4.2, 3.7, 1.0]} text={"BLUE BAKERY\nFRESH BREAD!"} width={3.0} height={1.05} bgColor="#16325c" textColor="#7fd3ff" />

          {/* Right Rival Bakery (Red Roof) */}
          <Hut at={[5.4, 0, -1.8]} w={5.0} h={4.0} d={5.4} roof="#d94545" />
          <ShopStall position={[2.5, 0, -1.6]} rotationY={-Math.PI / 2} />
          <StoneBillboard position={[4.2, 3.7, 1.0]} text={"RED BAKERY\nPRICE WAR!!"} width={3.0} height={1.05} bgColor="#5c1616" textColor="#ff9988" />

          <Hut at={[0, 0, -9.2]} w={6.2} h={4.4} d={4.6} roof="#8c582b" />
          <LampPost position={[-3.4, 0, 3.2]} />
          <LampPost position={[3.4, 0, 3.2]} />
          {[[-10, -8], [-11, 2], [-10, 9], [10, -8], [11, 2], [10, 9], [-5, -12], [5, -12]].map(([x, z], i) => (
            <Tree key={i} position={[x, 0, z]} height={4.4} />
          ))}
        </group>
      </Zone>

      {/* ==================== ZONE 4: TWIN RIVAL KINGDOMS GORGE ==================== */}
      <Zone name="gorge">
        <group position={PLACE.gorge}>
          <Block position={[0, -0.35, 0]} size={[72, 0.58, 72]} color="#4d535c" />
          <Water position={[0, -0.04, 0]} size={[2.2, 0.06, 34]} />

          {/* Left Blue Kingdom Castle Ramparts */}
          <Vox position={[-5.8, -0.025, -1.5]} size={[9.2, 0.04, 16]} kind="stoneBrick" />
          <Vox position={[-8.6, 3.1, -5.5]} size={[4.2, 6.2, 4.2]} kind="stoneBrick" />
          <Block position={[-8.6, 6.45, -5.5]} size={[4.5, 0.5, 4.5]} color="#2b78e4" />
          <Block position={[-6.5, 3.2, -5.5]} size={[0.16, 2.4, 1.1]} color="#2b78e4" />

          {/* Right Red Kingdom Castle Ramparts */}
          <Vox position={[5.8, -0.025, -1.5]} size={[9.2, 0.04, 16]} kind="sand" />
          <Vox position={[8.6, 3.1, -5.5]} size={[4.2, 6.2, 4.2]} kind="sand" />
          <Block position={[8.6, 6.45, -5.5]} size={[4.5, 0.5, 4.5]} color="#d94545" />
          <Block position={[6.5, 3.2, -5.5]} size={[0.16, 2.4, 1.1]} color="#d94545" />

          {[[-13, -11], [-8, -13], [-3, -14], [3, -14], [8, -13], [13, -11], [-14, 5], [14, 5]].map(([x, z], i) => (
            <Pine key={i} position={[x, 0, z]} height={5.8} />
          ))}
          <EmeraldStack position={[-5.8, 0, 2.5]} count={3} scale={0.75} />
          <EmeraldStack position={[5.8, 0, 2.5]} count={3} scale={0.75} />
        </group>
      </Zone>
    </group>
  );
}
