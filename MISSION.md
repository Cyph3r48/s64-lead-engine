# Mission

**Derived from:** `S64_Lead_Engine_Software_Specification.docx` v2.0 (21 Sep 2026);
machine-readable copy at `docs/SPEC.md`.
**Last reconciled with that PRD:** 2026-09-25

## What the S64 Lead Engine is

A configurable lead intelligence service. A user describes the businesses they want and
why those businesses may be a fit. The system turns that request into a versioned campaign
specification, discovers candidate businesses, resolves duplicates, examines permitted
public sources, records evidence, derives signals, scores the candidates, and delivers
explainable lead records.

The operating method is buyer-first and evidence-driven. The campaign defines who should
receive the lead and one observable primary qualifier, names the permitted source that can
prove it, and sends only qualifying candidates into deeper analysis. Additional
observations improve ranking; they never become hidden eligibility gates. Borderline
evidence goes to review instead of being guessed into a positive or negative result.

Assumptions baked into this build: single-deployment modular monolith with separate worker
processes; one first-party pack (`structured64-local-business`); multi-tenant from the
first migration because tenant isolation is a hard invariant; no outreach, ever.

## Who it is for

- **Campaign operator** — creates a campaign, reviews the generated specification, starts a
  run, monitors cost and progress, reviews and exports leads, records corrections.
- **Sales or call-centre user** — retrieves an approved lead list, sees the evidence behind
  each reason, records dispositions, respects suppression.
- **Host application or agent** — creates campaigns, starts runs, queries leads, fetches
  evidence, records dispositions through REST or MCP.
- **Administrator** — configures tenants, credentials, provider and source policy, quotas,
  retention, pack versions, audit access.

The S64 Lead Engine is not a CRM, not an outreach system, and not a general-purpose web
scraper.

## Core capabilities (in scope)

The factory may accept issues in these areas, once each area's own phase is open.

**Campaign definition**
- Guided and exact campaign specification creation, validation, versioning
- Exactly one pack-approved primary qualifier per campaign, with source, rule version,
  pass state, and borderline action

**Collection and evidence**
- Discovery and deduplication of operating business candidates
- Identity resolution and corroboration rules
- Site inspection: native fetch, Playwright, ScrapeGraphAI adapter
- Source registry, per-domain rate limits, robots policy, source removal workflow
- Artifact storage with hashes and opaque IDs; observation and provenance records

**Detection, signals, scoring**
- Deterministic detectors: open hours, chat, booking, contact flow, mobile, technology,
  freshness indicators
- Signal derivation and deterministic, versioned scoring with reason codes
- Published leads with score breakdown and at least one evidence-backed reason

**Review intelligence**
- Review source adapters, retention modes, deduplication, classification, QA
- Optional Jev decision service behind a provider-neutral decision contract, shadow mode
  first, baseline always available

**Interfaces and operation**
- REST and MCP over the same application services, exports (CSV, JSONL), dispositions
- Durable async workers: leases, retries, cancellation, budgets, throttles, run resume
- Observability, audit, security controls, tenant isolation, retention and deletion

**Lead Packs**
- `structured64-local-business` 1.0.0 (first), then 1.1.0 with decisions
- `mca-signal` and vertical-resale packs later, without changing the core data model

## Out of scope — the factory must never build this

Issues asking for any of these are rejected at triage, even when they are popular, well
argued, and easy to implement. This list is how drift gets recognised as drift.

**Never, not "not yet."** Rejected forever, including the quarter it lands on a roadmap.

