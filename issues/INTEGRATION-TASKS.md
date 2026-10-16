# Integrated product task catalog

Updated 2026-10-16. Owner accepted the integration direction and requested task-based
multi-agent work. This catalog supplies phase contracts; the Foreman freezes each child
with exact allowed files/base/resources using TASK-TEMPLATE.md before implementation.
Candidate paths below are planning boundaries, not permission to edit entire directories.
Every S64 child stays within 500 changed lines/12 files; split again if needed.

## Dispatch board

| Task | State | Owner / resource reservation |
| --- | --- | --- |
| ORG-01 product/task/worktree setup | Building | Foreman; this branch's README, docs and task catalog only |
| E0/E1 and E2-01 | Merged | Main `1ab2851`; existing 147-test proof and owner approvals retained |
| E2-02 failure/rollback | Needs owner merge | Existing S64 Builder frozen at `0f7465c`; Tester/Reviewer PASS, 155/18/21/7; no second S64 writer |
| G00 Growth baseline | Inventory complete; validation planned | Scout report saved; prepared audit worktree preserves local base `3d8e717` |
| G01 contract draft | Ready, documentation only | Unassigned; prepared Growth worktree; merge waits for accepted G00 baseline |
| E3 and remaining children | Planned | Unassigned; reserve files and satisfy predecessors before dispatch |

All remaining cards are planned unless explicitly marked ready. E12 rolls up the Growth
adapter children rather than authorizing duplicate work. No agent may self-assign a whole
phase. Only the Foreman changes ownership/status; review, merge and owner gates remain.

### ORG-01: Product plan and agent workspace setup
Repo: S64 planning branch, plus local Git worktree metadata. Owner: Foreman. State: building.
Write: README, integrated plan, agent workflow, this catalog and task template only; preserve both source repositories.
Accept: dependency/ownership cards, safe worktree setup, private shared task board and preserved current work; no unassigned product edits.
Gate: documentation stays a reviewable proposal branch until its own merge approval; no protected governance edit.

## S64 phase cards

### E2-02: Finish ordinary run failure handling
Repo: S64. Depends: E2-01, merged. Owner: existing Builder frozen; parent executes verification.
Write: `src/s64_lead_engine/app.py`, `tests/test_run_failure.py` only, candidate `0f7465c`.
Accept: generic500; failed/finished run; all partial output rolled back; prior success intact; tenant denial; original error retained.
Gate: final exact-head full/quick proof, independent Tester/Reviewer PASS, separate owner merge.

### E3: Shared application and repository operations
Repo: S64. Depends: E2-02 merged. Children: E3-01 run execution service; E3-02 campaign operations; E3-03 lead/evidence reads.
Scope: `app.py`, new narrow application/repository modules, focused public tests; freeze paths per child.
Accept: REST behavior, evidence, counts and failures unchanged; tenant scope in queries; domain stays pure; no provider SDK in domain.
Gate: no schema/auth changes hidden in extraction; preserve failure handling and independent exact-head proof.

### E4: Durable execution and truthful health
Repo: S64. Depends: E3. Children: E4-01 schema/lease proposal; E4-02 job claim/heartbeat; E4-03 retry/cancel/recovery; E4-04 publication idempotency/health.
Scope: models and queue/worker application modules, migrations only after exact approval; app health as its own bounded child.
Accept: claim ownership/expiry, interrupted resume, bounded attempts, cancellation, one published snapshot on retry, moving worker heartbeat.
Gate: concrete schema/infrastructure approval; process death and DB outage recovery cannot be claimed from E2-02 alone.

### E5: Stable identity and source policy
Repo: S64. Depends: E3. Children: E5-01 model/policy proposal; E5-02 entity/location resolution; E5-03 registry enforcement; E5-04 suppression mapping.
Scope: model/application identity and policy modules, recorded fixtures; actual migrations/source entries separately approved.
Accept: shared-domain branches remain distinct; website/phone changes preserve identity/suppression; conflict enters review; disallowed purpose blocked.
Gate: exact schema, tenant/source, retention and redistribution decisions; no hostname-only identity or unapproved live source.

### E6: Bounded collection and stored artifacts
Repo: S64. Depends: E4/E5. Children: E6-01 HTTP transport/security contract; E6-02 recorded/native adapter; E6-03 artifact storage/provenance; E6-04 worker integration.
Scope: edge adapters, bounded fetch/storage mechanics and recorded transport tests; no browser/provider dependency by default.
Accept: safe DNS/connection/redirect destinations, byte/page/time bounds, hashes, tenant/run/source/request/budget binding, partial/blocked states.
Gate: approved source/security/storage/retention contract; mocked safety tests first; no real website calls in ordinary tests.

