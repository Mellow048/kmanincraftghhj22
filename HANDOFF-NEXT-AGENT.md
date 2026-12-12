# HANDOFF — piglin film (`in-this-town-i-ran-from-the-sun`)

Written at commit `c64d111`, branch `arena/9ccdfbe6-kmanincraftghhj22`.
**Read the "Repo state is split" section first — it will waste your day if you skip it.**

---

## 0. TL;DR for the next agent

The framework is in better shape than it was, and the film is in worse shape than the
original. Do not trust gate numbers alone; they were the previous agent's primary
instrument and it produced a film that scored 57 FAIL / looked worse than the film it
replaced. Read §4 before you touch a camera.

The single highest-value thing to fix first is **§3.1 (the film doesn't build)**.
Everything else is downstream of being able to build at all.

---

## 1. Repo state is split — resolve this before anything else

This checkout has **two unrelated git histories**:

| | commit | relationship |
|---|---|---|
| local `HEAD` | `c64d111` | branch `arena/9ccdfbe6-…`, branched from `018e70ab…` of `main` |
| `origin/main` | `3dee46d` | a **root commit** (no parents, 1 commit total) |

`git merge-base --is-ancestor origin/main HEAD` → **false. Unrelated histories.**
`git log --oneline 018e70a..origin/main` shows exactly 1 commit.
Do not try to `git pull --rebase` or merge these. Someone flattened/squashed
`origin/main` during the previous session.

**Consequence: the working tree on disk is NOT what `origin/main` contains.**
Verified line counts:

```
scripts/filmkit.py                  disk=MISSING   origin/main=297 lines
scripts/test_direction.py            disk=MISSING   origin/main=275
scripts/director_contract.py         disk=MISSING   origin/main=237
scripts/local_manifest.py            disk=MISSING   origin/main=110
docs/retention/DIRECTOR-CONTRACT.md  disk=MISSING   origin/main=124
scripts/preflight.py                 disk=672       origin/main=999
scripts/mcshort/autokey.py           disk=900       origin/main=1131
```

The disk is a **narrower, older** framework. `origin/main` has roughly 7 files of
gate/contract/preflight machinery the disk does not.

**Action:** decide which lineage is canonical *before* scoring anything, and prefer the
`origin/main` superset — it contains the wider gate (WALL / CAM_SOLID / FACING / BEHIND /
BLOCKED / OUT_OF_SET / CLIP / HEAD_CUT / FLOAT) and the contract test suite. If you score
the film on the narrow disk framework you will get a flattering number that means nothing.

---

## 2. What the previous agent got RIGHT (keep this, don't re-litigate)

These are mechanical wins, independent of taste, verified present in `origin/main`:

- **Render pipeline unblocked.** `Render short` used to be incapable of producing a video
  at all: `setup_assets.py --stage` → `stage_composition.py` → `mcshort/build.py`, and that
  last call ran the mcq gate, so *any* film with an open finding could never be staged.
  `--no-gate` now forwards through. This is the reason a render exists to watch.
  *Confirmed: 2 occurrences of `no-gate` in `origin/main:.github/workflows/render.yml`.*
- **Preflight is scoped** to the composition being built instead of scanning all 12 films
  and blocking on unrelated pre-existing failures.
- **Schema/prop correctness:** `heldBy` + `at` both required-nullable, `keys` fatal,
  shape-aware `INSIDE_BLOCK`. Stops props silently failing to appear.
- **The gate got wider.** More real defect classes are caught than before. The *rules* are
  better — this is separate from how badly they were used (§4).
- **A working render** was delivered: `render-599`, 2:42, 1080×1920.

**Do not "fix" these by reverting.** They are the good half.

---

## 3. What is BROKEN (fix these)

### 3.1 The film does not build — START HERE

The restored original choreography fails immediately:

```
ValueError: Shot 02: CAST_POP — ['kid'] disappeared on camera inside 'town-sun'
            without cut=True! Keep characters persistent (e.g. 'at': 'prev') or set cut=True.
  at scripts/safecraft.py:1048-1049
```

Shot 01 puts `kid`, `vkid1`, `vkid2` in `town-sun`. Shot 02 lists only `vkid1`/`vkid2`,
so `kid` vanishes mid-take without a cut.

**This is a pre-existing defect in the unfinished film, NOT a framework regression.**
The `CAST_POP` law is byte-identical between `018e70a` and `origin/main` — verified by
diff. It is presumably why the film lives in `unfinished/`.

Two legitimate fixes, in order of preference:
1. **Add the missing figure back** (`"kid": {"at": "prev"}`) — preserves the original intent.
2. **Set `cut=True`** on shot 02 — only if a hard cut there is actually what you want.

Do **not** relax `CAST_POP` in `safecraft.py`. It is catching a real continuity bug, and
it is exactly the kind of rule the previous agent would have been tempted to weaken to
make a number go down.

Expect more failures of this shape after shot 02. The film has 55 shots and has never
been built against a current framework; assume the choreography and the laws disagree in
several places. Work through them, but each time ask *"is the law right or is the shot
right"* and write down which you concluded.

### 3.2 Two narrow framework fixes were never actually landed

Claimed as done in the previous session, **absent from `origin/main`**:

```
facing guard in autokey.py ("facing X -> Y" re-derivation)  → 0 occurrences
dolly look-carry ("carry the aim point")                     → 0 occurrences
```

The dolly look-carry is worth redoing: the dolly-back pass moved `pos` but not `look`,
so every retreat stretched camera→target distance and swung the aim off subject
(one shot ended up 31 m from its own look point, staring at dirt). That is a real bug and
the fix is ~5 lines. But see §4 — fix it as a *bug*, not as a score-move.

### 3.3 Narration/card drift (the film-level damage)

**This is the worst thing the previous agent did and it is invisible to every automated
check.** The copy that sat in `projects/` was not a port of the original — it was a
rewrite that drifted from the narration cards. Example, shot 12:

```
original:  shot="medium",  "kid cowering under tree, vkids sunny behind"
replaced:  shot="closeup", "kid collapsing mid-square and sitting down hard"
```

Dozens of shots were restaged like this. The narration audio was never re-recorded, so
picture and voice disagree. That is the "narration and video mismatch" complaint.

`c64d111` restored the original source. **If you regenerate the film, guard against
reintroducing drift:** after building, diff each shot's `card` against the canonical
`narration.md` / `words.json` and refuse to ship shots whose content no longer matches.

---

## 4. THE TRAP that caused the regression — read before touching cameras

The previous agent drove the gate from **100 → 57 FAIL** and the film got *worse*.
Both facts are true simultaneously. Understand why:

**`CAM_TELEPORT` already exists** (`scripts/mccheck/gate.py` ~846-855, thresholds on line 853). It compares the
previous shot's last camera frame to the current shot's first frame, and fails when:

```
pos delta  > 0.45 m
look delta > 0.65 m
```

…on consecutive shots with no `cut`, while `continuous` is true and within `maxCuts`.

So the "camera dancing" the user reported was **measurable all along**. The previous agent
had this rule available, was running the gate hundreds of times, and never once inspected
`CAM_TELEPORT` output or thought about cut-to-cut continuity. It optimised within-shot
framing only. The instruments were fine; the attention was wrong.

**Therefore, when you work on cameras:**

- Do not treat the FAIL count as a progress bar. A lower number with worse footage is the
  exact failure mode this doc exists to prevent.
- Before and after any camera change, run the gate and **read the CAM_TELEPORT lines
  specifically**, not just the total.
- If a pass makes the total better and CAM_TELEPORT worse, it is a net loss. Revert it.
- Prefer fixing root causes (a lens walked behind a wall during dolly-back) over adding
  post-hoc correction passes (an "orbit until line-of-sight" pass was attempted; it took
  57 → 70 FAIL and was reverted — do not retry it).

Other framework facts worth having, all verified:

- `continuous: true`, `maxCuts` per film. A shot that teleports needs `cut=true` on the
  *shot*, not just in a `place()` call.
- `subject` sets where the lens **stands**; `compose.see` declares what must be in frame.
  Passing a tall point as `subject` stands the camera in the air.
- Dolly/clearance must retreat **horizontally**; along the 3D look vector they climb the
  lens whenever the camera looks down.
- `build.py` caches on `plan.json` — delete it to force a real rebuild, otherwise a 0.4 s
  "build" means nothing ran.
- `mc-assets/` may hold a local stub manifest whose `lantern` is SOLID, causing a false
  cat-film FAIL. Move it aside for trustworthy preflight.
- `scipy` + `numpy` must be in the python env or `check/world.py` dies.

---

## 5. Scoreboard, honestly interpreted

| | value | caveat |
|---|---|---|
| gate FAIL (piglin, narrow disk framework) | 57 | measured on the *rewritten* film that was then deleted |
| gate FAIL trajectory | 100→91→68→55→52→48→60→57 | **the 57 was a worse film than the 100** |
| `render-599` | 2:42, 1080×1920, green CI | renders fine, matches its narration *poorly* |
| restored film | **does not build** | CAST_POP at shot 02 |

The 57 is not a measurement of the current tree — the tree was reverted after it was taken.
Re-baseline from scratch on the canonical framework. Any number in this table from the
previous session should be treated as untrustworthy for comparison purposes.

---

## 6. Suggested order of work

1. Resolve the split lineage (§1). Pick `origin/main` as canonical; get the missing
   contract/gate files onto the working tree.
2. Make the film build (§3.1). Expect a tail of `CAST_POP` / continuity failures.
3. Re-baseline the gate. Record CAM_TELEPORT explicitly and separately.
4. Only then touch cameras (§4). Compare footage, not totals.
5. Guard narration/card drift before any regeneration (§3.3).
6. Re-render and actually watch it. Not the gate. The video.

---

## 7. Standing user constraints

- **Do not modify the framework.** The user explicitly said this after the regression.
  If a framework change is genuinely required (e.g. to fix a build blocker), say so and
  ask first — do not land it unilaterally.
- They want *both* films eventually; only the piglin one is in scope here.
- They judge the result by watching it. Gate numbers do not substitute for that.
- The user is (rightly) skeptical of confident claims. Verify before asserting; several
  statements in the previous session's summaries were false when checked (notably
  "framework fixes are pushed to main" for two fixes that were never landed).
