# Warden village — opening proof only

14 seconds at 30 fps. The catch, family and moving market cover the first four cues of the [approved script](../../../drafts/in-this-town-we-couldnt-make-a-sound/narration.md). This is a pilot, not a topic-length composition or an edited version of the snow short. The next part introduces the chest, disc and original music; do not bring the later score in to fill the quiet introduction.

The existing selected narrator recorded these four cues. `timing.json` uses the recorded phrase boundaries and estimated timings within each phrase; replace that draft timing with aligned words when building the full film. Foley is deterministic: `python src/pilots/in-this-town-we-couldnt-make-a-sound/make-foley.py`.

Review on a phone both muted and voiced: does the spoon/hand read on the first watch? Does the first wide make the Warden market clear without relying on the captions? Do the knock and the heads turning read as one cause and effect? Render via the GitHub preview workflow only (frames `0-419`).
