"""print the camera position and look for selected frames of selected shots from the latest dry build (fast: no ray march)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import localgate as L
from mcshort import core
core.init("in-this-town-the-mine-takes-people", "dry")
d = json.loads((core.OUT / "direction.json").read_text(encoding="utf-8"))["shots"]
for arg in sys.argv[1:]:
    sid, fr = arg.split(":")
    n = core.N(sid)
    for f in [int(x) for x in fr.split(",")]:
        f = max(0, min(n - 1, f))
        a, b, k = core.seg(d[sid]["cam"], f)
        pos = core.lerp(a["pos"], b["pos"], k); look = core.lerp(a["look"], b["look"], k)
        print(f"{sid} f{f:3d}/{n}  cam ({pos[0]:.2f},{pos[1]:.2f},{pos[2]:.2f})  look ({look[0]:.2f},{look[1]:.2f},{look[2]:.2f})  fov {a['fov'] + (b['fov'] - a['fov']) * k:.1f}")
