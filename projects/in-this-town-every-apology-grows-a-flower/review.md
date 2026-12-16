# Review — In This Town, Every Apology Grows a Flower

**Channel:** in-this-town · 1080x1920 · 30 fps keys · 20 shots · 45.5 s voice / 44.7 s net
**Composition:** `InThisTownEveryApologyGrowsAFlower` (registered in `src/Root.tsx`)

## The story

A kid in a town where every apology grows a flower says sorry all day and ends up with
the biggest garden in town. At sunset every flower turns to ash. Her best friend finds the
ash pile, gets a huge rose for a "sorry" she does not mean, and walks away. After a night alone
she gives back a stolen paper bird without a word. A tiny white flower grows anyway.
*"In this town, sorry is a seed, not a gift."*

## Shot map

| Shots | Set | Beat |
|---|---|---|
| 01–05 | scene-day | the rule, the garden, the village loves it |
| 06 | scene-day | sunset: every flower to ash (day/night cycle + break waves) |
| 07–12 | scene-night | the ash pile, the friend, the big rose, the long look, the line, she leaves |
| 13–15 | scene-night | alone by the well; the resolve |
| 16–18 | scene-night | the paper bird at her door, silence, the tiny white flower |
| 19–20 | scene-day | the morning after; the closing wide |

## Verification (this checkout)

- `mc-validate`: 0 errors on both sets.
- `mcq gate` (in `build.py`): 0 FAIL.
- `preflight.py`: 0 FAIL, 1 WARN (`[07]`/`[16]` promise a physical change; both are animated:
  the ash is swept with a held broom, the paper bird flies from her hand to the doorstep).
- Smoke stills: all shots rendered and visually checked against `narration.md`
  (`out/smoke/in-this-town-every-apology-grows-a-flower/sheet.png`, `sheet_2.png`).
- Thumbnail: `thumbnails/thumb_in_this_town_every_apology_grows_a_flower.png` (1080x1920,
  frame 600 = the tall rose, "EVERY APOLOGY / GROWS A FLOWER" in the repo's pixel font).
- `npm run check`, `npm run typecheck`: OK.

## Not done here

- The final MP4 is **not** rendered on this machine (owner-machine rule: full Chromium renders
  go to GitHub Actions, and this box has no GPU). Dispatch `.github/workflows/render.yml`
  with the composition `InThisTownEveryApologyGrowsAFlower`.
- Sound was mixed by numbers (`-14.8 LUFS`), not heard: an agent cannot listen.
  `out/sound/in-this-town-every-apology-grows-a-flower/timeline.png` is the mix picture.

## Known framework fix

`scripts/mcshort/autokey.py` imported `director_contract` as a package sibling
(`from . import director_contract`), but it lives in `scripts/`. Fixed to a plain
`import director_contract`, which is how the other scripts already import it.
