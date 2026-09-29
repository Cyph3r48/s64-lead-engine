"""The Structured64 local-business pack: metadata, qualifier, declared signals, recorded input.

Packs are immutable at a version; campaigns pin this version. The pack declares rules;
the domain evaluates them generically.
"""

from decimal import Decimal
from pathlib import Path

from s64_lead_engine.domain import ObservationState, PackSpec, SignalRule

PACK_ID = "structured64-local-business"
PACK_VERSION = "1.0.0"
SCORECARD_VERSION = "structured64-1.0.0"
SIGNAL_RULE_VERSION = "structured64-signals-1.0.0"
SIGNAL_CONFIDENCE = Decimal("1.0000")  # deterministic detectors, no model inference in this pack version

SIGNALS = (
    SignalRule(
        code="after_hours_capture_gap", role="ranking_signal", field="site.chat_widget",
        trigger=ObservationState.ABSENT, category="automation_gap", reason="no_chat_detected", points=20,
    ),
)

PACK = PackSpec(qualifier_min_pages=1, rule_version=SIGNAL_RULE_VERSION, expiry_days=30, rules=SIGNALS)

# ponytail: recorded fixture stands in for the live crawl until the source adapters exist.
RECORDED_INPUT = Path(__file__).resolve().parents[2] / "tests" / "fixtures" / "structured64_known_business.json"