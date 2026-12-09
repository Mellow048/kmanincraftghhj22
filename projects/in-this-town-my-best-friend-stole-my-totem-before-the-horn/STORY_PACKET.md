# Story Packet — *In This Town, My Best Friend Stole My Totem Before the Horn*

**Status:** Idea **APPROVED** by owner (2026-12-09, Pitch #2). Script Draft 2 is ready for **owner script yes** before build.
**Slug / CompId:** `in-this-town-my-best-friend-stole-my-totem-before-the-horn` / `InThisTownMyBestFriendStoleMyTotemBeforeTheHorn`
**Cut & pace:** `short` target (1080×1920 @ 30 fps) · **36 cues** · **424 spoken words** · `narration.py build … --estimate --wpm 235 --gap 0.25`: **108.53 s + 1.95 s clip waits = ~110.48 s** (model 235.5 WPM; median cue 3.10 s; max internal pause 0.23 s). Fits 60–118 s with ~7.5 s headroom. **If real TTS runs past 117.5 s, move up a cut under 3:00—never speed the voice up to cram** (`OWNER.md` snow-golem pace rule).
**Language rule:** Plain, natural, kid-clear past-tense English. No analogies or grown-up jargon; max cue **15 words**, max sentence **15 words**; the only words ≥10 letters are `watchtower` and `whispered`; zero `!`, colons, semicolons, or dashes. Strict time order (no flash-forward rewind).
**Estimator note:** `audio/{timing.json,words.json}` are `--estimate` outputs and `anim/shots.json` holds estimator placeholder `"wide"` shots only. Re-align with real TTS (`--require-alignment --wpm 235`) before authoring `build_autokey.py` and `sound.json`, and level all recorded clips within ~1 dB so `[36]` never drops in volume. Added `vexes`, `totem`, `totems` to `SAY` in `scripts/narration.py` (`evoker`, `ravager`, `pillager`, `vex` were already there).

---

## 1. The story & rules a kid can repeat

- **One-line story:** Before raid week starts, my best friend grabs my one-life totem and locks herself in the watchtower while my eleven-year-old brother has none; I think she hid with it until I climb in and find her ringing the bell that keeps our gate open—and learn she gave **her** totem to my brother first.
- **Three plain rules (each shown right after it is said):**
  1. **Totem:** Our parents beat evokers to get them. **A totem saves your life one time.** Kids get one at twelve because raiders come back every year. My brother is eleven, so he has none (`[02]`–`[04]`).
  2. **Bell & gate:** **While the watch bell rings, our big gate stays up. When the bell stops, the guards let it drop** (`[05]`–`[06]`). Shown in a sunny morning test before any danger, and set up so `[13]`–`[15]` has the keeper ringing it after the horn before `[16]` stops it.
  3. **Who my friend is:** She oils the bell wheel all summer; she has an **oil rag** at her belt and **rope-burned hands** (`[07]`). That makes both her tower climb and the re-read fair.
- **Why this has a shot past 2.4k (test hypotheses, not promises):** The original reference already held **70% stayed** (owner correction logged in `OWNER.md`). This premise adds instant Minecraft stakes any player knows (**one totem = one life**), an immediate best-friend betrayal with a child unprotected, real physical danger (**ravager + pillagers + vexes through walls**), fair visual clues alert viewers can solve before the teller (**green string in brother's coat, oil rag/burned hands, running up toward the bell**), a **totem-pop save**, a **short clue re-read**, and a next-morning rope-flinch payoff. Also leaves a fair comment question: she grabbed it without explaining because there were seconds and she knew he would follow her.

---

## 2. Packaging

- **Title:** `In This Town, My Best Friend Stole My Totem Before the Horn`
  - Alt A (shorter): `In This Town, My Best Friend Stole My Totem`
  - Alt B (voice-led): `In This Town, She Stole My Only Totem Before the Raid`
- **Thumbnail (`scripts/thumbnail.py` only; never AI images):**
  - **Picture:** Me (`wide/itt_red`) big in foreground, `shock`/`angry` hurt face reaching toward lens-side as my best friend (`wide/itt_girl`) sprints toward the stone watchtower door clutching my gold totem with its **snapped red string** flying; behind her the heavy gate is halfway down, smoke/dust over the lane, ravager silhouette at far market trees. Do **not** show the green-string totem in my brother's coat or the bell save. Read order: my face → gold totem + red string in her fist → shutting gate / tower door.
  - **Header:** `--line1 "SHE STOLE" --line2 "MY TOTEM"` (`--line1-color white --line2-color gold`, `--pos top`; valid colors: `white, red, gold, green, aqua`).
  - **Command (after smoke):** `python3 scripts/thumbnail.py --layout full --comp InThisTownMyBestFriendStoleMyTotemBeforeTheHorn --frame <verified_frame> --line1 "SHE STOLE" --line2 "MY TOTEM" --line1-color white --line2-color gold --pos top --out thumbnails/thumb_in_this_town_my_best_friend_stole_my_totem_before_the_horn.png` (needs `PIL` + Remotion, or `--raw` from a GHA still).
- **First 2 seconds (moving frame 0):** Sunny morning at the watch bell post: bell swings (`BellSpec`), my best friend leans in **kindly tying my loose red totem string** while my fingers tap the gold totem, my little brother rolls an apple between his hands beside us, and the big gate behind them stays up; camera pushes full→medium (`three_quarter`, az −30°→−16°). Line 1 says she stole it while she is visibly being gentle with it—simple contrast kids get at once: *"wait, HER? Why?"*
  - Three layers: **SAY** she stole my totem before the horn · **SHOW** both totems + red/green strings + bell + gate + little brother in one moving frame · **TEXT (0–3 s UI only):** `SHE STOLE MY TOTEM` (4 words). Body captions stay standard `mc-pixel` VO at `y:0.715`; no text drawn inside the world.

---

## 3. Hook options (Stage-2 format)

Line 1 is approved; these are three ways to stage the opening so we can A/B or pick in build.

| Option | SAY (0–3.3 s) | SHOW | TEXT (≤6 w) | NEXT | Trade-off |
|---|---|---|---|---|---|
| **A · Chosen (kind act vs. line 1, straight time order)** | `In this town, my best friend stole my totem right before the raid horn.` | Bell swinging; she ties my loose red string carefully; brother palms an apple; gate up behind | `SHE STOLE MY TOTEM` | `[02]` keeper's locked totem chest under old evoker banner → `[03]` birthday string tying at twelve → `[04]` brother's bare wrist | Zero time jump for kids; plants red/green strings, bell, gate, and friendship so the theft hurts |
| **B · Snatch cold open** | Same line | Her fist yanks red-string totem away mid-frame; horn dust behind; my `shock` face big | `RIGHT BEFORE THE HORN` | `[02]`–`[07]` quick morning rules → `[08]` catches up to market snatch | Faster shock, but adds a short rewind; keep only if smoke test reads instantly |
| **C · Brother bare-wrist first** | Same line | Two totems clink in our hands, then rack/tilt down to my brother's empty wrist reaching up to hold mine | `HE HAD NONE` | `[02]` one-life rule → `[03]` at twelve → `[04]` eleven, none → `[05]` bell/gate | Puts little brother's danger first; shows less friendship before line 1 |

Quick hook-line check (Clarity · Curiosity · Stakes · Truth; Truth <4 out):
- **Chosen:** `In this town, my best friend stole my totem right before the raid horn.` — **5 · 5 · 5 · 5** (exact event & order: snatch `[12]` → horn `[13]`).
- Alt A: `In this town, my best friend took my only totem and left my brother with none.` — 5 · 4 · 5 · **3 OUT** (she secretly left *hers* with him; overstates what teller knows/what happened).
- Alt B: `In this town, five minutes before the horn, my best friend stole my totem.` — 5 · 5 · 4 · **3 OUT** (seconds, not five minutes; avoid invented numbers).
- Alt C: `In this town, every kid got one totem at twelve. Mine was stolen before the horn.` — 4 · 4 · 4 · 5 (weaker passive second beat; good title/description variant).

---

## 4. Beats, open loops & plant/payoff

### Because / but / so chain (plain cause → effect)
1. Parents beat evokers for totems; each saves one life → **so** kids get one at twelve because raiders return → **but** my brother is eleven and has none.
2. Gate stays up while watch bell rings, drops when it stops → **and** my friend oils its wheel all summer (oil rag + burned hands planted).
3. Raid week hasn't started → **so** my brother is outside at our river market → **but** a ravager, pillagers, and an evoker burst from the trees before the horn.
4. Ravager flips fruit cart onto baker → **so** I lift it off him → **while** I lift, my friend hides something in my brother's coat → **then** rips my red-string totem and runs into watchtower → door slams + horn finally blows → **so** I think she's hiding with my totem.
5. Arrows hit stalls → **so** I tuck my brother under stone bridge beside baker → **then** keeper starts bell after horn, falls on tower steps, bell stops → **so** gate starts dropping with families still outside.
6. Through high tower window I see her climbing toward bell → **so** I tell brother to stay down and run after her to get my totem back for him.
7. Inside she isn't hiding—she's pulling stuck rope with burned hands → **but** two vexes fly through wall + ravager rams posts → **so** I pull beside her → wheel turns → **big bell booms** (gate stays up).
8. One vex swings sword and knocks her off landing → **but** my totem flashes green and gold as she hits hay below → **so** she lives; quiet spark hold (`wait 1.2`, `in_this_town_sad.m4a` enters).
9. Wall archers shoot vexes; golems drive ravager back → **so** road is safe → brother runs in with baker and opens coat → **inside is her green-string totem** → she gave him hers before taking mine → re-read burned hands / oil rag / climbing toward bell → `"He had none… And the gate needed the bell."`
10. Next morning brother hands hers back (`"Next year you get your own"`) → practice bell rings, she flinches → **so** I hold the rope with her → line-1 flip (`stole my totem, and used it to keep our gate open`) → CTA after image → `fadeBlack`.

### Open loops (estimated seconds incl. waits)
```
time →   0s      12s      21s      35s      47s      56s      69s      76s      85s     104s    110s
Q1 why steal it? ●━━━━━━━━━━━━━━━━━━●[12-14 snatch/"hiding"]━━━━━━●[18-20 climbing]━━━━━━━●[27-31 green totem + whisper]
Q2 totem rule    ──●[02-04 one save / brother none]━━━━●[12 brother unprotected?]━━━━━━━━━━━●[24 my totem saves her]─●[28 hers on brother]
Q3 gate & bell          ●[05-07 rule + burns]━━━━━━━━━━━━━━●[16-17 stops/gate drops]━●[22 booms/gate holds]━●[26 golems out]━━●[34 flinch/rope]
Q4 kids outside                  ●[08-11 market]━━●[15 under bridge]━━●[17 families at gate]━●[22,26 held open/clear]
```

### Plant / payoff table
| Plant | Where planted | Reminder / turn | Payoff |
|---|---|---|---|
| **Red string** on my totem | `[01]` she ties it on me | `[12]` ripped off red string; `[20]`–`[24]` red cord in her fist | `[24]` my totem flashes & saves her; `[35]` names what it was used for |
| **Green string** on her totem | `[01]` / `[03]` hers hangs on green string | `[07]` wrist green string; `[11]` quick tuck into brother's orange coat (partially hidden from me) | `[27]`–`[29]` brother opens coat: her green-string totem was protecting him all along; `[32]`–`[33]` returned & tied back on her wrist |
| **Brother is eleven → no totem** | `[04]` bare wrist beside ours | `[08]` outside before raid week; `[14]` my reason to chase | `[28]`–`[31]` why she gave hers first; `[33]` `"Next year you get your own"` |
| **Bell rings = gate up; stops = gate drops** | `[05]`–`[06]` sunny test | `[13]`–`[15]` distant 2 bell rings after horn → `[16]` keeper falls & stops → `[17]` gate drops | `[22]` wheel turns + big bell booms → gate holds; `[26]` golems push ravager back; `[34]` practice ring flinch → shared rope |
| **Burned hands + oil rag** | `[07]` flexes palms, rag in belt, oils wheel | `[18]` climbing; `[20]` both burned hands on stuck rope | `[22]` wheel turns with our pull; `[30]` re-read |
| **Hay bales under landing** | `[12]` visible through ground-floor hatch as door shuts | `[20]` ground-floor wide frames hay below shaft | `[24]` lands in hay with totem flash; `[25]` gold sparks over hay/sleeve |
| **Wall archers + iron golems** | `[05]`–`[06]` guards & golem by gate in morning test | `[17]` guards at dropping gate | `[26]` archers shoot vexes; golems drive ravager back once bell holds gate |

### Color script (one line per act)
- **Act I (`01`–`08`, 0–23 s):** Clear morning gold—warm oak, brass bell, red vs. green strings, brother's orange hoodie.
- **Act II (`09`–`19`, 23–59 s):** Dusty beige and cold slate cutting across market reds; snapped red string + slamming dark tower door; gray gate teeth lowering against bright sky outside.
- **Act IIIa (`20`–`25`, 59–78.5 s):** Cool blue-gray tower stone → single **green-gold totem flash** over warm straw → hush into `in_this_town_sad.m4a`.
- **Act IIIb (`26`–`36`, 78.5–110.5 s):** Warm straw/lamplight for coat reveal → clean next-morning honey light on green string back on her wrist, two hands on one rope, open gate; `fadeBlack`.

---

## 5. Final script (verbatim `narration.md`, Draft 2)

```narration
# clip 01-hook
[01] In this town, my best friend stole my totem right before the raid horn.
[02] Our parents beat evokers to get them. Each totem saved your life once.
[03] Raiders came back every year, so kids got their own at twelve.
[04] My brother was eleven, so he had none.

# clip 02-bell-rule
[05] Our big gate stayed open while the watch bell rang.
[06] When the bell stopped, the guards let it drop.
[07] My friend oiled the bell wheel all summer. The rope had burned her hands.

# clip 03-market-attack wait 0.35
[08] Raid week hadn't started, so my brother came outside with us.
[09] Then a ravager burst from the trees by our market, with pillagers and an evoker.
[10] It flipped a fruit cart onto the baker before anyone blew the horn.
[11] While I lifted it off him, my friend hid something in my brother's coat.
[12] Then she ripped my totem off its red string and ran into the watchtower.
[13] The door slammed, and our horn finally blew.
[14] I thought she was hiding in there with my totem.

# clip 04-gate-drops
[15] Arrows hit the stalls. I hid my brother under the stone bridge by the baker.
[16] Up the road, the keeper fell on the tower steps, and the bell stopped.
[17] At the wall, our gate started dropping with families still outside.
[18] Through the tower window, I saw my friend climbing toward the bell.
[19] I told my brother to stay down and ran after her.

# clip 05-tower
[20] She wasn't hiding. She was pulling the stuck rope with both burned hands.
[21] Two vexes flew through the wall. Below us, the ravager rammed the tower.
[22] I pulled beside her, the wheel turned, and the big bell boomed.
[23] One vex swung its sword and knocked her off the landing.
[24] My totem flashed green and gold in her hand as she hit the hay.

# clip 06-truth wait 1.2
[25] She lay still while gold sparks floated off her sleeve.
[26] Wall archers shot the vexes, and our golems drove the ravager back.
[27] My brother ran in with the baker and opened his coat.
[28] Inside was her totem on its green string.
[29] She gave him hers before she took mine.
[30] The burned hands. The oil rag. Climbing toward the bell.
[31] "He had none," she whispered. "And the gate needed the bell."

# clip 07-morning wait 0.4
[32] Next morning on her porch, my brother gave her totem back.
[33] "Next year you get your own," she said, tying it on her wrist.
[34] When the practice bell rang, she flinched, so I held the rope with her.
[35] My best friend stole my totem, and used it to keep our gate open.
[36] Subscribe if you have a friend who'd hold the rope too.
```

---

## 6. Timestamped storyboard (8 fields)

Times = `--estimate --wpm 235 --gap 0.25` plus clip `wait`s (`hold-07` +0.35 s before `08`; `hold-24` +1.20 s before `25`; `hold-31` +0.40 s before `32`). Re-anchor to aligned `timing.json` after TTS. `a/b` sub-beats inside a continuous cue use `maxCuts: 1` (hard internal cut on the named word, never a 180° sweep across bodies). Set changes always use `cut: true` (or an oak-post/arch wipe with `cut:true` at full cover) so `CAST_POP` never fires. All SFX are real `sound.py` names placed with **`at`** (never `offset`). `VO` = normal `mc-pixel` UPPERCASE word captions at `y:0.715`.

| # | Time (s) | Line (VO / dialogue) | Shot | Visual | Intent | On-screen text | Sound | Source |
|---|---|---|---|---|---|---|---|---|
| 01 | 0.00–3.33 | In this town, my best friend stole my totem right before the raid horn. | `three_quarter` −30°→−16°, FOV 44→40, `gate-watch` | f0 moving: watch bell swings above; friend leans in tying my loose **red** totem string with careful fingers (her **green** string visible at her own wrist/cord); brother rolls apple beside us; gate up + guard/golem deep behind | Hook contrast: kind act vs. theft line; plant all key objects | Top pill `SHE STOLE MY TOTEM` (0–3 s) + VO | `town` (`InThisTownMusic.aac` −16 dB); `village` bed; `bell` at 0.10; `rustle` cord at 0.45; `step_stone` ×2 | Original `[01]` + kind-tying visual |
| 02 | 3.33–6.93 | Our parents beat evokers to get them. Each totem saved your life once. | `02a` `prop_closeup` town chest under old evoker banner → `02b` drill memory cut | Keeper unlocks oak town chest lined with gold totems beneath torn illager banner; quick cut to last drill: older guard knocked off hay platform → green-gold `bursts` flash → sits up fine | Plain rule #1: where from + saves one life | VO | `curious` feel via music duck; `creak` chest at 0.2; `clank` latch at 0.5; `thud` at 1.9; `power_up`+`sparkle` low at 2.3 | Original `[02]` |
| 03 | 6.93–10.07 | Raiders came back every year, so kids got their own at twelve. | `medium` (cut:true) birthday line at keeper post, FOV 44→40 | Keeper ties red string on me & green string on friend as wall guards patrol behind; we bump shoulders grinning, totems held up | Plain rule #2 + bond + string colors | VO | `place`/`rustle` string tie ×2 at 0.6/1.4; `step_stone` patrol ×3; `sparkle` tiny at 2.4 | Original `[03]` |
| 04 | 10.07–12.43 | My brother was eleven, so he had none. | `overhead` 56°→48°, FOV 54→50 on three wrists | Top-down: my wrist with red-string totem, hers with green-string totem, then my brother's smaller bare wrist reaching between them; I cover his hand with mine | Personal stake: brother unprotected | VO | `tick` ×3 at 0.3/0.9/1.5; soft `rustle` sleeve at 1.8; music −1 dB | Original `[04]` |
| 05 | 12.43–14.77 | Our big gate stayed open while the watch bell rang. | `wide` depth-stacked bell post → gate (cut:true back to morning walk), FOV 50→46 | Keeper gives test pull; `BellSpec` ring wave; down lane past keeper's shoulder the big oak-and-iron gate holds up while a farm cart rolls under | Plain rule #3a: ring = open | VO | `bell` at 0.25 (`f:260, ring:1.0`); `creak` rope at 0.15; `clank` chain at 0.6; `step_wood` cart | Original `[05]` |
| 06 | 14.77–16.87 | When the bell stopped, the guards let it drop. | `low_angle` up at gate teeth, −24°→−12°, FOV 42→36 | Keeper lifts palm off rope; bell stills → chain slackens (`clank`) and gate drops 0.6 m onto its morning catch; guards wave cart clear | Plain rule #3b: stop = drop | VO | Bell tail cuts; `clank` ×2 at 0.45/0.7; `thud` catch at 0.9; `creak` chain | Original `[06]` |
| 07 | 16.87–20.27 | My friend oiled the bell wheel all summer. The rope had burned her hands. | `prop_closeup` 18°→−8°, FOV 42→34 → tilt to palms | Her hand dabs **oil rag** onto side wheel pin & tucks rag in belt; turns both palms up showing pink rope burns; I wince, she shrugs with a grin | Plant cure clues: oil rag + burned hands | VO | `rustle` rag at 0.4; `squeak`-like `creak` short at 1.0; `step_grass` ×2 as we start out | Original `[07]` |
| hold-07 | 20.27–20.62 | — (`# clip 03-market-attack wait 0.35`) | Oak gate-post `wipe_out` → `wipe_in` | Pass close behind oak post carrying us out through gate toward river stalls | Breath + motivated zone wipe | `—` | `whoosh` soft wipe at 0.1; `village` air | `wait 0.35` |
| 08 | 20.62–23.38 | Raid week hadn't started, so my brother came outside with us. | `lead_front` −12°→12°, FOV 44→38, `river-market` | Track backward ≥1.8 m as three of us pass fruit stalls outside wall; brother carries small apple basket, calm sunny morning | Explain why eleven-year-old is outside | VO | `step_grass`/`step_stone` ×4; `rustle` basket at 0.8; `coin` stall trade far | Original `[08]` |
| 09 | 23.38–27.72 | Then a ravager burst from the trees by our market, with pillagers and an evoker. | `09a` `whip_pan` to tree line (`ShockSpec` leaves) → `09b` `low_angle` raiders | Leaves/branch cells burst in shock ring + dust as ravager charges out; low cut shows 3 pillagers (`crossbow`) flanking & evoker (`arms:crossed`, `cast`) behind | Threat arrives early; bigger raider mix | VO | `boom` low at 0.3; `break`+`debris` leaves at 0.4; `stomp` ×3; `slide_up`+`sparkle` dark evoker cast at 2.6; `tense` mood | Original `[09]` |
| 10 | 27.72–31.08 | It flipped a fruit cart onto the baker before anyone blew the horn. | `ground_level` −22°→14°, FOV 48→42 (`shake` on hit) | Ravager horn clips fruit cart: cart tips onto baker's leg/side (`cutaway` wheel/frame + `items` apples scatter); baker pinned reaching out; **no horn yet** | Force choice + block my view fairly | VO | `stomp` charge; `crack`+`break` cart at 1.3; `thud` heavy at 1.6; `debris`+`hit` apple drops; `scream`-free `hurt` grunt | Original `[10]` |
| 11 | 31.08–34.62 | While I lifted it off him, my friend hid something in my brother's coat. | `over_shoulder` behind my straining back (134°→122°), FOV 44→38 | Foreground me heaving cart frame (`lift`) blocks half view; past my arm she presses her **green-string** totem inside brother's orange coat & folds flap shut; baker grabs freed leg | Fair plant: camera sees green flash, teller busy | VO | `creak`+`scrape` cart lift at 0.2; `stomp` effort; `rustle` coat tuck at 1.9; soft `clank` totem edge | Original `[11]` |
| 12 | 34.62–38.18 | Then she ripped my totem off its red string and ran into the watchtower. | `12a` `face_closeup` snatch → `12b` `wide` (cut:true `gate-watch` tower door) | a: red string snaps taut, gold totem yanked from my chest into her fist, my `shock`/`angry` face to cam. b: she sprints ≥2.5 m into watchtower ground door; **hay bales** visible inside open hatch before door closes | The betrayal; plant hay below shaft | VO | `swish`+`scrape` string snap at 0.4; `doubleTake` neck bounce; `step_stone` sprint ×4; `rustle` hay inside | Original `[12]`; hay planted |
| 13 | 38.18–40.38 | The door slammed, and our horn finally blew. | `low_angle` door → tower top | Oak door slams (`doors`); up on ridge/wall the lookout blows horn; distant keeper starts **first watch-bell ring** (so gate holds) | Chronology pays line 1; start bell before stop | VO | `thud`+`creak` slam at 0.25; deep horn layer: `bell` `f:98, ring:1.6` + `whoosh_low` + `buzz` (−16 dB) at 1.2; distant `bell` at 1.8 | Original `[13]` |
| 14 | 40.38–42.88 | I thought she was hiding in there with my totem. | `reaction_closeup` me toward cam (door edge in frame), FOV 40→36 | Tight on me beside shut door: hurt/angry brow, glance back toward brother at market then fist on door once; second distant bell ring | Honest wrong read, kid-clear | VO | `thud` fist on oak at 1.0; distant `bell` #2 at 0.4; `tense` pulse | Original `[14]` |
| 15 | 42.88–46.88 | Arrows hit the stalls. I hid my brother under the stone bridge by the baker. | `15a` `medium` `river-market` (`ArrowSpec` stick) → `15b` `ground_level` under arch | `ArrowSpec` bolts zip & stick quivering into stall posts; I guide crouching brother (`player` only crouches) under low stone bridge beside baker + one little kid; pat his head | Protect brother with adult nearby before chase | VO | `zip` ×3 at 0.2/0.45/0.7; `thud` wood hits ×3; `step_stick` shuffle; `creak` bow draw far | Original `[15]` |
| 16 | 46.88–50.38 | Up the road, the keeper fell on the tower steps, and the bell stopped. | `spot_distant` (cut:true `gate-watch`) az −18°→10°, FOV 52→34 | `ArrowSpec` bolt hits step rail by keeper (`hurt` recoil onto lower steps, non-graphic); rope slips from hand; bell swing dies mid-arc | Cut off gate-hold bell with clear cause | VO | `zip`+`clank` rail hit at 0.9; `hurt` `thud` step fall at 1.2; bell ring chokes off + `creak` rope slip at 1.6; `sting` low | Original `[16]` |
| 17 | 50.38–53.48 | At the wall, our gate started dropping with families still outside. | `low_angle` gate −20°→−12° → widen road | Chains rattle; gate lowers steadily from morning catch toward road while two villagers + baby villager run toward opening from orchard path | Close-and-escalate: everyone locked out | VO | `clank` chain run ×4; `creak` winch; `step_stone` running families ×5; `heartbeat` low pair | Original `[17]` |
| 18 | 53.48–56.75 | Through the tower window, I saw my friend climbing toward the bell. | `over_shoulder` from me looking up high window (az 134°→122°), FOV 44→38 | Past my shoulder up at high tower window: her silhouette climbs stair toward bell wheel, oil rag flapping at belt—not hiding | Turn teller's read; open chase | VO | `step_wood` stairs inside at 0.6/1.0/1.4; `creak` stuck wheel at 2.2; `swish` look up | Original `[18]` |
| 19 | 56.75–59.10 | I told my brother to stay down and ran after her. | `19a` `two_shot` under bridge → `19b` `follow_rear` door push | Quick point `Stay down` to brother beside baker → cut to me shoving tower door open & sprinting in ≥2 m | Active choice: get totem back for brother | VO | `rustle`+`careTap` shoulder tap at 0.5; `creak` door at 1.4; `step_stone`→`step_wood` run ×4 | Original `[19]` |
| 20 | 59.45–62.75 | She wasn't hiding. She was pulling the stuck rope with both burned hands. | `wide` interior shaft (cut:true `tower-inside`) → push | Ground-floor wide shows **hay stack directly under landing**, stairs, wheel: she hangs full weight on stuck rope above, burned palms slipping, oil rag at belt | Pay `[13]`–`[14]` misread visually | VO | `creak` stuck wheel at 0.5; `scrape` palms on hemp at 1.1; `stomp` boot brace; `tense` climbing | Original `[20]` |
| 21 | 62.75–66.48 | Two vexes flew through the wall. Below us, the ravager rammed the tower. | `21a` `dutch` wall pass-through → `21b` `low_angle` base (`ShockSpec`) | Two `vex` mobs (`float` path + `vex_charging`, `iron_sword`) pass straight through stone wall blocks toward her; cut low: ravager hits oak tower posts outside, dust/drop chips (`cutaway` small corner + `shake`) | True-Minecraft danger walls can't stop | VO | `glitch`+`zip` ×2 vex phase at 0.4/0.6; `swish` wings/swords; `boom`+`crack` post ram at 2.3; `debris` chips | Original `[21]` |
| 22 | 66.48–69.42 | I pulled beside her, the wheel turned, and the big bell boomed. | `two_shot` on landing rope (14°→−12°), FOV 44→40 → tilt bell | I leap onto rope beside her (1.6 m pair read), both haul down; oiled wheel finally turns; `BellSpec` big swing + `wave:"both"` ring rolls out over gate | Teamwork pays `[07]` oil + `[05]` rule | VO | `step_wood` jump at 0.3; `scrape`+`creak` wheel freeing at 1.1; big `bell` (`f:220, ring:1.3`) + `whoosh_low` at 1.8; distant `cheer` small + `clank` gate brake | Original `[22]` |
| 23 | 69.42–71.98 | One vex swung its sword and knocked her off the landing. | `three_quarter` −26°→−14°, FOV 44→40 (`hurt` + `fall` path) | While my hands stay on rope, `vex1` charges: `swing` + `iron_sword` arcs across her guard arm (`hurt` red flash/recoil, non-graphic), boots leave landing edge; she tips into shaft | Peak danger right after save | VO | `zip` charge at 0.5; `swish` sword at 1.0; `hit`+`hurt` at 1.15; `whoosh_low` slip at 1.5; music cuts toward `none` | Original `[23]` |
| 24 | 71.98–75.12 | My totem flashed green and gold in her hand as she hit the hay. | `high_angle` down shaft 28°→22°, FOV 50→44 | `FlowKey` `fall` ~3.6 m into planted hay bales; mid-drop her fist clutches my red-corded totem: green-gold `bursts` + brief `glowing` act, hay wisps kick up | Approved totem save payoff | VO | `power_up`+`sparkle`+soft `chime` at 0.9 on flash; `thud` soft hay + `rustle` straw at 1.3; music **`none`** from flash tail | Original `[24]` |
| hold-24 | 75.12–76.32 | — (`# clip 06-truth wait 1.2`) | Hold high-angle → slow settle on still hand & fading motes | 1.2 s real hush: gold-green motes drift down onto straw; my empty red string end lies across her sleeve | Let save & fear land | `—` (clear captions) | Fading `sparkle` tail + `rustle` straw only; `heartbeat` single soft | `wait 1.2` |
| 25 | 76.32–78.52 | She lay still while gold sparks floated off her sleeve. | `reaction_closeup` her face/hand in hay, FOV 40→36 | Still for first beat, then slow blink & breath; gold sparks fade off oil-rag sleeve; red cord tangled round burned fingers | Emotional low point → relief breath | VO | **`in_this_town_sad.m4a` starts** (`mood:"sad"`, `loop:false`); tiny `blink` +0.08 s at 1.3; no stinger | Original `[25]` |
| 26 | 78.52–81.78 | Wall archers shot the vexes, and our golems drove the ravager back. | `26a` `spot_distant` wall archers → `26b` `wide` open gate road (cut:true `gate-watch`) | Wall guards loose arrows (`ArrowSpec` `hit` on vexes → `poof`); through held-open gate two iron golems stride out ≥2 m & shove ravager back from tower road | Clear danger so kids can leave bridge | VO | `zip`+`thud` bow shots ×2 at 0.4/0.8; `poof`-like `pop` soft ×2; `whoosh_low` golem arms; `stomp`+`clank` golem steps; `crack` ravager shove | Original `[26]` |
| 27 | 81.78–84.62 | My brother ran in with the baker and opened his coat. | `medium` ground floor (cut:true `tower-inside`), −18°→14°, FOV 44→40 | Safe road outside door behind them: brother runs in from bridge side with baker right behind, skids to hay, pulls orange coat open with both hands | Bring planted coat back to teller | VO | `step_stone`→`step_wood` ×4; `scrape` skid at 1.6; `rustle` coat open at 2.1; sad track continues | Original `[27]` |
| 28 | 84.62–86.75 | Inside was her totem on its green string. | `prop_closeup` 16°→−8°, FOV 42→34 | Inside orange lining: gold totem hanging on **green** string (exact `[01]`/`[03]`/`[11]` green cord); brother's small fingers hold edges open | Visual reveal on mute | VO | Soft `sparkle` very low at 0.6 + `rustle` lining; no `ding` | Original `[28]` |
| 29 | 86.75–88.68 | She gave him hers before she took mine. | `two_shot` brother & me over hay, FOV 44→40 | My face drops from anger to wet-eyed understanding; brother nods & touches his chest where she tucked it | Plain moral logic in nine words | VO | `breath` air only + `rustle` hay as I kneel (`player`) beside her | Original `[29]` |
| 30 | 88.68–91.65 | The burned hands. The oil rag. Climbing toward the bell. | Three matched inserts (`30a` palms → `30b` belt rag → `30c` low up-angle rope/bell) | Quick close on her rope-burned fingers still round red cord → oil rag at her belt → look up rope she climbed to turned wheel & bell | Paid clue list re-read (`WHY-IT-WORKED`) | VO | Three soft `tick`s at 0.25/1.15/2.0 under VO; sad melody carries; no swooshes | Original `[30]` |
| 31 | 91.65–94.55 | "He had none," she whispered. "And the gate needed the bell." | `two_shot` me kneeling beside her in hay (az 10°→−8°), FOV 42→38 | She props on one elbow, weak apologetic smile, nudges my empty red string back toward me; I shake head & fold her fingers over it | Motive in plain kid dialogue; zero speechifying | VO | Voice close & level; soft `rustle` hay at 0.3; **zero SFX on dialogue** | Original `[31]` |
| hold-31 | 94.55–94.95 | — (`# clip 07-morning wait 0.4`) | Warm hay close hold → dawn wipe | Hold her small smile into morning light match-cut on gold totem | Step into next day | `—` | Sad chord continues across cut | `wait 0.40` |
| 32 | 94.95–97.88 | Next morning on her porch, my brother gave her totem back. | `two_shot` (cut:true `friend-porch`, morning), FOV 44→40 | Her forearm wrapped in clean cloth sling; brother stands on tiptoe holding green-string totem out with both hands; she takes it gently | Return what she gave away | VO | `step_wood` tiptoe at 0.4; `rustle`+soft `clank` handoff at 1.6; morning `village` birds | Original `[32]` |
| 33 | 97.88–100.88 | "Next year you get your own," she said, tying it on her wrist. | `prop_closeup` wrist tie → tilt faces, FOV 42→36 | One-handed awkward knot; brother helps loop **green** string onto her good wrist; she taps his bare wrist on `"your own"`, both smile | Close brother loop warmly | VO | `rustle` knot at 1.4; `careTap` tap at 2.1; soft `tick` | Original `[33]` |
| 34 | 100.88–104.22 | When the practice bell rang, she flinched, so I held the rope with her. | `34a` `face_closeup` flinch at tower base → `34b` `two_shot` rope (cut:true `gate-watch` morning) | Keeper gives gentle test ring; she startles half-step back, bandaged hand hovering on rope; I step beside her & lay my hand over/next to hers on hemp; we pull once together | Physical after-effect + earned comfort (no speech) | VO | `bell` (`f:260`) at 0.2; `step_stone` flinch at 0.45; `scrape`+`creak` shared pull at 2.3; `bell` warm answer at 2.7 | Original `[34]` |
| 35 | 104.22–107.58 | My best friend stole my totem, and used it to keep our gate open. | `pull_back` 12°→−12°, FOV 40→52 | From two hands on rope widen past repaired posts to **big gate standing open** in morning sun, brother & keeper & baker talking below, golems back by wall | Line-1 flip + wide truth image | VO | Sad track resolving tail; `step_stone` town morning; distant `bell` tail; no stinger | Original `[35]` |
| 36 | 107.58–110.48 | Subscribe if you have a friend who'd hold the rope too. | Hold warm wide → `fadeBlack` last 10 f | She bumps my shoulder with her good shoulder (rhymes `[03]`), both keep holding rope as gate stays open; gentle fade | Post-payoff CTA only | VO | Voice clip gain matched within ~1 dB of body; music tail fade; **no `pop`/`ding`**; `fadeBlack` | Original `[36]` |

---

## 7. Shot cards (key shots; same fields apply to every row)

All lenses are **vertical FOV** from `scripts/mcshort/cam_director.py` (`28–58°`). Tight solo shots look at/near `"cam"` (`|az| ≤ 22°`); two-person exchanges use `two_shot` (1.6–2.2 m) or depth-stacked OTS (`±124–136°`); never >2 face close-ups in a row; only `player` rigs crouch; never `"rise"`; `>=1.2 m` lens clearance; exterior `z ≥ wallZ + 0.35`.

- **01 · Hook / warmth before betrayal:** Full→medium `three_quarter` (az −30°→−16°, el 5°→3°, FOV 44→40), focus red-string knot + both faces · `push`, motion at f0 (bell swing + tying + apple roll) · Continuity: red = mine, green = hers locked for whole film; bell post & gate on one depth axis so `[05]` geography matches; brother right of pair, not blocking faces.
- **04 · Unprotected brother / ache:** Top-down `overhead` (el 56°→48°, FOV 54→50), three wrists triangular · `hold` + small drift · Continuity: changes size/height/side from `03`; brother bare wrist has **no** string/mark until green string is hidden inside coat in `11` (never worn visibly before `28`).
- **05–07 · Gate-bell rule & clue plant / plain proof:** Depth `wide` (FOV 50→46) → gate `low_angle` (FOV 42→36) → hand `prop_closeup` (FOV 42→34) · hard cuts on ring stop / rag tuck · Continuity: morning gate drops only **0.6 m onto wooden test catch** so `[17]` full drop is clearly bigger; oil rag stays tucked in her right belt loop through `31`.
- **09–13 · Surprise attack & snatch / shock → hurt:** `whip_pan` + `ShockSpec` tree burst → `low_angle` raiders → `ground_level` cart flip → OTS lift hiding green tuck → `face_closeup` snatch → `cut:true` `wide` tower door + hay hatch → `low_angle` slam + horn · Continuity: `river-market`→`gate-watch` switch happens on `12b` with `cut:true`; her sprint carries same totem pose across cut; no horn SFX before `13` (`10` explicitly says before anyone blew it); keeper's two distant bell rings sit in `13`–`14` before `16` stops them.
- **15–19 · Protect & misread turn / urgency:** `ArrowSpec` stick hits in stalls → low arch two-shot → `spot_distant` keeper fall → `low_angle` gate drop → OTS high window climb → bridge two-shot → `follow_rear` door entry · Continuity: baker + one villager child remain under arch with brother (never left alone); `ArrowSpec` `to` hits rail beside keeper (non-graphic `hurt` recoil); `18` window axis matches `tower-inside` stair side so climb direction agrees inside/outside.
- **20–24 · Tower rescue / dread → awe → shock:** Interior `wide` establishing hay directly beneath landing → `dutch` vexes through wall → `two_shot` rope pull + `BellSpec` `wave:"both"` → `three_quarter` vex `swing` + `hurt` → `high_angle` `fall` + green-gold `bursts` into hay · Continuity: `tower-inside` camera stays inside open shaft void (`cutaway` near-wall cell only if side lens clips); vexes use `float` `FlowKey` path through solid stone (true vex behavior) while camera never crosses wall; friend falls ~3.6 m onto planted hay with totem pop triggered on vex hit + drop; `maxCuts: 1` per cue.
- **25–31 · Mercy & reveal / grief → gratitude:** Hay `reaction_closeup` (`blink` +0.08 s) → `cut:true` wall/golem clear → interior `medium` brother entry → `prop_closeup` green-string totem → kneeling `two_shot` → three clue inserts → hay `two_shot` whisper · Continuity: `26` clears vexes & ravager before `27` kids move; my popped totem is gone after `24` (only empty red cord + fading motes remain—no duplicate gold totem in `31`); zero stingers on `29`–`31`.
- **32–36 · Next morning / healed bond:** Porch `two_shot` hand-back → `prop_closeup` green knot → tower-base `face_closeup` flinch → shared-rope `two_shot` → `pull_back` open-gate wide → `fadeBlack` · Continuity: bandaged right forearm stays wrapped in `32`–`34`; brother helps tie green string on **her** wrist; keeper & posts repaired; CTA holds image & level-matched VO with no `pop`.

---

## 8. Cast, sets & engine hooks

### Cast (`CAST` in `build_autokey.py`)
| Role | Spec | Height | Notes |
|---|---|---:|---|
| `me` | `player` · `wide/itt_red` | 1.8 | Red totem string; `lift`, `point`, `reach`, `kneel`/crouch only as player |
| `friend` | `player` · `wide/itt_girl` | 1.8 | Green totem string, oil rag belt prop, rope-burned palms, morning cloth wrap |
| `brother` | `player` · `wide/itt_kid` | ~1.3 staging | Orange hoodie/coat hides green-string totem `11`→`27`; verify fig `scale` support, else frame lower with `h:1.3` cam target & apple basket |
| `keeper` | `villager` · `type/plains` + `profession/fletcher` | 1.95 | Bell keeper; no crouch; step `hurt` in `16` |
| `baker` | `villager` · `type/plains` + `profession/butcher` | 1.95 | Pinned by cart `10`→`11`, freed & shelters kids `15`, brings brother `27` |
| `guard1..2` / `archer1..2` | `player` · `wide/explainer_builder`, `wide/server_friend_a`, `wide/sterling` | 1.8 | Gate guards `05`–`06`/`17`; wall bow/crossbow shots `26` |
| `fam1`, `fam2`, `vkid` | `villager` `type/plains` (+ `baby:True` for `vkid`) | 1.95 / 1.0 | Families outside gate `17`, run in after `22`/`26` |
| `golem1..2` | `iron_golem` | 2.7 | Morning gate post `01`/`05`; drive ravager back `26`; never crouch |
| `ravager` | `ravager` | ~2.2 | Tree burst `09`, cart flip `10`, post ram `21`, pushed back `26` |
| `evoker` | `evoker` | 1.95 | `cast` behind pillagers `09` / ridge |
| `pil1..3` | `pillager` (crossbow slots) | 1.95 | Crossbow volleys `09`–`16` |
| `vex1..2` | `vex` (`iron_sword` + `vex_charging`) | ~0.9 flying | `float` path through tower wall `21`; `swing` knocks friend `23`; shot down `26` |
| `drillguard` | `player` · `wide/server_friend_b` | 1.8 | One-life hay drill flash `02b` |
| `mum` (opt.) | `player` · `wide/server_mom` | 1.8 | Morning-after background at porch/gate if frame needs family anchor |

### Sets (`sets/build_sets.py` — `Stage` + `write_anchors` + `spots.json`)
1. **`gate-watch`** (+ `gate-watch-dawn` via `Stage.write_variant` for morning after): curved ≥3 m cobble lane linking **big oak/iron gate** (keyed drop cells: morning 0.6 m test catch vs. full drop `17`, braked open `22`/`35`) + wall-walk archer anchors + **watchtower exterior** (ground oak door via `raw.doors`, side hatch showing **hay bales** inside `12`, lower stone steps for keeper `16`, high bell window facing lane `18`, oak corner posts rammed `21`, `BellSpec` bell cell at top `y≈5.5`). Spots ≥2.6 m apart; bell post, gate teeth, tower door, keeper steps, wall road each used ≤2–3 times.
2. **`river-market`:** outside-wall stall bend by river trees: fruit stall + roped apple cart with hinged/flipping frame & scatter `items` (`item/apple`), baker anchor beside wheel, **low stone bridge arch** over ditch beside stalls (dry sheltered pocket for brother + baker + `vkid`), breakable leaf/branch cells at tree line for `ShockSpec` `09`, oak gate-post wipe anchor for `hold-07`/`08`.
3. **`tower-inside`:** stone ground room with **stacked `block/hay_block` directly under shaft**, open door to road (`27`), right-wall oak stair to **landing y≈3.6**, large oak wheel + hemp rope line + ceiling `BellSpec` bell, high window aligned with `18`, solid stone wall run for vex `float` entry `21`, open central shaft void ≥2.2 m wide for `high_angle` fall `24` and clean close cams (`cutaway` single near-wall cell only if required).
4. **`friend-porch`:** small sunny cottage porch (`Stage.add_porch`, morning gold) beside tower lane for `32`–`33`; motivated cut back to `gate-watch-dawn` rope & open gate `34`–`36`.

### Engine hooks used (all verified in `types.ts` / `safecraft.py`)
- `bells` (`BellSpec`: `at`, `rings`, `swing`, `wave:"both"`, `radius`, `color`) for `01`, `05`, `13`–`14` distant, `16` dying swing, `22` big boom, `34` test + answer.
- `arrows` (`ArrowSpec`: `f`, `from`, `to` stick with quiver / `lens` whip / `hit` + `dist` auto `hurt`) for pillager bolts `15`–`16` & wall archers `26`.
- `shocks` (`ShockSpec`) for ravager tree burst `09` & post ram `21`; `cutaway` + `bursts` + `items` (`item/apple`, `item/totem_of_undying`) + `shake` for cart flip `10`, snatch `12`, totem pop `24`.
- `FlowKey` (`walk`, `float`, `fall`) + acts (`lift`, `reach`, `point`, `careTap`, `doubleTake`, `shrug`, `cast`, `aim`, `charge`, `swing`, `hurt`, `fall`, `headDrop`, `nod`, `expr`: `happy`, `worried`, `angry`, `shock`, `sad`, `happy_tears`); `blink` timing only if `eyelids` used on `25`; `mudTints` 0 before contact; `fadeBlack` on `36`.
- Vanilla textures to confirm after `npm run setup:assets`: `item/totem_of_undying` (verified earlier), `item/apple`, `item/bow`, `item/arrow`, `item/crossbow_standby` / `crossbow_arrow` (verified), `item/iron_sword` (verified), `block/hay_block`, `block/bell`, `block/iron_bars`, `block/oak_door`, `block/oak_log`, `block/cobblestone`, `block/stone_bricks`.

---

## 9. Captions & audio plan

- **Voice & captions:** Channel ITT TTS settings (`scripts/tts.py` default `en-US-GuyNeural`, natural American male; reuse channel voice rather than changing it), then `narration.py build <slug> --require-alignment --wpm 235 --gap 0.25`. Measure each raw clip's speech level and match within ~1 dB (especially `[31]` whisper acting and `[36]` subscribe—keep intelligible, never 16 dB down). Captions: `mc-pixel` UPPERCASE white w/ black outline, `y:0.715`, `default` shader, cleared on `hold-*`; 0–3 s top UI pill `SHE STOLE MY TOTEM`; no drawn text in sets (evoker trophy in `02` is a torn plain illager banner, no letters).
- **`sound.json` music contract (verified `read_sheet` + `topic_music`):**
  - Top level: `"music": { "track": "assets/music/InThisTownMusic.aac", "gain": -16, "duck": 1.2, "sections": [...] }`. Confirm `assets/music/in_this_town_sad.m4a` is allowed in the topic's `sound.music.extraFiles` and `minShare` is met (non-`none` sections cover >90% here).
  - Every section keeps a valid `mood`; first section starts on `"01"`:
    - `{"from":"01","mood":"town"}`
    - `{"from":"04","mood":"curious","gain":-1.0}`
    - `{"from":"09","mood":"tense","gain":-0.5}`
    - `{"from":"18","mood":"curious","gain":-1.5}` (misread cracks at window) → `{"from":"21","mood":"tense","gain":0.5}`
    - `{"from":"24","mood":"none","at":1.0}` silence from totem flash tail across `hold-24`
    - `{"from":"25","mood":"sad","track":"assets/music/in_this_town_sad.m4a","loop":false,"gain":-15.5}` single play through `36` (est. `76.32 → 110.48 s` ≈ **34.2 s** + short tail ≤ **39.2 s**; if aligned window ever exceeds 39.2 s, move `from` to `"25"` `at:0.6` or trim earlier—never loop it).
- **Beds:** `village` (`01`–`08`, `32`–`36`), `wind` + distant `crowd` cut at attack (`09`–`19`), `room` close stone air (`20`–`25`, `27`–`31`) with `cave`/stone hush low under `hold-24`.
- **SFX (~75–85 placements ≈ 41–46/min):**
  - Footwork (`step_stone`/`step_wood`/`step_grass`/`step_stick` with `repeat`/`every`), cord/rag/coat `rustle` + `scrape`, chest/door/gate `creak` + `clank` + `thud`.
  - Watch bell: `bell` default / `f:220–260, ring:1.0–1.3` timed to `BellSpec.rings`; gate brake `clank` at `22`.
  - **Raid horn (`13`):** no literal `horn` SFX exists in `sound.py`'s 58 SFX; layer `bell` (`f:98, ring:1.6`, `gain:-10`) + `whoosh_low` + low `buzz` (`dur:0.8, gain:-16`) for one deep bronze alarm blast, then verify by listening on phone-like EQ (swap down if `buzz` reads cartoonish).
  - Combat: ravager `stomp`/`boom`(once or twice max per `sound.py` note)/`crack`/`break`/`debris`; arrows `zip` + `thud` on stick; evoker/vex `slide_up` + `sparkle` + `glitch`/`zip`; vex sword `swish` + `hit`; golems `whoosh_low` + `stomp` + `clank`.
  - Totem save (`24`): `power_up` + `sparkle` + soft `chime` as **action magic**, then drop to `none`; **zero** `ding`/`chime` on coat reveal `28`–`31` or CTA `36`.
  - All cues use **`at`** (or `word`+`nth`) and `gain`/`trim` relative to voice; `riser` only if end-aligned. Mix target ≈ `-14.8 LUFS`, peak `≤ -2 dB`, voice ~14 dB over bed; inspect `out/sound/<film>/{effects.txt,timeline.png}` after `npm run sound -- build <slug>` and **listen** before GHA full render.

---

## 10. Six-point Retention Audit & honest risks

1. **0–2 s specific loop:** Bell swinging + best friend gently tying my red totem string while line 1 says she stole it before the horn. Four concrete objects (two totems, red/green strings, bell/gate, little brother) read in frame 1; premise + one-life rule + brother's lack all land by `12.4 s`.
2. **Overlapping questions:** Q1 (why would she steal it?) opens at 0 s; Q2 (one save / eleven-year-old has none) adds personal fear by `12.4 s`; Q3 (bell/gate + burned hands) plants the solution at `12.4–20.3 s`; attack/cart/snatch (`23–38 s`) pays line 1 while opening tower mystery; bell stop + dropping gate (`46.9–53.5 s`) raises town stakes right before window climb (`53.5 s`) cracks the misread; bell boom (`66.5 s`) closes gate loop just as vex knock-off (`69.4 s`) opens life-or-death beat; green-string coat reveal (`81.8–94.6 s`) closes Q1/Q2 last; morning flinch/rope (`100.9 s`) pays Q3 emotionally.
3. **Mute-readable plot:** Red vs. green strings → bare little wrist → bell ring gate up / stop gate dips → oil rag + burned palms → calm walk outside → ravager tree burst & cart on baker → green flash tucked in orange coat → red-string snatch + door slam + horn → arrows + brother under arch with baker → keeper falls, bell stops, gate drops on fleeing families → girl climbing high window → inside hauling stuck rope → vexes through wall + post ram → two kids pull, wheel turns, bell wave → vex knocks her into hay + green-gold flash → archers/golems clear → brother opens orange coat showing green-string totem → burned hands / rag / bell inserts → morning hand-back + green knot → bell flinch → two hands on rope + open gate wide.
4. **Physical emotion + real silence:** Kind knot-tying, covering brother's bare hand, wincing at her burns, heaving cart off baker, patting brother under arch, adding my weight to her rope, kneeling in hay, folding her burned fingers over the red cord, tiptoe hand-back, helping one-handed knot, stepping in when she flinches. `wait 1.2` after the totem flash is real quiet with cleared captions; zero stingers on her whisper.
5. **Zero AI tells / kid English:** 424 words; max cue & sentence 15 words; only ≥10-letter words `watchtower`, `whispered`; 0 `!`, colons, semicolons, dashes, or metaphors; only `-ly` word `finally`; no `"Wait."`, no `"nobody knew"`, no lesson speech (`[29]` is 9 plain words; `[31]` is two short kid sentences).
6. **Planted / rhymed ending:** Line 1's theft flips into `"used it to keep our gate open"` over the open-gate wide; `[01]`/`[03]` string care & shoulder bump rhyme in `[33]`/`[36]`; `[05]`–`[06]` bell/gate rule rhymes in `[34]`–`[35]` with her flinch answered by my hand on the rope; CTA follows the image into `fadeBlack`.

**Honest weaknesses / things to watch in build:**
- **One narrator for all dialogue:** `[31]` (friend) and `[33]` (friend) are read by the single TTS voice per channel convention; staging keeps her clearly on screen / in two-shot with `talk` on her so kids never confuse who speaks. `"He had none"` = her plain shorthand for no totem; if you want it even clearer for young kids, `"He didn't have one"` (+1 word) is an easy swap.
- **Snatch motive realism:** She grabs without a long explanation mid-attack; `[11]`–`[13]` must play fast and chaotic while keeping the green-string tuck visible past my arm—check on the smoke sheet that viewers *can* spot green without it looking obviously spelled out.
- **Non-graphic PG action:** Keeper's `16` hit lands on the rail beside him (recoil/slip on steps); friend's `23` vex hit uses brief `hurt` flash + fall into planted hay, no wound detail. Verify `vex` charge & `ravager` contact never clip through her body before the knockback frame.
- **TTS drift / cut:** 110.5 s estimate leaves ~7.5 s under 118 s; slower raw TTS may push aligned runtime over—move up a cut under 3:00 rather than raising WPM.
- **Local toolchain still unprovisioned:** `numpy`, `PIL`, `edge_tts`, `pocketsphinx`, `ffmpeg`/`ffprobe`, `node_modules`, populated `public/`/`mc-assets` are missing locally and `node v22.22.3` < `>=24`. No aligned audio, mix, smoke sheet, thumbnail PNG, or MP4 is claimed yet. Light local steps use `nice -n 19`; full/patch renders go to **GitHub Actions** (`.github/workflows/render.yml`).

**Build sequence on your script yes:**
1. `npm run setup:assets` + `npm run new -- "In This Town, My Best Friend Stole My Totem Before the Horn" --topic in-this-town` (no `--cut` flag exists), replace starter sets/autokey with this packet.
2. Provision TTS/alignment + `numpy`/`PIL` → record clips, level-check within ~1 dB, `narration.py build … --require-alignment --wpm 235 --gap 0.25` → write `sound.json` + `sound.py build` & listen.
3. `nice -n 19` preflight / `stage` / `scripts/mccheck/mcq.py gate` (**0 FAILs**: `CAST_POP`, `FACING`, `SCENE_REUSE`, `compose.see`) → `smoke` contact sheet → `typecheck && check` → GHA render + `thumbnail.py` → pull MP4 frames/chunks and self-review/fix before calling it done; only then move to a second film.
