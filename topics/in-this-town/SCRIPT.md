# Writing an "In This Town" script

> **HARD GATE — read [`WHOLESOME-STORY-CRAFT.md`](../../docs/retention/WHOLESOME-STORY-CRAFT.md) first. Every idea must be EQUAL OR BETTER than the owner reference *In This Town, Everyone Gets a Flower Except Me* (`reference/how-to-make-a-perfect-short-by-the-owner/`) — never below it. Fill the `Earned Ending Ledger` in `projects/<slug>/review.md` BEFORE TTS. No forced "we sorted it out YAY" endings, no unexplained returns, no community joy without witnessed proof.**
>
> First read [`OWNER.md`](OWNER.md) and [`WHOLESOME-STORY-CRAFT.md`](../../docs/retention/WHOLESOME-STORY-CRAFT.md). Hook inside `0–2s`, show clear visual contrast by `2–14s`, keep every story **touching, wholesome, with a genuinely earned ending**, speak naturally (never repeat `"nobody knew / nobody knows why"` filler!), move across distinct town zones, and never stall `30s+` on documentary trivia.

## 0. Primary Story Engine: Wholesome Empathy + Visible Earned Payoff (`WHOLESOME-STORY-CRAFT.md`)

Instead of cold mob trivia (`"Piglins hate non-gold"`) or grim horror twists, drive the plot with **human heart, active trying, selfless courage, and an earned good ending**:

