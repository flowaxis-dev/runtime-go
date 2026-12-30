# Engineering checkpoint

## 2026-12-19 · Native tests and Linux Go ZIP packaging

Initial integration targets `release/0.1.0` from `feature/offline-foundation`.
See the [pull request and checks](https://github.com/flowaxis-dev/runtime-go/pulls?q=is%3Apr+head%3Afeature%2Foffline-foundation) for the exact head and merge candidate. Local scope only. No release or cloud qualification.

Go 1.27.5 sample tests and Linux arm64 packaging. The HTTP sample exercises the archive format only.

Next step — Add normalized arguments, isolated script execution, dependency lock checks, JSON reports and a Lambda handler fixture.

## 2026-12-19 · F3 integration

PR #1 now separates build and native test, checks locks, and exercises isolated scripts in CI. Local checks cover failures, empty tests and changed locks. Core owns the Lambda fixture and ZIP acceptance. Next verify cross-repository pins on each adapter update.
CI caught an empty stdin on the container invocation. Keep interactive stdin enabled without a TTY and test an explicit nonzero exit.

## 2026-12-19 · F7 governance

PR #1 verifies merge parents, route, secrets and applicable checks. Review the latest flowaxis-merge job on the current candidate. No ruleset was changed and no major version was published.
The basic HTTP example exercises ECS image building through the pinned Core Feature workflow from another repository. The candidate workflow uses the earlier qualified runtime revision and does not depend on this caller.

The current pilot uses examples/basic for EC2 on push and PR at Core d0b7aeb57c82f740510f7269b5f149285ee2e15f. The Core matrix keeps the ECS build. Only the service declaration changed in the sample. Both runs build an image without publishing it.

Core 2af7fd5fd42ef85bd8a59a4e9867cce66e786b18 pilot on push and PR. Compare the OCI manifest from two uncached builds with independent local bytes. The reviewer signs outside CI. No deployment or upload.

Requalify push and PR at Core 2e902953d1596829cfc740afa7e42e0c2534695a. The updated compatibility matrix includes simulated Python delivery. Evidence from earlier pilots cannot authorize reuse.

## 2026-12-20 - Consolidated Core pilot

Push and PR use Core cf5ffa16945015d44cba4237f7f8cf075ae3e500 for the existing examples/basic Go, EC2 and OpenTofu fixture. The Core adapter reference stays unchanged. Compare the two fresh candidate records and check the event, tree, configuration, locks, tool matrix and manifest. This run grants no publishing or deployment authority. Earlier signatures remain historical.

## 2026-12-20 - Verify external isolation

The EC2 push and PR workflows pin Core 6ad2e54e3eca43b1f5c6ea2f4716c8206a7263b7. This consumer runs outside the Core Lambda fixture. Check both OCI records and confirm that both Actions runs produced zero uploaded artifacts. The Go implementation and its independent adapter pin are unchanged.

## 2026-12-20 · Core retention boundary

Both events pin Core 77a8de5317d3498bc2221a6aaa53feb076cdeb1d. Only the internal Lambda retention changed. Recheck both OCI manifest digests and the empty artifact inventories for this external EC2 fixture.

## 2026-12-26 · Core pin

The Core reusable workflows in this repository are pinned to the commit of v2.1.0, `f1f4c97c6bd4cab9e2c6f4884ad33e305330a731`. Verified by the pull request checks only. No cloud qualification.

## 2026-12-26 · Release flow

`release-flow.yml` calls the flow of Core `v2.1.0`: it opens the pull requests from a change to `release/X.Y.Z` and from there to `main`, and the merge into `main` creates the tag. People only merge. The first tag of the flow in this repository is `v1.0.1`. No library code changed.

## 2026-12-29 · GitHub App in the release flow

`release-flow.yml` and the review check use Core `v3.0.0`. The pull requests of the flow are opened with a token of the GitHub App in `FLOW_APP_CLIENT_ID` and `FLOW_APP_PRIVATE_KEY` instead of `FLOW_TOKEN`, so their checks start without a click. Without the App the run fails and says what is missing. The tag still uses `GITHUB_TOKEN`.

## 2026-12-30 · Tests with the flags of the build

`package_go.py --arch` takes the optional `--trim-tests`. One run each on GitHub runners with four CPUs, with a module that uses the AWS SDK, took 71 s on x86-64, 49 s on ARM64 and 22 s on ARM64 with the option, with identical ZIPs. Nothing is stored between runs. The checks now run on both architectures. Remaining: `cloud-aws` passes the option in `lambda-publish.yml` when the caller picks the ARM64 runner.
