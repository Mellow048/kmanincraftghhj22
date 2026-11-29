import { defineFilm } from "../../engine";
import { timing } from "./kit";
import { World } from "./world";
import { scene1 } from "./scene1";
import { scene2 } from "./scene2";
import { scene3 } from "./scene3";
import { scene4 } from "./scene4";
import { scene5 } from "./scene5";
import { scene6 } from "./scene6";

/**
 * Compound Interest, Explained Using Minecraft
 *
 * REMASTERED EXPLAINER FILM (Topics/Explainer):
 *   Frame-0 climax (Felint + DAY 1 + one emerald) -> 8 beats -> seamless
 *   "...and that's" loop back into Frame 0.
 * Cast: CitizenLead Felint (everyday saver) vs EliteLead Sterling (variant="pres",
 * flashy spender) — NEVER InThisTown Hero/Villager. Explainer props:
 * FloatingItemPyramid, CompareChestPair, BarChart, Balance, OrbitingItemRing, Bar.
 * Voice: `en-US-GuyNeural` +10% (docs/VOICE-AND-TTS.md), synthesized & mixed on
 * GitHub Actions (`.github/workflows/tts.yml`, voice en-US-GuyNeural, rate +10%).
 */
export const film = defineFilm({
  id: "compound-interest-explained-using-minecraft",
  title: "Compound Interest Explained Using Minecraft",
  topic: "explainer",
  look: "overworld-day",
  post: { shaders: true },
  // audio track synthesized on GitHub Actions (en-US-GuyNeural +10%):
  // audio: { src: "audio/compound-interest-explained-using-minecraft/mix.mp3" },
  captions: {
    words: timing.words,
    y: 0.67,
    motion: "on-beat",
    highlightWords: ["COMPOUND", "EMERALD", "EMERALDS", "DOUBLE", "DOUBLES", "DAY", "SNOWBALL", "SNOWBALLS", "TIME", "1024"],
    dangerWords: ["SPENT", "ZERO", "EMPTY", "NEVER", "LATE", "SPEND"],
  },
  World,
  scenes: [scene1, scene2, scene3, scene4, scene5, scene6],
});
