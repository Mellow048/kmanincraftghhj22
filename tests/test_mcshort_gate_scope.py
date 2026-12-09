"""A complete build must not silently omit the continuous-camera gate."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from mcshort.build import gate_scope


class GateScopeTests(unittest.TestCase):
    def test_complete_build_runs_the_full_gate(self):
        self.assertEqual(gate_scope(["01", "02", "03"], ["01", "02", "03"]), [])
        self.assertEqual(gate_scope(["03", "01", "02"], ["01", "02", "03"]), [])

    def test_partial_build_only_checks_selected_shots(self):
        self.assertEqual(gate_scope(["02", "03"], ["01", "02", "03"]), ["02,03"])


if __name__ == "__main__":
    unittest.main()
