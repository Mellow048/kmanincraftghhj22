"""Catch shot FX that would otherwise crash a render after minutes of stills."""
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SCRIPTS / "mccheck"))
from preflight import _validate_fx_dict
from check.motion import fx_shakes


def validate(raw):
    failures, warnings = [], []
    _validate_fx_dict("25", raw, None, set(), set(), "", failures.append, warnings.append)
    return failures


class FxContractTests(unittest.TestCase):
    def test_shock_requires_position_and_tuple_shake(self):
        failures = validate({"shocks": [{"f": 8, "shake": 0.12}]})
        self.assertTrue(any("requires 'f' and 'at'" in f for f in failures))
        self.assertTrue(any("shake must be" in f for f in failures))
        self.assertEqual(validate({"shocks": [{"f": 8, "at": [1, 0, 2], "shake": [0.12, 10]}]}), [])

    def test_reject_boolean_true_and_nonpositive_duration(self):
        self.assertEqual(len(validate({"bolts": [{"f": 2, "shake": True}, {"f": 4, "shake": [0.1, 0]}]})), 2)
        self.assertEqual(validate({"booms": [{"f": 3, "shake": False}]}), [])

    def test_gate_camera_matches_shocks_and_heaves(self):
        direction = {"shocks": [{"f": 8, "shake": [0.12, 10]}, {"f": 9, "shake": False}],
                     "heaves": [{"f": 30, "jolts": [21, 24]}]}
        self.assertEqual(fx_shakes(direction), [(8, 0.12, 10), (30, 0.28, 12), (21, 0.1, 6), (24, 0.1, 6)])


if __name__ == "__main__":
    unittest.main()
