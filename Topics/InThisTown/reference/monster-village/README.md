# Reference: "In This Town, I Live in a Monster Village" (part one)

**Making a new Short? Start with [the Part 1 director’s readme](NEW-SHORT.md).** It pairs [frames from the delivered cut](reading-frames.jpg) with the words, the choices they set up, and a transfer card for your own film. For the three 20k-hit videos, use the canonical route in [`AGENTS.md`](../../../../AGENTS.md#evidence-based-route-for-the-three-20k-hit-references) and [`20k-hits/README.md`](../../../../20k-hits/README.md). The dated studies below are historical observations and hypotheses—not causal explanations, required timing, or a recipe to repeat.

**Approved by the owner** ("i liked the superhero and this one"), and kept here at his request with its source, so
the next agent can build like it. A boy is the only human in a village of monsters who are his family; the one
player who watches him, Mo, turns out to have been guarding them all along.

| File | What it is |
|---|---|
| [in-this-town-monster-village.mp4](in-this-town-monster-village.mp4) | **The film as delivered**: 1080×1920, 2:55, 74 shots, full sound. A copy of `renders/in-this-town-monster-village.mp4` |
| [contact-sheet-every-5-seconds.jpg](contact-sheet-every-5-seconds.jpg) | One frame every five seconds for a broad survey; the [reading frames](reading-frames.jpg) show changes this sampling misses |
| [shot-log.md](shot-log.md) | Every shot on one page: start, length, words, place, camera, and why this picture |
| `source/` | A **snapshot** of the source: `narration.md`, `timing.json`, `kit.tsx`, `world.tsx`, `scene1.tsx` … `scene10.tsx`, `film.tsx`, `sound.json` |

The film that renders lives in `src/videos/in-this-town-monster-village/`. `source/` is a copy to read; it is not
compiled and nothing imports it.

## Cut down to a Short on 2026-11-13

It was delivered at 3:41 as an "extended cut" the topic used to allow. **A vertical video over 3:00 is not a
YouTube Short**: YouTube filed it as a long video, and the owner asked for it to be trimmed. 21 lines came out
(the postman, the school, the stew, walking into doors, fishing and laughing, Dad's arm, the bus in the fight and in
the ambush, and a few single lines), with no new recording: `scripts/trim-narration.py` cuts lines out of the
recorded clips. It is now 2:55, 74 shots, 713 words. The extended cut no longer exists in `topic.json`.
The 3:41 version is in git history (`renders/in-this-town-monster-village.mp4` before this date).

## First retrospective: a single-film comparison (2026-11-15)

The owner, 2026-11-15: "that video got me like.. 5k views on shorts … i have no idea what i did there, and i have no
idea why people loved it and youtube kept pushing it, so i need you to study that short and make a similar one". His
other films sat at about 1.3k.

**What this is and is not.** It is a historical comparison of one film's script, shots and opening frames with a small set of earlier films. The scene-level observations below can be checked in the source; interpretations about viewer response remain hypotheses. The films and reported counts were not a matched analytics experiment, so the differences do not identify causes of the view gap.

**Pacing is one measured comparison, not an explanation.** The first fifteen seconds hold 7 shots and 69 words; the contemporaneous topic examples ranged from 6 to 10 shots and 59 to 83 words. That overlap means this small comparison does not isolate pacing or establish that the opening's content caused the outcome.

| # | Observable in this delivered film | Observed in the earlier comparison films (not matched controls) |
|---|---|---|
| 1 | **Frame one pairs familiar Minecraft mobs with an unusual relationship**: a boy waves and a zombie, a skeleton, a creeper and an enderman pop up behind him, friendly, in daylight. The contrast is visible in the export | The comparison films open on a kid and a town/rule premise. This is a descriptive frame difference; no matched swipe data establishes which opening worked better |
| 2 | **Line one is about "I"**: "I was the only one who was not a monster." The teller is the odd one, and he is alone | Line one is about the town's rule ("everyone got a superpower"); the teller arrives later |
| 3 | **A family in five seconds**: "My mum was a zombie. My dad was a skeleton. And I was a boy they found in a basket." Three shots of about a second each. Somebody to care about, and a question (whose basket?) | The first lines are three "nobody knew"s: questions about a place |
| 4 | **Two jokes in the first thirteen seconds**, each a famous mob with one habit: the creeper who wants a hug, the slime that is the school bus | The first joke comes later, or is about the rule |
| 5 | **The game turned inside out**: the monsters are home and the *players* are the raid ("Players. With swords."). The viewer is a player | The danger is something made up for the film |
| 6 | **Twice the teller thinks the worst and the truth is love**: Mo stares ("I thought he did not like humans"); the door is locked from outside ("because I was the weak one"). Then the ring, facing out, "since the basket" | One mystery, answered once, near the end |
| 7 | **From 0:57 on, something is answered or goes wrong about every ten seconds**: the ring (1:01), the torches (1:07), players (1:10), mum knocked down (1:20), he runs in (1:25), the sword caught (1:40), red blood (1:45), "I am human too" (1:53), the basket (2:01), they came for him (2:09), "Hug" (2:15), "We always knew" (2:28), the army (2:33), Mo alone (2:45) | Longer stretches of doing between the turns |
| 8 | **Four clues, said back as a list** ("The bread. The lantern. The sneeze. The sun."): the film names details previously seen, giving the viewer a chance to connect them | The comparison films use fewer or less-explicit callbacks. Any effect on inference, replays, or retention is unknown |
| 9 | **Named people who come back** (Hiss, Mo, dad's arm), so a part two has something to be about | |

### Craft observations to test—not a reusable recipe

These are details of one film, not required timestamps or a proven sequence for the next one. Useful questions for a new pitch might be:

1. Can the opening picture and first line make the premise legible without a long explanation?
2. Does a recognizable Minecraft behavior create a visual action, joke, or obstacle that matters to this story?
3. Is there a relationship, clue, mistaken belief, or choice that gives the teller a personal reason to continue?
4. Can the viewer see evidence before the narrator explains it, if the story benefits from that kind of mystery?
5. Does the climax change the situation through a visible action rather than a summary?
6. Does the ending pay off the opening, or does this story need a different kind of button?
7. How will the next pitch change its teller, place, objective, obstacle, player role, climax, and tone—not merely its mob?

None of these prompts is mandatory for every genre or evidence that a feature caused views. Use the [Part 1 transfer card](NEW-SHORT.md) to test one useful craft move in a different story. A comparable retention graph or upload-age-matched analytics would be needed to evaluate a performance hypothesis.

## Studied again, 2026-11-16: 82% stayed to watch

The owner, 2026-11-16: "it got a whopping insane 82% stayed to watch percentage, study it please, the script, the
hook, the sfx, the idea. everything", and "dont just copy and paste it, study it, learn it, apply it". This is an
owner-reported analytics value. “Stayed to watch” describes viewers who stayed rather than swiped; by itself it does
not identify which frame or second affected that choice, measure completion, or explain later distribution. The
reported view counts and snapshots were not matched by upload age or traffic source. The cut-level details below can
be checked against the source; any connection to performance remains a hypothesis.

### The hook, frame by frame

- **The opening composition changes within one shot.** In `1.town`, the boy hops in at 0.05 s, a monster appears
  behind him at 0.25, 0.5, 0.75 and 1.0 s, then six more arrive every 0.15 s. Many look into the lens, each with a
  `pop`. The Creeper and Enderman films open on more-complete compositions that then hold. These are observable
  editing choices; the archive does not show how either pattern affected swipes.
- **The teller is in the middle, looking at us, and what is odd is all around him.** One glance reads it.
- **Four shots in 6.8 s, the three after the first about a second each**: mum, dad, the basket. Each is one short
  sentence and one new face.
- **The fourth line leaves a thing unexplained** ("a boy they found in a basket"). It is answered at 2:01.
- **Daylight.** The first night shot is at 0:50.

### The script

| | Monster Village 1 | The creeper film | The enderman film |
|---|---|---|---|
| Tense | **past** ("I was the only one") | present | present |
| Lines somebody else says | **16** | 0 | 0 |
| "I thought …" (he is wrong, out loud) | **3** | 0 | 0 |
| A second person with a secret | **Mo, from 0:20** | none | none |
| Clues the viewer can catch first | **4, said back as a list** | none | none |
| What the teller tries at the crisis | **fails** ("It is a trick") | works | works |
| Reveals | **5, each bigger** (the ring, Mo is human, the basket, they came for him, "we always knew") | 1 | 1 |
| Ends | **bigger danger, one left behind, part two** | closed | closed |
| Voice | x1.33, 245 words a minute | x1.45, 241 | x1.47, 236 |

- **Some clues can be inferred before the teller explains them.** “He did not burn. ‘It is the hat,’ he said.”
  “No zombie eats bread. I did not ask.” This is one possible middle-story device; whether it helped retention is
  unknown. The later Creeper and Enderman films use less of this specific clue-and-misbelief pattern.
- **Three times he says what he thinks, and he is wrong** (Mo does not like humans; the door is locked because he is
  weak; they came for the village). Each time the truth is kinder or bigger.
- **A truth lands as a picture, then one short sentence**: "And they were facing out." "Red."
- **Every neighbour has one habit, and the habit comes back as plot.** Hiss wants a hug at 0:07; "Hug" wins the
  fight at 2:15.
- **Half the sentences are five words or fewer.**

### The sound

- **Many pop-ins, waves, landings and steps have a sound on their word**: 254 effects, 40 kinds, `pop` the most
  used (21). That is 87 a minute, fewer than the later films (103 to 128); these counts do not establish an ideal
  effect rate or explain the view outcomes.
- **The music changes mood 23 times in 175 s**, about every 7.6 s, each change on a turn of the story. The later
  films change 14 to 16 times in 100 s, which is about the same rate.
- **One silence**: "It went quiet" has no music at all.
- The level and the mix are the same as every film since.

### The idea

The game the viewer plays, turned inside out, with a family in it: the monsters are home and the players are the
raid. And a plain kid, so the viewer has somebody to be.

### Transfer craft without repeating the outline

**Possible craft moves to study:** an opening image that develops in-frame; a specific teller; a clue the viewer can infer; a mistaken belief tested by visible evidence; a failed choice before another character acts; a callback that changes meaning; and an ending that resolves one question while opening another. These are options from this film, not a mandatory engine or demonstrated causes of its view count.

**Do not copy its outline:** a child in a monster family, a basket origin, players with swords at night, a disguised friend, or “we always knew.” The owner warned against retelling this sequence with a different mob. Change the story's narrator, setting, objective, obstacle, player role, climax, and emotional register.

## What it is good for

- **Monsters as people.** Every monster comes from the pack (`Topics/InThisTown/monsters.tsx`) and is given a name
  and one habit in `source/kit.tsx`: `Mum` (zombie, pink bow), `Dad` (skeleton whose arm comes off), `Hiss` (the
  creeper who wants a hug), `Postman` (enderman), `Bus` (a slime the children ride). `Folk` and `Crowd` fill a
  street with the rest.
- **A film that fills the long cut.** 2:55, just under the three minutes a Short may run. It was first made longer
  than that; see the next section.
- **Night.** Every face at night has a `Fill` light on the camera's side; speech bubbles at night take `dark`.
  Light iron blows out at night: use `#a9b3c0`.
- **A plant that pays off twice.** Mo's bread ("Zombies do not eat bread") and dad's loose arm both come back in
  the ending, and again in part two.

## What was hard

- Version one ended too soon. Version two added the ambush, the army from the forest and Mo staying behind
  (`source/scene9.tsx`, `source/scene10.tsx`).
- The well and its posts near x ≈ −5 block cameras that look along the street; keep the yaw 30° off the street.
- The market hall's posts and roof block cameras under it.
- Subtitles lagged where the aligner did not know a word; `SAY` in `scripts/narration.py` gives it the sounds.
