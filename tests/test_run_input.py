"""Run input validation: explicit input is client data, the built-in fixture is server data.

A malformed payload must be refused before a run row exists, so the row counts matter as much as
the status code.
"""

from __future__ import annotations

import hashlib
import json
import os
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from s64_lead_engine import lead_pack
from s64_lead_engine.app import create_app
from s64_lead_engine.models import Artifact, Business, Lead, Observation, Run
from s64_lead_engine.recorded_input import (
    RecordedInputFault,
    RecordedInputInvalid,
    load_recorded_fixture,
    validate_recorded_input,
)
from s64_lead_engine.settings import Settings

TOKEN = "s64-run-input-token"
OTHER_TOKEN = "s64-run-input-other-token"
TENANT = str(uuid.uuid4())
OTHER_TENANT = str(uuid.uuid4())
# Default is the Builder-owned fixture database; the gate points S64_TEST_DATABASE_URL at its own.
DSN = os.environ.get(
    "S64_TEST_DATABASE_URL",
    "postgresql+psycopg://s64:s64@localhost:5434/s64_test_e201_builder_1015_unit",
)
AUTH = {"Authorization": f"Bearer {TOKEN}"}
OTHER_AUTH = {"Authorization": f"Bearer {OTHER_TOKEN}"}
CAMPAIGN = {"mode": "exact", "business": {"what": "plumbing repair", "where": "Colorado Springs, CO"},
            "primary_qualifier": "verified_business_website"}


def fixture() -> dict:
    return json.loads(lead_pack.RECORDED_INPUT.read_text(encoding="utf-8"))


BAD_PAYLOADS = {
    "empty object": lambda r: r.clear(),
    "missing business": lambda r: r.pop("business"),
    "blank business name": lambda r: r["business"].update(legal_or_display_name="   "),
    "unknown observation state": lambda r: r["observations"][0].update(state="BOGUS"),
    "dangling source_url": lambda r: r["observations"][0].update(source_url="https://nowhere.invalid/"),
    "duplicate page url": lambda r: r["pages"].append(dict(r["pages"][0])),
    "duplicate observation field": lambda r: r["observations"].append(dict(r["observations"][0])),
    "negative coverage": lambda r: r["observations"][0].update(coverage={"pages_required": -1, "pages_fetched": 1}),
    "coverage not an integer": lambda r: r["observations"][0].update(coverage={"pages_required": "3"}),
    "method without version": lambda r: r["observations"][0].update(method={"kind": "detector", "name": "chat"}),
    "coverage count explicitly null": lambda r: r["observations"][0].update(coverage={"pages_required": None}),
    "http_status above storage range": lambda r: r["pages"][0].update(http_status=2**31),
    "invalid retrieved_at": lambda r: r["pages"][0].update(retrieved_at="not-a-date"),
    "page url is not a url": lambda r: r["pages"][0].update(url="peakplumbing"),
    "negative http_status": lambda r: r["pages"][0].update(http_status=-1),
    "ABSENT without coverage": lambda r: r["observations"][0].update(state="ABSENT", coverage=None),
    "pages is not a list": lambda r: r.update(pages={"url": "https://peakplumbing.example/"}),
}


@pytest.fixture(scope="module")
def client():
    tokens = {hashlib.sha256(token.encode()).hexdigest(): tid
              for token, tid in ((TOKEN, TENANT), (OTHER_TOKEN, OTHER_TENANT))}
    os.environ.update({"S64_TENANT_TOKENS": json.dumps(tokens), "DATABASE_URL": DSN})
    app = create_app(Settings(_env_file=None))
    with Session(app.state.engine) as session:
        for tid, name in ((TENANT, "Run input tenant"), (OTHER_TENANT, "Other tenant")):
            session.execute(text("INSERT INTO tenant (id, name) VALUES (:id, :name) ON CONFLICT (id) DO NOTHING"),
                            {"id": tid, "name": name})
        session.commit()
    yield TestClient(app, raise_server_exceptions=False)
    for key in ("S64_TENANT_TOKENS", "DATABASE_URL"):
        os.environ.pop(key, None)


def rows(client, tenant: str = TENANT) -> dict:
    """Row counts for one owned tenant. Nothing is ever truncated."""
    with Session(client.app.state.engine) as session:
        return {name: session.scalar(select(func.count()).select_from(model)
                                     .where(model.tenant_id == uuid.UUID(tenant)))
                for name, model in (("run", Run), ("business", Business), ("observation", Observation),
                                    ("artifact", Artifact), ("lead", Lead))}


