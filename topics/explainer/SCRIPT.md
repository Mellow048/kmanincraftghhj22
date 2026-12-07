# Writing a Remastered Explainer Script (`SCRIPT.md`)

> Benchmarked against **[`REFERENCE-STUDY.md`](REFERENCE-STUDY.md)** (full `InflationScript.txt` transcript, `~75s`, continuous visual metaphors, seamless loop).

A great Minecraft Explainer uses a **parable inside a Minecraft server/town**, followed by the **real-world parallel**, stitched together by a **looping irony hook**.

---

## Before a line is written

Fill these four specs at the top of `narration.md`:

1. **The Opening Line (`1.hook`):** `"<Concept>, explained using Minecraft."` (5–8 words max over the climax shot!)
2. **Character 1 (`Felint` — everyday worker):** What does the everyday guy want, and what mistake does he make? *(e.g. "Felint just wants affordable bread, so he votes for free money.")*
3. **Character 2 (`EliteLead` — Sterling / authority / rich):** How does the rich/powerful one solve it cleanly on the surface while hoarding control? *(e.g. "President Sterling turns on the emerald printer.")*
4. **The Loop Closer (`last`):** End mid-clause so the last syllable runs straight back into Line 1!  
   Example:  
   `[last] Felint wanted cheap bread, voted for easy money, and that's` -> *(loops to Line 1)* `Inflation, explained using Minecraft.`

---

## The 8-Beat Story Explainer Spine

Target **180–420 words (`55–110s`)** across ~22–45 spoken cues (split long lines visually with `cut:` for `1.1–1.9s` median shots).

| Beat | Seconds | Job | Visual Anchor |
|---|---|---|---|
| **1. Cold Climax Hook** | `0–2s` | Speak `"<Concept>, explained using Minecraft."` | Frame-0 peak climax image (`EliteLead` crowning himself / vault overflowing / chart bursting) — **must match final frame**. |
| **2. Contradiction Setup** | `2–6s` | Reveal the central paradox right away (**visual proof, never talking heads**). | Hard cut or dynamic reveal to the problem + live `raw.hud` counter or `actionBar` alert. |
| **3. Broken Status Quo** | `6–15s` | Show 3 visual receipts of chaos (NO abstract lecturing). | Messy shop stalls, empty chests, broken fence lines, `raw.signs` + `raw.tradeGui` / `raw.craftGrid` proof. |
| **4. Meet the 2 Leads** | `15–23s` | Introduce `Felint` (`wide/felint`) & `Sterling` (`wide/sterling`). | Frame **both** when interacting (`two_shot` / `over_shoulder`), or keep `"look": "cam"` on tight solo focus (`it depends on the scene`). |
| **5. The Clean Fix** | `23–34s` | Lead B engineers a fix that looks great at first. | Animated `waves`, full emerald chests, organized stalls, clean `raw.tradeGui` discount or `raw.craftGrid` craft. |
| **6. Escalating Trap** | `34–47s` | The hidden catch happens while citizens cheer! | `raw.hud` price/supply surge or `raw.chickHud` (`hearts` / `timer`) climbing behind Character 1 (hold UI `1.2–2.0s` above `y: 0.59` captions!). |
| **7. Climax & Real-World Bridge** | `47–76s` | Iconic turn + explicit real-world date/event (`raw.signs`). | Vault/gate `waves` + real-world parallel across an isolated new zone (NEVER camp 1 plaza corner!). |
| **8. Full-Circle Irony Loop** | `76–81s` | Tie Character 1's mistake directly to the ending loop phrase. | Close reaction on `Felint` -> Frame-0 climax push ending mid-sentence `"and that's"` -> loops seamlessly! |

---

## Rules of every line

- **Show-first verbs:** Every sentence must name something visible (`chest`, `crown`, `bread`, `ballot`, `bar`, `rules`).
- **6–15 words per cue** (over 16? Split the line into two cues or split visually with `cut:`).
- **One idea per beat.** Contrast fast: `"Empty chests. Broken rules. Rival clans."` beats a 22-word compound paragraph.
- **No throat-clearing:** Never say *"Hey guys"*, *"In this video"*, *"Before we start"*, or *"But wait, here's the crazy thing"*.
- **Spell out awkward symbols** or align digits carefully (`99%` -> `"ninety-nine percent"` in spoken audio if TTS misreads, or verify alignment in `timing.json`).
- **Loop cleanly:** Test reading the last cue aloud immediately followed by the first cue (`"...and that's" + "Napoleon, explained using Minecraft."`). If there is a bumpy pause, trim the last word.
