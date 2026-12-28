# Episode Plan — In This Town, Rain Only Falls on People Carrying Secrets

## 1. Story Snapshot (fill BEFORE coding!)
- **Title/rule:** In this town, rain only falls on people carrying secrets. (10 words)
- **Frame-0 hook (mute test):** Sunny market, everyone dry — Ivo dripping wet, holding one sealed letter.
- **Flaw:** Ivo never asks and never tells; he carries other people's secrets silently to stay useful.
- **Tries (in order):** carry Sana's letter → hide it in a chest (chest drips) → bury under porch (sun on him, rain on letter) → hand to Baker (Baker soaked in 10s, hands it back).
- **Costly act (~75%):** At the mill gate he keeps all eleven letters in his own arms, steps back from Sana's reaching hands, and says his own secret out loud: "I broke your wheel in spring."
- **Twist/wording gap:** Rain follows whoever *carries* a secret — hiding it or handing it off still counts as carrying.
- **Payoff:** Rain stops mid-drip the moment he speaks. He returns every letter by name; Sana's stays sealed and dry. New normal: nobody hands Ivo secrets — they say them or carry them themselves.
- **Final line (echo + one change):** "In this town, only unsaid secrets make rain." Loops to Shot 01.

## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
- `references/InThisTown/` STORY_BEATS_AND_TWISTS + WRITING_STYLE: rule-first hook, trouble ~35%, idea ~64%, "Now" ≥80%, ≤12-word echo ending — applied and verified by `npm run check:itt` (all PASS).
- `projects/in-this-town-the-bell-only-rings-for-someone-coming-home/` (complete on disk): output shape mirrored (story.py → sets/narration/sound/anim).
- Short #1 on this branch (`in-this-town-every-potion-heals-the-hand-that-pours-it`): BeatKit graybox lessons (no zero-length walks, no talk spam, scene-change every ≤4 beats) applied from the start.
- `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/source/narration.md` — 36 cues, 495 words (digest-verified vs `reference_gate.py --digest`): borrowed earned-ending discipline — costly act in final third, witness on screen, payoff caused not gifted.
- `topics/in-this-town/reference/monster-village-part-1/source/narration.md` — 74 cues, 713 words (digest-verified): borrowed escalation density (2.0–2.55s median shots) for the letter-pile sequence; median sentence ≤9 words kept throughout.
- `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md` Part 2.5 (Earned-Ending Standard): flaw → tries → costly act → witness → proportionate payoff, mapped in §1.

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
1. Concrete rule + name in Shot 01: YES — rain/secrets rule, Ivo named in premise.
2. Costly visible act in final third, witnessed: YES — step-back + spoken secret at mill gate, Bram + Sana watch.
3. ≥4 setup→payoff plants: YES — sealed letter, chest/porch hiding, Baker handoff, unspoken mill-wheel secret.
4. Numbers/clock pressure: YES — one letter → eleven letters; "ten seconds" Baker soak.
5. Light/weather shift at payoff: YES — rain stops, sun returns (sunset-day graybox; rain column is the autokey patch).
6. Loop to Frame 0: YES — final line echoes rule with one change ("unsaid").
Self-score: 6/6 on script checks; visual strict gates pending autokey patch (see §9).

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
- handed-back (18-20): letter in hero hands -> baker holds it out -> rain soaks baker -> thrust-back motion -> hands contact -> baker soaked in 10 seconds -> hero carries it again
- hid-in-chest (24): letter held close -> chest lid ahead -> anticipation pause -> lid opens -> letter placed inside -> lid closes -> rain drips on chest all night
- stepped-back (43): Sana reaches for letter -> hero steps away center -> bundle held tight -> letters stay in hero arms -> refusal witnessed by market -> hero keeps carrying
- held-high (47): bundle low and dripping -> mill yard crowd gathers -> arms lift anticipation -> eleven letters raised high -> Bram looks up -> confession lands next beat
- returned-by-name (54-55): bundle held high -> each owner steps in -> hand-to-hand anticipation -> handoff contact -> letter changes hands dry -> crowd carries own secrets home

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
- Allowlist: `none` in BeatKit graybox spine (verified in generated autokey.json at build time).
- Planned patch bursts (consequence only): rain-stop sparkle at confession beat; letter handoff glints. No decorative bursts.

## 6. Worker Queue (Use When Available — Never Stall!)
- Worker status at authoring: OFFLINE (keys_configured=0) — all checks run locally; no stalls, no RPM burned.

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [x] `beatkit.py check` → 0 FAIL / 0 WARN (61 beats)
- [x] `npm run check:itt` → all PASS (trouble 32%, idea 61%, Now 95%, 4 quoted)
- [x] `beatkit.py build` → OK (61 beats)
- [ ] `preflight.py --strict` → expected graybox FAILs (rain FX, set dressing) — patch autokey before tester export
- [ ] `test_direction.py` + `npm run typecheck` → run with patch pass

## 8. Critique Plan (Protect Worker RPM!)
- Self-audit only while worker offline. One batched critique pass after autokey patch; never dispatch per-shot.

## 9. Resume State (Update After Every Step!)
- Latest status (2026-12-28): story.py (61 beats, 436w ≈99s) + generated sets/narration/sound/anim saved on branch; beatkit check/build clean; storyboard preview.html generated. Strict preflight pending: rain-column FX, letter held-prop continuity, set size/reuse dressing in generated autokey/sets. preview.html is a review graybox, not the final render. Next: patch generated autokey, preflight --strict, tester HTML, CI audit sheets, review.md ledger, then render.