def leads_for_run(client, run_id: str) -> int:
    with Session(client.app.state.engine) as session:
        return session.scalar(select(func.count()).select_from(Lead).where(Lead.run_id == uuid.UUID(run_id)))


def start(client, payload=..., headers=AUTH):
    campaign = client.post("/v1/campaigns", json=CAMPAIGN, headers=headers).json()
    url = f"/v1/campaigns/{campaign['campaign_id']}/runs"
    return client.post(url, headers=headers) if payload is ... else client.post(url, json=payload, headers=headers)


def counts_for(client, run_id: str) -> dict:
    return client.get(f"/v1/runs/{run_id}", headers=AUTH).json()["counts"]


# --- the shared validation path, without a database -------------------------------------------

@pytest.mark.parametrize("name", list(BAD_PAYLOADS))
def test_malformed_input_is_refused_with_locations(name):
    payload = fixture()
    BAD_PAYLOADS[name](payload)

    with pytest.raises(RecordedInputInvalid) as invalid:
        validate_recorded_input(payload)

    assert invalid.value.errors
    for error in invalid.value.errors:
        assert error["loc"][:2] == ("body", "input"), error
        assert error["msg"] and error["type"], error


def test_a_malformed_fixture_is_a_server_fault_not_a_client_error(tmp_path):
    malformed = tmp_path / "fixture.json"
    malformed.write_text(json.dumps({"business": {"legal_or_display_name": ""}}), encoding="utf-8")
    for path in (malformed, tmp_path / "absent.json"):
        with pytest.raises(RecordedInputFault):
            load_recorded_fixture(path)
    broken = tmp_path / "broken.json"
    broken.write_text("{not json", encoding="utf-8")
    with pytest.raises(RecordedInputFault):
        load_recorded_fixture(broken)


def test_the_built_in_fixture_validates_and_keeps_unconsumed_metadata():
    validated = load_recorded_fixture(lead_pack.RECORDED_INPUT)

    assert validated["business"]["legal_or_display_name"] == "Peak Plumbing"
    assert validated["business"]["website"] == "https://peakplumbing.example/"  # metadata, not consumed
    assert validated["observations"][0]["method"]["kind"] == "detector"
    assert validated["observations"][0]["value"] is False  # JSON values and booleans survive


def test_valid_incomplete_scope_and_open_states_are_accepted():
    partial = fixture()
    partial["observations"][0].update(state="ABSENT", coverage={"pages_required": 3, "pages_fetched": 1})
    unknown = fixture()
    unknown["observations"][0].update(state="UNKNOWN", coverage={"pages_required": 3, "pages_fetched": 0})
    blocked = fixture()
    blocked["pages"][0].update(http_status=None, final_url=None)
    one_key = fixture()
    one_key["observations"][0].update(state="ABSENT", coverage={"pages_required": 3})
    empty_scope = fixture()
    empty_scope["observations"][0].update(state="ABSENT", coverage={})

    for payload in (partial, unknown, blocked, one_key, empty_scope):
        validated = validate_recorded_input(payload)
        assert validated["business"]["legal_or_display_name"] == "Peak Plumbing"
    # An omitted coverage key stays omitted, so the evaluator's own default applies.
    assert validate_recorded_input(empty_scope)["observations"][0]["coverage"] == {}


# --- the endpoint, with row counts on the owned database --------------------------------------

@pytest.mark.parametrize("payload", [..., {}, {"input": None}])
def test_no_body_empty_runstart_and_null_input_keep_the_built_in_fixture(client, payload):
    response = start(client, payload)

    assert response.status_code == 202 and response.json()["state"] == "queued"
    assert counts_for(client, response.json()["run_id"]) == {
        "candidates": 1, "qualified": 1, "leads_published": 1}
    assert leads_for_run(client, response.json()["run_id"]) == 1


def test_an_explicitly_empty_input_is_refused_and_creates_no_rows(client):
    before = rows(client)

    response = start(client, {"input": {}})

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "validation_error"
    assert response.json()["error"]["details"]["errors"]
    assert rows(client) == before, "a refused payload must not create a run, business or evidence row"


@pytest.mark.parametrize("name", [name for name in BAD_PAYLOADS if name != "empty object"])
def test_malformed_explicit_input_is_refused_before_any_row(client, name):
    payload = fixture()
    BAD_PAYLOADS[name](payload)
    before = rows(client)

    response = start(client, {"input": payload})

    assert response.status_code == 422, f"{name}: {response.text[:200]}"
    assert response.json()["error"]["code"] == "validation_error"
    assert rows(client) == before, f"{name} created rows before validation"


