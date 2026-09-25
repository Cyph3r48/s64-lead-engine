# Dark factory interview record

Working record of the Phase 1 interview for the S64 Lead Engine factory. Answers here
feed `MISSION.md`, `FACTORY_RULES.md`, and the harness. Status: Round 1 locked,
Round 2 in progress.

## Inputs

- PRD: `S64_Lead_Engine_Software_Specification.docx` (v2.0, 21 September 2026), 1191 lines.
- Repo: this directory. Greenfield — spec and git only, no source.
- Pack #1: **Structured64 AI-automation pack** (the spec's named first release).
- MCA pack and vertical-resale packs are later packs, not scope.

## Round 1 — locked

**R1.1 the journey.** Create a campaign (guided or exact) → review the generated campaign
specification → start the run → open a lead → every reason code resolves to captured
evidence.

Vertical, tenant, and user role are parameters on that path, not forks in it. The spec's
"Packs configure the engine" principle is the mechanism. Resale to other verticals and the
MCA pack are later packs proven by the same harness.

**R1.2 the process.** The Software Factory's four beats, carried over unchanged:

1. Isolate — fresh worktree, branch off main, never build on main, scope-check first.
2. Build — actions orchestrate the why/when, a service layer owns the reusable how.
3. Prove — repo checks plus runtime evidence; before-state captured while reproducing.
4. Ship — before/after proof, then review to a clean verdict, then present.

Ponytail and unslop apply as in the existing law.

**R1.2a reviewer.** Greptile is replaced by local OpenCodeReview delegation:
`ocr` v1.10.0 (alibaba/open-code-review) enumerates the diff and supplies rules; the
`reviewer` seat reads every changed file, including OCR-excluded ones, and judges.
PASS requires reviewed head == current head, Tester proof bound to that head, 100%
coverage, zero skipped files, zero unresolved findings. Missing or failed `ocr` output is
not a pass. `ocr` has no LLM endpoint configured, by design.

**R1.3 the dial.** Target 3, operating 1, **ship stays human**. Prove a lap at 0, then 1,
then 2 before 3. No dial raises itself; the Foreman never raises it. Raise only on
owner approval and the required evidence.

## Round 2 — in progress

**R1.3 follow-up — blast radius.** (a) A paying client receives wrong or unfounded lead
data; worst case the client is lost. This is the dominant failure mode and sets how much
checking must be code rather than instruction.

**R2.2 — what stops everything.** (a) cross-tenant leak — one customer's campaign or leads
visible to another; (d) a suppression instruction ignored. Nothing else rises to
stop-everything. Open question: whether "no evidence, therefore not a fact" belongs on
this list, since it is the mechanism behind the chosen blast radius.

**R2.1 — never, not in a year.** The drafted read confirmed as correct:

- Never: outreach of any kind (a); buying data, bypassing auth, evading controls,
defeating CAPTCHAs, ignoring source terms (b); credit, underwriting, funding offers,
lender matches (c); inferring distress, protected traits, wealth, sensitive attributes (d);
ad campaigns or creative, renders, microsites, lead pricing, media spend (g); deep research
of every candidate (h); estimating website age from appearance (i).
- Not now (backlog, must not be listed out-of-scope): training a custom ML model (e);
visual workflow builder, plugin marketplace, general-purpose browser agent (f).

Nothing further to add to the refuse list.

**R2.2 confirmation — yes.** "No evidence, therefore not a fact" is an invariant, alongside
tenant isolation and suppression. The spec's rule that an inference is never presented as
a sourced fact is the mechanism behind the chosen blast radius.

**R2.3 — how a change is checked.** Run the repo's checks, then drive the changed flow end
to end and look at the actual output. Recorded consequence: the checks themselves are
rubber-stamped; the manual flow drive is the real check. That flow drive is what the E2E
harness has to replace, because it is the step that goes away at dial 3.

**R2.3b — proof it is running.** All three, with the complete lead request as the evidence.
Split into two markers: `APP_STARTED` = health endpoint returns a known body and the worker
is alive against a moving queue; `E2E_PASSED` = a campaign produces a complete lead whose
reason codes resolve to captured evidence.

**R2.4 — the laziest fake pass.** The owner did not know where the weaknesses are without
testing. Drafted for correction:

| Lazy pass | Caught by diff review? | Required code defense |
|---|---|---|
| Delete or skip a failing test | yes | ratchet floor on assertion count |
| Mock the thing under test | yes, if the E2E drives the real app | E2E starts the real process |
| Special-case the test input | yes | mutation set |
| Weaken an assertion | yes | ratchet + mutation set |
| Return `UNKNOWN` for everything | **no** | holdout where `UNKNOWN` is the wrong answer |

The last row is product-specific: `UNKNOWN` is a legitimate S64 state, so returning it
makes honest code pass honest tests while destroying the product. No diff review can catch
it. This is the reason dial 3 requires a holdout.

**R2.5a — a bug that got past the tests.** (a) *Saved but did not reload*: a run completes,
the process restarts, and the state or lead is gone. What would have caught it: the E2E
restarts the app mid-journey and reads the lead back. Becomes a holdout composed scenario:
make one, restart, is it still there.

**R2.5b — the quiet break that hurts most.** (a) `UNKNOWN` silently becomes `ABSENT` — a
blocked or unreadable page is recorded as a negative fact and leads are scored on it.
Becomes the primary holdout case: a scenario whose true answer is `ABSENT` or `PRESENT`,
where `UNKNOWN` must fail.

**R2.7 — proving it live.** All three: the full journey against the deployed instance, the
lead endpoint returning a populated evidence block, and the ops view (queue depth, cost so
far, last successful run).

## Open environment facts

- `ocr` v1.10.0 present at `~/.local/bin/ocr`.
- `gh` is **not** installed → file backend (`issues/` front matter as the state machine),
  local branches, no remote until the owner authorizes one.
- Four seats live in Herdr workspace `wP`: foreman `p1`, builder-1 `p5`, tester `p6`,
  reviewer `p7`.
- Nothing is written in stone; the spec is input, not law. The factory may improve on it.
