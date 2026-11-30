import { Dust, Glow, GodRay, LightPool } from "../../engine";
import {
  Block,
  Clouds,
  Hut,
  LampPost,
  PLACE,
  Pine,
  StoneBillboard,
  Torch,
  Tree,
  Vox,
  Water,
  Zone,
} from "./kit";

/** Grounded Golden Powered Rail segment (oak sleepers + gleaming gold rails + redstone power stripe!). */
function GoldenRailSegment({ position, rotationY = 0, length = 2.0 }: { position: [number, number, number]; rotationY?: number; length?: number }) {
  return (
    <group position={position} rotation={[0, rotationY, 0]}>
      <Block position={[0, 0.02, 0]} size={[1.1, 0.04, length]} color="#6f4725" />
      <Block position={[-0.36, 0.06, 0]} size={[0.12, 0.06, length]} color="#ffd84d" emissive="#e0a818" emissiveIntensity={0.45} />
      <Block position={[0.36, 0.06, 0]} size={[0.12, 0.06, length]} color="#ffd84d" emissive="#e0a818" emissiveIntensity={0.45} />
      <Block position={[0, 0.05, 0]} size={[0.14, 0.04, length * 0.7]} color="#ff3b30" emissive="#e02018" emissiveIntensity={0.75} />
    </group>
  );
}

/**
 * Rich 5-Zone ServerLore World for "The Player Who Only Walked in Straight Lines":
 *  - `town`: Bright SMP Spawn Town with cobble crossroads, houses, spawn arch & dense woodland border
 *  - `forest`: Sunlit Oak Clearing & Stone Quarry Mine Tunnel
 *  - `bedroom`: Cozy sunlit IRL Bedroom with full walls, ceiling, window, poster & oak floor (ZERO void!)
 *  - `cabin`: Warm torch-lit Oak Cabin interior with timber ceiling & bookshelves (NEVER pitch-black!)
 *  - `rails`: Rolling Green Hills & Bridge lined with curved Golden Powered Rails & grounded LampPosts!
 */
