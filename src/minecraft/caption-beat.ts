export type CaptionWord = { w: string; s: number; e: number };

export type CaptionStyle = "mc-pixel" | "clean-sans" | "smp-pixel";

export type CaptionSettings = {
  words: CaptionWord[];
  /** Visual typography style per channel: "mc-pixel" (InThisTown), "clean-sans" (Explainer), "smp-pixel" (ServerLore). */
  style?: CaptionStyle;
  /** Vertical position as a fraction of frame height (default 0.60 for mc-pixel, 0.59 for clean-sans, 0.575 for smp-pixel). */
  y?: number;
  /** Font scale multiplier (default 1.05). */
  size?: number;
  letterCase?: "upper" | "lower" | "keep";
  motion?: "cut" | "on-beat";
  accentColor?: string;
  highlightWords?: string[];
  dangerColor?: string;
  dangerWords?: string[];
  wordColors?: Record<string, string>;
  /** Automatically color semantic keywords (water/sky blue, danger red, numbers/sun gold, grass green, love pink). Defaults true for mc-pixel. */
  autoColor?: boolean;
};

const AUTO_COLOR_GROUPS: readonly (readonly [string, ReadonlySet<string>])[] = [
  ["#ff574c", new Set(["NEVER", "NOT", "NO", "STOP", "DEAD", "DIE", "DIED", "GONE", "MISSING", "HOLE", "TRAP", "QUICK", "HURRY", "SORRY", "BLOOD", "BREAK", "BROKE", "BROKEN", "LOST", "DARK", "FEAR", "SCARED", "SCREAM", "WARN", "ALONE", "EMPTY", "ZERO", "DANGER", "CRASH", "FALL", "FELL", "BITE", "CHAIN", "LOCK", "LOCKED", "STEAL", "STOLE", "BAD"])],
  ["#5cc8ff", new Set(["SKY", "BLUE", "WATER", "RAIN", "RAINED", "RAINING", "CLOUD", "CLOUDS", "STAR", "STARS", "MOON", "ICE", "SNOW", "COLD", "RIVER", "OCEAN", "PUDDLE", "PAINT", "PAINTED", "BUCKET", "TEAR", "TEARS", "FREEZE", "FROZE"])],
  ["#ffd84d", new Set(["SUN", "SUNRISE", "SUNSET", "DAWN", "GOLD", "GOLDEN", "LAMP", "LANTERN", "LIGHT", "GLOW", "GLOWED", "GLOWING", "FIRE", "FLAME", "STARLIGHT", "FIRST", "LAST", "BEST", "KEY", "BELL", "CLOCK", "CROWN", "GIFT", "BONE", "BONES", "BREAD", "CAKE", "GARY"])],
  ["#63e26f", new Set(["GREEN", "GRASS", "TREE", "TREES", "FOREST", "WOOD", "WOODS", "LEAF", "LEAVES", "EMERALD", "CREEPER", "CREEPERS", "ZOMBIE", "ZOMBIES", "ROOF", "ROOFS", "SPRING", "SEED", "YES"])],
  ["#ff8acb", new Set(["PINK", "LOVE", "LOVED", "HEART", "MARRIED", "FLOWER", "FLOWERS", "POPPY", "ROSE", "ROSES", "DAD", "MOM", "MUM", "MOTHER", "FATHER", "SISTER", "BROTHER", "FRIEND", "HUG", "HOME", "HAPPY", "SMILE", "WARM"])],
];

/** Deterministic Cheapblox-style semantic highlight color for a single caption word (null = keep white). */
export function autoKeywordColor(rawWord: string): string | null {
  const key = rawWord.replace(/[^A-Za-z0-9]/g, "").toUpperCase();
  if (!key) return null;
  if (/^\d+$/.test(key)) return "#ffd84d";
  for (const [hex, words] of AUTO_COLOR_GROUPS) {
    if (words.has(key)) return hex;
  }
  return null;
}

const POP = 0.22;

/** Reserve width for the whole accent. Capping the result each frame would
 * pin a long word at the maximum width, erasing its pop. */
export function captionPixel(width: number, textureWidth: number, size: number, onBeat: boolean) {
  return Math.min((width / 86) * size, (width * 0.88) / (textureWidth * (onBeat ? 1 + POP : 1)));
}

/** At normal speech speed this is round(onset * fps). If two short words land on
 * one frame, give the second its own frame; recover on the next natural gap. */
export function beatFrames(words: readonly CaptionWord[], fps: number): number[] {
  let last = -1;
  return words.map((word) => (last = Math.max(last + 1, Math.round(word.s * fps))));
}

/** Sample the recording's clock, never a CSS transition or the previous rendered frame. */
export function captionBeat(words: readonly CaptionWord[], starts: number[], frame: number, fps: number) {
  let lo = 0;
  let hi = words.length;
  while (lo < hi) {
    const mid = (lo + hi) >>> 1;
    if (starts[mid] <= frame) lo = mid + 1;
    else hi = mid;
  }
  const word = words[lo - 1];
  if (!word || frame >= Math.max(starts[lo - 1] + 1, Math.ceil((word.e + 0.09) * fps))) return null;
  const age = (frame - starts[lo - 1]) / fps;
  const attack = Math.max(0, 1 - age / 0.13) ** 2;
  return { word, scale: 1 + POP * attack, lift: 0.008 * attack };
}
