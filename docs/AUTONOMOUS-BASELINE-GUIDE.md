# Autonomous Baseline & No-Babysitting Guide (`docs/AUTONOMOUS-BASELINE-GUIDE.md`)

> **READ WITH [AGENTS.md](../AGENTS.md), [REFERENCE_BASELINE_CARD.md](REFERENCE_BASELINE_CARD.md), & [VIRAL_STORY_PLAYBOOK.md](VIRAL_STORY_PLAYBOOK.md).** This is the single operating manual for making videos **at or above the 6-reference baseline** *autonomously* — without asking the user *"is this good?"*, without ignoring `topics/in-this-town/reference/` or `nim_worker.py`, and without stalling forever when Qwen is offline.

---

## 1. The 6-Reference Baseline (Minimum Floor — Never Go Below!)

| Reference (`topics/in-this-town/reference/...`) | Owner-Reported Result | What You Must Match (Source Archived Locally!) |
|---|---|---|
| **[Monster Village P1](../topics/in-this-town/reference/monster-village-part-1/source/)** | **20k–24k views** | Human kid among friendly hostile mobs in daylight; new situation every ~8s; clues planted naturally (sun, bread, lantern, sneeze, outward door bar); reframe changes meaning of an earlier image. |
| **[Creeper Parents](../topics/in-this-town/reference/creeper-parents/source/)** | **20k–24k views** | Iconic mob gag in Frame 0 (`HELLO!` -> creepers flee cat); 3 funny physical tries; **vanilla traits drive jokes + climax** (fear of cats, hiss, **no arms**); shrinking table callback (9 -> 6 blocks). |
| **[Enderman Parents](../topics/in-this-town/reference/enderman-parents/source/)** | **20k–24k views** | Vertical scale contrast + single burning question (*never seen mum's face*); physical rules = obstacles (eye contact, pumpkins, rain, carrying blocks); silent reveal beat (`wait 0.7s`). |
| **[Everyone Gets a Flower Except Me](../topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/source/)** | **71% stayed to watch / 2.5k views** | Earned causal arc: specific outsider -> tries -> costly visible rescue -> witness -> mask-off vulnerability -> freely given mercy -> public payoff. |
| **[Gary overslept](../topics/in-this-town/reference/gary-overslept/ANALYSIS.md)** | **1.1M views** (text study) | `1.80s` median shot, bright Frame 0 (`145.4` luma), `-14 LUFS`, 8 interlocking setup→payoff callbacks, bespoke props, emotional question reversal. |
| **[The Player Who Sold Everything For A Zombie](../topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md)** | **Film #4 + Mandatory Handbook** | **7-step verb decomposition, Level 3–4 acting, phone test, upright tinted hero props, 5-beat handoffs, burst allowlist, 21 production failure logs** (`source/` included!). |

> **Why we use ALL 6 as the baseline (not just Flower):** *Flower* earned **71% stayed to watch** with tight visual-to-word honesty and an earned arc, yet only reached **2.5k views** (owner-reported). The 3 hits reached **20k–24k**, *Gary overslept* hit **1.1M**, and *Film #4* ships the exact engineering handbook (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`). **Never copy any film's plot** — borrow their *craft* and clear **both** bars: **Flower's retention/earned arc** + **the hits' visual Minecraft-mechanic hook + Film #4's Level 3–4 staging**. Enforced mechanically by `scripts/reference_gate.py`.

---

## 2. How to Make a Above-Baseline Hook, Story & Ending (Zero User Check-Ins)

Run this **6-point Go/No-Go Scorecard** yourself BEFORE writing `narration.md` or compiling `story.py`. Score `0` or `1` each; **below 5/6 = rewrite the idea yourself immediately (do NOT ask the user "is this good?")**:

1. **Concrete Frame-0 Paradox (0/1):** Can a 9-year-old draw Frame 0 muted with zero text? (PASS: cat waving while creepers bolt / snow golem melting beside blazes. FAIL: gate with a chalk board reading `EXPECTED`.)
2. **Vanilla Minecraft Mechanic = Joke + Climax (0/1):** Does the plot turn on real Minecraft physics/AI (eye contact, pumpkins, sun burn, fleeing cats, bed-in-Nether, water, slime bounce, iron golem crack) — NOT an abstract noun (`truth`, `expected`, `apology`, `promise`)?
3. **3 Physical Escalating Tries (0/1):** Do the hero's attempts fail *visually* with comedy or tension (costume, walk backwards, puddle, fingers) instead of talking-head narration?
4. **Bright, Crisp Opening + 2.0–2.6s Beat Pace (0/1):** Frame 0 bright/legible (target hit range luma `100–150`, wide/two-shot/three_quarter, zoom `<=1.40x`, `fov>=36°`); lines 4–12 words each; zero documentary openers (`"Today we"`, `"In this video"`).
5. **Costly Causal Act + Witness on Screen (0/1):** Hero risks something real on screen; a witness visibly *sees* it; no off-screen change of heart, no *"YAY we sorted it out"* ending.
6. **Reframed Callback + Silent Reveal (0/1):** An early visual detail returns with a new meaning (door bar faces *outward*, table shrinks 9→6, new photo shows him looking up), with a brief silence (`pause=0.3–0.7, silence=True`) before the emotional turn and zero mid-story `"subscribe!"`.

*When you score 6/6, **keep going automatically** — never pause to ask the owner "good enough?" or "should I continue?".*

---

## 3. Autonomous Loop — Never Wait on Humans (or Dead Critics)

### A. Never Ask Routine Permission
Fix your own defects! Only stop and ask the owner for:
- missing/broken secrets or credentials,
- destructive deletions / force pushes,
- genuinely unrecoverable repo/CI infrastructure errors after fallback steps are exhausted.

### B. Plan First, Use `scripts/nim_worker.py` When Available (Never Stall!)
1. **Write `projects/<slug>/PLAN.md` FIRST** (copy from `templates/PLAN_TEMPLATE.md` or let `npm run beat -- new` / `npm run new` create it). That stops 200k-context amnesia and saves re-explaining the story to workers!
2. **Check worker readiness (0 RPM):**
```bash
export NIM_WORKER_SLOT=1   # session 2 uses 2
python3 scripts/nim_worker.py --status
python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --context projects/<slug>/story.py --task "Score this story 0-6 against docs/AUTONOMOUS-BASELINE-GUIDE.md and cite weak beats."
```
3. **Relaxed fallback:** If `nim_worker.py` exits **`4` (`NIM_WORKER_OFFLINE`)**, returns an auth error (`401`/`403` exit `1`), no key is set, or the key is cooling down (`429`/`5xx`), **do NOT stall or get locked on a rule — just do the task yourself and keep going** (tell the owner once if a key returned `401`/`403`)!
Worker calls are logged (secret-free: timestamp, slot, profile, elapsed_s, reasoning_tokens) in `out/nim-limits/worker-usage.jsonl`. Verify every worker reply against real files — never paste blindly.

### C. Critique Strategy & Critic-Offline Fallback (`CRITIC_OFFLINE`, Exit Code `4`)
Because `nim_critic.py` (Qwen) shares the **exact same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30–40 RPM), do **draft visual critique yourself first** (`0` NIM RPM): run `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`), inspect every `sheet*.png`, and fix defects before calling Qwen (if at all) **once** right before final render.

