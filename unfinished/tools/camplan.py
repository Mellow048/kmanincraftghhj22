#!/usr/bin/env python3
"""Plan a director camera before building: where does the lens stand for a subject / azimuth / elevation, is that
spot free, and what does the engine do when it is not (it silently tries other angles, then lifts the lens).

  nice -n 19 python3 -I camplan.py <set id> '<json spec>' ['<json spec>' ...]
  spec: {"at": [x,y,z], "h": 1.5, "facing": 0, "min_d": 2, "azimuth": 20, "azimuthTo": 10, "elevation": 5,
         "elevationTo": 3, "fov": 44, "size": "full", "headroom": 0.14, "keepAngle": false}
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import localgate as L  # noqa: E402

from mcshort import cam_director as cd  # noqa: E402
from mcshort import core, waves  # noqa: E402


def main() -> int:
    core.init("in-this-town-the-mine-takes-people", "dry")
    env = sys.argv[1]
    waves.cast_set = L.cast_set
    waves.world_cells = L.cells_of
    cells = waves.world_cells(env)
    for raw in sys.argv[2:]:
        spec = json.loads(raw)
        subj = spec["subject"]
        print(f"== {raw[:150]}")
        for u in (0.0, 0.5, 1.0):
            p = {k: (v if not isinstance(v, list) or k == "subject" else v) for k, v in spec.items()}
            p = cd._expand_spec(p, subj)
            p["ease"] = "linear"
            pose = cd._shot_target(p, float(u), 0.0, 1.0, {}, {}, {}, cells)
            S = cd._subject_state(p["subject"], 0.0, {}, {}, {})
            d = S["h"] / max(0.15, cd.SIZE_FRAC.get(p["size0"], 0.58) if isinstance(p["size0"], str) else float(p["size0"]))
            pos = pose["pos"]
            blk = cd._blocked_pt(pos, cells)
            los_t = cd._los_blocked(pos, S["top"], cells)
            los_c = cd._los_blocked(pos, cd._add(S["pos"], [0.0, S["h"] * 0.6, 0.0]), cells)
            # how much room the lens has: nearest solid cell face in x / z, floor and ceiling in its own column
            cx, cy, cz = [math.floor(v) for v in pos]
            def run(dx, dy, dz):
                k = 1
                while k < 12 and (cx + dx * k, cy + dy * k, cz + dz * k) not in cells:
                    k += 1
                return k
            room = {"W": round(pos[0] - cx, 2) + run(-1, 0, 0) - 1, "E": cx + run(1, 0, 0) - pos[0], "N": round(pos[2] - cz, 2) + run(0, 0, -1) - 1,
                    "S": cz + run(0, 0, 1) - pos[2], "D": round(pos[1] - cy, 2) + run(0, -1, 0) - 1, "U": cy + run(0, 1, 0) - pos[1]}
            flag = "BLOCKED" if blk else ("LOS-top" if los_t else ("LOS-chest" if los_c else "free"))
            print(f"  u={u:.1f} az {p['az0'] + (p['az1'] - p['az0']) * u:6.1f} el {p['el0'] + (p['el1'] - p['el0']) * u:5.1f} size {p['size0'] if isinstance(p['size0'], str) else round(p['size0'], 2)}"
                  f" -> cam ({pos[0]:.2f},{pos[1]:.2f},{pos[2]:.2f}) look ({pose['look'][0]:.2f},{pose['look'][1]:.2f},{pose['look'][2]:.2f})  {flag}")
            print(f"       room to solid (m): " + "  ".join(f"{k} {v:.2f}" for k, v in room.items()))
            if blk or los_t or los_c:
                print("       NOTE: the engine searches other angles (az +-28/60/96/140/180, scale .85/1.12, el +10/20) and takes the first free one")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
