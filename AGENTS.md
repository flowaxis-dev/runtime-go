# AGENTS.md

Implement only the Go runtime interface agreed with core. Do not embed cloud credentials, IAM or deployment policy. Build and test exact revisions using locked dependencies and an isolated runner. Do not publish artifacts or tags before approval and CI. Keep examples and tests in this repository. Use PRs and preserve protected branches.

Read roadmap.md and docs/progress.md before changes and update both with scope, verification and remaining work.
Keep native tests mandatory for every script path. Never expose runner credentials to consumer commands.
Preserve the flowaxis-merge result check and the read-only review workflow. Pin shared cross-repository workflows by commit.

Keep the external EC2 image pilot build-only. Core covers ECS independently.

Keep offline reviewer keys outside all consumer workflows.

Keep pilot and consumer on one immutable Core Feature revision. Check both events and their OCI digests before updating the qualification record. Keep historical signatures separate.

Keep the public Core Lambda transfer out of this EC2 pilot. Verify zero uploaded artifacts for both events when updating the Feature pin.

Keep hosted Lambda retention restricted to Core even when the shared Feature retention period changes.
