"""Build a dependency-free Go main package on a disposable offline runner."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile


def package(app, output, arch, verbose=False):
    if arch not in ("amd64", "arm64"):
        raise ValueError("unsupported architecture")
    if not (app / "go.mod").is_file():
        raise ValueError("missing module")
    env = {k: os.environ[k] for k in (
        "PATH", "SystemRoot", "HOME", "USERPROFILE", "TEMP", "TMP", "GOCACHE",
        "LOCALAPPDATA", "APPDATA", "GOROOT"
    ) if k in os.environ}
    env.update(GOPROXY="off", GOTOOLCHAIN="local", GOWORK="off", GOENV="off",
               CGO_ENABLED="0", GOVCS="*:off", GOTELEMETRY="off")

    def run(*args):
        subprocess.run(args, cwd=app, env=env, timeout=180, check=True)

    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "bootstrap"
        run("go", "mod", "verify")
        run("go", "test", "-mod=readonly", "-count=1", "-cover",
            *(["-v"] if verbose else []), "./...")
        env.update(GOOS="linux", GOARCH=arch)
        run("go", "build", "-mod=readonly", "-trimpath", "-buildvcs=false", "-o", binary, ".")
        info = zipfile.ZipInfo("bootstrap")
        info.create_system = 3
        info.external_attr = 0o100755 << 16
        with zipfile.ZipFile(output, "x") as archive:
            archive.writestr(info, binary.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("app", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--arch", choices=["amd64", "arm64"], required=True)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    package(args.app, args.output, args.arch, args.verbose)
