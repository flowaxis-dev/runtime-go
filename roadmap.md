# Roadmap

- F3 in PR #1 — Go 1.27.5 test and build phases, JSON reports, lock verification, isolated scripts and Linux ZIP.
- F4 — verify the pinned adapter against Core fixtures on the candidate merge.
- Pending — qualify external dependency policy and the compatibility matrix before v1.
- F7 in review — validate the exact merge candidate and secret scan before enabling required checks.

- Exercise EC2 OCI builds externally while retaining ECS coverage in Core. Registry publishing, deployment and recovery remain unqualified.

- Compare push and PR evidence using a separate reviewer and persistent replay checks before considering reuse.

- Requalify the EC2 build-only pilot on the consolidated Core. Compare the same tree and OCI manifest from push and PR. Keep the adapter pin independent of the consumer.

- Verify the external build-only boundary after the internal Lambda transfer change. Require zero uploads for the EC2 sample on push and PR.

- Recheck EC2 isolation with seven-day Core Lambda retention on push and PR.

- Release flow in use: pull requests and tags are created by Core `flow.yml`.
- In review — `--trim-tests` in `package_go.py`. Next: use it in `lambda-publish.yml` of `cloud-aws` on the ARM64 runner.
