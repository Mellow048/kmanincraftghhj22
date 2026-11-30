import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";

/**
 * Pyramid Schemes, Explained Using Minecraft — v8 Explainer Short.
 * Literal 3D Gold-Block Pyramid rising 1 -> 5 -> 25 -> 125 -> 15,625 -> 6B and collapsing flat,
 * channel-distinct Felint & EliteLead Sterling cast, exact Frame-0 seamless loop, and full pictureCheck safety.
 */
export const film = defineFilm({
  id: "pyramid-schemes-explained-using-minecraft",
  title: "Pyramid Schemes, Explained Using Minecraft",
  topic: "explainer",
  pictureCheck: true,
  look: "overworld-day",
  post: { shaders: true },
  audio: { src: "audio/pyramid-schemes-explained-using-minecraft/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.72,
    motion: "on-beat",
    highlightWords: ["PYRAMID", "MINECRAFT", "FIFTY", "EMERALDS", "FELINT", "BILLION", "REAL", "PRODUCT"],
    dangerWords: ["LOSES", "ZERO", "CATCH", "COLLAPSES", "EIGHTY", "SCAMMERS", "LOSE"],
  },
  World,
  scenes: [scene1, scene2, scene3],
});
