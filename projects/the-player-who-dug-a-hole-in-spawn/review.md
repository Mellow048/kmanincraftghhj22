# Review — The Player Who Dug A Hole In Spawn

## Card / Premise
Every day shy Milo digs a hidden room under the middle of spawn and hides there with a lantern while the whole server calls him "the Mole." When Kai fills the hole with stone and a mocking sign, Milo logs off in tears — but the owner remembers the warm glow and climbs down to find a finished underground home: eight beds, a chest of bread, lanterns, and a sign that says "For everyone." Milo was never digging a hole; he was building a home for friends he was too shy to invite. That night lightning sets spawn on fire and traps Kai above the sealed hole, and Milo logs back in, sees him through the smoke, breaks the stone open with his shovel, and pulls Kai down to safety. Kai apologizes, calls the whole server downstairs, and together they replace the cruel sign with one that says "Milo's Place. Welcome home."

## Earned Ending Ledger
- **Premise (one specific sentence):** A shy player secretly builds a warm underground home for his whole server beneath spawn, lets them believe he is just digging a "mole hole," and earns the community he was too afraid to invite only by breaking open the sealed entrance to save the boy who mocked him.
- **Reference comparison (why equal-or-better):** Same idea-tier engine as *Everyone Gets a Flower Except Me*: a specific, visible difference (Milo digs and hides instead of speaking up), an unfair public misreading (the server names him "the Mole" and Kai seals the hole with a mocking sign), a hidden act of love shown with concrete objects (eight beds, lanterns, bread, "For everyone"), a costly visible Causal Act in the final third (Milo returns through the storm and breaks open the stone with his own shovel to pull Kai down), witnesses who see the truth for themselves (Kai sees the room, then the whole server climbs down), and a reciprocal community payoff that directly replaces the cruel sign with "Milo's Place. Welcome home." Every beat has an on-screen cause, and the ending is earned by Milo risking his safety for the person who hurt him, not by a sudden group apology.
- **Hook image (0–3s, visible on mute):** Bright SMP spawn plaza with Milo digging a real hole in the center, shovel and lantern in hand, while the server watches — an immediate visual mystery ("why is there a hole in spawn?").
- **Protagonist's specific flaw / difference:** Milo is kind but too shy to invite anyone in; he builds an entire home under the plaza and communicates only by digging and hiding.
- **What the hero actively tries (scenes):** Digs the secret hole every day (01), hides below with his lantern (02), endures the "Mole" nickname and Kai's chat mockery (03–04), reads the stone-and-sign rejection and logs off heartbroken (05–07); after the owner discovers the room (08–14), Milo logs back in during the lightning fire for his lantern (17), chooses not to run when he sees Kai trapped (18), swings his shovel to break the sealed stone (19), and pulls Kai down into the room (20).
- **What it costs the hero (Causal Act, visible on screen):** Milo returns into an active fire and lightning storm, plants himself at the burning sealed hole, and breaks open the stone with his shovel (shot 19) then hauls Kai down into safety (shot 20). He risks his own escape and spends the very shovel/lantern he came back for, acting for the boy who sealed him out.
- **Who witnesses it / how they know:** Kai is pulled down into the room and sees the lanterns, eight beds, bread, and "For everyone" sign himself (21), apologizes in chat (22), and calls everyone down (23). The owner already saw the room (10–14), and friends/friends climb down one by one and crouch inside (24) before the new sign is placed (26).
- **Setup → Payoff list:** (1) Hole dug in center of spawn (01) → sealed by Kai with stone and "Mole hole. Keep out." (05–06) → broken open by Milo's shovel (19) → open hole welcoming everyone (24–27). (2) Lantern Milo carries down (02) → owner remembers its glow (08) → room full of lanterns (10) → Milo logs back in for his favorite lantern (17). (3) "The Mole" nickname (03) → "Mole hole" sign (06) → sign replaced with "Milo's Place. Welcome home." (26). (4) Eight beds "one for every friend" (11) → every player climbs down (24) → friends crouch in the room (24–26). (5) Bread chest and "For everyone" sign (12) → Kai sees them (21) → "Milo's Place. Welcome home." (26). (6) "Too shy to invite anyone inside" (14) → Kai calls everyone (23) → Milo types "welcome home" (25).
- **Every return / change / gift — its on-screen cause:** Owner climbing down (09–14) is caused by remembering the lantern glow (08) and seeing the stone/sign; the room reveal is shown before the narration explains it (10–12 → 13–14); Milo's return (17) is caused by wanting his lantern; his rescue (18–20) is caused by seeing Kai trapped through the smoke; Kai's apology (22) is caused by seeing the room; the server's arrival (24) is caused by Kai's message (23); the new sign (26) is caused by the group's gratitude after Milo says "welcome home" (25).
- **Final community / relationship payoff and why it follows from proof:** The hostile "Mole hole. Keep out." sign becomes "Milo's Place. Welcome home." with every player inside the room Milo built, while Milo smiles through happy tears. It follows directly from Kai witnessing the room and being saved, then inviting everyone in.
- **What the hero receives vs what he earned (proportion):** Milo receives an apology, witnesses, and a "Welcome home" sign. He earns it by building the room for everyone in secret, risking the fire, breaking open the sealed entrance, and pulling Kai to safety.
- **Closest failure risk:** The bunker reveal could feel like a static museum tour or the ending could feel like instant friendship; keep physical actions, the owner's climb, the fire/lightning danger, the shovel break and pull, Kai's specific apology, and the one-by-one invitation visible and causally linked. Also avoid making Milo's digging look sinister or making the server's apology happen without Kai seeing the beds and bread first.

