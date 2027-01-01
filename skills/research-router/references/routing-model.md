# Routing model

Use this table after the brief is confirmed. Pick the lightest route that
answers the confirmed question; combine rows only when the brief genuinely has
multiple stages.

| Research type                  | Signals                                                                    | Default route                                                               | Notes                                                                                                                                 |
| ------------------------------ | -------------------------------------------------------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Narrow fact lookup             | One current fact, version, price, or definition                            | Answer directly; consult a primary source                                   | No research wave. Add a verification recipe if below `verified`/`primary`.                                                            |
| Comparative evaluation         | Two or more concrete options against stated criteria                       | `review-best-practices`                                                     | Route when the user wants a ranked decision and rejected options.                                                                     |
| Landscape / prior art          | Broad or open-ended domain, multiple sources, open scope                   | Library research-swarm engine at `skills/research/`                         | The engine's parallel lanes and adversarial validator own the execution.                                                              |
| Adversarial / deep swarm       | Recommendation needs independent validation, dissent, and counter-evidence | Library research-swarm engine at `skills/research/`                         | Escalate the band only when options, domains, or evidence reach justify it.                                                           |
| Codebase investigation         | Question is about the local repository's current state                     | Read-only codebase lane; `skills/research/` when combined with web research | Cite `repo/path:line`; never leak repo contents into web-facing briefs.                                                               |
| Experiment / prototype         | The question is settled by trying a logical or UI experiment               | `prototype`                                                                 | Define the question the prototype must answer and the evidence it must return. Reuse the validated result; do not keep the prototype. |
| Divergent ideation             | User wants many unusual options, not a ranked survey                       | `adhd` only after explicit user opt-in or confirmation                      | If it is not confirmed, tell the user the skill is ready and how to invoke it; do not claim it was called.                            |
| Bug diagnosis or incident      | Something is broken, throwing, or slow                                     | `diagnosing-bugs`                                                           | Not a research route; hand off instead of producing a research report.                                                                |
| Pure implementation or writing | No factual question underneath                                             | Non-research workflow                                                       | Do not trigger this router.                                                                                                           |

## Orchestrated pipelines

Use a pipeline when one route's output is another route's input:

1. State the stages in order.
1. For each stage, write the handoff contract: input, expected output, and the
   gate that must pass before the next stage starts.
1. Keep the router as coordinator. Do not inline the child skill's procedure.
1. If a stage reveals the brief was wrong, return to the user with the revised
   brief instead of continuing the pipeline.

Typical pipelines:

- **Landscape then comparative decision**: `skills/research/` produces options
  and evidence, then `review-best-practices` ranks them against the user's
  criteria.
- **Research then prototype**: research narrows candidates, then `prototype`
  tests the remaining design question.
- **Hybrid request**: research answers the factual portion; the non-research
  portion is handed to its own skill with the research result as input.

## Fallback

When no route fits, say so, name the closest route, and ask how to proceed.
Never force a request into a route that does not match its question.
