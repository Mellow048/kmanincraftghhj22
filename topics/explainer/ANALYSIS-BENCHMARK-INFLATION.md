# Explainer Viral Benchmark — `Explainer reference` (Emerald Inflation)

> **Measured baseline for `topic = "explainer"`** — note our `server-shaders` + `explainer-clean` already look **far prettier** than this reference; match its **clarity, raining items, evolving numbers, and instant visual math** so our shader advantage dominates!

## 1. Exact Measured Metrics (`ffprobe` + `ffmpeg`)
- **Resolution / FPS / Duration:** `720×1280` (`9:16`), `30fps`, **`75.86s`**
- **Brightness (`LUMA_MEAN`):** **`108.4`**
- **Saturation (`SAT_MEAN`):** **`28.1`**
- **Motion Energy (`tblend YAVG`):** **`5.48`** *(2× higher than Film #4's `2.65`!)*

## 2. Why This Video Teaches Complex Ideas Effortlessly
1. **Explosive Item-Rain Hook (Frame 0):** Emeralds **literally raining from the sky** around Paul (`item_rain_burst("emerald", ...)`).
2. **Evolving Giant Price Boards (`make_giant_billboard()`):** Big readable wooden signs whose numbers escalate visibly (`10 ♦` → `20 ♦` → `BUILDERS COST 500 ♦` → `INFLATION` → `THE MODS` → `PAUL'S FAULT`).
3. **Physical Stacks & Ring Metaphors:** Pyramid of emeralds, floating emerald **halo ring** circling Paul, **synchronized line of workers** holding matching tools (`crowd_pack()`), emerald burst explosions!
4. **Authentic Command Toast (`raw.chatHud`):** `"Gave 1000 Emerald to @mods"` makes the cause of inflation unmistakable in 0.5s.
5. **Bold Center-Line `clean-sans` Captions (`y ≈ 0.59`):** 1 crisp word right in the middle of the frame.
6. **Floating `?` Marks & NameTags:** `Paul`, `MOD` tags + floating `?` above confused buyers.

## 3. Framework Support & Warnings
- Helpers (`safecraft.py` / `prefabs.py`): `item_rain_burst()`, `make_giant_billboard()`, `st.add_territory_grid()`, `st.add_hay_pyramid()`, `st.add_banner_tower()`, `st.add_sign_ring()`, `crowd_pack()`, `chat_bubble()`.
- `reference_gate.py`: **`EXPLAINER_MISSING_NUMBERS_OR_BOARDS`** warns if `>= 12`-shot `explainer` episodes have zero `raw.texts` / `blockProps` boards and zero concrete numbers!
