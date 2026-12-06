#!/usr/bin/env python3
"""
build_skins.py — Generate crisp 64x64 Minecraft Java skin PNGs for our signature
channel leads (Explainer, ServerLore, InThisTown, MonsterVillage) in assets/skins/wide/
and sync them into mc-assets/custom/skins/wide/.

Side characters intentionally use Mojang's extracted vanilla villager, player, and mob
textures from the minecraft-story skill.
"""
from __future__ import annotations

import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT_WIDE = ROOT / "assets" / "skins" / "wide"
MC_CUSTOM_WIDE = ROOT / "mc-assets" / "custom" / "skins" / "wide"


def rgba(hex_s: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_s.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def mix(c1: tuple[int, int, int, int], c2: tuple[int, int, int, int], t: float) -> tuple[int, int, int, int]:
    return tuple(int(round(a * (1 - t) + b * t)) for a, b in zip(c1, c2))  # type: ignore[return-value]


def shade(hex_s: str, k: float) -> tuple[int, int, int, int]:
    c = rgba(hex_s)
    if k >= 0:
        return mix(c, (255, 255, 255, 255), k)
    return mix(c, (0, 0, 0, 255), -k)


class SkinCanvas:
    def __init__(self, seed: int = 1):
        self.im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        self.px = self.im.load()
        self.seed = seed

    def rect(self, x: int, y: int, w: int, h: int, col: tuple[int, int, int, int]):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.px[xx, yy] = col

    def dot(self, x: int, y: int, col: tuple[int, int, int, int]):
        self.px[x, y] = col

    def noise_val(self, x: int, y: int) -> int:
        return ((x * 73 + y * 139 + self.seed * 37) & 255)

    def box_uv(self, u: int, v: int, w: int, h: int, d: int, base: str, texture: bool = True):
        """Fill all 6 faces of a Minecraft skin box with directional shading and subtle textile grain."""
        c_front = rgba(base)
        c_top = shade(base, 0.10)
        c_side = shade(base, -0.08)
        c_back = shade(base, -0.13)
        c_bot = shade(base, -0.20)
        self.rect(u + d, v, w, d, c_top)                    # top
        self.rect(u + d + w, v, w, d, c_bot)                # bottom
        self.rect(u, v + d, d, h, c_side)                   # right
        self.rect(u + d, v + d, w, h, c_front)              # front
        self.rect(u + d + w, v + d, d, h, c_side)           # left
        self.rect(u + d + w + d, v + d, w, h, c_back)       # back

        if not texture:
            return
        for yy in range(v + d, v + d + h):
            for xx in range(u, u + 2 * d + 2 * w):
                cur = self.px[xx, yy]
                nv = self.noise_val(xx, yy) % 11
                if nv == 0:
                    self.px[xx, yy] = mix(cur, (0, 0, 0, 255), 0.08)
                elif nv == 5:
                    self.px[xx, yy] = mix(cur, (255, 255, 255, 255), 0.05)

    def paint_head(self, skin_hex: str, hair_hex: str, iris_hex: str, hair_style: str = "fluffy"):
        c_skin = rgba(skin_hex)
        c_skin_sh = shade(skin_hex, -0.09)
        c_skin_nose = shade(skin_hex, -0.14)
        c_hair = rgba(hair_hex)
        c_hair_hi = shade(hair_hex, 0.14)
        c_hair_sh = shade(hair_hex, -0.18)

        # Keep base face clean & warm so skin dominates and features read crisply
        self.box_uv(0, 0, 8, 8, 8, skin_hex, texture=False)
        # Subtle cheek & jaw shading around lower corners
        self.dot(8, 14, c_skin_sh); self.dot(15, 14, c_skin_sh)
        self.dot(8, 15, c_skin_sh); self.dot(15, 15, c_skin_sh)

        # Textured hair cap top (8..15, 0..7) + back (24..31, 8..15)
        for yy in range(0, 8):
            for xx in range(8, 16):
                nv = self.noise_val(xx, yy) % 4
                self.dot(xx, yy, c_hair_hi if nv == 0 else (c_hair_sh if nv == 3 else c_hair))
        for yy in range(8, 16):
            for xx in range(24, 32):
                nv = self.noise_val(xx, yy) % 4
                self.dot(xx, yy, c_hair_sh if nv == 0 else (c_hair_hi if nv == 2 else c_hair))

        # Side hair (burns + temple cover)
        for sx in (0, 16):
            for yy in range(8, 12):
                for xx in range(sx, sx + 8):
                    self.dot(xx, yy, c_hair_sh if (xx + yy) % 3 == 0 else c_hair)
            if sx == 0:
                self.rect(0, 12, 3, 2, c_hair); self.rect(3, 11, 2, 1, c_hair_sh)
            else:
                self.rect(21, 12, 3, 2, c_hair); self.rect(19, 11, 2, 1, c_hair_sh)

        # Front face bangs (row y=8, textured row y=9, temple tips y=10)
        for xx in range(8, 16):
            self.dot(xx, 8, c_hair_sh if xx in (8, 15) else c_hair)
        if hair_style == "swept":
            for xx in (8, 9, 10, 11, 12, 14, 15):
                self.dot(xx, 9, c_hair_hi if xx in (10, 11) else c_hair)
            self.dot(8, 10, c_hair); self.dot(15, 10, c_hair)
        elif hair_style == "fluffy":
            for xx in (8, 9, 12, 13, 15):
                self.dot(xx, 9, c_hair_sh if xx in (8, 15) else c_hair)
            self.dot(8, 10, c_hair); self.dot(15, 10, c_hair)
        else:
            for xx in (8, 9, 14, 15):
                self.dot(xx, 9, c_hair)
            self.dot(8, 10, c_hair); self.dot(15, 10, c_hair)

        # Authentic 1px-tall Java Minecraft eyes on row y=12!
        c_white = (250, 250, 252, 255)
        c_iris = rgba(iris_hex)
        # Viewer left eye: x=9 sclera, x=10 iris | Viewer right eye: x=13 iris, x=14 sclera
        self.dot(9, 12, c_white)
        self.dot(10, 12, c_iris)
        self.dot(13, 12, c_iris)
        self.dot(14, 12, c_white)

        # Expressive brows on row y=11 (matches hair tone slightly darkened)
        self.rect(9, 11, 2, 1, c_hair_sh)
        self.rect(13, 11, 2, 1, c_hair_sh)
        # Subtle nose at y=13 and gentle warm smile at y=14
        self.rect(11, 13, 2, 1, c_skin_nose)
        self.rect(11, 14, 2, 1, shade(skin_hex, -0.22))
        self.dot(10, 14, c_skin_sh); self.dot(13, 14, c_skin_sh)

        # Outer Hair Layer (hat UV 32,0) for 3D depth (hairLayer)
        for yy in range(0, 8):
            for xx in range(40, 48):
                if (xx + yy) % 2 == 0 or yy in (0, 7):
                    self.dot(xx, yy, c_hair_hi)
        # Bangs + temples on front hat layer
        self.rect(40, 8, 8, 2, c_hair_hi)
        self.dot(40, 10, c_hair); self.dot(41, 10, c_hair_hi)
        if hair_style == "swept":
            self.dot(42, 10, c_hair_hi); self.dot(43, 10, c_hair)
        else:
            self.dot(44, 10, c_hair_hi)
        self.dot(47, 10, c_hair)
        # Side & back outer hair
        self.rect(32, 8, 8, 2, c_hair)
        self.rect(32, 10, 3, 2, c_hair)
        self.rect(48, 8, 8, 2, c_hair)
        self.rect(53, 10, 3, 2, c_hair)
        self.rect(56, 8, 8, 6, c_hair)

    def paint_classic_smile_head(self, skin_hex: str, hair_hex: str):
        """Classic InThisTown flat brown hair + wide eyes + open smiley face (matches owner's classic shirt lead)."""
        c_hair = rgba(hair_hex)
        c_hair_hi = shade(hair_hex, 0.12)
        c_hair_sh = shade(hair_hex, -0.15)
        self.box_uv(0, 0, 8, 8, 8, skin_hex, texture=False)
        # Clean flat top + back + sideburn cap
        for yy in range(0, 8):
            for xx in range(8, 16):
                nv = self.noise_val(xx, yy) % 4
                self.dot(xx, yy, c_hair_hi if nv == 0 else (c_hair_sh if nv == 3 else c_hair))
        for yy in range(8, 16):
            for xx in range(24, 32):
                nv = self.noise_val(xx, yy) % 4
                self.dot(xx, yy, c_hair_sh if nv == 0 else c_hair)
        for sx in (0, 16):
            for yy in range(8, 10):
                for xx in range(sx, sx + 8):
                    self.dot(xx, yy, c_hair)
        self.rect(0, 10, 3, 5, c_hair)
        self.rect(21, 10, 3, 5, c_hair)
        # Front bangs (rows y=8..9)
        self.rect(8, 8, 8, 2, c_hair)
        self.dot(8, 10, c_hair_sh); self.dot(15, 10, c_hair_sh)
        # Classic wide eyes on row y=11 (outer white, inner dark pupil)
        c_white = (252, 252, 252, 255)
        c_dark = (24, 20, 18, 255)
        self.dot(9, 11, c_white); self.dot(10, 11, c_dark)
        self.dot(13, 11, c_dark); self.dot(14, 11, c_white)
        # Wide classic open smile (:D flat top row y=13, 2px center y=14)
        self.rect(10, 13, 4, 1, c_dark)
        self.rect(11, 14, 2, 1, c_dark)

    def paint_glasses(self, frame_hex: str = "#1c222b"):
        """Paint slim temple arms on side hat UVs while leaving front eye UVs clear so 3D small glasses + expr eyes read cleanly."""
        cf = rgba(frame_hex)
        # Slim wire temple arms along left & right side hat regions (keeps front eyes completely clean for 3D spectacles + expr overlay)
        self.rect(32, 11, 8, 1, cf)
        self.rect(48, 11, 8, 1, cf)

    def paint_crown_band(self):
        """Draw Server Owner gold crown band + front ruby gem on hat top/front border."""
        cg = rgba("#ffd54f")
        cg_hi = rgba("#fff090")
        cg_sh = rgba("#d4a020")
        cr = rgba("#e53935")
        self.rect(40, 9, 8, 2, cg)
        for x in (40, 42, 43, 45, 47):
            self.dot(x, 8, cg_hi)
        self.rect(43, 9, 2, 1, cr)
        self.rect(32, 9, 8, 2, cg_sh)
        self.rect(48, 9, 8, 2, cg_sh)
        self.rect(56, 9, 8, 2, cg)
        for x in (32, 35, 38, 49, 52, 55, 57, 60, 62):
            self.dot(x, 8, cg_hi)

    def paint_outfit(
        self,
        skin_hex: str,
        torso_hex: str,
        arms_hex: str,
        legs_hex: str,
        shoes_hex: str,
        shirt_v_hex: str | None = None,
        tie_hex: str | None = None,
        tie_clip_hex: str | None = None,
        satchel_hex: str | None = None,
        buckle_hex: str | None = None,
        belt_hex: str | None = "#1e2028",
        hoodie_strings: str | None = None,
    ):
        self.box_uv(16, 16, 8, 12, 4, torso_hex)

        if shirt_v_hex:
            cs = rgba(shirt_v_hex)
            self.rect(22, 20, 4, 2, cs)
            self.rect(23, 22, 2, 4, cs)

        if tie_hex:
            ct = rgba(tie_hex)
            self.rect(23, 20, 2, 1, shade(tie_hex, -0.15))
            self.rect(23, 21, 2, 6, ct)
            self.dot(23, 27, ct); self.dot(24, 27, ct)
            if tie_clip_hex:
                self.rect(23, 24, 2, 1, rgba(tie_clip_hex))

        if hoodie_strings:
            ch = rgba(hoodie_strings)
            self.rect(22, 20, 1, 4, ch)
            self.rect(25, 20, 1, 4, ch)
            c_sh = shade(torso_hex, -0.22)
            self.rect(21, 43, 6, 3, shade(torso_hex, -0.10))
            self.rect(21, 43, 6, 1, c_sh)

        if tie_clip_hex and not satchel_hex:
            self.dot(21, 40, rgba(tie_clip_hex))

        if belt_hex:
            cb = rgba(belt_hex)
            self.rect(20, 30, 8, 1, cb)
            self.rect(32, 30, 8, 1, cb)
            self.rect(16, 30, 4, 1, cb)
            self.rect(28, 30, 4, 1, cb)
            if buckle_hex or tie_clip_hex:
                self.rect(23, 30, 2, 1, rgba(buckle_hex or tie_clip_hex or "#ecc034"))

        if satchel_hex:
            cst = rgba(satchel_hex)
            cst_hi = shade(satchel_hex, 0.14)
            for i in range(8):
                yy = 36 + i + 1
                xx = 26 - i
                if 20 <= xx <= 27 and 36 <= yy <= 47:
                    self.dot(xx, yy, cst)
                    if xx + 1 <= 27:
                        self.dot(xx + 1, yy, cst_hi)
            if buckle_hex:
                self.rect(20, 43, 2, 2, rgba(buckle_hex))
            for i in range(8):
                yy = 36 + i + 1
                xx = 32 + i
                if 32 <= xx <= 39 and 36 <= yy <= 47:
                    self.dot(xx, yy, cst)
            self.rect(16, 43, 4, 4, cst)
            self.rect(16, 43, 4, 1, cst_hi)

        self.box_uv(40, 16, 4, 12, 4, arms_hex)
        self.box_uv(32, 48, 4, 12, 4, arms_hex)
        c_hand = rgba(skin_hex)
        c_hand_sh = shade(skin_hex, -0.10)
        self.rect(40, 30, 16, 2, c_hand)
        self.rect(48, 16, 4, 4, c_hand_sh)
        self.rect(32, 62, 16, 2, c_hand)
        self.rect(40, 48, 4, 4, c_hand_sh)
        c_cuff = shade(arms_hex, -0.22)
        self.rect(40, 29, 16, 1, c_cuff)
        self.rect(32, 61, 16, 1, c_cuff)

        self.box_uv(0, 16, 4, 12, 4, legs_hex)
        self.box_uv(16, 48, 4, 12, 4, legs_hex)
        c_shoe = rgba(shoes_hex)
        c_sole = shade(shoes_hex, -0.22)
        self.rect(0, 29, 16, 2, c_shoe)
        self.rect(0, 31, 16, 1, c_sole)
        self.rect(8, 16, 4, 4, c_sole)
        self.rect(16, 61, 16, 2, c_shoe)
        self.rect(16, 63, 16, 1, c_sole)
        self.rect(24, 48, 4, 4, c_sole)


def build_all():
    OUT_WIDE.mkdir(parents=True, exist_ok=True)
    specs = []

    # 1. Felint (Explainer Lead 1 — Leo / Felint)
    s = SkinCanvas(1)
    s.paint_head("#efc29f", "#7a361a", "#3d2414", hair_style="fluffy")
    s.paint_glasses("#1c222b")
    s.paint_outfit(
        skin_hex="#efc29f", torso_hex="#c85537", arms_hex="#b5482c", legs_hex="#333f52",
        shoes_hex="#ebe4d3", shirt_v_hex="#f0e8d6", satchel_hex="#5e3a20", buckle_hex="#e0b238",
        belt_hex="#3d291a",
    )
    specs.append(("felint", s))

    # 2. Sterling (Explainer Lead 2 — EliteLead / Pres)
    s = SkinCanvas(2)
    s.paint_head("#f3d4bb", "#dcc278", "#2b4a78", hair_style="swept")
    s.paint_outfit(
        skin_hex="#f3d4bb", torso_hex="#18274d", arms_hex="#18274d", legs_hex="#101624",
        shoes_hex="#151720", shirt_v_hex="#f4f2ec", tie_hex="#b82424", tie_clip_hex="#ecc034",
        belt_hex="#12141c", buckle_hex="#ecc034",
    )
    specs.append(("sterling", s))

    # 3. ServerLore Hero
    s = SkinCanvas(3)
    s.paint_head("#efd0b2", "#5a3820", "#2f445c", hair_style="fluffy")
    s.paint_outfit(
        skin_hex="#efd0b2", torso_hex="#3d6e9c", arms_hex="#345e86", legs_hex="#2f3848",
        shoes_hex="#e8e3d6", hoodie_strings="#dfe8f2", belt_hex="#232a36",
    )
    specs.append(("server_hero", s))

    # 4. ServerLore Owner (Crimson coat, gold tie & crown band)
    s = SkinCanvas(4)
    s.paint_head("#e9be96", "#242228", "#4d2f18", hair_style="swept")
    s.paint_crown_band()
    s.paint_outfit(
        skin_hex="#e9be96", torso_hex="#9e2428", arms_hex="#8a1e22", legs_hex="#232530",
        shoes_hex="#f0c84a", shirt_v_hex="#f6f2e8", tie_hex="#ffd54f", tie_clip_hex="#ffd54f",
        belt_hex="#1b1c24", buckle_hex="#ffd54f",
    )
    specs.append(("server_owner", s))

    # 5. InThisTown Kid (Amber/Orange hoodie + denim jeans)
    s = SkinCanvas(5)
    s.paint_head("#e2ae86", "#3b2618", "#2d4c2b", hair_style="fluffy")
    s.paint_outfit(
        skin_hex="#e2ae86", torso_hex="#e67e22", arms_hex="#d97118", legs_hex="#334d8a",
        shoes_hex="#e8e3d8", hoodie_strings="#fff2e2", belt_hex="#263866",
    )
    specs.append(("itt_kid", s))

    # 6. Monster Village Classic Yellow Hero
    s = SkinCanvas(6)
    s.paint_head("#dba47c", "#3a2415", "#29487d", hair_style="classic")
    s.paint_outfit(
        skin_hex="#dba47c", torso_hex="#f2b705", arms_hex="#e0a800", legs_hex="#3b3fa0",
        shoes_hex="#eae4d3", hoodie_strings="#fff8d6", belt_hex="#2c2f7a",
    )
    specs.append(("mv_hero", s))

    # 7. InThisTown Classic Red-Shirt Hero (owner's screenshot character with red shirt)
    s = SkinCanvas(7)
    s.paint_classic_smile_head("#efc79e", "#633517")
    s.paint_outfit(
        skin_hex="#efc79e", torso_hex="#d62424", arms_hex="#c92020", legs_hex="#2e54b8",
        shoes_hex="#244294",
    )
    specs.append(("itt_red", s))

    # 8-10. Explainer Secondary Citizens (from legacy Topics/Explainer/cast.tsx)
    s = SkinCanvas(8)
    s.paint_head("#d9a47c", "#211d1a", "#2f3d4c", hair_style="classic")
    s.paint_outfit(
        skin_hex="#d9a47c", torso_hex="#2b7a78", arms_hex="#236361", legs_hex="#2c3340",
        shoes_hex="#ebe4d3", hoodie_strings="#e5efed", belt_hex="#1c222b",
    )
    specs.append(("explainer_sam", s))

    s = SkinCanvas(9)
    s.paint_head("#e3b28e", "#3d2314", "#46316e", hair_style="fluffy")
    s.paint_glasses("#1e2330")
    s.paint_outfit(
        skin_hex="#e3b28e", torso_hex="#6c48a6", arms_hex="#5a3b8c", legs_hex="#273347",
        shoes_hex="#ebe4d3", shirt_v_hex="#f0eaf6", belt_hex="#251d36",
    )
    specs.append(("explainer_maya", s))

    s = SkinCanvas(10)
    s.paint_head("#e8ba92", "#523620", "#3a2e1e", hair_style="classic")
    s.paint_outfit(
        skin_hex="#e8ba92", torso_hex="#d49b2a", arms_hex="#b88421", legs_hex="#384252",
        shoes_hex="#3b2f28", belt_hex="#2b2620", buckle_hex="#d9d0c1",
    )
    specs.append(("explainer_builder", s))

    # 11-16. Server Lore Supporting Cast (from legacy Topics/ServerLore/cast.tsx SERVER_ROLES)
    s = SkinCanvas(11)
    s.paint_head("#efd0b2", "#7a4424", "#2f5a58", hair_style="fluffy")
    s.paint_outfit(
        skin_hex="#efd0b2", torso_hex="#2f8a88", arms_hex="#2f8a88", legs_hex="#2b4d5a",
        shoes_hex="#eaedf0", shirt_v_hex="#ffffff", belt_hex="#223b45",
    )
    specs.append(("server_mom", s))

    s = SkinCanvas(12)
    s.paint_head("#dfb186", "#1e1a1b", "#4f1e1e", hair_style="classic")
    s.paint_outfit(
        skin_hex="#dfb186", torso_hex="#2c2432", arms_hex="#dfb186", legs_hex="#252632",
        shoes_hex="#b82d2d", belt_hex="#18151d", buckle_hex="#e2473b",
    )
    specs.append(("server_bully", s))

    s = SkinCanvas(13)
    s.paint_head("#d6a57c", "#2b282b", "#4f2718", hair_style="swept")
    s.paint_outfit(
        skin_hex="#d6a57c", torso_hex="#48352a", arms_hex="#3a2920", legs_hex="#252528",
        shoes_hex="#403c3a", hoodie_strings="#ff5533", belt_hex="#1f1a18",
    )
    specs.append(("server_griefer", s))

    s = SkinCanvas(14)
    s.paint_head("#f2cfb0", "#e0952a", "#2b5832", hair_style="fluffy")
    s.paint_outfit(
        skin_hex="#f2cfb0", torso_hex="#4a924a", arms_hex="#f2cfb0", legs_hex="#3d465a",
        shoes_hex="#d8d6ce", hoodie_strings="#f2df74", belt_hex="#2e3545",
    )
    specs.append(("server_friend_a", s))

    s = SkinCanvas(15)
    s.paint_head("#8f5f40", "#1d1a1c", "#3b2316", hair_style="classic")
    s.paint_outfit(
        skin_hex="#8f5f40", torso_hex="#c98b32", arms_hex="#b27824", legs_hex="#2b3240",
        shoes_hex="#ece8df", hoodie_strings="#f7e7ba", belt_hex="#1d222c",
    )
    specs.append(("server_friend_b", s))

    # 16. ServerLore Friend C
    s = SkinCanvas(16)
    s.paint_head("#e8bb94", "#c44536", "#3d2f6e", hair_style="fluffy")
    s.paint_outfit(
        skin_hex="#e8bb94", torso_hex="#6d4aa8", arms_hex="#e8bb94", legs_hex="#34374a",
        shoes_hex="#f0f0f0", shirt_v_hex="#c4a3ff", belt_hex="#252736",
    )
    specs.append(("server_friend_c", s))

    # 17. InThisTown Female Lead / Co-lead (itt_girl: long flowing chestnut hair, rose hair ribbon, cardigan & pleated skirt)
    s = SkinCanvas(17)
    s.paint_head("#f2cfb0", "#4b2818", "#3a6ea5", hair_style="swept")
    c_hair = rgba("#4b2818")
    c_hair_hi = shade("#4b2818", 0.14)
    c_hair_sh = shade("#4b2818", -0.18)
    c_rib = rgba("#e84a7f")
    c_rib_hi = shade("#e84a7f", 0.18)
    c_lash = rgba("#26150e")
    # Expressive longer upper lashes + softer warm rose lip
    s.dot(8, 11, c_lash); s.dot(15, 11, c_lash)
    s.rect(11, 14, 2, 1, rgba("#c86b6e"))
    # Cute crimson/rose hair ribbon on side-top hat layer
    s.rect(40, 8, 3, 2, c_rib); s.dot(41, 8, c_rib_hi)
    # Full flowing back hair + framing side locks on head & torso overlay
    s.rect(56, 8, 8, 8, c_hair); s.rect(58, 10, 4, 5, c_hair_hi)
    s.rect(40, 10, 1, 5, c_hair); s.rect(47, 10, 1, 5, c_hair)
    s.rect(32, 10, 4, 6, c_hair); s.rect(52, 10, 4, 6, c_hair)
    s.paint_outfit(
        skin_hex="#f2cfb0", torso_hex="#9c3b62", arms_hex="#873053", legs_hex="#283149",
        shoes_hex="#efe7df", shirt_v_hex="#f7eff2", belt_hex="#5c2139", buckle_hex="#f4c7d7",
    )
    # Long hair strands cascading onto upper back & front shoulders (jacket hat UV 16,32)
    s.rect(32, 36, 8, 7, c_hair); s.rect(34, 36, 4, 6, c_hair_sh)
    s.rect(20, 36, 1, 4, c_hair); s.rect(27, 36, 1, 4, c_hair)
    # Pleated skirt flare at lower jacket & upper leg overlay (0,32 / 0,48)
    c_skirt = rgba("#63203d")
    c_skirt_hi = shade("#63203d", 0.14)
    for lx in range(0, 16):
        c_pl = c_skirt_hi if lx % 2 == 0 else c_skirt
        s.rect(lx, 36, 1, 3, c_pl)
        s.rect(lx, 52, 1, 3, c_pl)
    specs.append(("itt_girl", s))

    for name, skin in specs:
        out_path = OUT_WIDE / f"{name}.png"
        skin.im.save(out_path, "PNG")
        print(f"wrote {out_path.relative_to(ROOT)}")

    if (ROOT / "mc-assets").exists():
        MC_CUSTOM_WIDE.mkdir(parents=True, exist_ok=True)
        for p in OUT_WIDE.glob("*.png"):
            shutil.copy2(p, MC_CUSTOM_WIDE / p.name)
        print(f"synced {len(specs)} skins -> {MC_CUSTOM_WIDE.relative_to(ROOT)}")


if __name__ == "__main__":
    build_all()
