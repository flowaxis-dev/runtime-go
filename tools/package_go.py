"""Go phases for disposable Feature runners. Input is normalized by Core."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

IMAGE = "golang:1.27.5-bookworm@sha256:d1bc0f00c05a24cd683dedbfc646002be4721ad993f09ea3f3188e55c2bfe319"


def run_script(app, tmp, script, env):
    # Only the input tree and module cache are visible read-only. No runner socket.
    subprocess.run([
        "docker", "run", "--rm", "-i", "--network=none", "--cap-drop=ALL",
        "--security-opt=no-new-privileges", "--read-only", "--user", f"{os.getuid()}:{os.getgid()}",
        "--pids-limit=256", "--memory=3g", "--cpus=2", "--tmpfs", "/tmp:exec,size=2g",
        "-v", f"{app.resolve()}:/app:ro", "-w", "/app",
        "-v", f"{env['GOMODCACHE']}:/go/pkg/mod:ro", "-v", f"{tmp}:/out",
        "-e", "HOME=/tmp", "-e", "GOPROXY=off", "-e", "GOTOOLCHAIN=local",
        "-e", "CGO_ENABLED", "-e", "GOOS", "-e", "GOARCH",
        IMAGE, "timeout", "150", "bash", "-euo", "pipefail", "-s"
    ], input=script.encode(), check=True, timeout=240, env=env, stdout=subprocess.DEVNULL,
       stderr=subprocess.DEVNULL)


def phase(app, stage, config, output):
    if stage not in ("test", "build") or not (app / "go.mod").is_file():
        raise ValueError("invalid phase or module")
    if app.is_symlink() or any(p.is_symlink() for p in app.rglob("*")):
        raise ValueError("links are unsupported")
    build = stage == "build"
    options = config.get("parameters", [])
    allowed = {"-trimpath", "-ldflags=-w -s"} if build else {"-v", "./..."}
    if set(options) - allowed or ("script" in config and "parameters" in config):
        raise ValueError("invalid arguments")
    env = {k: os.environ[k] for k in (
        "PATH", "SystemRoot", "HOME", "USERPROFILE", "TEMP", "TMP", "GOCACHE",
        "LOCALAPPDATA", "APPDATA", "GOROOT", "GOMODCACHE"
    ) if k in os.environ}
    settings = config.get("env", {})
    env.update(GOPROXY="off", GOTOOLCHAIN="local", GOWORK="off", GOENV="off",
               CGO_ENABLED=settings.get("CGO_ENABLED", "0"), GOVCS="*:off", GOTELEMETRY="off")
    if build:
        arch = settings.get("GOARCH", "amd64")
        if arch not in ("amd64", "arm64"):
            raise ValueError("unsupported architecture")
        env.update(GOOS="linux", GOARCH=arch)

    def run(*args, **kwargs):
        return subprocess.run(["go", *args], cwd=app, env=env, timeout=180, check=True, **kwargs)

    locks = [app / "go.mod", app / "go.sum"]

    def snapshot():
        return [p.read_bytes() if p.exists() else None for p in locks]

    before = snapshot()
    if before[1] is not None:
        env["GOPROXY"] = "https://proxy.golang.org"
        run("mod", "download")
        env["GOPROXY"] = "off"
    run("mod", "verify")
    if before != snapshot():
        raise ValueError("dependency lock changed")
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "bootstrap"
        if "script" in config:
            env["GOMODCACHE"] = run("env", "GOMODCACHE", capture_output=True, text=True).stdout.strip()
            run_script(app, tmp, config["script"], env)
        if not build:
            args = ["test", "-mod=readonly", "-count=1", "-json"]
            if config.get("trimpath"):
                args.append("-trimpath")
            if config.get("coverage"):
                args.append("-cover")
            if "-v" in options:
                args.append("-v")
            with output.open("xb") as report:
                run(*args, "./...", stdout=report)
            with output.open("rb") as report:
                events = (json.loads(line) for line in report)
                if not any(e.get("Test") and e.get("Action") == "pass" for e in events):
                    raise ValueError("no passing tests")
        else:
            if "script" not in config:
                run("build", "-mod=readonly", "-buildvcs=false", *(options or ["-trimpath"]), "-o", binary, ".")
            if binary.is_symlink() or not binary.is_file() or not 0 < binary.stat().st_size <= 250 * 1024**2:
                raise ValueError("missing or invalid build output")
            info = zipfile.ZipInfo("bootstrap")
            info.create_system = 3
            info.external_attr = 0o100755 << 16
            with zipfile.ZipFile(output, "x") as archive:
                archive.writestr(info, binary.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    if before != snapshot():
        raise ValueError("dependency lock changed")


def package(app, output, arch, verbose=False, trim_tests=False):
    with tempfile.TemporaryDirectory() as tmp:
        # With the flags of the build, tests on the target architecture leave dependencies ready for it.
        phase(app, "test", {"coverage": True, "parameters": ["-v"] if verbose else [], "trimpath": trim_tests},
              Path(tmp) / "report.jsonl")
        phase(app, "build", {"env": {"GOARCH": arch}}, output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("app", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--arch", choices=["amd64", "arm64"])
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--trim-tests", action="store_true", help="only with --arch")
    parser.add_argument("--stage", choices=["build", "test"])
    args = parser.parse_args()
    if args.stage:
        phase(args.app, args.stage, json.loads(os.environ["PHASE_JSON"]), args.output)
    elif args.arch:
        package(args.app, args.output, args.arch, args.verbose, args.trim_tests)
    else:
        parser.error("select --stage or --arch")
