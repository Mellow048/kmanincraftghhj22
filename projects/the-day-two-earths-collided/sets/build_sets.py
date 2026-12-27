#!/usr/bin/env python3
"""Modern Manhattan-inspired VOXEL CITY sets (38-shot earned build-up cut).

Zero oak villages, dirt paths, or villager tropes — Minecraft is strictly the voxel art style!
Sets (10 distinct environments):
  1. space-approach (01): dark void backdrop — animated twin Earths close from 23m -> 13m clear gap!
  2. city-park      (02-04): lush Central-Park-style canopy park + fountain + skyscrapers + Earth-2 overhead
  3. city-avenue    (05-08, 37): Fifth Ave asphalt, yellow line, crosswalks, red BUS lane, yellow cab, white van, cafe & urban canyon
  4. modern-home    (09-10, 17-21, 24): modern white-concrete & glass home + panoramic dining room
  5. city-garage    (11-12): brick corner bike/auto garage bay + workbench (Uncle Ray!)
  6. city-park-dusk (13-14, 36): warm sunset park bench under glowing string lights (Maya!)
  7. modern-yard    (15-16): modern suburban front lawn + driveway + glowing Earth-2 (Milo!)
  8. rain-overpass  (22-23): night concrete river overpass bridge (7yo Toby + Dad flashback!)
  9. skyline-roof   (25-35): concrete rooftop terrace flanked by glass skyscrapers!
                     The mirrored apartment + underside city slab + 3 patio lights + inverted table/chairs
                     live inside an animated `blockProp` so the ENTIRE sky city smoothly DESCENDS every frame!
 10. space-gold     (38): dark void backdrop — twin animated Earths finally touch softly in golden light!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def _write_void(sets_dir: Path, set_id: str, voxel_data: dict, seed: int = 11) -> None:
    sets_dir.mkdir(parents=True, exist_ok=True)
    (sets_dir / f"{set_id}.voxel.json").write_text(json.dumps(voxel_data, indent=2) + "\n", encoding="utf-8")
    bd = {"mode": "void", "clouds": False, "voidColors": ["#120c1a", "#030308"], "seed": seed}
    (sets_dir / f"{set_id}.backdrop.json").write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {set_id}.voxel.json ({len(voxel_data['ops'])} ops, void)")


def _add_city_skyline(st: Stage, cx: int, cz: int) -> None:
    st.add_rowhouse(cx - 26, cz - 24, w=8, d=8, h=11, wall="bricks", trim="smooth_stone", awning="red_concrete")
    st.add_rowhouse(cx - 17, cz - 25, w=7, d=8, h=13, wall="brown_terracotta", trim="gray_concrete")
    st.add_rowhouse(cx + 12, cz - 25, w=8, d=8, h=12, wall="cyan_terracotta", trim="white_concrete", awning="yellow_concrete")
    st.add_rowhouse(cx + 21, cz - 23, w=8, d=8, h=10, wall="bricks", trim="smooth_stone")
    st.add_skyscraper(cx - 38, cz - 42, w=10, d=10, h=30, wall="light_gray_concrete", trim="gray_concrete", window="light_blue_glass")
    st.add_skyscraper(cx - 22, cz - 46, w=11, d=10, h=38, wall="gray_concrete", trim="black_concrete", window="cyan_glass")
    st.add_skyscraper(cx + 14, cz - 45, w=10, d=10, h=34, wall="white_concrete", trim="light_gray_concrete", window="light_blue_glass")
    st.add_skyscraper(cx + 30, cz - 40, w=11, d=10, h=28, wall="cyan_terracotta", trim="gray_concrete", window="glass")


def _modern_interior(st: Stage, cx: int, cz: int, w: int, d: int) -> None:
    x0, x1 = cx - w // 2, cx + w // 2
    z0, z1 = cz - d // 2, cz + d // 2
    st.add_interior_subfloor(x0 - 1, z0 - 1, x1 + 1, z1 + 1, subfloor="gray_concrete", collar_block="smooth_stone", collar=3)
    st.fill(x0, -1, z0, x1, -1, z1, "oak_planks")
    st.fill(x0, 0, z0, x1, 5, z0, "white_concrete")
    st.fill(x0, 0, z0, x0, 5, z1, "white_concrete")
    st.fill(x1, 0, z0, x1, 5, z1, "white_concrete")
    st.fill(x0, 5, z0, x1, 5, z1, "light_gray_concrete")
    st.fill(x0 + 2, 1, z0, x1 - 2, 3, z0, "light_blue_glass")
    st.set(x0 + 1, 3, z0, "sea_lantern")
    st.set(x1 - 1, 3, z0, "sea_lantern")
    st.set(cx, 0, z0, "oak_door_lower")
    st.set(cx, 1, z0, "oak_door_upper")


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for old_nm in ("skyline-close", "skyline-touch"):
        for suf in (".voxel.json", ".backdrop.json"):
            p = sets_dir / f"{old_nm}{suf}"
            if p.is_file():
                p.unlink()

    # 1. space-approach (01) — rich starry deep-space void backdrop
    st_sp = Stage(sky="end", fog_near=90, fog_far=320, sky_color="#03040a", fog_color="#03040a")
    for sx, sy, sz in (
        (-28, 30, -42), (30, 22, -46), (-22, -14, -40), (24, -12, -44), (0, 34, -48),
        (-32, 8, -48), (32, 28, -44), (-14, 18, -50), (16, 4, -50), (-10, -2, -46),
        (12, 26, -48), (-26, 20, -52), (28, -2, -52), (4, -16, -46), (-4, 12, -54),
    ):
        st_sp.set(sx, sy, sz, "sea_lantern")
    st_sp.set(0, -1, -45, "black_concrete")
    _write_void(sets_dir, "space-approach", st_sp.build_voxel("space-approach"), seed=11)

    # 2. city-park (02-04)
    st_p = Stage(sky="day", fog_near=58, fog_far=190)
    st_p.set_ground(x0=-68, x1=68, z0=-64, z1=64, path_z=(14, 18), path_block="gray_concrete")
    st_p.add_city_park(0, 0, rx=20, rz=16, fountain=True)
    st_p.add_city_street(0, 20, length=120, road_w=10, axis="x", bus_lane=True, crosswalks=True)
    st_p.add_city_car(-12, 18, color="yellow_concrete", kind="taxi", axis="x")
    st_p.add_city_car(10, 22, color="white_concrete", kind="van", axis="x")
    _add_city_skyline(st_p, 0, 0)
    st_p.add_planet_sphere(0, 35, -48, radius=13, clouds=True, crack_arc=False, seed=31)
    Stage.write_variant(sets_dir, "city-park", st_p.build_voxel("city-park"), backdrop_seed=17)

    # 3. city-avenue (05-08, 37)
    st_a = Stage(sky="sunset", fog_near=56, fog_far=185)
    cx = 80
    st_a.set_ground(x0=cx - 64, x1=cx + 64, z0=-62, z1=62, path_z=(2, 6), path_block="gray_concrete")
    st_a.add_city_street(cx, 0, length=110, road_w=12, axis="z", bus_lane=True, crosswalks=True)
    st_a.add_city_car(cx - 4, 2, color="yellow_concrete", kind="taxi", axis="z")
    st_a.add_city_car(cx + 2, -8, color="white_concrete", kind="van", axis="z")
    st_a.add_city_car(cx - 4, -14, color="black_concrete", kind="sedan", axis="z")
    st_a.add_rowhouse(cx - 19, -4, w=8, d=10, h=14, wall="bricks", trim="smooth_stone", awning="orange_wool")
    st_a.add_rowhouse(cx - 19, -16, w=8, d=10, h=12, wall="brown_terracotta", trim="gray_concrete")
    st_a.add_rowhouse(cx + 11, -4, w=8, d=10, h=13, wall="cyan_terracotta", trim="white_concrete", awning="yellow_concrete")
    st_a.add_rowhouse(cx + 11, -18, w=8, d=11, h=15, wall="bricks", trim="smooth_stone")
    st_a.add_skyscraper(cx - 22, -38, w=11, d=10, h=36, wall="light_gray_concrete", trim="gray_concrete", window="light_blue_glass")
    st_a.add_skyscraper(cx + 10, -40, w=11, d=10, h=34, wall="gray_concrete", trim="black_concrete", window="cyan_glass")
    st_a.add_skyscraper(cx - 6, -48, w=12, d=10, h=42, wall="white_concrete", trim="light_gray_concrete", window="light_blue_glass")
    for tz in (-20, -4, 14):
        for sx in (cx - 9, cx + 9):
            st_a.fill(sx, 0, tz, sx, 3, tz, "oak_log")
            st_a.fill(sx - 1, 3, tz - 1, sx + 1, 4, tz + 1, "oak_leaves")
    st_a.add_planet_sphere(cx, 32, -46, radius=14, clouds=True, crack_arc=True, seed=31)
    Stage.write_variant(sets_dir, "city-avenue", st_a.build_voxel("city-avenue"), backdrop_seed=29)

    # 4. modern-home (09-10, 17-21, 24)
    st_h = Stage(sky="sunset", fog_near=50, fog_far=170)
    cx = 160
    st_h.set_ground(x0=cx - 66, x1=cx + 66, z0=-56, z1=56, path_z=(14, 18), path_block="gray_concrete")
    st_h.add_city_street(cx, 16, length=120, road_w=9, axis="x", bus_lane=False, crosswalks=False)
    st_h.add_modern_house(cx - 32, -16, w=11, d=9, wall="white_concrete", trim="gray_concrete")
    st_h.add_modern_house(cx + 22, -18, w=11, d=9, wall="light_gray_concrete", trim="black_concrete")
    st_h.add_city_car(cx + 24, 15, color="black_concrete", kind="sedan", axis="x")
    st_h.add_skyscraper(cx - 26, -42, w=10, d=9, h=26, wall="gray_concrete", trim="black_concrete", window="light_blue_glass")
    st_h.add_skyscraper(cx + 18, -42, w=10, d=9, h=24, wall="light_gray_concrete", trim="gray_concrete", window="cyan_glass")
    _modern_interior(st_h, cx, 0, 14, 10)
    Stage.write_variant(sets_dir, "modern-home", st_h.build_voxel("modern-home"), backdrop_seed=37)

    # 5. city-garage (11-12): brick corner bike/auto garage bay (Uncle Ray!)
    st_g = Stage(sky="sunset", fog_near=48, fog_far=165)
    cx = 240
    st_g.set_ground(x0=cx - 60, x1=cx + 60, z0=-58, z1=58, path_z=(10, 14), path_block="gray_concrete")
    st_g.add_city_street(cx, 12, length=110, road_w=10, axis="x", bus_lane=False, crosswalks=True)
    st_g.fill(cx - 7, 0, -6, cx + 7, 5, -2, "bricks")
    st_g.fill(cx - 7, 5, -6, cx + 7, 5, 2, "smooth_stone")
    st_g.fill(cx - 5, 0, -2, cx + 5, 3, -2, "air")
    st_g.fill(cx - 7, -1, -5, cx + 7, -1, 5, "polished_andesite")
    st_g.fill(cx - 4, 0, -4, cx - 2, 0, -4, "dark_oak_planks")  # workbench
    st_g.set(cx - 5, 0, -1, "polished_andesite")
    st_g.set(cx - 5, 1, -1, "sea_lantern")
    st_g.set(cx + 5, 0, -1, "polished_andesite")
    st_g.set(cx + 5, 1, -1, "sea_lantern")
    st_g.add_city_car(cx + 2, -4, color="red_concrete", kind="sedan", axis="z")
    st_g.add_rowhouse(cx - 26, -14, w=8, d=8, h=12, wall="brown_terracotta", trim="gray_concrete")
    st_g.add_skyscraper(cx + 18, -36, w=11, d=10, h=30, wall="light_gray_concrete", trim="gray_concrete", window="light_blue_glass")
    st_g.add_planet_sphere(cx, 32, -46, radius=14, clouds=True, crack_arc=True, seed=31)
    Stage.write_variant(sets_dir, "city-garage", st_g.build_voxel("city-garage"), backdrop_seed=43)

    # 6. city-park-dusk (13-14, 36): warm sunset park bench under glowing string lights (Maya!)
    st_pd = Stage(sky="sunset", fog_near=50, fog_far=170)
    cx = 320
    st_pd.set_ground(x0=cx - 64, x1=cx + 64, z0=-56, z1=56, path_z=(8, 12), path_block="smooth_stone")
    st_pd.add_city_park(cx, 0, rx=22, rz=18, fountain=False)
    st_pd.fill(cx - 3, 0, -1, cx + 3, 0, -1, "dark_oak_planks")  # park bench
    for lx in (cx - 4, cx, cx + 4):
        st_pd.fill(lx, 0, -2, lx, 3, -2, "polished_andesite")
        st_pd.set(lx, 4, -2, "sea_lantern")
    _add_city_skyline(st_pd, cx, 0)
    st_pd.add_planet_sphere(cx, 31, -44, radius=15, clouds=True, crack_arc=True, seed=31)
    Stage.write_variant(sets_dir, "city-park-dusk", st_pd.build_voxel("city-park-dusk"), backdrop_seed=49)

    # 7. modern-yard (15-16): suburban modern front lawn + driveway + Milo bouncing!
    st_y = Stage(sky="sunset", fog_near=52, fog_far=175)
    cx = 400
    st_y.set_ground(x0=cx - 62, x1=cx + 62, z0=-58, z1=58, path_z=(12, 16), path_block="gray_concrete")
    st_y.add_city_street(cx, 14, length=110, road_w=9, axis="x", bus_lane=False, crosswalks=False)
    st_y.add_modern_house(cx - 5, -14, w=12, d=10, wall="white_concrete", trim="gray_concrete")
    st_y.fill(cx - 12, -1, -4, cx + 12, -1, 8, "grass_block")
    st_y.fill(cx - 12, 0, -4, cx - 12, 0, 8, "oak_leaves")
    st_y.fill(cx + 12, 0, -4, cx + 12, 0, 8, "oak_leaves")
    st_y.add_skyscraper(cx - 32, -40, w=10, d=10, h=28, wall="light_gray_concrete", trim="gray_concrete", window="light_blue_glass")
    st_y.add_skyscraper(cx + 22, -42, w=11, d=10, h=30, wall="gray_concrete", trim="black_concrete", window="cyan_glass")
    st_y.add_planet_sphere(cx, 30, -44, radius=15, clouds=True, crack_arc=True, seed=31)
    Stage.write_variant(sets_dir, "modern-yard", st_y.build_voxel("modern-yard"), backdrop_seed=53)

    # 8. rain-overpass (22-23): night concrete city bridge over dark river water
    st_o = Stage(sky="night", fog_near=46, fog_far=155)
    cx = 480
    st_o.set_ground(x0=cx - 62, x1=cx + 62, z0=-56, z1=56, path_z=(0, 4), path_block="gray_concrete")
    st_o.fill(cx - 20, -1, -48, cx + 20, -1, 48, "water")
    st_o.fill(cx - 18, 0, -2, cx + 18, 0, 2, "gray_concrete")
    st_o.fill(cx - 18, 0, -3, cx + 18, 0, -3, "polished_andesite")
    st_o.fill(cx - 18, 0, 3, cx + 18, 0, 3, "polished_andesite")
    for lx in (cx - 10, cx, cx + 10):
        st_o.fill(lx, 1, -3, lx, 3, -3, "polished_andesite")
        st_o.set(lx, 4, -3, "sea_lantern")
    st_o.add_skyscraper(cx - 38, -28, w=10, d=9, h=28, wall="gray_concrete", trim="black_concrete", window="light_blue_glass")
    st_o.add_skyscraper(cx + 28, -26, w=10, d=9, h=26, wall="light_gray_concrete", trim="gray_concrete", window="glass")
    Stage.write_variant(sets_dir, "rain-overpass", st_o.build_voxel("rain-overpass"), backdrop_seed=59)

    # 9. skyline-roof (25-30): warm sunset concrete terrace + close flanking skyline framing!
    st_r = Stage(sky="sunset", fog_near=58, fog_far=190)
    cx = 560
    st_r.set_ground(x0=cx - 72, x1=cx + 72, z0=-66, z1=66, path_z=(14, 18), path_block="gray_concrete")
    st_r.add_city_street(cx, 16, length=130, road_w=10, axis="x", bus_lane=True, crosswalks=True)
    _add_city_skyline(st_r, cx, 0)
    # Closer framing skyscrapers & warm brownstones filling left/right skyline behind Dad & Toby
    st_r.add_rowhouse(cx - 14, -13, w=8, d=8, h=14, wall="bricks", trim="smooth_stone", awning="orange_wool")
    st_r.add_rowhouse(cx + 8, -13, w=8, d=8, h=13, wall="brown_terracotta", trim="gray_concrete", awning="yellow_concrete")
    st_r.add_skyscraper(cx - 24, -22, w=10, d=9, h=30, wall="gray_concrete", trim="black_concrete", window="light_blue_glass")
    st_r.add_skyscraper(cx + 18, -22, w=10, d=9, h=28, wall="cyan_terracotta", trim="gray_concrete", window="light_blue_glass")
    st_r.fill(cx - 6, 0, -4, cx + 6, 2, 4, "bricks")
    st_r.fill(cx - 6, 2, -5, cx + 6, 2, 4, "smooth_stone")
    st_r.fill(cx - 5, 3, -5, cx + 5, 3, -5, "gray_concrete")
    st_r.fill(cx - 4, 1, 4, cx + 4, 1, 4, "light_blue_glass")
    st_r.fill(cx - 5, 3, -4, cx - 4, 3, -3, "oak_leaves")
    st_r.fill(cx + 4, 3, -4, cx + 5, 3, -3, "oak_leaves")
    for lx in (cx - 5, cx, cx + 5):
        st_r.fill(lx, 3, -4, lx, 5, -4, "polished_andesite")
        st_r.set(lx, 5, -4, "shroomlight")
    Stage.write_variant(sets_dir, "skyline-roof", st_r.build_voxel("skyline-roof"), backdrop_seed=67)

    # 9b. skyline-descend (31-35): deeper dusk/night lighting with warm string glow as the sky city sinks straight down!
    st_rd = Stage(sky="night", fog_near=56, fog_far=190)
    cx_d = 640
    st_rd.set_ground(x0=cx_d - 78, x1=cx_d + 78, z0=-72, z1=72, path_z=(14, 18), path_block="gray_concrete")
    st_rd.add_city_street(cx_d, 16, length=140, road_w=10, axis="x", bus_lane=True, crosswalks=True)
    _add_city_skyline(st_rd, cx_d, 0)
    st_rd.add_rowhouse(cx_d - 14, -13, w=8, d=8, h=14, wall="bricks", trim="smooth_stone", awning="orange_wool")
    st_rd.add_rowhouse(cx_d + 8, -13, w=8, d=8, h=13, wall="brown_terracotta", trim="gray_concrete", awning="yellow_concrete")
    st_rd.add_skyscraper(cx_d - 24, -22, w=10, d=9, h=30, wall="gray_concrete", trim="black_concrete", window="light_blue_glass")
    st_rd.add_skyscraper(cx_d + 18, -22, w=10, d=9, h=28, wall="cyan_terracotta", trim="gray_concrete", window="light_blue_glass")
    st_rd.fill(cx_d - 6, 0, -4, cx_d + 6, 2, 4, "bricks")
    st_rd.fill(cx_d - 6, 2, -5, cx_d + 6, 2, 4, "smooth_stone")
    st_rd.fill(cx_d - 5, 3, -5, cx_d + 5, 3, -5, "gray_concrete")
    st_rd.fill(cx_d - 4, 1, 4, cx_d + 4, 1, 4, "light_blue_glass")
    st_rd.fill(cx_d - 5, 3, -4, cx_d - 4, 3, -3, "oak_leaves")
    st_rd.fill(cx_d + 4, 3, -4, cx_d + 5, 3, -3, "oak_leaves")
    for lx in (cx_d - 5, cx_d, cx_d + 5):
        st_rd.fill(lx, 3, -4, lx, 5, -4, "polished_andesite")
        st_rd.set(lx, 5, -4, "shroomlight")
    Stage.write_variant(sets_dir, "skyline-descend", st_rd.build_voxel("skyline-descend"), backdrop_seed=73)

    # 10. space-gold (38): dark starry void — twin textured Earths touch softly in warm golden light!
    st_sg = Stage(sky="end", fog_near=90, fog_far=320, sky_color="#120b05", fog_color="#120b05")
    for sx, sy, sz in ((-26, 28, -40), (28, 18, -44), (-18, -12, -38), (22, -10, -42), (-10, 20, -46), (12, 26, -46)):
        st_sg.set(sx, sy, sz, "shroomlight")
    st_sg.set(0, -1, -45, "black_concrete")
    _write_void(sets_dir, "space-gold", st_sg.build_voxel("space-gold"), seed=71)

    spots = {
        "pk_hero": [0.0, 0.0, 4.2],
        "av_hero": [71.8, 0.0, 8.2],
        "av_driver": [79.0, 0.0, 8.2],
        "av_devon": [80.4, 0.0, 8.2],
        "hm_hero": [158.9, 0.0, 0.1],
        "hm_dad": [161.1, 0.0, 0.1],
        "gr_hero": [238.8, 0.0, 3.2],
        "gr_ray": [240.0, 0.0, 3.2],
        "pd_hero": [319.1, 0.0, -0.5],
        "pd_maya": [320.9, 0.0, -0.5],
        "yd_hero": [398.8, 0.0, 2.2],
        "yd_dad": [401.2, 0.0, 2.2],
        "yd_dog": [400.0, 0.0, 3.8],
        "ov_kid": [479.2, 1.0, 0.4],
        "ov_dad": [480.8, 1.0, 0.4],
        "rf_dad": [559.0, 3.0, 1.4],
        "rf_hero": [561.0, 3.0, 1.4],
        "rd_dad": [639.0, 3.0, 1.4],
        "rd_hero": [641.0, 3.0, 1.4],
    }

    shot_sets = {
        "01": "space-approach",
        "02": "city-park",
        "03": "city-park",
        "04": "city-park",
        **{f"{i:02d}": "city-avenue" for i in range(5, 9)},
        "09": "modern-home",
        "10": "modern-home",
        "11": "city-garage",
        "12": "city-garage",
        "13": "city-park-dusk",
        "14": "city-park-dusk",
        "15": "modern-yard",
        "16": "modern-yard",
        **{f"{i:02d}": "modern-home" for i in range(17, 22)},
        "22": "rain-overpass",
        "23": "rain-overpass",
        "24": "modern-home",
        **{f"{i:02d}": "skyline-roof" for i in range(25, 31)},
        **{f"{i:02d}": "skyline-descend" for i in range(31, 36)},
        "36": "city-park-dusk",
        "37": "city-avenue",
        "38": "space-gold",
    }
    Stage.write_anchors(
        sets_dir,
        "space-approach",
        [f"{i:02d}" for i in range(1, 39)],
        {"hero": spots["pk_hero"], "dad": spots["rf_dad"], "mom-e2": [558.9, 13.98, 1.4]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
