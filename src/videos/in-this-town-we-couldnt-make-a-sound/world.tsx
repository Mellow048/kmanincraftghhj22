import type React from "react";
import { Block, Dust, Glow, GodRay, LightPool, Vox, Zone } from "../../engine";
import type { Vec3 } from "../../engine";
import { ledgeMark } from "./kit";

const Lantern = ({ at }: { at: Vec3 }) => (
  <group position={at}>
    <Vox kind="stoneBrick" size={[0.32, 0.38, 0.32]} tint="#59454a" />
    <Block size={[0.24, 0.24, 0.35]} color="#ffd284" emissive="#ffad61" emissiveIntensity={1.1} />
    <Block size={[0.36, 0.24, 0.24]} color="#ffd284" emissive="#ffad61" emissiveIntensity={1.1} />
  </group>
);

const Pilaster = ({ at, ruined = false }: { at: Vec3; ruined?: boolean }) => (
  <group position={at}>
    <Vox kind="stoneBrick" size={[1.08, 0.44, 1.05]} position={[0, 0.22, 0]} tint="#454352" />
    <Vox kind="stoneBrick" size={[0.75, ruined ? 2.55 : 4.7, 0.82]} position={[0, ruined ? 1.53 : 2.74, 0]} tint="#494959" />
    <Vox kind="basalt" size={[0.84, 0.22, 0.88]} position={[0, 2.48, 0]} tint="#30333d" />
    {!ruined && <Vox kind="stoneBrick" size={[1.04, 0.35, 1.03]} position={[0, 5.17, 0]} tint="#3d4550" />}
  </group>
);

const Stall = ({ at, cloth }: { at: Vec3; cloth: string }) => (
  <group position={at}>
    <Vox kind="planks" size={[2, 0.2, 0.95]} position={[0, 1.07, 0]} tint="#826047" />
    <Vox kind="darkPlanks" size={[1.75, 0.88, 0.76]} position={[0, 0.54, -0.02]} />
    {[-0.9, 0.9].map((x) => (
      <Vox key={x} kind="log" size={[0.16, 2.83, 0.17]} position={[x, 1.41, -0.35]} tint="#5a4c47" />
    ))}
    {[-0.81, -0.49, -0.17, 0.15, 0.47, 0.79].map((x, i) => (
      <Vox
        key={x}
        kind="wool"
        size={[0.31, 0.12, 1.21]}
        position={[x, 2.72, -0.05]}
        tint={i % 2 ? cloth : "#c8aa83"}
        rotation={[0.13, 0, 0]}
        tile={0.55}
      />
    ))}
    <Vox kind="planks" size={[0.4, 0.34, 0.44]} position={[0.58, 1.34, -0.06]} tint="#b98754" />
    <Lantern at={[-0.85, 2.27, -0.2]} />
  </group>
);