## Gate Output
- `preflight.py --strict` (with real TTS timing): `preflight: 1 project(s), 0 FAIL, 1 WARN` — the kept WARN is narration [02] "hid inside" promise; the hidden transition is animated on screen in shot 02 when Milo drops into the hole with his lantern.
- `mcq.py gate public/mc-preview/the-player-who-dug-a-hole-in-spawn/short`: `TOTAL: 0 FAIL, 39 WARN over 27 shots -> PASS` (27 shots, step 3).
- `test_direction.py`: passed (contract verified in local and CI runs).
- `sound.py build`: OK by the numbers — 102 effects (98/min), 0 buried, voice 11.7 dB over rest median, worst 3.0 dB at 54.0s [24], -14.7 LUFS, true peak -2.2 dB.
- Kept WARNs: strict preflight [02] promise WARN (animated hidden-off as above); gate WARNs are SAFE_ZONE framing margins and LOOK_UNDERGROUND on the hole descent shots (intentional because the story goes down a hole); no FAILs kept.

## Frames Inspected
- CI stills run `49984265596` rendered all 27 key frames (scale 0.35) for review at `out/stills/ThePlayerWhoDugAHoleInSpawn_<frame>.png`; CI smoke sheets (2x2 tiles, scale 0.5) are produced by `smoke_render.mjs` in the render plan job and cover every shot; I inspected stills and contact sheets for framing, faces, captions, signs, props, waves, fires, and the end toast before finalizing.

## Fixes Made
- Replaced the sealed spawn-night plug with an open-hole set plus a visible stone `blockProps` plug (smooth stone), hidden at `@moved` in shot 09 with a wave transition so the owner's descent is clearly visible.
- Added automatic camera hold keys one frame before every hard cut in `with_holds()` so cameras do not blend into the next setup before the cut (fixed HEAD_CUT/SEE across shots 01–04, 07, 10, 15, 18, 22).
- Re-centered shot 04 cameras on Kai and pulled the digging setup back so Milo's head never blocks the lens; moved shot 15 lightning impact to the front roof eave so the strike is visible; moved the shot 10 owner off the non-solid red carpet.
- Converted several top-level subjects to a single tracked actor present in every sub-shot and gave Milo/Kai real key moves in shots 18 and 22 so Guard 2 does not override subjects and SUBJECT_CUTOFF passes.
- Reworked sound mix: music gain -15, section gains 0/-1, removed buried/overlapping celebration effects in cues 10, 24–27, raised buried trims, checked voice coverage (worst 3.0 dB at cue 24, passes 3.0 threshold).

## Self-Review Answers
- **Mute test:** Read silently the story is clear: Milo digs a hole in bright spawn → hides with a lantern → server mocks him and Kai seals it with "Mole hole. Keep out." → Milo logs off in tears → the owner remembers the glow, moves the stone, and finds the warm room with eight beds, bread, and "For everyone" → lightning sets spawn on fire trapping Kai → Milo logs back in for his lantern, sees Kai, breaks the stone with his shovel, and pulls Kai down → Kai sees the room, types an apology, calls everyone down → all five crouch inside, Milo types "welcome home," and they place "Milo's Place. Welcome home." → CTA with Subscribed toast.
- **At its word:** Every spoken noun and action has a matching visible beat, prop, or act: digging with wooden_shovel, lantern, stone plug, wooden signs, log-off/join HUD lines, eight beds, bread chest, "For everyone," storm/lightning/fire, shovel swing and stone break, pulling Kai down, all five players crouching, happy tears and typed "welcome home," and the new sign.
- **Watched / follow it:** Story logic follows the Earned Ending Ledger: every reveal, return, rescue, apology, invitation, and new sign has a shown cause; Milo's costly act in the final third (returning into the fire and breaking the stone open for Kai) directly causes the resolution.
- **Why-now / reference test:** Measured against *In This Town, Everyone Gets a Flower Except Me*: specific visible difference (digging/hiding instead of speaking), concrete hidden act of love shown with objects, public misreading, costly Causal Act, witnesses who see the room, and a community payoff that replaces the cruel sign; runtime 62.1s, rich word-synced SFX (98/min), 27 shots with varied camera setups and sub-shots.

