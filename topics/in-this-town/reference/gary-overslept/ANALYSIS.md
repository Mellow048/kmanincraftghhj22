# Hit Study: *Gary overslept* (Cheapblox — 1.1M views)

> **Video removed locally to save storage (2026-12-21).** Full transcript lives at `/home/mellbot/Downloads/tactiq-free-transcript-VrmsXiKRkg8.txt` (`VrmsXiKRkg8`). This study is a compact craft blueprint — **copy the structure and visual craft, NEVER copy the sky-dome/painter plot.**

## 1. Measured Export Properties (`159.4s`, `720×1280`, `60fps`)
- **Cuts:** `77` detected cuts (`0.48/s`), `78` shots — median **`1.80s`**, mean `2.04s`, min `0.67s`, max **`7.72s`** (intentional hold on the hole in the sky as a cloud drifts past: *"Clouds don't do that."*).
- **Brightness (Luma):** Start **`145.4`** (bright sunlit dome) · Mid **`70.6`** (night star dome) · End **`119.9`** · Only **`0.6%`** dark frames (`<35`).
- **Audio:** Integrated **`-14.0 LUFS`**, LRA `5.1 LU`, Peak `-1.2 dBFS`, **0 dead silences** (`< -32 dB` for ≥0.3s) — continuous score/ambience carries emotion.

## 2. The Interlocking Setup → Payoff Ledger (Why It Hit 1.1M)
Notice there are **zero wasted lines** — 8 early jokes return as the climax/ending:

| Plant (0:00–0:49) | Payoff (1:01–2:38) |
|---|---|
| Mondays plain blue / weekends get clouds | *"If it's the last one, it's going to be a Sunday."* (Ghibli-style clouds) |
| Marriages get pink sky | *"The first night, it went pink. And nobody was getting married."* |
| Sun is a lamp; Gary pulls it; oversleeps → all sleep | *"Gary overslept. The sun came up anyway."* (rising through the empty frame) |
| Moon is a dinner plate, always full | Holding the plate beside the real crescent moon (*"a piece was missing"*) |
| Rain = Dad dropping the bucket / *"sorry"* / no roofs | Real rain hits the same mailman, no *"sorry"*, *"what roofs are for"* → **torn painted blue sky panels used as roofs** |
| *"I do the stars. 412."* | *"410, 11, 12… **13**."* (hole in the dome) → *"I'm at 9,000."* |
| Green Club claimed the sky was green | Grass/trees outside regrew green (*"they just had the wrong half"*) |
| Dad asks *"You think that's what it looked like?"* / *"I always say yes."* | Kid asks Dad at the hole; Dad cries and tries to say yes |

## 3. Visual Craft Upgrades to Borrow
1. **Bespoke props per key noun:** Instead of flat blocks, stage unmistakable silhouettes (`visible_alarm_clock`, `visible_bucket`, `visible_paintbrush`, `visible_frame`, `visible_cake`, `visible_lamp`, `visible_plate`, `visible_swing` in `templates/reusable/props.py`).
2. **World-building depth & time-lapse proof:** Open with bright daylight clarity, vary spaces every 2–4 beats (dome scaffold → market street → roofless bath → bunker vault → sky-panel roof → swing → sunset grass), and use diegetic world signs (`DO NOT OPEN`, `IT WAS GREEN`, `WE NEED BLUE`) + counters (`+138`, `413?`, `+9,000`).
3. **POV & compositional irony:** Empty paint-bucket POV looking up at two faces; radial circle of townspeople lying on their backs; painted sun-lamp frame framing the real sunrise; scaffold turned into a tree swing.
4. **Color-coded keyword captions:** White pixel text with semantic colors (`sky`/`blue`/`rain` blue, `413?`/`sorry`/`quick` red, `Gary`/numbers gold, `green`/`roof` green, `pink`/`married` pink). Now enabled by default via `autoColor: true` on `mc-pixel` in `src/minecraft/Captions.tsx`.
5. **Subtle face acting note:** Cheapblox uses on-skin pixel blinks/tears at `1:46–1:54`. Our engine currently keeps vanilla skins by owner rule (`2026-12-17`); only re-enable if the owner explicitly opts in for `in-this-town` close-ups.

## 4. What to Check Before Calling Any Script Ready
- Do **at least 2–3** early physical props/rules visibly invert or pay off at the end? (Check `BeatFilm.setup_payoff` — enforced mechanically in `scripts/beatkit.py`!)
- Does every beat move to a distinct spot/scene instead of camping in one plaza? (Enforced by `WORLD_MONOTONY` in `scripts/beatkit.py`!)
- Are `0%` of spoken nouns missing from frame? (Enforced by `NOUN_REQUIREMENTS` + `MOTION_MISMATCH` in `scripts/beatkit.py` and `preflight.py`!)
