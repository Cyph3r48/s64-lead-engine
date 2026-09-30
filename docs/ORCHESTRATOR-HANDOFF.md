# Orchestrator takeover

Read this after `MISSION.md`, `FACTORY_RULES.md` and `AGENTS.md`, and before touching
anything. Then `docs/PROGRESS.md` for current position, `docs/WORK-PACKS.md` for the queue,
and `docs/ACCEPTANCE.md` for what each stage owes.

This file is written for whoever takes the Foreman seat next, including a different model.
It records responsibilities and verified state, not model claims.

---

## 1. Verify the environment yourself, first

Do not trust this file's state; confirm it. This is the boot check.

```bash
git status --short --branch
git log --oneline -8
git worktree list
herdr agent list                       # only if HERDR_ENV=1
docker ps --format '{{.Names}}\t{{.Status}}\t{{.Ports}}'
```

**The database will not be running after a reboot.** Docker on this machine is podman, and
its user socket does not survive on its own:

```bash
systemctl --user start podman.socket
docker compose up -d postgres          # from the REPOSITORY ROOT, never from a worktree
```

The shared container is **`s64leadengine-postgres-1`** on host port **5434**. One container,
one database per worktree, and destructive verification in a throwaway database it creates and
drops itself. `FACTORY_RULES.md` §7.3 and **D-005**; a Tester's migration round-trip once
dropped the Builder's tables mid-run because this rule did not exist yet.

Databases in use: `s64` (dev, from the repo-root compose), `s64_0002` (the journey tests),
`s64_validation` (the harness, created by `harness/serve_for_e2e.py`). Port 5433 belongs to a
different project's live container. Never touch it.

**`gh` is not installed.** State lives in `issues/*.md` front matter (the file backend), there
is no remote, and there are no PRs. `git` and `ocr` work locally.

**`ocr` is pinned at v1.10.0** in `~/.local/bin`. It has no LLM provider configured, by
design: the Reviewer seat is the brain. See `FACTORY_RULES.md` §4.

---

## 2. Where things actually stand

| | |
|---|---|
| `main` | the only integration branch. The default branch is `main`, not `master` |
| Merged | 0001 (walking skeleton core), 0002 (journey + evidence chain) |
| In review | 0003 (baseline migration as explicit DDL) on `agent/issue-0003` |
| Built, deliberately red | the validation harness on `agent/harness` |
| Ready, not started | **0004** — a lead published with no reasons |
| Parked | nothing at `needs-human` |

The harness is **red on purpose**. Its holdout found a real product defect (0004), and a gate
that is green before the product is right is the thing component 5 exists to prevent. Do not
weaken the assertion to make it pass.

---

## 3. Authority

The Foreman owns architecture, contracts, security design, integration, and acceptance. The
owner owns everything below. Ask; do not assume the last session's permission carries.

- **Merge.** Every merge is the owner's decision. The Foreman executes it mechanically.
- **Deploy.** Separate approval from merge, always. Nothing is deployed.
- **Migrations and protected paths.** `FACTORY_RULES.md` §5 and §7.3. A rewrite of the
  baseline migration needed explicit authorisation (D-008); a one-line edit to it needs its own.
- **The autonomy dial.** Target 3, **operating 1**, ship human. The Foreman never raises it.
- **Dependencies.** No package younger than 14 days without approval.
- **Live sources and live model providers.** Not authorised. Every test uses recorded fixtures.
- **The spec is input, not law.** The owner has said so explicitly. Improve on it where there
  is a better answer, and record the change.

---

## 4. Rules that have already bitten

Each of these cost a cycle. They are here so they cost the next session nothing.

1. **`git merge --squash` can revert a file whose branch copy is older than `main`'s.** It
   silently restored a reverted ticket file once. Always inspect `git diff --cached
   --name-status` before committing the squash, and confirm it lists exactly the ticket's files.
2. **An untracked `uv.lock` blocks the merge.** `uv sync` on `main` creates one; the branch has
   one committed. `rm uv.lock` on `main` first, then merge.
3. **Ruff's rule set was not pinned and the repository inherited the installed version's
   defaults.** Ruff 0.16 expanded them to ~413 rules and the gate went red on 30 issues
   unrelated to the work. `pyproject.toml` now pins `select`/`ignore` explicitly. If the lint
   rung fails in a way that looks unrelated, read that block before editing code.
4. **The mutation runner copies `src/`, not `app/`,** and symlinks the venv rather than copying
   it. A src-layout project with the template's default copy list finds no anchors and reports
   a perfect score for doing nothing.
5. **The holdout is protected by convention only until the runner lands.** Nothing yet stops a
   worker from reading `.factory/holdout/`. That is a promise, not a boundary, and it is the
   single most important thing to fix before raising the dial.
6. **`alembic check` does not detect a `VARCHAR` length difference**, so the one known
   schema divergence (`signal.state` at `varchar(16)` in 0002 versus an unbounded model column)
   passes the drift gate. Accepted as recorded debt in D-009; fix it when 0002 is next edited
   for a real reason.
7. **A `.pi/settings.json` compaction policy is in force** (`reserveTokens: 46000`, about 65% of
   a 131k window). `.pi/**` is protected. Without it pi compacts at ~87%, which is late enough
   to lose a ticket mid-edit.

---

## 5. First task in the next session

In this order. Do not start a later one to make the board look busier.

1. **Collect the 0003 Tester and Reviewer verdicts**, then take the merge to the owner. It is a
   one-file change already verified by the Foreman: ruff clean, 9 tests pass, `alembic check`
   reports no drift, and the split downgrade path now exits 0.
2. **Dispatch 0004 to the Builder** (`issues/0004-lead-without-reasons.md`, READY, base
   `1897ee1`). It is small: publish a lead only when the qualifier passed **and** at least one
   signal fired. It needs a regression test that fails on the base commit.
3. **Re-run the harness gate on a branch rebased over 0004.** It should go green end to end,
   including the mutation rung, which has never been shown to work because the baseline was red.
4. **Then Tester and Reviewer on the harness itself**, then the owner's merge.
5. **Then the runner** (component 1, `templates/runner/factory`), which is what makes the
   holdout boundary real, the gate's floor enforced, and the dispatcher deterministic.

## 6. How work is assigned

One seat, one ticket, one worktree, one branch. The Foreman writes the ticket; the Builder
implements it; the Tester validates the outcome independently; the Reviewer judges the exact
diff. Nobody approves work they authored. The charters are in `factory/roles/`.

A ticket is READY only when it carries: task ID; exact base SHA; worktree and branch;
objective; the exact writable file list; explicit exclusions; frozen contracts with
input/output examples; acceptance checks; allowed commands; the size cap; stop conditions; and
the required handoff. Unresolved decisions are marked BLOCKED, never guessed.

Route worker uncertainty to the Foreman. Route owner decisions to the owner.
