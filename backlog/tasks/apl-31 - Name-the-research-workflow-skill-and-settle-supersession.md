---
id: APL-31
title: Name the research workflow skill and settle supersession
status: To Do
created_date: 2026-12-21 02:02
updated_date: 2026-12-21 02:02
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
APL-30's research workflow/router needs a name and a clear identity before it
can be authored. The maintainer thinks it may replace an existing research
skill (`skills/research` and/or the older generic
`prompts/research/research/SKILL.md`) and floated `researcher` or `lab` as
candidate names, but neither the name nor the supersession is settled. Skill
names also share a runtime namespace with installed agent skills: the existing
`research` skill is shadowed in OpenCode by the Matt Pocock `research`
symlink, so collision checking matters.

Ship:

- A naming decision for the research workflow skill using the `naming` skill:
  clarify the target and distribution, derive gating namespaces for a
  dotagents-distributed skill, apply the five criteria to candidates including
  `researcher` and `lab`, run mechanical availability/collision checks, and
  record the winner with rejected candidates and reasons.
- A supersession decision for existing research artifacts: whether the new
  skill replaces or renames `skills/research`, the older generic
  `prompts/research/research/SKILL.md`, or both; what behavior is retained or
  migrated and what is retired; record the decision in APL-30/APL-31.
- An update to APL-30 carrying the chosen name and supersession so authoring
  can proceed against a settled identity.

Constraints:

- Use the `naming` skill throughout; do not state a name is available or
  recommend one unless the mechanical check cleared every gating namespace
  derived for this distribution. Extend `check-name` namespaces via arguments
  or config rather than editing the skill.
- Check collisions against library skill directories, installed/global agent
  skills (including Matt Pocock's `research` symlink), existing research
  prompts, and any public package/GitHub namespaces that apply to a
  dotagents-distributed skill.
- This is a decision/prerequisite task: do not render `SKILL.md`, rewrite the
  existing research skill, or publish/install anything here. Record durable
  decisions in the task records; leave implementation to APL-30.
- Preserve the handoff path referenced by APL-30; fresh sessions should claim
  APL-31 first and use the `handoff` skill when transferring context.

Agreed with the maintainer 2026-12-20: naming is a prerequisite task in APL
before APL-30; the router may replace an existing research skill, with
`researcher` and `lab` as initial candidates.

Session reference: OpenCode `ses_e86d17045ffe1HLPEq3DR0VSi1` (2026-12-20).
Context/evidence map:
`/home/bdavis/.cache/tmp/opencode/handoff-research-workflow-2026-12-20.md`
(temporary; delete after use).

Fresh-session pickup: claim this task in a worktree from current `main`, read
this task and the linked handoff context map, and call the `handoff` skill when
transferring to another session. The task record and repository artifacts
remain authoritative if the temporary map is gone; delete the map once the work
is complete or abandoned.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A naming decision is recorded using the naming skill: target and distribution, gating namespaces, five-criteria assessment, mechanical check results, collision resolution, and the winning name with rejected candidates including researcher and lab.
- [ ] #2 Gating namespaces for a dotagents-distributed skill are derived and cleared for every recommended candidate, including library/installed-agent collisions such as the existing research skill and Matt Pocock's research symlink.
- [ ] #3 A supersession decision records whether skills/research, prompts/research/research/SKILL.md, or both are replaced or renamed, what behavior is retained/migrated/retired, and where the decision lives.
- [ ] #4 APL-30 carries the chosen name and supersession and depends on APL-31; backlog-py board shows APL-31 with its full description and every acceptance criterion.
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
