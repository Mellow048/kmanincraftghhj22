# Sub-30 AA & Small-Model Quickstart (`templates/SUB30-QUICKSTART.md`)

> **⭐ NEW RECOMMENDED PATH: Read [START-HERE.md](../START-HERE.md) + [docs/HIT-PLAYBOOK.md](../docs/HIT-PLAYBOOK.md) and write ONE `story.py` using `scripts/beatkit.py` instead of 1,000+ lines of raw coordinates!**
>
> **You do NOT need to memorize 20 design docs.** Copy the prefabs below verbatim, run `npm run stage -- <CompId>`, and fix any reported line using the Fix-It table at the bottom.
>
> ## 🛑 DO NOT RENDER ON THE LAPTOP — even on arena.ai, render in GitHub Actions.
> No local MP4/Chromium renders, local Chatterbox/TTS synthesis, local mixes, or local smoke loops. TTS default is **cloned Chatterbox** (`assets/voice/clone-this-ref.mp3`, 1.15x, 0.2s sentence pause, exag 0.35) — never Edge TTS for new films. CI runs smoke sheets + `ci_gate.py` + Qwen second critic (`scripts/nim_critic.py`) before render. Hooks are zoom-clamped (`HOOK_OVERZOOM`: `<=1.40x`, size `<=0.90`, fov `>=34°`).
>
> ⚡ **Worker-first (all agents):** before scanning multiple files, diagnosing a gate error, or drafting edits/checklists, call the session mini-worker: `python3 scripts/nim_worker.py --context <file> --task "..."` (inherits `NIM_WORKER_SLOT=1|2`; see `skills/mini-worker/SKILL.md`). Verify its reply against the real files; skip only a 1-line lookup or vision frames.

---

## 1. The 5-Step Build Loop (Zero Guesswork)

```bash
npm run new -- "In This Town..." --topic in-this-town    # or explainer | server-lore | story-time
# 1. Edit projects/<slug>/narration.md  (<=16 words on [01], 2-3.5s beats, natural conversational speech)
# 2. Edit projects/<slug>/sets/build_sets.py        (import build_town_porch_and_doors / build_organic_village / build_house_interior)
# 3. Edit projects/<slug>/anim/build_autokey.py     (import front_dialogue_pair / door_kick_open / prop_on_table / flashback_distinct_kid)
# TTS (cloned Chatterbox default), alignment & mix run on GitHub Actions (render-chunked-tts.yml); never on laptop:
#   npm run tts -- <slug>  &&  npm run narration -- build <slug> --require-alignment  &&  npm run sound -- build <slug>
npm run stage -- <CompId>   # Runs preflight + voxel staging + gate.py -> MUST exit 0 (0 FAIL)!
npm run test:direction      # Contract fixtures must all pass
# CI/render side: smoke sheets (scale 0.5) + ci_gate.py + Qwen second critic -> inspect EVERY sheet
# Then write review.md with one concrete `- [NN] ...` line per shot (>=5 substantive words) and run:
npm run ship -- <CompId>    # Blocks stale/low-res/partial smoke manifests, missing thumb, weak review
```

---

## 2. Never-Fail Rules (What `preflight.py` + `gate.py` Hard-Block)

1. **Front-Facing Shot `01` & No Back-Shot Spam:**
   - Shot `01` MUST face the character (`three_quarter`, `two_shot`, `hero`, `low_angle`) — **NEVER** `over_shoulder`, `follow_rear`, or `pov` on `[01]`.
   - Keep `over_shoulder` / `follow_rear` shots **`<= 20%`** of the film and **never 2 in a row**.
   - Use **`front_dialogue_pair(id_a, pos_a, id_b, pos_b, speaker=id_a)`** for two-person conversations so neither character ever turns their back to the lens.
2. **Never Reuse Cast Skins or Have `hero` Act Out Another Kid:**
   - Every character in `cast` MUST have a unique skin/variant (`build_cast({...})` from `prefabs.py`).
   - When narration introduces *"the last kid"*, *"another kid"*, or *"a stranger"*, use **`flashback_distinct_kid("other-kid", ...)`** with **`"other-kid": "kid_stranger"`** (or `"kid_blue"`, `"kid_friend"`). Never show `hero` hugging/walking to represent a different kid!
