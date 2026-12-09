> **2026-12-09 OWNER VERDICT — REJECTED AT IDEA STAGE:** *"hmm they sound not that interesting in my opinion"*. Etiquette-habit curse with predictable confession/listening cure. **Do not build or re-pitch**; kept only as a logged negative example (see `topics/in-this-town/OWNER.md`, 2026-12-09 log).

# Film 1 Story Packet — *In This Town, Saying "I'm Fine" Cost Me Half My House*

**Status:** Pre-production packet for owner script approval (build Film 1 first after a "yes"; Film 2 stays queued).
**Slug / CompId:** `in-this-town-saying-im-fine-cost-me-half-my-house` / `InThisTownSayingImFineCostMeHalfMyHouse`
**Cut:** `short` (1080×1920 @ 30 fps) · **42 cues** · **468 spoken words** · **`narration.py --estimate`: 110.40 s + `wait 1.5` = ~111.90 s** (short window 60–118 s; hard cap 120 s).
**Estimator note:** `audio/{timing.json,words.json}` are `--estimate` outputs (256 WPM model, max internal gap 0.22 s), and `anim/shots.json` currently holds only the estimator's placeholder `"wide"` shots—**not** the staged film. Re-align with real TTS (`npm run tts` + `narration.py build … --require-alignment`) before authoring `build_autokey.py` and `sound.json`. If aligned TTS exceeds 117 s, trim contingency = `[09]` (13 w) or `[23]` sentence 2 (6 w) + `[37]` sentence 2 (7 w) without touching any plant or payoff.

---

## 1. Why this beats the 2k-view reference pattern

`OWNER.md` documents `nobody-can-touch-me` at **53% stayed-to-watch** (vs *Love Chains* 3.3k early views); no repo file names which upload hit 2.4k, so treat 2.4k as the channel plateau rather than inventing analytics. Concrete fixes carried into both packets:

