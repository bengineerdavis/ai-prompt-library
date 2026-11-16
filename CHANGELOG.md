# Changelog

All notable changes to this library are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

______________________________________________________________________

## 2026-11-10 — Task store added

### Added

- A `backlog/` task store (backlog-py, prefix `APL`) for this repository, so
  cross-repo work can declare blocking edges and reference the dotfiles `DOT`
  store by id. Full migration of the queue is deferred until the project
  templates are stamped down.

______________________________________________________________________

## 2026-11-12 — Focused structure consultation and reliable Claude eval diagnostics

### Fixed

- `structure-authoring` asks one decision-changing question and waits before
  enforcing genuinely ambiguous artifact ownership, disposition, or exceptions.
  It continues enforcing declared non-destructive contracts without inventing
  exemptions or treating ordinary existing violations as a new ambiguity.
- `scripts/eval-claude` distinguishes tool-schema, credential, timeout, and other
  preflight failures without printing provider diagnostics. Its opt-in isolated
  path uses saved-login OAuth and temporary Skillet configuration for both the
  preflight and eval without changing user or project settings.

______________________________________________________________________

## 2026-11-09 — Installable skill structure and structure authoring

### Added

- Alint rules and pre-commit checks for skill layout, runtime validation, and
  rendered-spec freshness. The alint-managed `AGENTS.md` section is generated
  from those rules. Synthetic policy fixtures cover accepted and rejected shapes.
- `skills/structure-authoring/` — an interactive workflow for turning desired
  repository or artifact structures into executable rules and generated agent
  instructions, using `grill-with-docs`, `interaction-questioning`, and alint.
- A synthetic library example recording the public validation seam, ownership
  boundaries, and observed acceptance/rejection evidence.
- Three structure-authoring eval cases covering filesystem-shape versus
  specialist ownership and consultation for ambiguous migrations, with fixtures
  for mixed-language and skill-library repositories.
- `skills/research/spec.md` and runtime frontmatter, making the existing
  research skill valid for dotagents discovery.

### Changed

- Refreshed stale spec hashes in `interaction-questioning`, `naming`, and
  `review-best-practices` after their specs passed Skillet validation.

- Documented the authoring, validation, and Ansible dotagents update flow.

- Queued the domain-driven authoring workflow and possible future artifact
  template; no combined workflow or skills.sh packaging is implied yet.

- Changed-skill pre-commit checks and a separate full publishing gate. The
  full 13-skill run takes about 7 seconds; changed-file checks take about 0.12
  seconds on this machine. Skillet owns stale-render detection through a thin
  status adapter rather than a second hash implementation.

______________________________________________________________________

## 2026-10-01 — Naming skill added

### Added

- `skills/naming/` — the naming skill with `spec.md`, `SKILL.md`, five eval
  cases, `references/` (namespaces, watchlist, lexicon), and `scripts/check-name`
  (a stdlib-only availability prober with per-session registry config).

______________________________________________________________________

## 2026-09-24 — Escalation-writing specification and research

### Added

- A new spec-only `escalation-writing` skill for clear engineering handoffs and
  coordinated Slack and Intercom drafts. It prioritizes accuracy, humane writing,
  and low question fatigue. Organization references remain replaceable and private.
- A top-level `research/` area preserving public sources, eight issue histories,
  design decisions, and source-review guidance.
- A researched global GitHub CLI permission proposal. No permission changes are
  applied by this proposal.

### Changed

- Refined the escalation-writing spec after the synthetic example: identify the
  recipient and sender for each draft, explain supported next steps, and avoid
  customer promises the sender cannot currently guarantee. Preserve existing
  obligations internally without automatically renewing them.

______________________________________________________________________

## 2026-09-12 — Questioning skill promoted into `skills/`

### Changed

- `prompts/questioning/` moved to `skills/interaction-questioning/`, matching the
  layout the other skillet-flow skills use (`spec.md`, `SKILL.md`, `evals/cases/`)
  and making the skill discoverable by `dotagents` from this repository as a
  source. No skill content changed; version stays 2.3.2. References updated in
  `AGENTS.md`. Path mentions inside historical entries below are left as written.

______________________________________________________________________

## 2026-09-12 — Task tracking adopted; AI-infra work re-homed here

### Added

- `TASKS.md` — the shared work queue, mirroring the dotfiles repository's
  conventions (done-conditions, captures committed immediately, owners named).
- The eval-suite run for this repo's skills, re-homed from the dotfiles repo:
  the skill-promotion eval gate is policy there, so the verdicts feed it.
  Blocked on harness credentials (codex not logged in on the Linux box).
- The recruiter role's adaptation for AI artifacts (it currently screens
  human financial advisors), the spec-authoring skill for AI artifacts
  (agent definitions and skills, with refactor evaluation), the evaluation
  run over existing roles, and the agent→function graduation-threshold
  research ending in a panel-of-judges council decision — all queued from
  the author's 2026-09-12 scoping session.

______________________________________________________________________

## 2026-09-07 — Questioning & Local-Service Procurement Refactor

### Added

- `prompts/services/local-service-procurement/` — new kit (SKILL v0.3.0, README,
  brief template, changelog) for buying local professional services starting from
  natural language; owns the procurement workflow after discovery.
- `prompts/panel-of-judges/roles/specialists/service-provider-due-diligence-advisor.md`
  v0.3.0 — provider-evaluation specialist that proposes gates, evidence checks, and
  call/quote fields without asking user-facing question batches.
