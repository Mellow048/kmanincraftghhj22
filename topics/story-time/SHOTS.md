# StoryTime Directing & `16:9` Visual Grammar (Anti-Boredom System)

Think of **Judelow + high-craft documentary storytelling**: even while explaining a timeline, the screen **never degenerates into one character staring straight at the camera**.

---

## 1. The Anti-Monotony Alternating Pattern

Follow a strict **no-repeat visual rhythm** across consecutive shots:
1. **Voxel Reenactment Shot** (e.g., the subject at `DeskComputer`, dynamic `three_quarter` / `over_shoulder` pushing across the glowing monitor).
2. **Minecraft + `card` / `split-right` Media** (Minecraft action keeps moving on the left while a real verified photo/3–5s muted video pops in smoothly on the right!).
3. **Clean `fullscreen` Photo / Short `<=6s` Clip Cutaway** (blurred mirror-fill behind sharp subject, slow Ken Burns `1.0 -> 1.07` zoom, subtle bottom-left source pill, zero distracting HUD clutter).
4. **Diagram / Scale Minecraft Scene** (`hud` counters racing up, chest vaults stacking `emerald_block` / `gold_block`, multiple villagers reacting — then cut to a **new room/zone**!).

Never stack **3+ `fullscreen` media cutaways in a row** OR camp **4+ consecutive shots in one 10 m spot**. Preflight enforces `<= 65%` fullscreen media and blocks `7+` zone streaks!

---

## 2. Exact `ShotBuilder("story-time")` Cheat Sheet

```python
# Widescreen 16:9 composition (`1920x1080`)
sb.add_shot(
    "14",
    set_name="bedroom",
    subject="hero",
    shot="three_quarter",
    figs={"hero": {"at": [0.4, 0.0, -0.8], "facing": 170, "look": [0.4, 1.3, -2.5]}},
    acts={"hero": [{"kind": "tap", "f": 0, "len": 45, "target": [0.4, 1.0, -2.5]},
                   {"kind": "expr", "f": 10, "expr": "excited"}]},
    raw={"computers": [{"at": [0.4, 1.0, -2.5], "facing": 0, "screen": "mc"}]},
    media=[{
        "kind": "video",           # or "image"
        "src": "first_clip.mp4",   # lives in projects/<slug>/media/
        "layout": "card",          # "card" | "fullscreen" | "split-left" | "split-right"
        "pos": "top-right",        # card corner when layout="card"
        "from": 12,                # pops in cleanly at cue frame 12!
        "to": 140,                 # <= 7.0s real clip duration!
        "volume": 0,               # keep muted under narration
        "caption": "<verified date/label>",
        "label": "Early Clip (Muted Excerpt)",
    }],
)
```

---

## 3. Keep `DeskComputer` & Interiors Believable (`16:9`)
- Remove the front (`+Z`) wall on indoor sets (`Stage.add_house_interior` does this automatically!) so 16:9 wide lenses never hit front blocks (`WALL` / `CAM_SOLID`).
- For computer-gaming beats ("he loved playing Minecraft"), always stage an **indoor desk slab (`y=0..1`) + `raw.computers` + actor `facing=180` looking at `[computer.x, 1.3, computer.z]`** with `"tap"`/`"reach"` hand keys on the keyboard (`target=[computer.x, 1.0, computer.z]`)!
- Place `card` overlays on **`top-right`** or **`top-left`** (keep center-bottom `y=0.87` free for clean `clean-sans` captions!).
