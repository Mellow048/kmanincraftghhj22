# Productions Workspace Mapping

To avoid duplicating folders and breaking CI scripts, each episode lives in `projects/<slug>/` using this clean mapping:

| Conceptual Doc | Actual File in `projects/<slug>/` |
| --- | --- |
| `PLAN.md` *(working memory, plan-first)* | `PLAN.md` (scaffolded from `templates/PLAN_TEMPLATE.md` — story snapshot, worker queue, double-check loop, resume state) |
| `BRIEF.md` / `STORY_PLAN.md` | `PLAN.md` + top header comment in `anim/build_autokey.py` + `review.md` Earned Ending Ledger |
| `SCRIPT.md` | `narration.md` |
| `STORY_BEATS.md` / `STORYBOARD.md` / `VISUAL_ALIGNMENT.md` | `anim/build_autokey.py` (`card=` + `sub_shots` + `raw.pov` + real props/acts) |
| `AUDIO_TIMELINE.md` / `SOUND_CUES.md` | `sound.json` (+ CI-generated `audio/timing.json`, `audio/words.json`, `audio/mix.mp3`) |
| `SCRIPT_QA.md` / `FINAL_QA.md` | `review.md` (with `## Offline Critic Self-Audit`, per-shot smoke observations, `Kept WARNs`, and `4 self-review answers`) |