`scripts/nim_critic.py` cleanly separates **four** outcomes:
- **Exit `0` (`PASS`):** Proceed to render/deliver.
- **Exit `1` (`FAIL` / invalid JSON / truncation / auth error):** **NEVER bypass.** Fix every listed defect and re-run.
- **Exit `3` (`WAITLISTED`):** Another run holds the critic lock. Retry later (do not spam RPM).
- **Exit `4` (`CRITIC_OFFLINE`):** NVIDIA NIM returned HTTP `502`/`503`/`504`, `content safety screening is temporarily unavailable`, or connection timeout repeatedly across both keys. **DO NOT stall for hours waiting for it, and DO NOT ask the user "what should I do?"!**

When `CRITIC_OFFLINE` occurs (exit `4`, report `"status": "OFFLINE"`):
1. Record the exact timestamp + `CRITIC_OFFLINE` error in `projects/<slug>/review.md` under `## Offline Critic Self-Audit`.
2. Verify ALL deterministic gates are clean: `python3 scripts/test_direction.py` (`0 FAIL`), `python3 scripts/preflight.py <slug> --strict` (`0 FAIL`), `python3 scripts/reference_gate.py <slug> --strict` (`0 FAIL`), `gate.py` (`0 FAIL`, including `TEXT_CLIP`, `BELL_OFFSCREEN`, `DOOR_OFFSCREEN`), `npm run typecheck`, and fresh CI 2x2 smoke sheets exist (`audit_manifest.json` valid & full shot coverage). *(Fast pre-check before CI: keep `tools/tester/tester.html` clean at `MASTER_BASE64=0` and run `python3 scripts/tester.py <slug> --copy --raw --build-only` to review standalone `tools/tester/tester-<slug>.html` in your browser.)*
3. Personally inspect **every** fresh CI smoke sheet tile (muted test + word-sync check: named prop/mob/sign/door/action visible in frame, uncropped, right facing/pose, distinct hero silhouette, emotional read). Fix **every** defect you spot — do NOT pass a film you know has a broken tile!
4. Run the 6-point 6-Reference Scorecard (§2) honestly in `review.md` and write real `- [NN] ...` observations for every shot.
5. Only when every tile + static gate passes and the scorecard clears **`>= 5/6`**, record `OFFLINE_SELF_AUDIT: PASS` in `review.md` and note whether Qwen was offline or skipped to preserve worker RPM (using `skip_qwen=true` on final render `audit_only=false` for outage fallback or owner-approved self-audit; never spoof a Qwen PASS!).

