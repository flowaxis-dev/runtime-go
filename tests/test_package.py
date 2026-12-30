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

    def test_invalid_or_empty_tests(self):
        from tools.package_go import phase
        with tempfile.TemporaryDirectory() as folder:
            app = Path(folder)
            (app / "go.mod").write_text("module example.org/empty\n")
            (app / "empty.go").write_text("package empty\n")
            with self.assertRaisesRegex(ValueError, "no passing tests"):
                phase(app, "test", {}, app / "empty.jsonl")
            with self.assertRaises(ValueError):
                phase(app, "test", {"parameters": ["-run=none"]}, app / "report")
            with patch("tools.package_go.subprocess.run", side_effect=lambda *a, **k: (app / "go.sum").touch()):
                with self.assertRaisesRegex(ValueError, "lock changed"):
                    phase(app, "build", {}, app / "archive")

    def test_script_failure(self):
        from tools.package_go import phase
        error = subprocess.CalledProcessError(1, "docker")
        with tempfile.TemporaryDirectory() as folder, patch("tools.package_go.run_script", side_effect=error):
            with self.assertRaises(subprocess.CalledProcessError):
                phase(Path("examples/basic/app"), "test", {"script": "false"}, Path(folder) / "report")

    def test_trimmed_tests_are_opt_in_and_keep_the_zip(self):
        real, zips = subprocess.run, []
        for trim in (False, True):
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "bundle.zip"
                with patch("tools.package_go.subprocess.run", side_effect=real) as run:
                    package(Path("examples/basic/app"), output, "arm64", trim_tests=trim)
                test, = [c.args[0] for c in run.call_args_list if c.args[0][:2] == ["go", "test"]]
                self.assertEqual("-trimpath" in test, trim)
                zips.append(output.read_bytes())
        self.assertEqual(*zips)
