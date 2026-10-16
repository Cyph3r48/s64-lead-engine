"""Validated recorded run input.

One load-and-validate path serves both sources: an explicit client payload and the built-in
recorded fixture. Validation runs before any run row exists, so a malformed payload can no
longer create a run and then fail inside the executor.

Structural only. It never resolves a URL, opens a socket, authorizes a source or fetches
anything: this endpoint consumes recorded data captured earlier. Unconsumed keys are kept as
metadata and omitted keys stay omitted, so the stored payload is what the producer sent.
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

from s64_lead_engine.domain import ObservationState

# Shape check on recorded data, not a request: a scheme and no whitespace, any scheme.
URL_SHAPE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://\S+$")
LOCATION = ("body", "input")


class RecordedInputFault(RuntimeError):
    """The built-in recorded fixture is unusable. A fault there is a server fault, not a 422."""


class RecordedInputInvalid(Exception):
    """Client-supplied recorded input failed validation. Carries the 422 error locations."""

    def __init__(self, errors: list[dict]) -> None:
        super().__init__("recorded input failed validation")
        self.errors = errors


def _url(value: str | None) -> str | None:
    if value is not None and not URL_SHAPE.match(value):
        raise ValueError("must be an absolute URL such as https://example.com/path")
    return value


class Coverage(BaseModel):
    """Detector scope. Incomplete scope stays valid: it is what keeps a signal from firing."""

    model_config = ConfigDict(extra="allow")

    pages_required: int = Field(default=0, ge=0, strict=True)
    pages_fetched: int = Field(default=0, ge=0, strict=True)


class Method(BaseModel):
    """The detector that produced an observation. Name and version are stored together."""

    model_config = ConfigDict(extra="allow")

    name: str = Field(min_length=1)
    version: str = Field(min_length=1)


class Page(BaseModel):
    model_config = ConfigDict(extra="allow")

    url: str
    final_url: str | None = None
    retrieved_at: str | None = None
    http_status: int | None = Field(default=None, ge=0, le=2_147_483_647, strict=True)
    content_type: str | None = None
    content_hash: str | None = None
    fetch_method: str | None = None

    @field_validator("url", "final_url")
    @classmethod
    def _check_url(cls, value: str | None) -> str | None:
        return _url(value)

    @field_validator("retrieved_at")
    @classmethod
    def _check_date(cls, value: str | None) -> str | None:
        if value is not None:
            try:
                datetime.fromisoformat(value)
            except ValueError as error:
                raise ValueError("must be an ISO 8601 timestamp") from error
        return value


class ObservationRecord(BaseModel):
    model_config = ConfigDict(extra="allow")

    field: str = Field(min_length=1)
    state: ObservationState
    source_url: str
    value: Any = None
    coverage: Coverage | None = None
    method: Method | None = None

    @field_validator("source_url")
    @classmethod
    def _check_source(cls, value: str) -> str:
        _url(value)
        return value


class BusinessRecord(BaseModel):
    model_config = ConfigDict(extra="allow")

    legal_or_display_name: str
    registrable_domain: str | None = None
    phone_e164: str | None = None

    @field_validator("legal_or_display_name")
    @classmethod
    def _check_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        return value


class RecordedInput(BaseModel):
    """The shape the executor consumes: one business, its pages, and the observations on them."""

    model_config = ConfigDict(extra="allow")

    business: BusinessRecord
    pages: list[Page] = Field(default_factory=list)
    observations: list[ObservationRecord] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_consistency(self) -> "RecordedInput":
        # Linear checks with value-free messages: this error body reaches the client, so it names
        # the rule that failed and never the submitted url, field or value.
        urls = [page.url for page in self.pages]
        # Built once: rebuilding it per observation made reference checking O(pages * observations).
        supplied = set(urls)
        fields = [observation.field for observation in self.observations]
        if len(supplied) != len(urls):
            raise ValueError("duplicate page url")
        if len(set(fields)) != len(fields):
            raise ValueError("duplicate observation field")
        if any(observation.source_url not in supplied for observation in self.observations):
            raise ValueError("observation source_url does not match a supplied page")
        if any(o.state is ObservationState.ABSENT and o.coverage is None for o in self.observations):
            raise ValueError("ABSENT observation requires coverage")
        return self


def validate_recorded_input(recorded: dict) -> dict:
    """Validated recorded input, or `RecordedInputInvalid` with client error locations."""
    try:
        validated = RecordedInput.model_validate(recorded)
    except ValidationError as error:
        raise RecordedInputInvalid([
            {"loc": LOCATION + tuple(item["loc"]), "msg": item["msg"], "type": item["type"]}
            for item in error.errors()
        ]) from error
    return validated.model_dump(exclude_unset=True)


def load_recorded_fixture(path: Path) -> dict:
    """Read and validate the built-in recorded fixture. Every fault in it is a server fault."""
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as error:
        raise RecordedInputFault(f"recorded fixture is unreadable: {error}") from error
    try:
        recorded = json.loads(raw)
    except json.JSONDecodeError as error:
        raise RecordedInputFault(f"recorded fixture is not valid JSON: {error}") from error
    if not isinstance(recorded, dict):
        raise RecordedInputFault("recorded fixture must be a JSON object")
    try:
        return validate_recorded_input(recorded)
    except RecordedInputInvalid as error:
        raise RecordedInputFault("recorded fixture failed validation: "
                                 + "; ".join(item["msg"] for item in error.errors)) from error
