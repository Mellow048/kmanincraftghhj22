"""The cut limit includes internal camera part cuts, not just shot boundaries."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "mccheck"))
from gate import _boundary_cut, _camera_cut_count, _camera_cut_frames


def shot(start, end, cut=False, keys=()):
    return {"startFrame": start, "endFrame": end,
            "_dir": {"cut": cut, "cam": [{"f": f, "cut": True} for f in keys]}}


class CameraCutCountTests(unittest.TestCase):
    def test_counts_both_kinds_of_cut_without_double_counting(self):
        shots = [shot(0, 100, keys=(0, 23, 23, 100, 103)),
                 shot(100, 200, cut=True, keys=(0, 50)),
                 shot(200, 300, keys=(0,))]
        self.assertEqual(_camera_cut_frames(shots[0]), [23])
        self.assertTrue(_boundary_cut(shots[1]))
        self.assertFalse(_boundary_cut(shots[2]))
        self.assertEqual(_camera_cut_count(shots), 3)

    def test_opening_is_not_a_cut(self):
        self.assertEqual(_camera_cut_count([shot(0, 60, cut=True, keys=(0,))]), 0)

    def test_no_keyed_camera(self):
        s = shot(0, 60)
        s["_dir"]["cam"] = None
        self.assertEqual(_camera_cut_count([s]), 0)


if __name__ == "__main__":
    unittest.main()
