# Server Lore — Wholesome SMP Story (`ServerLoreReference.mp4` 1:1 Standard)

Tell a heartwarming third-person story about a player's mysterious habit on a bright SMP server (`Mateo` style), the server's cruel misunderstanding, the sweet secret behind it, and the whole server rallying together in-game (**1:1 matching `ServerLoreReference.mp4`, `68.27s`, `server-shaders`**).

**Length:** `60–110 s` (`65–85 s` sweet spot). **Template:** [`templates/server_lore_template.py`](../../templates/server_lore_template.py).

## Start here

```bash
npm run new -- "Why This Player Only Crouched" --topic server-lore
```

## Exact 1:1 Reference Blueprint (`ServerLoreReference.mp4`)

| Element | Reference Standard | Engine Tooling (`safecraft.py` / `autokey.py`) |
|---|---|---|
| **Vibrant SMP Spawn World** | Crisp bright daytime (`shader: "server-shaders"`), lively colorful spawn plaza with houses, trees, cobble trails, and personal cabins. | `Stage(sky="day")` + `ShotBuilder("server-lore")` |
| **Floating Player Nametags** | Clean nametags (`Mateo`, `Owner`, `Sunny`, `Kai`) above heads so every character's role reads immediately. | `"hero": {"tag": "Mateo", ...}` in `figs` |
| **In-Game `chatHud` Storytelling** | Translucent dark chat box bottom-left showing real SMP messages (`Mateo joined the game`, `<Kai> so rude`, `Mateo left the game`, live typing `Amigos_`). | `raw.chatHud = {"lines": [...]}` |
| **Oak Signs + Floating `?` Clues** | Readable Oak signs at cabins (`Mi casa`) and rallying circles (`Hola Mateo!`, `Amigos <3`) plus floating `?` (`worldMarks`) when players stay confused. | `raw.signs` + `raw.worldMarks` |
| **Natural Body Language & Tears** | Greeting `crouch` bobs (`n=2..3`), genuine head turns toward partners/signs (**ZERO `look: "cam"` spam!**), real crying `sad` -> `happy_tears` on face closeups (`ONLY` player mobs crouch). | `"acts": {"hero": [{"kind": "crouch"...}, {"kind": "expr", "expr": "happy_tears"}]}` |
| **Rock-Steady Level Framing** | **`roll=0` enforced!** Clean medium `three_quarter`, `two_shot`, `over_shoulder` clue shots, `reaction_closeup` on tears, and `high_angle` reveal ONLY when revealing a whole plaza full of signs. | `ShotBuilder` + `cam_director.py` (`roll=0`) |
| **Celebratory `<Subscribed>` Closer** | Warm reunion + shared group `crouch`/`wave` + `<Subscribed>` pill toast (`endToast`). | `raw.endToast = {"f": 16, "text": "Subscribed"}` |

## Required Reading & Audit Flow

1. [`SCRIPT.md`](SCRIPT.md) — 7-beat wholesome SMP spine matching [`ServerLoreScriptReference.txt`](../../../Downloads/ServerLoreScriptReference.txt) (`REFERENCE-SCRIPTS.md`).
2. [`templates/server_lore_template.py`](../../templates/server_lore_template.py) — runnable 1:1 starter with `tag`, `chatHud`, `signs`, `worldMarks`, and `endToast`.
3. Run `nice -n 15 npm run stage -- <slug>` -> `nice -n 15 ionice -c3 npm run smoke -- <slug>` -> inspect **every** `out/smoke/<slug>/sheet*.png` via `read_file` against `narration.md` until **100/100**, then `python3 scripts/ship_check.py <slug>`.
