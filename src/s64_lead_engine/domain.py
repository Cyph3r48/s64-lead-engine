"""Pure domain: enums, pack rule shapes, and the deterministic evaluation. No framework or DB imports."""

import enum
from dataclasses import dataclass


class CampaignMode(enum.StrEnum):
    exact = "exact"


class PrimaryQualifier(enum.StrEnum):
    verified_business_website = "verified_business_website"


class RunState(enum.StrEnum):
    draft = "draft"
    ready = "ready"
    queued = "queued"
    running = "running"
    succeeded = "succeeded"
    failed = "failed"
    cancelled = "cancelled"


class ObservationState(enum.StrEnum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    UNKNOWN = "UNKNOWN"
    NOT_FOUND = "NOT_FOUND"
    CONFLICTING = "CONFLICTING"


@dataclass(frozen=True)
class SignalRule:
    """One declared signal: which observation field it reads and the reason it yields."""

    code: str
    role: str
    field: str
    trigger: ObservationState
    category: str
    reason: str
    points: int


@dataclass(frozen=True)
class PackSpec:
    qualifier_min_pages: int
    rule_version: str
    expiry_days: int
    rules: tuple[SignalRule, ...]


@dataclass(frozen=True)
class SignalResult:
    """A fired signal; every emitted signal carries at least one evidence field."""

    code: str
    role: str
    category: str
    reason: str
    points: int
    value: bool
    evidence_field: str


@dataclass(frozen=True)
class Evaluation:
    candidates: int
    qualified: bool
    signals: tuple[SignalResult, ...]
    score: int


def _coverage_complete(observation: dict) -> bool:
    coverage = observation.get("coverage") or {}
    required, fetched = coverage.get("pages_required", 0), coverage.get("pages_fetched", 0)
    return required >= 1 and fetched >= required


def evaluate(recorded: dict, pack: PackSpec) -> Evaluation:
    """Qualifier first, then declared signals. UNKNOWN never becomes ABSENT: an ABSENT
    trigger also requires completed detector coverage, so a failed crawl yields no signals."""
    fetched = sum(1 for page in recorded.get("pages", []) if page.get("http_status") == 200)
    qualified = fetched >= pack.qualifier_min_pages
    signals: list[SignalResult] = []
    if qualified:
        by_field = {obs["field"]: obs for obs in recorded.get("observations", [])}
        for rule in pack.rules:
            observation = by_field.get(rule.field)
            if observation is None or observation.get("state") != rule.trigger:
                continue
            if rule.trigger == ObservationState.ABSENT and not _coverage_complete(observation):
                continue
            signals.append(SignalResult(
                code=rule.code, role=rule.role, category=rule.category, reason=rule.reason,
                points=rule.points, value=True, evidence_field=rule.field,
            ))
    return Evaluation(candidates=1, qualified=qualified, signals=tuple(signals),
                      score=sum(signal.points for signal in signals))