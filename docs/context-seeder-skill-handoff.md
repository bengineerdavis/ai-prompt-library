# Handoff: context-seeder skill (working name)

Written 2026-12-31 from the queuekeeper arc
(`~/code/try/backlog-md-py-demo`, TASK-29 and its lineage). This file is
the input for a `backlog-task` authoring session: it distills what the
arc proved, names the design space, and marks the open questions with
safe defaults. The outcome is either a spec'd skill or an agentic
plugin that seeds projects from a session's context and carries a
project's context into forks or extractions — eventually installable
through ccc into an agent's global state.

## The two scenarios

1. **Seed a new project from a current session's context.** The
   session that decided "this becomes its own tool" holds decisions,
   findings, verified facts, task lineage, and open questions. The
   artifact is a context package the destination repo carries from its
   first commit, so tasks there (grilling, review, building) start
   with the full picture and no archaeology.
1. **Include a project's context when forking or extracting.** When a
   third-party tool gets forked, or a piece is extracted from a larger
   repo, two context streams must travel together: the upstream state
   (version, license, why forked, what we changed) and the local
   project's lessons. The seeder captures both.

## What the arc proved (evidence, not opinion)

The extraction exercise is TASK-29 in the demo queue; its
acceptance criteria are the transferability bar:

- **Distill, do not copy.** The new repo carries the model (FoW
  transactions, guard layers, single-writer-per-branch, ADE state
  mapping, glossary vocabulary). The source archive keeps the evidence
  (task notes, run logs). A lineage record connects them: inherited
  tasks named, each with a pointer that resolves into the source's
  `backlog/completed/`.
- **Verified-facts lists are the highest-value artifact.** The demo
  HANDOFF carries "Verified tool facts. Do not probe these again" —
  recorded probes with dates and versions. A seeder that captures
  these saves every future session the re-probing.
- **Ground rules that bite travel with the context.** The demo
  HANDOFF's "Rules that bind" section (queue writes through the
  worker; one session, one worktree, one branch) is what a fresh
  session violates first without it.
- **The transferability bar is testable.** TASK-29's AC: "a reviewer
  reconstructs the single-writer model, the guard layers, and the ADE
  bind points from the new repo's docs alone, without opening the
  demo repo." That sentence is the eval seed for the skill.
- **Ambiguity is marked, not resolved.** Every open decision in the
  task records carries a safe default and an owner. The seeder must
  emit decisions the same way.
- **ccc stamps the destination.** The python-agentic stack
  (python base + agentic overlay) composed and validated with 19
  checks (probe: `~/.cache/tmp/opencode/ccc-agentic-probe/qk-scratch`).
  Non-interactive copy needs every question answered in the catalog
  plus `--yes`; the overlay renders AGENTS.md, agents.toml, and docs/
  but no backlog/ — the queue initializes in-repo.

## The HANDOFF convention (the artifact shape to emit)

The demo's `HANDOFF.md` pattern, which a fresh or compacted session
reads top to bottom:

1. What the project is, and the state of the larger arc.
1. Where things live (paths, desks, worktrees, archives).
1. First five minutes (the exact check commands, expected outputs).
1. Verified tool facts — do not probe again (each with date/version).
1. The model, in brief (with pointers to the full docs).
1. Open items, each with owner and state.
1. Rules that bind (with a pointer to the full text).

For a fork or extraction, add: upstream name/ref/license, the delta
rationale, and the provenance pointer back to the source repo.

## Skill or plugin (grill question, lean skill)

- **Skill** (`skills/<name>/SKILL.md` + `skills/<name>/scripts/`):
  model-invoked, no runtime. Fits capture-as-workflow — the agent
  gathers, distills, writes, and verifies using instructions plus
  scripts. This repo's convention; the alint gates
  (`installable-skills-are-valid`,
  `rendered-skills-match-their-spec`) already enforce quality.
- **Plugin** (opencode plugin): code with hooks. Only needed if
  seeding must fire automatically (a session-close hook) or needs
  tool integration a skill cannot reach.
- Lean: **skill with scripts**; promote to a plugin only when a hook
  requirement is proven. A thin CLI wrapper, if wanted, belongs in
  the dotfiles repo per AGENTS.md.

## ccc integration (eventual)

- Skills distribute through dotagents into `~/.agents/skills/` — the
  global state of a given agent.
- ccc's overlay mechanism declares capabilities (the probe used
  `capabilities: [agent-guidance]`); a skill-seeding overlay is the
  natural vehicle: stamped projects get the seeder skill from day
  one, and every future extraction runs with it installed.
- The seeder skill itself must be ccc-installable — that is the
  distribution contract, not an afterthought.

## Design questions to grill (safe defaults attached)

1. **Trigger discipline.** When does seeding fire? Safe default:
   explicit invocation only; the session proposes, the maintainer
   decides. Never auto-seed on session close.
1. **Completeness versus noise.** What is enough context? Safe
   default: the HANDOFF shape above plus verified facts plus lineage;
   cap the package (order of a few hundred lines) and point at
   sources for the rest.
1. **Where artifacts live.** Safe default: the destination repo
   carries the package (HANDOFF.md at its root); the library keeps
   only the skill.
1. **Secrets and PII.** Session context may carry credentials,
   paths, and personal data. Safe default: a redaction pass
   (`pii-redaction` skill) runs before anything leaves the session
   directory; the seeder fails closed without it.
1. **Provenance pointers, bidirectional.** Source points at the
   destination, destination points at the source. Safe default: a
   pointer line in each repo's HANDOFF or spec, written in the same
   change.
1. **Verification.** The reconstruct-without-source bar becomes a
   skillet eval: given the destination repo's docs only, can a fresh
   session answer the model questions the source could? Safe
   default: one eval per seeded artifact type.
1. **Naming.** The skill's name goes through the `naming` skill
   before first commit; candidates should avoid the word "handoff"
   (the artifact is broader: capture, distill, seed).

## Seed task records (ready to lift into APL tasks)

- **Spec the context-seeder skill.** Ship: the skill spec (trigger,
  inputs, artifact shapes, redaction gate, verification eval);
  the two scenarios as BDD scenarios. AC: the spec answers every
  grill question above with a decision or a marked default.
- **Build the capture scripts.** Ship:
  `skills/<name>/scripts/` collecting the session's queue state,
  verified facts, decision records, and lineage into the package
  shape. AC: the script runs on the demo repo and produces a package
  that passes the reconstruct-without-source check.
- **Make it ccc-installable.** Ship: the overlay or stack entry that
  installs the skill into an agent's global state. AC: a stamped
  probe project has the skill present and invocable.

## Pointer map

- Demo repo: `~/code/try/backlog-md-py-demo` — TASK-29 (extraction),
  TASK-27/28 (inherited design tasks), `HANDOFF.md`, archived notes
  in `backlog/completed/`.
- Stamping layer: APT-79 in
  `~/code/projects/personal/templates/agentic-project-template`
  (carries the governance workflow into stamped projects).
- This repo: `skills/backlog-task/` (the task-shape contract),
  `skills/pii-redaction/` (the redaction gate),
  `skills/naming/` (the naming check), alint gates in `alint-tests/`.
