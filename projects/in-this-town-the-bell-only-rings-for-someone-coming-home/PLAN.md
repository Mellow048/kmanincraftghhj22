# Episode Plan — In This Town, The Bell Only Chimes For Someone Coming Home

## 1. Story Snapshot
- **Slug / Topic:** `in-this-town-the-bell-only-rings-for-someone-coming-home` / `in-this-town`
- **Composition id:** `InThisTownTheBellOnlyRingsForSomeoneComingHome`
- **One-line premise:** A baker's kid tugs the town's silent homecoming bell every morning with no luck; when a storm strands a homeless girl outside the gate, he takes the last warm loaf, steps out through the gate into the rain, takes her hand, and walks her home — and the bell finally chimes.
- **Frame-0 hook (0-3s):** Kid under the tall open belfry hauling the rope; the big bronze bell hangs still above the sunlit square.
- **Costly causal act:** Hero leaves the safe side of the gate, steps into the pouring rain, reaches for the shivering stranger, and leads her back through.
- **Witness / proof:** Dad, neighbors, and the town kid spill out with warm loaves and lanterns as the bell swings and chimes across the rooftops.
- **Setup -> Payoff:**
  1. Rule: "bell only chimes for someone coming home" -> Hero walks the girl home through the gate; rope pulls taut and bell rings (27/28/34).
  2. Every morning rope goes slack -> Rope pulls tight by itself and bell chimes.
  3. Storm: kid grabs the last warm loaf from the bakery table -> Dad brings a basket of loaves and hands her one at the feast.
  4. "Nobody new ever comes to town" -> Whole town spills out to welcome her.
- **Cast:** hero=`itt_kid`, dad=`itt_dad`, traveler=`itt_girl`, neighbor-a=`villager_farmer`, neighbor-b=`villager_librarian`, neighbor-c=`villager_butcher`, town-kid=`villager_kid`.
- **Sets (7):** `square-day` (01/02/04/05/06), `bakery-day` (03/07/08), `square-storm` (09/11/12/13/20/26/27/28), `gate-storm` (14/15/17/18/19/21/22/23/24/25), `bakery-storm` (10/16), `square-feast` (29-32), `square-dawn` (33/34).

## 2. Worker Queue
- NIM returned HTTP 503 earlier (`CRITIC_OFFLINE`); draft smoke uses `audit_only=true` (0 NIM RPM), offline self-audit for final if still offline (`skip_qwen=true`).

## 3. Fast-Model Checks
- [x] `python3 scripts/beatkit.py check projects/<slug>/story.py` — 0 FAIL, 0 WARN
- [x] `npm run check:itt -- projects/<slug>/narration.md --seconds 90` — 0 FAIL, 0 WARN (359 words / ~82s)
- [x] `python3 projects/<slug>/sets/build_sets.py` + `anim/build_autokey.py` (pure Python, no render)
- [x] `python3 scripts/preflight.py <slug> --strict` — 0 FAIL, 0 WARN (34 shots, maxCuts 40)
- [x] `python3 scripts/test_direction.py` (181 passed) + `npm run typecheck`
- [ ] Re-run once after last edit before final render

## 4. Critique Plan
- [ ] Draft smoke pass: `render-chunked-tts.yml` `engine=edge` `audit_only=true`.
- [ ] Inspect EVERY fresh CI `sheet*.png` tile; fill honest per-shot `review.md`.
- [ ] Final: `audit_only=false`, `skip_qwen=true` only if NIM offline with `## Offline Critic Self-Audit` filled.

## 5. Resume State
- **Last completed:** 34-shot handcrafted `build_autokey.py` built clean; local preflight 0 FAIL/0 WARN; docs updated.
- **Next exact command:** commit + push, dispatch draft CI smoke (`audit_only=true`), inspect sheets.
- **Open fixes / blockers:** NIM outage possible; watch staged gate errors in CI logs (likely candidates: camera framing/occlusion in gate shots and bell framing 27/28/34).

## Resume State (final dispatch)
- Local gate PASS (0 FAIL/51 WARN), preflight strict 0 FAIL/0 WARN, test_direction 181 passed, typecheck clean.
- Fresh CI key-frame audit run 50758990240 on 4094018d passed: 9 2x2 sheets, 34/34 shots covered, fullCoverage true; all sheets inspected.
- Reworked blobs/roof-undersides fixed (02, 09, 20, 33, 34), fade 0.65 keeps final tile non-black. Known caveat: held bread prop on traveler not visible in shots 31/32 closeups.
- Next: final render audit_only=false skip_qwen=true on main -> verify release MP4.
