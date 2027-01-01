---
id: APL-35
title: Mine the retired lore export into repo-native memory
status: To Do
created_date: 2027-01-01 18:04
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

The tracked `.lore.md` export (143 knowledge entries distilled on another machine's lore store) was retired from the repository on 2027-01-01. The content survives in git history before the removal commit and in a verified backup at
`/home/bdavis/.cache/tmp/opencode/lore-backup-20270101-100421.md`
(sha256 `a39410dd0f56bd02b1dca338bc61071d6653c6108ba645236576a5ef49ed27ab`). None of its entries have been folded into repo-native memory (GLOSSARY.md, AGENTS.md conventions, docs/adr/).

Ship:

- An inventory of the 143 entries with a disposition each — glossary term, AGENTS.md convention, ADR candidate, or drop — recorded as a durable document in the repository.
- Accepted entries landed in their dispositioned locations following the repository's conventions.

Constraints:

- Mine from the backup or git history only; do not re-enable lore in this repository and do not run `lore import` here.
- GLOSSARY.md carries definitions only, no implementation detail; ADRs only when a decision is hard to reverse, surprising without context, and the result of a real trade-off.
- Work in a dedicated worktree per repository convention; commit by path; never sweep concurrent-session work.
- Record the disablement decision in this task, not in AGENTS.md.

Agreed with the maintainer 2027-01-01: lore is disabled for this repository and enabled per-repo going forward; the retired export is mined into repo-native memory rather than adopting the other machine's store.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [ ] #1 The inventory document exists in the repository and assigns a disposition to every entry in the retired export (count equals 143).
- [ ] #2 Every entry dispositioned as keep exists in its target location, and every entry dispositioned as drop records the reason.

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
