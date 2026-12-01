# In This Town, We Couldn't Make a Sound

Full vertical film, 30 fps. Render composition `in-this-town-we-couldnt-make-a-sound` in **Render short** on GitHub Actions. At the owner's explicit request this version goes straight to a complete render; the old opening study is not approval evidence.

- `narration.md` and `timing.json`: aligned voice, including an uninterrupted first statement of the record motif.
- `staging.ts`: cue-relative timings for contact, the traveling signal, the pivot, and the reprise. `scene2` through `scene6` share the bridge coordinates. The intact side crossing, the unstable approach, and the lower step are distinct routes.
- `sound.json`: the town bed, original Python-synthesized jukebox tune, and screen-timed Foley. The same short-short-long rhythm goes from Dad's hand to the record, to stone, and finally back to Dad.

Rebuild narration with `python scripts/narration.py build in-this-town-we-couldnt-make-a-sound --tempo 1.10 --gap .14 --tail 1.10 --require-alignment`, and the mix with `python scripts/sound.py build in-this-town-we-couldnt-make-a-sound`. When retiming, check the three record durations in `sound.json` against the slot, disc pull, and replay timings in the scenes.
