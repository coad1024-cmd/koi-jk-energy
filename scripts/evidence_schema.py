"""Typed schema for the J&K Electricity Scientific Evidence Model (Workstream 1 v2).

Six distinct object classes linked by explicit provenance IDs:
  - OBS: Observation (raw reported measurement/table cell)
  - DS:  Dataset (versioned derived tabular/time-series collection)
  - CLM: Claim (asserted or derived falsifiable proposition)
  - MOD: MathematicalModel (explicit equations + executable verifier)
  - ASM: Assumption (explicit premise attached to MOD or CLM)
  - GAP: ResearchGap (typed missingness, never silently dropped or zeroed)
Plus SearchLogEntry for auditable literature/data discovery coverage.
"""

from __future__ import annotations

from typing import Literal, Optional
from pydantic import BaseModel, Field, model_validator

SourceTier = Literal[
    "primary-regulatory",
    "primary-national",
    "primary-utility",
    "parliamentary",
    "peer-reviewed",
    "preprint",
    "grey-literature",
    "press",
]

RedistributionPolicy = Literal[
    "public-open-gov",
    "cc-by-or-open",
    "restricted-local-only",
    "unknown-review-required",
]

EvidenceOrigin = Literal[
    "manual_curated",
    "script_extracted_span_verified",
    "script_extracted_table_verified",
    "ocr_tesseract_unverified",
    "ocr_visually_verified",
    "derived_verified",
    "external_secondary",
]

ExtractorKind = Literal[
    "deterministic_pdf",
    "deterministic_table",
    "ocr",
    "human_entry",
    "derived_code",
    "llm_assisted",
]

VerifierKind = Literal[
    "independent_pdfplumber",
    "independent_pymupdf",
    "pymupdf_span_match",
    "visual_inspection",
    "algebraic_identity",
    "cross_source",
    "unverified",
]

ConflictClass = Literal[
    "genuine-contradiction",
    "formula-spec-mismatch",
    "temporal-change",
    "scope-or-boundary-diff",
    "revision-update",
    "unit-or-definition-diff",
]

GapType = Literal[
    "not-in-pilot-corpus",
    "unextracted-needs-ocr",
    "dead-end",
    "disputed",
    "unvalidated-model",
    "temporal-stale",
    "unrecorded-after-search",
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
    redistribution_policy: RedistributionPolicy = "unknown-review-required"
    title: Optional[str] = None
    status: Literal["ok", "needs_ocr", "http_error", "fetch_error", "empty_extract"]
    error_detail: Optional[str] = None
    notes: Optional[str] = None


class Observation(BaseModel):
    id: str = Field(..., pattern=r"^OBS-[A-Za-z0-9_-]+$")
    artifact_sha256: str = Field(..., min_length=64, max_length=64)
    locator: str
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
    document_revision: str = "unspecified"
    evidence_origin: EvidenceOrigin = "script_extracted_span_verified"
    extractor_kind: ExtractorKind = "deterministic_pdf"
    verifier_kind: VerifierKind = "pymupdf_span_match"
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
    claim_kind: Literal["empirical", "regulatory", "causal", "forecast", "derived", "methodological"]
    epistemic_status: Literal[
        "verified", "reported-single-source", "named-unverified", "disputed", "refuted", "derived"
    ]
    evidence_origin: EvidenceOrigin = "derived_verified"
    conflict_class: Optional[ConflictClass] = None
    evidence_refs: list[str] = Field(default_factory=list)
    quote_span: Optional[str] = None
    conflicts_with: list[str] = Field(default_factory=list)
    scope: str
    as_of_date: str


class MathematicalModel(BaseModel):
    id: str = Field(..., pattern=r"^MOD-[A-Za-z0-9_-]+$")
    name: str
    version: str = "1.0.0"
    equations_latex: str
    code_ref: str
    inputs: dict[str, str]
    outputs: dict[str, str]
    assumptions: list[str] = Field(default_factory=list)
    validity_regime: str
    source_dependence: Optional[str] = None
    validation_status: Literal["identity", "backtested", "unvalidated", "illustrative"]
    unit_test_ref: str


class Assumption(BaseModel):
    id: str = Field(..., pattern=r"^ASM-[A-Za-z0-9_-]+$")
    statement: str
    category: Literal["physical", "accounting", "behavioral", "policy", "data-imputation"]
    status: Literal["untested", "plausible", "contested", "violated"]
    sensitivity_note: str
    falsification_test: str
    attached_to: list[str] = Field(default_factory=list)


class SearchLogEntry(BaseModel):
    id: str = Field(..., pattern=r"^SRCH-[A-Za-z0-9_-]+$")
    track: str
    source_or_api: str
    query: str
    timestamp_utc: str
    raw_hit_count: Optional[int] = None
    screened_count: Optional[int] = None
    selected_urls: list[str] = Field(default_factory=list)
    status: Literal["ok", "rate_limited_429", "error", "zero_results"] = "ok"
    notes: Optional[str] = None


class ResearchGap(BaseModel):
    id: str = Field(..., pattern=r"^GAP-[A-Za-z0-9_-]+$")
    question_or_metric: str
    gap_type: GapType
    impact: Literal["high", "medium", "low"]
    search_log_refs: list[str] = Field(default_factory=list)
    checked_urls: list[str] = Field(default_factory=list)
    next_acquisition_path: str

    @model_validator(mode="after")
    def _enforce_search_log_for_unrecorded(self) -> "ResearchGap":
        if self.gap_type == "unrecorded-after-search":
            if len(self.search_log_refs) < 3:
                raise ValueError(
                    f"{self.id}: gap_type='unrecorded-after-search' requires >= 3 search_log_refs (got {len(self.search_log_refs)})"
                )
        return self
