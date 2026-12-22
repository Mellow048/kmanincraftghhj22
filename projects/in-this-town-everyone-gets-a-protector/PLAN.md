# Episode Plan — In This Town, Everyone Gets A Protector

> Keep this file open & updated. It stops 200k-context amnesia, lets workers run in 1 call without re-explaining everything, and keeps fast models honest.

## 1. Story Snapshot
- **Slug / Topic:** `in-this-town-everyone-gets-a-protector` / `in-this-town`
- **One-line premise:** A 9-year-old turning ten expects a mighty protector named Titan, but the Protector Stone gives him Hiss — a small jumpy creeper who hisses at cats, chickens and thunder — until the night Hiss's fear-fuse explodes to save the village from a pillager raid with two ravagers.
- **Frame-0 hook (0-3s):** Bright town square: every kid stands beside a huge protector (an iron golem, a towering Warden) while the hero proudly holds up a name tag reading TITAN — then his own "protector" turns out to hiss.
- **Costly causal act:** Hiss, scared of everything, runs TOWARD a ravager in the raid, swells, flashes white and explodes, blasting both ravagers and every pillager and leaving a crater in the square.
- **Witness:** The whole village (parents, neighbors, the Warden girl, the friend with the golem, the big kids) watches from the square, then their laughter stops; the next morning kids ask about the name tag hung on the Protector Stone.
- **Setup -> Payoff:**
  1. Name tag: hero writes "Hiss" on a blank name tag at the birthday (floating `tag` text + held `name_tag` item) -> the surviving name tag lies in the ash of the crater, hero picks it up and hangs it on the Protector Stone as a memorial.
  2. Fear-fuse: Hiss's hiss/jump/puff-glow at the cat, chicken, golem stomp and thunder are played for laughs/scares -> "Every scare charged him up. His fear was his fuse." The same puff/glow becomes the explosion that ends the raid.
  3. Creeper's cat terror: cat walks past -> Hiss hisses, jumps, hides behind hero -> establishes the jumpy fear mechanic the whole town mocks, and later the fuse idea.
  4. "Nice protector. What a walking bomb!" mockery from the big kids -> literally true: he was a walking bomb who saved everyone.
- **Cast & scenes:** hero (itt_kid), mom (itt_mom), dad (itt_dad), hiss (creeper_kid), friend (kid_blue, owns the big golem), warden-girl (itt_girl, owns the Warden), big-kid-a/b (kid_bully / kid_stranger), baker + villagers (villager_butcher/farmer/librarian/cleric), town-kid (villager_kid), golem (iron_golem), cat (cat_tabby), chicken (chicken), Warden (BlockProp giant), ravager x2, pillager x3. Six sets sharing one town: `square-day` (01-11), `porch-day` (12-17), `porch-night` (18-22), `square-raid` (23-32), `square-blast` (33-38), `square-memorial` (39-42).

## 2. Beat / Shot Map (42 cues, 451 words, 7 clip groups)
- **01-11 square-day (hook/birthday):** 01 rule + golem/Warden contrast; 02 "But mine hissed."; 03-04 hero + TITAN name tag + friends; 05 friend's massive golem; 06 Warden girl + nobody breathes; 07 Protector Stone birthday with whole village + parents; 08 small shaky creeper steps out of light; 09 baker's cat -> hiss/jump/duck behind hero; 10 crowd laughs, "hissing weed"; 11 hero writes one word on name tag -> Hiss (`tag` act, held name_tag).
- **12-18 porch-day/porch-night (tries):** 12 porch guard; 13 chicken clucks -> Hiss jumps a foot; 14 Mom + neighbors laugh; 15 big kids + golem stomp; 16 Hiss puffs/glows -> big kids run then laugh from fence; 17 "Nice protector... walking bomb!"; 18 calm night on porch with Hiss.
- **19-22 porch-night storm (heart):** 19 thunder shakes roof; 20 roof tile crashes, Hiss leaps into hero's arms; 21 "shook at thunder, cats, falling leaves"; 22 hero holds Hiss close, "It's okay... He was my protector. I was his too."
- **23-32 square-raid (raid/climax):** 23 horn + pillagers + 2 ravagers through gate; 24 arrows drive village inside, golem charges, ravager knocks it flat; 25 Warden sonic blast flips one ravager, other keeps coming; 26 second ravager corners hero, jaws open, hero frozen; 27 "Hiss! Run!"; 28 realization; 29 every scare charged him, his fear was his fuse; 30 runs toward danger; 31 runs at ravager hissing, ravager swings; 32 swells/flashes/explodes + blast swallows both ravagers and every pillager (`boom`, raiders `poof`); 33 smoke clears, raid over.
- **33-38 square-blast (aftermath):** 33 opens in clearing smoke over crater; 34 village stares at crater; 35 parents run over, golem pushes up; 36 Warden girl beside us, "Nobody laughed at Hiss"; 37 walks to crater, small name tag in ash; 38 picks it up, closes fist.
- **39-42 square-memorial (ending):** 39 next morning hangs tag on Protector Stone; 40 kids ask about tag, tells about creeper scared of everything; 41 tells how he ran toward the monster anyway; 42 "every kid gets a protector. Mine was Hiss."

## 3. Worker Queue
- Status at build start: `nim_worker.py --status` READY (slot 1).
- [x] Plan/script review — see `## Worker Review Notes` below (applied or reasoned).
- [ ] Batch diff / gate triage after local preflight (skip if worker unavailable).

## 4. Critique Plan
- [ ] Draft CI smoke (`audit_only=true`, `engine=edge`, 0 NIM RPM), download `audit-InThisTownEveryoneGetsAProtector`, inspect EVERY `sheet*.png` tile.
- [ ] Fill `review.md` from real pixels (Earned Ending Ledger, per-shot lines, fixes, kept WARNs, 4 self-review answers, 6-point scorecard, Offline Critic Self-Audit).
- [ ] Final render (`audit_only=false`, `skip_qwen=true` if self-audit / critic offline) and verify Release MP4.
- [ ] Build standalone tester `tools/tester/tester-in-this-town-everyone-gets-a-protector.html` and verify embedded payload + frame expressions.

## 5. Technical Notes
- `scripts/mc_fx_textures.py` KEYS extended with `item/name_tag` + Warden/deepslate/sculk/cyan/soul-lantern/deepslate/etc. keys; rerun `python3 scripts/mc_fx_textures.py`.
- Crater cells (square-raid boom `cells` + carved in square-blast/square-memorial): 13 cells at y=-1 around center (2.5, 4.5): (2,4),(1,4),(3,4),(2,3),(2,5),(1,3),(3,3),(1,5),(3,5),(0,4),(4,4),(2,2),(2,6); black_concrete floor at y=-2 under them in blasted variants.
- Warden blockProp giant at x/z anchor, cyan shocks + fixed cyan rim light.
- Choreography: `anim/build_autokey.py` one cue = one shot; explicit figs, cut=True/scene=True to avoid stale cast; 2 sub-shots on cues > ~3.0s.

## 6. Resume State
- **Last completed:** narration finalized (42 cues, 451 words, 0 FAIL/0 WARN), fx textures staged, sets + choreography in progress.
- **Next exact command:** `python3 projects/in-this-town-everyone-gets-a-protector/sets/build_sets.py && python3 projects/in-this-town-everyone-gets-a-protector/anim/build_autokey.py && python3 scripts/preflight.py in-this-town-everyone-gets-a-protector --strict --pre-stage`
- **Open fixes / blockers:** none yet.
