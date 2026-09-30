# Acceptance rules

What each stage owes, who may work it, and what has to exist before the next stage starts.

`FACTORY_RULES.md` is the law; this is the table that says where the law bites in the pipeline.
Where the two disagree, `FACTORY_RULES.md` wins and this file is wrong.

**Status of enforcement.** Nothing here is enforced by code yet. At dial 1 the Foreman applies
it, and the only stages a machine currently gates are the validation harness's own rungs. The
runner is what makes the rest structural. Do not read a green stage as a machine-checked one.

---

## Stages

| Stage | Actor | Entry requirement | Exit evidence | Failure path | Concrete check |
|---|---|---|---|---|---|
| **Intake** | Owner, coordinated by Foreman | An issue in `issues/` within MISSION's scope | Accepted issue with a priority and a scope decision | Rejected with a reason, or held. No automatic intake below dial 4 | A fixture issue cannot advance until the owner accepts it |
| **Architect** | Foreman | Intake acceptance and a clear problem statement | A plan splitting the work into units of at most 500 reviewable lines, each assigned, with dependencies named | Cannot be made small: `needs-human` | A plan containing one oversized unit is rejected |
| **Context** | Foreman | An accepted unit with a plan | Each unit carries its contract: exact base SHA, worktree, branch, writable file list, exclusions, input/output examples, and a real source or its authoritative equivalent | Unresolved API contract: BLOCKED, not guessed | A unit with no reachable contract does not dispatch |
| **Build** | Builder | Context evidence present; a fresh worktree and branch | Working diff, nonempty successful checks, and a handoff naming every command with its exit code | Named blocker returns to Build; over 2 hours or genuine ambiguity: `needs-human` | A unit cannot exit Build with empty checks, a failing check, or files outside its assigned list |
| **Cleanup** | Builder, validated by Tester | Build outcome accepted and its checks pass | The final diff with duplicated mechanics extracted to the service layer and behaviour unchanged, or a recorded no-cleanup-needed with the existing green checks, **plus independent Tester validation of the final diff** | Finding returns to Build; unresolved ambiguity: `needs-human` | A duplicated-mechanics fixture needs a cleanup diff and green checks; a no-cleanup fixture exits with its rationale and no second identical run |
| **Review** | Reviewer | Cleanup exit accepted. Tester proof, nonempty successful checks, and the OpenCodeReview report all bound to the reviewed head | Reviewer reads the exact diff, judges the proof, and issues PASS with 100% OpenCodeReview coverage, zero skipped files, and zero unresolved findings | Missing, stale, or empty proof returns to Builder. Findings return to Builder. Two fix attempts, then `needs-human` | Change the commit after Tester evidence and Review rejects it. No PASS without 100% coverage on the current head |
| **Ship** | Foreman, two separate human approvals | Review PASS and all review evidence bound to the reviewed head | A human approves merge, then separately approves deployment. The verified merge result links back to the reviewed head and rejects changed or unreviewed content | Hold, or `needs-human`. Never merge or deploy on one approval, broken lineage, or stale evidence | A fixture with only merge approval cannot complete Ship |

---

## The two things a stage may never do

1. **Submit an outcome that is not evidence-bound.** "Tests pass" without the command, its exit
   code, and the head it ran against is a claim, not evidence.
2. **Advance on empty.** A check that never ran returns no failures. Empty is not pass; a count
   at or above the recorded floor is.

---

## What the harness emits, and what reads it

`harness/ci.py` is the only thing that currently gates anything by machine.

```
STATIC_OK
UNIT_PASSED tests=9            # zero is not a pass
APP_STARTED port=…
E2E_PASSED steps=18            # count, compared against the floor
HOLDOUT_PASSED scenarios=6 assertions=21
MUTATIONS_TOTAL=7
MUTATIONS_CAUGHT=7
GATE_OK
```

`HOLDOUT_ABSENT` and `MUTATIONS_ABSENT` are printed loudly when those rungs are missing. They
are a legitimate state on day one and indefensible at dial 3.

**The ratchet is recorded, not yet enforced.** `.factory/locks/floor.json` holds
`e2e_steps_asserted: 18`, `holdout_assertions: 21`, `unit_tests: 9`. The runner's `gate.sh` is
what asserts `observed >= floor` and `floor(head) >= floor(base)`; until it is copied in, those
numbers are a record. Watch the slack: it grows as the harness improves, because raising the
floor is a protected edit and the factory cannot make it.

---

## Cross-stage rules

- **Nobody approves work they authored or changed.** A Foreman-authored or Foreman-fixed diff
  needs a reviewer in a separate context. A second prompt in the same context is not independent
  review.
- **Separate contexts, always.** The Reviewer reads the issue, the diff, and the checks it ran
  itself. Never the Builder's plan, notes, rationale, or run artifacts.
- **Governance is read from the base branch,** never from the branch under review.
- **One worktree, one branch, one ticket, one seat.** A worktree is not a security boundary.
- **Destructive verification gets its own database** (D-005), created and dropped by the seat
  running it.
- **Fix attempts: two.** Then the issue escalates to the owner with the remaining blocker named.
- **Retries repeat the same outcome against the same commit.** A retry cannot bypass a failed
  gate.
- **Protected-file changes need an owner authorisation naming the exact file and intent**
  (`FACTORY_RULES.md` §5). Ordinary tickets cannot amend the rules that judge them.

---

## Autonomy

Target 3, **operating 1**, ship human. No dial progression happens by itself; the Foreman never
raises it.

| Level | What runs unattended | Where we are |
|---|---|---|
| 0 | nothing | passed |
| 1 | owner accepts intake; Build, Tester, and Reviewer run when the Foreman dispatches them; humans approve merge and deployment | **here** |
| 2 | Tester and Reviewer run and post verdicts on their own | not yet |
| 3 | merge is automatic when every code gate is green; **ship stays human** | the target |
| 4 | Foreman triages its own issues against MISSION | not proposed |
| 5 | Foreman writes its own issues from MISSION | not proposed |

Nothing above level 2 is reachable until the holdout boundary is enforced by the runner rather
than by convention, the floor is enforced by `gate.sh`, and the merge is a script reading a
verdict rather than a model deciding.