- `prompts/panel-of-judges/bundle.advisory-meeting-service-procurement.yaml` —
  advisory-meeting variant composing the advisor with questioning, procurement,
  and deep-research.
- `prompts/skillet/SKILL.md` — Skillet CLI authoring workflow for skills
  (status → spec → rendered skill → evals → validate → dry/baseline evals).
- `prompts/adhd/SKILL.md` — divergent-ideation skill.
- Per-scope changelogs: project (this file), per-skill
  (`prompts/<skill>/CHANGELOG.md`), and per-event
  (`prompts/panel-of-judges/events/<event>/CHANGELOG.md`).
- Commit messages now follow the Scoped Commits format (`<scope>: <description>`,
  <https://scopedcommits.com/>).

### Changed

- `prompts/questioning/SKILL.md` → v2.3.2 — natural-language-first discovery,
  two-sided understanding, goal stack, stakes triage, next-move routing (questions
  are optional), expectation calibration, fatigue protection, understanding
  confirmation, and learning handoffs. Now backed by `spec.md` (Skillet behavior
  contract) and judge-based eval cases for every behavior; `skillet validate`
  passes.
- Local-service-procurement artifacts now compose with Interaction Questioning
  v2.3.2 instead of duplicating discovery logic.

### Fixed

- `prompts/research/research/SKILL.md` — restored YAML frontmatter lost to an
  accidental edit.
- Panel-of-judges bundle variants `with-research` and `factory-review` referenced
  non-existent event directories and hard-failed; they now configure the shared
  `advisory-meeting` event.

______________________________________________________________________

## [Unreleased] — Documentation Reduction Pass

### Summary

Two-session documentation reduction pass across `impromptu/`, `factories/`, `seed/`,
and root. Goal: eliminate redundant READMEs, consolidate scattered setup content,
and give every remaining doc a single clear scope.

______________________________________________________________________

## Session 2 — 2026-04-01 / 2026-04-02 · factories/ and seed/

### Added

- `docs/setup.md` — new file consolidating registry setup, directory layout, factory
  registration instructions, registry JSON entries for all three current factories,
  match threshold guide, and shared troubleshooting; absorbs content previously
  scattered across individual factory READMEs
- `seed/orchestrator/README.md` — new file scoped to orchestrator inputs, outputs,
  which file to run (`.md` vs `.py` vs `.sh`), mode selection, and match thresholds

### Changed

- `README.md` (root) — rewritten as a minimal library entrypoint: one-paragraph
  description, mental model summary, directory map, and routing table; removed
  per-file descriptions, 5-step usage flow, and usage pattern examples
- `QUICKSTART.md` — rewritten to under 50 lines: three usage paths (Perplexity /
  Bash / Python), match confidence table, condensed troubleshooting; removed signal
  algorithm detail, batch examples, and registry format reference (moved to
  `docs/setup.md`)
- `seed/README.md` — expanded from stub (~900 chars) to full subsystem overview;
  now includes one section per component (profile, orchestrator, optimizer,
  factory-builder, role-specializer, strategy registry, factories registry) with role,
  inputs/outputs, and trigger conditions; subsumes content from four deleted component
  READMEs below
- `factories/sentry-support-tutor/README.md` — trimmed from ~8KB to ~3KB; removed
  emoji headers, "What's in This Package" directory tree, registry bash one-liner,
  recommended directory layout, and test queries; added pointer to `docs/setup.md`
- `factories/technical-tutor-for-self-learning/README.md` — trimmed from ~11KB to
  ~4KB; same removals as above; retained comparison table vs `factory-builder-v1`,
  domain types table, failure mode → countermeasure mapping, study plan scoping table,
  and example generation flow
- `factories/wealth-advisor-and-builder/README.md` — renamed from
  `weath-advisor-and-builder-factory-integration-guide.md`; reframed as README;
  trimmed "File Structure Required", "Next Steps", and "Complete Integration Package"
  footer; registry entry moved to `docs/setup.md`

### Deleted

- `docs/download-index.md` (`00-DOWNLOAD-INDEX.md`) — stale asset index with dead
  download link stubs; all useful content absorbed into `QUICKSTART.md` and
  `docs/setup.md`
- `seed/factory-builder/README.md` — content merged into `seed/README.md`
- `seed/optimizer/README.md` — content merged into `seed/README.md`
- `seed/profile/README.md` — content merged into `seed/README.md`
- `seed/specializer/README.md` — content merged into `seed/README.md`
- `seed/versions/README.md` — README for an empty directory; deleted pending actual
  archived content

### Net doc count (session 2)

| Location     | Before | After | Delta  |
| ------------ | ------ | ----- | ------ |
| Root         | 2      | 2     | —      |
| `docs/`      | 2      | 2     | —      |
| `seed/`      | 6      | 2     | −4     |
| `factories/` | 3      | 3     | —      |
| **Total**    | **13** | **9** | **−4** |

______________________________________________________________________

## Session 1 — 2026-04-01 · impromptu/

See `impromptu/CHANGELOG.md` for file-level detail.

### Summary

Refactoring pass on the `impromptu/` prompt directory. Prompt files normalized to
consistent naming conventions and structure; redundant documentation consolidated
or removed; directory brought into alignment with library conventions.

______________________________________________________________________
