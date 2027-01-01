---
id: APL-31
title: Name the research workflow skill and settle supersession
status: Done
created_date: 2026-12-21 02:02
updated_date: 2027-01-01 05:22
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

- [x] #1 A naming decision is recorded using the naming skill: target and distribution, gating namespaces, five-criteria assessment, mechanical check results, collision resolution, and the winning name with rejected candidates including researcher and lab.
- [x] #2 Gating namespaces for a dotagents-distributed skill are derived and cleared for every recommended candidate, including library/installed-agent collisions such as the existing research skill and Matt Pocock's research symlink.
- [x] #3 A supersession decision records whether skills/research, prompts/research/research/SKILL.md, or both are replaced or renamed, what behavior is retained/migrated/retired, and where the decision lives.
- [x] #4 APL-30 carries the chosen name and supersession and depends on APL-31; backlog-py board shows APL-31 with its full description and every acceptance criterion.

<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

### Naming decision (2026-12-31, `naming` skill)

**Target and distribution.** A library agent skill in `ai-prompt-library`, distributed by dotagents from the repo's GitHub remote into the canonical `~/.agents/skills/` store and symlinked into runtime skill directories (`~/.config/opencode/skills/`; `~/.claude/skills` symlinks to `~/.agents/skills/`). It is not a CLI or package, so no binary or two-letter alias namespace applies.

**Gating namespaces derived.**

- Library skill namespace: `skills/<name>/` directories and `name:` frontmatter in `skills/*/SKILL.md` and `prompts/**/SKILL.md`.
- Installed agent-skill namespace: `~/.agents/skills/<name>/`, `~/.config/opencode/skills/<name>/`, and sibling plugin skills loaded by OpenCode (including Matt Pocock's `research` symlink and the adhd plugins).
- Existing research prompts under `prompts/research/`.
- Public package/GitHub brand namespace, probed with `naming/scripts/check-name` defaults (PyPI, crates.io, npm, GitHub popularity scan) plus the naming watchlist, because dotagents resolves from the GitHub remote.

**Mechanical results.**

- Local exact-token scan of `researcher`, `lab`, `research-workflow`, and `research-router` across `skills/`, `prompts/`, `~/.agents/skills/`, `~/.config/opencode/skills/`, and `~/.agents/plugins/`: no exact collisions for any candidate. The existing `skills/research` directory and Matt Pocock's `research` symlink collide only with the token `research`, which no candidate reuses.
- `check-name researcher lab research-workflow research-router` (default namespaces):
  - `researcher` — gate `taken`: npm taken ("Reserved [WIP]"); PyPI `Researcher` 0.4.3 (last upload 2024-05-23, not 541-claimable); GitHub hits include `assafelovic/gpt-researcher` (31,431 stars), `langchain-ai/local-deep-researcher` (9,447), `HKUDS/AI-Researcher` (5,984).
  - `lab` — gate `taken`: crates `lab` (~45M downloads), npm `lab` (test utility), PyPI `lab` 8.11 (last upload 2026-11-10); GitHub hits use "lab" widely.
  - `research-workflow` — gate `taken`: npm `research-workflow` is a direct-domain AI research workflow package (8 `SKILL.md` files + templates + CLI); GitHub `skJack/research-workflow` (279 stars).
  - `research-router` — gate `free`: PyPI, crates.io, and npm all free; GitHub search returns only unrelated low-star repos (\<=20 stars); no watchlist hit.

**Five-criteria assessment (strict legibility).**

- `researcher` — Legibility: a role, not a workflow entry point; strict legibility is ambiguous between doing research and routing it. Metaphor-integrity: promises the skill itself is the researcher, not a router. Ownability: weak generic role word, taken on npm and PyPI. Constellation-distinctness: confusable with `research` and the deep-research siblings. Gate taken. Rejected.
- `lab` — Legibility: too generic; does not say research. Metaphor-integrity: names a place/environment, not a routing workflow. Ownability: taken on all three package registries with large installs. Constellation-distinctness: broad brand and experiment connotation. Gate taken. Rejected.
- `research-workflow` — Legibility: clear domain. Metaphor-integrity: describes a sequence, not routing. Ownability: weak descriptive compound with a direct-domain npm collision. Constellation-distinctness: collides with npm and GitHub `research-workflow` projects. Gate taken. Rejected.
- `research-router` — Legibility: names both the domain (research) and the job (routing). Metaphor-integrity: a router classifies and dispatches, which is exactly the skill's behavior. Ownability: distinct hyphenated compound consistent with house skill naming. Constellation-distinctness: distinct from `research`; avoids the Matt Pocock `research` shadow and sibling collisions. Ergonomics: 15 characters, clear invocation as a skill without needing a CLI alias. Gate free across every derived namespace. Winner.

**Collision resolution.** No collision required resolution for the winner; no registry-name/binary split applies. The winner is `research-router` at `skills/research-router/` (authoring deferred to APL-30).

**Supersession decision.**

- `skills/research` is **retained**, not replaced or renamed. The new `research-router` is the common entry point and delegates deep, open-ended evidence gathering and adversarial validation to `skills/research` as a child engine. Its parallel evidence lanes, sources registry, adversarial validation, and uncertainty/dissent preservation stay authoritative there; the router must not duplicate them.
- The older generic `prompts/research/research/SKILL.md` (with its `spec.md` and `references/sources.md`) is **superseded/retired as the research entry point** by `research-router`. Its useful behaviors are migrated into the router or retained in delegated skills: confidence and source-authority labeling, primary-source-first, executable verification recipes, version/date pinning, gap reporting instead of filling, lead-with-answer, and narrow/comparative/broad scope classification. APL-30 records the supersession in the new skill metadata and retires the old prompt from active use; do not silently drop these behaviors.
- No existing research skill is rewritten or rendered in APL-31; both decisions live in the APL-31 and APL-30 task records.

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

Named the research workflow skill **research-router** using the naming skill: target/distribution and gating namespaces derived for a dotagents-distributed skill, five-criteria assessment and `check-name` mechanical results recorded (rejected `researcher`, `lab`, and `research-workflow`; `research-router` cleared every gating namespace). Supersession settled: retain `skills/research` as the delegated deep research-swarm engine; supersede and retire the older generic `prompts/research/research/SKILL.md` entry point, migrating its labeling/verification/scope behaviors into the router. APL-30 carries the chosen name and supersession and depends on APL-31.

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done

<!-- DOD:BEGIN -->

<!-- DOD:END -->
