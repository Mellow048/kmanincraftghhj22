import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";

export const film = defineFilm({
  id: "the-player-who-only-walked-in-straight-lines",
  title: "The Player Who Only Walked in Straight Lines",
  topic: "server-lore",
  pictureCheck: true,
  look: "overworld-day",
  post: { shaders: "vibrant-day" },
  audio: { src: "audio/the-player-who-only-walked-in-straight-lines/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.67,
    motion: "on-beat",
    highlightWords: ["STRAIGHT", "TRUTH", "CAST", "ONE", "GOLD", "RAILS", "MINECART", "DIAMOND", "SUBSCRIBE"],
    dangerWords: ["FROZE", "ROBOT", "BULLIES", "LAVA", "FELL", "LOST", "SLOW"],
  },
  World,
  scenes: [scene1, scene2, scene3],
});
