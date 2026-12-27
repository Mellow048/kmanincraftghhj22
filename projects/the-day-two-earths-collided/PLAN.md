# Episode Plan — The Day Two Earths Collided (38-Shot Earned Build-Up Cut)

## 1. Story Snapshot
- **Slug / Topic:** `the-day-two-earths-collided` / `in-this-town`
- **Style:** Modern Manhattan-inspired **voxel city** (Minecraft = art style only: glass skyscrapers, asphalt Fifth Ave, yellow cabs, white box vans, red `BUS` lane, Central Park canopy, garage bay, park bench string lights, suburban modern house, concrete rain overpass, rooftop terrace).
- **Owner Twist (Strictly Spoiler-Free!):**
  - **Our Earth:** Mom vanished on the rainy city overpass when Toby was 7; **Dad** sets three plates beside the empty **`MOM`** chair.
  - **Earth-2 (upside-down overhead):** Dad vanished; **Mom** is alive beside mirror-Toby (**Toby-2**, twilight-blue coat) next to the empty **`DAD`** chair.
- **Exact Non-Collided Hook (`01–04`):**
  - `01` (`space-approach`): Two voxel Earths (`radius=7.5`, max box radius `8.5`) start **`22.0m` apart** (`y=+28` top, `y=-12` bottom -> gap **`23m`**!) and slowly drift to **`y=+23` & `y=-7`** (**`13m` clear dark space gap — NOT collided!**), camera dives smoothly down toward the bottom Earth.
  - `02` (`city-park`, `crane_dive`): Camera swoops straight down into lush City Park; Toby walks **straight forward** (`dot=1.00`).
  - `03–04` (`city-park`): Toby stops at the fountain, tilts straight UP; camera tilts past the skyscrapers revealing the massive second Earth far overhead.
- **Earned Last-Day Build-Up (`05–24`) — Real Goodbyes BEFORE the Roof:**
  - `05–08` (`city-avenue`): Traffic stops on Fifth Ave; cab driver **Marcus** hands spare keys to his brother **Devon**; barista **Maya** opens her cafe for warm cocoa; people quietly hug and head home.
  - `09–10` (`modern-home`): Toby walks home past hugging neighbors and decides to visit the people who mattered.
  - `11–12` (`city-garage`, **Uncle Ray**): Retired mechanic tunes Toby's spare gear (`iron_ingot` handoff!), hugs him goodbye.
  - `13–14` (`city-park-dusk`, **Maya**): String-lit park bench goodbye; Maya hands Toby a paper star (`paper` handoff!) — `"Save me a seat tomorrow."`
  - `15–16` (`modern-yard`, **Milo**): Toby's golden dog bounces joyfully across the front lawn completely oblivious to the sunset sky.
  - `17–24` (`modern-home` + `rain-overpass`): Dad sets three chairs & empty **`MOM`** chair -> stopped watch (`6:14`) -> sepia overpass flashback (7yo Toby + kneeling Dad + wet `blue_orchid`) -> Dad invites Toby up to the roof for **one final goodbye**.
- **Strict Spoiler-Free Progressive Rooftop Reveal (`25–35`):**
  - `25–26` (`skyline-roof`): Dad & Toby **sit peacefully side-by-side** on the rooftop (`mom-e2` & `toby-e2` **`hidden: True`**!).
  - `27` (`skyline-roof`): **Reveal #1 ONLY** — the upside-down **mirrored brick/concrete apartment & 3 lights** overhead (`mom-e2` & `toby-e2` STILL **`hidden: True`** — zero spoilers!).
  - `28` (`skyline-roof`): Shocked reaction closeup on Dad & Toby ONLY.
  - `29` (`skyline-roof`): **Reveal #2 ONLY** — **blue-coated boy (`toby-e2`)** stepping toward the ledge (`mom-e2` STILL **`hidden: True`**!).
  - `30` (`skyline-roof`): **Reveal #3** — **`mom-e2` enters frame right on the exact line `"was my mom"`!**
  - `31` (`skyline-roof`): **Reveal #4** — empty upside-down **`DAD`** chair beside them!
  - `32–35` (`skyline-descend`): **ACTUAL CONTINUOUS FRAME-BY-FRAME DESCENT** via animated `_animated_mirror_house_boxprop` + synced actor `keys` (`y`): `14.0→12.2` (`32`) -> `12.2→10.4` (`33`, mirrored `blue_orchid` lift!) -> `10.4→8.8` (`34`, reaching up together!) -> `8.8→7.98` (`35`, golden spark drifting across palm-width gap!).
  - `36–37`: Silent golden farewell flashes (Maya holding paper star at park bench; Marcus & Devon on Fifth Ave).
  - `38` (`space-gold`, `wait 1.6` + slow `fadeBlack`): Two Earths drift smoothly together in golden light; watch ticks to **`6:15`**.

