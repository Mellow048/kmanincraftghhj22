# Hit Playbook — Why the 3 20k+ Videos Worked (vs. Why Weak Models Miss 1k)

> **Evidence boundary:** The three archived films (`Monster Village Part 1`, `Creeper Parents`, `Enderman Parents`) are owner-reported **20k–24k view** hits (`topics/in-this-town/reference/`). The numbers below are measured from the delivered MP4s; creative interpretations are hypotheses to test, not algorithm guarantees.

## 1. Measured Export Facts (from `WHY-THE-3-HITS-BLEW-UP.md`)

| Film | Runtime | Cuts / Median Shot | Max Still | Luma (start / mid / end) | Captions |
|---|---:|---|---:|---|---:|
| **Monster Village Part 1** | 175.0s | 67 / **2.55s** | 0.5s | **101.0** / 68.7 / 72.7 | 100.0% |
| **Creeper Parents** | 100.4s | 48 / **2.03s** | 0.3s | **152.5** / 102.0 / 118.9 | 100.0% |
| **Enderman Parents** | 105.6s | 50 / **2.03s** | 0.7s | **121.6** / 93.0 / 86.8 | 99.9% |
| **Everyone Gets a Flower Except Me** | 119.0s | `McShort` ref | — | Owner-reported **71% stayed / 2.5k views** | 100% |

All 3 hit **source snapshots** (`narration.md`, `scene*.tsx`, `kit.tsx`, `world.tsx`, `sound.json`, `timing.json`, `ANALYSIS.md`, `shot-log.md`, contact sheets) are archived right inside `topics/in-this-town/reference/{monster-village-part-1,creeper-parents,enderman-parents}/source/`. See **[AUTONOMOUS-BASELINE-GUIDE.md](AUTONOMOUS-BASELINE-GUIDE.md)** for the full 4-reference floor & offline critic fallback.

Notice:
- **Opening frames are bright and legible** (luma 101–152, clear subject silhouette, zero dark mud).
- **Median shot is ~2.0–2.6s** (NOT hyper-cutting every 0.8s, and NOT holding 6–9s talking heads!).
- **Every word is punchy, first-person, kid-simple English** (~4–12 words/line, zero documentary narration).

## 2. The 5 Real Craft Differences (Why Recent Weak-Model Films Flopped)

| What the 3 Hits Actually Did | What Weak Models Kept Doing Instead |
|---|---|
| **1. Concrete mob/body paradox in Line 1:** *"I am the only cat. Everyone else is a creeper."* / *"I have never seen my mum's face. She is an enderman."* / *"I was the only one who was not a monster."* | **Abstract noun rules** copied loosely from *Flower*: *"expected names"*, *"lantern only burns for truth"*, *"every apology grows a flower"*. You **cannot draw "expected" or "truth"** in Minecraft — instant narration-video mismatch! |
| **2. Vanilla Minecraft mechanics ARE the jokes & plot:** Creepers flee cats, hiss, have no arms. Endermen scream at eye contact, wear pumpkins, teleport, carry blocks, hate rain. Monsters burn in sun, slime school bus. | Generic prop chores + text signs (*EXPECTED*, notes sliding through slots) where the video feels like decoration behind an audiobook. |
| **3. Every beat has a visible physical joke/cause:** 3 fast physical tries (costume, walk backwards, sit still → purr; puddle, fingers, behind, drawing). | Repeating static talk shots while the narrator *explains* what supposedly happened. |
| **4. Earned turn with a reframed earlier image:** Bar across the door faces *outward* (they were guarding him!). Table shrinks 9→6 blocks. New photo shows him finally looking up! | Generic "we sorted it out YAY" happy endings, OR missing/unreadable rescue beats behind a wall. |
| **5. Standalone hook + vertical scale contrast:** Small child next to towering Enderman, bright red cat against green Creeper street, human boy framed in monster crowd — readable **on mute at frame 0**. | Tightly cropped faces, signs cut off (`CTED`/`TED`), dark storm openers, or missing props/mobs. |

## 3. Two Non-Negotiable Idea Tests (Run BEFORE Writing Beats!)

1. **The Mute Frame-0 Drawing Test:** Cover all text and mute audio. Can a 9-year-old draw Frame 0 and immediately tell *what is weird about this town*?
   - PASS: *Cat kid waving while 10 creepers bolt away.* / *Kid holding an enderman's hand staring straight at the floor.* / *Snow golem shivering in a desert town full of blazes.*
   - FAIL: *A wooden gate with a chalk board that says EXPECTED.*
2. **The No-Cloning Rule:** Borrow the *machinery* (concrete mob rule → 3 physical tries → costly causal act → witnessed proof → reframed callback), **never** copy the plot of *Creeper Parents*, *Enderman Parents*, *Monster Village*, or *Everyone Gets a Flower* (mud + rain + zombie kid).

## 4. Vanilla Minecraft Mechanics Minefield (Infinite Original Premises)

Pick a **different** mob/mechanic every film so visuals write themselves on mute:
- **Enderman:** eye contact scream, pumpkin shield, teleport, steals blocks, hates rain/water
- **Creeper:** fears cats, hisses before exploding, no arms, gunpowder
- **Skeleton / Zombie / Drowned:** burns in sunlight, drops bones/flesh, transforms underwater
- **Snow Golem:** melts in desert/nether, leaves snow trail, throws snowballs (0 damage), pumpkin head
- **Iron Golem:** defends villagers, gives poppies, sinks in water, cracks visibly when hurt
- **Piglin / Ghast / Blaze:** barters gold, fears soul fire, zombifies in overworld, hates snowballs
- **Slime / Magma Cube:** splits when hit, bouncy body, dissolves/freezes
- **Axolotl / Wolf / Cat / Bee / Fox / Frog:** plays dead, hunts skeletons, sits on chests, loses stinger, steals held items, eats magma cubes
- **Redstone / Game Rules:** bed explodes in Nether, sand/gravel falls, anvil crush, compass spins in Nether, totem saves once, chorus fruit teleports

## 5. Earned-Ending Check (Still Mandatory!)

Combine the hit-paradox hook above with the causal backbone from *Everyone Gets a Flower Except Me*:
- **Costly visible act** causes the ending (waiting/being nice is NOT an act).
- **Witness on screen** sees the act before changing their mind.
- **Planted detail** pays off visibly (table length, photo pose, door bar direction, flower, pumpkin).
- **Silence before the reveal** (`pause=0.3–0.7, silence=True`) — never slap `"Like and subscribe!"` over an emotional payoff!
