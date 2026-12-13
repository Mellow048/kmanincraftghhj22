#!/usr/bin/env python3
"""
thumbnail.py — Build 1080x1920 vertical YouTube Shorts thumbnails directly from the Minecraft 3D engine.

NEVER uses AI image generation. Renders captionless (`captions: []`) 1080x1920 3D still(s) via
Remotion (`--scale=1 --gl=swangle`), or reuses cached `--raw` frame PNGs for instant iteration,
and composites the repo's exact 5x7 Minecraft bitmap glyphs (`src/minecraft/pixelfont.ts`) with
crisp black outline + drop shadow + translucent Minecraft nametag pills.

Supported layouts:
  1. `full`  (In This Town / Explainer): single 9:16 3D frame + 2-line top or bottom header + optional HUD tags.
  2. `split` (Server Lore): two-panel 1080x845 horizontal split separated by a #000000 2-line title bar.

Examples:
  # Full-bleed thumbnail rendering directly from Remotion:
  python3 scripts/thumbnail.py --comp InThisTownNobodyCanTouchMe --frame 110 \
    --line1 "NOBODY CAN" --line2 "TOUCH ME" --line2-color red --tag "NO GOLD!@575,488,gold,5" \
    --out thumbnails/thumb_in_this_town_nobody_can_touch_me.png

  # Two-panel split Server Lore thumbnail from existing raw captionless frames:
  python3 scripts/thumbnail.py --layout split --top-raw raw_top.png --bot-raw raw_bot.png \
    --line1 "BOXED" --line2 "EVERYONE IN" --line2-color red \
    --out thumbnails/thumb_the_player_who_boxed_everyone_in.png
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]

# Exact 5x7 glyph table from src/minecraft/pixelfont.ts
G: dict[str, list[int]] = {
    "A": [0x7e, 0x11, 0x11, 0x11, 0x7e], "B": [0x7f, 0x49, 0x49, 0x49, 0x36], "C": [0x3e, 0x41, 0x41, 0x41, 0x22],
    "D": [0x7f, 0x41, 0x41, 0x22, 0x1c], "E": [0x7f, 0x49, 0x49, 0x49, 0x41], "F": [0x7f, 0x09, 0x09, 0x09, 0x01],
    "G": [0x3e, 0x41, 0x49, 0x49, 0x7a], "H": [0x7f, 0x08, 0x08, 0x08, 0x7f], "I": [0x41, 0x7f, 0x41],
    "J": [0x20, 0x40, 0x41, 0x3f, 0x01], "K": [0x7f, 0x08, 0x14, 0x22, 0x41], "L": [0x7f, 0x40, 0x40, 0x40, 0x40],
    "M": [0x7f, 0x02, 0x0c, 0x02, 0x7f], "N": [0x7f, 0x04, 0x08, 0x10, 0x7f], "O": [0x3e, 0x41, 0x41, 0x41, 0x3e],
    "P": [0x7f, 0x09, 0x09, 0x09, 0x06], "Q": [0x3e, 0x41, 0x51, 0x21, 0x5e], "R": [0x7f, 0x09, 0x19, 0x29, 0x46],
    "S": [0x46, 0x49, 0x49, 0x49, 0x31], "T": [0x01, 0x01, 0x7f, 0x01, 0x01], "U": [0x3f, 0x40, 0x40, 0x40, 0x3f],
    "V": [0x1f, 0x20, 0x40, 0x20, 0x1f], "W": [0x3f, 0x40, 0x38, 0x40, 0x3f], "X": [0x63, 0x14, 0x08, 0x14, 0x63],
    "Y": [0x07, 0x08, 0x70, 0x08, 0x07], "Z": [0x61, 0x51, 0x49, 0x45, 0x43],
    "0": [0x3e, 0x51, 0x49, 0x45, 0x3e], "1": [0x42, 0x7f, 0x40], "2": [0x42, 0x61, 0x51, 0x49, 0x46],
    "3": [0x21, 0x41, 0x45, 0x4b, 0x31], "4": [0x18, 0x14, 0x12, 0x7f, 0x10], "5": [0x27, 0x45, 0x45, 0x45, 0x39],
    "6": [0x3c, 0x4a, 0x49, 0x49, 0x30], "7": [0x01, 0x71, 0x09, 0x05, 0x03], "8": [0x36, 0x49, 0x49, 0x49, 0x36],
    "9": [0x06, 0x49, 0x49, 0x29, 0x1e],
    "'": [0x05, 0x03], "-": [0x08, 0x08, 0x08, 0x08], "!": [0x5f], "?": [0x02, 0x01, 0x51, 0x09, 0x06],
    ".": [0x60, 0x60], ",": [0x50, 0x30], ":": [0x36, 0x36], "+": [0x08, 0x08, 0x3e, 0x08, 0x08],
    "$": [0x24, 0x2a, 0x7f, 0x2a, 0x12], "%": [0x23, 0x13, 0x08, 0x64, 0x62],
    "/": [0x20, 0x10, 0x08, 0x04, 0x02], " ": [0x00, 0x00, 0x00],
}

COLORS = {
    "white": (255, 255, 255, 255),
    "red": (255, 82, 82, 255),
    "gold": (255, 218, 64, 255),
    "green": (85, 255, 85, 255),
    "aqua": (85, 255, 255, 255),
}


def render_pixel_text(text: str, scale: int, fill: tuple[int, int, int, int]) -> Image.Image:
    cols: list[int] = []
    for ch in text:
        g = G.get(ch.upper(), G["?"])
        if cols:
            cols.append(0)
        cols.extend(g)
    rows = [[(c >> y) & 1 for c in cols] for y in range(7)]
    w = len(cols)
    pad = 2
    im = Image.new("RGBA", ((w + pad * 2) * scale, (7 + pad * 2) * scale), (0, 0, 0, 0))
    px = im.load()

    def lit(x: int, y: int) -> bool:
        return 0 <= x < w and 0 <= y < 7 and rows[y][x] == 1

    def paint(gx: int, gy: int, color: tuple[int, int, int, int]) -> None:
        x0, y0 = (gx + pad) * scale, (gy + pad) * scale
        for dy in range(scale):
            for dx in range(scale):
                px[x0 + dx, y0 + dy] = color

    for y in range(-1, 8):
        for x in range(-1, w + 1):
            if lit(x, y):
                continue
            if any(lit(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                paint(x, y, (8, 8, 10, 255))
            elif lit(x - 1, y - 1):
                paint(x, y, (0, 0, 0, 220))
    for y in range(7):
        for x in range(w):
            if lit(x, y):
                paint(x, y, fill)
    return im


def paste_centered(canvas: Image.Image, text: str, y: int, max_w: int, pref_scale: int, color: tuple[int, int, int, int]) -> int:
    scale = pref_scale
    im = render_pixel_text(text, scale, color)
    while im.width > max_w and scale > 6:
        scale -= 1
        im = render_pixel_text(text, scale, color)
    canvas.alpha_composite(im, ((canvas.width - im.width) // 2, y))
    return im.height


def draw_nametag(canvas: Image.Image, text: str, cx: int, cy: int, scale: int, color: tuple[int, int, int, int]) -> None:
    txt_im = render_pixel_text(text, scale, color)
    px, py = 20, 12
    bw, bh = txt_im.width + px * 2, txt_im.height + py * 2
    tag = Image.new("RGBA", (bw, bh), (0, 0, 0, 155))
    tag.alpha_composite(txt_im, (px, py))
    canvas.alpha_composite(tag, (cx - bw // 2, cy - bh // 2))


def add_scrim(canvas: Image.Image, side: str, h: int = 500, max_alpha: int = 165) -> None:
    scrim = Image.new("RGBA", (canvas.width, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(scrim)
    for y in range(h):
        k = (1.0 - y / h) ** 1.4 if side == "top" else (y / h) ** 1.2
        draw.line([(0, y), (canvas.width, y)], fill=(8, 10, 14, int(max_alpha * k)))
    canvas.alpha_composite(scrim, (0, 0 if side == "top" else canvas.height - h))


def cover_crop(im: Image.Image, tw: int, th: int, focus_y: float = 0.58) -> Image.Image:
    s = max(tw / im.width, th / im.height)
    rw, rh = round(im.width * s), round(im.height * s)
    resized = im.resize((rw, rh), Image.Resampling.LANCZOS)
    x0 = (rw - tw) // 2
    y0 = max(0, min(rh - th, round((rh - th) * focus_y)))
    return resized.crop((x0, y0, x0 + tw, y0 + th))


def render_still(comp: str, frame: int, out_png: Path) -> Path:
    cmd = [
        "nice", "-n", "15", "ionice", "-c3",
        "npx", "remotion", "still", "src/index.ts", comp, str(out_png),
        f"--frame={frame}", "--scale=1", "--gl=swangle", "--concurrency=1",
        "--props", json.dumps({"captions": []}),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    return out_png


def parse_tag(spec: str) -> tuple[str, int, int, tuple[int, int, int, int], int]:
    # TEXT@x,y,color,scale
    text, rest = spec.rsplit("@", 1)
    parts = [p.strip() for p in rest.split(",")]
    x, y = int(parts[0]), int(parts[1])
    color = COLORS.get(parts[2], COLORS["white"]) if len(parts) > 2 else COLORS["white"]
    scale = int(parts[3]) if len(parts) > 3 else 5
    return text, x, y, color, scale


def main() -> int:
    ap = argparse.ArgumentParser(description="Build 1080x1920 Minecraft thumbnails without AI image generation.")
    ap.add_argument("--layout", choices=("full", "split"), default="full")
    ap.add_argument("--comp", default=None, help="Remotion composition id (required when rendering frames)")
    ap.add_argument("--frame", type=int, default=None, help="Frame index for full layout render")
    ap.add_argument("--raw", type=Path, default=None, help="Pre-rendered 1080x1920 captionless frame PNG (full layout)")
    ap.add_argument("--top-frame", type=int, default=None, help="Top panel frame index (split layout)")
    ap.add_argument("--bot-frame", type=int, default=None, help="Bottom panel frame index (split layout)")
    ap.add_argument("--top-raw", type=Path, default=None, help="Pre-rendered top frame PNG (split layout)")
    ap.add_argument("--bot-raw", type=Path, default=None, help="Pre-rendered bottom frame PNG (split layout)")
    ap.add_argument("--top-focus", type=float, default=0.58)
    ap.add_argument("--bot-focus", type=float, default=0.62)
    ap.add_argument("--bot-crop-bottom", type=float, default=1.0, help="Trim bottom fraction of bottom split source (e.g. 0.90)")
    ap.add_argument("--line1", required=True, help="Header line 1 (e.g. NOBODY CAN)")
    ap.add_argument("--line2", default="", help="Header line 2 (e.g. TOUCH ME)")
    ap.add_argument("--line1-color", choices=tuple(COLORS), default="white")
    ap.add_argument("--line2-color", choices=tuple(COLORS), default="red")
    ap.add_argument("--scale1", type=int, default=15)
    ap.add_argument("--scale2", type=int, default=19)
    ap.add_argument("--pos", choices=("top", "bottom"), default="top", help="Text zone for full layout")
    ap.add_argument("--tag", action="append", default=[], help="Optional HUD pill as 'TEXT@x,y,color,scale'")
    ap.add_argument("--out", type=Path, required=True, help="Output PNG path")
    args = ap.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        if args.layout == "full":
            raw_path = args.raw or render_still(args.comp, args.frame, td / "raw.png")
            canvas = Image.open(raw_path).convert("RGBA")
            is_land = canvas.width > canvas.height
            target_sz = (1920, 1080) if is_land else (1080, 1920)
            if canvas.size != target_sz:
                canvas = canvas.resize(target_sz, Image.Resampling.LANCZOS)
            max_w = canvas.width - 140
            y0 = 40 if args.pos == "top" else (canvas.height - (340 if is_land else 540))
            scrim_h = (320 if args.pos == "top" else 400) if is_land else (500 if args.pos == "top" else 580)
            add_scrim(canvas, args.pos, scrim_h, 165 if args.pos == "top" else 195)
            s1 = min(args.scale1, 13) if is_land else args.scale1
            s2 = min(args.scale2, 16) if is_land else args.scale2
            h1 = paste_centered(canvas, args.line1, y0, max_w, s1, COLORS[args.line1_color])
            if args.line2:
                paste_centered(canvas, args.line2, y0 + h1 + 12, max_w, s2, COLORS[args.line2_color])
        else:
            top_path = args.top_raw or render_still(args.comp, args.top_frame, td / "top.png")
            bot_path = args.bot_raw or render_still(args.comp, args.bot_frame, td / "bot.png")
            top_im = Image.open(top_path).convert("RGBA")
            bot_im = Image.open(bot_path).convert("RGBA")
            if args.bot_crop_bottom < 1.0:
                bot_im = bot_im.crop((0, 0, bot_im.width, int(bot_im.height * args.bot_crop_bottom)))
            canvas = Image.new("RGBA", (1080, 1920), (0, 0, 0, 255))
            canvas.paste(cover_crop(top_im, 1080, 845, args.top_focus), (0, 0))
            canvas.paste(cover_crop(bot_im, 1080, 845, args.bot_focus), (0, 1075))
            ImageDraw.Draw(canvas).rectangle([(0, 840), (1080, 1080)], fill=(0, 0, 0, 255))
            h1 = paste_centered(canvas, args.line1, 858, 960, args.scale1, COLORS[args.line1_color])
            if args.line2:
                paste_centered(canvas, args.line2, 858 + h1 + 10, 980, args.scale2, COLORS[args.line2_color])

        for spec in args.tag:
            txt, tx, ty, col, sc = parse_tag(spec)
            draw_nametag(canvas, txt, tx, ty, sc, col)

        args.out.parent.mkdir(parents=True, exist_ok=True)
        canvas.convert("RGB").save(args.out, quality=95)
        print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