export const World: React.FC = () => (
  <>
    <Zone name="market">
      <Vox kind="stoneBrick" position={[0, -0.25, -3.5]} size={[26, 0.5, 26]} tint="#49464d" />
      {Array.from({ length: 13 }, (_, i) => (
        <Vox
          key={i}
          kind="wool"
          tile={0.7}
          position={[-0.18 + (i % 2) * 0.03, 0.018, 5.7 - i * 0.89]}
          size={[2.92, 0.04, 0.88]}
          tint={["#7e775f", "#89795e", "#807860"][i % 3]}
        />
      ))}
      <Vox kind="basalt" position={[0, 6, -10.3]} size={[36, 12, 2]} tint="#242c39" tile={1.5} />
      <Vox kind="basalt" position={[-10.5, 6, -2]} size={[2, 12, 22]} tint="#303744" tile={1.5} />
      <Vox kind="basalt" position={[11.5, 6, -3]} size={[2, 12, 24]} tint="#29313e" tile={1.5} />
      {[
        [-4, 0, -7],
        [4, 0, -7],
        [-4.5, 0, -0.8],
        [5.3, 0, -0.8],
        [-7, 0, -4],
        [7.3, 0, -5],
      ].map((at, i) => (
        <Pilaster key={i} at={at as Vec3} ruined={i === 2 || i === 5} />
      ))}
      <Vox kind="stoneBrick" position={[0, 5.39, -7]} size={[9.2, 0.48, 0.83]} tint="#424652" />
      <Vox kind="basalt" position={[0, 4.97, -7.08]} size={[7.7, 0.24, 0.64]} tint="#39444d" />
      <Stall at={[-2.85, 0, -2.8]} cloth="#a76054" />
      <Stall at={[3.2, 0, -3.18]} cloth="#467c76" />
      <Lantern at={[-3.93, 1.87, -6.53]} />
      <Lantern at={[4.02, 1.87, -6.53]} />
      {Array.from({ length: 33 }, (_, i) => {
        const x = (i % 2 ? -1 : 1) * (2.24 + ((i * 7) % 19) * 0.36);
        const z = -9.18 + ((i * 11) % 37) * 0.32;
        const width = 0.3 + (i % 4) * 0.13;
        return (
          <group key={i} position={[x, 0.009, z]}>
            <Vox kind="basalt" size={[width, 0.052, width * 1.37]} tint={i % 4 ? "#244650" : "#243e47"} rotationY={i * 0.6} />
            <Block position={[0.08, 0.031, -0.04]} size={[0.07 + (i % 3) * 0.038, 0.012, 0.076]} color="#57c5b6" emissive="#27adb9" emissiveIntensity={0.38} />
          </group>
        );
      })}
      <Vox kind="stoneBrick" tint="#455360" position={[0.82, 0.105, -6.3]} size={[0.75, 0.2, 0.64]} />
      <Vox kind="stoneBrick" tint="#454b5e" position={[-1.25, 0.36, -6.38]} size={[0.53, 0.72, 0.63]} />
      <Vox kind="stoneBrick" tint="#62606a" position={[1.67, 1.45, -6.61]} size={[0.65, 2.9, 0.67]} />
      <Vox kind="stoneBrick" tint="#525765" position={[-1.71, 1.6, -6.63]} size={[0.68, 3.2, 0.78]} />
      <Vox kind="stoneBrick" tint="#4f5360" position={[-0.02, 3.24, -6.63]} size={[4, 0.29, 0.81]} />
      <Lantern at={[1.63, 2.23, -6.18]} />
      <directionalLight position={[-2.6, 5, 4.8]} color="#f4dfbc" intensity={0.75} />
      <pointLight position={[0.35, 3.05, 0.85]} color="#ffd3a0" intensity={22} distance={8} />
      <pointLight position={[0.1, 2.06, -4.41]} color="#d9b997" intensity={16} distance={7} />
      <pointLight position={[-1.8, 2.2, 2.78]} color="#ffcc91" intensity={30} distance={8} />
      <pointLight position={[2.25, 2.6, -1.65]} color="#87b2b0" intensity={12} distance={7} />
      <pointLight position={[-2.8, 2.0, -6.3]} color="#ffc17b" intensity={42} distance={9} />
      <LightPool position={[-2.85, 0.038, -2.3]} width={2.5} depth={3} color="#f8b16f" opacity={0.08} />
      <Glow position={[4.02, 1.87, -6.53]} size={0.46} color="#ffc076" opacity={0.12} />
      <GodRay position={[4.7, 3, -8.8]} width={4} height={7} color="#5ad6c8" opacity={0.015} />
      <Dust position={[0, 2.4, -5.8]} area={[12, 5, 6]} color="#6cb1ae" size={0.027} count={22} opacity={0.45} />
    </Zone>

    <Zone name="bridge">
      <Vox kind="basalt" position={[0, -5.6, -3.4]} size={[30, 0.65, 27]} tint="#273039" tile={1.2} />
      <Vox kind="basalt" position={[-8.8, 2, -5.2]} size={[4, 13, 17]} tint="#35424a" tile={1.6} />
      <Vox kind="basalt" position={[8.4, 3, -4.6]} size={[3, 14, 18]} tint="#343b4b" tile={1.6} />
      <Vox kind="stoneBrick" position={[0, -1.04, 2.33]} size={[5.8, 2.06, 4.24]} tint="#565967" tile={0.92} />
      <Vox kind="stoneBrick" position={[0, -1.05, -4.32]} size={[6.5, 2.08, 5.24]} tint="#5b5d6c" tile={0.92} />
      <Vox kind="stoneBrick" position={[0.37, -0.22, 0.06]} size={[1.03, 0.43, 0.4]} tint="#565e69" />
      <Vox kind="stoneBrick" position={[0.36, -0.22, -1.56]} size={[1.24, 0.43, 0.27]} tint="#565e69" />
      <Vox kind="stoneBrick" position={[ledgeMark[0], -0.915, ledgeMark[2]]} size={[0.86, 0.39, 0.78]} tint="#8b8b8a" tile={0.75} />
      <Vox kind="stoneBrick" position={[ledgeMark[0], -2.16, 0.08]} size={[0.43, 2.29, 0.43]} tint="#4d5863" />
      {[0.3, -0.04, -0.4, -0.79, -1.19, -1.55].map((z, i) => (
        <group key={z} position={[1.52 + (i === 2 ? 0.09 : 0), 0, z]}>
          <Vox kind="stoneBrick" position={[0, -0.16, 0]} size={[0.63, 0.31, 0.36]} tint="#636673" />
          {i !== 2 && <Vox kind="wool" position={[0, 0.012, 0]} size={[0.58, 0.034, 0.34]} tint={i % 2 ? "#796e76" : "#a38371"} tile={0.51} />}
        </group>
      ))}
      <Vox kind="wool" position={[0.54, 0.012, -3.12]} size={[1.02, 0.04, 0.96]} tint="#bc9777" tile={0.58} />
      <Vox kind="wool" position={[0.23, 0.014, 1.47]} size={[3.15, 0.04, 1.7]} tint="#a18273" tile={0.7} />
      <Vox kind="wool" position={[1.5, 0.014, -2.36]} size={[0.64, 0.04, 1.3]} tint="#968075" tile={0.66} />
      <Vox kind="darkPlanks" position={[-4.8, -0.24, -2.4]} size={[1.14, 0.48, 10.2]} tint="#6a5c52" tile={0.8} />
      {[1.28, -3.36].map((z) => (
        <Vox key={z} kind="darkPlanks" position={[-3.85, -0.24, z]} size={[2.5, 0.48, 1.29]} tint="#786652" tile={0.8} />
      ))}
      {[-6, -5.6, -4.6, -3.3, -1.8, -0.3, 1.29, 2.2].map((z) => (
        <Vox key={z} kind="log" position={[-5.42, 0.36, z]} size={[0.17, 1.21, 0.17]} tint="#66574e" />
      ))}
      {[-3.4, 3.45].map((x, i) => (
        <group key={x} position={[x, 0, -6.06 + i * 0.56]}>
          <Pilaster at={[0, 0, 0]} ruined />
          <Lantern at={[0, 1.8, 0.48]} />
        </group>
      ))}
      {[
        [-2.3, 0, -5.2],
        [1.9, 0, -4.9],
        [-2.6, 0, 1.7],
        [2.55, 0, 1.8],
        [-3.1, -4.2, -0.6],
        [3.1, -3, -0.8],
      ].map((a, i) => (
        <group key={i} position={a as Vec3}>
          <Vox kind="basalt" size={[0.53, 0.31 + i * 0.09, 0.48]} tint="#31515b" />
          <Block position={[0, 0.18 + i * 0.035, 0.08]} size={[0.115, 0.115, 0.12]} color="#538a89" emissive="#48aaa8" emissiveIntensity={0.45} />
        </group>
      ))}
      <directionalLight position={[2.5, 7, 3]} color="#f8d6b6" intensity={0.9} />
      <pointLight position={[1.4, 2.8, -3.6]} color="#ffd8ac" intensity={31} distance={8} />
      <pointLight position={[-1.2, 2.5, 1.45]} color="#b2deee" intensity={28} distance={8} />
      <pointLight position={[-2.8, -0.75, -1.4]} color="#9ae6db" intensity={20} distance={6} />
      <Dust position={[0, 0.6, -2]} area={[11, 5, 10]} color="#8fdfc4" count={20} size={0.018} opacity={0.4} />
    </Zone>

    <Zone name="room">
      <Vox kind="darkPlanks" position={[0, -0.25, -0.65]} size={[9, 0.5, 8.6]} tint="#775747" tile={0.71} />
      <Vox kind="planks" position={[0, 2.28, -3.11]} size={[7.6, 4.55, 0.3]} tint="#9a6850" tile={0.78} />
      {Array.from({ length: 21 }, (_, i) => (
        <Vox
          key={i}
          kind="wool"
          position={[((i % 7) - 3) * 0.77, 0.44 + Math.floor(i / 7) * 0.76, -2.91]}
          size={[0.75, 0.74, 0.29]}
          tint={["#754b59", "#a66355", "#a87866", "#865965", "#906e7d", "#718184", "#5d7578"][(i * 5 + Math.floor(i / 7)) % 7]}
          tile={0.57}
        />
      ))}
      <Vox kind="wool" position={[0, 0.018, -0.63]} size={[5.2, 0.047, 3.85]} tint="#b79386" tile={0.78} />
      <Vox kind="wool" position={[0, 0.044, -0.63]} size={[3.9, 0.022, 2.8]} tint="#8e717b" tile={0.55} />
      {[-3.15, 3.15].map((x) => (
        <group key={x}>
          <Vox kind="log" position={[x, 1.88, -2.8]} size={[0.25, 3.76, 0.33]} tint="#88634b" />
          <Lantern at={[x, 2.54, -2.52]} />
        </group>
      ))}
      <Vox kind="planks" position={[0.38, 0.265, -0.72]} size={[0.91, 0.53, 0.82]} tint="#aa7b5a" tile={0.52} />
      {[
        [-1.16, 0, -1.1],
        [1.23, 0, -1.53],
        [-1.58, 0, 0.63],
      ].map((a, i) => (
        <group key={i} position={a as Vec3} rotation={[0, i === 1 ? -0.35 : 0.2, 0]}>
          <Vox kind="planks" position={[0, 0.25, 0]} size={[0.75, 0.45, 0.73]} tint="#956954" tile={0.59} />
          <Vox kind="wool" position={[0, 0.51, 0]} size={[0.75, 0.145, 0.72]} tint={["#dc9b7a", "#87a7a0", "#be8991"][i]} tile={0.47} />
        </group>
      ))}
      <directionalLight position={[2, 4, 5]} color="#ffe3cb" intensity={0.9} />
      <pointLight position={[1.45, 2.25, -0.2]} color="#ffbe82" intensity={32} distance={7} />
      <pointLight position={[-2.32, 2.77, -2.2]} color="#ffc79b" intensity={35} distance={6} />
    </Zone>
  </>
);
