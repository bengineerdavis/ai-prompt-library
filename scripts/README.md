# Eval helpers

## `eval-claude`

Preflight Claude credentials, then run Skillet evals through the Claude harness.

```sh
scripts/eval-claude --check                 # only the credential preflight
scripts/eval-claude                         # preflight + eval skills/structure-authoring
scripts/eval-claude --skill skills/other    # a different skill
scripts/eval-claude --keyless-oauth --check  # saved-login OAuth; ignore local key
scripts/eval-claude --oauth --check          # compatibility alias for keyless OAuth
scripts/eval-claude --keyless-oauth --project-settings --check  # exclude user settings
scripts/eval-claude --keyless-oauth --project-settings -- --case CASE_ID
scripts/eval-claude -- --baseline --out .eval-results
```

### Why this exists

`skillet eval --harness claude` inherits `ANTHROPIC_API_KEY` from `~/.localrc`.
A stale literal key there **overrides OAuth login**, so the eval fails with
401/timeout even right after `claude auth login`. This wrapper makes the failure
loud and fast (~25 s) with the exact refresh command, instead of a 10-minute
hang.

### Credential resolution order

1. If `ANTHROPIC_API_KEY` starts with `op://`, it is resolved through 1Password
   CLI (`op read`) in memory. Enable app integration and run `op signin` first.
1. Otherwise `~/.localrc` is sourced and its `ANTHROPIC_API_KEY` is used.
1. `--keyless-oauth` unsets `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, and
   `CLAUDE_CODE_OAUTH_TOKEN` after loading `~/.localrc`. This prevents that file
   from reintroducing a credential for the wrapper or its child processes. The
   saved-login OAuth credential can then be used. `--oauth` is its compatibility alias.
   In non-interactive mode, an environment API key takes precedence over keychain
   OAuth; keyless here means no subscription-overriding environment credential.
   Other exports, including `ANTHROPIC_BASE_URL`, deliberately remain unchanged.
   Keyless OAuth selects credentials; it does not provide a clean environment or
   change the configured endpoint. Use `--project-settings` as well when user
   settings cause endpoint or proxy interference.

### Refresh paths

- Replace the literal key in `~/.localrc`, **or**
- Set `ANTHROPIC_API_KEY=op://Vault/Item/field` in `~/.localrc` and run
  `op signin`, **or**
- Run `scripts/eval-claude --keyless-oauth --check` to remove the environment
  credentials for this invocation. If saved-login OAuth also fails, run
  `claude auth login` and verify with `claude auth status`.

`~/.localrc` should be mode `600` (`chmod 600 ~/.localrc`).

### Failure classes and isolated retry

Tool-schema errors are not OAuth expiry. The wrapper reports that class and
withholds raw provider output so credentials, endpoint details, and request
payloads are not echoed. A rejected key retains its key-specific remedy; an
expired OAuth login retains `claude auth login`.

When user settings or a configured proxy cause a non-authentication failure, use
`--keyless-oauth --project-settings` explicitly. The preflight and eval both use
project settings, exclude user settings, and load no MCP servers. For evals, the
wrapper creates a temporary copy of the selected skill and a temporary Skillet
custom-harness configuration, then removes them. Existing root or skill configs
are not changed. The isolation does not modify the configured endpoint or login.
It excludes Claude's user settings; it does not clear non-credential variables
inherited from the parent shell or loaded from `~/.localrc`.

Regression tests use the public `--check` CLI with a fake Claude executable:

```sh
python3 scripts/test_eval_claude.py
```

The live preflight still uses the real installed Claude command. The isolated
eval retains Skillet's disposable workspaces and the built-in Claude harness's
permission bypass; run only on synthetic fixtures you are authorized to evaluate.
