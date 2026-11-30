import { Dust, Glow, GodRay, LightPool } from "../../engine";
import {
  Block,
  Clouds,
  Hut,
  LampPost,
  PLACE,
  Pine,
  Stall,
  StoneBillboard,
  Torch,
  Tree,
  Vox,
  Zone,
} from "./kit";

/**
 * Rich 3-Zone Enclosed Carpet-Village World for "In This Town, Nobody Steps Off the Carpet":
 *  - `square`: Enclosed Cobblestone Village Plaza crisscrossed with Red Wool Carpet runners,
 *              Central Stone Sculk Well (with glowing deep cyan tendrils!), Snow-Block Trough,
 *              Village Bakery, cottages on all sides & lush forest horizon (ZERO empty green void!)
 *  - `school`: Cozy Village Schoolhouse & Wool-Sock Chicken Yard
 *  - `hill`: Village Gate Arch & Scenic Escape Hill flanked by pine forests
 */
export function World() {
  return (
    <group name="world">
      <Clouds y={16} span={130} />

      {/* ==================== ZONE 1: CARPET VILLAGE SQUARE ==================== */}
      <Zone name="square">
        <group position={PLACE.square}>
          <Block position={[0, -0.32, 0]} size={[82, 0.58, 82]} color="#5ea343" />
          {/* Warm cobblestone town plaza (top cleanly at -0.008) */}
          <Vox position={[0, -0.04, 0]} size={[18, 0.06, 20]} kind="cobble" />
          <Vox position={[0, -0.025, 0]} size={[11, 0.03, 13]} kind="stoneBrick" />

          {/* Iconic Red Wool Carpet Runners crisscrossing the cobblestone square! */}
          {/* Main North-South Red Wool Runner leading toward the Stone Well */}
          <Block position={[0, -0.004, 3.8]} size={[2.2, 0.012, 9.2]} color="#c92e2e" />
          <Block position={[-1.08, -0.003, 3.8]} size={[0.14, 0.012, 9.2]} color="#f5c638" />
          <Block position={[1.08, -0.003, 3.8]} size={[0.14, 0.012, 9.2]} color="#f5c638" />
          {/* East-West Cross Wool Runners */}
          <Block position={[-4.2, -0.004, 1.4]} size={[6.4, 0.012, 2.0]} color="#c92e2e" />
          <Block position={[4.2, -0.004, 1.4]} size={[6.4, 0.012, 2.0]} color="#c92e2e" />
          {/* Stepping-stone wool squares on the east bakery lane */}
          {[-2.4, -0.2, 2.0].map((z, i) => (
            <Block key={i} position={[3.6, -0.004, z]} size={[1.45, 0.012, 1.45]} color="#d63636" />
          ))}

          {/* CENTRAL STONE SCULK WELL (at z = -3.4, open front so Warden emergence reads unmistakably!) */}
          <group position={[0, 0, -3.4]}>
            <Vox position={[0, 0.45, -1.15]} size={[2.8, 0.9, 0.5]} kind="stoneBrick" />
            <Vox position={[-1.25, 0.45, 0]} size={[0.5, 0.9, 2.3]} kind="stoneBrick" />
            <Vox position={[1.25, 0.45, 0]} size={[0.5, 0.9, 2.3]} kind="stoneBrick" />
            <Vox position={[0, 0.45, 1.15]} size={[2.8, 0.9, 0.5]} kind="stoneBrick" />
            {/* Dark deep well abyss + glowing cyan sculk sensor tendrils inside! */}
            <Block position={[0, 0.12, 0]} size={[2.0, 0.24, 1.8]} color="#071014" />
            <Block position={[-0.45, 0.42, 0]} size={[0.16, 0.46, 0.16]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
            <Block position={[0.45, 0.48, -0.2]} size={[0.16, 0.54, 0.16]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
            <Block position={[0.05, 0.38, 0.35]} size={[0.14, 0.38, 0.14]} color="#25f0ff" emissive="#0ec4d9" emissiveIntensity={0.85} />
          </group>

          {/* OAK SNOW-BLOCK TROUGH beside the well (at [-4.6, 0, -2.9], plenty of front clearance!) */}
          <group position={[-4.6, 0, -2.9]}>
            <Block position={[0, 0.42, 0]} size={[2.2, 0.84, 1.4]} color="#6f4725" />
            <Block position={[-0.48, 0.92, 0]} size={[0.72, 0.65, 0.72]} color="#f4f8ff" />
            <Block position={[0.38, 0.92, 0.08]} size={[0.68, 0.6, 0.68]} color="#e8f1ff" />
            <Block position={[-0.05, 1.38, -0.05]} size={[0.55, 0.5, 0.55]} color="#ffffff" />
          </group>

          {/* VILLAGE BAKERY & ENCLOSING COTTAGES ON ALL SIDES (ZERO void!) */}
          <group position={[5.6, 0, -1.6]} rotation={[0, -Math.PI / 2, 0]}>
            <Stall position={[0, 0, 0]} />
          </group>
          <Hut at={[9.6, 0, -2.2]} w={5.0} h={4.0} d={5.2} roof="#a34034" />
          <Hut at={[-9.6, 0, -2.2]} w={5.0} h={4.0} d={5.2} roof="#356aa0" />
          <Hut at={[-9.8, 0, 5.4]} w={4.8} h={3.8} d={4.8} roof="#8a5a2c" />
          <Hut at={[9.8, 0, 5.4]} w={4.8} h={3.8} d={4.8} roof="#6b4b8a" />
          <Hut at={[0, 0, -10.8]} w={6.6} h={4.6} d={5.0} roof="#9c3f34" />
          <StoneBillboard position={[0, 4.7, -8.1]} text={"SILENT WOOL TOWN\nSTAY ON CARPET!"} width={4.4} height={1.15} bgColor="#2b1212" textColor="#ffd84d" />

          {/* Grounded LampPosts pulled clear of camera lanes */}
          <LampPost position={[-7.8, 0, -6.2]} />
          <LampPost position={[7.8, 0, -6.2]} />
          <LampPost position={[-7.8, 0, 8.8]} />
          <LampPost position={[7.8, 0, 8.8]} />

          {/* Dense Forest Ring around village */}
          {[[-14, -10], [-8, -14], [8, -14], [14, -10], [-15, 1], [15, 1], [-14, 11], [-7, 13], [7, 13], [14, 11]].map(([x, z], i) =>
            i % 2 === 0 ? <Tree key={i} position={[x, 0, z]} height={4.8} /> : <Pine key={i} position={[x, 0, z]} height={5.6} />,
          )}

          {/* Mandatory volumetric atmosphere: GodRay + LightPool + Glow + Dust */}
          <GodRay position={[0, 8.0, -3.4]} rotation={[0, 0, 0.16]} width={5.8} height={14} color="#fff2cc" opacity={0.07} />
          <LightPool position={[0, 0.03, 0]} width={16} depth={16} color="#fff4d2" opacity={0.14} />
          <Glow position={[0, 1.1, -3.4]} size={1.5} color="#38f5ff" opacity={0.16} />
          <Dust position={[0, 2.5, 0]} area={[16, 5.2, 16]} count={44} size={0.042} color="#e6fbff" opacity={0.44} seed={41} speed={0.19} />
        </group>
      </Zone>

      {/* ==================== ZONE 2: VILLAGE SCHOOLHOUSE & CHICKEN YARD ==================== */}
      <Zone name="school">
        <group position={PLACE.school}>
          <Block position={[0, -0.32, 0]} size={[74, 0.58, 74]} color="#5ea343" />
          <Vox position={[0, -0.04, 0]} size={[14, 0.06, 14]} kind="cobble" />
          <Block position={[0, -0.004, 1.0]} size={[2.4, 0.012, 10]} color="#c92e2e" />

          {/* Cozy Village Schoolhouse */}
          <Hut at={[0, 0, -7.2]} w={7.8} h={4.6} d={5.6} roof="#a34034" />
          <StoneBillboard position={[0, 3.6, -4.1]} text={"VILLAGE SCHOOL\nNO SNEEZING!"} width={3.8} height={1.1} bgColor="#193326" textColor="#ffe45e" />

          {/* Wooden Chicken Yard Fence */}
          <Block position={[-4.5, 0.45, 0]} size={[0.18, 0.9, 6.2]} color="#7a502d" />
          <Block position={[4.5, 0.45, 0]} size={[0.18, 0.9, 6.2]} color="#7a502d" />
          <LampPost position={[-6.2, 0, -3.5]} />
          <LampPost position={[6.2, 0, -3.5]} />
          {[[-10, -8], [10, -8], [-11, 2], [11, 2], [-9, 10], [9, 10]].map(([x, z], i) =>
            i % 2 === 0 ? <Tree key={i} position={[x, 0, z]} height={4.6} /> : <Pine key={i} position={[x, 0, z]} height={5.4} />,
          )}
        </group>
      </Zone>

      {/* ==================== ZONE 3: VILLAGE GATE & ESCAPE HILL ==================== */}
      <Zone name="hill">
        <group position={PLACE.hill}>
          <Block position={[0, -0.32, 0]} size={[78, 0.58, 78]} color="#55963c" />
          {/* Bare cobblestone road entering the Village Gate (loud for iron boots!) */}
          <Vox position={[0, -0.035, 0]} size={[5.2, 0.05, 24]} kind="cobble" />
          {/* Twin Stone Gate Towers & Timber Arch */}
          <Vox position={[-3.8, 2.5, -5.2]} size={[2.2, 5.0, 2.2]} kind="stoneBrick" />
          <Vox position={[3.8, 2.5, -5.2]} size={[2.2, 5.0, 2.2]} kind="stoneBrick" />
          <Block position={[0, 4.6, -5.2]} size={[9.6, 0.85, 1.4]} color="#5e3e22" />
          <Torch position={[-3.8, 5.1, -5.2]} />
          <Torch position={[3.8, 5.1, -5.2]} />
          {[[-9, -9], [9, -9], [-10, 0], [10, 0], [-9, 9], [9, 9], [-5, -13], [5, -13]].map(([x, z], i) =>
            i % 2 === 0 ? <Pine key={i} position={[x, 0, z]} height={5.8} /> : <Tree key={i} position={[x, 0, z]} height={4.8} />,
          )}
        </group>
      </Zone>
    </group>
  );
}
