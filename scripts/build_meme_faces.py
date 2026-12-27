#!/usr/bin/env python3
"""Extract & clean exact pixel-accurate 128x128 villager meme face decals from New Topic Potential.mp4 reference frames.

Replaces the earlier generic clip-art redraws with the REAL hand-drawn sketchy Wojak/MS-Paint faces
visible on villagers #001, #002, #004, #005, #007, and #009 in the 30k-view long-form reference.
"""
from __future__ import annotations

import pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "faces" / "meme"

# Exact verified reference frame paths (extracted from /home/mellbot/Downloads/New Topic Potential.mp4)
FRAMES = {
    "wild": pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_ref/faces/wild_2d_faces.jpg"),
    "heart": pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_ref/faces/heart_green_nose.jpg"),
    "f130": pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_audit/more/f_130.jpg"),
    "f555": pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_audit/more/f_555.jpg"),
    "dizzy": pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_ref/faces/dizzy_star.jpg"),
    "vomit": pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_ref/faces/vomit_shock.jpg"),
}

# (output_name, source_key, crop_box (x0,y0,x1,y1), rotate_deg, edge_pad_skin)
FACE_SPECS: list[tuple[str, str, tuple[int, int, int, int], float, tuple[int, int, int]]] = [
    ("derp_bandaid", "heart", (609, 152, 695, 240), 0.0, (206, 129, 98)),
    ("wrinkle_shock", "wild", (594, 80, 698, 196), 0.0, (198, 128, 99)),
    ("wrinkle_tear", "wild", (160, 88, 260, 196), 0.0, (204, 127, 94)),
    ("melting_derp", "wild", (366, 66, 474, 196), 0.0, (203, 129, 99)),
    ("jaw_scream", "wild", (492, 102, 574, 192), 0.0, (169, 111, 88)),
    ("wojak_grimace", "f130", (510, 208, 594, 266), 0.0, (186, 121, 95)),
    ("manic_kid", "f555", (582, 260, 676, 336), 0.0, (184, 117, 89)),
    ("dizzy_grin", "dizzy", (399, 224, 449, 268), 11.0, (176, 112, 87)),
    ("blank_stare_o", "vomit", (704, 196, 766, 264), -10.0, (186, 126, 98)),
]


def _make_face_png(src_path: pathlib.Path, box: tuple[int, int, int, int], rot: float, skin: tuple[int, int, int]) -> Image.Image:
    im = Image.open(src_path).convert("RGB")
    if rot:
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        im = im.rotate(rot, resample=Image.Resampling.BICUBIC, center=(cx, cy))
    crop = im.crop(box)
    # Fit inside 128x128 villager-skin canvas preserving aspect ratio (no squashing!)
    cw, ch = crop.size
    canvas = Image.new("RGBA", (128, 128), (*skin, 255))
    scale = min(124.0 / cw, 124.0 / ch)
    nw, nh = max(1, int(round(cw * scale))), max(1, int(round(ch * scale)))
    resized = crop.resize((nw, nh), Image.Resampling.LANCZOS).convert("RGBA")
    # Soft feather mask on outer 5 px so crop blends cleanly onto skin base
    mask = Image.new("L", (nw, nh), 255)
    md = ImageDraw.Draw(mask)
    md.rectangle((0, 0, nw - 1, nh - 1), outline=0, width=2)
    mask = mask.filter(ImageFilter.GaussianBlur(2.5))
    ox, oy = (128 - nw) // 2, (128 - nh) // 2
    canvas.paste(resized, (ox, oy), mask)
    return canvas


def _clean_face(name: str, im: Image.Image) -> Image.Image:
    if name == "dizzy_grin":
        # Remove the drifting white/grey snowflake particle overlapping the right cheek of dizzy_star.jpg
        px = im.load()
        for y in range(44, 128):
            for x in range(74, 128):
                r, g, b, a = px[x, y]
                if (r > 135 and g > 125 and b > 115 and (r - b) < 38) or (r + g + b > 410):
                    px[x, y] = (176, 108, 82, 255)
        # Soften seam over the cleaned patch
        patch = im.crop((72, 44, 126, 124)).filter(ImageFilter.GaussianBlur(1.2))
        im.paste(patch, (72, 44))
    elif name == "blank_stare_o":
        # Sample exact villager cheek tone from right center to seamlessly cover rotated corners
        cx_px = im.getpixel((92, 68))[:3]
        dr = ImageDraw.Draw(im)
        dr.polygon([(0, 80), (50, 128), (0, 128)], fill=(*cx_px, 255))
        dr.polygon([(0, 0), (30, 0), (0, 56)], fill=(*cx_px, 255))
        dr.polygon([(108, 0), (128, 0), (128, 42)], fill=(*cx_px, 255))
        # Match canvas border pad to exact sampled skin
        px = im.load()
        for y in range(128):
            for x in range(128):
                if x < 6 or x > 121 or y < 3 or y > 124:
                    px[x, y] = (*cx_px, 255)
    return im


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Clear old clip-art PNGs so assets/faces/meme/ strictly matches FACE_SPECS
    keep_names = {f"{spec[0]}.png" for spec in FACE_SPECS}
    for old in OUT_DIR.glob("*.png"):
        if old.name not in keep_names:
            old.unlink()

    built: list[tuple[str, Image.Image]] = []
    for name, src_key, box, rot, skin in FACE_SPECS:
        png = _clean_face(name, _make_face_png(FRAMES[src_key], box, rot, skin))
        out_p = OUT_DIR / f"{name}.png"
        png.save(out_p, "PNG", optimize=True)
        built.append((name, png))
        print(f"Wrote {out_p.relative_to(ROOT)} ({out_p.stat().st_size} bytes)")

    # Build 3x3 visual verification contact sheet
    sheet = Image.new("RGBA", (3 * 168, 3 * 176), (26, 28, 36, 255))
    dr = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(built):
        gx, gy = (i % 3) * 168 + 20, (i // 3) * 176 + 14
        sheet.paste(im, (gx, gy), im)
        dr.rectangle((gx - 1, gy - 1, gx + 129, gy + 129), outline=(120, 120, 140, 255))
        dr.text((gx, gy + 136), name, fill=(240, 240, 255, 255))
    preview = pathlib.Path("/home/mellbot/.gemini/antigravity/brain/7bf3574c-d6ec-481a-9f33-f297659c9641/scratch/sim_audit/meme_faces_real_preview.png")
    sheet.save(preview, "PNG")
    print(f"Preview -> {preview}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
