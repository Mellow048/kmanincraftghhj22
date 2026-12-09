import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ci_autobuild


class SkipAutobuildTests(unittest.TestCase):
    def test_explicit_ungated_render_skips_qa_hook(self):
        env = {'GITHUB_ACTIONS': 'true', 'GITHUB_JOB': 'plan', 'CI_SKIP_AUTOBUILD': 'true'}
        with patch.dict(os.environ, env, clear=True):
            self.assertIsNone(ci_autobuild.load('in-this-town-my-best-friend-stole-my-totem-before-the-horn'))

    def test_normal_plan_keeps_qa_hook(self):
        env = {'GITHUB_ACTIONS': 'true', 'GITHUB_JOB': 'plan'}
        with patch.dict(os.environ, env, clear=True):
            self.assertIsNotNone(ci_autobuild.load('in-this-town-my-best-friend-stole-my-totem-before-the-horn'))
