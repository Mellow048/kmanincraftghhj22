# Problem report — three Minecraft shorts are stiff and sometimes phase

These three films render correctly, but the people and mobs **act like statues**:
they stand on fixed marks while the camera moves, and a few beats show actors or
props interfering with each other (phasing / clipping). This is a **directing and
motion-authoring problem in the source**, not an audio or render problem.

Films:
- `in-this-town-except-me` → `projects/in-this-town-except-me/`
- `why-the-rarest-ore-is-worthless` → `projects/why-the-rarest-ore-is-worthless/`
- `nobody-can-break-spawn` → `projects/nobody-can-break-spawn/`

The rendered reference the owner complained about is `so stiff.mp4` in the
original folder `~/Desktop/kmanincraft-3-shorts Please improve./`. It is **not**
included here — this package is source code only.

## 1. Evidence for "statue acting"

Measured directly from `projects/<slug>/anim/autokey.json`:

| Film | Shots | Shots with `acts` | `expr` acts | Walk / run / travel acts | Actor marks unchanged across adjacent shots |
|---|---:|---:|---:|---:|---:|
| in-this-town-except-me | 32 | 29 (91%) | 22 | **0** | 43 / 69 |
| why-the-rarest-ore-is-worthless | 25 | 20 (80%) | 8 | **0** | 30 / 43 |
| nobody-can-break-spawn | 25 | 19 (76%) | 7 | **0** | 24 / 48 |

So most shots *do* have an act, but the acts are mostly facial expressions
(`expr`), tiny hand gestures (`present`, `point`, `tap`, `shrug`) or short
upper-body poses with `len` around 20 frames. There are **no locomotion acts at
all** — no `walk`, `run`, `move` or distance-coupled gait. Actors are re-placed
with the same `figs[].at` coordinates in shot after shot, so the picture cuts
but the bodies never travel. That is the statue effect.

`anim/project.json` declares `"motion": "vanilla"` and `"gaitSync": true`, but
nothing in `autokey.json` supplies a route, so the gait sync has no movement to
drive.

## 2. Evidence for phasing / clipping

- The same fixed marks are reused across different sets and camera angles, so
  bodies can appear to intersect scenery or each other when the cut changes.
- Several generated `projects/<slug>/anim/cast/*.voxel.json` sets place mobs at
  ground level inside solid blocks; `src/director/validate/minecraft.ts` reports
  `INSIDE_BLOCK` / `FLOATING_MOB` for those placements. Those checks were
  downgraded to warnings in the working repo just to let the renders finish —
  **the underlying placements were never fixed artistically**.
- Some shots lack a `compose.see` block, letting auto-fit re-aim off the named
  subject and crop or overlap the acting pair.

## 3. Files to change

- `projects/<slug>/anim/autokey.json` — `shots[].acts` (add real physical verbs),
  `shots[].figs` (give travelling actors different marks tied to distance),
  `compose.see` (lock the visible subject on every shot).
- `projects/<slug>/anim/shots.json` — shot boundaries and cue timing.
- `projects/<slug>/anim/project.json` — `motion` / `gaitSync` settings.
- `projects/<slug>/anim/cast/*.voxel.json` — fix mob positions inside blocks.
- `skills/minecraft-story/ENGINE_API.md` and `skills/minecraft-story/CINEMATOGRAPHY.md`
  — supported act names and camera rules.
- `src/minecraft/McShort.tsx`, `src/minecraft/direction.ts` — how acts and
  figures are rendered.
- `src/director/validate/minecraft.ts` — the validation gate that was relaxed;
  restore it once placements are fixed.

## 4. Reproduction

```bash
npm ci
npm run tts -- <slug>
npm run narration -- build <slug> --require-alignment
npm run sound -- build <slug>
npm run stage -- <slug>
npm run typecheck && npm run check
gh workflow run render-with-tts.yml -f slug=<slug> -f composition=<CompId>
```

Inspect stills at the start, middle and end of at least three consecutive shots
per film before rendering. A clean check is necessary, not sufficient: the
problem is visible motion, which the gates do not currently enforce.

## 5. What "fixed" means

- Every required character/mob has a **visible full-body action** on its cue —
  walk A→B, crouch→stand, reach and make contact, lift, turn, run, recoil —
  not just an expression.
- Feet travel with the ground distance (`gaitSync`) instead of snapping between
  identical marks; no actor stays frozen on one spot for more than ~2 seconds.
- `compose.see` names the acting subject and any co-star on every shot.
- No actor, prop or mob intersects another body or a solid block on any frame;
  `INSIDE_BLOCK` / `FLOATING_MOB` are back to hard errors and pass again.
- Watch the film muted: a stranger must be able to describe what the characters
  *did*, not just what the narrator said.

## What to read (in this order)

This is the **only** top-level document. Read these next, then edit code:

1. `skills/minecraft-story/ENGINE_API.md` — supported acts, `figs`, `compose`.
2. `skills/minecraft-story/SKILL.md` — production workflow.
3. `docs/retention/CAMERA-CHOREOGRAPHY.md` — why a moving camera around a still actor is not motion.
4. The relevant topic guide: `topics/in-this-town/OWNER.md` + `topics/in-this-town/README.md` (Except Me), `topics/explainer/README.md` (Rarest Ore), `topics/server-lore/README.md` (Nobody Can Break Spawn).
5. The three `projects/<slug>/anim/autokey.json` files — where the stiffness lives.
6. `scripts/mcshort/GOTCHAS.md` — authoring traps.
7. The three `projects/<slug>/narration.md` files for the words each shot must pay off.

Everything else present is supporting source, not required reading.

## Hard rules

- Render on GitHub Actions only; never render on the owner's laptop.
- `npm run typecheck && npm run check` must pass, but passing is not the goal.
- Do not rewrite the stories or add unrelated films; fix the motion and placements.
