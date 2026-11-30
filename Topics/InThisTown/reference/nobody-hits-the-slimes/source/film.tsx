import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";

/**
 * In This Town, Nobody Hits The Slimes — v8 InThisTown Short.
 * Bright daylight Frame-1 slime hook, 100% vanilla Minecraft slime-splitting & zero-damage tiny slime twist,
 * 3 distinct grounded zones, and full pictureCheck frame safety.
 */
export const film = defineFilm({
  id: "in-this-town-nobody-hits-the-slimes",
  title: "In This Town, Nobody Hits The Slimes",
  topic: "in-this-town",
  cut: "short",
  pictureCheck: true,
  look: "overworld-day",
  post: { shaders: true },
  audio: { src: "audio/in-this-town-nobody-hits-the-slimes/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.72,
    motion: "on-beat",
    highlightWords: ["SLIME", "SLIMES", "TINY", "ZERO", "SWORD", "EIGHT", "CARROT", "SUBSCRIBE"],
    dangerWords: ["GIANT", "BLOCKED", "FLAMES", "FIRE", "DROP", "WORSE", "STOP"],
  },
  World,
  scenes: [scene1, scene2, scene3],
});
