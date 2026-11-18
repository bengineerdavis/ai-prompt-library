---
id: APL-29
title: Build an impact-graph skill that simulates a decision's downstream effects before committing to it
status: To Do
created_date: 2026-11-18 21:41
updated_date: 2026-11-18 21:42
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

A decision record states what changes; it rarely states what that change
reaches. The graph gets built after the fact, if at all, so the edges that
would have altered the design are discovered too late to alter it. The author
asked for a reusable skill that produces the graph **before** the decision
commits, callable from other skills or directly.

**Worked example — the evidence for this task (dotfiles `decision-7`, 2026-11-18).**
A decision was written and committed, then a graph was built on request. Four
layers, every edge grepped or probed, each marked verified or expected. Three
findings changed the design after the decision had already landed:

- **A probe overturned the premise.** Chezmoi was assumed to deploy empty
  directories and leave populated ones alone. Probing showed it **creates but
  never removes** — undeclaring an empty directory leaves it in place. So it is
  a create-only owner: it can assert a shape but cannot retract one. Reasoning
  alone would have recorded the wrong ownership semantics.
- **A silent-failure chain inverted the design.** Four consumers (catalogue,
  gita's path-keyed CSV, worktree gitdir pointers, lore's cwd-based project
  resolution) all fail *silently* on a shape change, one destructively. That
  turned a post-hoc validator into a pre-move gate.
- **The check's own blast radius surfaced two holes.** Chezmoi is the driver,
  not a topic, so nothing establishes that the declared shape is applied before
  the app-tier check runs; and `~/code` itself is undeclared, so a shape
  declaration presumes a root nothing creates.

A later pass under `interaction-questioning` — asking the graph what it had
assumed rather than what it had proved — caught that the graph itself had
overstated one probe. That self-interrogation step is part of the ask, not an
addition to it.

Ship:

- A new skill in this library (spec.md first, rendered SKILL.md) that builds an
  impact graph for a stated decision: declare → consume → what moves silently →
  the change's own blast radius, with every edge marked verified or expected and
  every unverified edge left visibly unverified
- A cost gate answering *when is the graph worth building*: a ranked decision
  procedure agreed via `review-best-practices` and `research`, calibrating
  against the `adhd` skill's existing pre-flight (open-ended, high-stakes, open
  phrasing) rather than inventing a second, competing gate
- An **adhd-lite** path — a cheaper ideation tier for the cases where the full
  `adhd` spawn is unjustified but a single direct answer is too narrow — with
  the boundary between the three tiers (direct answer / adhd-lite / full adhd)
  stated as a rule, not a judgment call
- Pairing guidance: which existing skills invoke it (`adhd`, `grilling`,
  `research`, `codebase-design`, `backlog-task`) and at which point in their
  flow, plus what the skill returns to its caller
- Evals in `evals/cases/`: at minimum, poison a decision statement so the
  overwrite-safety defect is only visible by probing, and assert the skill
  probes and marks the edge verified-vs-expected rather than reasoning from
  memory. Add the `decision-7` scenario as a regression case that fails if the
  skill omits the create-only-ownership probe
- A subjective grading rubric the author applies by hand: what makes a graph
  useful, what makes it noise, and the cost/benefit signal for promoting it to
  a default step
- Generalization section: the shape of the question, not the chezmoi instance —
  what changes about the method when applied to a schema migration, a public
  API surface, a permissions model, or a release policy

Constraints:

- `spec.md` is the contract and `SKILL.md` is rendered from it; the repo's
  alint rules (`installable-skills-are-valid`, `rendered-skills-match-their-spec`)
  gate this, and a spec-only directory is an authoring stage, not a shippable
  artifact
- The graph method has been validated once, on one decision, by one session.
  One trace does not establish that the layer structure generalizes — the
  generalization section states what has been verified and what is extrapolated
- Selectively paired: the skill must be usable directly and from other skills,
  but must not fire automatically on every decision — the cost gate exists to
  prevent exactly that
- The `adhd` skill is user-invocable and expensive (roughly 10 agent calls,
  5–10x a single answer); the lite tier must be meaningfully cheaper than it,
  not a renamed version of it
- Evals gate on observable behaviour (a probe was run, a mark was made), not on
  prose quality; the subjective rubric is separate and explicitly the author's
- Reference the standing evidence-discipline rules this skill depends on: verify
  claims against sources rather than memory, and never invent a probe result

Decision 2026-11-18: the graph is built before commitment, not after. The author
also asked for a cost gate rather than blanket use, so the skill carries its own
triage instead of being folded into every decision flow.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [ ] #1 A skill spec.md exists that defines impact-graph construction across the four layers (declare→consume, what moves silently, the change's own blast radius, and the decision's reversibility), with every edge marked verified or expected in the required output
- [ ] #2 The skill states the cost gate as a ranked decision procedure calibrated against the adhd skill's open-ended/high-stakes/open-phrasing pre-flight, rather than introducing a second unlinked gate
- [ ] #3 An adhd-lite tier is defined with an explicit cost boundary separating it from both a direct answer and full adhd, and is measurably cheaper than the ~10-agent-call adhd run
- [ ] #4 Pairing guidance names each invoking skill (adhd, grilling, research, codebase-design, backlog-task), the point in its flow where the graph fires, and the artifact returned to the caller
- [ ] #5 Eval cases exist covering an overwrite-safety defect visible only by probing, and a decision-7 regression case that fails when the create-only-ownership probe is omitted
- [ ] #6 The evals gate on observable behaviour (a probe ran, an edge was marked) and never on prose quality
- [ ] #7 A subjective grading rubric exists, stated as the author's by-hand judgement, separating a useful graph from noise and naming the cost/benefit signal for promotion to a default step
- [ ] #8 The generalization section separates what is verified from what is extrapolated, and describes method changes for a schema migration, public API surface, permissions model, and release policy
- [ ] #9 Rendered SKILL.md validates against spec.md: uvx --from @sentry/skillet skillet verify (or the repo's alint rendered-skills-match-their-spec) passes
- [ ] #10 The library board lists APL-29 with the full description and every criterion: uvx --from backlog-md-py backlog-py board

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