## 2. Reference Study Ledger
- [x] `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`ANALYSIS.md`, `MAKING_A_VIDEO_THAT_IS_NOT_BORING.md`): Borrowed craft only (tight lens variety, grounded props, `expr` density, progressive lighting, consequence-only bursts). Zero plot/names/dialogue copied.
- [x] `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/` (`HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md`): Borrowed earned silence (`wait 1.6`), `in_this_town_sad.m4a` lock, feathered `eyelids`, gentle `fadeBlack` ending without Subscribe CTA.

## 3. 6-Point Baseline Scorecard
- Total: 6/6
- [x] Non-collided animated space-to-park-to-sky hook (`23m -> 13m` clear gap in `01`).
- [x] Modern voxel city style + clean human skins (`add_city_street`, `add_skyscraper`, `add_rowhouse`, `add_city_park`, `add_modern_house`, `add_city_car`).
- [x] Earned build-up with real loved-one goodbyes (Ray, Maya, Milo, Dad) BEFORE the roof.
- [x] Strictly spoiler-free 4-step rooftop reveal (`house` -> `toby-e2` -> `mom-e2` -> `DAD chair`).
- [x] Continuous frame-by-frame animated descent (`blockProps[].path` + synced actor `y` keys!).
- [x] `3/38` (`8%`) `wide` shots, 12+ presets, zero crabwalk/moonwalk, zero wide-shot spam.

## 4. 7-Step Key-Verb Action Plan
- `hook` (01, 02, 03, 04): two Earths drift closer (clear gap) -> camera dives into City Park -> Toby walks forward -> stops at fountain -> tilts head up -> skyline reveals second Earth overhead.
- `goodbye` (11, 12, 13, 14, 15, 16): Ray hands tuned gear -> hugs Toby -> Maya pours warm drinks -> hands paper star -> Milo bounces happily on front lawn -> Toby returns home.
- `reveal` (25, 26, 27, 28, 29, 30, 31): Dad & Toby sit on roof -> look up -> spot mirrored apartment -> catch breath -> spot blue-coated Toby-2 -> Mom steps into view -> empty DAD chair revealed.
- `descend` (32, 33, 34, 35, 38): mirrored house smoothly descends `14->12.2` -> descends `12.2->10.4` w/ flower lift -> descends `10.4->8.8` arms raised -> `8.8->7.98` golden spark -> twin Earths finally meet at `6:15`.

## 5. Burst Allowlist
- shot 01: subtle cosmic stardust drifting in the wide dark gap between approaching Earths (`space-approach`)
- shot 35: single golden lantern spark between reaching palms (`skyline-descend`)
- shot 38: soft golden contact glow as twin Earths finally meet before fadeBlack (`space-gold`)

## 6. Worker Queue (Use When Available — Never Stall!)
- Owner direct rebuild; laptop stays idle.

## 7. Fast-Model Double-Check Loop
- [ ] `python3 scripts/common_sense.py the-day-two-earths-collided --strict`
- [ ] `python3 scripts/preflight.py the-day-two-earths-collided --strict`
- [ ] `python3 scripts/reference_gate.py the-day-two-earths-collided --strict`
- [ ] `python3 scripts/tester.py the-day-two-earths-collided --copy --raw --build-only`

## 8. Critique Plan
- Static checks + pure-Python 9:16 projection sheet across hook gap, goodbyes, spoiler-free reveal steps, and animated descent frames + `test_direction.py` + `npm run typecheck`.

## 9. Resume State
- **Last completed:** Diagnosed exact hook planet overlap bug, rushed build-up, Shot 20 spoiler reveal, and static sky roof; rebuilt as 38-shot earned build-up w/ animated mirror-house descent.
- **Next exact command:** Build sets & autokey, run all strict gates, export HTML, visually inspect projection sheet.
- **Open fixes / blockers:** none
