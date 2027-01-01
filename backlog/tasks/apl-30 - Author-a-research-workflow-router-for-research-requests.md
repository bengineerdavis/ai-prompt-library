---
id: APL-30
title: Author a research workflow router for research requests
status: In Progress
created_date: 2026-12-20 23:22
updated_date: 2027-01-01 05:32
dependencies:
- APL-31
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

Research requests currently land on separate skills and prompts with no common
entry point: `research` (parallel evidence gathering and adversarial
validation), `review-best-practices`, the older generic
`prompts/research/research` prompt, `adhd`, and support-specific research. The
maintainer wants one research workflow that classifies the request, uses
grilling and interaction-questioning to check whether the supplied context is
sufficient, and then routes to a specific research approach, an orchestrated
pipeline, or a skill that fits; the same questioning discipline should be
applied to research agents, while detailed workflows and research patterns are
elaborated in their own places.

**Settled identity (APL-31, 2026-12-31).** Author this skill as
**`research-router`** at `skills/research-router/` (the name cleared every
gating namespace in the APL-31 naming decision). Supersession:
`research-router` supersedes and retires the older generic
`prompts/research/research/SKILL.md` as the research entry point — migrate its
confidence and source-authority labeling, primary-source-first, executable
verification-recipe, version/date-pinning, gap-reporting, lead-with-answer, and
narrow/comparative/broad scope-classification behaviors — and **retains**
`skills/research` as the delegated deep research-swarm engine without renaming
or rewriting it. Do not use the token `research`: Matt Pocock's `research`
symlink shadows it in OpenCode.

Ship:

- A new library skill (Skillet `spec.md` + validated rendered `SKILL.md`) that
  acts as the research workflow entry point: frames the question, runs the
  context-sufficiency check with `grilling` and `interaction-questioning`, and
  confirms the research brief before dispatching.
- A routing model covering research approaches and types (for example narrow
  fact lookup, comparative evaluation, landscape/prior-art, adversarial/deep
  swarm, codebase investigation, experiment/prototype, divergent ideation)
  that selects either a specific existing skill or an orchestrated/pipelined
  process; the common router stays small and delegates detailed workflows and
  research patterns to referenced or child workflows.
- A discipline for applying the same grilling and interaction-questioning tools
  against research agents: check each agent's brief and context sufficiency
  before work and interrogate assumptions, findings, and evidence during
  validation.
- Composition and handoff rules for existing skills (`research` if retained,
  `review-best-practices`, `adhd` when its scope is confirmed,
  `interaction-questioning`, `grilling`, and non-research routes such as
  `diagnosing-bugs` or `prototype`), plus evidence labels,
  uncertainty/dissent preservation, and reporting shape.

Constraints:

- Keep the router an entry point/orchestrator; do not hard-code every detailed
  research pattern into the router. Where APL-31 selects an existing research
  skill to replace/rename, record the supersession and preserve useful
  behavior instead of duplicating it. Do not rewrite `review-best-practices`
  or Matt Pocock skills.
- Follow library skill conventions: Skillet spec first, rendered `SKILL.md`
  with pinned `spec_hash`, one `skills/README.md` row, alint validation; use
  `skillify` for authoring.
- Use `review-best-practices` to compare existing research-router and
  orchestration conventions and record rejected options; reuse existing skills
  where they fit.
- Respect each skill's invocation rules: do not claim a user-invoked-only skill
  was called by the model; when a manual step is needed, remind the user what
  is ready and why.
- Depends on APL-31 for the skill name and supersession decision. The
  maintainer currently thinks this may replace an existing research skill
  (possibly `skills/research` and/or `prompts/research/research`) and floated
  `researcher` or `lab` as candidate names; do not render `SKILL.md` until
  APL-31 resolves both. ADHD routing scope also awaits maintainer confirmation
  (global-only option versus explicit opt-in in stamped projects).
- The final part (specific workflows and research patterns) is explicitly
  extensible and can be elaborated in follow-up patterns or references rather
  than fully specified here.
- Author in `ai-prompt-library`; follow the library's distribution gate for
  commit/push/install after the maintainer authorizes the finished skill.

Agreed with the maintainer 2026-12-20: the missing research entry point is a
workflow/router that uses grilling and interaction-questioning for context
checks with the user and research agents, routes to approaches/types or a
specific skill, and delegates detailed research patterns to specific workflows.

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

- [ ] #1 The library skill named by APL-31 exists with spec.md and a validated rendered SKILL.md that frames the research question, checks context sufficiency with grilling and interaction-questioning, confirms the brief before routing, and applies the selected supersession/rename of the existing research skill.
- [ ] #2 A routing model covers research approaches and types (narrow fact lookup, comparative, landscape/prior-art, adversarial/deep swarm, codebase investigation, experiment/prototype, divergent ideation) and selects a specific skill or an orchestrated pipeline, delegating detailed workflows and patterns to extensible references or child workflows.
- [ ] #3 The skill defines applying the same grilling and interaction-questioning discipline to research agents for brief/context sufficiency before work and assumption/finding interrogation during validation.
- [ ] #4 Composition and handoff rules for existing skills, evidence labels, uncertainty/dissent preservation, and reporting shape are documented.
- [ ] #5 The authored skill passes npx -y @sentry/skillet@latest validate skills/<name> --json and scripts/check_skillet_freshness.py, and skills/README.md contains one row for it.
- [ ] #6 backlog-py board shows APL-30 with its full description and every acceptance criterion.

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
