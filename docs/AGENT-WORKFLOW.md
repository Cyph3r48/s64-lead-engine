# Agents, tasks and worktrees

## Repositories and active lanes

One product plan coordinates two Git repositories. Each task gets a branch/worktree in
its owning repository; a new GitHub repository per agent is unnecessary. Main checkouts
are integration points. Agents edit only their assigned task worktree.

| Lane | Worktree / branch | Base or head | Seat |
| --- | --- | --- | --- |
| S64 organization | `.worktrees/integration-plan-1016` / `plan/integration-plan-1016` | main `1ab2851` | Foreman |
| S64 E2-02 | `.worktrees/run-failure-1016` / `agent/run-failure-1016` | candidate `0f7465c` | Builder frozen; independent verification |
| Growth G00 baseline audit | `.worktrees/g00-baseline-audit-1016` / `plan/g00-baseline-audit-1016` | local main `3d8e717` | Inventory complete; validation child pending |
| Growth G01 contract draft | `.worktrees/g01-contact-contract-1016` / `plan/g01-contact-contract-1016` | local main `3d8e717` | Ready for a scoped documentation assignment |

Paths are relative to the corresponding repository. Historical worktrees stay in place;
do not delete, rename, rebase or reuse another seat's worktree. Future worktrees are
created only when dependencies are accepted, avoiding dozens of stale empty branches.

Growth local main is four commits ahead of origin/main. G00 must reconcile that baseline
before new Growth implementation PRs. The G00 worktree preserves all four commits and cannot
be used to push an unrelated baseline change. No Growth source was changed during setup.

## Parallel work

Current S64 FACTORY_RULES section 8 permits one S64 builder. This setup supports one
S64 builder and one independent Growth builder, with independent Tester/Reviewer seats
in parallel. The owner requested this multi-agent product workflow. No protected rule is
edited or silently bypassed. Additional simultaneous S64 writers require a specific
governance decision before dispatch; planning and read-only inventory can run now.

The Foreman reserves writable paths, central test runners, public API barrels, migrations,
lockfiles, server ports and owned databases. Tasks sharing any reservation serialize.
Worktrees isolate files, not databases, ports, credentials, services or provider budgets.

## Dispatch checklist

1. Select a ready child task from the catalog. Name one Builder and its repository.
2. Read that repo's AGENTS and governing spec. Check all active tasks and uncommitted work.
3. Fetch origin and pin the accepted base. Never overwrite local-only commits to match origin.
4. Create a fresh task branch/worktree. Verify ignored placement and branch identity.
5. Freeze an issue from [the template](../issues/TASK-TEMPLATE.md), including exact writable files.
6. Reserve owned DBs/ports and the test environment. Do not copy another checkout's `.env`.
7. Capture the base defect before editing. Freeze candidate after scoped checks.
8. Independent Tester and Reviewer judge the clean issue and immutable source, without Builder notes.
9. Present the concrete accepted merge to the owner; use the verdict-reading merge procedure.
10. Push only authorized refs to private GitHub and update the board/evidence links.

Example after the Foreman issues a task and accepted base:

```bash
git fetch origin
git status --short
git check-ignore -v .worktrees/task-id-run
git worktree add .worktrees/task-id-run -b agent/task-id-run origin/main
git -C .worktrees/task-id-run branch --unset-upstream
git -C .worktrees/task-id-run branch --show-current
```

Use the exact dependency SHA when required by the dispatch. An upstream unset failure
means no upstream was configured; inspect it, never reset the branch. Growth's `.worktrees/`
is currently excluded through local `.git/info/exclude`; bootstrap that local rule in a
new clone before adding internal worktrees. S64 already tracks its worktree ignore rule.

## Seat and resource ownership

- Foreman alone owns the catalog/assignments. Builders do not rewrite shared status files.
- Builders may delegate a bounded scout within their issue; sub-agents inherit its scope.
- Testers use separate exact-head assemblies/worktrees and newly owned fixture databases.
- Reviewers use pinned OCR delegation and review every file. They never fix the candidate.
- S64 Builder cannot read held scenario bodies, floors or actual mutation definitions.
- Route environment permission requests through the parent conversation, not a child approval view.
- S64 uses the existing PostgreSQL service on 5434; Growth uses its separate service on 5433.
- Use names like `s64_test_task_seat_nonce_unit`; verify absent before provisioning.
- Only unchanged migrations may bootstrap a task's newly owned local fixture DB as dispatched.
- Never downgrade, truncate or reset shared DBs. Drop only resources created by that seat.
- Allocate API ports at dispatch and prove the listening process belongs to that seat.
- Install a task's locked environment when needed. Existing immutable environments may be
  reused read-only only when the dispatch permits it and source imports are verified.
- Preserve Growth's separate video install; do not hoist its dependencies into the root install.

## Task state and handoff

States: planned -> ready -> assigned -> building -> source-review -> testing ->
needs-owner-merge -> merged. Use needs-owner for a concrete protected/irreversible gate;
dependency-blocked tasks stay planned. A phase closes only when every required child is accepted.

GitHub issues track ownership/status and link the exact versioned catalog card. Before
implementation, the Foreman freezes the full clean contract under `issues/` and links it
from the issue; the clean issue plus base governance is the validator input. A parent
phase issue is never permission to edit its whole folder or close all children at once.

Handoff includes task ID, base/head/tree, changed paths/size, before/after proof, owned
resources, cleanup state and independent verdicts. Builder rationale stays out of the
validator packet. Only the Foreman advances state. A merged dependency changing a task's
base requires a fresh bound review/test record before that task can merge.
