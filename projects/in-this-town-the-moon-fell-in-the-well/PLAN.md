# Episode Plan — In This Town, The Moon Fell In The Well

> **Keep this file open & updated.** It stops 200k-context amnesia, lets workers run in 1 call without re-explaining everything, and keeps fast models honest.
> Keep it short (under ~80 lines). Update **Resume State** whenever you finish a step.

## 1. Story Snapshot
- **Slug / Topic:** `in-this-town-the-moon-fell-in-the-well` / `in-this-town`
- **One-line premise:** A kid sees a glowing "moon" at the bottom of the town well; the town drains the well with buckets and a golem's giant spoon, discovers it is an old lantern, and hangs it on the clock tower — and then the real moon returns to the water.
- **Frame-0 hook (0-3s):** Dusk square, kid leaning over the well rim shouting that the moon fell in; neighbors look up at a starry, moonless sky.
- **Costly causal act:** Kid ropes down / reaches into the well and drains it bucket by bucket; mayor climbs down the ladder alone into the drained well to lift the lantern to the sky.
- **Witness:** Mara (skeptic friend), the mayor, the golem with the long spoon, and the whole lantern-carrying town square.
- **Setup -> Payoff (2+):**
  1. Well water "moon" reflection (`01`-`12`) -> drained well reveals old lantern with a handle (`24`-`31`) -> lantern hung on tower (`35`) and glowing over roofs (`40`).
  2. Cloud covers sky and reflection goes out / sky is empty (`11`, `13`) -> after lantern is on the tower, the moon is back in the well AND the lantern glows (`38`-`42`).
  3. Mara's "just a reflection" doubt (`07`) -> Mara grabs hero's coat (`12`) and later stands with hero & mayor at the well (`42`).
- **Cast & scenes:** hero (kid), Mara, mayor, golem, neighbor-a/b; 5 sets — `moon-dusk` (dusk square, 01-13), `moon-square-night` (night square, 14-21/23/33/36-39), `moon-well` (02/24-32), `moon-tower` (34-35), `moon-dusk-lit` (40-42). Night sets carry NO moon in the sky (`{"stars": 420}` only).

## 2. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- If **READY**: batch related work into 1 scoped call using `--plan projects/in-this-town-the-moon-fell-in-the-well/PLAN.md`.
- If **exit 4 (`NIM_WORKER_OFFLINE`) / COOLING_DOWN / no key / auth error (`401`/`403`)**: skip the worker and do the step yourself. Never wait.

## 3. Fast-Model Double-Check Loop (Always Re-Run Once After Edits!)
- [ ] `npm run check:itt -- projects/in-this-town-the-moon-fell-in-the-well/narration.md`
- [ ] `python3 scripts/preflight.py in-this-town-the-moon-fell-in-the-well --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`
- [ ] Re-run the checks above **once after your last edit** (0 unexpected FAILs)

## 4. Critique Plan
- [x] Pure-Python selective gate sweep via `/tmp/opencode/gate_moon.py` for all 42 shots: 0 FAIL, 1 kept WARN (shot 07 closeup crop).
- [ ] **Draft CI smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true`, download `audit-InThisTownTheMoonFellInTheWell`.
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (6-point scorecard + devil's advocate + real pixel observations per shot).
- [ ] **Optional final Qwen check** only before final ship if RPM is free.

## 5. Resume State
- **Last completed:** 42-shot choreography finalized (`anim/build_autokey.py` -> `autokey.json`, `shots.json`, `project.json`); full selective gate sweep passes (0 FAIL / 1 WARN shot 07); sets rebuilt; PLAN + Root composition line added; light checks + CI audit dispatch next.
- **Next exact command:** run §3 checks, commit moon project + Root moon line only, push, dispatch `render-chunked-tts.yml` (`audit_only=true`).
- **Open fixes / blockers:** no local heavy renders/TTS (user laptop lag); CI must generate real audio/timing and audit sheets. Local `audio/` has estimate timing only.
