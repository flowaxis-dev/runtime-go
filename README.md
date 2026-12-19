# FlowAxis Go runtime

Development preview. The Go runtime adapter will provide reusable setup, build, test and package workflows. This first slice includes a dependency-free sample HTTP service and local tests; reusable workflows and cloud integration are not implemented yet.

```sh
cd examples/basic/app
go test ./...
go build ./...
```

The sample is not a Lambda handler and does not provision or deploy infrastructure.

## Offline package check

From the repository root with Go 1.27.5 and Python 3.12+ on PATH, run
`python tools/package_go.py examples/basic/app sample.zip --arch arm64`
with a new output path. Run `python -m unittest discover -s tests` for failure cases.
The helper tests natively and builds for Linux with CGO disabled. Use only trusted dependency-free fixtures on disposable runners. Custom YAML and dependency fetching are pending.

## Feature phases

Core supplies the normalized stage as PHASE_JSON and runs the helper with APP OUTPUT --stage test or --stage build. Use Go 1.27.5 on a fresh Linux runner. Dependencies with go.sum download via the Go proxy before verification. Changes to either module file block the job. Tests always run natively across ./... with JSON lines and optional coverage. At least one test must pass. Builds use Linux and the requested architecture. ZIP entries are executable bootstrap files.

A custom build must write /out/bootstrap. A test script is an additional check before mandatory tests. Both run in a pinned Go container with no network, no host socket, a read-only application and module cache, and bounded resources. Use bash with strict error handling. Do not use secrets or run on persistent shared runners. The container boundary applies to scripts only. Go tests still execute consumer code on the disposable runner.
The examples/basic fixture also serves as a read-only external Feature pilot. Its synthetic ECS destination does not connect to a registry or AWS. The push pilot is restricted to the foundation branch.
