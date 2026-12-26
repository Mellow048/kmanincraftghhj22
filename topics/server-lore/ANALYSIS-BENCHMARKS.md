# ServerLore Viral Benchmarks — `ServerLore_reference.mp4` & `Another_Server_Lore_reference.mp4`

> **Measured baseline for `topic = "server-lore"`** (also reinforces bright high-key lighting & diegetic UI across all topics). Never copy either plot; lock the visual & emotional craft as the floor!

## 1. Exact Measured Metrics (`ffprobe` + `ffmpeg`)
| Metric | `ServerLore_reference.mp4` | `Another_Server_Lore_reference.mp4` | Old Film #4 (`ThePlayerWho...`) |
|---|---:|---:|---:|
| Resolution / Duration | `480×854`, `30fps`, `69.87s` | `480×854`, `30fps`, `68.27s` | — |
| Brightness (`LUMA_MEAN`) | **`126.7`** *(bright sunny shader!)* | **`123.1`** *(bright sunny shader!)* | `76.9` *(way too dark)* |
| Saturation (`SAT_MEAN`) | **`34.7`** | **`34.8`** | `22.5` *(35% duller)* |
| Motion Energy (`tblend YAVG`) | **`5.46`** *(continuous shader cam)* | **`4.24`** | `2.65` *(2× slower)* |

## 2. Why Both Shorts Worked (Mandatory Baseline Weapons)
1. **Warm High-Key Daylight First (`LUMA 123–127`, `SAT ~35`):** Crisp blue sky, warm oak/spruce cabins, vivid grass, soft shadows (`server-shaders`). One unmistakable **night act contrast** before snapping right back to warm bright daylight for the ending!
2. **Authentic In-World Minecraft Chat (`raw.chatHud`):** Chat isn't decoration — **chat IS the plot** (`"Mateo joined the game"`, `"<Kai> why no talk??"`, `"<Owner> Hola Mateo!"`, `"Gave 1000 Emerald"`).
3. **Overhead Speech / Reaction Bubbles (`chat_bubble()` / `raw.worldMarks`):** Short punchy tags right above heads (`"ban the bell guy!"`, `"make it STOP"`, `"i can't see my screen"`, floating **`?`** / **`5`** counter).
4. **Giant Mute-Readable World Set Pieces (`st.add_sign_ring()`):** A **concentric circle of 30+ colorful signs surrounding 1 lone player** reads from 50 blocks high with zero sound!
5. **Clean Center-Lower Pixel Captions (`y ≈ 0.575–0.60`):** Bold crisp black-outlined pixel words right in the viewer's foveal eye-line — zero bottom-third paragraph walls.
6. **Warm Callback Ending:** Lone outsider at start → warm side-by-side friendship / full welcoming circle at the bright finale (clean `Subscribed` pill only at the final beat).

## 3. Framework Support & Warnings
- Helpers (`safecraft.py` / `prefabs.py`): `st.add_sign_ring()`, `chat_bubble()`, `item_rain_burst()`, `make_giant_billboard()`, `st.add_castle_backdrop()`, `crowd_pack()`.
- `reference_gate.py`: **`SERVER_LORE_MISSING_CHAT_OR_SIGN`** warns if `>= 12`-shot `server-lore` episodes omit `raw.chatHud`, `raw.texts` signs, and `worldMarks` bubbles!
