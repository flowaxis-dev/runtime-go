from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools.package_go import package


class PackageTests(unittest.TestCase):
    def test_failure_blocks_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "bundle.zip"
            for error in (subprocess.TimeoutExpired("go", 180), subprocess.CalledProcessError(1, "go")):
                with patch("tools.package_go.subprocess.run", side_effect=[None, error]):
                    with self.assertRaises(type(error)):
                        package(Path("examples/basic/app"), output, "amd64")
                self.assertFalse(output.exists())
