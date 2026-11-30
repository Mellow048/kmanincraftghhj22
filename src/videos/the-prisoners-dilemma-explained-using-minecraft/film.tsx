import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";

export const film = defineFilm({
  id: "the-prisoners-dilemma-explained-using-minecraft",
  title: "The Prisoner's Dilemma, Explained Using Minecraft",
  topic: "explainer",
  pictureCheck: true,
  look: "overworld-day",
  post: { shaders: "vibrant-day" },
  audio: { src: "audio/the-prisoners-dilemma-explained-using-minecraft/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.7,
    motion: "on-beat",
    highlightWords: ["GREEN", "FREE", "ZERO", "EMERALDS", "TRUST", "FORGIVE", "SMARTEST"],
    dangerWords: ["BETRAY", "RED", "SNITCHES", "TEN", "FIVE", "TRAP", "DILEMMA", "WAR"],
  },
  World,
  scenes: [scene1, scene2, scene3],
});
