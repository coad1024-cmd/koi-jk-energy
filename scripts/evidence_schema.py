"""Typed schema for the J&K Electricity Scientific Evidence Model.

Six distinct object classes linked by explicit provenance IDs:
  - OBS: Observation (raw reported measurement/table cell)
  - DS:  Dataset (versioned derived tabular/time-series collection)
  - CLM: Claim (asserted or derived falsifiable proposition)
  - MOD: MathematicalModel (explicit equations + executable verifier)
  - ASM: Assumption (explicit premise attached to MOD or CLM)
  - GAP: ResearchGap (typed missingness, never silently dropped or zeroed)
"""

from __future__ import annotations

from typing import Literal, Optional
from pydantic import BaseModel, Field

SourceTier = Literal[
    "primary-regulatory",
    "primary-national",
    "primary-utility",
    "parliamentary",
    "peer-reviewed",
    "press",
]


class ManifestEntry(BaseModel):
    slug: str
    sha256: Optional[str] = None
    requested_url: str
    canonical_url: Optional[str] = None
    redirect_chain: list[str] = Field(default_factory=list)
    http_status: Optional[int] = None
    content_type: Optional[str] = None
    byte_length: Optional[int] = None
    ext: Optional[str] = None
    raw_path: Optional[str] = None
    text_path: Optional[str] = None
    page_count: Optional[int] = None
    text_chars: Optional[int] = None
    fetched_at_utc: str
    fetcher: Literal["httpx", "playwright", "manual"]
    tls_verified: bool = True
    source_tier: SourceTier
    title: Optional[str] = None
    status: Literal["ok", "needs_ocr", "http_error", "fetch_error", "empty_extract"]
    error_detail: Optional[str] = None
    notes: Optional[str] = None


class Observation(BaseModel):
    id: str = Field(..., pattern=r"^OBS-[A-Za-z0-9_-]+$")
    artifact_sha256: str = Field(..., min_length=64, max_length=64)
    locator: str  # e.g. "page=12,table=3,row=KPDCL,col=FY2024-25"
    entity_ref: str
    geography: str
    time_period: str
    metric: str
    value: Optional[float | int | str] = None
    unit: str
    raw_text: str
    measurement_basis: Literal[
        "metered", "assessed", "normative", "approved", "actual", "provisional", "estimated", "reported"
    ]
    extracted_by: str
    verified_by_check: Optional[str] = None


class Dataset(BaseModel):
    id: str = Field(..., pattern=r"^DS-[A-Za-z0-9_-]+$")
    name: str
    version: str
    schema_ref: str
    path: str
    sha256: str = Field(..., min_length=64, max_length=64)
    row_count: int
    unit_map: dict[str, str]
    observation_ids: list[str] = Field(default_factory=list)
    source_artifacts: list[str] = Field(default_factory=list)
    generator_cmd: str
    missing_data_policy: str
    last_verified_at: str


class Claim(BaseModel):
    id: str = Field(..., pattern=r"^CLM-[A-Za-z0-9_-]+$")
    statement: str
    claim_kind: Literal["empirical", "regulatory", "causal", "forecast", "derived"]
    epistemic_status: Literal[
        "verified", "reported-single-source", "named-unverified", "disputed", "refuted", "derived"
    ]
    evidence_refs: list[str] = Field(default_factory=list)  # OBS/DS/MOD/sha256 IDs
    quote_span: Optional[str] = None
    conflicts_with: list[str] = Field(default_factory=list)  # other CLM IDs
    scope: str
    as_of_date: str


class MathematicalModel(BaseModel):
    id: str = Field(..., pattern=r"^MOD-[A-Za-z0-9_-]+$")
    name: str
    equations_latex: str
    code_ref: str
    inputs: dict[str, str]   # name -> unit
    outputs: dict[str, str]  # name -> unit
    assumptions: list[str] = Field(default_factory=list)  # ASM IDs
    validity_regime: str
    validation_status: Literal["identity", "backtested", "unvalidated", "illustrative"]
    unit_test_ref: str


class Assumption(BaseModel):
    id: str = Field(..., pattern=r"^ASM-[A-Za-z0-9_-]+$")
    statement: str
    category: Literal["physical", "accounting", "behavioral", "policy", "data-imputation"]
    status: Literal["untested", "plausible", "contested", "violated"]
    sensitivity_note: str
    falsification_test: str
    attached_to: list[str] = Field(default_factory=list)  # MOD/CLM IDs


class ResearchGap(BaseModel):
    id: str = Field(..., pattern=r"^GAP-[A-Za-z0-9_-]+$")
    question_or_metric: str
    gap_type: Literal[
        "unrecorded", "counted-not-named", "dead-end", "disputed", "unvalidated-model", "temporal-stale"
    ]
    impact: Literal["high", "medium", "low"]
    search_log_refs: list[str] = Field(default_factory=list)
    checked_urls: list[str] = Field(default_factory=list)
    next_acquisition_path: str
