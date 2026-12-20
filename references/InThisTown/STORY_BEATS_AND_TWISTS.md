# InThisTown — Rule Test, 11 Beats, 7 Twists & 6 Music Cues

> **Attribution:** Adapted from [`viewgum/in-this-town-story-skill`](https://github.com/viewgum/in-this-town-story-skill) (licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Modified for `kmanincraftghhj22`: paired with our Minecraft Frame-0 readability rules, `narration.md` checker (`scripts/check_itt_script.mjs`), and local music assets (`InThisTownMusic.aac` / `in_this_town_sad.m4a`).
>
> **Use alongside:** [STORY_AND_SCRIPT_WRITING.md](../../standards/STORY_AND_SCRIPT_WRITING.md) and [WRITING_STYLE.md](WRITING_STYLE.md). Originality check: always verify `memory/USED_PREMISES.md` and `memory/USED_ENDINGS.md` first — never copy a plot from a reference or another short.

---

## 1. Five-Question Rule Test (Run Before Scripting)

A premise is ready only when **all five** are **YES**. If any is **NO**, tighten the rule before writing `narration.md`:

1. **Child-clear in one line:** Can it be stated in one sentence starting `"In this town,"` (8–12 words) that a 9–10-year-old immediately grasps?
2. **Visible with zero text:** Can the rule be *seen* on a character, mob, or street on Frame 0 with zero signs, captions, or lore lecture? *(Kmanincraft rule: prefer real vanilla Minecraft mob/physics mechanics over abstract nouns like "expected" or "truth".)*
3. **Real cost with a number or clock:** Does breaking or obeying the rule cost something concrete with a count, timer, or visible limit?
4. **Honest wording gap:** Does the rule's exact wording leave one fair loophole or double meaning that the hero can earn at the end?
5. **Immediate question:** Does the first picture of life under the rule instantly make the viewer ask, *"Wait — what happens when that goes wrong?"*

---

## 2. The Eleven Measured Beats

Measured in `viewgum/in-this-town-story-skill` across 30 transcripts and 15 full video reads (median read **264 WPM / 4.4 words per second**; ~280 words for 60 s, ~530 words for 120 s, ~610 words for a 142 s full short).

| Beat | % of Runtime | 60 s Short | 120 s Short | What the Lines Do |
|---|---|---|---|---|
| **1. The rule** | 0–3% | 0–3 s | 0–3.5 s | One sentence (8–12 words): `"In this town,"` + the impossible rule. Shown live on Frame 0. |
| **2. How it works** | 3–8% | 3–6 s | 3.5–10 s | The mechanism and its cost, plainly, in 1–2 sentences. |
| **3. Life under the rule** | 8–16% | 6–11 s | 10–19 s | 3–5 one-picture sentences about townspeople by role (the baker, the guards). Physical jokes live here. |
| **4. Me** | 9–20% | 9–14 s | 17–28 s | `"I"` enters: why I am the odd one out under the rule, and who I care about. |
| **5. The plants** | 15–33% | 11–17 s | 24–40 s | Plant 2–6 small details (a habit, saying, prop, location, or exact word of the rule). Say each once, clearly. |
| **6. The trouble** | ~35% | 16–20 s | 40–46 s | A turn line (*"Until one afternoon..."*) aimed at the person/mob I care about, starting a clock. |
| **7. It gets worse** | 35–62% | 20–36 s | 46–75 s | Each try fails *for a reason the rule itself gives*. Escalate visually and count out loud if there's a limit/timer. |
| **8. The idea** | ~64% | 36–40 s | 75–80 s | One plain realization line (*"That's when I realized..."*): one planted detail seen a new way. |
| **9. The turn** | 64–80% | 40–50 s | 80–98 s | The hero acts on camera and uses the rule against itself. **Twist lands near 74%.** |
| **10. The payoff** | 80–93% | 50–56 s | 98–112 s | The save/costly consequence, then one small human moment (look, nod, shared prop, quiet line). |
| **11. The new normal** | 93–100% | 56–60 s | 112–120 s | Starts with `"Now"`: 1–3 short sentences, ending on ~8 words echoing the rule with one thing changed. |

---

## 3. Seven Twist Kinds (Pick One Before Planting)

A twist only feels earned when it reuses something planted in beats 1–5 and invents nothing new at the end:

| Twist Kind | How It Works |
|---|---|
| **The wording gap** | The rule counts one thing; the hero honestly does the other thing. |
| **Backwards on purpose** | The hero does the feared or forbidden act because *this once* it saves the day. |
| **The weakness is the tool** | The trait that made the hero an outsider is the only thing that works. |
| **The keeper is a victim** | Whoever enforces the rule is trapped by it too. |
| **The hidden kindness** | Someone quietly bore the rule's cost for the hero all along. |
| **The cheat shown up** | The person winning was bending the rule; the hero's honest act beats them. |
| **The hand-over** | The hero ends up holding the power/object that ran the town — and runs it kindly. |

**Never solve a story with:** a dream, a stranger who magically has the answer, an unmentioned superpower, a spoken moral (*"and that's when I learned..."*), a mid-story `"follow/subscribe"`, or a cliffhanger `"part two"`.

---

## 4. Six Music Cues (Mapped to `kmanincraftghhj22` Audio)

Instrumental score that moves with the story (never interrupt a touching turn):

| Cue | Story Beats | Starts | Feeling / Level | Local Asset Mapping |
|---|---|---|---|---|
| **1. Open** | Rule → plants | 0.0 s | Light, curious, low bass · Quiet | `assets/music/InThisTownMusic.aac` (base bed) |
| **2. Trouble** | The trouble | ~35% | Shift weight, pulse drops · Quiet→Clear | Crossfade/duck or swap to `in_this_town_sad.m4a` if emotionally heavy |
| **3. Drive** | It gets worse | 40–52% | Rising tension, ticking/footsteps · Clear | `InThisTownMusic.aac` + rhythmic SFX (ticks, footsteps, alarms) |
| **4. Hold** | The idea | ~64% | Strip back nearly bare · Quiet, not dead | `# clip XX-silence wait 1.3` (brief breath before reveal) |
| **5. Lift** | Turn & payoff | 72–87% | Fullest emotional moment · Loudest | Peak music swell + impact/door/reveal SFX |
| **6. Home** | New normal | Last 5–15% | Warm, simple return · Quiet→Clear, clean cut | `assets/music/in_this_town_sad.m4a` (`"loop": false`) for tender close, fading cleanly |

---

## 5. Run the Pace & Structure Checker

Zero-dependency checker adapted from `viewgum`'s `check.mjs` that parses **both** plain `.txt` and `projects/<slug>/narration.md`:

```bash
npm run check:itt -- projects/<slug>/narration.md
# or with target length in seconds (and optional final story-locked CTA allowed):
node scripts/check_itt_script.mjs --seconds 90 --allow-final-cta projects/<slug>/narration.md
```

Fix every `FAIL`, and review every `WARN` intentionally before running TTS or building sets.
