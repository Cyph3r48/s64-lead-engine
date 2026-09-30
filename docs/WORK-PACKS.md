# Work packs

The queue. `docs/PROGRESS.md` says where we are; this says what is next and who may do it.

Read `MISSION.md` first for scope. Nothing here overrides it, and nothing on MISSION's
out-of-scope list is ever assigned, however easy it looks.

**Pack #1 is the Structured64 AI-automation pack.** The MCA pack and any vertical-resale pack
are later packs that reuse the same core data model. They are not scope now.

---

## Status at a glance

| Phase | State |
|---|---|
| 0. Bootstrap | Guidance layer, walking skeleton, and the validation harness built. Migration baseline in review. One defect open |
| 1. Core pipeline | Not started. The walking skeleton's synchronous executor is the placeholder this phase replaces |
| 2. Structured64 pack | Not started. One detector and one signal exist as skeleton stubs |
| 3. Portability and interfaces | Not started |
| 4. Hardening | Not started |
| 5. MCA pack | Not started. Requires legal review |
| Jev decision service | Not started. Disabled mode is the only mode |
| Factory itself | Harness done; runner, deploy, and trigger not started |

---

## Phase 0 — bootstrap (closing out)

| Ticket | What | State |
|---|---|---|
| 0001 | App starts, `/health`, bearer token to tenant, exact-mode campaign over REST | **merged** `6c07571` |
| 0002 | Campaign runs, signals score, published lead whose evidence resolves | **merged** `2022fa2` |
| 0003 | Baseline migration as explicit DDL so a split downgrade works | in review, `agent/issue-0003` |
| 0004 | **A qualified candidate that fires no signal still publishes a lead with no reasons** | READY, not started |
| harness | Ladder, E2E journey, holdout, mutation set, ratchet | built, red on 0004, `agent/harness` |
| runner | Dispatcher, gate, guard, merge, deploy, node prompts | not started |
| trigger | Cron or systemd, armed last, only after a proven lap | not started |

Phase 0 is done when the harness gate is green end to end, the harness has passed an
independent Tester and Reviewer, and the runner makes the holdout boundary enforced rather than
promised.

## Phase 1 — core pipeline

The phase that turns the skeleton into the product. Each item is one ticket.

- **Durable leased worker** replacing the synchronous in-process executor, with retries,
  cancellation, and run resume. The `ponytail:` marker in `app.py` names this as the upgrade.
- **Repository and service layer extraction.** Routes currently own persistence. AGENTS.md
  invariant 4 says tenant scoping lives in the query, and invariant 3 says REST and MCP share
  one application service. Both are unenforceable until this is done.
- **Leads query endpoint.** The harness reads the lead id from the database because no endpoint
  lists leads; `harness/e2e.py` carries a `ponytail:` marker naming this.
- **Source registry.** Owner, purpose, fields, access method, terms review date, robots policy,
  retention rule, allowed tenants. Collection from anything not registered is an auto-reject.
- **Web fetch behind a port**: native fetch first, then Playwright, then a ScrapeGraphAI
  adapter. URL validation, SSRF blocking, per-domain rates, artifact storage with hashes.
- **Budget and request binding**: every external request bound to run, tenant, source policy,
  request ID, and budget record.

## Phase 2 — Structured64 pack

- Detectors: opening hours, chat, booking, contact flow, mobile, technology, freshness. Each
  ships positive, negative, unknown, partial-crawl, conflict, and stale-evidence fixtures.
- Review intelligence: source adapters, retention modes, deduplication, classification, QA.
- Signal set and scorecard versions. **Rename the `after_hours_capture_gap` stub** (finding
  F-6): it is paired with `site.chat_widget`, and if that name survives it will collide with
  the rule that an after-hours signal needs published closing hours plus completed chat and
  booking checks.
- Quality review: manual sampling, correction workflow, the computed `evidence_status`.

## Phase 3 — portability and interfaces

- Model gateway: one internal contract, OpenAI / Anthropic / Ollama adapters, schema
  validation, usage accounting, prompt versions, mocks. Unconfigured means disabled and says so.
- MCP server over the same application services as REST. One door's logic, two doors.
- Exports (CSV, JSONL) with stable headers and UTF-8.
- Dispositions and suppression flow-back.

## Phase 4 — hardening

- Authentication and roles (viewer, operator, pack_manager, admin); the bearer-to-tenant
  dependency is a skeleton stand-in.
- Retention and deletion by artifact type; tenant-scoped object keys; signed URLs.
- Observability: structured logs, metrics, traces, alerts, runbooks, backup and restore tests.
- Security test suite: tenant isolation, SSRF, malicious page content, prompt injection in
  scraped content, secret redaction, audit completeness.
- Deployment. Owner-approved, with executable rollback.

## Phase 5 — MCA pack

Requires counsel approval for each source and jurisdiction. Nothing here starts before that.

## Jev decision service

Deliberately last, and disabled by default. Disabled mode must always work. Promotion is one
task at a time and only on measured gates: a labelled corpus, task metrics, a baseline
comparison, cost accounting, shadow isolation, canary and rollback. Thresholds are judgement
values: **the owner sets them, the factory never does.**

## The factory's own backlog

| Component | What | Why it matters |
|---|---|---|
| 1. Runner | Dispatcher, gate, guard, merge, deploy, node prompts | Makes the holdout boundary real, enforces the floor, and makes the merge code rather than a model |
| 2. Trigger | Poll-based, armed last | A factory with nothing scheduled audits identically to one that is running |
| 3. Deploy | Close the loop to real users | Without it the factory is a PR generator |
| 5. Harness rung 5 | Visual judging | Not scaffolded. Only worth building if a screen exists to judge |

---

## Worker eligibility

The Foreman assigns; the seat does not self-select. `factory/roles/` carries the charters.

| Work | Who |
|---|---|
| Contract and schema design, security design, integration, acceptance | Foreman only |
| Protected-file changes, migrations, dependencies, dial, merge, deploy | Owner authorises; Foreman executes |
| One bounded ticket with a frozen contract and a named file list | Builder |
| Independent outcome validation against the issue | Tester |
| Exact-diff judgement with OpenCodeReview | Reviewer |
| Sizing a phase into tickets, writing tickets, rebasing, merging | Foreman |

A phase is never assigned whole. If a ticket cannot be made to fit the 500-line cap, it is
split; the cap counts reviewable lines, and generated files (lockfiles) do not count (D-007).
