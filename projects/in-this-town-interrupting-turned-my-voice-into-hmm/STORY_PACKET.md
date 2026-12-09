> **2026-12-09 OWNER VERDICT — REJECTED AT IDEA STAGE:** *"hmm they sound not that interesting in my opinion"*. Etiquette-habit curse with predictable confession/listening cure. **Do not build or re-pitch**; kept only as a logged negative example (see `topics/in-this-town/OWNER.md`, 2026-12-09 log).

# Film 2 Story Packet — *In This Town, Interrupting Turned My Voice Into Hmm*

**Status:** Pre-production packet for owner script approval (queued second; build only after Film 1 ships).
**Slug / CompId:** `in-this-town-interrupting-turned-my-voice-into-hmm` / `InThisTownInterruptingTurnedMyVoiceIntoHmm`
**Cut:** `short` (1080×1920 @ 30 fps) · **38 cues** · **429 spoken words** · **`narration.py --estimate`: 101.23 s + `wait 1.3` = ~102.53 s** (short window 60–118 s; ~15.5 s headroom).
**Estimator note:** `audio/{timing.json,words.json}` come from `--estimate` (256 WPM model; max internal gap 0.21 s) and `anim/shots.json` holds estimator placeholders only. Re-anchor all cue times after real TTS + `--require-alignment`.
**Shared benchmark fixes & 22-idea pool:** see Film 1 `STORY_PACKET.md` §§1–2 (this concept scored **19/20**: Click 5 · Fresh 5 · Deliverable 4 · Ours 5).

---

## 1. Distinctness & collision check

- **Engine:** Social turn-taking → vanilla villager `"hmm"` + trading reflex. Comedy-first Minecraft logic (villagers hear `"hmm"` and try to trade emeralds) that turns urgent when the warning he talked over was about his little brother.
- **Not a clone of:** `my-brother-got-bitten` (no bite/infection; hazard is a rotten mill-stream footbridge + runaway chicken), `mc-villager` / `short22` (no zombify-cure tutorial or torch fix), `except-me` (no green outcast/rain-hug/shoulder ride; ending gives the friend the interrupted turn), Film 1 (no vanishing house, moving day, storm roof, or height plank; different setting spine: market → library → coop → mill road → stream → next-morning make-up turn → breakfast loop).
- **Rule contract:**
  1. **Cut someone off mid-turn → your next spoken attempt comes out `"hmm"`** (`[01]`–`[02]`, `[04]`–`[05]`, `[13]` relapse) and nearby villagers react as if you initiated a trade (`[03]`, `[05]`, `[36]`).
  2. **Cure:** Stop talking and let the other person reach the end of what they're saying (`[07]`–`[08]` guard + librarian plant; `[20]`–`[25]` hands over mouth while friend finishes → normal voice).
  3. **Red herrings fail:** Well water (`[10]`–`[11]`) and a two-emerald cleric splash potion (`[12]`) don't cure a listening problem; interrupting the librarian re-triggers it (`[13]`).
- **Cast/asset honesty:** No `villager_hmm` audio file exists in `sound.py`'s 58 SFX; `"hmm"` is spoken **on-beat by the TTS narration** (single-narrator channel convention) and sold visually by mouth snap-shut + villager head-whip + tiny `boing`/`blip` + `coin`/`coins` on emerald offers. No `cluck` SFX exists either—chicken business uses `rustle`/`swish`/soft `bonk`. Ordinary `item/lead` and sleeve catch are physical props; **never** route them through `TownRuleProps.tethers` (which draws a glowing magic chain).

---

## 2. Packaging (`packaging`)

- **Chosen title:** `In This Town, Interrupting Turned My Voice Into Hmm`
  - Alt A (more explicit villager read): `In This Town, Interrupting Made Me Talk Like a Villager`
  - Alt B (curiosity): `In This Town, I Interrupted Her Once and Could Only Say "Hmm"`
  - Chosen wins: shortest setup, exact comedic sound in the title, first-person cause → effect. Alt A is the strongest A/B if feed viewers don't parse `"Hmm"` as villager audio with sound off; the thumbnail supplies the villager/emerald visual.
- **Thumbnail (`scripts/thumbnail.py` only):**
  - **Frame:** staged `market-well` beat around `[03]`: `me` (`wide/itt_red`) big in center, `shock` face, hands half-raised to mouth, three fanned speech cards sticking out of pocket; two villagers crowd both sides shoving bright `emerald` items toward him; `friend` (`wide/itt_girl`) mid-turn pointing urgently down the road behind him. Withholds the listening cure and the brother/mill turn.
  - **Header:** `--line1 "I CUT HER OFF" --line2 "NOW: HMM?"` (`--line1-color white --line2-color green`, verified in `thumbnail.py` `COLORS`: `white, red, gold, green, aqua`). Alt: `"SPEECH DAY"` / `"HMM-HMM"` (`white` / `gold`).
  - **Command (after smoke/stage):** `python3 scripts/thumbnail.py --layout full --comp InThisTownInterruptingTurnedMyVoiceIntoHmm --frame <verified_frame> --line1 "I CUT HER OFF" --line2 "NOW: HMM?" --line1-color white --line2-color green --pos top --out thumbnails/thumb_in_this_town_interrupting_turned_my_voice_into_hmm.png` (needs `PIL` + Remotion or `--raw` from GHA still).
- **Moving first frame (0.00–2.00 s):** Frame 0 already moving: camera arcs across the carrot stall as `friend` points down the road and I lean across her mid-brag, fanning three `paper` cards; carrots rock on the stall scale; on `"hmm"` (`[01]` tail / `[02]`) my grin freezes and two villagers whip around in `[03]`.
  - **Three layers:** **SAY** interrupting turned my next word into `"hmm"` · **SHOW** me stepping over her gesture, mouth snapping into `"hmm"` as villagers turn · **TEXT** `I TALKED OVER HER: HMM` (5 words, 0–3 s UI safe zone; body uses standard VO captions).

---

## 3. Story craft (`story-craft`)

- **Premise:** A kid who keeps talking over his best friend gets cursed so every interruption turns his next word into `"hmm"`—right before his speech-day shot—until he realizes the warning he kept stepping on was that his little brother followed their runaway chicken to a rotten mill-stream bridge, and the only way to get his warning voice back is to finally hear her out.
- **Emotional wound / flaw:** Wanting the floor (speech-day brag) more than hearing the person in front of him; his friend has already tried four times to tell him and is exhausted from not being heard.
- **The 5-second core moment (`[24]`–`[26]` + `wait 1.3`):** Loose bridge plank cracks into the stream; 1.3 s of held breath with his hands finally off his mouth; he opens it and real words come out—"Stay on the dry stone." Across the water his little brother waves from the last dry pier, hugging their chicken.