| Time | Beat | What It Does |
|---|---|---|
| `0:00–0:02` | **Curiosity Hook** | Open naturally with an intriguing personal truth (*"In this town, I was hated by others."*). **Never spam `"nobody knew why nobody..."`.** |
| `0:02–0:14` | **Visual Contrast & Silent Rejection** | Immediately SHOW why others get love and the hero doesn't across movement down the street (e.g., Golem giving flowers -> stops & stares -> hero intimidated -> skips hero for another kid). |
| `0:14–0:40` | **Active Trying & Relatable Struggle** | Let the hero try to fit in across distinct locations (courtyard, bakery, water well, farm), rooting any disguise/flaw cleanly in Minecraft mob lore (no offensive tropes). |
| `0:40–1:05` | **Costly Act + Witness** | The hero makes a risky, visible choice that *causes* the resolution (e.g., uses his disguise to lure the swarm into the trap pit) and someone who matters **sees it happen**. Cue **one non-looped play of `assets/music/in_this_town_sad.m4a` (`"loop": false`, `<= 39s`)** on the deepening beat. |
| `1:05–1:25` | **Mask-Off Reveal / Mercy / Return — WITH CAUSE** | Disguise washes away -> hero braces for rejection -> earned response. Every return, gift, or forgiveness must be **set up earlier and caused by something shown on screen** — never a character reappearing with a told excuse. |
| `1:25–end` | **Public Payoff & Sunrise Warmth** | Cut from storm to warm sunrise: doors open, townspeople **witness the proof** and react (e.g., see the baby zombie on the golem's shoulder and understand/cheer). No unexplained town-wide happiness, no oversized cost-free reward. |

**Key Writing Rules:** Keep plain Grade 3 conversational sentences (`<= 12 words`, ~220–260 WPM), match every spoken noun/action visually on screen (`Muted Video Test`), never camp `> 2–3` beats in one corner (**it depends on the scene**), and **never loop `in_this_town_sad.m4a`**. Fill the `Earned Ending Ledger` in `review.md` before TTS; if the hero didn't *earn* the ending with an on-screen act, rewrite the story — do not animate it.

---

## 1. Pacing & Voice Reference (`Monster Village` Speed Benchmark)

*(Word-speed reference from our 20k–50k benchmark shorts. **Note:** Do NOT copy `"nobody knew"` repetition, `30s+` comfort/tour stalls, or bleak grimdark endings — follow §0 & `WHOLESOME-STORY-CRAFT.md`.)*

| Metric | Target Range |
|---|---|
| Runtime | `55s–165s` (never exceed `178.0s` YouTube Shorts cap) |
| Pace | **220–260 words a minute** (`narration.py --wpm 255`, `--max-pause 0.43`) |
| Sentence / Beat Length | **1.5s–3.8s max per visual setup** (`6–14` words per cue; split longer lines into 2 cues OR use `sub_shots=[...]`) |
| Vocabulary | Grade 3 plain words (`~7 in 10` one-syllable words, zero "wise-old-man" AI prose) |
| Perspective | Consistent `"I"` or third-person; one name per character |

---

## 2. Story Shape: Throw Main Idea First, Show Every Action

1. **Hook (`0:00–0:03`) — Main Idea First:** Drop straight into the personal rule or conflict in plain English (*"In this town, anyone who broke a promise saw their glass floor crack."*). Never warm up with backstory, comfort tours, or `"nobody knew"` filler.
2. **Visual Proof (`0:03–0:15`) — Show Contrast Immediately:** Prove the rule physically on screen (characters walking, handing over an item, doors opening, cracks forming — **never** stand still reciting lore).
3. **Active Trying & Escalation (`0:15–0:45`) — Every Clause Has a Camera Subject (Place, Object, or Group):** Whenever the narrator mentions a place, object, or action (*"walked into the dark trees"*, *"emptied the chest"*, *"stole the glowing lantern"*, *"fish, coconut, house"*), the camera focuses on **that exact place/object** (or uses a readable **wide/group shot** when many objects are named together so the camera never jumps crazily), and that pickup/handoff/door/walk MUST visibly animate (`ShotBuilder` `actions=[...]` / `walk`). **Zero narration-to-video mismatches — never render until every frame qualifies 100/100.**
4. **Emotional Turn + `in_this_town_sad.m4a` (`loop: false`):** Use `# clip <name> wait 1.2` before silent reactions or forgiveness moments (`happy_tears`), and switch `sound.json` to `in_this_town_sad.m4a` (`"loop": false`).
5. **Earned Ending (`0:55–end`):** End on a physical transformation or homecoming payoff (sunrise walk, doors opening, healed town) that the hero **earned** through an on-screen costly act with a witness/evidence, and where every return or community change has a shown cause. Never chop off mid-emotion with `"like and subscribe"` and never hand over "we sorted it out YAY" happiness.

---

## 3. Script Craft Moves

1. **The title/hook is sentence one.** `"In this town,"` + one immediate conflict or weird rule (`<= 14` words, `< 3.5s`).
2. **Every clause names something a camera can see.** Cut any clause with no visible actor, prop, or consequence.
3. **Never skip middle steps ("No Believe Me Bro").** If someone picks up a backpack, puts on armor, or slips on boots, animate `reach` -> `items` pickup -> `held`/`armor` swap.
4. **3–4 second visual rhythm.** No single camera setup holds longer than `4.0s` (`preflight.py` enforces this ceiling). Split long beats into two cues or `sub_shots=[...]`.
5. **Lists come in threes with sub-cuts.** Three nouns = three quick visual beats (`shots: [...]` keyed to `@word`).
6. **Zero AI tells.** Read every line out loud to a 9-year-old. If it sounds like an essay, trailer, or wise old man, rewrite it.


**12. Longest sentence, then shortest.** "Finally, the clouds began to clear down, and what I saw made me realize why
nobody had ever been allowed to return to the ground." Twenty-five words, the longest sentence in the script, and it
still has not said what he saw. Then: "The entire world below was dead." Six words. Only after the picture comes the
reason, and the reason turns the first sentence inside out: the town was never a mystery, it was a shelter. Then four
words and the video is over. *Rule: delay, picture, reason, stop. The reason must change what sentence one meant.*

## 4. The voice

- **One teller, "I", past tense, start to finish.** No narrator outside the story.
- **Plain words.** About 7 words in 10 have one syllable. A nine-year-old follows all of it.
- **No names.** Roles only. Nobody has to remember who Jake is.
- **Time words carry the story forward.** Sentences open with: *Every morning. Whenever. Sometimes. One day. That
  night. First. For the next few weeks. The next morning. For a moment. Then. For hours. Finally.* The viewer always
  knows where they are.
- **"But" and "So" do the turning.** "But that only made me more curious." "So, I decided to find out." "But there
  was still a problem." "So, I packed a bag."
- **Short sentences are for turns.** These are all nine sentences of six words or fewer: *What was down there? ·
  Then he walked away. · That night, I couldn't sleep. · So, I decided to find out. · But there was still a problem. ·
  "Then I'll finally know," I replied. · Then, I pulled the cord. · The entire world below was dead. · Subscribe to
  save me.* Read only those and you have the plot.
- **Almost no dialogue.** Three spoken lines in 718 words, and each one is a hinge.
- **No lesson.** The script never says what it meant.

## 5. The beat sheet to fill in

Write to these budgets. The total should land between 640 and 770 words.

| # | Beat | Words | Write |
|---|---|---|---|
| 1 | Hook | 12–18 | "In this town," + the impossible fact |
| 2 | Mysteries | 30–45 | What nobody knows. Two or three things |
| 3 | The tour | 70–100 | How the town lives. Lists of three. Things only. End on "It was actually a pretty good …" |
| 4 | The itch | 12–25 | "but there was one thing…" + the wish, as a question or one flat fact |
| 5 | The adults say no | 30–45 | Sensible reasons. End on "But that only made me …" |
| 6 | The tease | 30–45 | A glimpse or a sound that stops when he looks |
| 7 | The elder's warning | 35–45 | The one who should know. One line of dialogue: the rule, no reason. They walk away |
| 8 | The decision | 25–35 | Can't sleep. The planted question. "So, I decided to …" |
| 9 | Attempt 1 fails | 35–50 | Cheap, physical, funny. People laugh |
| 10 | Attempt 2 works | 45–60 | Secret, slow, and it works |
| 11 | The price | 35–50 | What it will cost. Where he must go |
| 12 | Packing | 20–30 | Four objects, and one that says who he is |
| 13 | The friend | 25–35 | Two lines of dialogue. The second is the theme |
| 14 | The edge | 65–85 | Arrive. One thing the body feels. Look back at the tour. Three small actions |
| 15 | The act | 45–60 | "For a second…" Then what happens, sense by sense |
| 16 | The wait | 30–40 | One more beat before the answer |
| 17 | The reveal | 50–65 | Long sentence that delays. Short sentence that shows. The reason. It rewrites the hook |
| 18 | The button | 4–6 | "Subscribe …", as a line only this story could end on |

## 6. Before you record

- [ ] `review.md` has a complete **Earned Ending Ledger** (`WHOLESOME-STORY-CRAFT.md`): specific premise, Causal Act, cost, witness, setup→payoff list, on-screen cause for every return/change/gift, proportional reward, and why this idea is equal-or-better than the reference.
- [ ] **No forced ending:** no unexplained return, no sudden town-wide joy without witness/proof, no reward bigger than what the hero earned.
- [ ] Sentence one starts "In this town," and is the title.
- [ ] "Nobody knew" (or the same idea) twice before second 12.
- [ ] The tour is only things a camera can see, and nothing has gone wrong yet.
- [ ] The wish fits in five words.
- [ ] Someone who should know the answer refuses to give it.
- [ ] The teller asks the planted question out loud before the first attempt.
- [ ] One failure that is funny. One success.
- [ ] A bag is packed.
- [ ] One friend, two lines.
- [ ] The look back names things from the tour.
- [ ] The reveal is a picture in one short sentence, then the reason.
- [ ] The reason changes what sentence one meant.
- [ ] The last line starts "Subscribe" and is under seven words.
- [ ] Every line of the script is one shot, and every line names something to show.
- [ ] `python3 scripts/narration.py build <film> --estimate` says 150–176 seconds. **Over 178 fails the check: no film runs over three minutes** (strict rule, `AGENTS.md`).
- [ ] Read only the sentences of six words or fewer. Is the plot there?
- [ ] No sentence is copied from the reference. We borrow the shape, not the words.
