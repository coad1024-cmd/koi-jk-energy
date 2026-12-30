"""Independent cross-parser & scope-aware contradiction verifier (Workstream 1 v2).

1. Re-reads key PDF pages using pdfplumber (independent of PyMuPDF extraction)
   and verifies that stored Observation raw_text values actually appear on the page.
2. Detects value differences across Observations and classifies each pair using
   temporal scope, geography, units, measurement basis, and document revision —
   preventing legitimate temporal changes from being mislabeled as contradictions.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
from collections import defaultdict

import pdfplumber

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV_DIR = ROOT / "data" / "evidence"
RAW_DIR = ROOT / "data" / "raw"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from evidence_schema import Observation  # noqa: E402


def _norm(s: str) -> str:
    """Normalize text while PRESERVING minus signs and whitespace token boundaries."""
    s = (s or "").lower().replace("−", "-").replace("–", "-").replace(",", "")
    return re.sub(r"\s+", " ", s).strip()


def _contains_token_preserving_sign(needle: str, haystack: str) -> bool:
    """Check normalized substring match with sign/digit boundary protection."""
    n = _norm(needle)
    h = _norm(haystack)
    if not n:
        return False
    # Allow trailing '%' to be separated/omitted only if exact number matches with sign & digit boundaries
    n_tok = n.rstrip("%").strip()
    pat = re.escape(n_tok)
    if n_tok and (n_tok[0].isdigit() or n_tok[0] == "-"):
        pat = r"(?<![0-9.\-])" + pat
    if n_tok and n_tok[-1].isdigit():
        pat = pat + r"(?![0-9])"
    return re.search(pat, h) is not None


def _extract_page_num(locator: str) -> int | None:
    m = re.search(r"page=(\d+)", locator or "")
    if m:
        return int(m.group(1))
    m2 = re.search(r"\bp\.?\s*(\d+)\b", locator or "")
    return int(m2.group(1)) if m2 else None


def cross_check_pdfplumber(sample_limit: int = 200) -> dict:
    """Independently verify native-PDF observations via pdfplumber (separate parser from PyMuPDF)."""
    obs_list = [
        Observation.model_validate_json(l)
        for l in (EV_DIR / "observations.jsonl").read_text(encoding="utf-8").splitlines()
        if l.strip()
    ]
    checked = 0
    matched = 0
    mismatches: list[dict] = []
    skipped_ocr = 0
    cache: dict[tuple[str, int], str] = {}

    for o in obs_list:
        if "ocr" in o.evidence_origin:
            skipped_ocr += 1
            continue
        pg = _extract_page_num(o.locator)
        pdf_path = RAW_DIR / f"{o.artifact_sha256}.pdf"
        if pg is None or not pdf_path.exists():
            continue
        key = (o.artifact_sha256, pg)
        if key not in cache:
            with pdfplumber.open(str(pdf_path)) as pdf:
                if pg < 1 or pg > len(pdf.pages):
                    cache[key] = ""
                else:
                    cache[key] = pdf.pages[pg - 1].extract_text() or ""
        checked += 1
        if _contains_token_preserving_sign(o.raw_text, cache[key]):
            matched += 1
        else:
            mismatches.append({
                "obs_id": o.id,
                "sha256": o.artifact_sha256[:12],
                "page": pg,
                "raw_text": o.raw_text,
            })
        if checked >= sample_limit:
            break

    return {
        "checked_via_pdfplumber": checked,
        "matched": matched,
        "match_rate": round(matched / checked, 4) if checked else None,
        "skipped_ocr": skipped_ocr,
        "mismatches": mismatches,
    }


def detect_scope_aware_conflicts(observations: list[Observation]) -> list[dict]:
    """Compare Observations sharing (entity_ref, metric) and classify differences accurately."""
    groups: dict[tuple[str, str], list[Observation]] = defaultdict(list)
    for o in observations:
        groups[(o.entity_ref, o.metric)].append(o)

    findings: list[dict] = []
    for (entity, metric), items in sorted(groups.items()):
        if len(items) < 2:
            continue
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                a, b = items[i], items[j]
                if a.value == b.value and a.unit == b.unit:
                    continue
                if a.unit != b.unit:
                    cclass = "unit-or-definition-diff"
                elif a.geography != b.geography or a.measurement_basis != b.measurement_basis:
                    cclass = "scope-or-boundary-diff"
                elif a.time_period != b.time_period:
                    cclass = "temporal-change"
                elif a.document_revision != b.document_revision and (
                    "unverified" in a.document_revision.lower() or "unverified" in b.document_revision.lower()
                ):
                    cclass = "revision-update"
                else:
                    cclass = "genuine-contradiction"
                findings.append({
                    "entity": entity,
                    "metric": metric,
                    "conflict_class": cclass,
                    "obs_a": {"id": a.id, "value": a.value, "unit": a.unit, "period": a.time_period, "geo": a.geography, "rev": a.document_revision},
                    "obs_b": {"id": b.id, "value": b.value, "unit": b.unit, "period": b.time_period, "geo": b.geography, "rev": b.document_revision},
                })
    return findings


def main() -> None:
    obs_list = [
        Observation.model_validate_json(l)
        for l in (EV_DIR / "observations.jsonl").read_text(encoding="utf-8").splitlines()
        if l.strip()
    ]
    xchk = cross_check_pdfplumber(sample_limit=200)
    conflicts = detect_scope_aware_conflicts(obs_list)
    by_class: dict[str, int] = {}
    for c in conflicts:
        by_class[c["conflict_class"]] = by_class.get(c["conflict_class"], 0) + 1
    out = {
        "independent_parser_check": xchk,
        "scope_aware_conflict_summary": by_class,
        "conflicts_sample_non_temporal": [c for c in conflicts if c["conflict_class"] != "temporal-change"],
    }
    report_path = ROOT / "evals" / "runs" / "independent_verify_v2.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({
        "pdfplumber_checked": xchk["checked_via_pdfplumber"],
        "pdfplumber_match_rate": xchk["match_rate"],
        "pdfplumber_mismatches": len(xchk["mismatches"]),
        "conflicts_by_class": by_class,
        "saved": str(report_path.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
