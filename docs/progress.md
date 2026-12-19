# Engineering checkpoint

## 2026-12-19 · Native tests and Linux Go ZIP packaging

Initial integration targets `release/0.1.0` from `feature/offline-foundation`.
See the [pull request and checks](https://github.com/flowaxis-dev/runtime-go/pulls?q=is%3Apr+head%3Afeature%2Foffline-foundation) for the exact head and merge candidate. Local scope only. No release or cloud qualification.

Go 1.27.5 sample tests and Linux arm64 packaging. The HTTP sample exercises the archive format only.

Next step — Add normalized arguments, isolated script execution, dependency lock checks, JSON reports and a Lambda handler fixture.
