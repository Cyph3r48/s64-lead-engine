# S64 to Growth handoff v1 proposal

Status: G07 draft, 2026-10-20. This is a proposed interface for review, not a frozen
schema, an exporter or an importer. E5 identity/source-policy design and E7 publication
design must be accepted before freezing it. No source, tenant, retention, deployment
or sending permission is granted here.

Reviewed source bases: S64 `dd6a39d`; Growth `cadc3e3`. The earlier integrated product
plan remains on `plan/integration-plan-1016` in `docs/INTEGRATED-PRODUCT-PLAN.md`.

## Responsibilities and transport

S64 publishes explainable, permitted intelligence. Growth owns its operator workflow,
sales priority, contact/agreement, human approvals, audits and video. Importing a lead
must not create an audit, approval, render job, contact event or outbound message.

Keep both databases and their migrations separate. Start with a recorded JSON file
export/import. A later authenticated API calls the same application services and uses
the same envelope. No cross-database queries, browser-held S64 credentials or operator
routes on Growth's public video host.

## Proposed envelope

The names below are proposed. Freeze their exact types, required fields, maximum sizes,
unknown-field policy and canonical content-hash rules with one schema and matching
synthetic fixtures before either runtime adapter is implemented.

| Group | Required information | Meaning |
| --- | --- | --- |
| Contract | schema/version and source-system namespace | Explicit supported version, never inferred from fields |
| Delivery | source tenant, destination ID, permitted purpose, grant/policy ID and version | Selects a server-configured destination binding; payload values are not authority |
| Identity | stable source entity ID and location ID | Distinguishes shared-domain branches and survives phone/website changes |
| Snapshot | immutable snapshot ID, stable stream ID, positive revision, generated time and expiry | Orders snapshots within one defined stream and detects replay |
| Run context | campaign ID, run ID, lead-pack ID/version and scorecard version | Makes the finding reproducible for its campaign purpose |
| Business | display name, address and permitted business contact/website fields | Observed attributes, never identity keys or an invented owner name |
| Qualifier | rule/version, result, referenced observations | Explains the campaign's primary gate separately from ranking reasons |
| Opportunity | S64 score and reason breakdown, each linked to a signal | Source intelligence, not Growth sales priority |
| Signals | ID, code, rule version, state, observation references, observed/expiry times | Versioned interpretations of captured observations |
| Observations | ID, field, explicit state, value, detector version and coverage | Preserves checked absence, unknown, partial and conflicting results |
| Provenance | permitted evidence ID/reference, source URL, capture time, content hash and source-policy version | Binds each observation to source proof available to the intended recipient |
| Source publication | publication time when known, distinct from capture time | A newly captured old review is still an old review |
| Restrictions | source suppression status, scope, revision and effective/expiry times | Supplements Growth's own active suppressions; cannot clear them |
| Origin | live or test, established by the trusted source pipeline | A test snapshot stays non-sendable after persistence and replay |

IDs are opaque source identifiers, namespaced by source system and tenant. Do not require
the adapters to derive them from a hostname, phone, display name or address. Mapping an
entity/location to an existing Growth business requires an explicit, unambiguous mapping.
An ambiguous match enters operator review without merging records or spending on enrichment.

Do not overload the existing Growth place_id with a changing website hash. The mapping
storage and any necessary migration belong to a separately reviewed implementation task.
This draft does not select a schema or permit rekeying existing businesses.

## Scope and authorization

The receiving service verifies the authenticated source, source tenant, destination and
permitted purpose against its own binding before accepting any content or returning data.
Neither the file nor a browser supplies the authoritative Growth workspace. Reject missing,
unknown or mismatched bindings without writes or disclosure of another workspace's data.

The exporter applies the same tenant/destination checks and the source policy's export and
redistribution permissions. A source URL alone does not grant collection, hosted processing,
retention or resale permission. MCA/resale purposes require their separately accepted policy.
No adapter invents a default tenant or destination to rescue an invalid record.

## Evidence, time and publication

Every score reason resolves to its signal, observations and permitted provenance. A broken
reference, absent source proof or unsupported rule/scorecard version blocks ordinary import.
Do not translate a review classification into source evidence or an absent website widget
into a factual claim about phone handling.

Preserve PRESENT, ABSENT, UNKNOWN, NOT_FOUND and CONFLICTING as distinct states. ABSENT
requires the completed detector scope specified by its accepted rule. Missing/blocked/partial
coverage cannot become ABSENT. Coverage requirements and quality thresholds are defined by
the accepted pack, not chosen by this transport.

Use explicit UTC times. Capture, source publication, observation, generation and expiry
remain separate. Missing capture time, future/invalid evidence or an expired snapshot cannot
become usable because it was imported today. Clock tolerance and retention/expiry rules need
their existing policy decisions; this draft sets no new durations or thresholds.

