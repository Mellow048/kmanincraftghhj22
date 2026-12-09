"""Continuous checks must consume the same actor-track format that mcshort writes."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "mccheck"))
from gate import _actor_act_kinds, _cast_tracks


class CastTrackTests(unittest.TestCase):
    def test_actual_keyed_maps_and_separate_acts(self):
        keys = [{"f": 0, "at": [1, 0, 2]}]
        d = {"mobs": {"me": keys, "empty": []}, "cast": {"friend": keys},
             "acts": {"me": [{"kind": "spawn"}]}}
        self.assertEqual(_cast_tracks(d), {"me": keys, "friend": keys})
        self.assertEqual(_actor_act_kinds(d, "me"), {"spawn"})
        self.assertEqual(_actor_act_kinds(d, "friend"), set())

    def test_legacy_embedded_acts(self):
        keys = [{"f": 0, "at": [1, 0, 2]}]
        d = {"mobs": [{"id": "friend", "keys": keys, "acts": [{"kind": "poof"}]}]}
        self.assertEqual(_cast_tracks(d), {"friend": keys})
        self.assertEqual(_actor_act_kinds(d, "friend"), {"poof"})


if __name__ == "__main__":
    unittest.main()
