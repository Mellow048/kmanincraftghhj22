# Server Lore — Third-Person SMP Story (`He Kept Digging STRAIGHT DOWN..` Standard)

Tell a short third-person story about a player with one clear emotional goal and one repeated in-game action on a bright SMP server. Reference: **`He Kept Digging STRAIGHT DOWN..` (64.9s, `server-shaders`)** — plain English, one rule, repeated visual gag, emotional phone calls, bedrock dead-end, parent reversal, clean warm payoff, story-locked subscribe CTA.

**Length:** `55–95 s` (`60–80 s` sweet spot). **Template:** [`templates/server_lore_template.py`](../../templates/server_lore_template.py).

## Start here

```bash
npm run beat -- new "He Kept Digging Straight Down" --topic server-lore   # recommended (compact story.py + PLAN.md)
# or raw builders: npm run new -- "He Kept Digging Straight Down" --topic server-lore
```

## Reference Blueprint (`He Kept Digging STRAIGHT DOWN..`)

| Element | Reference Standard | Engine Tooling (`safecraft.py` / `autokey.py`) |
|---|---|---|
| **Hook (0–4.5s)** | Third-person rule break + emotional goal in one breath: *"This Minecraft kid broke the number one rule in the game and dug straight down. And he did it all just to find his dad."* Show the dig on Frame 0. | `Stage(sky="day")` + `ShotBuilder("server-lore")`, hero waking with pickaxe at the surface |
| **One Clear Motivation** | Dad works far away; kid only sees him on a phone screen; kid hears digging straight down reaches the other side. Show phone calls at night as a repeated visual anchor. | `figs` with `tag`, `holds` pickaxe, `props` phone, night↔day lighting swaps |
| **Repeated Visual Gag** | Dig straight down → fall in lava → lose everything → restart → lava again, again, again. Montage of 3–4 fast tries, same blocking rhythm, each deeper than the last. | Short `sub_shots`/cues; `lava` cells, respawn/poof, `expr` acts as gate labels only; real motion: jump, fall, swim in lava |
| **Plain-English Rule** | A player explains the rule in one sentence (`you never dig straight down because you can't see what's under you`), then shows it happening. | Narrator line 2–3 cues max; visual consequence immediate |
| **Escalation + Dead End** | Deeper and deeper → pickaxe hits **bedrock** (the one block nobody can break). Quiet beat: he doesn't call dad tonight because he has nothing left to tell him. | Deep cave set, bedrock floor, pickaxe swing, held pause, phone unheld/put down |
| **Reversal + Payoff** | Dad joins the world for the first time (`has never played Minecraft`), doesn't know the rule, digs straight down too — lands right next to his son. Warm reunion shown physically (sand/stone breaks, drop in, landing, hug/lantern). | Second character skin, new dig shaft, falling blocks/particles, arrival beside hero, `fade` to warm light |
| **Story-Locked CTA** | One line: *"So subscribe if you love your dad."* No mid-story CTA. | `raw.endToast`, final 1–2 cues only |

## Required Reading & Audit Flow

1. [`SCRIPT.md`](SCRIPT.md) — 7-beat third-person spine and plain-English voice rules.
2. [`REFERENCE-SCRIPTS.md`](REFERENCE-SCRIPTS.md) — reference transcript study + the older wholesome-SMP references as secondary.
3. [`SHOTS.md`](SHOTS.md) — camera/blocking grammar (repeated dig montage, scale, night calls, bedrock quiet, reversal).
4. Run local static checks (`python3 scripts/preflight.py <slug> --strict && python3 scripts/test_direction.py && npm run typecheck`), push to `main`, dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true` — **laptop stays idle**, no local TTS/mix/smoke/render!), then inspect **every** downloaded `sheet*.png` against `narration.md` until **100/100**, fill `review.md`, and run `audit_only=false`.

## Hard Rules
- **Vanilla faces only.** Never rely on painted expression overlays; act with head/body motion, pose, camera cuts, held props, lava/bedrock/particles and lighting. Keep `expr` acts if a gate requires them, but the picture must read without them.
- **Narration = visual action.** Every named thing (pickaxe, lava, phone, bedrock, dad, shaft) is on screen at `@word`. No narration describing an unseen action.
- **No stiff scenes.** Every beat has a physical action or camera move; montage repeats with variation; silent beats use a held shot with body acting (look up, drop pickaxe, sit) — never statues.
- **One concept, three moves.** Establish, repeat (with escalation), reverse. Cut any line that does not advance the goal, the obstacle, or the relationship.
