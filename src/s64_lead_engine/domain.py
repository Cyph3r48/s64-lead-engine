"""Pure domain enums and constants. No framework, database, or provider imports here."""

import enum

PACK = "structured64-local-business"
PACK_VERSION = "1.0.0"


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