---
id: APL-30
title: Author a research workflow router for research requests
status: To Do
created_date: 2026-12-20 23:22
updated_date: 2026-12-20 23:22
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
- Composition and handoff rules for existing skills (`research`,
  `review-best-practices`, `adhd` when its scope is confirmed,
  `interaction-questioning`, `grilling`, and non-research routes such as
  `diagnosing-bugs` or `prototype`), plus evidence labels,
  uncertainty/dissent preservation, and reporting shape.

Constraints:

- Keep the router an entry point/orchestrator; do not duplicate or rewrite the
  existing `research`, `review-best-practices`, or Matt Pocock skills, and do
  not hard-code every detailed research pattern into the router.
- Follow library skill conventions: Skillet spec first, rendered `SKILL.md`
  with pinned `spec_hash`, one `skills/README.md` row, alint validation; use
  `skillify` for authoring.
- Use `review-best-practices` to compare existing research-router and
  orchestration conventions and record rejected options; reuse existing skills
  where they fit.
- Respect each skill's invocation rules: do not claim a user-invoked-only skill
  was called by the model; when a manual step is needed, remind the user what
  is ready and why.
- The skill name is not yet chosen (`research-workflow` and `research-router`
  are candidates); confirm it with the maintainer before rendering. ADHD
  routing scope also awaits maintainer confirmation (global-only option versus
  explicit opt-in in stamped projects).
- The final part (specific workflows and research patterns) is explicitly
  extensible and can be elaborated in follow-up patterns or references rather
  than fully specified here.
- Author in `ai-prompt-library`; do not push or install without maintainer
  approval.

Agreed with the maintainer 2026-12-20: the missing research entry point is a
workflow/router that uses grilling and interaction-questioning for context
checks with the user and research agents, routes to approaches/types or a
specific skill, and delegates detailed research patterns to specific workflows.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A new library skill exists with spec.md and a validated rendered SKILL.md that frames the research question, checks context sufficiency with grilling and interaction-questioning, and confirms the brief before routing.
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
