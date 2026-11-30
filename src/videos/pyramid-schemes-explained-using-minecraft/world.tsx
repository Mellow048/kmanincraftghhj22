import type React from "react";
import {
  Block,
  Clouds,
  Dust,
  Glow,
  GodRay,
  Hut,
  LampPost,
  LightPool,
  PLACE,
  Poppy,
  SolidBox,
  Torch,
  Tree,
  Vox,
  Zone,
  on,
  plankTex,
  useActiveShot,
} from "./kit";

/**
 * 4-Zone Crisp Explainer World (FLUSH y=0.0 Floors, High Brightness, Zero Z-Fighting!):
 *   1. `plaza`     — Sunlit Spawn Plaza where Sterling opens his Gold Recruitment Booth & literal 3D Gold Pyramid rises/collapses!
 *   2. `overhead`  — High-contrast Quartz & Emerald Math Arena for aerial exponential scaling (1 -> 5 -> 25 -> 125 -> 15,625 -> 6B)!
 *   3. `vault`     — Split Zero-Value Workshop (empty forge & bakery chests) + Sterling's Secret Gold Vault!
 *   4. `checklist` — Clean Bright Explainer Stage for the Minecraft Inventory Red-Flags Checklist & Real-Shop Contrast!
 */
export const World: React.FC = () => {
  const active = useActiveShot();
  const look = active?.shot.look ?? "overworld-day";
  const night = look === "overworld-night" || look === "lantern-night";

  return (
    <group>
      {/* ---- ZONE 1: Sunlit Spawn Plaza & Gold Booth Courtyard ---- */}
      <Zone name="plaza">
        <Vox kind="grass" position={on(PLACE.plaza, 0, -0.18, 0)} size={[72, 0.3, 72]} />
        <Vox kind="cobble" position={on(PLACE.plaza, 0, -0.015, 0.5)} size={[16.0, 0.03, 22.0]} />
        <Hut at={on(PLACE.plaza, -11.5, 0, -5.0)} w={5.2} d={5.0} h={3.2} roof="#a64436" turn={Math.PI / 2} lit={night} />
        <Hut at={on(PLACE.plaza, 11.5, 0, -5.0)} w={5.2} d={5.0} h={3.2} roof="#3d6fa8" turn={-Math.PI / 2} lit={night} />
        <LampPost position={on(PLACE.plaza, -6.5, 0, 2.5)} seed={1} />
        <LampPost position={on(PLACE.plaza, 6.5, 0, 2.5)} seed={2} />
        <Tree position={on(PLACE.plaza, -12.5, 0, -13.0)} height={5.6} />
        <Tree position={on(PLACE.plaza, 12.5, 0, -13.0)} height={5.5} />
        <Tree position={on(PLACE.plaza, 0, 0, -16.5)} height={6.0} />
        <Poppy position={on(PLACE.plaza, -6.8, 0, -2.5)} />
        <Poppy position={on(PLACE.plaza, 6.8, 0, -2.5)} />
        <Clouds y={48} center={PLACE.plaza} />
        <GodRay position={on(PLACE.plaza, 0, 8.5, -3)} rotation={[0, 0, 0.16]} width={6.2} height={15} color="#fff6d6" opacity={0.09} />
        <Dust position={on(PLACE.plaza, 0, 2.4, 0)} area={[16, 4.5, 18]} count={40} size={0.038} color="#fff9d8" opacity={0.44} seed={17} speed={0.18} />
        <pointLight position={on(PLACE.plaza, 0, 6.5, 3.0)} color="#fff4d8" intensity={5.0} distance={26} decay={1.5} />
      </Zone>

      {/* ---- ZONE 2: Clean Quartz & Emerald Math Arena (Aerial Scaling 1 -> 5 -> 25 -> 125 -> 6B!) ---- */}
      <Zone name="overhead">
        <Vox kind="grass" position={on(PLACE.overhead, 0, -0.18, 0)} size={[72, 0.3, 72]} />
        {/* Smooth crisp bright quartz courtyard with emerald borders (top flush at y=0.0!) */}
        <Block position={on(PLACE.overhead, 0, -0.015, 0)} size={[18.0, 0.03, 18.0]} color="#e8eef2" />
        <Block position={on(PLACE.overhead, 0, -0.012, -9.2)} size={[19.0, 0.024, 0.5]} color="#2cc965" />
        <Block position={on(PLACE.overhead, 0, -0.012, 9.2)} size={[19.0, 0.024, 0.5]} color="#2cc965" />
        <Block position={on(PLACE.overhead, -9.2, -0.012, 0)} size={[0.5, 0.024, 18.0]} color="#2cc965" />
        <Block position={on(PLACE.overhead, 9.2, -0.012, 0)} size={[0.5, 0.024, 18.0]} color="#2cc965" />
        <Tree position={on(PLACE.overhead, -12.0, 0, -11.0)} height={5.4} />
        <Tree position={on(PLACE.overhead, 12.0, 0, -11.0)} height={5.4} />
        <Clouds y={50} center={PLACE.overhead} />
        <Dust position={on(PLACE.overhead, 0, 3.0, 0)} area={[16, 5, 16]} count={36} size={0.04} color="#a8ffd0" opacity={0.44} seed={29} speed={0.16} />
        <pointLight position={on(PLACE.overhead, 0, 8.0, 2.0)} color="#fff8e0" intensity={5.5} distance={28} decay={1.5} />
      </Zone>

      {/* ---- ZONE 3: Zero-Value Workshop & Sterling's Gold Vault ---- */}
      <Zone name="vault">
        <Block position={on(PLACE.vault, 0, -0.15, 0.5)} size={[18.0, 0.3, 14.0]} map={plankTex("#8c653d", [6, 5])} />
        <Vox kind="stoneBrick" position={on(PLACE.vault, 0, 3.0, -4.4)} size={[18.0, 6.0, 0.4]} />
        <SolidBox name="vault-back-wall" position={on(PLACE.vault, 0, 3.0, -4.4)} size={[18.0, 6.0, 0.5]} />
        <Torch position={on(PLACE.vault, -4.2, 2.3, -4.0)} light={4.5} seed={3} />
        <Torch position={on(PLACE.vault, 4.2, 2.3, -4.0)} light={4.5} seed={5} />
        <Glow position={on(PLACE.vault, 0, 2.2, -1.5)} size={2.6} color="#ffdf7a" opacity={0.26} />
        <LightPool position={on(PLACE.vault, 0, 0.04, 0)} width={8.0} depth={7.0} color="#ffe8a8" opacity={0.16} />
        <Dust position={on(PLACE.vault, 0, 2.0, 0)} area={[9.0, 3.5, 8.0]} count={34} size={0.036} color="#fff0c0" opacity={0.44} seed={43} speed={0.16} />
        <pointLight position={on(PLACE.vault, 0, 3.8, 2.0)} color="#ffe8b0" intensity={8.5} distance={18} decay={1.6} />
      </Zone>

      {/* ---- ZONE 4: Bright Explainer Checklist & Real-Shop Contrast Plaza ---- */}
      <Zone name="checklist">
        <Vox kind="grass" position={on(PLACE.checklist, 0, -0.18, 0)} size={[70, 0.3, 70]} />
        <Vox kind="cobble" position={on(PLACE.checklist, 0, -0.015, 0.5)} size={[14.0, 0.03, 18.0]} />
        <Hut at={on(PLACE.checklist, -10.5, 0, -5.5)} w={5.0} d={4.8} h={3.2} roof="#557d3e" turn={Math.PI / 2} />
        <Hut at={on(PLACE.checklist, 10.5, 0, -5.5)} w={5.0} d={4.8} h={3.2} roof="#b55d35" turn={-Math.PI / 2} />
        <Tree position={on(PLACE.checklist, -11.5, 0, -12.5)} height={5.6} />
        <Tree position={on(PLACE.checklist, 11.5, 0, -12.5)} height={5.6} />
        <LampPost position={on(PLACE.checklist, -5.2, 0, -1.5)} seed={8} />
        <LampPost position={on(PLACE.checklist, 5.2, 0, -1.5)} seed={9} />
        <Clouds y={48} center={PLACE.checklist} />
        <GodRay position={on(PLACE.checklist, 0, 8.5, -3)} rotation={[0, 0, 0.14]} width={6.2} height={15} color="#fff5d4" opacity={0.08} />
        <Dust position={on(PLACE.checklist, 0, 2.4, 0)} area={[16, 4.5, 16]} count={38} size={0.038} color="#fffbe2" opacity={0.44} seed={67} speed={0.16} />
        <pointLight position={on(PLACE.checklist, 0, 6.2, 2.5)} color="#fff3d4" intensity={5.0} distance={24} decay={1.5} />
      </Zone>
    </group>
  );
};
