# Integrated S64 product plan

Accepted direction, 2026-10-16: one operator workspace backed by two existing codebases.
This plan organizes delivery alongside the source [specification](SPEC.md). It does not
change protected governance, tenant authorization, source permissions or deployment.
The earlier evidence-led specification and receipts remain in the historical local
`plan/evidence-build-spec-1014` worktree; the task catalog here is the new dispatch index.

## Product boundaries

| Component | Responsibility |
| --- | --- |
| Growth Engine | Operator UI, campaign workflow, separate sales priority, contact/agreement, human approvals, audits, videos and downstream follow-through |
| S64 Lead Engine | Permitted collection, identity/location resolution, evidence, qualification, deterministic opportunity scores, snapshots, suppression and scoped exports |
| Jev adapter inside S64 | Optional evidence classification; disabled/baseline first, shadow before any task becomes active |

S64 stops at publication/export. Growth keeps its human approval boundary. A shared UI
does not merge the operator API with Growth's public token-only video host or expose S64
credentials in a browser. One later installer may launch several private processes.

## Shared lead pipeline

Campaign purpose selects S64-service, MCA-activity or buyer-specific resale packs. A
business can match several campaigns. These are not exclusive model labels or three apps.

Approved campaign/policy -> lightweight candidates -> entity/location and qualifier ->
bounded collection -> observations -> optional semantic decisions -> versioned signals
and deterministic score -> publication checks -> immutable snapshot -> scoped delivery.

Every reason must resolve to source evidence and capture time. Keep source publication
date separate from capture time; stale, future, conflicting and incomplete material stays
explicit. UNKNOWN is not ABSENT; absence needs completed detector scope. Qualifying and
publishing are separate counts. A lead needs at least one supported opportunity reason.
Phone handling cannot be inferred from missing website chat or booking controls.

MCA activity does not establish financial need, distress, credit eligibility or funding.
Resale needs explicit destination/redistribution permission in the source policy. Source
approval, retention, hosted processing, pack scoring and promotion decisions retain their
specific owner gates. No outreach, billing or marketplace is added to the S64 service.

## Handoff contract

Freeze one transport-neutral versioned envelope before implementing both adapters. Carry
tenant/destination, source system, stable entity/location, immutable snapshot/version,
campaign/run, pack/scorecard/policy versions, generated/captured/expiry times, observed
states/coverage, permitted evidence references, suppression and test origin. Keep S64
opportunity score separate from Growth sales priority. Hostname alone is not identity.

Replaying a snapshot must not create duplicate businesses/audits/approvals. Older evidence
cannot silently replace newer evidence; changed evidence invalidates dependent approved
material for review. Fixture origin remains non-sendable. Suppression survives aliases and
website changes. Both sides enforce tenant/destination scope server-side. No cross-database
reads. Start with recorded export/file import; add the API transport using the same services.

## Delivery phases

| Phase | Result | Required predecessor |
| --- | --- | --- |
| E0/E1 | Supported publication and trustworthy isolated harness, complete | Accepted on main |
| E2 | Validated input and terminal failure/rollback | E1; E2-02 pending |
| E3 | Shared application/repository operations | E2 |
| E4/E5 | Durable execution; stable identity and source policy | E3; concrete schema/policy approvals |
| E6/E7 | Bounded native collection; deterministic first-pack detectors/scores | E4/E5; approved source/scorecard |
| E8-E10 | Recorded decision contract, TypeSafe adapter, labeled shadow evaluation | Eligible evidence; exact processing/model/evaluation approvals |
| E11/E12 | Scoped export, Growth import and operator evidence/run views | Stable IDs/pack; handoff contract; Growth prerequisites |
| E13/E14 | Manual approved HVAC live pilot, then recurring collection | Proven synthetic journey; recovery and operator approval |
| E15/E16 | MCA/resale packs; separately promoted Jev tasks and MCP/operations | Task-specific evidence, source and release gates |

The [task catalog](../issues/INTEGRATION-TASKS.md) splits these parents into bounded
children. Growth prerequisites can advance while S64 foundations are built. Shared files
remain exclusive reservations, even across worktrees. No phase becomes ready merely
because its worktree exists. Do not branch future implementation from an unmerged dependency.

## Release evidence

First integrated milestone is a recorded campaign through durable execution, explainable
publication, versioned export, idempotent Growth import and an operator evidence view.
Prove tenant denial, suppression, stale/conflicting/partial input, replay, interrupted work,
rollback, test-origin propagation and unavailable optional providers. Fixture tests cannot
call websites, hosted LLM/TTS or send anything, even with credentials present. Jev output
must be typed, evidence-bound and allowed by policy; invalid results abstain rather than
invent probabilities. Numeric quality/promotion gates are owner decisions.

Every runnable S64 change keeps the full existing gates, independent Tester and complete
OCR review. Live collection, provider spend, schema/auth changes, merges and deployment
require their concrete approval. GitHub stays private after the build until explicitly changed.
