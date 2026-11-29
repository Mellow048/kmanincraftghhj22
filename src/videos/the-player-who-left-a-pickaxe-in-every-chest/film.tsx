import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";

/**
 * The Player Who Left a Pickaxe in Every Chest
 *
 * A SERVER LORE FILM (Topics/ServerLore):
 * Read Topics/ServerLore/README.md + docs/VIRAL-DIRECTION-MANUAL.md before expanding scenes.
 *
 * Owner-directed rewrite: stay in the SMP from opening to payoff. One continuous score;
 * the reason for the spare pickaxes reads through the mine action, not a desktop cutaway.
 */
export const film = defineFilm({
  id: "the-player-who-left-a-pickaxe-in-every-chest",
  title: "The Player Who Left a Pickaxe in Every Chest",
  topic: "server-lore",
  pictureCheck: true,
  look: "overworld-golden",
  post: { shaders: true },
  audio: { src: "audio/the-player-who-left-a-pickaxe-in-every-chest/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.72,
    motion: "on-beat",
    highlightWords: ["OWNER", "HEART", "THREE", "LIGHT", "FRIEND", "SUBSCRIBE"],
    dangerWords: ["GRIEFER", "WORST", "LAVA", "GONE", "EMPTY", "QUIT"],
  },
  World,
  scenes: [scene1],
});
