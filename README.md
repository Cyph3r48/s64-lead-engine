# S64 Lead Engine

The evidence service behind the integrated S64 product. Growth Engine supplies the
operator workspace; S64 owns lead intelligence. The owner accepted this direction on
2026-10-16. The two code repositories and databases remain separate.

## Start here

1. Read [MISSION.md](MISSION.md), [AGENTS.md](AGENTS.md) and [FACTORY_RULES.md](FACTORY_RULES.md).
2. Read the [integrated product plan](docs/INTEGRATED-PRODUCT-PLAN.md).
3. Choose an assigned task from the [task catalog](issues/INTEGRATION-TASKS.md).
4. Follow the [agent/worktree workflow](docs/AGENT-WORKFLOW.md).

Each implementation task gets a frozen contract, branch, worktree, allowed files and
owned test resources. A phase card is a planning parent, never one giant implementation PR.
Only the Foreman dispatches work and updates the shared task board.

## Current checkpoint

Accepted main is `1ab2851`, with recorded-input validation merged. E2-02 failure handling
has independent Tester/Reviewer PASS at `0f7465c` and awaits owner merge approval. Native collection,
Growth import and Jev integration are later phases. No deployment is enabled here.

GitHub: [Cyph3r48/s64-lead-engine](https://github.com/Cyph3r48/s64-lead-engine), private.
Visibility changes require an explicit later owner request. Local journals, environment
files, worktrees, real lead data and runtime evidence are not repository content.