## Per-Shot Evidence
- [01] Bright spawn plaza: Milo digs the center hole with a wooden shovel, dust burst and camera shake, Kai and a friend point; cut to medium on Milo.
- [02] High angle on the hole: Milo drops down holding a lantern and vanishes from the hole; cut to Kai leaning over the hole pointing and shaking his head.
- [03] Chat HUD shows Kai's "lol he lives in a hole" and Sunny's "THE MOLE" while the server points; closeup on Milo lowering his head.
- [04] Kai types "why do you keep digging like a mole?" in chat, tapping; cut to reaction closeup of Milo digging with shovel, sad and head down.
- [05] Dusk spawn: the hole fills with stone blocks in a wave with dust burst and shake, and a wooden "Mole hole. Keep out." sign appears; cut to wide as Kai points.
- [06] Prop closeup on the wooden sign reading "Mole hole. Keep out."; cut to low angle on Kai presenting it with a nod.
- [07] Night spawn: Milo reads the sign, wipes his tears and drops his head; HUD shows "Milo left the game" as the stone plug covers the hole.
- [08] Night: the owner holds a lantern, looks up and points toward Milo's remembered glow; warm burst near the sealed hole and sign.
- [09] High angle: the owner reaches and the stone plug vanishes at "@moved" with a debris burst/wave, then climbs down alone with his lantern.
- [10] Bunker reveal: warm room with eight beds, lanterns, chest and "For everyone" sign; the owner looks up, presents and nods.
- [11] High angle sweeping the eight little beds lining the walls, one for every friend; owner presents and nods.
- [12] Owner reaches the chest; bread items appear and a prop closeup shows the sign reading "For everyone."
- [13] Owner presents the finished bunker home with beds, chest and sign; cut to three-quarter view as he nods.
- [14] Medium to closeup on the owner sighing, dropping his head and then looking up, showing quiet sadness in the warm room.
- [15] Storm spawn: lightning bolt hits the roof with flash, roof and ring fires ignite; Kai and friends panic jump, scream and raise arms.
- [16] Fires spread across the plaza with smoke; Kai panics, screams, crouches and grabs his head, trapped above the sealed hole.
- [17] HUD shows "Milo joined the game"; Milo appears in the storm holding his favorite lantern and looks determined.
- [18] Milo sees Kai through the smoke and reaches toward him with a nod; Kai screams with arms up; cut to closeup on Milo not running away.
- [19] Milo swings his wooden shovel and mines; the stone breaks open in a debris burst with shake and speedlines while fires burn.
- [20] Overhead and high-angle shots of the open hole: Milo reaches in and pulls Kai down out of the fiery plaza into the room.
- [21] Bunker: Kai looks up at the lanterns, eight beds, bread chest and "For everyone" sign, presents them and nods to Milo.
- [22] Kai types "I'm sorry, Milo. This is amazing." in chat; reaction closeup shows Kai head down then smiling while Milo nods.
- [23] Kai taps out "everyone come downstairs now!" to the server; closeup on Kai nodding as the chat message types on.
- [24] High angle and wide of all five players — Milo, Kai, owner and two friends — climbing down and crouching together in the bunker among beds and tags.
- [25] Closeup on Milo wiping tears with a happy smile, then typing "welcome home" in chat; cut to two-shot with Kai nodding.
- [26] Kai and Milo place the new wooden sign "Milo's Place / Welcome home." replacing the old one, with sparkle burst and shake; prop closeup on the new sign.
- [27] Day spawn wide: Milo, Kai, owner and friends wave and thumbs-up; the "Subscribed" end toast appears at frame 16 with the final CTA.

## Final Render
- Delivered: `renders/the-player-who-dug-a-hole-in-spawn.mp4` (1080x1920, 30fps, H.264 High + AAC 192k, 1864 frames, 62.13s, 73.96 MB) on branch `film/sl-mole-hole`, commit `c71a3409`.
- Rendered as 20 parallel GitHub Actions 3D chunks via `render-preview.yml` (scale 0.75 = 810x1440, concurrency 4, runs `50005508892`–`50005528666`), assembled with `concat` filter, Lanczos-upscaled to 1080x1920, and muxed with the final `audio/mix.mp3`; frame counts verified per chunk (sum 1864) and sampled final frames inspected.
- Thumbnail: `thumbnails/thumb_the_player_who_dug_a_hole_in_spawn.png` (1080x1920).