| Reference weakness | Film 1 / Film 2 fix |
|---|---|
| Early Piglin/no-gold mob-AI + 3-block pillar tutorial (`[05]`, `[18]`) explains game trivia before anyone is hurt | Rule is proven by **cause → effect on a person's own house / own voice** in ≤9 s; zero mob-AI tutorial; every failed fix is character business (quarry shout, trapdoor patch / bucket, cleric potion) |
| Static mechanic-spoiling thumbnail (`NO GOLD!` / `DANGER!`) | Emotional action thumbnail (`I SAID` / `I'M FINE` with forced grin + mid-air brick + moving cart) withholds the *cost/cure*; Film 2 shows emeralds shoved at a shocked kid mid-`hmm`, not the listening cure |
| One straight N–S boulevard, static cams, reused coords | Asymmetric multi-zone sets (dogleg cottage lane, market/forge bend, quarry cut, awning porch, across-river sunrise house); motivated oak-pillar wipes; adjacent shots change ≥2 of size/height/side/motion |
| No `in_this_town_sad.m4a` pass; CTA + `pop` slapped over hug | One non-looped `in_this_town_sad.m4a` section (`≤39.2 s`) from the mask-off turn through mercy; **zero** SFX stingers on confession; CTA comes **after** the image payoff into `fadeBlack` |
| Prop/continuity slips (helmet when line says chestplate; fake props; pre-impact `mudTints`; torso-clipping late dolly) | Only verified skins/mobs/vanilla item IDs; ejections/returns use real `cutaway` + `items` + `contacts`; FOV/presets follow `scripts/mcshort/cam_director.py` (vertical FOV **28–58°**, not the legacy 56–68° note) |
| Recent draft habits (`Wait.` opener, `!` shouts, poetic parallelism, closing moral) | Zero `!`, zero em/en dashes, zero semicolons/colons, zero `-ly` adverbs in narration, max cue ≤15 w, no sentence >18 w, ends on a physical callback (soup salt / brother's `hmm`) |

---

## 2. Shared ideation pass (Films 1 & 2)

### Banned obvious / colliding directions (8)
1. Power/robot curse at 18 (`superpower-at-18`, `robot-at-18`).
2. Green/different outcast hated until monsters attack (`except-me`, `everyone-runs-away-from-me`).
3. Wear/avoid one item around mob AI (`nobody-can-touch-me` / `nobody-wears-gold`).
4. Broken promise freezes someone to glass until public confession (`every-promise-turns-you-to-glass`).
5. Forbidden red door + sick parent cured with golden apples (`nobody-opens-the-red-door`).
6. Stay on/off carpet/tile survival rule (`nobody-steps-off-the-carpet`).
7. Babies come from an object + "not X / they're Y" hook + repeated-hook ending (`SERIES_LOG` `itw-02`, `itw-04` warning).
8. Absent-owner pet vigil (`i-was-told-to-sit`) or 7-day untouched-block fade cured by a greeting (`itw-01 tapper`).

### Raw pool — 22 ideas across 5 generators
- **G1 · Polite lie made physical:** (1) Fake "I'm fine" ejects one block of your own house; telling the real hurt to someone brings it back — moving day. (2) Looking-away "thank you" grows a pumpkin on your head until you name what they did — harvest supper. (3) Saying "sorry" while still doing it sticks your boots to soul sand until you stop and fix it — library ladder. (4) "In a minute" stops your wall-clock minute hand until you show up — little sister's sinking cake. (5) Polite laugh at a mean joke puts cactus in your pocket until you say it hurt — cut (poppy/confession overlap).
- **G2 · Turn-taking / conversation rule:** (6) Cutting someone off turns your next word into villager "hmm" and draws trading villagers; hearing someone to the end restores speech — missed warning about little brother at mill stream. (7) Finishing someone's sentence pockets one item they hold until you hand back the turn — market mix-up. (8) Talking behind a back swaps shadows until said face-to-face — cut (`me-and-my-shadow`). (9) Whispered secret sends a parrot repeating one noun until you tell the person — birthday surprise.
- **G3 · Threshold / place object:** (10) Leaving a door open after an argument lets wind carry roof blocks toward that friend's house until you knock — cut (house-carry adjacency to `shell-village` / `a-stranger-moved-into-my-house`). (11) Unsent letter adds anvil weight to your boots per page until read aloud — lighthouse grandpa (low deliverability). (12) Borrowing a tool unasked swaps beds across town until returned and repaired — sleepwalking comedy. (13) Stepping past someone stuck in a puddle widens it across your road home until you go back — cut (`everyone-swims-except-me`). (14) Real goodbye lights your height-mark notch as a lantern; fake goodbye snuffs it — folded its **height-mark plank** into (1) because standalone rule read poorly on mute.
- **G4 · Craft / shared work:** (15) Building over a friend's old floor unasked turns your new walls clear to them until you ask and build together — cut (`glass` / `tinted-glass`). (16) Hiding a mistake in the town bell tower makes that block squeak a note-block whenever Dad walks by until you show him and repair it (backup #3). (17) Claiming a group build sticks name signs over doors until each helper is credited — cut (scene-text clutter). (18) Rushing a slow walker caps your minecart beside them until you match their pace — grandma station trip.
- **G5 · Family / town ritual inverted:** (19) Leaving Mum's packed lunch untouched locks your own lunchbox tomorrow until you eat together or say honestly you're full — schoolyard trade. (20) Fake-nodding "I knew that" steps you one block backward from big brother until you ask "how?" — dock fishing lesson (backup #4). (21) Skipping clean-up adds one soot block to your own front step; helping a neighbor first clears two — founder statue day. (22) Hiding a failed test under your bed drops the ceiling a slab until you show Mum and ask for help.

### Scoring shortlist (1–5 each; Click · Fresh · Deliverable · Ours)
| # | Idea | Click | Fresh | Deliverable | Ours | Total | Decision |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | Fake "I'm fine" costs own house blocks on moving day | 5 | 5 | 5 | 5 | **20** | **Film 1 (build first)** — instant house spectacle + universal family/friend wound |
| 6 | Interrupting → next word is "hmm" + villager trades; missed brother warning | 5 | 5 | 4 | 5 | **19** | **Film 2** — distinct comedy engine turning urgent; bridge/water staging is the build risk |
| 16 | Hidden repair mistake squeaks when Dad walks past | 4 | 4 | 4 | 4 | 16 | Backup #3 (audio-led; weaker thumbnail) |
| 20 | Fake-nodding steps you backward from big brother | 4 | 4 | 4 | 4 | 16 | Backup #4 (smaller stakes) |
| 3 | Fake "sorry" sticks boots to soul sand | 4 | 4 | 4 | 3 | 15 | Hold |
| 4 | "In a minute" stops your clock until you show up | 4 | 3 | 4 | 4 | 15 | Hold |
| 12 | Unasked tool swap exchanges beds across town | 4 | 3 | 4 | 3 | 14 | Hold |
| 19 | Skipped Mum lunch locks your lunchbox | 3 | 4 | 4 | 3 | 14 | Hold |

### Collision check (`SERIES_LOG.md`, all `projects/in-this-town-*`, all `renders/in-this-town-*`)
- Nearest neighbor is `itw-01 tapper` (untouched blocks fade after 7 days; a greeting restores one). Film 1 differs in **trigger** (an untrue "I'm fine" ejects a block mid-sentence from the speaker's own home), **cure** (admitting the real hurt to the person, not a greeting; shouting alone at rock fails), **hook frame** (`In this town, saying X cost me Y`, not `any X nobody Y just Z`), and **ending frame** (new-door height mark + honest salt complaint, not a repeated hook or `And X, because Y`).
- `a-stranger-moved-into-my-house` / `shell village` / `mc-thunder` share only houses/weather; `except-me` shares warmth but has no rain-hug clone here (they stand under an awning holding opposite ends of a plank, then actually move).

---

## 3. Packaging (`packaging`)

- **Chosen title:** `In This Town, Saying "I'm Fine" Cost Me Half My House`
  - Alt A (softer): `In This Town, One "I'm Fine" Cost Us a Brick`
  - Alt B (stake-led): `In This Town, I Said "I'm Fine" on Moving Day`
  - Chosen wins: first-person past cost + concrete fraction ("half my house") + everyday phrase everyone has said.
- **Thumbnail (`scripts/thumbnail.py` only, never AI imagery):**
  - **Frame:** custom thumbnail beat on `old-lane` (or staged mid-frame of `[04b]` with cart visible): `me` (`wide/itt_red`) foreground-right forcing a too-wide smile + hesitant thumbs-up toward Mum at the gate; **one brick frozen mid-arc** out of the fresh square socket above the sink behind his shoulder; packed chests + loaded moving cart on the diagonal path; Mum (`wide/server_mom`) holding the red/teal marked plank, `worried`. Read order: fake smile → flying brick/hole → moving cart & Mum. Does **not** reveal block-per-lie count or truth-restores cure.
  - **Header:** `--line1 "I SAID" --line2 "I'M FINE"` (`--line1-color white --line2-color gold`, `--pos top`; valid `COLORS`: `white, red, gold, green, aqua`). Alt test: `"MOVING DAY"` / `"I LIED"` (`white` / `red`).
  - **Command (after smoke/stage):** `python3 scripts/thumbnail.py --layout full --comp InThisTownSayingImFineCostMeHalfMyHouse --frame <verified_frame> --line1 "I SAID" --line2 "I'M FINE" --line1-color white --line2-color gold --pos top --out thumbnails/thumb_in_this_town_saying_im_fine_cost_me_half_my_house.png` (requires `PIL` + provisioned Remotion, or `--raw <captionless.png>` from GHA still).
- **Moving first frame (0.00–2.00 s):** no logo/fade-in. Frame 0 already has brick dust falling, me stepping back with a chest on the front path, and a loose brick bouncing off that chest toward the path while the camera orbits ≥25° past the loaded cart; by ~1.0 s my forced grin cracks toward the fresh wall socket; by ~2.0 s cut to the socket insert. Three layers: **SAY** cost me half my house · **SHOW** brick out of our wall on moving day · **TEXT** `ONE LIE, HALF A HOUSE` (4 words, top safe zone 0–3 s only; body captions stay standard `mc-pixel` VO).

---

## 4. Story craft (`story-craft`)

- **Premise:** On moving morning, a boy who hides hurt behind "I'm fine" watches each fake "fine" knock blocks off his family's house; when his mum says "fine" too and the storm opens their roof over the packed chests, he has to say the real thing to his best friend and his mum before the cart leaves.
- **Rule contract (legible without a lecture):**
  1. **Lie cost:** Saying "I'm fine" / "fine" when it isn't true ejects **one block** from the speaker's own home (`[02]`, `[04]`, `[06]`, `[09]`, `[15]`). A truthful "fine" or honest complaint costs nothing (`[41]`).
  2. **Return:** Telling the real hurt **to another person** slides home blocks back (`[08]` baker to daughter; `[34]` me to Mum; `[35]` Mum to me). Yelling alone at quarry rock does nothing (`[19]`–`[20]`).
  3. **Workarounds fail:** Cobble + trapdoors patch holes physically (`[21]`), and saying no words pauses losses (`[22]`–`[23]`), but neither heals the lie—and Mum's own fake "fine" breaks it open (`[25]`–`[26]`).
- **Emotional wound:** Moving away; both kid and Mum fake being okay to spare each other, and the fake smile pushes away the best friend he actually doesn't want to lose.
- **The 5-second core moment (`[30]`–`[33]` + `wait 1.5`):** Porch door opens; friend's arms are crossed; for once he doesn't smile—"I'm not fine. I don't want to move, and I'll miss you." Held silence on the wet red/teal marks; she pulls him under the awning: "Me too… I cried on my toast."

### But / Therefore chain (14 beats)
1. Moving morning: Mum asks if I'm okay → **but** I say "I'm fine" → **therefore** our sink brick shoots out.
2. At the bakery, the baker lies and loses chimney bricks → **but** when he admits to his daughter that today stinks, one returns → **therefore** the cure is planted, **but** I fixate on our moving cart instead.
3. My best friend taps our shared height plank and asks if I'll miss her → **but** I grin and lie to spare her → **therefore** the plank itself pops off between us.
4. She hugs the plank, stops smiling, and leaves it at our gate → **therefore** I need to hide the damage before Mum sees.
5. I dig stone behind the quarry and test yelling "I'm sad" alone → **but** nothing returns and my pickaxe bonks my knee → **therefore** I choose patching + silence.
6. Cobble plugs, tied trapdoors, and two thumbs up hold for ten minutes → **but** thunder arrives as Mum finds our marked plank by the gate.
7. Mum touches our marks and whispers she's fine too → **therefore** three kitchen blocks blow out and half the roof opens to rain.
8. Rain hits our chests while Mum saves her soup pot → **therefore** watching her pretend *for me* breaks my workaround; I grab the plank and run.
9. Past well and shut stalls to her porch → **but** she opens with crossed arms → **therefore** I drop the smile and tell the truth.
10. Held silence → **therefore** she pulls me under the awning, takes the other end of the plank, and admits she cried on her toast.
11. We carry the plank home → **therefore** I tell Mum the new house scares me and a roof beam slides back.
12. Mum sets down her soup pot and says "Me too" → **therefore** our kitchen bricks click home while the baker and smith load the last chest (we still move).
13. Across the river my feet hang off the new bed → **but** when Mum asks, I say I miss our old street → **therefore** honesty holds, and my friend arrives with warm bread.
14. We hang the plank by the new door, mark her height, and say Mum's soup needs salt → **therefore** nothing falls—the line-1 phrase is flipped into safe honesty; CTA lands after the payoff.

### Open-loop map (estimated seconds)
```
time →     0s      10s      25s      42s      60s      73s      80s      95s     112s
Q1 house rule/cost ●━━━━━━━━━━●[04 proven]──escalates──●[26 half roof]━━━━━━━━━━━━━━━━●[35-36 restored]
Q2 why moving/how feel  ●[03 chests]━━━━━━●[14 lie to friend]━━━━━━━━━━●[31 truth]━━━━━●[38 honest at new house]
Q3 friendship/plank            ●[12-17 plank off/she leaves]━━━━━━━━━━━━━━━━━━●[33 two ends]━━●[40 new mark]
Q4 will patches hold?                    ●[21-23 ten-min win]━━●[24-27 fails] (closed as Q1/Q2 peak)
```
At least one loop is open at every moment; small loops (`[08]` brick return, `[20]` solo shout fails, `[23]` ten-minute win) pay early while Q2/Q3 close last.

### Plant / payoff table
| Plant | First seen | Change / reminder | Payoff |
|---|---|---|---|
| Packed chests + moving cart | `[01]`, `[03]` path & gate | `[11]` last chest; `[27]` rain hits chests | `[36]` last chest loaded (move really happens); `[37]` across-river new house |
| Red/teal height-mark plank | `[12]` doorframe insert | `[13]` top mark tapped → `[15]` pops off on lie → `[17]` left by gate → `[24]` Mum finds it | `[28]` carried to porch → `[33]` each holds one end → `[40]` hung by new door + fresh mark |
| Baker's returning brick | `[08]` "Okay, today stinks" to daughter + fork | `[10]` narrator notices then avoids; `[19]` solo shout fails by contrast | `[34]`–`[35]` truth told to Mum restores beam & bricks |
| Forced grin / thumbs-up mask | `[01]`/`[04]` grin, `[14]` grin to spare friend | `[22]` two thumbs up (no words) | `[30]` "This time I didn't smile" → `[31]` "I'm not fine" flips line 1 |
| Cobble + tied trapdoor patch | `[21]`–`[23]` | `[24]`–`[26]` storm tests silence/patch | Patches can't stop Mum's lie; real fix is confession, not building |
| Mum's soup pot | `[27]` saved from rain off table | `[35]` set down as Mum says "Me too" | `[41]` soup needs salt; saying so drops nothing |
| Baker / smith town pair | `[05]`–`[09]` pies, fork, tongs, lintel | `[29]` shut stalls in storm | `[36]` load last chest together; `[39]` warm bread from baker at new door |
| Wrong-hill window / short bed | — (established at `[37]` as cost of moving) | `[38]` admits missing old street instead of faking | `[39]`–`[40]` friend + shared plank make the new room theirs |

### Color script (one line per act)
- **Act I (`01`–`17`, 0–42 s):** Warm late-summer morning—honey oak, terracotta brick, red shirt + teal friend marks; each popped block leaves a cold square shadow.
- **Act II (`18`–`29`, 42–73 s):** Desaturated quarry grey → mismatched brown trapdoor patchwork → slate storm blue broken only by the warm soup pot and red/teal plank.
- **Act IIIa (`30`–`36`, 73–95 s):** Dry amber pool under the friend's porch awning inside cool rain, warming block-by-block as beam and bricks return.
- **Act IIIb (`37`–`42`, 95–112 s):** Across-river sunrise gold; red/teal plank against fresh oak; gentle `fadeBlack` after `[41]`/CTA.

---

## 5. Hook tournament (`hook-craft`)

Scores: **C**larity / **Cu**riosity / **S**takes / **T**ruth (1–5). Any **T < 4 is out** (overclaims what the story shows). All keep the format opener `"In this town,"` or are framed as the immediate second sentence / cold-open variant for comparison.

| # | Archetype(s) | Candidate line 1 | C | Cu | S | T | Verdict |
|---|---|---|---:|---:|---:|---:|---|
| H01 | Weird Fact + Stakes First | In this town, saying "I'm fine" cost me half my house. | 5 | 5 | 5 | 5 | **Chosen** — clear actor + ordinary phrase + big concrete loss |
| H02 | In Medias Res + Stakes | In this town, our roof opened over moving day because I said "I'm fine." | 5 | 4 | 5 | 5 | Top-3 finalist — spoils storm peak early; use its image as alt cold open |
| H03 | Confession + Weird Fact | In this town, I lied to my mum with "I'm fine," and our wall came apart. | 5 | 4 | 4 | 5 | Top-3 finalist — emotional, slightly less scale than "half my house" |
| H04 | Result First | In this town, half my house ended up in the front path on moving day. | 4 | 4 | 4 | 3 | **OUT (T<4)** — only a few blocks hit path/roof opened; overstates debris |
| H05 | Contradiction | In this town, being polite could knock your own kitchen down. | 4 | 4 | 3 | 3 | **OUT (T<4)** — honest politeness is safe; only *fake* "fine" costs blocks |
| H06 | Stakes First | In this town, Mum had ten minutes before our moving cart left in the rain. | 3 | 3 | 4 | 2 | **OUT (T<4)** — no ten-minute cart countdown; ten minutes was the patch hold |
| H07 | Specific Question | In this town, why did one brick slide back into the baker's chimney? | 3 | 4 | 2 | 4 | Reject — centers side character before personal stake |
| H08 | Before / After | In this town, our doorframe lost the plank that measured me and my best friend. | 4 | 4 | 4 | 5 | Good mid-hook (`[15]`), too narrow for frame 0 |
| H09 | Visual Spectacle + Weird Fact | In this town, "I'm fine" shot a brick straight past my nose. | 5 | 4 | 3 | 4 | Punchy alt; smaller stakes than losing half the house |
| H10 | Callout | In this town, if you fake "I'm fine," your own house stops holding up. | 4 | 4 | 3 | 4 | Second-person rule lecture; less personal than H01 |
| H11 | Villain | In this town, my fake smile took the roof off Mum's kitchen. | 4 | 4 | 5 | 4 | Strong, but blames self as villain before we see the protective motive |
| H12 | Challenge / Experiment | In this town, I tried going all moving day without saying how I felt. | 3 | 3 | 3 | 3 | **OUT (T<4)** — he doesn't choose that challenge; he lies repeatedly |
| H13 | Behind the Curtain | In this town, nobody tells you what "I'm fine" does to your walls. | 3 | 3 | 3 | 3 | **OUT (T<4)** — baker/smith know it happens; nobody hides a secret rule |
| H14 | Countdown | In this town, three fake "I'm fines" took our sink, our plank, and our roof. | 4 | 3 | 4 | 3 | **OUT (T<4)** — more than three lies happen across characters; listy |
| H15 | Confession + Before/After | In this town, I smiled at my best friend and watched our house give up on me. | 4 | 4 | 4 | 4 | "house give up on me" drifts toward poetic metaphor; prefer literal cost |
| H16 | Weird Fact + Contradiction | In this town, two thumbs up saved my house for ten minutes. | 4 | 5 | 3 | 4 | Great Act-II re-hook image, weak opening wound |

### Top 3 full openings (Stage-2 format: SAY / SHOW / TEXT ≤6 words / NEXT)

- **Option A — CHOSEN (H01 · Result-flash on the same morning, no time jump):**
  - **SAY (0.0–2.3 s):** `In this town, saying "I'm fine" cost me half my house.`
  - **SHOW:** `three_quarter` orbit on `old-lane` front path: me mid-step holding a packed chest as a loose brick (already airborne at f0) bounces off the chest corner and tumbles toward the path; mortar dust falls from a square hole above our sink; loaded cart sits at the gate behind me; my smile tightens.
  - **TEXT (0–3 s):** `ONE LIE, HALF A HOUSE` (4 words).
  - **NEXT (2.3–9.8 s):** `[02]` `overhead`/`prop_closeup` on the single fallen brick + square wall socket (`One fake "I'm fine" knocked a block off your walls.`) → `[03]` cut back thirty seconds to sunny doorway two-shot: Mum points at chests (`"You okay?"`) → `[04a]` tight on my forced `"I'm fine"` → `[04b]` hard motivated cut (`maxCuts:1`) to the sink brick popping out on `"fine"` (the brick we just saw land).

- **Option B — H02 (Storm cold open, then rewind):**
  - **SAY:** `In this town, our roof opened over moving day because I said "I'm fine."`
  - **SHOW:** `macro_spectacle` crane over `old-lane-storm`: rain driving through the half-open roof onto stacked chests while Mum shields her soup pot and I look up soaked.
  - **TEXT:** `MOVING DAY. NO ROOF.` (4 words).
  - **NEXT:** `[02]` snap to sunny morning single-brick rule insert → `[03]` Mum at chests → `[04]` first brick ejects. **Why not chosen:** burns the Act-II storm spectacle at second 0 and adds a rewind; keep as thumbnail/alt test only.

- **Option C — H03 (Mum-first confession):**
  - **SAY:** `In this town, I lied to my mum with "I'm fine," and our wall came apart.`
  - **SHOW:** Depth-stacked `over_shoulder` behind Mum pointing at four tied chests; past her shoulder I say `"I'm fine"` and a brick punches out of the kitchen wall behind me toward the lens.
  - **TEXT:** `I LIED TO MUM` (4 words).
  - **NEXT:** `[02]` rule line over brick skittering across threshold → `[05]` bakery burnt pies. **Why not chosen:** merges `[01]`–`[04]` into one sentence that front-loads explanation and weakens the crisp `"cost me half my house"` curiosity gap.

---

## 6. Final script (verbatim from `projects/in-this-town-saying-im-fine-cost-me-half-my-house/narration.md`)

```narration
# clip 01-hook
[01] In this town, saying "I'm fine" cost me half my house.
[02] One fake "I'm fine" knocked a block off your walls.
[03] On moving morning, Mum pointed at our packed chests. "You okay?"
[04] "I'm fine," I said, and our sink brick shot outside.

# clip 02-town-clue
[05] At the bakery, the baker pulled out six burnt pies.
[06] "I'm fine," he coughed. Two chimney bricks dropped out.
[07] His little girl said they looked awful and handed him a fork.
[08] "Okay, today stinks," he laughed. One brick slid back.
[09] At the forge, the smith dropped hot tongs, squeaked "fine," and lost his lintel.
[10] I saw the baker's brick return, then stared at our moving cart instead.

# clip 03-marked-plank
[11] My best friend helped carry our last chest down the path.
[12] Our doorframe kept one plank with both our height marks.
[13] She tapped the top line. "Will you miss me?"
[14] I grinned so she wouldn't feel bad. "I'm fine."
[15] The marked plank popped off and slapped flat between us.
[16] She held it to her chest and stopped smiling.
[17] Then she left it by our gate and walked home.

# clip 04-patching
[18] Hiding the holes from Mum meant digging stone behind the quarry.
[19] Alone there, I yelled, "I'm sad," at the rock wall.
[20] Nothing returned. My pickaxe bounced back and bonked my knee.
[21] At home, I plugged the gaps and tied trapdoors over them.
[22] When Mum asked about the doorframe, I gave two thumbs up.
[23] No words, no missing blocks. My plan worked for ten minutes.

# clip 05-roof-gives-way
[24] Then thunder crossed the hill. Mum found our plank by the gate.
[25] She touched our marks and whispered she was fine too.
[26] Three kitchen blocks blew out. Half the roof opened to rain.
[27] Rain hit our chests while Mum grabbed her soup pot off the table.

# clip 06-run-to-porch
[28] Watching her pretend for me, I grabbed the plank and ran.
[29] Past the well, past the shut stalls, straight to her porch.
[30] She opened the door, arms crossed. This time I didn't smile.
[31] "I'm not fine. I don't want to move, and I'll miss you."

# clip 07-mercy wait 1.5
[32] She looked at our wet marks and pulled me under the awning.
[33] "Me too," she said, taking the plank. "I cried on my toast."
[34] We carried the plank home, and I told Mum the new house scared me.
[35] A roof beam slid back. She set down her soup pot. "Me too."
[36] Our kitchen bricks clicked home while the baker and smith loaded the last chest.

# clip 08-new-door
[37] Across the river, my feet hung off the new bed. The window faced the wrong hill.
[38] When Mum asked how I slept, I said I missed our old street.
[39] Then my friend knocked with warm bread from the baker.
[40] We hung our plank by the new door and marked her height.
[41] Mum's soup needed salt. We said so, and nothing fell on us.
[42] Subscribe if you've ever said you were fine.
```

---

## 7. Timestamped storyboard (8-field table)

Times below are `--estimate` cue windows; **`[32]`–`[42]` include the +1.50 s `wait` before `[32]`** (`hold-31` is its visual-only row). `a/b` sub-shots are motivated internal cuts inside continuous cues (`maxCuts: 1` per shot), never sweeping 180° across actors. Captions column: `VO` = normal word-timed `mc-pixel` UPPERCASE caption (`y:0.715`); `—` = none. All SFX use valid `sound.py` names and **`at`** offsets relative to cue start.

| # | Time (s) | Line (VO / dialogue) | Shot | Visual | Intent | On-screen text | Sound | Source |
|---|---|---|---|---|---|---|---|---|
| 01 | 0.00–2.30 | In this town, saying "I'm fine" cost me half my house. | `three_quarter` → orbit −30°→−14°, FOV 44→40, `old-lane` | f0: me mid-step with chest on diagonal path; airborne brick ricochets off chest corner f6, mortar dust sifts from square socket above sink; loaded cart + Mum by gate deep left; my grin tightens | Hook + prove loss in motion | Top hook pill `ONE LIE, HALF A HOUSE` (0–3 s) + VO | `town` −16 dB; `village` bed; `break` at 0.18; `thud` at 0.24; `debris` at 0.35; `step_stone` ×3 | Original `[01]`; visual = result-flash of `[04]` brick |
| 02 | 2.30–4.40 | One fake "I'm fine" knocked a block off your walls. | `overhead` 56°→48°, FOV 54→50 → tilt to socket | Top-down: single brick settling by my boot & chest wheel; my fingers trace mortar dust below the 1-block hole | Make rule countable | VO | `step_stone` at 0.10; `scrape` at 0.70; `tick` at 1.35 | Original `[02]` |
| 03 | 4.40–7.37 | On moving morning, Mum pointed at our packed chests. "You okay?" | `two_shot` (cut:true) −22°→12°, FOV 46→42, doorway | Thirty seconds earlier, intact wall: Mum points from four roped chests to cart outside, then turns to me with `worried` brow | Set wound + deadline | VO | `creak` at 0.25; `step_wood` at 0.55; `rustle` rope at 1.1; music ducks on `"You okay?"` | Original `[03]` |
| 04 | 7.37–9.80 | "I'm fine," I said, and our sink brick shot outside. | `04a` `face_closeup` 14°→−10°, FOV 42→36 → `04b` `low_angle` wall cut at `"shot"` | a: forced grin, eyes flick to Mum. b (cut on word `shot`): sink brick punches out (`cutaway` cell + `items` arc) past window box onto path | Action → lie → physical consequence | VO | VO `"I'm fine"` dry; `break` at 1.30; `whoosh` at 1.34; `thud`+`debris` at 1.85 | Original `[04]`; FX = `types.ts` cutaway/items |
| 05 | 9.80–12.40 | At the bakery, the baker pulled out six burnt pies. | `medium` (cut:true, oak-pillar `wipe_in`) track, FOV 44→40, `market-forge` | Baker (`profession/butcher`) slides peel out of oven: six black pies smoking; me crosses background left→right toward forge | Pattern break + town proof | VO | `playful` mood; `creak` oven at 0.15; `crackle` at 0.30; `thud` peel at 1.4; `step_stick` | Original `[05]` |
| 06 | 12.40–14.73 | "I'm fine," he coughed. Two chimney bricks dropped out. | `low_angle` −24°→−12°, FOV 42→36, up chimney | Baker waves smoke, coughs "fine"; on `"fine"` two chimney bricks eject (`cutaway` + `items`) and drop beside woodpile | Escalate count: 1 → 2 | VO | `crackle` cough puff at 0.30; `break` ×2 at 1.05/1.18; `debris` at 1.55; `thud` at 1.80 | Original `[06]` |
| 07 | 14.73–17.33 | His little girl said they looked awful and handed him a fork. | `prop_closeup` 18°→−8°, FOV 42→34 (handoff) | Baby villager daughter pinches nose, pushes fork into baker's free hand beside smoking pie; his ears/hat droop | Set up honest witness | VO | `bonk` soft at 0.45; `clank` fork at 1.75; `paper` tray slide at 2.0 | Original `[07]` |
| 08 | 17.33–19.90 | "Okay, today stinks," he laughed. One brick slid back. | `two_shot` −18°→14°, FOV 46→42 → tilt chimney | Baker laughs to daughter, taps black pie with fork; behind his shoulder one fallen brick arcs back and seats into chimney (`items` return + `cutaway` f1 / `contacts`) | **Plant cure:** truth to a person restores | VO | `clank` fork tap at 0.55; warm `chime` low at 1.55; `scrape`+`place` at 1.80 | Original `[08]` |
| 09 | 19.90–23.17 | At the forge, the smith dropped hot tongs, squeaked "fine," and lost his lintel. | `ground_level` −22°→14°, FOV 48→42, `market-forge` dogleg | Smith (`profession/armorer`) drops glowing tongs, hops one-booted; squeaks `"fine"`; oak/brick lintel block above forge door pops out and thuds onto anvil-side straw | Comic second proof | VO | `clank` tongs at 0.30; `fire_whoosh` low at 0.45; `stomp` hop ×2; `break` at 2.05; `thud` at 2.45 | Original `[09]` |
| 10 | 23.17–26.47 | I saw the baker's brick return, then stared at our moving cart instead. | `over_shoulder` behind me (az 134°→122°), FOV 44→38 | Past my shoulder: baker & daughter two-shot at far stall; slow head turn to our loaded cart down lane (depth-stacked, no 180° sweep; internal `cut` at `"stared"`) | Show active avoidance, not ignorance | VO | `curious` mood −1 dB; `creak` cart wheel at 1.8; `gust` light at 2.2 | Original `[10]` |
| 11 | 26.47–28.87 | My best friend helped carry our last chest down the path. | `lead_front` (cut:true, `wipe_out` on oak post) −12°→12°, FOV 44→38, `old-lane` | Camera tracks backward ≥1.8 m as me (`wide/itt_red`) and friend (`wide/itt_girl`) carry last chest between us down diagonal path | Introduce partner in shared work | VO | `town`/`curious` bridge; `step_grass`/`step_stone` alternating ×4; `creak` chest at 1.2 | Original `[11]` |
| 12 | 28.87–31.07 | Our doorframe kept one plank with both our height marks. | `prop_closeup` 18°→−8°, FOV 42→34, doorframe | Vertical worn oak plank screwed beside jamb: red chalk ticks left, teal ticks right, paired dates as notches (no readable drawn text); both set chest down out of focus | Plant emotional motif | VO | `place` chest down at 0.15; `scrape` wood at 0.9; soft `tick` at 1.5 | Original `[12]`; notches instead of letters |
| 13 | 31.07–33.20 | She tapped the top line. "Will you miss me?" | `ots_left` behind me (136°→124°), FOV 44→38 | Friend's finger taps highest red tick, then rests on teal tick; her face turns toward me, hopeful but guarded | Put real question in her mouth | VO | `tick` wood tap ×2 at 0.35/0.55; music thins under question | Original `[13]` |
| 14 | 33.20–35.30 | I grinned so she wouldn't feel bad. "I'm fine." | `face_closeup` −12°→8° (flipped side), FOV 40→36 | Tight on me: glance at her tapping hand, pull up grin that doesn't reach eyes (`worried` → `happy` mask) | Show motive = sparing her | VO | `blip` none; only cloth `rustle` at 0.5 and breath gap | Original `[14]` |
| 15 | 35.30–37.53 | The marked plank popped off and slapped flat between us. | `15a` `low_angle` plank → `15b` `ground_level` between boots (cut at `"slapped"`) | Plank wrenches off jamb (`cutaway` + `items` arc) and slaps cobbles exactly on the 1.2 m line between our boots; screws bounce | Turn house cost into friendship cost | VO | `creak`+`break` at 0.35; `whoosh_low` at 0.6; `thud` wood slap at 1.05; `debris` screw ticks | Original `[15]` |
| 16 | 37.53–39.57 | She held it to her chest and stopped smiling. | `reaction_closeup` −14°→8°, FOV 40→34 | She crouches (player rig), lifts plank vertically against her coat; `happy` fades to `sad`, thumb covering one red notch | Reaction before exit | VO | `scrape` lift at 0.25; `sigh`-like `gust` −28 dB; bed `village` dips | Original `[16]` |
| 17 | 39.57–41.63 | Then she left it by our gate and walked home. | `follow_rear` 162°→172°, FOV 46→42 → hold on me | She leans plank against gate post beside cart, walks away ≥2.8 m down side lane; me foreground edge, hand half-raised | Open Q3; cost of silence | VO | `place` wood lean at 0.35; `step_grass` receding ×4 (pan); no stinger | Original `[17]` |
| 18 | 41.63–44.47 | Hiding the holes from Mum meant digging stone behind the quarry. | `high_angle` (cut:true, pillar `wipe_in`) −26°→14°, FOV 50→44, `quarry-cut` | Stepped grey stone pit; me alone swinging `iron_pickaxe`, loading cobble into satchel/pile; no other cast in set | Active try #1: material fix | VO | `grind` mood −2 dB; `dig` ×3 timed to swings; `step_stone`; `cave`/`wind` bed low | Original `[18]` |
| 19 | 44.47–46.97 | Alone there, I yelled, "I'm sad," at the rock wall. | `wide` −22°→18°, FOV 52→46 → keep small figure vs blank wall | Small me facing tall empty rock wall, arms out: `"I'm sad."` Dust settles; no villager, no Mum, no glow | Contrast solo shouting vs `[08]` telling someone | VO | VO `"I'm sad"` + short quarry slap-back; music drops to `drone` at 1.2 s | Original `[19]` |
| 20 | 46.97–49.70 | Nothing returned. My pickaxe bounced back and bonked my knee. | `dutch` −20°→12°, roll −10°→−13°, FOV 46→38 | Socket still empty in rubble; frustrated pick jab rebounds off stone (`shake` 2 f light) onto knee; hop + grimace | Prove solo keywords fail + release laugh | VO | `clank` rebound at 1.05; `bonk` at 1.25; `stomp` hop at 1.6; `power_down` soft | Original `[20]` |
| 21 | 49.70–52.33 | At home, I plugged the gaps and tied trapdoors over them. | `three_quarter` (cut:true) −30°→−16°, FOV 44→40, `old-lane` | Cobble blocks stuffed into sink socket (`contacts` f<0 pre-placed + one live `place`) and `oak_trapdoor` lashed over jamb gap with `lead` knot | Active try #2: patchwork | VO | `place` ×3 rhythmic; `creak` trapdoor at 1.7; `step_wood`; `rustle` tie at 2.1 | Original `[21]` |
| 22 | 52.33–54.97 | When Mum asked about the doorframe, I gave two thumbs up. | `two_shot` 18°→−16° (right side), FOV 46→42 | Mum leans out kitchen door pointing at bare jamb; I step between her eyeline and hole, raise two rigid thumbs, mouth shut | Nonverbal lie escalation | VO | `boing` tiny at 1.85 on thumbs-up; `creak` door at 0.4; `playful` low | Original `[22]` |
| 23 | 54.97–57.83 | No words, no missing blocks. My plan worked for ten minutes. | `dolly_focus` −42°→24°, FOV 46→38 (sun patch shifts) | Time-pass arc across patched facade: me sitting stiff on chest guarding wall while shadows creep ≥1 m; no blocks fall; smug exhale | False victory before turn | VO | `tick` soft ×4 like passing minutes; `gust` rising at 2.2; `playful` → `tense` | Original `[23]` |
| 24 | 57.83–60.63 | Then thunder crossed the hill. Mum found our plank by the gate. | `24a` `low_angle` sky/lane → `24b` `ots_right` behind Mum at gate | Sky darkens (`old-lane-storm` variant on motivated cut); Mum spots marked plank leaning by cart wheel and kneels to lift it | Re-unite Mum + motif under deadline | VO | Distant `boom` at 0.25; `gust` at 0.6; `scrape` plank lift at 1.9; `wind` bed | Original `[24]` |
| 25 | 60.63–62.87 | She touched our marks and whispered she was fine too. | `face_closeup` (Mum) 12°→−8°, FOV 40→36 | Mum's thumb traces red then teal notch; looks up at me with `sad`→forced `happy` mask I recognize | Mirror wound: she pretends too | VO | `tense` drops nearly out; `plink` first rain at 0.4/1.1; cloth `rustle` at 0.8 | Original `[25]` |
| 26 | 62.87–65.63 | Three kitchen blocks blew out. Half the roof opened to rain. | `macro_spectacle` crane 22°→12°, FOV 56→48 (`shake` on blows) | Three kitchen bricks burst outward in sequence (`cutaway` + `items`), then roof beam/stair cells over half the kitchen drop away; rain pours through dark hole | Mid-climax payoff of Q1 at max cost | VO | `boom` near at 0.2; `break` ×3 at 0.35/0.55/0.75; `debris` shower; `crack` beam at 1.55; rain `splash`/`plink` bed | Original `[26]` |
| 27 | 65.63–68.27 | Rain hit our chests while Mum grabbed her soup pot off the table. | `high_angle` interior-door cut 28°→22°, FOV 50→44 | Water streams (`FluidSpec` short falls) onto roped chests inside threshold; Mum snatches warm soup pot off table as ceiling dust falls | Make loss domestic & specific | VO | `splash` ×3; `clank` pot grab at 1.85; `creak` ceiling at 2.2 | Original `[27]` |
| 28 | 68.27–70.90 | Watching her pretend for me, I grabbed the plank and ran. | `reaction_closeup` me → `lead_front` run (cut at `"grabbed"`) | Close on me seeing her forced smile crack; hard cut to me yanking plank from her side gently / from gate and sprinting off path | Internal turn without theme speech | VO | `heartbeat` single low pair at 0.2/0.7; `scrape` plank grab at 1.25; `step_stone` run ×4; `tense` out | Original `[28]` |
| 29 | 70.90–73.37 | Past the well, past the shut stalls, straight to her porch. | `lead_front` track + oak-post `wipe_out`→`wipe_in` to `porch-row` | Camera leads run ≥2.8 m past market well & shuttered stalls (`market-forge` storm) into friend's lane; plank under arm, soaked hair | Travelling shot across zones | VO | `step_stone` fast ×6; `gust`; `creak` shutters; music `none` from 72.5 s | Original `[29]` |
| 30 | 73.37–76.07 | She opened the door, arms crossed. This time I didn't smile. | `two_shot` across threshold −20°→10°, FOV 44→40 | Oak door opens (`doors` raw): friend in dry warm doorway, arms crossed, guarded; me on wet step holding plank sideways, face bare `sad`/`worried` | Mask-off staging; start sad track | VO | **`in_this_town_sad.m4a` starts** (`loop:false`); `creak` door at 0.2; rain hush; no ding | Original `[30]` |
| 31 | 76.07–78.87 | "I'm not fine. I don't want to move, and I'll miss you." | `face_closeup` me 8°→−6°, FOV 42→38 (slow push ≤0.6 m) | Direct vulnerable look to her (just off-axis), rain drip off hair, plank held loose between us; no grin | Flip line 1 (`"I'm fine"` → `"I'm not fine"`) | VO | Voice forward; rain `plink` far; **zero SFX on words**; sad track −15 dB | Original `[31]` |
| hold-31 | 78.87–80.37 | — (`# clip 07-mercy wait 1.5`) | Hold last frames of `31` → cut on breath to `32` insert | 1.5 s real silence: my wet hand loosens on plank; rack/hold to her eyes softening | Let confession land | `—` (clear captions) | Only room/rain tone + sad chord; no VO, no pop | `narration.py` `wait 1.5` |
| 32 | 80.37–83.07 | She looked at our wet marks and pulled me under the awning. | `prop_closeup` notches → widen `two_shot` under awning | Her thumb wipes rain off red/teal notches; she steps back and draws me by plank end into dry amber porch pool | Forgiveness shown as shelter + shared hold | VO | `scrape` thumb on wet wood at 0.3; `step_wood` ×2 at 1.4; rain muffles under roof | Original `[32]` |
| 33 | 83.07–86.10 | "Me too," she said, taking the plank. "I cried on my toast." | `two_shot` 16°→−12° (dry porch, 1.8 m), FOV 44→40 | She takes left end, I keep right; `happy_tears` flicker on both; tiny embarrassed laugh on `"toast"` | Shared hurt + earned warmth | VO | Soft `step_wood` shift at 0.8; no `chime`/`ding`; sad melody carries | Original `[33]` |
| 34 | 86.10–89.13 | We carried the plank home, and I told Mum the new house scared me. | `follow_rear`/`three_quarter` (cut:true) on `old-lane-storm` | Pair arrive side-by-side holding plank between them; at doorway I face Mum (still clutching pot) and admit fear | Pay `[08]` plant on protagonist | VO | `step_stone`→`step_wood`; `gust` easing; sad track continues | Original `[34]` |
| 35 | 89.13–92.23 | A roof beam slid back. She set down her soup pot. "Me too." | `low_angle` beam return → `35b` `two_shot` Mum & me at table | Oak roof beam slides into open slot (`items` return + `cutaway` f1) stopping one rain stream; Mum sets pot down (`clank` soft), turns: `"Me too."` | Truth → tangible shelter; plant final soup | VO | `scrape`+`place` beam at 0.45; `clank` pot at 1.55; rain inside thins | Original `[35]` |
| 36 | 92.23–95.33 | Our kitchen bricks clicked home while the baker and smith loaded the last chest. | `pull_back` 12°→−12°, FOV 40→52 | Three kitchen bricks seat one-two-three (`contacts`/return arcs); through open door behind them baker & smith hoist last chest onto cart | Close Q1 + community helps without bending rule | VO | `place` ×3 at 0.35/0.65/0.95; `creak` cart at 2.1; `step_wood` | Original `[36]` |
| 37 | 95.33–99.27 | Across the river, my feet hung off the new bed. The window faced the wrong hill. | `high_angle` (cut:true, sunrise `new-cottage`) → tilt to window | Morning gold: my sneakers stick past short bed end; camera tilts past bare side post to pine hill outside window instead of old river street | Show move happened; honest cost remains | VO | `hope` under `in_this_town_sad` tail (single track continues); `creak` bed at 0.4; `room`/`sky` bird | Original `[37]` |
| 38 | 99.27–102.00 | When Mum asked how I slept, I said I missed our old street. | `two_shot` at new bedside −18°→12°, FOV 44→40 | Mum pauses at door with folded blanket; I sit up, no forced grin, say it plainly; she nods and sits beside me | Prove new habit in ordinary moment | VO | `rustle` blanket at 0.3; `creak` bed sit at 2.1; no magic SFX (nothing breaks) | Original `[38]` |
| 39 | 102.00–104.20 | Then my friend knocked with warm bread from the baker. | `over_shoulder` behind me at new door (134°→122°), FOV 44→38 | Knock → door opens on friend on sunrise step holding cloth-wrapped bread (`item/bread`) & chalk stub; steam wisps | Friend crosses into new life | VO | `thud` knock ×2 at 0.15/0.45; `creak` door at 0.9; `rustle` cloth at 1.6 | Original `[39]` |
| 40 | 104.20–106.67 | We hung our plank by the new door and marked her height. | `prop_closeup` 14°→−8°, FOV 42→36 | Old red/teal notched plank mounted beside new jamb; friend stands straight while I add one fresh teal tick level with her head; both grin | Rhyme `[12]`–`[13]` with new chapter | VO | `place` mount at 0.25; `clank` tack ×2; `scrape` chalk tick at 1.85 | Original `[40]` |
| 41 | 106.67–109.57 | Mum's soup needed salt. We said so, and nothing fell on us. | `wide` family table (one of only two wides for truth end), FOV 50→46 → hold | Around small table: Mum with pot, friend tasting spoon & grimacing, me shaking salt, Mum laughing in agreement; ceiling & walls fully intact in warm frame | Flip line 1: honest complaint = safe house | VO | `clank` spoon/bowls ×2; `rustle` salt shake; warm laugh breath; sad track resolves | Original `[41]` |
| 42 | 109.57–111.90 | Subscribe if you've ever said you were fine. | Hold `41` warm wide → `fadeBlack` last 12 f | No new pose pop: friend passes bread basket toward lens, red/teal plank visible through open door; gentle fade | Post-payoff CTA only | VO | Music tail −18 dB fade; **no `pop`/`ding`**; `fadeBlack` | Original `[42]` (CTA after payoff) |

---

## 8. Shot cards (key frames; rest follow same McShort card fields)

Lens column uses **vertical FOV** from `scripts/mcshort/cam_director.py`; physical clearance `>1.2 m` from faces/walls, exterior cams `z ≥ wallZ + 0.35`, close-up solo `look:"cam"` only when `|az| ≤ 22°`, pair shots 1.6–2.2 m or depth-stacked OTS (`±124–136°`). Never use `"rise"`; only player rigs crouch.

- **01 · Hook / protective panic:** Full→medium `three_quarter` · az −30°→−14°, el 5°→3°, FOV 44→40, focus `me` chest/face with brick arc in foreground plane · `push` + arc 0.12 (`inOut`), hard cut to `02` · Continuity: `old-lane` whole set with per-shot `cutaway` sink cell from f0 (result-flash); `items` brick starts pre-airborne `[x,1.9,z]` f0→land f14 so motion exists at f0; Mum + cart ≥5 m deep at gate; `me` shirt red reads against pale mortar.
- **02 · Rule count / proof:** Wide top-down `overhead` · az 0°→18°, el 56°→48°, FOV 54→50, focus fallen brick + boot + socket line · `hold` with tilt · Continuity: same brick rest pose matches `04b` landing spot; differs from `01` in size, height, side.
- **04 · Lie / cause:** `04a` close `face_closeup` (az 14°→−10°, el 2°→0°, FOV 42→36) → `04b` low `low_angle` on sink wall (az −24°→−12°, el −6°→−10°, FOV 42→36) · internal `move:"cut"` on word `shot` (`maxCuts:1`) · Continuity: `cut:true` from `03` resets timeline to intact wall; `cutaway` brick cell f≈39 + `items` toss 20 f arc 0.8; no actor teleports mid-take.
- **08 · Cure plant / relief:** Full `two_shot` baker + `vkid` · az −18°→14°, el 4°, FOV 46→42, focus fork handoff then chimney depth · `orbit` · Continuity: daughter stays 1.4 m beside oven; returning brick follows exact `[06]` fall cell back; villagers emote via head tilt + prop, no player-only crouch.
- **12–15 · Motif & rupture / hope → hurt:** `12` `prop_closeup` (FOV 42→34) → `13` `ots_left` behind `me` (az 136°→124°, FOV 44→38) → `14` flipped-side `reaction_closeup`/`face_closeup` (az −12°→8°, FOV 40→36) → `15` low plank pop → ground slap · hard cuts, ≤2 face close-ups in a row · Continuity: plank is a real thin oak-plank box prop (`items`/`block` scaled [0.22,1.45,0.08] or custom prop box) mounted at jamb anchor in `anchors.json`; red left / teal right notches never swap sides; screws drop on `15`, jamb stays bare through `36`.
- **19–20 · Solo test / lonely → comic shrug:** `19` wide `wide` (FOV 52→46) isolating `me` against quarry wall → `20` `dutch` (FOV 46→38, roll −10°→−13°) · hard cut · Continuity: `quarry-cut` contains **only** `me` (no offscreen witnesses); `iron_pickaxe` right hand; knee bonk uses `shake` ≤2 f, no mud tint.
- **26–27 · Storm peak / helpless:** `macro_spectacle` crane (el 22°→12°, FOV 56→48) exterior → `high_angle` (el 28°→22°, FOV 50→44) interior cut · `cut:true` into `old-lane-storm` at `24` (same voxel via `Stage.write_variant`, darker sky/fog) · Continuity: exact 3 kitchen cells + half-roof cells listed once in `build_autokey.py` constants and reused in `27`/`35`/`36`; `FluidSpec` rain falls only through opened cells; `mudTints` remain 0 pre-contact.
- **30–33 & hold-31 · Confession & mercy / bare → safe:** `two_shot` threshold (FOV 44→40) → `face_closeup` me (az 8°→−6°, FOV 42→38, lead ≥1.5 m so no torso clip) → 1.5 s hold → `prop_closeup` wet notches → dry porch `two_shot` (1.8 m, FOV 44→40) · Continuity: `porch-row` awning geometry gives real dry floor; rain SFX low-pass/volume drops when both step under roof; no hug clone—each holds one end of plank; zero SFX stingers on `31`–`33`.
- **35–36 · Restoration / earned relief:** `low_angle` beam slide → `two_shot` pot set-down → `pull_back` (FOV 40→52) · Continuity: only `[34]` (my truth) returns beam and `[35]`–`[36]` (Mum's `"Me too"`) returns kitchen bricks; baker + smith load chest in background so magic never triggers off non-homeowners.
- **37–42 · New home / tender → warm:** `high_angle` feet off bed → bedside `two_shot` → OTS door knock → `prop_closeup` new teal tick → warm `wide` table → `fadeBlack` · Continuity: sunrise `new-cottage` window faces pine hill (−X) rather than river (+Z); plank carries identical old notches + one new teal tick; CTA adds no new camera move over confession, only slow hold + fade.

---

## 9. Cast, sets & real engine assets

### Cast (`CAST` dict in `anim/build_autokey.py`)
| Role | Engine spec | Height | Notes |
|---|---|---:|---|
| `me` | `{"mob":"player","skin":"wide/itt_red"}` | 1.8 | Red shirt = red height notches; carries close-up `expr` |
| `mum` | `{"mob":"player","skin":"wide/server_mom"}` | 1.8 | Teal sweater; player face needed for `[25]` mirror mask & `[35]` `"Me too"` |
| `friend` | `{"mob":"player","skin":"wide/itt_girl"}` | 1.8 | Teal height notches; `worried`/`sad`/`happy_tears` |
| `baker` | `{"mob":"villager","overlays":["type/plains","profession/butcher"]}` | 1.95 | Apron silhouette; emotion via peel/fork/head tilt |
| `vkid` | `{"mob":"villager","overlays":["type/plains"],"baby":True}` | 1.0 | Baker's little girl; fork handoff |
| `smith` | `{"mob":"villager","overlays":["type/plains","profession/armorer"]}` | 1.95 | Mask silhouette; dropped tongs + one-boot hop |
| `chicken1` (opt.) | `{"mob":"chicken"}` | 0.7 | Ambient market life only if staging stays clean |

### Sets (`sets/build_sets.py` — `Stage` + `write_anchors` + `spots.json`)
1. **`old-lane`** (+ `old-lane-storm` via `Stage.write_variant` same voxel, storm sky/fog): L-shaped cottage lane open +Z; brick cottage south wall `z=-2.2` (`sink brick` anchor `[x=-3.5,y=1,z=-2]`), kitchen 3-brick run `[-2..0,y=2,z=-2]`, half-roof beam/stair cells above kitchen; jamb plank anchor at `x=-1.6`; diagonal path `[0,0,-1]→[3.2,0,3.4]` (≥2.8 m clear), gate + handcart at `[3.2,0,3.2]`; motivated oak wipe pillar at lane mouth. Sky/storm water only via per-shot `FluidSpec`/`items`, never baked duplicate geometry.
2. **`market-forge`** (+ storm lighting reuse): dogleg market bend; bakery oven + brick chimney `[8.5,y=3..4,z=-3]` with 2 removable cells; woodpile landing zone; well `[10.5,0,2.2]`; forge across dogleg `[13,0,-1]` with removable lintel `[13,2,-0.8]`, anvil & straw landing; shutterable stalls for `[29]`.
3. **`quarry-cut`:** stepped stone dead end + rubble apron + oak wipe pillar at entry; no house cells to restore, making `[19]`–`[20]` solitude unambiguous.
4. **`porch-row`:** friend's cottage with `Stage.add_porch` + deep awning over 2.2 m dry deck, warm lamp, oak door (`raw.doors`), rain lane in front.
5. **`new-cottage`:** across-river sunrise room/porch; short bed with foot overhang toward +Z cam; window framing pine hill (−X); blank jamb anchor for plank; small table for pot/bowls/bread.

### Vanishing / returning block mechanism (verified `src/minecraft/types.ts:75–170` + reference `items`)
- **Eject:** per-shot `cutaway: [{cells:[[x,y,z]], f0:f_pop}]` hides the exact wall cell on `f_pop`; `items:[{"block":"bricks","f":f_pop,"from":[x+0.5,y+0.5,z+0.5],"land":[lx,0,lz],"toss":18,"arc":0.8}]` throws the real block; `bursts` mortar motes + `break`/`debris` SFX sell impact. Subsequent shots on the same set keep those cells in `cutaway` from `f0:0` so holes persist.
- **Patch:** `contacts:[{"f":-1,"at":[x,y,z],"block":"cobblestone","hiss":false,"hot":0}]` pre-seats cobble plugs; trapdoor cover uses a placed trapdoor block/item + `lead` knot prop; `[26]` ignores plugs for the newly blown kitchen/roof cells so patch continuity isn't contradicted.
- **Return:** reverse `items` arc into the cell over 12–16 f with `cutaway` `f1:f_seat` (or `contacts: [{"f":f_seat,"at":[x,y,z],"block":"bricks","hiss":false,"hot":0}]` for click-in) + `scrape`/`place`.
- **Vanilla textures to confirm after `npm run setup:assets`:** `block/bricks`, `block/oak_planks`, `block/oak_trapdoor`, `block/cobblestone`, `block/chest`, `block/anvil`, `item/iron_pickaxe`, `item/lead`, `item/bread`, `item/bowl` (soup pot = iron cauldron/pot box prop or `block/cauldron` carried prop). Never use unverified `rival.png` (does not exist).

---

## 10. Captions & audio / SFX plan (`SOUND.md` + `sound.py`)

- **Captions:** `mc-pixel` UPPERCASE white w/ black outline at `y:0.715`, `default` shader, word-timed from aligned `words.json`; clear caption on `hold-31`; no drawn text inside sets (height marks are colored notches, not letters). Optional 0–3 s top hook pill `ONE LIE, HALF A HOUSE` stays in caption/UI layer, never in voxel set.
- **Music (`music.sections`, `from` = real cue IDs, first section = first cue):**
  - `01`: `mood:"town"`, `InThisTownMusic.aac` gain ≈ `-16`
  - `05`: `mood:"playful"` (bakery/forge gag) → `10`: `mood:"curious"` (`-1 dB`)
  - `18`: `mood:"grind"` (`-2 dB`, light) → `19b`/`20`: brief `drone` dip on solo shout fail → `21`: `playful` low → `24`: `mood:"tense"` (`-1 dB`)
  - `29` (last ~0.9 s before porch): `mood:"none"` breath as door approaches
  - `30`: `{"from":"30","track":"in_this_town_sad.m4a","loop":false,"gain":-15.5}` — single play through `[42]` (`~38.5 s` estimated window from `73.37 s` to `111.90 s` ≤ `39.2 s`; re-check after TTS alignment—if aligned window >39.2 s, move `from` to `"31"`, ~35.5 s). No second sad-track restart; fade tail into `fadeBlack`.
- **Beds:** `village` (`01`–`23`), `wind` + rain `plink`/`splash` (`24`–`36`; no separate rain bed exists in `sound.py`), muffled `room` under awning (`32`–`33`), `room` + `sky` (`37`–`42`).
- **SFX density & placement:** ~75–85 scheduled events across ~112 s (~40–45/min) driven by real motion: walk/run `step_stone`/`step_wood`/`step_grass` bursts with `repeat`/`every`, chest/rope/cart `creak`/`rustle`, brick `break`/`debris`/`thud`/`scrape`/`place`, pie peel `thud` + `crackle`, fork/pot `clank`, pick `dig`/`clank` + `bonk`, thumbs-up tiny `boing`, storm `gust`/`boom`/`plink`/`splash`, door `creak` + knock `thud`. Every timed entry uses **`at`** (seconds from cue start), never `offset` (silently ignored); `riser`/`rewind` avoided unless end-aligned.
- **Restraint rules:** voice sits ~14 dB over bed; target ≈ `-14.8 LUFS`, true/sample peak `≤ -2 dB`; **no** `pop`, `ding`, or `chime` on `[31]`–`[33]` confession or `[42]` CTA; `"I'm fine"` lines stay intelligible and dry. Single-narrator TTS reads quoted lines per channel convention; acting contrast comes from direction/pause, not extra unprovisioned voices.
- **Build:** after aligned voice + `shots.json`, run `npm run sound -- build in-this-town-saying-im-fine-cost-me-half-my-house` → `public/audio/<film>/mix.mp3`, `sound.lock.json`, `out/sound/<film>/{effects.txt,timeline.png}`; inspect that `at` times land on impacts, not uniformly on cue starts.

---

## 11. Six-point Retention Audit & honest weaknesses

1. **0–2 s specific loop:** Opens mid-bounce with a brick off our own wall, packed chests, and moving cart while line 1 names the cost (`half my house`). Premise + personal stake land by `9.8 s`; picture changes across first 2 s (orbit + falling brick/dust → top-down insert).
2. **Overlapping questions:** Q1 (how does "fine" break a house?) pays at `[04]` just as Q2 (why moving / what is he hiding?) and Q3 (plank / best friend) open; Q4 (do patches + silence work?) bridges 42–58 s and closes into the bigger storm failure; Q2/Q3 close at `[31]`–`[40]`.
3. **Mute-readable plot:** Chests/cart = move → lie = flying brick/hole → baker tells daughter = brick returns → grin at friend = shared plank rips out → she leaves → quarry shout alone fails → trapdoor patch + thumbs-up → Mum touches plank & lies = roof opens → soup pot saved → plank carried to porch → no smile + two-end hold under awning → beam/bricks return as chest loads → new bed/new hill → plank on new door + salt shake with intact ceiling.
4. **Physical emotion + real silence:** Emotion is carried by thumb over red notch, stopped smile, plank left at gate, Mum's mirrored mask, saving the soup pot, dropping the grin at the door, and stepping under the awning; `wait 1.5` gives a true breath with cleared captions and zero stingers.
5. **Zero AI tells:** 0 `!`, 0 dashes/semicolons/colons, 0 `-ly` adverbs, 0 catalog kill words (`delve`/`testament`/`vibrant`/`nobody knew`/etc.), no negative-parallelism slogan, no `"Wait."`, no lesson speech; max cue 15 words, no sentence >18 words; `"I'm not fine"` is the required literal flip of the format phrase, paid by action rather than a moral.
6. **Planted / rhymed final image:** Line 1's `"I'm fine"` flips to `"I'm not fine"` (`[31]`) and then to ordinary honesty (`soup needed salt`, `[41]`) while the `[12]` doorframe plank rhymes at `[40]` on the new door with a fresh teal mark. CTA follows the payoff; `fadeBlack`.

**Honest remaining weaknesses / risks before render:**
- **TTS drift:** Estimate is 111.9 s (~6.1 s under the 118 s short ceiling). Slower TTS or longer aligned pauses could push past 118 s; pre-identified trims in header preserve all plants.
- **Two-step hook chronology:** `[01]` flashes the landed brick before `[03]`–`[04]` shows its cause thirty seconds earlier. Mute clarity depends on `[03]` opening on an *intact* sink wall and sunny light; verify on the smoke contact sheet. If confusing, swap `[01]` visual to the `[04a]→[04b]` live ejection (Option C) with zero VO change.
- **Thin custom prop:** The 1.45 m notched plank needs a crisp voxel/prop mesh with red/teal notch pixels readable at 1080×1920; verify in `smoke` close-up `[12]`/`[15]`/`[40]` so it never reads as a generic stick.
- **Rule boundary at `[09]`/`[25]`:** Smith's `"fine"` (shortened from `"I'm fine"`) must still read as the same polite lie, and Mum's `[25]` `"she was fine too"` should be lip/talk-cued clearly on her `"fine"` so the 3-brick blowout is unambiguous.
- **Local sandbox gaps:** `ffmpeg`/`ffprobe`, `numpy`, `PIL`, `edge_tts`, `pocketsphinx`, `node_modules`, populated `public/`/`mc-assets` are absent locally, and local `node v22.22.3` is below `package.json` `>=24`. So timing is **estimated**, not TTS-aligned; `sound.py`/`thumbnail.py`/Remotion smoke & full render need dependency provisioning (`nice -n 19` locally for light checks) and **GitHub Actions** (`.github/workflows/render.yml`) for full/patch renders. No MP4 or rendered-frame self-review is claimed yet.
- **Next step on your "yes":** scaffold via `npm run new -- "In This Town, Saying \"I'm Fine\" Cost Me Half My House" --topic in-this-town` (`new_short.py` has **no** `--cut` flag; `title --topic` only), replace starter `build_sets.py`/`build_autokey.py` with this packet, provision TTS/alignment + `numpy`/`PIL`, run `stage` (`scripts/mccheck/gate.py`: 0 FAILs incl. `CAST_POP`/`FACING`), `smoke`, `typecheck && check`, then dispatch GHA render + `thumbnail.py` and do frame-based review before starting Film 2's build.