### But / Therefore chain (13 beats)
1. At the carrot stall I talk over my friend → **therefore** my word comes out `"hmm"` and two villagers shove emeralds at me.
2. She points down our road → **but** I keep bragging about speech day → **therefore** `"hmm-hmm"` draws three more villagers, and she presses my brother's lead into my hand and walks off.
3. I had seen the guard fold his arms, let the librarian finish, and get his words back → **but** I polished my three speech cards instead → **therefore** I chase Minecraft-item fixes.
4. Well water over my head → **but** my opener still goes `"hmm"` → **therefore** I spend two emeralds on the cleric's potion.
5. Purple fizz → **but** opener still `"hmm"` → **therefore** I ask the librarian, **but** interrupt him too, and the school bell rings while I'm wiping fizz.
6. Cutting home for spare cards, I find the chicken gate open + tiny prints across spilled seeds → **therefore** the lead in my hand clicks with my friend's interrupted warning; I run to her on the library steps.
7. She says she tried four times: he followed my chicken toward the mill → **therefore** I drop my speech cards into the return chest (choosing brother over floor time) and clamp both hands over my mouth.
8. Past wheat bend and pines she explains: old mill bridge, high stream, rotten boards; he couldn't hear her over water → **but** I keep listening instead of cutting in → **therefore** her last word lands as a loose plank cracks into the stream.
9. Held silence → **therefore** my real voice returns: `"Stay on the dry stone."` → **and** my brother waves from the last dry pier hugging the chicken.
10. She braces at the bank post while I lay three planted spare planks across → **but** one dips under my boot → **therefore** she catches my sleeve and I reach them; brother grabs my neck, chicken flaps in my face, and we get back onto the bank.
11. Soaked, I tell her she can cut me off whenever she wants → **but** she warns `"Mine go on forever"` → **therefore** apology lands as earned banter, not a lesson.
12. Next morning the teacher lets me make up speech day → **but** when called, I give my turn to my friend → **therefore** she tells the whole rescue and nobody speaks until she finishes (flips line 1's interruption).
13. At breakfast my brother cuts Mum off → `"Hmm"` → two villagers outside our window turn → `"He'll learn,"` sliding him my crusts → CTA after the loop gag.

### Open-loop map (estimated seconds, incl. +1.3 s hold)
```
time →     0s       15s       25s       40s       52s       65s      68s      86s     103s
Q1 why "hmm"/cure? ●━●[02-03 proven]──●[07-08 cure plant]──●[10-13 fixes fail]━━●[20-25 listening → voice back]
Q2 her warning      ●[02/04 points down road]━━━━━━━━━━━━━━━●[15-18 open coop + "tried four times"] (closes into Q3)
Q3 brother safe?                        ●[06 lead]━━━━━━━━━━●[16-18 mill]━━━━━━━━━━●[26 pier]━━●[27-29 bank rescue]
Q4 speech turn / ego     ●[04,09 cards/noon bell]━━━━━━━━━━━●[19 drops cards]━━━━━━━━━━━━━━━━━━●[32-34 gives her turn]
Q5 loop gag                                                                                    ●[35-37 brother "hmm"]
```

### Plant / payoff table
| Plant | First seen | Reminder / turn | Payoff |
|---|---|---|---|
| Friend pointing down road + cut-off warning | `[02]`, `[04]` | `[06]` walks off with brother's lead left in my palm | `[18]` `"I tried four times… followed your chicken toward the mill"`; `[21]`–`[23]` road landmarks |
| Villager emerald reflex | `[03]` two villagers, `[05]` three more | `[12]` costs me two emeralds at cleric | `[35]`–`[36]` brother says `"Hmm"` and two villagers outside window turn |
| Guard folds arms & lets librarian finish | `[07]`–`[08]` | `[09]` ignored for cards; `[13]` interrupts librarian (relapse) | `[20]` hands clamp mouth; `[21]`–`[24]` hears her to last word → `[25]` normal voice |
| Three speech cards + noon speech | `[04]` brag, `[09]` polish, `[11]`–`[12]` opener | `[14]` bell rings; `[15]` going for spares | `[19]` cards dropped in return chest; `[32]`–`[34]` make-up turn handed to friend |
| Brother's `item/lead` | `[06]` pressed into my hand | `[17]` looked at when coop empty; carried to bank | `[27]` ordinary coil/brace aid at bank post (no magic glow) + `[28]` sleeve catch |
| Runaway chicken | `[15]` swinging gate, `[16]` seeds/prints | `[18]` brother followed it; `[23]` water too loud | `[26]` hugged on dry pier; `[29]` flaps in my face; `[31]` friend takes it |
| Water vs. water | `[10]`–`[11]` bucket cure fails | `[22]` high stream, `[23]` brother can't hear over water | `[24]` plank cracks into stream; `[30]` dripping shoes |
| Spare oak planks by bank post | Visual plant in `[24]` wide (stack beside post) | `[27]` I lift three from that stack | `[27]`–`[29]` laid across gap, one dips, crossing + return crossing |
| Mouth-covering restraint | `[20]` both hands clamp mouth | `[21]`–`[24]` stays covered while she talks (no cut-in) | `[25]` uncovers → normal sentence |

### Color script (one line per act)
- **Act I (`01`–`14`, 0–37 s):** Bright market morning—carrot orange, emerald green, sunny oak; splash of absurd cleric purple during failed fixes.
- **Act II turn (`15`–`24`, 37–66 s):** Warm yard straw → dusty gold wheat bend → cool pine green shadows tightening toward slate-blue mill water.
- **Act IIIa (`25`–`31`, 66–86 s):** Cold blue-white stream foam against dry honey spare planks; wet red shirt + orange-hoodie brother reunion on green bank.
- **Act IIIb (`32`–`38`, 86–103 s):** Clear next-morning school-step gold → cozy cream/wood breakfast warmth; emerald-green gag button into `fadeBlack`.

---

## 4. Hook tournament (`hook-craft`)

Scores: **C**larity / **Cu**riosity / **S**takes / **T**ruth (1–5). **T < 4 = OUT.**

| # | Archetype(s) | Candidate line 1 | C | Cu | S | T | Verdict |
|---|---|---|---:|---:|---:|---:|---|
| H01 | Weird True Fact + Confession | In this town, interrupting turned my next word into "hmm." | 5 | 5 | 4 | 5 | **Chosen** — exact rule, immediate audio/visual gag; `[02]`–`[05]` add stake fast |
| H02 | Visual Spectacle + Result First | In this town, five villagers tried to trade with me because I kept interrupting. | 4 | 5 | 3 | 5 | **Top 3** — exact count (2 + 3 = 5), great mute picture; delays personal voice cost |
| H03 | Stakes First + Confession | In this town, talking over my friend left me saying "hmm" when my brother needed help. | 5 | 4 | 5 | 5 | **Top 3** — biggest stakes up front; gives away that brother needs help before coop reveal |
| H04 | Stakes First | In this town, I had one hour to get my voice back or lose speech day forever. | 4 | 3 | 4 | 2 | **OUT (T<4)** — no one-hour timer or "forever" ban; make-up is granted |
| H05 | Villain | In this town, a witch cursed my tongue for talking over my best friend. | 4 | 4 | 3 | 2 | **OUT (T<4)** — no witch villain; town rule is automatic |
| H06 | Contradiction | In this town, dumping water on your head was supposed to fix a villager voice. | 3 | 3 | 2 | 2 | **OUT (T<4)** — nobody claims water is "supposed" to; it's his dumb guess |
| H07 | Specific Question | In this town, why did a guard folding his arms fix his voice? | 4 | 4 | 2 | 5 | Reject as opener — side character + gives away cure |
| H08 | Challenge / Experiment | In this town, I tried holding my breath until noon to keep my speech. | 3 | 3 | 3 | 2 | **OUT (T<4)** — never happens |
| H09 | Before / After | In this town, my three-card speech became one word: "hmm." | 5 | 4 | 3 | 4 | Good alt; narrower stakes than H01 + `[04]` |
| H10 | Confession + In Medias Res | In this town, I bragged over her warning and paid for it in emeralds. | 4 | 4 | 4 | 3 | **OUT (T<4)** — villagers *offer* him emeralds; he pays two to the cleric, not for interrupting |
| H11 | Behind the Curtain | In this town, the librarian knows the secret nobody tells interrupters. | 3 | 3 | 3 | 2 | **OUT (T<4)** — guard demonstrates it publicly on library steps |
| H12 | Callout | In this town, if you finish people's sentences, villagers think you're one of them. | 4 | 4 | 3 | 3 | **OUT (T<4)** — rule is cutting off mid-turn, not finishing sentences |
| H13 | Countdown | In this town, four interruptions stood between me and my little brother. | 4 | 4 | 4 | 3 | **OUT (T<4)** — "four times" is her attempts to warn him, not his counted interruptions |
| H14 | Weird Fact + Contradiction | In this town, keeping my mouth shut was the only way to get my voice back. | 5 | 4 | 3 | 4 | Strong mid-turn re-hook at `[20]`, spoils cure at frame 0 |
| H15 | Result First | In this town, I gave my speech-day turn to the friend I kept cutting off. | 4 | 4 | 3 | 5 | Warm but low weirdness; better as title alt than frame-0 line |
| H16 | In Medias Res | In this town, a bridge plank cracked just as my friend finally finished talking. | 4 | 4 | 5 | 4 | Strong cold-open moment (`[24]`), but requires rewind to explain `"hmm"` |

### Top 3 full openings (SAY / SHOW / TEXT ≤6 words / NEXT)

- **Option A — CHOSEN (H01 · causal cold open):**
  - **SAY (0.0–2.5 s):** `In this town, interrupting turned my next word into "hmm."`
  - **SHOW:** `three_quarter` arc across carrot stall: friend points urgently down the lane while I lean across her gesture mid-brag with three `paper` cards; stall carrots rock; on `"hmm"` my mouth snaps into a flat square `shock` look.
  - **TEXT (0–3 s):** `I TALKED OVER HER: HMM` (5 words).
  - **NEXT:** `[02]` quick two-shot of me stepping on her sentence → `"Hmm?"` → `[03]` hard whip/cut on `"spun"`: two villagers snap toward me and shove `emerald`s into frame (`coin` + `pop`). By `7.7 s` viewer knows rule + joke + that she had somewhere urgent to point; `[04]` adds speech-day stake before `10.3 s`.

- **Option B — H02 (Villager mob first):**
  - **SAY:** `In this town, five villagers tried to trade with me because I kept interrupting.`
  - **SHOW:** Low `ground_level` push through five villager robes closing around my red shirt, emeralds thrust past lens, my panicked eyes above folded villager arms.
  - **TEXT:** `FIVE VILLAGERS. ONE HABIT.` (4 words).
  - **NEXT:** `[02]` hard cut back twenty seconds to carrot stall interruption → `[03]` first two traders → `[04]`–`[05]` brag → other three join. **Why not chosen:** hides the friend/warning plant behind a crowd gag and needs a rewind; strong thumbnail alternate.

- **Option C — H03 (Brother stakes up front):**
  - **SAY:** `In this town, talking over my friend left me saying "hmm" when my brother needed help.`
  - **SHOW:** Split-depth `over_shoulder` at stall: friend pointing down road foreground-left, me talking over her, and far down the sunlit lane a tiny orange-hoodie brother chasing a chicken out of focus (unseen by me).
  - **TEXT:** `I MISSED HER WARNING` (4 words).
  - **NEXT:** `[01b]`/`[02]` `"Hmm?"` + two villagers spin with emeralds → `[04]` speech brag → `[06]` lead in hand. **Why not chosen:** showing brother in background at second 0 spoils `[15]`–`[18]`'s coop discovery and risks viewers missing a tiny background figure on a phone. Keep H03 as a title/hook A/B only.

---

## 5. Final script (verbatim from `projects/in-this-town-interrupting-turned-my-voice-into-hmm/narration.md`)

```narration
# clip 01-hook
[01] In this town, interrupting turned my next word into "hmm."
[02] At the carrot stall, I talked over my friend and went, "Hmm?"
[03] Two villagers spun around and shoved emeralds at me.
[04] She pointed down our road, but I kept bragging about speech day.
[05] "Hmm-hmm," I said. Three more villagers gathered round.
[06] She pressed my brother's lead into my hand and walked off.

# clip 02-planted-cure
[07] On the library steps, I'd watched the guard go "hmm" and fold his arms.
[08] He let the librarian finish, and his next words came back.
[09] I'd ignored the whole thing to polish my three speech cards.

# clip 03-failed-cures
[10] With noon coming, I dumped well water over my head.
[11] I spat, tried my opening joke, and told the bucket, "Hmm."
[12] The cleric's two-emerald potion fizzed purple. My opener still went, "Hmm."
[13] At the library, I even interrupted the old man explaining the cure.
[14] Then the school bell rang while I wiped fizz off my chin.

# clip 04-empty-coop
[15] Cutting home for spare cards, I found our chicken gate hanging open.
[16] Tiny footprints crossed spilled seeds beside the empty coop.
[17] My friend sat on the library steps. Looking at the lead, I ran over.
[18] "I tried four times," she said. "He followed your chicken toward the mill."
[19] I dropped my cards into the return chest and pointed down the mill road.

# clip 05-listening-run
[20] Then I clamped both hands over my mouth so I couldn't interrupt.
[21] Past the wheat bend, she said he'd reached the old mill bridge.
[22] Past the pines, she said the stream was high and the boards rotten.
[23] She'd shouted from the bank, but he couldn't hear over the water.
[24] Her last word landed as a loose bridge plank cracked into the stream.

# clip 06-voice-back wait 1.3
[25] I opened my mouth, and out came normal words. "Stay on the dry stone."
[26] My brother waved from the last dry pier, hugging our chicken.

# clip 07-bridge-rescue
[27] She braced against the bank post while I laid three planks across.
[28] One dipped under my boot. She caught my sleeve, and I reached them.
[29] My brother grabbed my neck while the chicken flapped in my face.
[30] "Cut me off whenever you want," I told her, dripping on my shoes.
[31] "Careful," she said, taking the chicken. "Mine go on forever."

# clip 08-credit-and-loop
[32] The teacher let me make up speech day the next morning.
[33] When she called my name, I gave my turn to my friend.
[34] She told the whole rescue, and nobody spoke until she finished.
[35] At breakfast, my brother cut Mum off and went, "Hmm."
[36] Two villagers outside our window turned toward the table.
[37] "He'll learn," I said, sliding him my crusts.
[38] Subscribe whenever you're done talking.
```

---

## 6. Timestamped storyboard (8-field table)

Times are `--estimate` cue windows; **`[25]`–`[38]` include the +1.30 s `wait` before `[25]`** (`hold-24` is its visual-only row). All presets/FOVs match `cam_director.py`; SFX names come from `sound.py`'s 58 registered SFX and use **`at`** (never `offset`).

| # | Time (s) | Line (VO / dialogue) | Shot | Visual | Intent | On-screen text | Sound | Source |
|---|---|---|---|---|---|---|---|---|
| 01 | 0.00–2.50 | In this town, interrupting turned my next word into "hmm." | `three_quarter` −30°→−16°, FOV 44→40, `market-well` | f0: camera arcs as friend points urgently down side road; I lean across her gesture mid-brag fanning 3 `paper` cards; carrot scale bounces; on `"hmm"` my grin freezes (`shock`) | Hook + flaw + motion at f0 | Top hook pill `I TALKED OVER HER: HMM` (0–3 s) + VO | `town` −16 dB; `village`/`crowd` far bed; `swish` lean at 0.3; `paper` fan at 0.6; `boing` soft + `blip` on `"hmm"` 1.9 | Original `[01]` |
| 02 | 2.50–5.23 | At the carrot stall, I talked over my friend and went, "Hmm?" | `two_shot` 18°→−14° (flip side), FOV 46→42 | Her hand chops down toward road mid-word; I wave cards over it; `"Hmm?"` pops out, eyes wide; farmer behind stall blinks | Action → interruption → curse | VO | `rustle` sleeve at 0.45; `boing` pitch up at 2.05; `tick` stall scale | Original `[02]` |
| 03 | 5.23–7.67 | Two villagers spun around and shoved emeralds at me. | `whip_pan` 20°→78° blur → `low_angle` on me | Two lane villagers (`farmer`, `mason`) snap heads/bodies toward me on `"spun"` and thrust `item/emerald` arcs into my chest plane | Vanilla mechanic payoff = laugh | VO | `whoosh` whip at 0.35; `pop` ×2 at 1.1/1.25; `coin`/`coins` at 1.3; `step_stone` ×2 | Original `[03]` |
| 04 | 7.67–10.33 | She pointed down our road, but I kept bragging about speech day. | `over_shoulder` behind me (134°→122°), FOV 44→38 | Past my card-waving shoulder: friend tries pointing down road a second time; I block her eyeline tapping `"SPEECH"` stack (no readable text—3 numbered ribbon dots) | Re-open Q2 + name ego stake | VO | `paper` tap ×3 at 1.2/1.45/1.7; `playful` mood enters −1 dB | Original `[04]` |
| 05 | 10.33–12.63 | "Hmm-hmm," I said. Three more villagers gathered round. | `ground_level` −22°→14°, FOV 48→42 | Low through robe hems: `"hmm-hmm"` → three more villagers (`shepherd`, `fisherman`, plains) pivot and close a semicircle holding emeralds | Escalate crowd 2 → 5 | VO | `boing` ×2 at 0.35/0.55; `step_stone` ×3; `pop` ×3; `coins` at 1.8 | Original `[05]` |
| 06 | 12.63–15.00 | She pressed my brother's lead into my hand and walked off. | `prop_closeup` 18°→−8°, FOV 42→34 → tilt `follow_rear` | Coiled `item/lead` pressed flat into my open palm (her hand over mine for 6 f), then she steps past villagers down road; my grin drops | Plant lead + hurt her | VO | `rustle` + soft `thud` palm press at 0.5; `step_grass` receding ×3; `playful` dips | Original `[06]` |
| 07 | 15.00–18.00 | On the library steps, I'd watched the guard go "hmm" and fold his arms. | `medium` (cut:true, earlier-morning insert) −18°→16°, FOV 44→40, `library-steps` | Guard (`wide/sterling`) starts to cut off old librarian (`profession/librarian`), goes `"hmm"`, stops and folds arms pointedly | Plant cure step 1: stop talking | VO | `curious` mood; `blip`+`boing` guard `"hmm"` at 1.9; `rustle` arms fold at 2.4; `classroom`/`village` soft | Original `[07]` |
| 08 | 18.00–20.63 | He let the librarian finish, and his next words came back. | `ots_left` behind guard (136°→124°), FOV 44→38 | Librarian gestures across book to final period-beat nod while guard stays zipped; guard then answers with clear open-handed gesture (normal talk) | Plant cure step 2: hear the end | VO | `paper` page turn at 0.6; soft `place` book close at 1.4; guard talk rhythm, no magic chime | Original `[08]` |
| 09 | 20.63–23.00 | I'd ignored the whole thing to polish my three speech cards. | `prop_closeup` −14°→10°, FOV 42→36 | Foreground: me two steps down buffing three `paper` cards on sleeve, admiring order 1-2-3, guard/librarian blurred up steps behind | Make cure miss his fault | VO | `paper` swipe ×3 at 0.4/0.9/1.4; `sparkle` tiny vain glint at 1.9 | Original `[09]` |
| 10 | 23.00–25.43 | With noon coming, I dumped well water over my head. | `low_angle` (cut:true) −24°→−12°, FOV 42→36, `market-well` well | Bell tower sun high behind; I tip `item/water_bucket` over own head; `FluidSpec` water fall + `splash` burst drenches hair/shirt | Failed Minecraft fix #1 | VO | `grind`/`playful` pulse; `clank` bucket rim at 0.4; `splash` big at 1.2; `plink` drips ×4 | Original `[10]`; `FluidSpec` water |
| 11 | 25.43–28.23 | I spat, tried my opening joke, and told the bucket, "Hmm." | `face_closeup` 14°→−10°, FOV 42→36 | Water stream spits toward lens-side; dramatic finger-up opener pose… `"Hmm."` Bucket tips off well rim onto boot | Joke on self-seriousness | VO | `splash` spit small at 0.2; breath wind-up; `boing`+`power_down` at 2.1; `clank` bucket tip at 2.5 | Original `[11]` |
| 12 | 28.23–31.43 | The cleric's two-emerald potion fizzed purple. My opener still went, "Hmm." | `two_shot` (cut:true) −20°→14°, FOV 44→40, cleric nook | Two `emerald`s tossed to cleric (`profession/cleric`); `item/splash_potion` bursts at my feet (`bursts` `#b56cff` motes over sleeves); confident opener → `"Hmm."` | Failed fix #2 + spends gag emeralds | VO | `coin` ×2 at 0.35/0.55; `splash` glass + `sparkle` fizz at 1.2; `buzz` soft purple hum; `boing` at 2.8 | Original `[12]` |
| 13 | 31.43–34.73 | At the library, I even interrupted the old man explaining the cure. | `ots_right` (cut:true) −136°→−124°, FOV 44→38, `library-steps` open desk | Librarian holds up one finger mid-explanation; I lean over desk chopping hand in → mouth snaps `"hmm"`; passing villager outside window nods at me | Relapse proves flaw, not items | VO | `paper` desk tap at 0.5; `swish` chop at 1.9; `boing`+`blip` at 2.5; `curious` low | Original `[13]` |
| 14 | 34.73–37.07 | Then the school bell rang while I wiped fizz off my chin. | `reaction_closeup` −12°→10°, FOV 40→36 → tilt toward bell tower | Purple sparkle wipes off chin onto wet sleeve; head jerks toward school bell tower down lane; panic | Close Act-I clock; force detour | VO | `school_bell` + `bell` at 0.25 (tail 1.2 s); `rustle` wipe at 1.3; `step_stone` dash start | Original `[14]` |
| 15 | 37.07–39.97 | Cutting home for spare cards, I found our chicken gate hanging open. | `lead_front` (cut:true, fence `wipe_in`) −12°→12° → stop at gate, `home-yard` | I jog into yard toward back door, skid stop: wooden coop gate swings on hinge (`doors`/hinged prop), latch dangling | Pattern break: comedy → wrongness | VO | `step_grass` ×4; `scrape` skid at 1.4; `creak` gate swing at 1.9/2.5; music → `drone`/`curious` | Original `[15]` |
| 16 | 39.97–42.27 | Tiny footprints crossed spilled seeds beside the empty coop. | `overhead` 56°→48°, FOV 54→50 | Top-down: yellow wheat seeds scattered across dirt path, small sneaker scuffs + 3-toe chicken tracks crossing them toward mill-road gap; empty roost | Mute clue chain | VO | `gust` low at 0.3; `rustle` loose seed/straw at 0.8; `tick` ×3 following prints | Original `[16]` |
| 17 | 42.27–45.73 | My friend sat on the library steps. Looking at the lead, I ran over. | `17a` `prop_closeup` lead in palm → `17b` `spot_distant` to `library-steps` (cut:true) | Lead coil swings in my hand; cut to friend sitting alone on library steps, chin on knees, as I sprint up lane to her | Connect `[06]` + `[16]`; humble approach | VO | `swish` coil at 0.3; `step_stone` run ×5; `tense` low pulse enters at `17b` | Original `[17]` |
| 18 | 45.73–48.90 | "I tried four times," she said. "He followed your chicken toward the mill." | `two_shot` −18°→14° (1.8 m, steps), FOV 44→40 | She looks up tired, holds up four fingers on `"four times"`, then points same road direction as `[02]`/`[04]`; my cards lower | Close Q2; land cost of not listening | VO | `tense` drops under VO; four soft `tick`s at 0.6; cloth `rustle` point at 1.9 | Original `[18]` |
| 19 | 48.90–51.80 | I dropped my cards into the return chest and pointed down the mill road. | `prop_closeup` 16°→−10°, FOV 42→36 → widen | Three speech cards slip from my hand into library return chest slot (`items` arc), lid thunk; I point hard down mill road | Visual choice: brother > speech | VO | `paper` flutter ×3 at 0.45/0.6/0.75; `thud` chest slot at 1.0; `whoosh_low` point at 1.9 | Original `[19]` |
| 20 | 51.80–54.50 | Then I clamped both hands over my mouth so I couldn't interrupt. | `face_closeup` (cut:true) 10°→−8°, FOV 42→38 | Both palms slap over mouth, eyes locked on her; she blinks, surprised, then nods and takes off beside me | Pay `[07]` plant: active restraint | VO | `thud` soft palm clamp ×2 at 0.65/0.8; `tense` pulse steady; `step_stone` launch | Original `[20]` |
| 21 | 54.50–56.90 | Past the wheat bend, she said he'd reached the old mill bridge. | `lead_front` (cut:true) −12°→12°, FOV 44→38, `mill-road` wheat | Backward track ≥2.2 m along wheat bend; she talks while running, I keep hands sealed over mouth and nod for more | Listening run beat 1 | VO | `step_grass` alternating run ×6; `rustle` wheat heads; `gust` | Original `[21]` |
| 22 | 56.90–59.60 | Past the pines, she said the stream was high and the boards rotten. | `follow_rear` 162°→172° + pine-trunk `wipe_out`/`wipe_in`, FOV 46→42 | Rear track through pine turn (cooler light): high whitewater glimpsed ahead between trunks; she holds nose-high hand for water, then crumbles fingers for rotten wood | Listening run beat 2; preview hazard | VO | `step_stick`/`step_grass` ×5; `gust` pines; water roar builds (`splash` low looped hits + `wind`) | Original `[22]` |
| 23 | 59.60–62.27 | She'd shouted from the bank, but he couldn't hear over the water. | `ots_left` moving pair → distant mill opening | She cups hand around mouth then shakes head toward roaring gap; I start to lift one hand to ask, press it back over mouth | Show effort of listening | VO | Water `splash`/`whoosh_low` swells; `rustle` sleeve re-clamp at 2.1; music thins | Original `[23]` |
| 24 | 62.27–64.87 | Her last word landed as a loose bridge plank cracked into the stream. | `wide` (cut:true) `mill-stream` → push gap | **Establishes whole geography:** near bank post + **stack of six spare `oak_planks`** foreground-right; rotten mid-gap; far 2×2 m dry pier with brother (`wide/itt_kid`) + `chicken`; her final word lands → loose mid plank cracks & drops into foam | Plant rescue planks + cliffhanger | VO | `crack` sharp at 1.75; `break` wood at 1.9; `splash` at 2.2; music **`none`** on crack | Original `[24]` + spare-plank visual plant |
| hold-24 | 64.87–66.17 | — (`# clip 06-voice-back wait 1.3`) | `reaction_closeup` me at bank, hands lowering | 1.3 s: plank tumbles downstream out of focus; my hands slowly uncover mouth; friend holds breath beside me | Held silence before voice test | `—` (clear captions) | Only stream roar + single `plink`/drip; no VO | `narration.py` `wait 1.3` |
| 25 | 66.17–69.37 | I opened my mouth, and out came normal words. "Stay on the dry stone." | `face_closeup` 8°→−6°, FOV 42→38 → point across | Mouth opens; tiny disbelieving pause → clear, steady call toward pier, arm extended palm-flat to dry stone | Payoff Q1: listening returns warning voice | VO | **`in_this_town_sad.m4a` starts** (`loop:false`, −15.5 dB); voice forward over stream; **no `power_up` chime** | Original `[25]` |
| 26 | 69.37–72.00 | My brother waved from the last dry pier, hugging our chicken. | `spot_distant` reverse across gap (az −18°→10°, FOV 52→34) | From my POV across broken span: brother (`wide/itt_kid`, h~1.25 player scaled) waves from dry stone pier, clutching `chicken` to orange hoodie; water bites pier edge | Relief + still-separated stake | VO | Distant `swish` wave; water `splash` at pier edge 1.6; sad melody carries | Original `[26]` |
| 27 | 72.00–74.53 | She braced against the bank post while I laid three planks across. | `high_angle` side-on (cut:true) 28°→22°, FOV 50→44 | Friend boots against bank post, ordinary `lead` wrapped once round post & wrist as hand-brace (no glow); I pull 3 planks from `[24]` stack and slide them side-by-side onto far beam | Physical teamwork, clear plank source | VO | `scrape` plank slide ×3 at 0.6/1.0/1.4; `place` ends at 1.7; `creak` post; `step_wood` | Original `[27]` |
| 28 | 74.53–77.47 | One dipped under my boot. She caught my sleeve, and I reached them. | `ground_level` low side 14°→−10°, FOV 46→40 (`shake` 2 f) | Near-bank plank flexes/dips 0.15 m under lead boot; friend's hand snaps onto my forearm sleeve from bank reach (≤0.9 m); I balance, cross 2 steps onto dry pier | Danger beat without magic rescue | VO | `creak` flex + `crack` tiny at 0.6; `swish`+`rustle` sleeve catch at 0.9; `step_wood` ×2; `splash` below | Original `[28]` |
| 29 | 77.47–80.03 | My brother grabbed my neck while the chicken flapped in my face. | `29a` `two_shot` pier → `29b` `medium` bank return (cut at `"face"`) | Brother wraps my neck (`happy_tears`/relief), white/brown wing beats across my nose; b: I step off near plank back onto home bank with brother beside me as friend gathers chicken | Reunion + show return crossing (no pop) | VO | `thud` brother hug at 0.4; `rustle`+`swish` wing flaps ×3; `bonk` feather-soft at 1.5; `step_wood`→`step_grass` return | Original `[29]` + explicit return step |
| 30 | 80.03–83.07 | "Cut me off whenever you want," I told her, dripping on my shoes. | `two_shot` −16°→12°, FOV 44→40 (bank, 1.7 m) | Water drips off my hair/cuffs onto muddy sneakers; I hold both palms open inviting her to jump in anytime | Apology flips flaw without speech | VO | `plink` drips ×3 at 0.4/0.9/1.5; `step_grass` squelch (`step_stick` low) at 2.2 | Original `[30]` |
| 31 | 83.07–86.20 | "Careful," she said, taking the chicken. "Mine go on forever." | `reaction_closeup`/`two_shot` 14°→−10°, FOV 42→38 | She tucks chicken under one arm, deadpan brow, tiny smile; brother mirrors her crossed arms behind her; I swallow | Earned laugh after danger | VO | `rustle` feathers at 0.5; soft `blip` button at 2.6 (low); sad track warms | Original `[31]` |
| 32 | 86.20–88.57 | The teacher let me make up speech day the next morning. | `wide` (cut:true, morning `library-steps` school steps), FOV 50→46 | Dry sunny morning: teacher (`wide/explainer_maya`, spectacles) at lectern on same steps, two baby-villager classmates + brother + now-dry chicken on bench; me with freshly dried cards | Clear time bridge + payoff arena | VO | `village` morning bed; `paper` cards at 0.6; `step_stone` class settling; sad track tail continues (single play) | Original `[32]` |
| 33 | 88.57–90.97 | When she called my name, I gave my turn to my friend. | `two_shot` 18°→−14°, FOV 44→40 | Teacher gestures me up; I step back half-pace, hand my cards/lectern space to surprised friend, then sit on step to listen | Flip line 1 through choice | VO | `step_stone` ×2; `paper` handoff at 1.2; class hush (no `crowd` swell) | Original `[33]` |
| 34 | 90.97–93.83 | She told the whole rescue, and nobody spoke until she finished. | `over_shoulder` behind classmates (134°→122°) on her | She tells it animatedly (plank-bridge mime) while teacher, kids, brother & me stay completely attentive to her final nod; then warm applause | Visual proof of change | VO | Quiet room/air through sentence; `cheer` small + `clap`-like `thud` palms ×4 only **after** she finishes (2.5 s) | Original `[34]` |
| 35 | 93.83–96.23 | At breakfast, my brother cut Mum off and went, "Hmm." | `medium` (cut:true) `home-yard` breakfast nook facing street window, FOV 44→40 | Mum (`wide/server_mom`) mid-spoon instruction; brother waves toast over her sentence → `"Hmm."` Mouth snaps square; Mum raises brow | Loop gag back to ordinary life | VO | `playful`/`town` short lift (if sad track has ended; otherwise keep tail—see §8); `clank` spoon at 0.3; `boing`+`blip` at 1.9 | Original `[35]` |
| 36 | 96.23–98.67 | Two villagers outside our window turned toward the table. | `ots_right` past brother (−136°→−124°) through open window | Exact `[03]` rhyme: two passing villagers on lane outside window whip heads toward brother and raise emeralds into window frame | Callback image readable on mute | VO | `whoosh` head turn at 0.5; `pop` ×2 + `coin` at 0.9; `step_stone` stop | Original `[36]` |
| 37 | 98.67–100.57 | "He'll learn," I said, sliding him my crusts. | `two_shot` table −14°→10°, FOV 44→40 | I fold arms like `[07]` guard, slide crust plate across to brother; friend at table end hides laugh behind cup | Gentle button, not lecture | VO | `scrape` plate slide at 1.1; `clank` cup at 1.5; soft `blip` | Original `[37]` |
| 38 | 100.57–102.53 | Subscribe whenever you're done talking. | Hold table/window frame → `fadeBlack` last 10 f | Villager emerald still hovering at window, brother about to speak then pauses to listen to Mum first; warm hold → fade | Thematic post-payoff CTA | VO | Music tail fade; no `pop`/`ding` on CTA; `fadeBlack` | Original `[38]` |

---

## 7. Shot cards (key frames)

- **01–03 · Hook & trade gag / smug → shocked:** `three_quarter` (az −30°→−16°, FOV 44→40) → flipped-side `two_shot` (18°→−14°, FOV 46→42) → `whip_pan` (az 20°→78°, blur) + low villager surround · Continuity: `me` & `friend` stay ≥1.2 m from lens; emerald `items` arcs stop 0.45 m from chest so no face clip; traders enter from off-axis lane with `cut:true` on `03` if inside 6 m (`CAST_POP` guard).
- **06 · Lead plant / deflation:** `prop_closeup` (FOV 42→34) palm press → tilt to her leaving · Continuity: `item/lead` stays in `me` off-hand/belt from `06` through `27`; friend's point direction matches `[02]`, `[04]`, `[18]`, `[19]` (mill road = +X dogleg).
- **07–09 · Cure plant / smug miss:** `medium` guard+librarian → `ots_left` → `prop_closeup` cards · Continuity: morning-insert `cut:true` into `library-steps`; guard arms-fold act on player rig; librarian never crouches; `[09]` keeps guard/librarian ≥4 m up steps so focus separation is optical, not teleport.
- **10–12 · Failed fixes / desperate comedy:** `low_angle` bucket pour (`FluidSpec` `kind:"water"`, `source` above head, short fall `path` + `drain`) → `face_closeup` spit → `two_shot` cleric potion (`bursts` purple + `item/splash_potion`) · Continuity: wet hair/shirt state persists visually via darker tint only after contact in `10`–`14` (never pre-impact); two emeralds leave `me` hand to cleric.
- **15–19 · Turn / dread → resolve:** `lead_front` skid at swinging gate → `overhead` seeds/prints → `prop_closeup` lead → `spot_distant` run to steps → `two_shot` four fingers → `prop_closeup` cards into return chest · Continuity: return chest mounted beside steps from `07` onward so `19` isn't a pop-in prop; cards visibly leave `me` inventory in `19` and return dried in `32` (next morning).
- **24 & hold-24 → 26 · Cliffhanger & voice return / fear → relief:** `wide` geography shot (`mill-stream`, FOV 52→46) naming near post + six-plank stack + gap + far pier → 1.3 s `reaction_closeup` hold → `face_closeup` normal sentence → reverse `spot_distant` (FOV 52→34) · Continuity: `brother` (`wide/itt_kid`, scale ~0.72 / h 1.3) and `chicken` stay on far pier across `24`–`28`; no actor enables/disables in-view; `wait 1.3` clears captions.
- **27–31 · Rescue / teamwork → humble warmth:** side `high_angle` plank lay → low `ground_level` dip + sleeve catch → pier `two_shot` hug/wing flap → internal cut to bank step-off → dripping bank `two_shot` · Continuity: three planks come from the planted six-plank stack (three remain); dip ≤0.15 m; friend reaches sleeve only near home bank; `29b` shows return step onto bank before `30`; ordinary rope/sleeve only—zero `TownRuleProps.tethers`.
- **32–38 · Turn given & loop / warm → playful:** morning `wide` steps → `two_shot` yielding turn → class OTS listening till end → breakfast `medium` → window OTS villager turn → table `two_shot` crust slide → `fadeBlack` · Continuity: morning `library-steps` `cut:true`; applause only after her last nod; breakfast window shares continuous `home-yard` street lane so outside villagers walk in naturally rather than popping.

---

## 8. Cast, sets, captions & audio plan

### Cast (`CAST`)
| Role | Engine spec | Height | Notes |
|---|---|---:|---|
| `me` | `player` · `wide/itt_red` | 1.8 | Lead; mouth-cover + open-hand listening acts |
| `friend` | `player` · `wide/itt_girl` | 1.8 | Points, presses lead, runs & talks, braces post, gets final turn |
| `brother` | `player` · `wide/itt_kid` (scale ~0.72) | ~1.3 | Orange hoodie; hugs chicken; breakfast `"hmm"` |
| `mum` | `player` · `wide/server_mom` | 1.8 | `[35]`–`[38]` breakfast |
| `guard` | `player` · `wide/sterling` | 1.8 | `[07]`–`[08]` arms-fold listening model |
| `librarian` | `villager` · `type/plains` + `profession/librarian` | 1.95 | `[07]`–`[08]`, `[13]` |
| `cleric` | `villager` · `type/plains` + `profession/cleric` | 1.95 | Purple robe matches fizz |
| `teacher` | `player` · `wide/explainer_maya` | 1.8 | Auto 3D spectacles; `[32]`–`[34]` |
| `trader1..5` / `win1..2` | `villager` · `type/plains` + `farmer` / `mason` / `shepherd` / `fisherman` / none | 1.95 | Reuse IDs across cuts only; emerald offers |
| `vkid1..2` | `villager` · `type/plains`, `baby:True` | 1.0 | Classmates on steps |
| `chicken` | `mob:"chicken"` (temperate) | 0.7 | Held/pier prop contact; wing-flap idle |

### Sets (`sets/build_sets.py` — 5 asymmetric zones)
1. **`market-well`:** carrot stall + scale at bend, lane junction toward mill road, stone well with bucket rest, recessed cleric nook behind purple-banner shop; oak wipe post between stall & well.
2. **`library-steps`:** broad stone steps + upper lectern/book desk + open service window + **return chest** permanently at step base; bell-tower silhouette down side lane; doubles as next-morning make-up speech spot (`[32]`–`[34]`).
3. **`home-yard`:** coop with hinged open gate + spilled-seed/print path toward mill gap; separate angled breakfast nook facing an open street window onto the same lane for `[35]`–`[38]`.
4. **`mill-road`:** golden wheat bend → shaded pine turn with natural trunk/fence wipe occluders and first whitewater sightline; ≥2.8 m running corridor.
5. **`mill-stream`:** raised bank + post + **six-plank spare stack**, rotten 2.2 m mid-gap with one removable loose plank, `FluidSpec`/voxel fast water + foam motes, far 2×2 m dry stone/oak pier with beam sockets for the three laid planks.
- Vanilla textures to verify post-`setup:assets`: `item/emerald`, `item/carrot`, `item/paper`, `item/lead`, `item/water_bucket`, `item/splash_potion`, `item/potion_overlay`, `item/bread`, `block/oak_planks`, `block/chest`, `block/lectern`, `block/wheat`, `block/stone_bricks`.

### Captions & sound (`sound.json` plan)
- **Captions:** `mc-pixel` UPPERCASE white/black at `y:0.715`, `default` shader; clear caption on `hold-24`; no drawn text on cards/signs (three cards = 1/2/3 ribbon dots or plain corners, never tiny paragraphs). 0–3 s UI hook pill `I TALKED OVER HER: HMM` only.
- **Music sections:**
  - `01` `town` (−16 dB) → `04` `playful` (−1 dB) → `07` `curious` (−1 dB) → `10` `playful`/`grind` light → `15` `drone`/`curious` hush at open gate → `17` `tense` (−1 dB) building across listening run → `24` `mood:"none"` on plank crack through `hold-24` (`~1.3 s` real breath)
  - `25`: `{"from":"25","track":"in_this_town_sad.m4a","loop":false,"gain":-15.5}` through `[34]` (estimated `66.17 → ~93.8+ s`, `~36.4 s` to film end ≤ `39.2 s`). Because the file is single-play and `loop:false`, its natural end lands around `[35]`; keep `[35]`–`[38]` either on its tail into a light `town`/`playful` button at `35` **only if** aligned timing gives a clean phrase boundary (no abrupt whiplash), else let tail fade under the quiet breakfast gag. Verify against `out/sound/<film>/timeline.png`.
- **Beds:** `village` + distant `crowd` (`01`–`06`, `32`–`34`), `classroom`/`room` (`07`–`09`, `13`, `35`–`38`), `wind` + escalating water `splash`/`whoosh_low` (`21`–`31`; no river bed exists).
- **SFX:** ~70–80 events / ~103 s (~41–46/min): emerald `pop`/`coin`/`coins`, `paper` fans/drops, `boing`+`blip` pairs timed on each spoken `"hmm"`, bucket `clank`/`splash`/`plink`, potion `splash`/`sparkle`/`buzz` + `power_down` on failed opener, `school_bell`+`bell`, gate `creak`, run steps, plank `scrape`/`place`/`creak`/`crack`/`splash`, sleeve `swish`/`rustle`, hug `thud` + feather `rustle`/`swish`, drips `plink`, post-finish small `cheer`, plate `scrape`. All timed via **`at`**; no `pop`/`ding` on `[25]` voice return, `[33]` turn handoff, or `[38]` CTA; mix ≈ `-14.8 LUFS`, peak `≤ -2 dB`, VO ~14 dB over bed.

---

## 9. Six-point Retention Audit & honest weaknesses

1. **0–2 s specific loop:** Mid-interruption at the carrot stall with fanned speech cards + urgent point down the road; line 1 states the exact impossible rule and `[02]`–`[03]` pays it with `"Hmm?"` + emerald-shoving villagers by ~7.7 s; speech-day stake lands at `[04]` (~10.3 s) and the missed-road loop is already open at ~2.5 s.
2. **Overlapping questions:** Cure question (`[07]`–`[08]`), item-fix failures (`[10]`–`[13]`), and bell clock (`[14]`) carry Act I while her pointing + brother's lead keep Q2/Q3 open; coop reveal closes Q2 into urgent Q3 before Q1 resolves; cards dropped (`[19]`) sets up Q4 (`[32]`–`[34]`); breakfast `"hmm"` rhymes Q1's gag.
3. **Mute-readable plot:** Talk over point → `"hmm"` face → emerald crowd → lead in hand → guard folds arms & listens → ignored for cards → bucket & purple fizz fail → open coop gate + seeds/prints → four fingers + point → cards into return chest → hands clamp mouth while running → plank stack + cracking bridge → uncovered mouth calls to pier → three planks laid, dip + sleeve catch → hug + return step → yield lectern & whole class listens → brother `"hmm"` + window villagers → crust slide.
4. **Physical emotion + real silence:** Friend's stopped smile/palm press, four tired fingers, cards abandoned in the return chest, both hands staying clamped even when tempted (`[23]`), 1.3 s silence after the plank crack, brother's neck hug, open-palmed invitation to interrupt, and physically giving her the lectern replace any lesson speech.
5. **Zero AI tells:** 0 `!`, 0 dashes/colons/semicolons, 0 `-ly` adverbs after draft-3 polish, no catalog kill words, no `"Wait."` opener, no negative-parallelism aphorism, no summary moral; max cue 14 words; no sentence >18 words.
6. **Planted / rhymed final image:** Opening interruption flips into `[33]`–`[34]` giving her the uninterrupted floor, then `[35]`–`[37]` rhymes `[02]`–`[03]` (villagers whipping toward a `"hmm"`) with the guard's folded-arm posture returned as a family joke; CTA (`"Subscribe whenever you're done talking."`) lands after the payoff into `fadeBlack`.

**Honest remaining weaknesses / risks:**
- **Single-voice `"hmm"`:** TTS reads every `"hmm"` in the narrator's voice (including brother's `[35]`). Visual mouth-snap + `boing`/`blip` + villager reaction must carry the joke; test TTS pronunciation so `"hmm"` doesn't get stretched or dropped, and check aligned word timestamps on `[01]`/`[02]`/`[05]`/`[11]`/`[12]`/`[25]`/`[35]`.
- **Past-tense flashback plant (`[07]`–`[09]`):** Needs an unmistakable visual grammar (hard cut + slightly earlier sun angle / guard focus) so viewers don't think the guard scene happens after the stall. Keep ≤8 s total so it never feels like backstory drag.
- **Rescue staging risk (why Deliverable = 4):** Laying three planks across a 2.2 m gap while keeping `>1.2 m` camera clearance and showing the return crossing inside ~8.5 s is the hardest animation block; smoke-test `24`, `27`–`29` early with top-down + low side checks for clipping/foot float. Keep danger PG-cartoon (no perilous drop under brother; he stays on a dry pier).
- **Music handoff at `[35]`:** `in_this_town_sad.m4a` is 39.2 s non-looping; don't slap bright `playful` mid-phrase for the breakfast gag. Let the tail breathe or duck under Foley.
- **Local sandbox gaps:** Same as Film 1—no local `numpy`/`PIL`/`edge_tts`/`pocketsphinx`/`ffmpeg`, `node_modules`, or populated `public/`/`mc-assets`, and `node v22.22.3` < `>=24`. Timings are estimated; full/patch renders go to GitHub Actions (`nice -n 19` locally for light tooling). No rendered MP4 or frame review is claimed before provisioning + GHA.
