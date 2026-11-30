import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";

/**
 * In This Town, Nobody Steps Off the Carpet
 *
 * Clumsy Leo wears Grandpa's wool-wrapped boots in a village where everyone hops across red wool rugs
 * to avoid waking the blind giant inside the well — until four iron-booted raiders stomp into town,
 * Leo pelts snowballs onto their helmets so the giant chases them away, and the giant gently returns
 * Leo's childhood wooden sword and three diamonds.
 */
export const film = defineFilm({
  id: "in-this-town-nobody-steps-off-the-carpet",
  title: "In This Town, Nobody Steps Off the Carpet",
  topic: "in-this-town",
  pictureCheck: true,
  cut: "short",
  look: "overworld-day",
  post: { shaders: "vibrant-day" },
  audio: { src: "audio/in-this-town-nobody-steps-off-the-carpet/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.67,
    motion: "on-beat",
    highlightWords: ["CARPET", "WOOL", "BOOTS", "SNOWBALL", "SNOWBALLS", "DIAMONDS", "GUARDIAN", "SUBSCRIBE"],
    dangerWords: ["LAVA", "MONSTER", "RAIDERS", "SHRIEKS", "BLIND", "CLANG", "ROAR"],
  },
  World,
  scenes: [scene1, scene2, scene3],
});
