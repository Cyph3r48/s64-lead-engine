# Project progress and handoff

Updated 2026-09-25. Start here, then read `MISSION.md` and `FACTORY_RULES.md`, then the
issue for the assigned task. This file records project work only. No personal notes,
credentials, or host details.

## Current position

**Phase 0 (bootstrap) in progress. Nothing runs yet.** The guidance layer exists, the
repository has no source, and the walking skeleton is the next work.

Dial: target 3, **operating 1**, ship human. The trigger is not armed and will not be
until a lap has been proven by hand.

## Completed work

| Work | Result |
|---|---|
| Interview | Round 1–3 complete and recorded in `docs/INTERVIEW.md` |
| Specification made readable | `docs/SPEC.md` generated from the owner's `.docx`; the `.docx` remains the source |
| Guidance layer | `MISSION.md`, `FACTORY_RULES.md`, `AGENTS.md` committed at `bfa5895` |
| Repository | git initialised, `.gitignore`, `.gitattributes`, no remote |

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

- No source code, no tests, no harness, no `factory/` runner, no holdout.
- `gh` is not installed, so the file backend (`issues/`) is the state machine and there is
  no remote.
- `ocr` v1.10.0 is installed and pinned, but no review has been run through it yet.
- Nothing has been reviewed, merged, or deployed.

## Next task

`issues/0001-walking-skeleton-core.md` — the first half of the walking skeleton. READY.
`issues/0002-walking-skeleton-journey.md` is BLOCKED on 0001 and must not be started.

The skeleton is deliberately tiny: exact-mode campaign → run → one published lead with one
evidence-backed reason, over REST, with Postgres and a health endpoint. It is **not** the
MVP. Guided mode, MCP, exports, dispositions, review intelligence, Jev, Playwright,
ScrapeGraphAI, discovery sources, the MCA pack, and any UI are issues — the factory
building them is the point.

## Resume procedure

1. Read `MISSION.md`, `FACTORY_RULES.md`, `AGENTS.md`, and this file.
2. Verify the environment yourself: `git status --short --branch`,
   `git worktree list --porcelain`, `herdr agent list`.
3. Pick up the next READY issue. Do not start a BLOCKED one.
4. Record changed files, checks, failures, decisions, and the next task here.
