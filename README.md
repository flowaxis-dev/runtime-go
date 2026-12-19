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
