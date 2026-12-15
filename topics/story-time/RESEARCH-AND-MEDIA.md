# StoryTime Online Research, Fair-Use Clips & Skin Sourcing

Before writing a single line of `narration.md` or placing a shot, collect verified primary evidence so your StoryTime video has **zero fake biography facts** and **zero YouTube copyright strikes**.

---

## 1. CLI Tools (`scripts/fetch_media.py`)

### A. Find Real Videos, Dates & First-Upload Evidence
```bash
python3 scripts/fetch_media.py search-yt "<subject> first video" --max 5
python3 scripts/fetch_media.py search-wiki "<Subject>" --limit 3
```
Record real dates, exact early titles, view counts, and documented hardships (e.g., demonetization struggles, flopped videos, long counting livestreams, algorithm milestones).

### B. Download & Inspect Verified Photos
```bash
python3 scripts/fetch_media.py image <slug> first_upload_thumb "https://i.ytimg.com/vi/<ID>/hqdefault.jpg" --label "<verified era/date> Upload"
python3 scripts/fetch_media.py image <slug> early_photo "https://..." --label "2016 Setup"
```
**Mandatory Vision Step:** Immediately call `read_file` on `projects/<slug>/media/first_upload_thumb.jpg` (etc.). Verify that:
- It actually depicts the **right person and era** (never use a recent photo for an early-era beat!).
- It is sharp, unobstructed, and free of giant TikTok/stock watermarks.

### C. Slice Copyright-Safe `<= 7.0s` Muted Video Clips (NEVER Download Full Videos!)
```bash
python3 scripts/fetch_media.py clip <slug> first_video_clip "https://www.youtube.com/watch?v=<ID>" --start 0:12 --duration 5.0 --label "<verified title/year> Clip"
```
- **Hard Engine Ceiling:** `fetch_media.py clip` rejects any duration `> 7.0s` and `preflight.py` fails the build if any `.mp4` inside `projects/<slug>/media/` exceeds `7.5s` or plays loud audio (`volume > 0.15` without `fairUseCommentary: True`).
- Use **only 2.5–6.0s silent/muted visual excerpts** under your active commentary/narration so YouTube treats it cleanly as commentary/documentary B-roll.
- **Mandatory Vision Step:** Call `read_file` on `projects/<slug>/media/first_video_clip_inspect.png` (3-frame start/mid/end sheet) to confirm the slice hits the exact visual moment you wanted!

### D. Fetch & Verify the Subject's Minecraft Skin
```bash
python3 scripts/fetch_media.py skin <subject> <SubjectName>
node skills/minecraft-story/scripts/check_skin.mjs assets/skins/wide
```
- If the person isn't a Minecraft YouTuber (or an API blocks lookup), pick or paint a matching `64x64` custom skin under `assets/skins/wide/<name>.png` (hoodie/shirt/hair colors matching their real look) and run `check_skin.mjs`!

---

## 2. Offline / Sandboxed Mode (`arena.ai` or Restricted Containers)

If outbound internet access is blocked in your runtime environment:
1. Ask the user for reference images / short source video files or download links, OR inspect user-supplied files via `read_file` and import them cleanly using `--from-file`:
   ```bash
   python3 scripts/fetch_media.py image <slug> hero_early --from-file /path/to/photo.jpg --label "Archive Photo"
   python3 scripts/fetch_media.py clip <slug> sample_clip --from-file /path/to/raw.mp4 --start 0:10 --duration 5.0 --label "Excerpt"
   ```
2. **Never invent or fake real-world screenshots.** Keep `media/` strictly truthful and lean on the creative Minecraft **"behind the scenes after stopping recording"** scenes where real footage ends!
