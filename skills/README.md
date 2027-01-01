# Skills

Agent skills authored as **specs with optional evals**, using
[skillet](https://www.npmjs.com/package/@sentry/skillet).

These differ from the conversational skills under
`prompts/panel-of-judges/skills/`. Those are inlined into a bundled session by
`bundle.py` and describe how a role should behave in a meeting. The skills here
are reusable behavior contracts. Rendered `SKILL.md` files provide runtime
instructions; selected skills also carry executable eval cases. A spec-only
directory is an authoring stage, not an installable runtime skill.

## Layout

```
skills/<name>/
  spec.md            required source of truth — Intent / Triggers / Behaviors / Constraints
  SKILL.md           the runtime text an agent loads (rendered from spec.md)
  evals/cases/       optional YAML cases for selected behaviors
  evals/fixtures/    optional starting workspaces for those cases
  references/        optional supporting material loaded when needed
  assets/            optional skill resources
```

`spec.md` is the contract and the thing to review in diffs. `SKILL.md` is
derived from it and pins `spec_hash` so drift is detectable. Every skill
directory needs a spec. A spec-only directory is an authoring stage; it is not
ready to install until its rendered `SKILL.md` validates.

The repository's `.alint.yml` enforces the directory structure and invokes
Skillet for skill validation and render freshness. The pre-commit hook checks
changed skills and refreshes the alint-managed section of `AGENTS.md`; do not
edit that section by hand. Run the complete gate before publishing:

```bash
mise exec github:asamarts/alint@latest -- alint check
mise exec github:asamarts/alint@latest -- alint test alint-tests --allow-spawn
python3 scripts/test_check_skillet_freshness.py
```

The full run currently takes about 7 seconds for 13 runtime skills on this
machine. `scripts/check_skillet_freshness.py` only turns Skillet's status
verdict into an exit code; Skillet owns the hash calculation.

## Working on a skill

```bash
cd skills/<name>
npx -y @sentry/skillet@latest status      # what exists, what is next
npx -y @sentry/skillet@latest validate    # grammar, frontmatter, optional eval artifacts — no LLM
npx -y @sentry/skillet@latest eval        # run the cases through the harness
npx -y @sentry/skillet@latest eval --baseline   # compare pass rates without the skill installed
```

Edit `spec.md` first, then re-render `SKILL.md` and refresh its `spec_hash`
(`status --json` → `.spec.hash`). Behavior names slugify into the ids eval cases
reference, so renaming a behavior means updating its case.

## Referencing a skill from a local environment

Skills distribute through [dotagents](https://github.com/getsentry/dotagents):
`~/.agents/agents.toml` declares the sources — this repo is trusted and
wildcarded — and `agents.lock` pins the resolved commit. dotagents installs
skills into the canonical store `~/.agents/skills/` and symlinks them into each
agent runtime's skills directory; `~/.claude/skills` is itself a symlink to
`~/.agents/skills`.

Because dotagents resolves from this repo's GitHub remote at a commit, a new or
changed skill only installs after it is committed **and pushed**. On a machine
with the dotfiles checkout, update the approved sources through the owning
Ansible topic:

```bash
cd ~/.local/share/chezmoi
./home/dotfiles/executable_run-role.sh dotagents
dotagents list            # confirm the skill is declared
dotagents doctor --fix    # repair wiring if anything looks off
```

The topic trusts and wildcard-declares this library, then refreshes its
installed skills. There is no per-skill version or separate Ansible manifest to
edit. A manual `dotagents install` is the equivalent non-Ansible refresh.

The decision record — dotagents over skills.sh and per-tool config — lives in
`dotfiles/docs/AGENT-ARTIFACTS.md` in the dotfiles repo.

## Skills

| Skill                                               | Purpose                                                                                                                  |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| [aboyeur](aboyeur/)                                 | Reads a repo's own files and generates its `mise.toml`: tools, env, wired tasks, system packages, cross-platform checks. |
| [commit-hygiene](commit-hygiene/)                   | One logical change per commit, message sized to the change, commit by path (renames name both paths), verify afterwards. |
| [interaction-questioning](interaction-questioning/) | Discovers and confirms the user's real goal with adaptive, one-question-at-a-time questioning.                           |
| [lore-plugins](lore-plugins/)                       | Manages the LoreAI OpenCode plugin: install, update, diagnose, and the V1-to-V2 port of `@loreai/opencode`.              |
| [lore-plugins-reference](lore-plugins-reference/)   | The canonical facts about the LoreAI plugin ecosystem (packages, CLI, paths, port, V2 incompatibility).                  |
| [model-fitness](model-fitness/)                     | Decides whether a model is fit for a named role from measurements on the deciding machine, not published benchmarks.     |
| [pii-redaction](pii-redaction/)                     | How to build and review PII redaction tools: deterministic patterns → model pass → leak verification that fails closed.  |
| [plain-english](plain-english/)                     | Edits technical prose to the Google Developer Documentation Style Guide core.                                            |
| [research](research/)                               | Investigates open-ended questions with parallel evidence gathering and adversarial validation.                           |
| [research-router](research-router/)                 | Frames, confirms, and routes research requests to an existing skill or orchestrated pipeline.                            |
| [review-best-practices](review-best-practices/)     | Researches what exists, ranks options against the requirement, records what was rejected before a plan commits.          |
| [structure-authoring](structure-authoring/)         | Turns a desired repository or artifact structure into executable rules, generated agent instructions, and tested checks. |
| [skillify](skillify/)                               | Authors a skill with skillet and lands it in this library, stopping at the dotagents review gate.                        |
| support-escalation                                  | Spec + evals only — the `escalate` behavior contract; no SKILL.md rendered yet.                                          |
| [escalation-writing](escalation-writing/)           | Spec-only writing contract for GitHub, Slack, and Intercom escalation drafts; runtime instructions pending.              |