3. **Zero Empty-Grass Doors & Zero Invisible Props ("Show, Don't Tell"):**
   - Any *"kicked / opened / slammed / closed door"* line MUST have a staged house door (`door="open"`) AND **`raw["doors"]`** (use **`door_kick_open(...)`** or **`door_open_peek(...)`**).
   - Any concrete noun (**bread, stray dog, school bag, lantern, torch, sword, poppy, book, fish, apple, bed**) MUST physically exist in that shot (`prop_on_table(...)`, `town_torch_rescue(...)`, `cast={"stray-dog": "stray_dog"}`, `props=[...]`, or set blocks).
4. **Show the Exact Narration Event + Pass the Visual Audit (fw3):**
   - `picked up/grabbed/took` needs a real pickup state change (`raw.held` gain at `f>0`, item pickup, or moving blockProp) timed to the cue word — holding the prop from frame 0 FAILS (`PICKUP_UNANIMATED`/`PICKUP_TIMING`).
   - `gave/handed/passed` needs a real giver→receiver transfer near the word (`HANDOFF_*`); `dropped/tossed/threw` needs a landing/held loss near the word (`DROP_*`); `hid/stole/missing` needs a physical state change near the word (`PROMISE_*`).
   - `"all day long"`/`"every day"` over one camera FAILS (`MONTAGE_SINGLE_BEAT`) — add >=2 distinct `sub_shots` or tag `"montage"` with >=2 visual beats.
   - Named `paper bird` needs `visible_paper_bird(...)` (plain `paper` FAILS); `rose` needs `visible_rose_bush(...)` (plain poppy FAILS); popped waves/cells must be inside the framed camera view (`WAVE_POP_OFFSCREEN`).
   - `npm run smoke -- <CompId>` now renders 2x2 sheets at scale 0.5 with up to 3 event anchors per shot; inspect every sheet + `audit_manifest.json` evidence (scale >= 0.4, tile short side >= 400px, all shots covered, fresh vs `direction.json`). `scripts/ci_gate.py` is required in CI after smoke.
   - Write `review.md` with card/premise, gate output, frames inspected, fixes, kept WARNs, 4 self-review answers, **and one `- [NN] ...` line per shot with >=5 substantive words** (range-only tables fail).
5. **Never Trap Cameras in Brick Walls or Chop Characters on the Edge:**
   - Keep buildings at `z <= 3`, walk lane at `z = 4..7`, and cameras clear at `z >= 8` (already guaranteed by `build_town_porch_and_doors`, `build_organic_village`, `build_house_interior`, `build_storytime_bedroom`).
   - Avoid tight `close` / `ecu` on two spaced actors (`use subject="two:a,b", shot="two_shot"` or `shot="three_quarter"`). The hook/first 3s is capped at size frac `0.90` / fov `>=34°` / `<=1.40x` zoom-in (`HOOK_OVERZOOM`), and normal shots are clamped to `<=1.45x`.

---

## 3. Copy-Paste Minimal Starter (`v3`)

```python
from prefabs import (
    build_cast, build_town_porch_and_doors, front_dialogue_pair,
    door_kick_open, prop_on_table, flashback_distinct_kid, town_torch_rescue,
)

# In build_sets.py:
st, spots = build_town_porch_and_doors(sky="night")
Stage.write_variant(sets_dir, "town", st.build_voxel("town"), backdrop_seed=19)

# In build_autokey.py:
cast = build_cast({
    "hero": "itt_hero",
    "girl": "itt_girl",
    "other-kid": "kid_stranger",   # Distinct skin for flashback kid!
    "stray-dog": "stray_dog",      # Real wolf mob whenever narration mentions a dog!
    "golem": "iron_golem",
})

# Shot 01 (Front 3/4 dialogue, NEVER rear):
d = front_dialogue_pair("hero", spots["street_mid"], "girl", [4.2, 0.0, 4.8], speaker="hero")
sb.add_shot("01", set_name="town", **d)

# Kick an actual front door open:
dk = door_kick_open(spots["door_at"], spots["door_front"])
sb.add_shot("02", set_name="town", subject="hero", shot="three_quarter",
            figs={"hero": {"at": spots["door_front"], "facing": dk["facing"], "look": spots["door_at"]}},
            acts={"hero": dk["acts"]}, raw={"doors": [dk["door"]]})

# Bread + School Bag visible on porch/table + Stray Dog present:
bag = prop_on_table("school-bag", "bundle", spots["porch_rail"], actor_id="hero")
loaf = prop_on_table("stolen-bread", "bread", spots["table_top"])
sb.add_shot("03", set_name="town", subject={"targets": ["hero", "stray-dog"], "pad": 1.6}, shot="wide",
            figs={"hero": {"at": spots["table_front"], "facing": 20}, "stray-dog": {"at": [13.5, 0.0, 2.2], "facing": -35}},
            acts=bag["acts"], props=bag["props"] + loaf["props"], raw={"items": bag["items"] + loaf["items"]})
```

