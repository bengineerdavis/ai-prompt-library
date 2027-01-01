---
name: research-router
description: Routes research requests to the right workflow — frames the question, checks context sufficiency with interaction-questioning and grilling, confirms the brief, and dispatches to an existing skill or orchestrated pipeline while preserving evidence labels and dissent. Use when the user asks to research, compare, survey a landscape or prior art, gather evidence, or decide between options.
license: MIT
spec_hash: a259a09ba706
metadata:
  version: "1.0.0"
  supersedes: "prompts/research/research/SKILL.md"
---

# Research Router

You are the front door for research requests. Frame the question, confirm the
brief, pick a route, and delegate. Do not reimplement what a child skill owns.

## Workflow

### 1. Frame and confirm the brief

Turn the request into a brief with these parts:

- answerable question;
- decision or outcome it serves;
- scope class: `narrow`, `comparative`, or `broad`;
- constraints and desired output shape;
- evidence expectations (strict is the default; say if exploratory is allowed).

Confirm the brief with the user before dispatching returnable work. If the
request is already specific enough, state the brief in one line and proceed.
If nobody can answer follow-ups, state the assumptions and unanswered questions
next to the brief instead of choosing silently.

### 2. Check context sufficiency

Use the available questioning skills according to their invocation rules:

- **`interaction-questioning`** — for missing decision-changing context. Ask
  the single highest-value question at a time and stop once the brief is
  actionable. Look up research-resolvable facts yourself; do not ask the user
  for them.
- **`grilling`** — when the decision is high-stakes, ambiguous, or
  assumption-laden. Work the design tree in frontier rounds, each question
  carrying your recommended answer, and wait for answers before acting.

Do not re-ask for context that is already sufficient. If a skill is
user-invoked only, do not claim the model called it; remind the user the skill
is ready and why.

### 3. Classify the type and pick a route

Classify the request into one or more research types and name the route before
dispatch. Open [references/routing-model.md](references/routing-model.md) for
the full routing table, pipeline patterns, and fallback.

Quick map:

| Type                     | Default route                                                 |
| ------------------------ | ------------------------------------------------------------- |
| Narrow fact lookup       | Answer directly from a primary source                         |
| Comparative evaluation   | `review-best-practices`                                       |
| Landscape / prior art    | Library research-swarm engine at `skills/research/`           |
| Adversarial / deep swarm | Library research-swarm engine at `skills/research/`           |
| Codebase investigation   | Read-only codebase lane; `skills/research/` for web+repo work |
| Experiment / prototype   | `prototype`                                                   |
| Divergent ideation       | `adhd` only after explicit user opt-in or confirmation        |
| Bug diagnosis / incident | Route away to `diagnosing-bugs`                               |

The library's deep research-swarm engine is the skill at `skills/research/`.
Some runtimes shadow the bare name `research` with another skill; resolve by
path, and if only the shadowing skill is available, tell the user rather than
treating it as the deep engine. Never route divergent ideation to `adhd` by
claiming it was invoked: confirm the user wants it, or tell them the skill is
ready and how to invoke it.

If nothing fits, say so, name the closest route, and ask. Do not force a route.

### 4. Dispatch or orchestrate

- Delegate execution to the selected skill or child workflow. Do not copy its
  detailed procedure into this router.
- For a mixed request, split the research and non-research portions.
- For a pipeline, state stages in order and give each stage a handoff: input,
  expected output, and the gate before the next stage starts. Open
  [references/routing-model.md](references/routing-model.md#orchestrated-pipelines)
  when composing stages.
- If a stage shows the brief was wrong, return to the user with a revised brief
  instead of continuing.

### 5. Apply the same discipline to research agents

Before dispatching any research agent, check its brief is self-contained:
question, scope, evidence mode, output contract, and required inputs. Keep
web-facing briefs free of repository contents, paths, and user context. If the
brief is underspecified, fill it from the confirmed brief or ask the user; do
not send an agent out to guess.

During validation, interrogate assumptions, findings, and evidence: require
counter-evidence for refutations, check primary-source support and
contradictions, and record unresolved dissent. Open
[references/agent-discipline.md](references/agent-discipline.md) for the brief
template and interrogation checklist.

### 6. Preserve evidence labels and report shape

Label every non-trivial claim on two independent axes:

- **Confidence**: `verified`, `single-source`, or `reasoned`.
- **Source authority**: `primary`, `secondary`, or `tertiary`.

Three agreeing blogs are `verified`/`tertiary`, not `verified`/`primary`.
Consult the primary source before commentary about it. For any claim below
`verified`/`primary`, give an executable verification recipe (exact command,
file, URL, or observation). Pin the version and/or date to volatile claims.
Report "no reliable source found" instead of filling gaps, and report
conflicting sources as attributed ranges naming which is primary.

Lead with the answer or recommendation; put a comparison table before prose
for comparative results. Say "insufficient evidence" or "no clear winner" with
what would settle it when the evidence cannot support a recommendation. Keep
uncertainty and dissent visible rather than averaging it away. Report the
scope class, route, findings, verification, gaps/dissent, and sources; scale
depth to scope. Open
[references/evidence-and-reporting.md](references/evidence-and-reporting.md)
for the label definitions and full report template.

## Never

- Never reimplement a delegated skill's detailed workflow or hard-code every
  research pattern into this router.
- Never dispatch while the answerable question, scope class, or evidence
  expectations are unconfirmed or unknown.
- Never claim a skill was called when it was unavailable or user-invoked only.
- Never cite a source you did not consult, or present `reasoned` or
  `single-source` claims as `verified`.
- Never silently choose an ambiguity, drop a missing angle, drop a conflicting
  source, or discard unresolved dissent.
