# Directing & Camera Playbook (`SHOTS.md`)

> Combines **wholesome SMP storytelling density (3D nametags, bottom-left `chatHud`, `crouch` & `[!]`/`heart` badges, IRL cutaways)** with our framework's **BSL-style `"server-shaders"` + target-locked continuous `cam_director.py` camera** ([`CAMERA-CHOREOGRAPHY.md`](../../docs/retention/CAMERA-CHOREOGRAPHY.md), [`VIRAL-DIRECTION-MANUAL.md`](../../docs/retention/VIRAL-DIRECTION-MANUAL.md)).

**NEVER fall into static slideshows or 1-inch stiff nudges.** Every cut must earn attention like our best approved shorts while maintaining clear phone-size framing. Reference views are not a production guarantee.

---

## 1. Visual Rules That Keep Viewers Locked

1. **Frame-0 Proof Inside 8m (NEVER > 11m Empty Wide):** Open tightly (`dist: 3.4–6.5`) on the hook object + character + timestamp/counter (`Clock3AM` flashing `3:00 AM`, or an open chest in night torchlight).
2. **Every Actor Has Real Physical Motion (`>= 1.0m` or dynamic gesture):**
   - Walking players translate continuously (`lerpVec3` + `animDistance={walk * step}` + subtle head glances with `lookAt`).
   - Reactions happen ON the exact spoken word (`const popWord = wordAt("2.mock", "laughed");`, popping `<Badge kind="!" />`, opening chest lid, flipping lamps cyan/gold).
   - Never freeze actors in idle when the script describes action (pouring lava, sneaking, dropping chests, crafting redstone).
3. **Zero Empty Stone-Wall Backgrounds:**
   - Behind every character sits either **live Minecraft depth** (cottages, lanterns, trees, town plaza, Deep Dark pillars, other players reacting behind them) OR a dressed **IRL set** (`DeskSetup` with dual monitors & glowing keyboard, `HospitalCorridor` with lockers/beds, `ClassroomRoom` with desks & chalkboard).
   - Never stand actors flat against bare gray stone walls (`Mansion/Rich` must look rich; `Deep Dark` must pulse with cyan Sculk tendrils; `IRL Bedroom` needs glowing monitor, bed, lamp, poster).

---

## 2. Smooth `inOutSine` Camera Choreography

All `cam.*` builders in `src/engine/cam.ts` default to smooth **`inOutSine`** easing. Vary camera types continuously across cuts — **never put two identical angles back-to-back**:

- **Opening Hook (`cam.push` or `cam.orbit`):** Start medium-tight (`dist: 4.4 -> 3.0`, `yaw: -16 -> 12`) onto the weird event + player + floating counter/timestamp.
- **Public Shaming (`cam.crane`):** Start behind a shoulder if it helps reveal the crowd, then show the hurt player’s face. Use the actual action or a chat message as proof, never a scoreboard.
- **IRL Cutaway Transition (`cam.push` -> desk/hallway):** Hard cut across zones (`zone: "irl"`) pushing softly (`dist: 3.6 -> 2.4`) onto the real-world screen or crying character (`TearDrops`) under warm desk lamp light vs cool hospital fluorescents.
- **Cruel Sabotage (`cam.whip` / low tight `cam.push`):** Quick lateral swing or tight insert on the chest catching fire / lava pit / creeper sneaking up right behind the player!
- **Community Rally Montage (`cam.truck` + `cut:`):** Track laterally along 6–12 players sprinting down the torchlit path (`dist: 5.5`, lateral travel `>= 2.2m`) cutting every `1.1–1.6s` to mining Deep Dark Sculk, laying Redstone Dust lines, and filling chests!
- **Payoff Reveal (`cam.orbit`):** Sweeping 30–40° hero orbit (`dist: 4.6 -> 3.2`) as dark cottage walls burst into golden `RedstoneLamp` glow + cyan Sculk rings + swirling `FloatingHeart` particles.

---

## 3. Clean 3D UI Layering (Zero HTML Overlays)

Use `shot.hud` for crisp viewer-facing chat or timers. For diegetic signs and props, keep the following legible inside the scene:
- **Above Heads:** `<ServerPlayer nameTag="Anna" badge={hit ? "!" : undefined} />` — stays crisp at ~`2.25m` above feet with `nameTagYaw` angled toward the camera!
- **Bottom/Side Chat:** `<ServerChatBox lines={...} position={...} />` placed in world space or offset cleanly in the upper 55% so it **NEVER collides with bottom captions (`y: 0.67`)**.
- **In-World Readables:** `<Clock3AM time="3:00 AM" />` or a sign, if physically present in the world.

> [!CAUTION]
> **Narration-to-Visual Alignment & Incremental Patch-Render Alert:**
> Before finishing any Server Lore film, audit a `2s`/`1fps` contact grid of your rendered MP4 against `plan.json` narration lines:
> - *"opened a chest"* must animate `ChestSpec.open` (`chests: [{"at": ..., "open": [...]}]`).
> - *"put a sign"* must place/center the sign clearly at an early `appear` frame (`no invisible wait`), visible for the full beat.
> - *"crouch"* must frame the new `30°` Shift-sneak torso lean in 3/4 view (`not vertical flat`).
> - Custom props like IRL gaming PCs/keyboards must use recognizable 3D components (`DeskComputer`), never generic black/glowing blocks.
> - When fixing localized timestamps (e.g. `0:00–0:54` while `"The owner froze"` -> end is already great), **render ONLY the changed frame range(s)** via `render.yml` `frames` input (`0-1694,2102-2317`) and splice onto untouched MP4 segments with [`scripts/patch_glue.py`](../../scripts/patch_glue.py). See [`DIRECTING.md`](../../docs/retention/DIRECTING.md).
