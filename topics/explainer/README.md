# Explainer — Parable Minecraft Explainer (`InflationReference.mp4` 1:1 Standard)

Explain a big economic, history, or science idea using an everyday Minecraft parable (`Paul` at his shop) + authority twist (`MOD`s / Capitol), **1:1 matching the approved `InflationReference` style (`75.86s`, `explainer-clean` shader, rock-steady level camera)**.

**Length:** `55–95 s` (**never under `45 s`**). **Template:** [`templates/explainer_template.py`](../../templates/explainer_template.py).

## Start here

```bash
npm run beat -- new "Why <Topic> Happens, Explained in Minecraft" --topic explainer   # recommended (compact story.py + PLAN.md)
# or raw builders: npm run new -- "Why <Topic> Happens, Explained in Minecraft" --topic explainer
```

## Exact 1:1 Reference Blueprint (`InflationReference.mp4`)

| Element | Reference Standard | Engine Tooling (`safecraft.py` / `autokey.py`) |
|---|---|---|
| **Lighting & Shader** | Bright crisp daylight (`shader: "explainer-clean"`), colorful Minecraft town street & grand Capitol treasury. Zero muddy night fog. | `Stage(sky="day")` + `ShotBuilder("explainer")` |
| **Floating Nametags** | Readable in-world tags over key roles (`Paul`, `MOD`). | `"hero": {"tag": "Paul", ...}` in `figs` |
| **Camera Motion** | **Rock-steady level framing (`roll=0` enforced!).** Smooth clean pushes, tracks, and medium/wide framing (`three_quarter`, `wide`, `hero`, `high_angle`). Zero tilted `dutch` rolls or dizzy `66°` spins. | `ShotBuilder` + `cam_director.py` (`roll=0`) |
| **Visual Beat Density** | **1 new visual proof every `2.2–3.8s`** (`~22–30` crisp cues): shop sign `10 -> 20`, floating `?`, `FRI -> SUN` timelapse sign, `/give @mods emerald 1000` command wall, chest pop `+1000`, `GREEDY?` crossed with giant red `X`, physical emerald vs 3-pickaxe balance, synchronized builder crew, emerald-printing vault. | `raw.worldMarks`, `raw.signs`, `raw.texts`, `raw.items`, `raw.tradeGui`, `raw.hud` |
| **Natural Eyelines** | Characters face and look at what they hold, build, weigh, or talk to — only use `"look": "cam"` when breaking the fourth wall to explain to the viewer (never while walking backward!). | `"look": "builder"` / `[x, y, z]` |
| **Seamless Loop Ending** | Final beat mirrors Shot 01 Frame 0 (`Paul` in front of his stall holding the item + price jump) so the last phrase runs cleanly back into Line 01. | Match Shot 01 & final shot `set_name`, `figs`, `signs` |

## Required Reading & Audit Flow

1. [`SCRIPT.md`](SCRIPT.md) — tight conversational parable structure (`InflationScript.txt` cadence).
2. [`templates/explainer_template.py`](../../templates/explainer_template.py) — runnable 1:1 `worldMarks` / `tag` / `signs` / `texts` starter.
3. Run local static checks (`python3 scripts/preflight.py <slug> --strict && python3 scripts/test_direction.py && npm run typecheck`), push to `main`, dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true` — **laptop stays idle**, no local TTS/mix/smoke/render!), then inspect **every** downloaded `sheet*.png` via `read_file` against `narration.md` until **100/100**, fill `review.md`, and run `audit_only=false`.
