import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";

/**
 * The Player Who Only Bought Name Tags — v8 ServerLore Short.
 * Modeled on the 9k ServerLore reference (buried-himself-every-ten-minutes):
 * 6 grounded SMP/IRL zones (ZERO ScoreboardWall), up_happy.m4a + up_sad.m4a music arc
 * with dramatic signed-book silence, and full pictureCheck safety.
 */
export const film = defineFilm({
  id: "the-player-who-only-bought-name-tags",
  title: "The Player Who Only Bought Name Tags",
  topic: "server-lore",
  pictureCheck: true,
  look: "overworld-day",
  post: { shaders: true },
  audio: { src: "audio/the-player-who-only-bought-name-tags/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.72,
    motion: "on-beat",
    highlightWords: ["OWEN", "TAGS", "GRANDPA", "STAY", "FOREVER", "ZERO", "HEARTS", "SUBSCRIBE"],
    dangerWords: ["MOCKED", "BULLY", "CHOPPED", "DESPAWN", "LEFT", "GOODBYE", "GOODBYES", "LOSING"],
  },
  World,
  scenes: [scene1, scene2, scene3],
});
