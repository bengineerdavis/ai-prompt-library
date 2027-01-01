---
id: APL-30
title: Author a research workflow router for research requests
status: Done
created_date: 2026-12-20 23:22
updated_date: 2027-01-01 06:32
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

- [x] #1 The library skill named by APL-31 exists with spec.md and a validated rendered SKILL.md that frames the research question, checks context sufficiency with grilling and interaction-questioning, confirms the brief before routing, and applies the selected supersession/rename of the existing research skill.
- [x] #2 A routing model covers research approaches and types (narrow fact lookup, comparative, landscape/prior-art, adversarial/deep swarm, codebase investigation, experiment/prototype, divergent ideation) and selects a specific skill or an orchestrated pipeline, delegating detailed workflows and patterns to extensible references or child workflows.
- [x] #3 The skill defines applying the same grilling and interaction-questioning discipline to research agents for brief/context sufficiency before work and assumption/finding interrogation during validation.
- [x] #4 Composition and handoff rules for existing skills, evidence labels, uncertainty/dissent preservation, and reporting shape are documented.
- [x] #5 The authored skill passes npx -y @sentry/skillet@latest validate skills/<name> --json and scripts/check_skillet_freshness.py, and skills/README.md contains one row for it.
- [x] #6 backlog-py board shows APL-30 with its full description and every acceptance criterion.

<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

### Implementation (2026-12-31)

- Authored `skills/research-router/` via Skillet: `spec.md` (7 behaviors, 4 constraints), rendered `SKILL.md` (136 lines, `spec_hash: a259a09ba706`) with `metadata.version: "1.0.0"` and `supersedes: "prompts/research/research/SKILL.md"`, plus three linked references: `references/routing-model.md`, `references/evidence-and-reporting.md`, and `references/agent-discipline.md`.
- Added one `skills/README.md` row for `research-router`.
- Retired `prompts/research/research/` (deleted `SKILL.md`, `spec.md`, and `references/sources.md`). Its useful behaviors were migrated into the router: narrow/comparative/broad scope classification, confidence (`verified`/`single-source`/`reasoned`) and source-authority (`primary`/`secondary`/`tertiary`) labels, primary-source-first, executable verification recipes, version/date pinning, gap reporting with attributed ranges, and lead-with-answer/comparative-table reporting.
- Kept `skills/research/` as the delegated deep research-swarm engine without renaming or rewriting it. Did not modify `review-best-practices` or any Matt Pocock skill. `adhd` is only offered when the user explicitly opts in or confirms; the router never claims a user-invoked-only skill was called and notes the OpenCode `research` name shadow.
- Verification: `npx -y @sentry/skillet@latest validate skills/research-router --json` returned `"ok": true`; `python3 scripts/check_skillet_freshness.py skills/research-router` exited 0; `alint check` reported all 3 rules passed; `alint test alint-tests --allow-spawn` passed 3/3; pre-commit hooks passed on the changed files.

### review-best-practices record (2026-12-31)

**Requirement:** One research entry point that frames and confirms the brief using grilling and interaction-questioning, routes to existing skills or an orchestrated pipeline, and applies the same discipline to research agents without duplicating detailed workflows.

**Sources consulted:** local library skills (`skills/research`, `skills/review-best-practices`, `skills/interaction-questioning`); installed companion skills (`grilling`, `adhd`, `diagnosing-bugs`, `prototype`); and external skill-routing/orchestration conventions (hierarchical skill routers where the parent owns routing and gate policy while sub-skills own execution; active-vs-passive dispatch; one-level-deep reference files).

**Options and rejection record:**

- **Chosen — small router skill delegating to child skills and one-level references.** Clears the requirement: owns framing, context sufficiency, routing, and execution discipline; keeps detailed routing/evidence/agent protocols in references loaded on demand; reuses existing skills instead of duplicating them.
- **Rejected — fold routing into `skills/research/`.** APL-31 retains `research` as the deep-swarm engine; merging would bloat its contract and, in OpenCode, the bare `research` name is shadowed by the Matt Pocock symlink.
- **Rejected — monolithic skill holding every research pattern.** Duplicates child workflows, violates the router's delegation constraint, and makes the skill exceed the small-entry-point boundary.
- **Rejected — keep improving the old `prompts/research/research/SKILL.md` as the entry point.** APL-31 settled that it is superseded and retired; it lacks routing, grilling/interaction-questioning, and agent interrogation.
- **Rejected — tool/CLI-based manifest router (`skill-router`-style).** This library is distributed as prose agent skills with no integrated runtime dispatcher or manifest dependency; adding one would require infrastructure the library does not ship.

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

Authored the `research-router` entry-point skill with a validated Skillet spec, rendered SKILL.md (spec_hash pinned, supersedes the old generic research prompt), and three on-demand references for routing, evidence/reporting, and research-agent discipline. Retired `prompts/research/research/` after migrating its useful behaviors, kept `skills/research` as the delegated deep-swarm engine untouched, added the README row, and passed Skillet validate, freshness, alint, and pre-commit gates.

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done

<!-- DOD:BEGIN -->

<!-- DOD:END -->