Only publication-eligible snapshots with at least one supported opportunity reason use
the ordinary published-lead path. A zero-reason snapshot is refused. Incomplete or
conflicting records need an explicitly designed review path; they must not inherit a literal
quality_status of approved or evidence_status of complete. Import must verify the promised
evidence rather than trusting those labels.

Raw review text and stored artifacts are not exported by default. Export references and
permitted summaries only when the accepted source policy allows the recipient to use them.
An evidence URL must resolve through scoped access; the contract is not a fetch instruction.
Any later artifact retrieval needs the separately reviewed safe transport and access controls.

## Replay and updates

Record an import receipt keyed by source system, source tenant, destination and immutable
snapshot ID. Repeating the same validated content is a no-op. Reusing that ID for different
content is a conflict, not an update. Receipts and business/evidence changes commit together;
an interrupted import cannot leave a successful receipt for a partial write.

The source defines one stable stream ID and revision sequence for a documented combination
of entity/location, campaign and pack. A later revision may append a new immutable snapshot.
Do not compare unrelated campaigns or packs as one sequence. Equal revisions with different
content conflict; lower revisions cannot overwrite a higher accepted revision. Keep evidence
capture time independently: a newer export timestamp cannot make older evidence current.

One accepted snapshot can be associated with several Growth views without duplicating a
business, audit or approval. Import preserves contact history, lifecycle, suppression and
Growth sales priority. It stores the S64 opportunity score under its own versioned meaning.

Changed evidence or claims must invalidate reuse of approvals for dependent material and
require review of the current revision. An unchanged replay does not create new review work.
The concrete dependency/revision storage and concurrency guard belong to G09/G10 and the
contact/agreement implementation, not an importer-local convention.

## Suppression and test origin

Active source restrictions and Growth suppressions both apply. Import cannot clear an opt-out,
cooldown or operator block. Suppression must follow the stable entity/location mapping through
aliases and contact-field changes. Removal requires its own authorized operation and revision;
absence of a suppression field is not removal.

Source suppression changes need delivery even when a lead is no longer publication-eligible.
Design that control update explicitly before freezing the interface; never wait for another
scoreable lead snapshot to carry an opt-out. No control update may create outreach permission.

A trusted test origin stays test through normalization, identity reuse, persistence, export,
approval, rendering and delivery refusal. The payload cannot relabel a test record as live.
Conflicting/unknown origin blocks delivery until resolved. Approval never overrides test origin,
suppression or missing actual contact/agreement. Historical unmarked imports are not presumed live.

## Current code gaps

| Existing behavior | Required before the integrated journey |
| --- | --- |
| S64 Lead and Business UUIDs exist; durable location identity is not modeled | E5 defines stable entity/location mapping and its lifecycle |
| Lead API reports snapshot_version 1 and fixed quality/evidence labels | Immutable snapshot, review status and publication checks are implemented and proven |
| Signal expiry exists; export policy/destination grants do not | Approved source/destination policy and scoped exporter |
| Linked-row reads rely on a tenant-owned parent and graph integrity | Separate authorization review before exposing new export/read interfaces |
| Growth staging JSON has entries/sources and optional review ratings | Explicit new-version validation; legacy importer remains named and separate |
| Growth legacy identity favors website/phone and refreshes evidence | Stable source mapping, receipts, conflict handling and approval invalidation |
| Legacy synthetic imports can lose the fixture marker | G06-03 correction; no claim that historical unmarked rows were repaired |
| Growth audit eligibility currently relies on lifecycle state | G01-G03 actual contact/agreement and current-revision guards |
| Sources/providers/collection and durable workers remain separate phase work | No fixture result is a live-collection or recovery acceptance |

## Freeze and implementation checks

Before freezing v1, reviewers must accept the E5/E7 designs, destination grant and restriction
update semantics, mapping/receipt storage proposal, canonical hash rules, explicit limits and
machine-readable schema. One schema owner supplies hash-matched fixtures to both repos.
The draft can advance review without authorizing those protected or policy decisions.

Required synthetic cases include unsupported version, wrong tenant/destination/purpose,
shared-domain locations, changed contact details, ambiguous mapping, missing evidence or reasons,
unknown/partial/conflicting/stale/future input, suppression-only update, test-origin downgrade,
duplicate and conflicting replay, revision rollback and interrupted receipt persistence.
Prove zero writes/network on preflight refusal, exact retry behavior, unchanged contact/history,
separate scores and current-revision approval refusal. Use the same cases for file and API
transports when the API is added. Neither adapter may create an automatic sending path.
