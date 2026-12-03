---
id: APL-24
title: Report Claude eval preflight failures by their actual error class
status: Done
created_date: 2026-11-12 21:36
labels:
  - eval
  - claude
  - diagnostics
references:
  - scripts/eval-claude
  - scripts/eval-claude-isolated
  - scripts/test_eval_claude.py
  - scripts/README.md
updated_date: 2026-12-03 16:19
orchestration:
  status_key: todo
  idempotency_key: pr12-merged-release-20261203
  version: 2
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

Why: the original wrapper follow-up, then numbered TASK-234, is absent from the authoritative APL store after its migration. A valid OAuth session produced a tool-schema error through a configured proxy, but scripts/eval-claude incorrectly reported an OAuth-refresh failure.

Ship:

- Error-class-specific, redacted preflight diagnostics and an explicit keyless OAuth interface that preserves --oauth as an alias.
- An opt-in project-settings isolation path covering both preflight and the actual Skillet eval, without changing user/project configuration.
- Regression tests through the public wrapper CLI, plus documentation of the supported path and its boundaries.

Constraints:

- Do not print credentials, private endpoint addresses, credential files, or provider request payloads.
- Do not silently change the configured endpoint or global Claude settings.
- Preserve the built-in Claude harness unless isolation is explicitly selected; preserve low-effort parity.
- Forward Skillet arguments without passing the wrapper's literal -- separator into case selection.
- Use a temporary skill copy and harness config for isolated evals; do not leave .skillet.yaml in the authored skill.

The maintainer chose keyless OAuth with --oauth retained as a compatibility alias 2026-11-11. Recreated under the APL prefix 2026-11-12 because the old TASK-234 record cannot be found.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [x] #1 Tool-schema responses are not labeled OAuth expiry, and the wrapper names the error class and supported retry without exposing sensitive configuration.
- [x] #2 Public-CLI regression tests cover schema errors, actual OAuth expiry, rejected keys, successful preflight, error-class precedence, redaction, and isolated eval wiring.
- [x] #3 python3 scripts/test_eval_claude.py passes.
- [x] #4 A real isolated credential preflight succeeds through scripts/eval-claude --keyless-oauth --project-settings --check, while any default-path provider/configuration blocker is explicitly recorded.

<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

Implemented keyless OAuth as the explicit primary flag with --oauth retained as a compatibility alias; API-key, bearer, and explicit OAuth environment credentials are removed for that process only after loading ~/.localrc. Error classes distinguish rejected keys, actual authentication expiry, tool-schema failures, timeouts, and other non-authentication failures without printing raw provider diagnostics. --project-settings isolates both preflight and the real Skillet eval through a temporary custom harness, preserves low-effort parity, and removes temporary configuration. Fourteen public-CLI tests pass on the worktree, including timeout, local-file credential, and non-credential endpoint-preservation regressions. Following review job 119 finding 1, the documented contract explicitly separates keyless OAuth credential selection from --project-settings endpoint isolation; non-credential ~/.localrc exports remain unchanged. Live keyless project-settings preflight succeeds. The real default path still rejects tool schemas through the configured provider/proxy and is reported as such, not as OAuth expiry. No global Claude settings or authored .skillet.yaml changed.
2026-11-21: Reopened with maintainer authorization to commit the preserved review-119 response, rebase the unpublished branch onto current main, and validate/review before any merge.
2026-12-02: Preserved branch replayed as pr2-eval-followups-rebased onto origin/main e81b214; eight commits, zero behind. Review of the aggregate 12-file diff found no actionable defects. Fourteen public-CLI tests, scoped pre-commit, Skillet validation/freshness, and live keyless project-settings preflight pass. The original dirty delivery worktree is preserved; its Lore, AGENTS.md, and .scratch files were not stashed or restored. Branch is awaiting maintainer merge approval, not yet merged or published.
2026-12-03: PR #12 merged to main as 0055fe8. Fourteen public-CLI regression tests, live keyless project-settings preflight, scoped pre-commit, and aggregate review passed on the rebased delivery. The merge preserves the original dirty worktree; only the clean rebased branch is eligible for post-merge cleanup.

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

Delivered redacted error-class reporting, explicit keyless OAuth, and an opt-in isolated eval path with public-CLI regression coverage.

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done

<!-- DOD:BEGIN -->

<!-- DOD:END -->

## Run History

<!-- SECTION:RUN_HISTORY:BEGIN -->

<!-- RUN_HISTORY_ENTRY:BEGIN -->

```yaml
event_id: run-eafe0f846f2547b5a76711c21e6e35d2
type: claim_task
actor: opencode-pr2-readiness-20261121
timestamp: '2026-11-21T18:03:26.610127Z'
result: succeeded
idempotency_key: pr2-readiness-20261121
task_id: APL-24
from_status: todo
to_status: inprogress
metadata:
  lease_ttl_seconds: '7200'
```

Finish preserved review-119 response, rebase unpublished branch, and validate/review before merge.

<!-- RUN_HISTORY_ENTRY:END -->

<!-- RUN_HISTORY_ENTRY:BEGIN -->

```yaml
event_id: run-7d42916a8e11438e83f028ec67f5acf7
type: release_task
actor: opencode-pr2-readiness-20261121
timestamp: '2026-12-03T16:21:04.170004Z'
result: succeeded
idempotency_key: pr12-merged-release-20261203
task_id: APL-24
from_status: inprogress
to_status: todo
```

Merged PR #12 as 0055fe8; validation complete.

<!-- RUN_HISTORY_ENTRY:END -->

<!-- SECTION:RUN_HISTORY:END -->
