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
 * Pillars:
 *   1. 7-beat wholesome SMP mystery -> IRL secret reveal -> Owner (!) rally -> Minecraft fix -> story CTA.
 *   2. 3D world-space SMP UI (`ServerPlayer` nametags, `ServerChatBox`, `Clock3AM`).
 *   3. Two-track Up soundtrack switching per mood section via `Topics/ServerLore/SOUND.md`:
 *      `up_happy.m4a` (trimmed cleanly past 0:01 -> 0:02+, boosted) & `up_sad.m4a` (boosted).
 */
export const film = defineFilm({
  id: "the-player-who-left-a-pickaxe-in-every-chest",
  title: "The Player Who Left a Pickaxe in Every Chest",
  topic: "server-lore",
  pictureCheck: true,
  look: "overworld-golden",
  post: { shaders: true },
  audio: timing.estimated ? undefined : { src: "audio/the-player-who-left-a-pickaxe-in-every-chest/mix.mp3" },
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