### E7: First deterministic pack
Repo: S64. Depends: E6. Children: E7-01 hours/chat/booking detectors; E7-02 dated review observations; E7-03 versioned scorecard/publication; E7-04 quality states.
Scope: pure detectors/rules/pack and recorded fixtures, with explicit rule/scorecard versions.
Accept: positive/negative/unknown/conflict/stale/partial cases; completed absence scope; supported reasons; reproducible points; truthful QA.
Gate: scoring/quality judgement values approved; preserve old fixture regressions; no after-hours phone claim from missing website markers.

### E8: Recorded decision contract and baseline
Repo: S64. Depends: E5/E7. Children: E8-01 typed port/results; E8-02 strict parser/baseline; E8-03 server-owned question bundle/policy.
Scope: provider-neutral decision modules and synthetic fixtures; task/evidence/model/question/policy hashes and explicit outcomes.
Accept: exact answer IDs/types/bounds; unknown/abstain/error states; hostile source text cannot alter policy; blocked data/budget causes no request.
Gate: no hosted call or SDK dependency; baseline remains usable; independent tags are not forced into exclusive S64/MCA/resale labels.

### E9: TypeSafe adapter and decision persistence
Repo: S64. Depends: E8. Children: E9-01 exact SDK/model/processing proposal; E9-02 mocked adapter; E9-03 decision persistence/cache; E9-04 disabled/shadow integration.
Scope: edge adapter and application persistence, exact dependency/schema changes only after approval.
Accept: bounded request/retry/deadline, pinned returned model, tenant/evidence-bound cache, measured usage/cost, no baseline publication changes in shadow.
Gate: account/model/SDK availability verified at dispatch; hosted processing, dependency and schema approval; no fabricated probabilities.

### E10: Shadow evaluation
Repo: S64. Depends: E9. Children: E10-01 approved labeled corpus/gates; E10-02 reproducible evaluator; E10-03 per-tag comparison report.
Scope: synthetic/approved evaluation data and offline comparison; deployment/model calls stay separately scoped.
Accept: per-tag false positives/negatives, abstention, coverage, cost/latency, provenance and repeatability; baseline leads unchanged.
Gate: owner chooses corpus/quality/promotion values; no tuning the judge or automatic active promotion.

### E11: Tenant-scoped queries and exports
Repo: S64. Depends: E5/E7 and G07 contract. Children: E11-01 versioned snapshot contract; E11-02 query/JSONL service; E11-03 CSV view; E11-04 suppression/dispositions.
Scope: shared application query/export services and REST adapters; no cross-database reads.
Accept: stable IDs/versions, purpose/tenant denial, suppression exclusion, safe CSV cells, permitted evidence fields, explicit expiry/test origin.
Gate: destination/retention/source permissions; new auth or schema changes need a concrete proposal.

### E12: Growth integration rollup
Repos: separate S64 and Growth child branches. Depends: E11 plus G01-G11 prerequisites.
Children: G08-G13 below; contract counterparts in S64 get their own scoped child, never one agent editing both repositories.
Accept: recorded campaign through export/import/operator evidence; safe replay, newer/older snapshots, suppression and non-sendable fixtures.
Gate: shared contract accepted on both sides; no silent replacement of existing discovery before accepted cutover proof.

### E13: Manual HVAC pilot
Repo: S64/Growth operator release, separate bounded setup and evidence tasks. Depends: E12 and required Growth safety/contact gates.
Scope: one explicitly approved campaign/geography with recorded policy/quotas and operator review.
Accept: genuine source/evidence quality, costs, identity, failure/recovery and export checked against the approved pilot contract.
Gate: exact live source/provider/budget/processing authorization; no automatic outreach or schedule.

### E14: Recurring collection
Repo: S64. Depends: proven E13 and durable recovery. Children: E14-01 schedule contract; E14-02 checkpoint/freshness; E14-03 pause/cancel/overlap prevention.
Scope: application scheduling over the existing queue; infrastructure/timers separately proposed.
Accept: bounded recurring runs, no duplicate overlapping runs, unchanged data skipped, pauses stop new expensive work, recovery proven.
Gate: owner-approved schedule/budget/source policy and deployment; no unattended promotion from a successful fixture.

### E15: MCA and resale packs
Repo: S64. Depends: accepted core, identities/source policy and exports. Children: E15-01 MCA qualifier/source proposal; E15-02 MCA recorded pack; E15-03 buyer resale contract; E15-04 resale recorded pack.
Scope: versioned pack-specific rules/fixtures; shared engine retained; no marketplace, pricing or lending feature.
Accept: dated activity and buyer requirements proven by permitted evidence; conflict/unknown explicit; permitted destination/required fields checked.
Gate: exact jurisdiction/source/redistribution and scorecard decisions; no distress, credit eligibility or funding inference.

