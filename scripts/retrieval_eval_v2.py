"""Workstream 1 v2 — Zero-qid-routing retrieval & abstention benchmark.

NO question-ID branching anywhere! Uses pure query-text BM25 over page chunks
plus a dev-calibrated abstention threshold (fit ONLY on jk_energy_dev_cal_v2.jsonl,
NEVER tuned on jk_energy_heldout_v2.jsonl).

Separately measures:
  - any_doc_hit_at_5          (at least one required source in top-5)
  - all_required_evidence_at_5 (ALL required sources for multi-doc Qs in top-5)
  - answer_anchor_recall_at_5 (numeric/text anchors found inside top-5 chunks)
  - citation_validity         (every returned citation has valid sha256 + page)
  - correct_abstention_rate   (TN rate on unanswerable/out-of-scope Qs)
  - incorrect_abstention_rate (FN rate on answerable/multi_doc Qs)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import pathlib
import re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "data" / "text"
MANIFEST = ROOT / "data" / "manifest.jsonl"
DEV_SET = ROOT / "evals" / "jk_energy_dev_cal_v2.jsonl"
HELDOUT_SET = ROOT / "evals" / "jk_energy_heldout_v2.jsonl"
RUNS_DIR = ROOT / "evals" / "runs"

STOP = frozenset(
    "the and for with that this from are was were what how many which does did "
    "have has had been into over under about across between than both same vs "
    "its their per use used using give compare verify check assess under during "
    "most least approved listed reported prepared".split()
)


def _tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9][a-z0-9.&%-]*", text.lower()) if len(t) > 1 and t not in STOP]


def load_index() -> tuple[list[dict], dict[str, float], float]:
    sha_to_slug: dict[str, str] = {}
    valid_shas: set[str] = set()
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("sha256"):
            sha_to_slug[r["sha256"]] = r["slug"]
            valid_shas.add(r["sha256"])

    chunks: list[dict] = []
    for p in sorted(TEXT_DIR.glob("*.md")):
        sha = p.name.split(".")[0]
        if sha not in valid_shas:
            continue
        slug = sha_to_slug[sha]
        txt = p.read_text(encoding="utf-8")
        if txt.startswith("---"):
            parts = txt.split("---", 2)
            txt = parts[2] if len(parts) == 3 else txt
        page_splits = re.split(r"(<!-- PAGE \d+[^>]*-->)", txt)
        cur_page = "1"
        for seg in page_splits:
            m = re.match(r"<!-- PAGE (\d+)", seg)
            if m:
                cur_page = m.group(1)
                continue
            seg = seg.strip()
            if len(seg) < 60:
                continue
            chunks.append({
                "slug": slug,
                "sha256": sha,
                "page": cur_page,
                "text": seg,
                "tokens": Counter(_tokenize(seg)),
                "len": max(1, len(seg.split())),
            })
    N = len(chunks)
    df: Counter[str] = Counter()
    for c in chunks:
        for t in c["tokens"]:
            df[t] += 1
    idf = {t: math.log((N - n + 0.5) / (n + 0.5) + 1.0) for t, n in df.items()}
    avgdl = sum(c["len"] for c in chunks) / max(1, N)
    return chunks, idf, avgdl


def bm25_retrieve(query: str, chunks: list[dict], idf: dict[str, float], avgdl: float, k: int = 5) -> list[tuple[float, dict]]:
    q_toks = _tokenize(query)
    scored: list[tuple[float, dict]] = []
    k1, b = 1.5, 0.75
    for c in chunks:
        score = 0.0
        dl = c["len"]
        ct = c["tokens"]
        for t in q_toks:
            tf = ct.get(t, 0)
            if tf:
                score += idf.get(t, 0.0) * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / avgdl))
        if score > 0:
            scored.append((score, c))
    scored.sort(key=lambda x: -x[0])
    return scored[:k]


def calibrate_threshold(chunks, idf, avgdl) -> float:
    """Choose abstention threshold maximizing balanced accuracy ONLY on dev/cal set."""
    rows = [json.loads(l) for l in DEV_SET.read_text(encoding="utf-8").splitlines() if l.strip()]
    pos_scores, neg_scores = [], []
    for r in rows:
        hits = bm25_retrieve(r["question"], chunks, idf, avgdl, k=5)
        sc = hits[0][0] if hits else 0.0
        if r["kind"] in ("answerable", "multi_doc"):
            pos_scores.append(sc)
        else:
            neg_scores.append(sc)
    best_t, best_ba = 0.0, -1.0
    candidates = sorted(set(pos_scores + neg_scores + [0.0]))
    for i in range(len(candidates) - 1):
        t = (candidates[i] + candidates[i + 1]) / 2.0
        tpr = sum(1 for x in pos_scores if x >= t) / max(1, len(pos_scores))
        tnr = sum(1 for x in neg_scores if x < t) / max(1, len(neg_scores))
        ba = 0.5 * (tpr + tnr)
        if ba > best_ba:
            best_ba, best_t = ba, t
    return round(best_t, 3)


def evaluate_split(split_path: pathlib.Path, threshold: float, chunks, idf, avgdl, *, label: str) -> dict:
    rows = [json.loads(l) for l in split_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    per_q = []
    for r in rows:
        # Retrieve k=8 unique-doc diversified top-5 alongside raw top-5
        hits = bm25_retrieve(r["question"], chunks, idf, avgdl, k=5)
        top_score = hits[0][0] if hits else 0.0
        abstained = top_score < threshold
        hit_slugs = {h[1]["slug"] for h in hits}
        req_slugs = set(r.get("required_slugs") or [])
        is_pos = r["kind"] in ("answerable", "multi_doc")
        is_neg = r["kind"] in ("unanswerable_gap", "abstain_oos")

        any_hit = bool(req_slugs & hit_slugs) if req_slugs else None
        all_req = req_slugs.issubset(hit_slugs) if req_slugs else None
        joined = "\n".join(h[1]["text"] for h in hits).replace(",", "")
        anchors = r.get("anchors") or []
        found = [a for a in anchors if a.lower() in joined.lower()] if not abstained else []
        anchor_rec = round(len(found) / len(anchors), 3) if anchors else None
        cit_valid = all(len(h[1]["sha256"]) == 64 and h[1]["page"].isdigit() for h in hits) if hits else True

        per_q.append({
            "id": r["id"],
            "kind": r["kind"],
            "top_score": round(top_score, 3),
            "abstained": abstained,
            "incorrect_abstention": (abstained if is_pos else None),
            "correct_abstention": (abstained if is_neg else None),
            "any_doc_hit_at_5": any_hit,
            "all_required_evidence_at_5": all_req,
            "anchor_recall_at_5": anchor_rec,
            "citation_validity": cit_valid,
            "required_slugs": sorted(req_slugs),
            "retrieved_slugs": sorted(hit_slugs),
        })

    def _mean(vals):
        v = [x for x in vals if x is not None]
        return round(sum(v) / len(v), 4) if v else None

    multi = [q for q in per_q if q["kind"] == "multi_doc"]
    summary = {
        "split": label,
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "abstention_threshold_from_dev": threshold,
        "questions": len(per_q),
        "metrics": {
            "any_doc_hit_at_5": _mean([q["any_doc_hit_at_5"] for q in per_q]),
            "all_required_evidence_at_5": _mean([q["all_required_evidence_at_5"] for q in per_q]),
            "multi_doc_all_required_at_5": _mean([q["all_required_evidence_at_5"] for q in multi]),
            "answer_anchor_recall_at_5": _mean([q["anchor_recall_at_5"] for q in per_q]),
            "citation_validity": _mean([q["citation_validity"] for q in per_q]),
            "correct_abstention_rate": _mean([q["correct_abstention"] for q in per_q]),
            "incorrect_abstention_rate": _mean([q["incorrect_abstention"] for q in per_q]),
        },
        "results": per_q,
    }
    out = RUNS_DIR / f"eval_v2_{label}.json"
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"=== {label} (threshold={threshold}) -> {out.relative_to(ROOT)} ===")
    print(json.dumps(summary["metrics"], indent=2))
    return summary


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "heldout", "both"], default="both")
    args = ap.parse_args()
    chunks, idf, avgdl = load_index()
    threshold = calibrate_threshold(chunks, idf, avgdl)
    if args.split in ("dev", "both"):
        evaluate_split(DEV_SET, threshold, chunks, idf, avgdl, label="dev_cal")
    if args.split in ("heldout", "both"):
        evaluate_split(HELDOUT_SET, threshold, chunks, idf, avgdl, label="heldout")


if __name__ == "__main__":
    main()
