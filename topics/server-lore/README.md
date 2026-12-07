# Server Lore — Wholesome SMP Playbook

Build emotional, high-retention 3rd-person Minecraft SMP Shorts (`65–110s`) inspired by our Server Lore reference transcripts: **mystery hook -> cruel misunderstanding -> IRL human secret -> heartbreak -> Owner `!` rally -> whole-server Minecraft redemption -> story-tied CTA**.

Start with:
```bash
npm run new -- "The Player Who…" --topic server-lore
```

> **Channel Differentiation & BSL/Complementary Shaders (`McShort` Framework):**
> `new_short.py --topic server-lore` automatically activates **`"shader": "server-shaders"`** (volumetric FBM shader cloud sky dome in `Backdrop.tsx`, golden radial `SunShaftsEffect`, crisp angled sunlit-vs-sapphire directional shadows, vibrance + filmic highlight shoulder + Pro-Mist lantern bloom in `McPost.tsx`; use `"server-shaders-night"` for moonlit scenes), **`"captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88}`** (compact uppercase pixel bitmap with thick drop block + gold emphasis), **`"cameraStyle": "server-lore"`** (`inOut` gentle emotional glides + spawn sign orbits + IRL room cutaways via `cam_director.py`), **`wide/server_hero` + `wide/server_owner`** (w/ automatic **3D ruby-gold crown**) + `wide/server_mom` / `server_bully` / `server_griefer` / `server_friend_a/b/c`, bottom-left **`chatHud`**, **`crouch`** Shift-sneak beats, **`badge: "!" | "heart"`**, and automatic `up_happy.m4a` ↔ `up_sad.m4a` crossfading.

## 1. Visual & Storytelling Formula (Built on `McShort` + `cam_director.py`)
1. **Always show FACES & real props, never backs:** Stage with `cam_director.py` (`two_shot`, `face_closeup`, `reaction_closeup`, `dolly_focus`, `macro_wide`), keeping `"compose": {"see": [...]}` locked on spoken targets and validating `0 FAIL` via `python3 scripts/mccheck/mcq.py gate <slug>/short`. In IRL PC desk scenes (`irl-room` voxel set), shoot from the **front-side 3/4 view** so the monitor glow, broken/typed controls, and face read together.
2. **Expand Storytelling with SMP Chat + Contextual Minecraft UI, Signs, Crouch, and Badges:**
   - **`chatHud`** in `autokey.json` / `direction.json` — bottom-left translucent Minecraft chat messages synced to narration lines (`Sunny joined the game`, `<Kai> STOP TROLLING`, live typing `Amigos_` / `[Finn left the game]`).
   - **Contextual Minecraft UI (`raw.actionBar`, `raw.hud`, `raw.chickHud`) when the scene calls for it:** Pair chat with vanilla UI beats that heighten SMP survival stakes cleanly without lecturing — e.g., `actionBar` (`"Spawn is protected."`, `"You are out of blocks"`), `chickHud.hearts` (draining to 1 heart) / `chickHud.inventory` (empty survival hotbar except one gift/totem) / `chickHud.timer`, or `hud` counters (`BLOCKS LEFT`, `3:00 AM`). *(It always depends on the scene — use UI selectively for high-value proof or stakes!)*
   - **`badge` act (`"!"` / `"?"` / `"heart"` / `"broken"`):** Trigger red `[!]` alert above `server_owner`'s crown when discovering the clue, and `heart` during reunion!
   - **Stop Guy-1 → Guy-2 Talking-Head Cuts ([STORYTELLING-MAP.md](../../docs/retention/STORYTELLING-MAP.md)):** Every cut must advance plot, proof, UI tension, or physical reaction (**Show Don't Tell**, Muted Video Test). On tight solo frames, keep faces angled toward/near `"cam"` rather than staring sideways off-screen.
   - **`crouch` act (Players Only!):** Repeating Shift-sneak bobbing when greeting, apologizing, or uniting together (`mob == "player"` only — never apply `crouch` to non-player mobs!).
   - **Real Minecraft sets & mobs (`sets/*.voxel.json`):** Use distinct zones (`2–3 max`, depends on the scene; NEVER camp `35s+` on 1 single spot or disable/re-enable/teleport visible actors mid-shot!), `skeleton`, `zombie`, `creeper`, `villager`, animated `chests` (`open` lid keyframes), `fires` (`smoke: true`), custom `computers` IRL desk setup, oak `texts` signs, glowing lanterns, redstone lamps, and cozy dark IRL bedroom voxel sets.
3. **Dual-Track Up Audio ([`SOUND.md`](SOUND.md)):**
   - Crossfade smoothly between [`assets/music/up_happy.m4a`](../../assets/music/up_happy.m4a) (`trackFrom: 2.5`, past silent intro) and [`assets/music/up_sad.m4a`](../../assets/music/up_sad.m4a) for IRL secret & heartbreak beats (`gain: -14`), with a clean `1.0–1.5s` `"mood": "none"` pause right as `server_owner` pops `[!]`.
4. **Plain 9-Year-Old Storytelling & Patch-Render Discipline ([`REFERENCE-SCRIPTS.md`](REFERENCE-SCRIPTS.md)):**
   - Read [`REFERENCE-SCRIPTS.md`](REFERENCE-SCRIPTS.md), [`SCRIPT.md`](SCRIPT.md), [`SHOTS.md`](SHOTS.md), and [`SOUND.md`](SOUND.md) before authoring — short `So / But / And / Because` sentences (~230–280 words), zero wise-old-man prose, and story-tied `"So subscribe if you'd..., too."` ending.
5. **Server Lore 2-Panel Split Thumbnail ([`scripts/thumbnail.py`](../../scripts/thumbnail.py)):**
   - Deliver a `1080x1920` split-frame thumbnail alongside the film (top = daylight SMP misunderstanding/trap, `#000000` center bar with 2-line `white` / `red` pixel hook e.g. `BOXED / EVERYONE IN`, bottom = dark IRL secret / emotional reveal, never AI image generation).

> [!CAUTION]
> **Narration-Visual Alignment & Incremental Patch-and-Glue Alert:**
> Agents must verify every narration phrase renders literally (opening chests via `open`, placed signs centered and visible on-cue, recognizable 3D `DeskComputer` props instead of generic cubes, true 3/4 `crouch` sneak poses, and actors looking toward the thing they react to). When fixing a rendered film where only certain timestamps (e.g. `0:00–0:54`) need changes, **render only the modified frame range(s)** via `render.yml` `frames` (`0-1694,2102-2317`) and glue onto the untouched MP4 segments with [`scripts/patch_glue.py`](../../scripts/patch_glue.py) instead of slowly re-rendering the entire timeline. See [`DIRECTING.md`](../../docs/retention/DIRECTING.md).