export function World() {
  return (
    <group name="world">
      <Clouds y={16} span={130} />

      {/* ==================== ZONE 1: SUNLIT SMP SPAWN TOWN ==================== */}
      <Zone name="town">
        <group position={PLACE.town}>
          <Block position={[0, -0.32, 0]} size={[78, 0.58, 78]} color="#5ea343" />
          {/* Crisp 90-degree cobblestone SMP crossroads */}
          <Vox position={[0, -0.028, 0]} size={[4.2, 0.04, 24]} kind="cobble" />
          <Vox position={[0, -0.026, 0]} size={[22, 0.036, 4.2]} kind="cobble" />
          <Vox position={[0, -0.02, 0]} size={[5.6, 0.024, 5.6]} kind="stoneBrick" />

          {/* Spawn Welcome Arch North */}
          <Vox position={[-2.6, 2.2, -9.5]} size={[0.9, 4.4, 0.9]} kind="stoneBrick" />
          <Vox position={[2.6, 2.2, -9.5]} size={[0.9, 4.4, 0.9]} kind="stoneBrick" />
          <Block position={[0, 4.4, -9.5]} size={[6.6, 0.7, 1.1]} color="#4a311d" />
          <StoneBillboard position={[0, 4.45, -8.88]} text={"SURVIVAL SMP\nSPAWN SQUARE"} width={4.2} height={1.05} bgColor="#1b263b" textColor="#ffd84d" />

          {/* Cozy SMP Player Cottages & Grounded LampPosts (wide clear avenues for tracking shots!) */}
          <Hut at={[-10.4, 0, -5.2]} w={4.8} h={3.8} d={4.8} roof="#a34034" />
          <Hut at={[10.4, 0, -5.2]} w={4.8} h={3.8} d={4.8} roof="#356aa0" />
          <Hut at={[-10.6, 0, 5.2]} w={4.6} h={3.6} d={4.6} roof="#8a5a2c" />
          <Hut at={[10.6, 0, 5.2]} w={4.6} h={3.6} d={4.6} roof="#5b7c3b" />
          <LampPost position={[-7.2, 0, -5.6]} />
          <LampPost position={[7.2, 0, -5.6]} />
          <LampPost position={[-7.2, 0, 7.6]} />
          <LampPost position={[7.2, 0, 7.6]} />

          {[[-13, -10], [-7, -13], [0, -14], [7, -13], [13, -10], [-14, 0], [14, 0], [-13, 11], [-6, 13], [6, 13], [13, 11]].map(([x, z], i) =>
            i % 2 === 0 ? <Tree key={i} position={[x, 0, z]} height={4.6} /> : <Pine key={i} position={[x, 0, z]} height={5.2} />,
          )}

          {/* Mandatory volumetric atmosphere: GodRay + LightPool + Glow + Dust */}
          <GodRay position={[0, 8.0, -3.0]} rotation={[0, 0, 0.16]} width={6.0} height={14} color="#fff2cc" opacity={0.07} />
          <LightPool position={[0, 0.03, 0.4]} width={15} depth={15} color="#fff3d0" opacity={0.14} />
          <Glow position={[0, 3.6, -7.8]} size={1.4} color="#ffd84d" opacity={0.15} />
          <Dust position={[0, 2.6, 0]} area={[16, 5.2, 16]} count={44} size={0.042} color="#fff2c8" opacity={0.44} seed={23} speed={0.19} />
        </group>
      </Zone>

      {/* ==================== ZONE 2: OAK FOREST & STONE QUARRY ==================== */}
      <Zone name="forest">
        <group position={PLACE.forest}>
          <Block position={[0, -0.32, 0]} size={[76, 0.58, 76]} color="#53943a" />
          {/* Straight dirt & cobble forest trail */}
          <Vox position={[0, -0.028, 0]} size={[3.4, 0.04, 24]} kind="cobble" />
          {/* Left-side Stone Mine Quarry Facade for 2.mine (z = -8..+8 at x = +8) */}
          <Vox position={[11.5, 2.8, 0]} size={[5.2, 5.6, 14]} kind="stoneBrick" />
          <Block position={[8.85, 2.2, 0]} size={[0.2, 3.4, 4.4]} color="#252930" />
          <Torch position={[8.6, 2.4, -2.6]} />
          <Torch position={[8.6, 2.4, 2.6]} />
          {/* Dense Oak Woods surrounding the trail (leaving center clear for choppable tree!) */}
          {[[-5.5, -6], [-6.2, -1], [-5.2, 4], [-7.5, 9], [5.2, -7], [5.8, 6], [-10, -10], [0, -11], [9, -11], [-10, 10], [8, 11]].map(([x, z], i) =>
            i % 3 === 0 ? <Pine key={i} position={[x, 0, z]} height={5.6} /> : <Tree key={i} position={[x, 0, z]} height={4.6} />,
          )}
        </group>
      </Zone>

      {/* ==================== ZONE 3: WARM SUNLIT IRL BEDROOM ==================== */}
      <Zone name="bedroom">
        <group position={PLACE.bedroom}>
          {/* Warm oak wood bedroom floor (flush top at y=-0.01) */}
          <Vox position={[0, -0.06, -1.0]} size={[14, 0.1, 14]} kind="planks" />
          {/* Enclosed warm cream walls + real timber ceiling (deep back wall at z=-6.8 for interior front-shots!) */}
          <Block position={[0, 2.6, -6.8]} size={[14, 5.4, 0.35]} color="#f0dfc2" />
          <Block position={[-6.2, 2.6, -1.0]} size={[0.35, 5.4, 12.5]} color="#e6d2b0" />
          <Block position={[6.2, 2.6, -1.0]} size={[0.35, 5.4, 12.5]} color="#e6d2b0" />
          <Block position={[0, 5.2, -1.0]} size={[14, 0.35, 13]} color="#d8c3a2" />
          {/* Sunlit Window on Back Wall with golden-hour sky view */}
          <Block position={[2.6, 2.6, -6.58]} size={[2.6, 2.0, 0.1]} color="#5e3e22" />
          <Block position={[2.6, 2.6, -6.52]} size={[2.3, 1.72, 0.08]} color="#ffd580" emissive="#ffb84d" emissiveIntensity={0.6} />
          {/* Framed Minecraft Grass-Block Wall Poster */}
          <Block position={[-2.6, 2.75, -6.58]} size={[1.7, 1.35, 0.08]} color="#3a4556" />
          <Block position={[-2.6, 2.95, -6.52]} size={[1.45, 0.55, 0.05]} color="#5ea343" />
          <Block position={[-2.6, 2.5, -6.52]} size={[1.45, 0.45, 0.05]} color="#8b5a2b" />
          {/* Cozy Bed in left corner */}
          <Block position={[-4.2, 0.35, -4.4]} size={[2.1, 0.65, 3.0]} color="#c93b3b" />
          <Block position={[-4.2, 0.72, -5.4]} size={[1.8, 0.24, 0.7]} color="#f4f6fa" />
          {/* Warm bedside glow lamp */}
          <Block position={[-2.6, 0.55, -5.8]} size={[0.6, 1.1, 0.6]} color="#7a502d" />
          <Block position={[-2.6, 1.3, -5.8]} size={[0.42, 0.42, 0.42]} color="#ffe699" emissive="#ffcc55" emissiveIntensity={0.95} />
          <pointLight position={[0, 3.8, -0.5]} intensity={1.9} distance={16} color="#ffe7ba" />
        </group>
      </Zone>

      {/* ==================== ZONE 4: WARM TORCH-LIT OAK CABIN INTERIOR ==================== */}
      <Zone name="cabin">
        <group position={PLACE.cabin}>
          {/* Cozy warm oak plank floor */}
          <Vox position={[0, -0.06, 0]} size={[12, 0.1, 12]} kind="planks" />
          {/* Full log-and-plank cabin walls + REAL timber ceiling (NEVER pitch-black!) */}
          <Vox position={[0, 2.5, -4.6]} size={[11.6, 5.2, 0.45]} kind="planks" />
          <Vox position={[-5.2, 2.5, 0]} size={[0.45, 5.2, 10.2]} kind="planks" />
          <Vox position={[5.2, 2.5, 0]} size={[0.45, 5.2, 10.2]} kind="planks" />
          <Block position={[0, 5.0, 0]} size={[12, 0.4, 11]} color="#6f4725" />
          {/* Bookshelf & Crafting Table furnishing */}
          <Block position={[-3.2, 1.1, -3.9]} size={[1.9, 2.2, 0.8]} color="#7a502c" />
          <Block position={[-3.2, 1.5, -3.48]} size={[1.65, 0.42, 0.08]} color="#c94c38" />
          <Block position={[-3.2, 0.85, -3.48]} size={[1.65, 0.42, 0.08]} color="#3a7bd5" />
          <Block position={[3.2, 0.55, -3.8]} size={[1.1, 1.1, 1.1]} color="#9e6b3b" />
          {/* Warm glowing cabin torches + overhead warm interior light */}
          <Torch position={[-2.0, 2.2, -4.2]} />
          <Torch position={[2.0, 2.2, -4.2]} />
          <pointLight position={[0, 3.6, -0.5]} intensity={2.2} distance={16} color="#ffdfa3" />
        </group>
      </Zone>

      {/* ==================== ZONE 5: GOLDEN POWERED-RAIL VALLEY & BRIDGE ==================== */}
      <Zone name="rails">
        <group position={PLACE.rails}>
          <Block position={[0, -0.32, 0]} size={[84, 0.58, 84]} color="#5ea343" />
          {/* Sparkling blue creek running beneath the curved Golden Rail Bridge */}
          <Water position={[0, -0.06, -1.0]} size={[36, 0.05, 4.2]} />
          {/* Stonebrick Rail Bridge spanning the creek */}
          <Vox position={[0, -0.025, -1.0]} size={[4.2, 0.04, 7.6]} kind="stoneBrick" />

          {/* Leo's Cozy Cabin standing at the north end of the rail line */}
          <Hut at={[0, 0, -9.2]} w={5.6} h={4.0} d={5.2} roof="#8a5228" />

          {/* Gleaming Golden Powered Rails curving smoothly from Leo's cabin door across bridge into Spawn! */}
          <GoldenRailSegment position={[0, 0, -5.2]} length={2.2} />
          <GoldenRailSegment position={[0, 0, -3.0]} length={2.2} />
          <GoldenRailSegment position={[0, 0, -0.8]} length={2.2} />
          <GoldenRailSegment position={[0.45, 0, 1.3]} rotationY={0.28} length={2.3} />
          <GoldenRailSegment position={[1.35, 0, 3.3]} rotationY={0.48} length={2.3} />
          <GoldenRailSegment position={[2.65, 0, 5.1]} rotationY={0.62} length={2.4} />
          <GoldenRailSegment position={[4.25, 0, 6.7]} rotationY={0.72} length={2.4} />

          {/* Grounded Wooden Lantern Posts lining EVERY curve (clean clear sightlines, ZERO floating lanterns!) */}
          <LampPost position={[-4.8, 0, -5.0]} />
          <LampPost position={[4.8, 0, -5.0]} />
          <LampPost position={[-5.2, 0, 1.5]} />
          <LampPost position={[10.2, 0, 1.5]} />
          <LampPost position={[-5.2, 0, 6.2]} />
          <LampPost position={[10.2, 0, 6.2]} />

          {/* Scenic rolling hills & pine forest flanking the golden railway */}
          {[[-9, -10], [9, -10], [-11, -3], [11, -3], [-10, 5], [11, 5], [-8, 12], [9, 12]].map(([x, z], i) =>
            i % 2 === 0 ? <Tree key={i} position={[x, 0, z]} height={4.8} /> : <Pine key={i} position={[x, 0, z]} height={5.6} />,
          )}
        </group>
      </Zone>
    </group>
  );
}