**Outreach and contact**
- Sending email, placing calls, sending SMS, or any autonomous outreach
- Consent, calling-hours, or channel policy for contact (a downstream system's job)
- Buying data

**Prohibited collection**
- Bypassing login, paywalls, CAPTCHAs, access controls, or technical restrictions
- Ignoring source terms or the configured robots policy
- Promising or attempting universal scraping

**Financial and sensitive inference**
- Credit decisions, underwriting, funding offers, lender matches
- Inferring financial distress, protected traits, personal wealth, or sensitive attributes

**Marketing surfaces**
- Ad campaigns, ad creative, property-image renderings, personalized microsites
- Lead pricing or media-spend decisions

**Wasted effort and guesswork**
- Deep research of every discovered candidate — expensive work is reserved for candidates
  that pass cheaper gates
- Estimating literal website age from appearance

**Deferred, explicitly NOT out of scope.** These are backlog, kept off the list above on
purpose so the factory does not reject them when their turn comes: training a custom ML
model; a visual workflow builder; a plugin marketplace; a general-purpose browser agent.

## Hard invariants (not tunable by any issue)

These are not features. They define what this product is. The factory cannot modify them
even if an issue asks nicely, gives a good reason, or calls it a bug. Changing one requires
a human commit to this file.

1. **Tenant isolation.** Tenant A cannot read, export, or infer Tenant B's data. Proven by
   automated isolation tests, not by review.
2. **No evidence, no fact.** Every score reason resolves to observation(s) that resolve to
   captured provenance. An inference is never presented as a sourced fact. A semantic
   decision adds interpretation, never source proof.
3. **`UNKNOWN` is not `ABSENT`.** Absence is never claimed unless the detector completed its
   required scope; coverage details are stored with the observation. A blocked, parked,
   unrelated, or partial read is `UNKNOWN`, `ABSENT`, or `CONFLICTING` as appropriate and
   never silently becomes a negative fact.
4. **Collection is authorised and recorded.** Only sources in the approved registry, each
   with owner, purpose, fields, terms review date, robots policy, retention rule, and
   allowed tenants. Every external request is bound to a run, tenant, source policy,
   request ID, and budget record.
5. **Publication is the end of the line.** The engine may prepare evidence for a downstream
   action but stops at publication. Suppression events recorded here prevent later export
   for the same scope.
6. **Scoring is deterministic and versioned.** The same signals and scorecard version
   recalculate the same scores. A reason code or score semantics change requires a
   versioned pack or scorecard, so its effect can be measured.
7. **Tenant identity and secrets are never weakened.** No anonymous path, no relaxed
   authorisation, no secret in a tracked file or a log.
8. **The factory cannot modify its own governance.** `MISSION.md`, `FACTORY_RULES.md`, and
   `AGENTS.md` are the constitution. A PR touching any of them is an automatic reject.

## Allowed evolutions

Explicitly in scope, so the factory does not reject them as architectural drift:

- Adding a Lead Pack (`mca-signal`, a vertical-resale pack, a new pack version) without
  changing the core data model
- Swapping or adding a model provider behind the internal contract, including the
  provider-neutral decision contract
- Adding detectors, source adapters, or review sources that are registry-approved
- Promoting a Jev task from disabled to shadow to active, one task at a time, only on
  measured gates
- Improving performance, coverage, and evidence quality freely

## Definition of done

Every change the factory ships clears all three gates. A PR that skips one is not done.

**Gate 1 — static checks and tests pass.**

```bash
uv run ruff check .
uv run pytest -q
```

**Gate 2 — the product quality bar.** A published lead carries a score breakdown and at
least one evidence-backed reason; unknown and conflict states are explicit, never
collapsed; no score reason exists without accessible evidence.

**Gate 3 — the end-to-end path passes as a real user.** Driven by the harness against a
running instance:

1. Start the app and confirm `APP_STARTED` (health endpoint returns its known body, worker
   alive against a moving queue).
2. Create a campaign in exact mode via REST with the Structured64 pack's primary qualifier.
3. Start the run and poll it to a terminal state.
4. `GET` the published lead and assert every reason code resolves to a signal, observation,
   artifact, and source URL — and that a fixture whose true answer is `ABSENT` or `PRESENT`
   is not reported as `UNKNOWN`.

Runs on every change touching runnable code, including changes that "seem unrelated".

**Walking skeleton (built first, deliberately tiny).** The thinnest slice yielding one
assertable behaviour: exact-mode campaign → run → one published lead with one
evidence-backed reason, over REST, with Postgres and a health endpoint. **Not** in the
skeleton: guided mode, MCP, exports, dispositions, review intelligence, Jev, Playwright,
ScrapeGraphAI, discovery sources, the MCA pack, any UI. Those are issues, and the factory
building them is the point.

## Non-goals

The S64 Lead Engine is explicitly not trying to be: a CRM, an outreach or contact system, a
general-purpose scraping platform, a data broker, a lending or underwriting tool, a
workflow-builder product, or a public self-serve SaaS.

When in doubt, the answer is "that is out of scope."

## Open questions — decisions nobody has made yet

These are undecided, not forbidden. **The factory may propose an answer to any of them**,
build against it, and record what it assumed — the merge is then held for a human. See
`FACTORY_RULES.md` §7.

- **Q1** ScrapeGraphAI managed v2 or an approved self-hosted path after the Phase 0 spike.
- **Q2** Which concrete model IDs, budgets, and data-processing settings each environment
  permits.
- **Q3** Which Jev tasks move from baseline to shadow to active, and in what order.
- **Q4** Confirm TypeSafe account access, data processing and retention terms, allowed model
  version, and current pricing — pin the tested version, aliases move.
- **Q5** Which quality thresholds a Jev task must clear to be promoted.

**These stop the factory** — they are on the irreversible list (`FACTORY_RULES.md` §7.3)
rather than open in the ordinary sense:

- Which discovery and review sources are contractually and technically approved for the
  first geography
- Which host application owns user authentication, and how tenant identity reaches REST
  and MCP
- Raw artifact and review-text retention periods by source and tenant
- Any threshold that decides whether a task is promoted (a judgement value, not a product
  value)
- MCA pilot jurisdictions and sources after legal review

Once answered, an entry moves to `.factory/decisions.md` with its answer and date. **A
decision is asked once.**

## What the factory does NOT own — permanently human

- **Whether a reason code is honest** — does this observation actually support this claim,
  or is it a defensible-sounding stretch.
- **Borderline evidence adjudication** — source conflicts, weak entity matches, ambiguous
  sensitive classifications, legal-policy exceptions.
- **Source-permission judgement** — is collecting from this source permitted, here, now.
- **Readability and UX** — does a first-time operator understand what the lead is telling
  them.

The factory owns the evidence model, the domain rules, the detectors, the scoring, and the
interfaces: the layer whose correctness can be asserted. That is where most of the risk
lives and it is the half that can be defended. The list above is reviewed by a person, on
purpose, forever. **A green gate means the machine-checkable layer is intact — it never
means the product is good.**
