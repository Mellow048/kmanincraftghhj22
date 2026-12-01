# 20k-view hit archive — reference index

This archive preserves three *In This Town* films whose view outcomes were reported as 20k+. It contains source snapshots, timing data, sound sheets, shot logs, contact sheets and video links. Those files show what was made and what can be measured in the exports; they do **not** establish why the videos received those views.

## The three archived videos

| # | Film | Film ID | Runtime | Cuts / median detected shot / longest sampled still | Opening / mid / end luma | Source snapshot | Video | Per-video notes |
|---|---|---|---:|---|---|---|---|---|
| 01 | **Monster Village Part 1** | `in-this-town-monster-village` | **175.0s** | 67 (`0.38/s`) / **2.55s** / **0.5s** | **101.0 / 68.7 / 72.7** | [`source/`](01-monster-village-part-1/source/) | [`delivered MP4`](../Topics/InThisTown/reference/monster-village/in-this-town-monster-village.mp4) | [`ANALYSIS.md`](01-monster-village-part-1/ANALYSIS.md) |
| 02 | **Creeper Parents** | `in-this-town-everyone-runs-away-from-me` | **100.4s** | 48 (`0.48/s`) / **2.03s** / **0.3s** | **152.5 / 102.0 / 118.9** | [`source/`](02-creeper-parents/source/) | [`delivered MP4`](../Topics/InThisTown/reference/everyone-runs-away-from-me/in-this-town-everyone-runs-away-from-me.mp4) | [`ANALYSIS.md`](02-creeper-parents/ANALYSIS.md) |
| 03 | **Enderman Parents** | `in-this-town-i-have-never-seen-my-mums-face` | **105.6s** | 50 (`0.47/s`) / **2.03s** / **0.7s** | **121.6 / 93.0 / 86.8** | [`source/`](03-enderman-parents/source/) | [`delivered MP4`](../Topics/InThisTown/reference/never-seen-my-mums-face/in-this-town-i-have-never-seen-my-mums-face.mp4) | [`ANALYSIS.md`](03-enderman-parents/ANALYSIS.md) |

The measured export properties come from `scripts/film-metrics.py`. All three have 0.0% flat frames, 99.9–100.0% caption coverage, and 0.0–2.4% dark frames. The `hook` values in older notes refer to opening-detail metrics, not a causal “hook score.” See [`docs/FRAMEWORK-AUDIT.md`](../docs/FRAMEWORK-AUDIT.md) for the measurement definitions and limits.

Each `video.mp4` in the archive points to the canonical video in `Topics/InThisTown/reference/`; this avoids a second copy of the video blobs.

## One reading path for understanding the hits

Follow this order when investigating the three outcomes or using them to inform an *In This Town* pitch:

1. **This page** — identify the three films and their export measurements.
2. **[`docs/FRAMEWORK-AUDIT.md`](../docs/FRAMEWORK-AUDIT.md)** — distinguish visible, measured properties from what the tools cannot tell us.
3. **[`docs/WHY-THE-3-HITS-BLEW-UP.md`](../docs/WHY-THE-3-HITS-BLEW-UP.md)** — read the cross-video observations and the competing explanations as hypotheses.
4. **Each `ANALYSIS.md` linked above** — study the story-specific moments, clues, and choices in all three, not just one.
5. **Only for a concrete craft question:** open the relevant contact sheet, shot log, or source snapshot. The analysis pages link to them. You do not need to inspect every source file for every new task.

For a new *In This Town* idea, continue with the topic's `README.md`, `OWNER.md`, `outlines/README.md`, and the existing outlines before pitching. Choose an approved reference for a specific craft problem rather than copying a full hit's structure. The three-hit study does not replace the topic's production rules.

## How to interpret this small sample

- The three medians are **2.03s, 2.03s, and 2.55s**. They are measured descriptions of these edits, not proof that one cut rate caused the view counts. In particular, an older `1.4s–1.8s` target is not the measured median range of these three videos.
- Opening luma ranges from **101.0 to 152.5** in this sample. That does not establish a universal `lum >= 95` threshold or show that brightness caused distribution.
- The archive is selected because these videos were hits. It has no matched control group, matched upload-age analytics, or per-shot retention graphs. Treat similarities as creative hypotheses to test with the channel's comparable analytics, not a repeatable or guaranteed formula.
- The owner separately reports **5k–6k views** for *I Was Told to Sit*. Its existing outline and finished-film records are in the repository, but no view-count analytics record was found here. That is an owner-reported outcome, outside this three-video archive—not a repository-verified comparison.

The source snapshots, contact sheets, shot logs and historical analyses are retained so future agents can inspect the work without turning a small, selected sample into a rulebook.
