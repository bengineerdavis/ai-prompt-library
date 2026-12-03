---
id: APL-28
title: Reconcile dirty worktrees and prune after approved merges
status: To Do
created_date: 2026-11-16 00:46
dependencies:
  - APL-26
labels:
  - worktrees
  - lifecycle
priority: high
updated_date: 2026-12-03 16:22
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

Several worktrees contain unpublished or actively changing work, while merged worktrees and stale registrations have accumulated. Worktree cleanup needs an explicit lifecycle and disposition for each remaining checkout.

Ship:

- An inventory assigning every remaining worktree an owner or explicit ownership ambiguity, with an evidence-based disposition of reconcile, preserve, or explicitly abandon.
- Reconcile each dirty worktree through its owning task so its intended artifacts are reviewed, merged to main with maintainer approval, and verified before its worktree is pruned.
- A short task-lifecycle pointer requiring one writer per worktree and post-merge cleanup after review and approval.

Constraints:

- Preserve staged, modified, and untracked work; never use force removal or treat another session's claim as permission to edit or discard it.
- Check claims and running processes, then recheck status immediately before removal; an expired claim does not make uncommitted work disposable.
- Lore import covers conversations across project worktrees, but does not preserve uncommitted files. Do not use import as a backup substitute.
- Keep merged branch deletion separate from worktree removal. Do not mutate main, merge feature work, or publish changes without explicit approval.
- Prune a worktree only after its intended work has merged to main, passed review, and received explicit maintainer approval. Recheck its status immediately before removal; a merged branch with Lore-only churn is not clean to prune.
- Record overlapping implementations and generated .lore.md/AGENTS.md changes separately from the intended feature artifacts; do not overwrite or restore them as part of routine cleanup.

Agreed with the maintainer 2026-11-15: cleanup must account for dirty worktrees, and worktrees must be pruned only after successful merge to main, post-review and approval.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [ ] #1 The inventory names the disposition and owner or ownership ambiguity for every remaining worktree, including the two PR-2 locations and the privacy experiment worktrees.
- [ ] #2 Each dirty worktree has a linked task record for its intended artifact, a review-and-merge route, and a post-merge pruning condition.
- [ ] #3 The lifecycle pointer requires one writer per worktree and cleanup after successful merge, review, and maintainer approval.
- [ ] #4 backlog-py board shows this task with its full description and acceptance criteria.
- [ ] #5 The final worktree inventory contains no unexplained dirty or missing checkout and every removed worktree has merge, review, approval, and clean-status evidence.

<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

2026-11-15/16 inventory after approved cleanup:

- `implement-apl-21`, `pii-redaction-streaming`, `pii-redactor-skill-home`, and `precommit-full-tree-repair`: merged and clean; worktrees removed with `wt remove --foreground --no-delete-branch`, branches retained. Five missing registrations pruned after `git worktree prune --dry-run -v`.
- `roborev-opencode-config`: PR #8 merged; the worktree later acquired Lore/AGENTS changes. Preserve until those generated changes settle, then remove the clean worktree without deleting the branch.
- `ai-prompt-library-pr2-final-check`: active PR-2 owner for APL-23/APL-24, with seven unpublished commits at last inspection. Its owner must finish, review, and obtain merge approval before pruning. Do not edit or commit its `.lore.md`, `AGENTS.md`, or `.scratch/` changes here.
- `6034bd/pr2-eval-followups`: detached, dirty older PR-2 snapshot with overlapping implementation and unrelated skill edits. Preserve as evidence until its unique uncommitted work is compared with the active PR-2 branch. Only then choose merge, archive as a patch, or explicitly abandon; no silent removal.
- `privacy-fidelity-latency-baseline`: APL-21 implementation, report, fixtures, and local Done record exist only here. Rebase onto current main in a fresh implementation session, test and review the artifacts, then seek merge approval before pruning.
- `contextual-pseudonymization`: prototype context-anonymizer implementation, tests, and related research remain uncommitted. Its artifact ownership is ambiguous between APL-13–APL-17 and APL-21; record the chosen owning task before committing, reviewing, and merging it.
- Main checkout: APL-28 and the lifecycle pointer are the only changes made by this session. Preserve pre-existing `.gitignore`, `.lore.md`, `.worktrees/`, and `impromptu/example.frontmatter.md` state.

The orchestration claim list was empty at inspection time, but active MCP/roborev and Codex processes were observed in several worktrees. Lack of a claim is not evidence of safe deletion. Re-run the complete inventory before each removal.

2026-11-21 PR-2 readiness check: `pr2-eval-followups-delivery` is seven commits ahead of its merge base with main and nine commits behind origin/main (remote main `e81b214`). It has an uncommitted review-119 response preserving non-credential endpoint configuration in keyless OAuth. `python3 -m unittest scripts.test_eval_claude` passes 14 tests; file-scoped pre-commit through `mise x pipx:pre-commit@4.7.0` passes. The prior review job 119 is open with one low finding. Preserve its staged `.lore.md`, unstaged `AGENTS.md`, and `.scratch/` review artifact. This session is based in `contextual-pseudonymization`, has no active Backlog claim, and did not commit or rebase the PR-2 worktree. An implementation session needs explicit maintainer authorization to claim APL-24, preserve the review response as a separate commit, rebase, test, and review the combined branch.
2026-12-03: PR #12 merged as 0055fe8. Local main rebased its unrelated APL-29 commit onto the merge and restored the preserved shared-file changes. The pr2-eval-followups-rebased branch is merged, but its worktree has Lore/AGENTS churn and a local PR body; cleanup remains conditional on a fresh clean-status check.
2026-12-03 cleanup: the rebased worktree is fully merged at 9a74ffa and carries only Lore/AGENTS churn plus the session-created .pr-body.md. Its conversation history is imported before removal; its branch is retained. The original pr2-final-check and detached PR-2 checkout remain separate preserved worktrees pending their unique-work dispositions.
2026-12-03: Removed pr2-eval-followups-rebased after PR #12 merged and all feature files matched the merged commit. Retained its branch. Imported conversations were already present in Lore. Generated Lore/AGENTS changes and the session-created PR body are backed up under the approved opencode temporary directory, not treated as feature work.

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done

<!-- DOD:BEGIN -->

<!-- DOD:END -->
