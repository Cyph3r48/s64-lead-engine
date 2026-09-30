# Project progress and handoff

Updated 2026-09-25. Start here, then `docs/ORCHESTRATOR-HANDOFF.md`. This file records
project work only: no personal notes, credentials, or host details.

## Current position

**Phase 0 (bootstrap) is closing.** The guidance layer, the walking skeleton, and the
validation harness exist. One small defect and one review stand between us and a green gate.

- Dial: **target 3, operating 1, ship human.** Nothing unattended has ever run.
- `main` is the integration branch and holds 0001 and 0002.
- **0003** (baseline migration as explicit DDL) is built, Tester PASS, Reviewer running.
- **0004** (a lead published with no reasons) is READY and not started. High priority.
- **The harness is red on purpose**, because its holdout found 0004.

## Completed work

| Work | Result |
|---|---|
| Interview | Rounds 1 to 3 in `docs/INTERVIEW.md` |
| Specification made readable | `docs/SPEC.md` generated from the owner's `.docx`; the `.docx` stays the source |
| Guidance layer | `MISSION.md`, `FACTORY_RULES.md`, `AGENTS.md` at `bfa5895` |
| Ticket 0001 | merged `6c07571`. App starts, `/health`, bearer to tenant, exact-mode campaign REST |
| Ticket 0002 | merged `2022fa2`. Run, signals, published lead, evidence graph, `0002_signals.py` |
| Ticket 0003 | built `3f0171d` on `agent/issue-0003`; baseline rewritten as explicit DDL so a split downgrade works |
| Validation harness | `agent/harness` at `76bf882`. Ladder, E2E (18 assertions), holdout (6 scenarios, 21 assertions), 7-defect mutation set, ratchet |
| Governing docs | `docs/ORCHESTRATOR-HANDOFF.md`, `docs/WORK-PACKS.md`, `docs/ACCEPTANCE.md` |
| Seat charters | `factory/roles/{foreman,builder,tester,reviewer}.md` |
| Context policy | `.pi/settings.json` compacts seats at about 65% instead of pi's 87% |
| Lint gate made reproducible | ruff's rule set pinned in `pyproject.toml` (D-009.3) |

## Open

- **0004**: a qualified candidate that fires no signal still publishes a lead with score 0 and
  an empty breakdown. Found by the harness's holdout, missed by 9 unit tests and 18 E2E
  assertions. Violates `docs/SPEC.md`'s Structured64 acceptance criterion and MISSION
  invariant 2.
- **0003 is not merged**: Tester PASS, Reviewer running, then the owner's merge decision.
- **The harness is not merged**: red until 0004 lands, then the mutation rung has to be shown
  working for the first time and the harness gets its own Tester and Reviewer.
- **The holdout boundary is a promise, not a boundary.** Nothing yet prevents a worker from
  reading `.factory/holdout/`. The runner enforces it; the runner is not built.
- **The ratchet is recorded, not enforced.** `.factory/locks/floor.json` holds
  `e2e 18 / holdout 21 / unit 9`; the runner's `gate.sh` is what asserts it.
- `worker: "ok"` in `/health` is still a stub.
- No list-leads endpoint, so the harness reads the lead id from the database (`ponytail:` marker
  in `harness/e2e.py`).
- The run executor is synchronous and in-process; the durable leased worker is Phase 1.
- `signal.state` is `varchar(16)` in 0002 versus an unbounded model column. Accepted as debt
  (D-009.2).
- Nothing is deployed.

## Owner decisions in force

- Pack #1 is `structured64-local-business`. MCA and vertical-resale packs are later.
- The four beats are the process. Review is OpenCodeReview delegation, not Greptile.
- Target dial 3, operating 1, ship human.
- The spec is input, not law. Improve on it where there is a better answer.
- Runs on this laptop in Herdr for now. Phone operation is a later goal and is not built.
- Rollback is redeploying the previous build. Migrations are forward-only with a down script.

## Pending owner decisions

1. **Merge 0003** once the Reviewer reports.
2. Nothing else is blocking. The next dispatch (0004) needs no new permission.

## Next task

In order, and nothing later starts early:

1. Take 0003's review to the owner, then merge. One file, +139/-6.
2. Dispatch `issues/0004-lead-without-reasons.md` to the Builder from base `d8d38a2`. Small:
   publish a lead only when the qualifier passed **and** at least one signal fired, plus a
   regression test that fails on the base commit.
3. Rebase `agent/harness` over 0004 and run the gate end to end, including the mutation rung,
   which has never been shown to work because the baseline was red.
4. Tester and Reviewer on the harness, then the owner's merge.
5. The runner (`templates/runner/factory`), which makes the holdout boundary real, enforces the
   floor, and makes the merge a script rather than a model. `AGENTS.md` already carries the
   worktree and database rules it needs.
