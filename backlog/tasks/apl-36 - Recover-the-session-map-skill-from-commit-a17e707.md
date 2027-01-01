---
id: APL-36
title: Recover the session-map skill from commit a17e707
status: To Do
created_date: 2027-01-01 18:04
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

The `session-map` skill was authored and validated 2026-11-11/12 in this repository, but its commit (`a17e707`, "session-map: add evidence-backed session inventory") is not on `origin/main` and the directory is absent from the current tree; the commit remains reachable locally. The `skills/README.md` table on current main has no session-map row.

Ship:

- `skills/session-map/` restored to the tree with `spec.md`, `SKILL.md`, and `references/collection.md` from commit `a17e707`.
- The `skills/README.md` table row restored.
- Skillet validation passing on the restored skill.

Constraints:

- Keep the original spec content unless the current alint/skillet gates require changes; re-pin `spec_hash` after any formatter run, last.
- Commit by path; never sweep concurrent-session work (`skills/backlog-task/spec.md` and the APL-32/33/34 task files belong to another session).
- Stop at the distribution gate: no push and no `dotagents install` without maintainer authorization.

Agreed with the maintainer 2027-01-01: recover the skill rather than abandon it.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [ ] #1 `skills/session-map/` exists with the three artifacts from commit `a17e707`.
- [ ] #2 `skills/README.md` contains exactly one session-map row.
- [ ] #3 `npx -y @sentry/skillet@latest validate skills/session-map` reports Valid and `python3 scripts/check_skillet_freshness.py skills/session-map` exits 0.

<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done

<!-- DOD:BEGIN -->

<!-- DOD:END -->
