"""Keep the two external Feature calls on one immutable revision."""
from pathlib import Path
import re
import unittest


class ConsumerTests(unittest.TestCase):
    def test_matching_feature_pins(self):
        root = Path(__file__).resolve().parents[1] / ".github/workflows"
        pins = []
        for workflow in ("pilot.yml", "check.yml"):
            content = (root / workflow).read_text()
            matches = re.findall(r"^ +uses: flowaxis-dev/core/\.github/workflows/feature\.yml@([0-9a-f]{40}) # v[0-9.]+$",
                                 content, re.MULTILINE)
            self.assertEqual(len(matches), 1, workflow)
            pins.append(matches[0])
        self.assertEqual(*pins)