### E16: Active decisions, MCP and operations
Repo: S64, with separate Growth client work only if required. Depends: task-specific accepted evaluations and shared services.
Children: E16-01 one-task promotion proposal; E16-02 MCP adapter; E16-03 audit/health/recovery runbook and packaging proposal.
Accept: only promoted decisions affect signals; REST/MCP share services/authorization; private operator access and measured recovery.
Gate: active-promotion, auth/retention/infrastructure/deployment approvals remain specific; no second business-logic pipeline.

## Growth prerequisite and integration cards

### G00: Reconcile the Growth baseline
Repo: Growth. State: planned remaining children; G00-01 inventory complete. Worktree: `.worktrees/g00-baseline-audit-1016`, local base `3d8e717` preserved.
Children: G00-01 read-only four-commit inventory, complete; G00-02 isolated baseline validation/credential scan; G00-03 proposed private fast-forward reconciliation. Preserve all four commits.
Accept: inventory local-only changes, known defects, test obligations and proposed exact remote reconciliation without losing work.
Gate: freeze the accepted Growth base before implementation PRs; private visibility/history scan before any new publication.

### G01: Contact/agreement contract
Repo: Growth. State: ready for a documentation draft after completed G00-01 inventory. Scope: `docs/BUILD_SPEC.md`, `docs/BUILD_PLAN.md`, `docs/PROGRESS.md`, new `docs/contracts/audit-eligibility-v1.md`.
Accept: contact and affirmative audit agreement have actor/source/time, withdrawal/reapproach semantics; lifecycle stage alone is insufficient.
Split: reuse activities if sufficient; freeze any required schema proposal before G02. No runtime behavior changes in this child.
Gate: reconcile contradictory docs/tests; no inferred agreement from stage. Merge waits for accepted G00 baseline; this draft cannot authorize runtime or baseline publication.

### G02: Core audit eligibility
Repo: Growth. Depends: G01. Candidate paths: new `services/contact.ts`, `services/index.ts`, `agents/audit.ts`, `services/approvals.ts`, focused guardrail tests.
Accept: no-contact/contact-only/withdrawn/wrong-workspace denied before spend; valid agreement works; invalidated draft cannot be approved.
Split: schema only if proven necessary by G01; broad fixture adjustments become their own child.
Gate: shared core guard for CLI/API/MCP; no public bypass; reserve audit.ts, test runner and service barrel.

### G03: Human contact recording
Repo: Growth. Depends: G02 service contract. Candidate paths: API server, dashboard api/Board and new ContactRecord component, focused API/UI proof.
Accept: human records actual contact/agreement without pretending a send happened; stage dropdown cannot manufacture permission; keyboard/errors work.
Split: API and UI children if scope exceeds cap or shared-file ownership conflicts.
Gate: MCP cannot grant agreement or approve/send; public video host stays token-only.

### G04: Evidence-honest audit wording
Repo: Growth. Depends: G00. Candidate paths: `agents/audit.ts`, `integrations/anthropic.ts`, focused findings/tests; script template only if contract changes.
Accept: missing markers/failed fetch/unknown hours never become categorical phone-system claims; dated complaint reports remain paraphrased.
Split: template and mocked-model output paths if needed; retain revenue/benchmark restrictions.
Gate: serialize with G02/G05b/G06 on audit, Anthropic and guardrail tests; no hosted model calls.

### G05a: Safe URL fetch boundary
Repo: Growth. Depends: G00. Candidate paths: `lib/website-check.ts`, new `lib/public-url.ts`, `lib/leads.ts`, mocked transport/DNS tests.
Accept: unsafe schemes/credentials/private or mixed DNS destinations and redirect hops blocked; request bytes/time/redirects bounded.
Split: policy and connection transport before dispatch if needed; IPv6/rebinding claims require matching connection behavior.
Gate: concrete security-sensitive transport proposal; no real website requests.

### G05b: Credential-safe failures
Repo: Growth. Depends: G05a. Candidate paths: new `lib/diagnostics.ts`, activities/jobs/Anthropic/audit/website checks/API, focused sentinel tests.
Accept: useful error categories/correlation retained; no credential-bearing URLs, headers, raw provider bodies or arbitrary exception text escapes, including full DSNs in test preflight failures.
Split: shared formatter then separate callers so each child fits the cap and reservations.
Gate: do not bulk rewrite historical stored records; reserve central API/agent/test paths.

