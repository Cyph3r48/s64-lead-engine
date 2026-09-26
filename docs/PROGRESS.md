# Project progress and handoff

Updated 2026-09-25. Start here, then read `MISSION.md` and `FACTORY_RULES.md`, then the
issue for the assigned task. This file records project work only. No personal notes,
credentials, or host details.

## Current position

**Phase 0 (bootstrap). Ticket 0001 is merged into `main` at `6c07571`. Ticket 0002 is in
progress.** The guidance layer exists, the app runs, and one campaign can be created and read
back over REST against real Postgres. The shared dev database is the container
`s64leadengine-postgres-1` on host port 5434, started from the repository root.

Dial: target 3, **operating 1**, ship human. The trigger is not armed and will not be until a
lap has been proven by hand.

## Completed work

| Work | Result |
|---|---|
| Interview | Round 1–3 complete and recorded in `docs/INTERVIEW.md` |
| Specification made readable | `docs/SPEC.md` generated from the owner's `.docx`; the `.docx` remains the source |
| Guidance layer | `MISSION.md`, `FACTORY_RULES.md`, `AGENTS.md` committed at `bfa5895` |
| Repository | git initialised, `.gitignore`, `.gitattributes`, no remote |
| Context policy | `.pi/settings.json` compacts workers at ~65% of the window instead of pi's default ~87.5% |
| **Ticket 0001 — build** | `fea8eb3` on `agent/skeleton-0001`: app starts, `/health`, bearer→tenant, exact-mode campaign REST, one migration, 6 tests. 12 files, 497 lines — inside the cap |
| Ticket 0001 — Tester (round 2) | **PASS.** Verdict and raw evidence in `.factory/runs/0001-tester.md` |
| Ticket 0001 — Reviewer | **PASS.** 12/12 files, 100% coverage, 0 skipped, 0 unresolved, proof bound to `fea8eb3`. `.factory/runs/0001-review.md` |
| Ticket 0001 — merge | Owner approved; squash-merged to `main` as `6c07571`. Worktree and branch closed |

## Owner decisions in force

- Pack #1 is `structured64-local-business`. MCA and vertical-resale packs are later packs,
  not scope.
- The four beats are the process. Review is **OpenCodeReview delegation**, not Greptile.
- Target dial 3, operating 1, ship human. Prove a lap at each level first.
- The spec is input, not law. The factory may improve on it where it has a better answer.
- The factory runs on this laptop inside Herdr for now. Operating it from a phone is a
  later goal and is not built yet.
- Rollback is redeploying the previous build. Migrations are forward-only with a down script.

## Open failures and gaps

- **0001 is merged; 0002 is not started.** Deploy approval was never requested and nothing is
  deployed.
- No harness, no `factory/` runner, no holdout, and no trigger. A lap has been run by hand,
  which is what dial 1 means, and it is not evidence that unattended operation is safe.
- `gh` is not installed, so the file backend (`issues/`) is the state machine and there is no
  remote.
- `worker: "ok"` in `/health` is a stub until 0002 gives the worker a real heartbeat.
- `uv.lock` is untracked; D-003.1 commits it in 0002.
- `.env.example` is force-added because `.gitignore`'s `.env.*` pattern matches it. The fix is a
  negation line and needs owner authorisation, since `.gitignore` is protected.
- State columns are varchar with no DB-level CHECK (D-004.6).
- Nothing is deployed.

## Next task

**`issues/0002-walking-skeleton-journey.md` is READY** from base `aa50b8d` and dispatched to
builder-1 in `.worktrees/skeleton-0002`. It carries the D-004 authorisation for one new
migration (`0002_signals.py`) and the spec-shaped wire contract.

The skeleton is deliberately tiny: exact-mode campaign → run → one published lead with one
evidence-backed reason, over REST, with Postgres and a health endpoint. It is **not** the MVP.
Guided mode, MCP, exports, dispositions, review intelligence, Jev, Playwright, ScrapeGraphAI,
discovery sources, the MCA pack, and any UI are issues — the factory building them is the
point.

## Resume procedure

1. Read `MISSION.md`, `FACTORY_RULES.md`, `AGENTS.md`, and this file.
2. Verify the environment yourself: `git status --short --branch`,
   `git worktree list --porcelain`, `herdr agent list`.
3. Pick up the next READY issue. Do not start a BLOCKED one.
4. Record changed files, checks, failures, decisions, and the next task here.