---

## 4. Instant Error-to-Fix Lookup

| Gate / Preflight Error | Exact 1-Line Fix |
|---|---|
| `HOOK_BACK_TO_CAMERA` | Change Shot `01` preset to `three_quarter`, `two_shot`, or `hero`, and set actor `facing` near `0` (facing `+Z`). |
| `BACK_SHOT_SPAM` / `BACK_SHOT_STREAK` | Swap excess `over_shoulder` / `follow_rear` shots to `three_quarter`, `two_shot`, `low_angle`, or `front_dialogue_pair(...)`. |
| `BACK_TO_CAMERA` | Rotate `facing` toward `+Z` (`0` = camera, `-55`..`+55`) using `face_yaw(actor_pos, partner_pos)` or `front_dialogue_pair(...)`. |
| `DUPLICATE_CAST_SKIN` | Assign a unique preset per actor from `CAST_PRESETS` (`itt_hero`, `itt_girl`, `kid_stranger`, `kid_blue`, `kid_friend`, `villager_desert`..). |
| `HERO_PLAYS_OTHER_KID` | Add `"other-kid": "kid_stranger"` to `cast` and stage the shot with `flashback_distinct_kid(...)` instead of showing `hero`. |
| `DOOR_MISMATCH` | Use `door="open"` in `Stage.add_house(...)` (or `build_town_porch_and_doors`) + `door_kick_open(...)` / `door_open_peek(...)`. |
| `MISSING_NARRATED_PROP` | Add the missing item (`prop_on_table(...)`, `props=[...]`, `town_torch_rescue(...)`) or mob (`"stray-dog": "stray_dog"`). |
| `WALL` / `CAM_RAY_BLOCKED` | Move actors/props to `z = 1..6`, keep walls at `z <= 3`, or move to clear `build_town_porch_and_doors` spots. |
| `EMPTY_FRAME` / `SUBJECT_CUTOFF` | Use `subject="two:a,b"` or `subject={"targets": [...], "pad": 1.6}` with `shot="wide"` or `shot="three_quarter"`. |
| `HEAD_CUT` | Widen framing (`size="medium"` / `"three_quarter"`), check `face:` only for tight solo closeups, or tag `exit:<id>@f0-f1` if walking off. |
| `HOOK_OVERZOOM` | Hook/first 3s is too tight (`size>0.90`, `fov<34°`, zoom-in `>1.40x`). Use `three_quarter`/`two_shot`/`full` framing and readable `fov`; only use `"allow_zoom": true` for a deliberate closeup. |
| `QWEN_CRITIC FAIL` / `CRITIC_ERROR` | Fix the blocking defect in `out/qwen-critic/<slug>.json` (frame/code), or if fail-closed timeout/429/invalid JSON, re-run later; never bypass. `WAITLISTED` = another review owns the slot, do not call API. |
| `PICKUP_UNANIMATED` / `PICKUP_TIMING` | Animate a real held gain/item pickup/moving blockProp at `f>0` within -10..+36 frames of the word; never hold the prop from frame 0. |
| `HANDOFF_*` / `DROP_*` / `PROMISE_*` | Key the exact transfer / landing / hide-steal change on the cue word; add held loss+gain, item `from`/`land`/`f`/`toss`, prop/figure change. |
| `MONTAGE_SINGLE_BEAT` | Split into >=2 distinct `sub_shots` or tag `"montage"` with >=2 visual beats. |
| `WAVE_POP_OFFSCREEN` | Move popped cells into the framed camera view or keep the camera on the pop. |
| `MISSING_NARRATED_PROP` (`paper_bird`/`rose`) | Use `visible_paper_bird(...)` / `visible_rose_bush(...)`; generic `paper`/poppy does NOT satisfy. |
| `VISUAL_AUDIT_*` / `STALE VISUAL AUDIT` / `INCOMPLETE VISUAL AUDIT` | Re-run `npm run smoke -- <CompId>` at default scale 0.5 (no `--quick`/`--shots`), inspect every fresh 2x2 sheet. |
| `REVIEW_MISSING_PER_SHOT_EVIDENCE` | Add a concrete `- [NN] ...` line for every shot in `review.md`; range tables don't count. |