### G06: Offline fixture guarantee
Repo: Growth. Depends: G00; serialize shared files. Children: G06-01 engine offline; G06-02 video offline; G06-03 preserve legacy import fixture origin in leads/discovery and focused tests.
Accept: fixture mode calls no hosted LLM/TTS or real site even when credentials exist; test origin remains non-sendable through import.
Split: root engine and separate video install get separate children/checks.
Gate: explicit opt-in live smoke remains separate; no dependency hoisting or provider spend.

### G07: Freeze handoff v1
Repo: separate Growth/S64 children. Depends: E5/E7 design; draft may start after G00, final freeze precedes E11/G08.
Scope: new contract document and synthetic schema/examples; one schema owner with version/hash-matched consumer fixtures.
Accept: stable identity/snapshot, tenant/destination, provenance/states/coverage, expiry, suppression/test origin and separate scores are specified.
Gate: no hostname fallback, inferred tenant mapping or silent relabeling of the legacy staging format; no runtime import yet.

### G08: Validate handoff payloads
Repo: Growth. Depends: frozen G07. Candidate paths: new `lib/s64-snapshot.ts`, synthetic contract cases and minimal test runner wiring.
Accept: wrong version/target, malformed or missing evidence, illegal states and expired payloads rejected without writes/network.
Split: keep validation separate from persistence and preserve UNKNOWN/partial coverage.
Gate: legacy input remains explicitly legacy; shared test runner is an exclusive reservation.

### G09: Stable entity/snapshot mapping
Repo: Growth. Depends: G08/E5. Candidate paths: next unallocated migration, schema, new `services/s64-import.ts`, owned-DB tests.
Accept: workspace/source/entity-location mapping; concurrent replay creates no duplicate; shared-domain branches distinct; changed site preserves suppression.
Split: exact schema proposal/approval before persistence implementation; freeze migration number at dispatch.
Gate: rollback/concurrent replay proof; no stage/contact/client data overwrite.

### G10: Apply snapshots and invalidate stale material
Repo: Growth. Depends: G09. Candidate paths: import service, service barrel/pipeline/approvals and focused tests.
Accept: old snapshots cannot replace newer evidence; lifecycle/contact/suppression retained; changed evidence sends dependent approved material to review.
Split: snapshot apply and approval invalidation as separate children when needed; keep S64 score separate from Growth priority.
Gate: never rerun discovery to overwrite S64's evidence; reserve approvals and service barrel.

### G11: Server-side API adapter
Repo: Growth. Depends: G10 and versioned S64 API. Candidate paths: new `integrations/s64.ts`/`services/s64.ts`, config/service barrel/API, env example, mocked tests.
Accept: configured server-side tenant/auth mapping, bounded requests/pagination, safe replay, outage distinct from an empty result.
Split: file adapter first through the same validate/apply services, then API transport.
Gate: concrete auth/config proposal; no browser credential, arbitrary tenant header or direct S64 DB read.

### G12a: Operator evidence view
Repo: Growth. Depends: G10 read contract. Candidate paths: pipeline read service, dashboard api, new S64Evidence, Board/Queue and UI proof.
Accept: source/capture/expiry, unknown/partial states, reasons, separate scores, test origin and stale/review flags visible through safe links.
Split: backend read projection and UI as separate children if needed.
Gate: no automatic audit generation; reserve dashboard api and shared page files.

### G12b: Operator run status
Repo: Growth. Depends: G11 and S64 run-control contract. Candidate paths: S64 service/API, dashboard api and Activity or new S64Runs view.
Accept: real queued/running/succeeded/failed/cancelled status and counts; sanitized failures/outage; keyboard/error proof.
Split: read status before controls; unsupported controls remain unavailable.
Gate: a Growth pause button must not imply S64 pause until the real control contract exists.

### G13: Synthetic integrated journey
Repos: separate scoped test children. Depends: G01-G12/E11 and relevant safety gates; test-runner paths frozen at dispatch.
Accept: recorded campaign/export/import/operator review; replay, old/new, suppression, branch identity, changed evidence, fixtures and outage cases.
Split: contract producer/consumer checks, then the one recorded cross-repository journey.
Gate: isolated owned DBs and zero providers/outreach; live pilot is E13, not this test task.

## Exclusive reservations

S64: app.py, models/migration numbering, shared harness/judge inputs and public service interfaces.
Growth: guardrails.ts/test runner, services/index.ts, api/server.ts, dashboard/api.ts,
audit.ts, anthropic.ts, migration numbering and package/lockfiles. Assign one writer per
reservation. A missing owner/base/allowlist means planned, never implicit permission.