def test_the_refusal_envelope_never_echoes_the_payload(client):
    payload = fixture()
    payload["observations"][0]["state"] = "SENTINEL-STATE"
    payload["business"]["legal_or_display_name"] = "SENTINEL-NAME"

    response = start(client, {"input": payload})

    assert response.status_code == 422
    assert "SENTINEL" not in response.text
    assert response.json()["error"]["message"] == "request failed validation"


def test_consistency_refusals_never_echo_the_payload_either(client):
    duplicate_urls = fixture()
    duplicate_urls["pages"][0]["url"] = "https://SENTINEL-url.invalid/"
    duplicate_urls["pages"].append(dict(duplicate_urls["pages"][0]))
    duplicate_urls["observations"][0]["source_url"] = "https://SENTINEL-url.invalid/"
    duplicate_fields = fixture()
    duplicate_fields["observations"][0]["field"] = "SENTINEL-field"
    duplicate_fields["observations"].append(dict(duplicate_fields["observations"][0]))

    for payload in (duplicate_urls, duplicate_fields):
        response = start(client, {"input": payload})
        assert response.status_code == 422, response.text[:200]
        assert "SENTINEL" not in response.text
        assert response.json()["error"]["details"]["errors"]


def test_a_malformed_server_fixture_is_a_generic_500_with_no_run(client, monkeypatch, tmp_path):
    malformed = tmp_path / "fixture.json"
    malformed.write_text(json.dumps({"business": {"legal_or_display_name": ""}}), encoding="utf-8")
    monkeypatch.setattr(lead_pack, "RECORDED_INPUT", malformed)
    before = rows(client)

    response = start(client, ...)

    assert response.status_code == 500
    assert response.json() == {"error": {"code": "internal_error", "message": "internal server error",
                                         "details": {}}}
    assert rows(client) == before


def test_an_unreadable_server_fixture_is_a_generic_500_with_no_run(client, monkeypatch, tmp_path):
    monkeypatch.setattr(lead_pack, "RECORDED_INPUT", tmp_path / "absent.json")
    before = rows(client)

    response = start(client, ...)

    assert response.status_code == 500
    assert rows(client) == before


def test_another_tenants_campaign_is_still_not_found_and_creates_no_run(client):
    campaign = client.post("/v1/campaigns", json=CAMPAIGN, headers=AUTH).json()
    before_other = rows(client, OTHER_TENANT)

    response = client.post(f"/v1/campaigns/{campaign['campaign_id']}/runs", json={"input": fixture()},
                           headers=OTHER_AUTH)

    assert response.status_code == 404 and response.json()["error"]["code"] == "not_found"
    assert rows(client, OTHER_TENANT) == before_other


def test_blocked_and_partial_crawl_keep_their_existing_outcomes(client):
    blocked = fixture()
    blocked["pages"][0]["http_status"] = None
    blocked["observations"][0].update(state="UNKNOWN", coverage={"pages_required": 1, "pages_fetched": 0})
    blocked_run = start(client, {"input": blocked}).json()["run_id"]
    assert counts_for(client, blocked_run) == {"candidates": 1, "qualified": 0, "leads_published": 0}

    partial = fixture()
    partial["observations"][0].update(state="ABSENT", coverage={"pages_required": 3, "pages_fetched": 1})
    partial_run = start(client, {"input": partial}).json()["run_id"]
    assert counts_for(client, partial_run) == {"candidates": 1, "qualified": 1, "leads_published": 0}

    assert leads_for_run(client, blocked_run) == 0 and leads_for_run(client, partial_run) == 0
    with Session(client.app.state.engine) as session:
        observations = session.scalar(select(func.count()).select_from(Observation)
                                       .where(Observation.run_id == uuid.UUID(partial_run)))
    assert observations == 1, "the captured observation survives even when nothing is published"


def test_partial_coverage_reaches_an_ordinary_run_instead_of_stranding_it(client):
    for coverage in ({}, {"pages_required": 3}, {"pages_fetched": 1}):
        payload = fixture()
        payload["observations"][0].update(state="ABSENT", coverage=coverage)
        run_id = start(client, {"input": payload}).json()["run_id"]

        run = client.get(f"/v1/runs/{run_id}", headers=AUTH).json()
        assert run["state"] == "succeeded", f"{coverage} stranded the run in {run['state']}"
        assert run["counts"] == {"candidates": 1, "qualified": 1, "leads_published": 0}
        assert leads_for_run(client, run_id) == 0
