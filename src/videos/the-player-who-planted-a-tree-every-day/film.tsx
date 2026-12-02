import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";
import { scene4 } from "./scene4";
import { scene5 } from "./scene5";

/** Finn's daily promise turns a grey spawn into a grove planted by the whole server. */
export const film = defineFilm({
  id: "the-player-who-planted-a-tree-every-day",
  title: "The Player Who Planted a Tree Every Day",
  topic: "server-lore",
  pictureCheck: true,
  audio: { src: "audio/the-player-who-planted-a-tree-every-day/mix.mp3" },
  look: "overworld-day",
  post: { shaders: "vibrant-day" },
  captions: {
    words: timing.words,
    y: 0.72,
    motion: "on-beat",
    highlightWords: ["FINN", "TREE", "TREES", "BOOK", "PAGES", "OWNER", "EVERYONE", "FOREST", "GROVE", "SUBSCRIBE"],
    dangerWords: ["GONE", "FARMING", "GRIEFING", "BURNED", "BROKE", "FINE", "NOTHING"],
  },
  World,
  scenes: [scene1, scene2, scene3, scene4, scene5],
});
