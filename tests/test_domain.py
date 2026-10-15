"""Pure domain scoring: the published total is the sum of the signals that actually fired.

No database, no app, no fixture file. `domain.evaluate` is the whole subject, and it is pure
by design, so this module imports nothing heavier than enums and dataclasses.

WHY THIS EXISTS. The harness's mutation set showed that a check asserting a score merely
*moved* cannot catch a score pinned to a constant. Every total below is a literal, so a
constant score, an off-by-one sum, or a dropped rule fails here rather than passing quietly.
"""

from s64_lead_engine.domain import ObservationState, PackSpec, SignalRule, evaluate

RULE_VERSION = "test-signals-1.0.0"


def rule(code: str, points: int, field: str) -> SignalRule:
    """One PRESENT-triggered rule. Only the field and points matter to the sum contract."""
    return SignalRule(code=code, role="ranking_signal", field=field,
                      trigger=ObservationState.PRESENT, category="automation_gap",
                      reason=f"{code}_reason", points=points)


def pack(*rules: SignalRule) -> PackSpec:
    return PackSpec(qualifier_min_pages=1, rule_version=RULE_VERSION, expiry_days=30, rules=rules)


def recorded(*fields: str) -> dict:
    """A qualified candidate with one successfully fetched page and one PRESENT observation per field."""
    return {
        "pages": [{"url": "https://example.invalid/", "http_status": 200}],
        "observations": [{"field": field, "state": "PRESENT", "value": True} for field in fields],
    }


def test_one_fired_signal_scores_its_own_points():
    result = evaluate(recorded("site.chat_widget"),
                      pack(rule("chat_present", 7, "site.chat_widget")))

    assert result.qualified is True
    assert result.score == 7
    assert [signal.code for signal in result.signals] == ["chat_present"]


def test_two_fired_signals_sum_to_their_literal_total():
    result = evaluate(recorded("site.chat_widget", "site.booking_widget"),
                      pack(rule("chat_present", 7, "site.chat_widget"),
                           rule("booking_present", 11, "site.booking_widget")))

    assert result.score == 18
    assert [signal.code for signal in result.signals] == ["chat_present", "booking_present"]


def test_an_unmatched_rule_contributes_nothing():
    result = evaluate(recorded("site.chat_widget"),
                      pack(rule("chat_present", 7, "site.chat_widget"),
                           rule("never_fires", 50, "site.absent_field")))

    assert result.score == 7
    assert [signal.code for signal in result.signals] == ["chat_present"]