---

## 4. Where Weak Models (<30–40 AA) AND Stubborn 200k-Context Models Fail

| Failure Mode | Who Does It | Mechanical Defense Now Active |
|---|---|---|
| Writes 1,500 lines of raw `cam2`/`bkey`/`bx` math | Stubborn 200k models & weak models copying `gate` film | Use **`scripts/beatkit.py`** (`story.py`, ~60–120 lines). Reject raw coordinate rewrites unless extending engine features. |
| Ignores `nim_worker.py` & burns main context | Stubborn 200k models | Secret-free usage log `out/nim-limits/worker-usage.jsonl` + prominent worker-first block in `AGENTS.md`. |
| Reads 1 of 20 MDs, misses contradictions | Sub-30/40 models | `AGENTS.md` + `standards/` + `references/` + `docs/AUTONOMOUS-BASELINE-GUIDE.md` are self-contained; `HANDOFF-NEXT-AGENT.md` moved to `docs/archive/`; `docs/retention/CAMERA-CHOREOGRAPHY.md` `maxCuts: 1` contradiction fixed to `3`. |
| Abstract unfilmable premise (`expected`/`truth`) | Both weak & 200k models | `beatkit.py` `ABSTRACT_HOOK` warning + 6-ref baseline scorecard requiring a concrete Minecraft mob/mechanic. |
| Fake `tags=["bread"]` stick / missing dog/bell/door | Weak models | `beatkit.py` strict compile-time noun/mob lock (no `tags=` bypass) + `gate.py` `BELL_OFFSCREEN` & `DOOR_OFFSCREEN`. |
| Cropped diegetic sign (`EXPECTED` -> `CTED`/`TED`) | Both (passed old `preflight --strict`!) | `gate.py` `TEXT_CLIP` quad projection matching `fxCommon.ts`. |
| Pre-TTS false `HANDOFF_UNANIMATED` on `@word` | Caused needless edits/retries | Fixed `preflight.py` symbolic `@word` `held` preservation before alignment. |
| Stalls indefinitely waiting on Qwen HTTP 503 | Stubborn / passive agents | `nim_critic.py` fast-fails identical `503` outages as `CRITIC_OFFLINE` (exit `4`) + §3C Self-Audit protocol. |
| Asks user `"is this good?"` / `"should I ship?"` | Both | §2 6-point self-scorecard + §3A autonomy rule. |
| Declares `PASS` on uninspected `DRAFT` frames | Weak models | `ship_check.py` / `ci_gate.py` block weak/missing per-shot `review.md` evidence; `beatkit.py` marks drafts `DRAFT`. |
| Copies *Creeper*/*Enderman*/*Flower* plot verbatim | Both | No-cloning rule (§1) + `references/InThisTown/REFERENCE_ANALYSIS.md` + `memory/USED_PREMISES.md`. |
