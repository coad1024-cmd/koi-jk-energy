"""Acceptance and consistency tests for Milestone M0 Departmental Capability Assessment.

Implements all 7 programmatic verification checks specified in SPEC.md §4.3
against ``m0_capability_assessment/01..04.md`` without modifying product docs.
"""

from __future__ import annotations

import csv
import json
import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAP_DIR = ROOT / "m0_capability_assessment"

DELIVERABLE_FILES = [
    "01_departmental_capability_matrix.md",
    "02_existing_architecture_diagram.md",
    "03_ranked_gaps_and_hypotheses.md",
    "04_technical_engagement_register.md",
]

PROGRESSIVE_STAGES = [
    "Proposed",
    "Procured",
    "Installed",
    "Commissioned",
    "Actively used",
    "Independently validated",
]
SEVEN_STATES = set(PROGRESSIVE_STAGES) | {"Unknown"}
CELL_STAGE_VALUES = {"Verified Yes", "Verified No", "Unknown"}

EXPECTED_MATRIX_COLUMNS = [
    "Capability ID",
    "Domain (A1/A2)",
    "System / Initiative & Custodian",
    "Vendor / Scheme",
    "Proposed",
    "Procured",
    "Installed",
    "Commissioned",
    "Actively used",
    "Independently validated",
    "Highest Verified State",
    "Unverified / Unknown Scope",
    "M0-1 Quantity Tag",
    "D01-D12 & Gap Refs",
    "Primary-Source Citations",
]


def _norm_header(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().replace("–", "-").replace("—", "-"))


def _clean_cell(text: str) -> str:
    s = text.strip()
    while len(s) >= 2 and (
        (s.startswith("**") and s.endswith("**"))
        or (s.startswith("`") and s.endswith("`"))
    ):
        s = s[2:-2].strip() if s.startswith("**") else s[1:-1].strip()
    return s


def _split_md_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    parts = re.split(r"(?<!\\)\|", stripped)
    return [p.replace(r"\|", "|").strip() for p in parts]


def _is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in cells)


def _extract_markdown_tables(text: str) -> list[tuple[list[str], list[dict[str, str]]]]:
    lines = text.splitlines()
    tables: list[tuple[list[str], list[dict[str, str]]]] = []
    i = 0
    while i + 1 < len(lines):
        if "|" in lines[i] and "|" in lines[i + 1]:
            headers = [_norm_header(_clean_cell(c)) for c in _split_md_row(lines[i])]
            sep = _split_md_row(lines[i + 1])
            if len(headers) >= 2 and len(sep) == len(headers) and _is_separator_row(sep):
                rows: list[dict[str, str]] = []
                j = i + 2
                while j < len(lines) and "|" in lines[j] and lines[j].strip().startswith("|"):
                    vals = _split_md_row(lines[j])
                    if len(vals) == len(headers):
                        rows.append({headers[k]: vals[k] for k in range(len(headers))})
                    j += 1
                tables.append((headers, rows))
                i = j
                continue
        i += 1
    return tables


def _read_deliverable(name: str) -> str:
    return (CAP_DIR / name).read_text(encoding="utf-8")


def _get_master_matrix() -> tuple[list[str], list[dict[str, str]]]:
    text = _read_deliverable("01_departmental_capability_matrix.md")
    expected_norm = [_norm_header(c) for c in EXPECTED_MATRIX_COLUMNS]
    for headers, rows in _extract_markdown_tables(text):
        if "Capability ID" in headers and "Highest Verified State" in headers:
            if headers == expected_norm:
                return headers, rows
            raise AssertionError(
                f"Master Matrix columns mismatch.\nExpected: {expected_norm}\nGot:      {headers}"
            )
    raise AssertionError("Could not find Master Matrix table with expected columns in 01_departmental_capability_matrix.md")


def _load_manifest_slugs() -> set[str]:
    manifest_path = ROOT / "data" / "manifest.jsonl"
    slugs: set[str] = set()
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if obj.get("slug"):
            slugs.add(obj["slug"])
    return slugs


def _expand_id_ranges(token: str) -> list[str]:
    """Expand e.g. 'CAP-A1.1-01..03' into ['CAP-A1.1-01', 'CAP-A1.1-02', 'CAP-A1.1-03']."""
    m = re.fullmatch(r"(.+-)(\d+)\.\.(\d+)", token)
    if not m:
        return [token]
    prefix, start_s, end_s = m.groups()
    start_i, end_i = int(start_s), int(end_s)
    width = len(start_s)
    if end_i < start_i or (end_i - start_i) > 50:
        return [token]
    return [f"{prefix}{n:0{width}d}" for n in range(start_i, end_i + 1)]


def _extract_section(text: str, heading_pattern: str, min_level: int = 2) -> str:
    lines = text.splitlines()
    start_idx = None
    start_level = None
    for idx, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.*)$", line.strip())
        if m and len(m.group(1)) >= min_level and re.search(heading_pattern, m.group(2), flags=re.IGNORECASE):
            start_idx = idx
            start_level = len(m.group(1))
            break
    if start_idx is None:
        return ""
    end_idx = len(lines)
    for idx in range(start_idx + 1, len(lines)):
        m = re.match(r"^(#{1,6})\s+", lines[idx].strip())
        if m and len(m.group(1)) <= start_level:
            end_idx = idx
            break
    return "\n".join(lines[start_idx:end_idx])


class TestM0CapabilityAssessment(unittest.TestCase):
    # ------------------------------------------------------------------
    # Check 1: Deliverable presence & non-emptiness
    # ------------------------------------------------------------------
    def test_01_deliverables_present_and_nonempty(self):
        self.assertTrue(CAP_DIR.is_dir(), f"Missing directory: {CAP_DIR}")
        for fname in DELIVERABLE_FILES:
            path = CAP_DIR / fname
            self.assertTrue(path.is_file(), f"Missing deliverable: {path}")
            content = path.read_text(encoding="utf-8")
            nonempty_lines = [ln for ln in content.splitlines() if ln.strip()]
            self.assertGreaterEqual(len(content), 1000, f"{fname} is too short ({len(content)} chars)")
            self.assertGreaterEqual(len(nonempty_lines), 20, f"{fname} has too few non-empty lines")
            self.assertRegex(content, r"(?m)^#\s+\S", f"{fname} missing top-level Markdown heading")

    # ------------------------------------------------------------------
    # Check 2: A1/A2 coverage & Bounded Primary Lookup Log (LKP-01..05)
    # ------------------------------------------------------------------
    def test_02_a1_a2_coverage_and_lookup_log(self):
        text = _read_deliverable("01_departmental_capability_matrix.md")
        low = text.lower()

        # All 8 A1 domains
        a1_markers = {
            "A1.1 SCADA/ADMS": [r"scada", r"adms|dms"],
            "A1.2 GIS/Network Models": [r"\bgis\b", r"network model|pss/e"],
            "A1.3 Smart Meters/HES/MDMS": [r"smart meter", r"\bhes\b", r"\bmdm[s]?\b"],
            "A1.4 Load Forecasting/Demand": [r"forecast", r"demand"],
            "A1.5 Transformer Monitoring/Asset": [r"transformer", r"\bdt\b"],
            "A1.6 Outage/Restoration": [r"outage|oms", r"restoration"],
            "A1.7 Procurement/Adequacy": [r"procurement", r"adequacy"],
            "A1.8 Maintenance/Workshops": [r"maintenance", r"workshop"],
        }
        for label, pats in a1_markers.items():
            for pat in pats:
                self.assertRegex(low, pat, f"Deliverable 1 missing {label} marker /{pat}/")

        # Key A1 deployments & studies (document-wide)
        required_literals = [
            "GE T&D",
            "79.26",
            "93.73",
            "Bemina",
            "27001",
            "Cloud ERP",
            "tcil.net.in",
            "NFMS",
            "ORDENA",
            "PSS/E",
            # A2 items
            "IIT Jammu",
            "2021",
            "Wani",
            "2026",
            "Anees",
            "2024",
            "Hunt",
        ]
        for token in required_literals:
            self.assertIn(token.lower(), low, f"Deliverable 1 missing required A1/A2 reference: {token}")

        # Master Matrix row-level coverage of all 8 A1 domains, A2, and key deployments/studies
        _, matrix_rows = _get_master_matrix()
        domains_seen = " ".join(_clean_cell(r["Domain (A1/A2)"]) for r in matrix_rows)
        for dom in ["A1.1", "A1.2", "A1.3", "A1.4", "A1.5", "A1.6", "A1.7", "A1.8", "A2"]:
            self.assertIn(dom, domains_seen, f"Master Matrix missing rows for domain {dom}")

        row_blobs = [" ".join(_clean_cell(v) for v in r.values()).lower() for r in matrix_rows]
        matrix_item_checks = {
            "GE T&D Srinagar SCADA/DMS": lambda b: "ge t&d" in b and "srinagar" in b,
            "GE T&D Jammu SCADA/DMS": lambda b: "ge t&d" in b and "jammu" in b,
            "Bemina SCADA / ISO 27001": lambda b: "bemina" in b and "scada" in b and "27001" in b,
            "JPDCL Cloud ERP RFP": lambda b: "jpdcl" in b and "cloud erp" in b and ("24f2259" in b or "tcil" in b or "rfp" in b),
            "NFMS": lambda b: "nfms" in b,
            "CEA ORDENA": lambda b: "cea" in b and "ordena" in b,
            "CEA PSS/E": lambda b: "cea" in b and "pss/e" in b,
            "1 Nov 2021 IIT Jammu MoU": lambda b: "iit jammu" in b and "mou" in b and ("1 nov 2021" in b or "nov 2021" in b or "2021" in b),
            "Wani et al. 2026": lambda b: "wani" in b and "2026" in b,
            "Anees et al. 2024": lambda b: "anees" in b and "2024" in b,
            "Hunt & Bloomfield 2025/2026": lambda b: "hunt" in b and ("2025" in b or "2026" in b),
        }
        for label, pred in matrix_item_checks.items():
            self.assertTrue(
                any(pred(b) for b in row_blobs),
                f"Master Matrix rows do not explicitly cover required A1/A2 item: {label}",
            )

        # Bounded Primary Lookup Log LKP-01..LKP-05
        tables = _extract_markdown_tables(text)
        lkp_rows: dict[str, dict[str, str]] = {}
        for headers, rows in tables:
            id_col = next(
                (h for h in headers if "target" in h.lower() or "lkp" in h.lower() or h.lower() in {"id", "lookup id"}),
                None,
            )
            if id_col:
                for r in rows:
                    tid = _clean_cell(r[id_col])
                    if re.fullmatch(r"LKP-0[1-5]", tid):
                        lkp_rows[tid] = r

        expected_lkp = {f"LKP-0{i}" for i in range(1, 6)}
        self.assertEqual(set(lkp_rows.keys()), expected_lkp, "Missing LKP-01..LKP-05 rows in Bounded Primary Lookup Log")
        for tid, row in lkp_rows.items():
            joined = " ".join(row.values())
            self.assertRegex(joined, r"https?://|\.gov\.in|\.nic\.in|\.ac\.in|\.org", f"{tid} missing checked URL")
            self.assertRegex(joined, r"2026-\d{2}-\d{2}", f"{tid} missing UTC date/timestamp")
            self.assertRegex(
                joined,
                r"(?i)\b(HTTP|DNS|200|301|302|403|404|5\d{2}|NXDOMAIN|timeout|unreachable|failed|ok)\b",
                f"{tid} missing HTTP/DNS status",
            )
            self.assertGreater(len(joined.strip()), 30, f"{tid} primary outcome is too sparse")

    # ------------------------------------------------------------------
    # Check 3: A3 Seven-State Taxonomy, Monotonicity & Zero Extrapolation
    # ------------------------------------------------------------------
    def test_03_a3_seven_state_taxonomy_and_zero_extrapolation(self):
        text = _read_deliverable("01_departmental_capability_matrix.md")
        for state in SEVEN_STATES:
            self.assertIn(state, text, f"Missing A3 state name in Deliverable 1: {state}")

        _, rows = _get_master_matrix()
        self.assertGreaterEqual(len(rows), 10, "Master Matrix should document >= 10 capability rows across A1/A2")

        manifest_slugs = _load_manifest_slugs()
        self.assertGreater(len(manifest_slugs), 0, "data/manifest.jsonl yielded zero slugs")
        slug_pattern = "|".join(sorted(map(re.escape, manifest_slugs)))
        strict_cite_re = re.compile(
            rf"(?:\b(?:{slug_pattern})\b"
            rf"|\bSRC-CODEX-[a-z0-9][a-z0-9-]*\b"
            rf"|10\.\d{{4,}}/\S+"
            rf"|\bLKP-0[1-5]\b"
            rf"|https?://(?:[a-z0-9.-]+\.)?(?:gov\.in|nic\.in|ac\.in|tcil\.net\.in|cea\.nic\.in)\S*)"
        )

        rows_by_id: dict[str, dict[str, str]] = {}
        seen_ids: set[str] = set()
        found_hunt = False
        found_wani = False

        for idx, row in enumerate(rows, start=1):
            cap_id = _clean_cell(row["Capability ID"])
            self.assertTrue(cap_id, f"Row {idx} has empty Capability ID")
            self.assertNotIn(cap_id, seen_ids, f"Duplicate Capability ID: {cap_id}")
            seen_ids.add(cap_id)
            rows_by_id[cap_id] = row

            stage_vals: dict[str, str] = {}
            for st in PROGRESSIVE_STAGES:
                val = _clean_cell(row[st])
                self.assertIn(
                    val,
                    CELL_STAGE_VALUES,
                    f"{cap_id} column '{st}' has invalid value '{val}' (must be Verified Yes / Verified No / Unknown)",
                )
                stage_vals[st] = val

            highest = _clean_cell(row["Highest Verified State"])
            self.assertIn(highest, SEVEN_STATES, f"{cap_id} invalid Highest Verified State '{highest}'")

            # Exact equality: Highest Verified State == highest-precedence Verified Yes stage, or Unknown iff none
            yes_stages = [st for st in PROGRESSIVE_STAGES if stage_vals[st] == "Verified Yes"]
            expected_highest = yes_stages[-1] if yes_stages else "Unknown"
            self.assertEqual(
                highest,
                expected_highest,
                f"{cap_id}: Highest Verified State '{highest}' != expected '{expected_highest}' from {stage_vals}",
            )

            # Strict monotonicity: downstream operational/validation stages require Installed == Verified Yes
            for downstream in ("Commissioned", "Actively used", "Independently validated"):
                if stage_vals[downstream] == "Verified Yes":
                    self.assertEqual(
                        stage_vals["Installed"],
                        "Verified Yes",
                        f"{cap_id}: '{downstream}' is Verified Yes without 'Installed' == Verified Yes",
                    )

            # Non-empty M0-1 Quantity Tag
            qtag = _clean_cell(row["M0-1 Quantity Tag"])
            self.assertTrue(qtag and qtag not in {"-", "N/A_BLANK"}, f"{cap_id} empty M0-1 Quantity Tag")
            self.assertRegex(
                qtag,
                r"(?i)(Electricity Supplied|Consumer Demand|Network|Supply Capacity|Unmet Demand|ENS|Auxiliary|N/A)",
                f"{cap_id} M0-1 Quantity Tag '{qtag}' does not reference canonical M0-1 taxonomy",
            )

            # Non-empty Primary-Source Citations with verifiable source identifier
            cites = _clean_cell(row["Primary-Source Citations"])
            self.assertTrue(cites and cites not in {"-", "None", "N/A", "TBD"}, f"{cap_id} empty Primary-Source Citations")
            self.assertNotIn(
                "Secondary Lead Only",
                cites,
                f"{cap_id}: secondary lead placed in Primary-Source Citations instead of Unverified / Unknown Scope",
            )
            self.assertRegex(
                cites,
                strict_cite_re,
                f"{cap_id} citation '{cites}' lacks verified data/manifest.jsonl slug, SRC-CODEX-*, DOI, LKP-01..05, or https:// primary gov/reg/ac.in/tcil/cea URL",
            )

            # Explicit Hunt (D05) & Wani 2026 (D09) non-validation rule
            row_blob = " ".join(row.values())
            if "Hunt" in row_blob or re.search(r"\bD05\b", row["D01-D12 & Gap Refs"]):
                found_hunt = True
                self.assertNotEqual(
                    stage_vals["Independently validated"],
                    "Verified Yes",
                    f"{cap_id} (Hunt/D05) must NOT have Independently validated = Verified Yes",
                )
            if "Wani" in row_blob and ("2026" in row_blob or re.search(r"\bD09\b", row["D01-D12 & Gap Refs"])):
                found_wani = True
                self.assertNotEqual(
                    stage_vals["Independently validated"],
                    "Verified Yes",
                    f"{cap_id} (Wani 2026/D09) must NOT have Independently validated = Verified Yes",
                )

        self.assertTrue(found_hunt, "Master Matrix missing Hunt (D05) row")
        self.assertTrue(found_wani, "Master Matrix missing Wani 2026 (D09) row")

        # Explicit zero-extrapolation assertions on critical capabilities
        self.assertIn("CAP-A1.3-03", rows_by_id, "Master Matrix missing CAP-A1.3-03 (DT metering)")
        cap_dt = rows_by_id["CAP-A1.3-03"]
        self.assertEqual(
            _clean_cell(cap_dt["Actively used"]),
            "Verified No",
            "CAP-A1.3-03 must mark 'Actively used' == 'Verified No' per Oct 2025 field audit",
        )
        self.assertEqual(
            _clean_cell(cap_dt["Highest Verified State"]),
            "Installed",
            "CAP-A1.3-03 must have 'Highest Verified State' == 'Installed'",
        )

        for non_comm_id in ("CAP-A1.1-01", "CAP-A1.1-02", "CAP-A1.3-04", "CAP-A1.8-02", "CAP-A2-01"):
            self.assertIn(non_comm_id, rows_by_id, f"Master Matrix missing {non_comm_id}")
            r = rows_by_id[non_comm_id]
            for stage in ("Commissioned", "Actively used", "Independently validated"):
                self.assertNotEqual(
                    _clean_cell(r[stage]),
                    "Verified Yes",
                    f"{non_comm_id} must NOT claim '{stage}' == 'Verified Yes' without primary operational proof",
                )

    # ------------------------------------------------------------------
    # Check 4: Deliverable 2 Mermaid architecture & SE-0/M0-1 boundary
    # ------------------------------------------------------------------
    def test_04_deliverable2_architecture_and_boundary(self):
        text = _read_deliverable("02_existing_architecture_diagram.md")
        mermaid_blocks = re.findall(r"```mermaid\s*\n(.*?)```", text, flags=re.DOTALL)
        self.assertGreaterEqual(len(mermaid_blocks), 1, "Deliverable 2 missing ```mermaid fenced block")

        diagram = "\n".join(mermaid_blocks)
        self.assertRegex(diagram, r"(?m)^\s*(flowchart|graph)\s+", "Mermaid block must define a flowchart/graph")
        self.assertIn("-->", diagram, "Mermaid diagram must include solid (-->) verified active links")
        self.assertRegex(diagram, r"-\.[^-\n]*->", "Mermaid diagram must include dashed (-.->) proposed/unverified/manual links")

        # Regression: JPDCL AMI (CAP-A1.3-02: Commissioned/Actively used = Unknown) must use dashed edges
        self.assertRegex(
            diagram,
            r"J_GRID\s*-\.(?:->|[^\n]*\.->)[^\n]*\bJ_AMI\b",
            "Mermaid J_GRID -> J_AMI edge must use dashed syntax (-.->) matching CAP-A1.3-02 Unknown operational status",
        )
        self.assertIsNone(
            re.search(r"J_GRID\s*-->[^\n]*\bJ_AMI\b", diagram),
            "Mermaid J_GRID -> J_AMI edge must NOT use solid (-->) syntax",
        )
        self.assertRegex(
            diagram,
            r"J_AMI\s*-\.(?:->|[^\n]*\.->)[^\n]*\bJ_UBS\b",
            "Mermaid J_AMI -> J_UBS edge must use dashed syntax (-.->) matching CAP-A1.3-02 Unknown operational status",
        )
        self.assertIsNone(
            re.search(r"J_AMI\s*-->[^\n]*\bJ_UBS\b", diagram),
            "Mermaid J_AMI -> J_UBS edge must NOT use solid (-->) syntax",
        )

        # SE-0 / M0-1 boundary markers
        for token in ["KPDCL", "JPDCL", "M0-1", "SE-0", "Ladakh"]:
            self.assertIn(token, text, f"Deliverable 2 missing boundary reference '{token}'")
        self.assertRegex(text, r"\bE1\b", "Deliverable 2 missing E1 macro proxy isolation reference")

        # Must not contain replacement-platform proposal sections
        forbidden_headings = [
            r"(?im)^#{1,6}\s+.*(Target Architecture|Proposed Replacement|To-Be Architecture|New Platform Design)",
        ]
        for pat in forbidden_headings:
            self.assertIsNone(re.search(pat, text), f"Deliverable 2 contains forbidden replacement-design heading /{pat}/")
        self.assertRegex(
            text.lower(),
            r"(as-is|no replacement|not proposing|without proposing)",
            "Deliverable 2 should explicitly affirm as-is non-replacement scope",
        )

    # ------------------------------------------------------------------
    # Check 5: Deliverable 3 ranking rubric, VGAP/HYP separation, 6 A4 areas
    # ------------------------------------------------------------------
    def test_05_deliverable3_gaps_hypotheses_and_a4_areas(self):
        text = _read_deliverable("03_ranked_gaps_and_hypotheses.md")
        low = text.lower()

        self.assertRegex(low, r"rubric|tie-break|scoring", "Deliverable 3 missing explicit ranking rubric")

        vgap_section = _extract_section(text, r"Verified Gaps")
        hyp_section = _extract_section(text, r"Hypotheses")
        self.assertTrue(vgap_section, "Deliverable 3 missing dedicated 'Verified Gaps' section")
        self.assertTrue(hyp_section, "Deliverable 3 missing dedicated 'Hypotheses' section")

        # Primary row/item IDs in Verified Gaps must be VGAP-* only; in Hypotheses must be HYP-* only
        vgap_tables = _extract_markdown_tables(vgap_section)
        hyp_tables = _extract_markdown_tables(hyp_section)

        vgap_ids = set(re.findall(r"\bVGAP-\d+\b", vgap_section))
        hyp_ids = set(re.findall(r"\bHYP-\d+\b", hyp_section))
        self.assertGreaterEqual(len(vgap_ids), 3, "Expected >= 3 VGAP-* IDs in Verified Gaps section")
        self.assertGreaterEqual(len(hyp_ids), 3, "Expected >= 3 HYP-* IDs in Hypotheses section")
        self.assertTrue(vgap_ids.isdisjoint(hyp_ids))

        self.assertTrue(vgap_tables, "Verified Gaps section missing ranking table")
        self.assertTrue(hyp_tables, "Hypotheses section missing ranking table")

        def _verify_ranking_table(tables: list[tuple[list[str], list[dict[str, str]]]], id_pat: str, label: str) -> None:
            for headers, rows in tables:
                rank_col = next((h for h in headers if h.lower() == "rank"), None)
                id_col = next((h for h in headers if "id" in h.lower()), headers[0])
                score_col = next((h for h in headers if "score" in h.lower()), None)
                self.assertIsNotNone(rank_col, f"{label} table missing 'Rank' column")
                self.assertIsNotNone(score_col, f"{label} table missing 'Score' column")

                parsed_rows: list[tuple[int, str, float, tuple[int, int, int, int]]] = []
                for idx, r in enumerate(rows, start=1):
                    cid = _clean_cell(r[id_col])
                    self.assertRegex(cid, id_pat, f"{label} table contains unexpected primary ID '{cid}'")
                    rank_txt = _clean_cell(r[rank_col])
                    self.assertRegex(rank_txt, r"^\d+$", f"{label} {cid} non-integer Rank '{rank_txt}'")
                    rank_val = int(rank_txt)
                    self.assertEqual(rank_val, idx, f"{label} {cid} Rank {rank_val} != sequential {idx}")

                    score_txt = _clean_cell(r[score_col]).replace("`", "").replace("**", "").strip()
                    m = re.match(
                        r"^(\d+(?:\.\d+)?)\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)$",
                        score_txt,
                    )
                    self.assertIsNotNone(m, f"{label} {cid} unparseable Score cell '{r[score_col]}'")
                    printed_score = float(m.group(1))
                    c_stat, c_a4, c_scope, c_tract = (int(m.group(k)) for k in range(2, 6))
                    for sub_name, sub_val in zip(("C_Stat", "C_A4", "C_Scope", "C_Tract"), (c_stat, c_a4, c_scope, c_tract)):
                        self.assertTrue(1 <= sub_val <= 5, f"{label} {cid} {sub_name}={sub_val} out of 1..5 range")
                    computed_score = 0.35 * c_stat + 0.30 * c_a4 + 0.20 * c_scope + 0.15 * c_tract
                    self.assertLess(
                        abs(printed_score - computed_score),
                        1e-6,
                        f"{label} {cid}: printed score {printed_score:.4f} != computed {computed_score:.4f} from ({c_stat}, {c_a4}, {c_scope}, {c_tract})",
                    )
                    parsed_rows.append((rank_val, cid, computed_score, (c_stat, c_a4, c_scope, c_tract)))

                for (r1, id1, s1, sub1), (r2, id2, s2, sub2) in zip(parsed_rows, parsed_rows[1:]):
                    key1 = (round(s1, 9), *sub1)
                    key2 = (round(s2, 9), *sub2)
                    self.assertGreaterEqual(
                        key1,
                        key2,
                        f"{label} rank inversion between {id1} (score={s1:.2f}, sub={sub1}) and {id2} (score={s2:.2f}, sub={sub2})",
                    )
                    if key1 == key2:
                        self.assertLess(
                            id1,
                            id2,
                            f"{label} tie-break lexicographical violation between {id1} and {id2}",
                        )

        _verify_ranking_table(vgap_tables, r"^VGAP-\d+$", "Verified Gaps")
        _verify_ranking_table(hyp_tables, r"^HYP-\d+$", "Hypotheses")

        # Ensure HYP-* headings/items aren't listed as primary items inside Verified Gaps
        self.assertIsNone(
            re.search(r"(?m)^(?:#{1,6}|[-*]|\|)\s*\*?\*?HYP-\d+\b", vgap_section),
            "HYP-* item placed inside Verified Gaps section",
        )
        self.assertIsNone(
            re.search(r"(?m)^(?:#{1,6}|[-*]|\|)\s*\*?\*?VGAP-\d+\b", hyp_section),
            "VGAP-* item placed inside Hypotheses section",
        )

        # All 6 A4 decision areas
        a4_areas = [
            "winter preparedness",
            "transformer replacement",
            "preventive maintenance",
            "load management",
            "restoration",
            "infrastructure investment",
        ]
        for area in a4_areas:
            self.assertIn(area, low, f"Deliverable 3 missing A4 decision area: {area}")

    # ------------------------------------------------------------------
    # Check 6: Deliverable 4 non-contact disclaimer, 5 groups, CAP/GAP/D01-12
    # ------------------------------------------------------------------
    def test_06_deliverable4_engagement_register_and_non_contact(self):
        text = _read_deliverable("04_technical_engagement_register.md")
        low = text.lower()

        # Non-contact & no-RTI banner in header/top section
        top_text = "\n".join(text.splitlines()[:40]).lower()
        self.assertRegex(top_text, r"(no|not|zero).*contact", "Deliverable 4 missing prominent non-contact notice")
        self.assertRegex(top_text, r"(no|not|zero).*rti", "Deliverable 4 missing prominent no-RTI notice")

        # All 5 institutional groups
        for group in ["KPDCL", "JPDCL", "JKPTCL", "SLDC", "JKPCL", "JERC", "IIT Jammu"]:
            self.assertIn(group, text, f"Deliverable 4 missing institutional group: {group}")

        # Mapping to CAP-*, GAP-*/VGAP-*, and D01-D12
        self.assertRegex(text, r"\bCAP-[A-Z0-9-]+\b", "Deliverable 4 missing CAP-* capability mappings")
        self.assertRegex(text, r"\b(?:V?GAP-[A-Z0-9-]+)\b", "Deliverable 4 missing GAP/VGAP-* mappings")
        self.assertRegex(text, r"\bD(?:0[1-9]|1[0-2])\b", "Deliverable 4 missing D01-D12 mappings")

        # Verify question table rows carry explicit unresolved links
        q_tables = _extract_markdown_tables(text)
        q_rows = []
        for headers, rows in q_tables:
            if any("question id" in h.lower() for h in headers) and any(
                k in h.lower() for h in headers for k in ("institution", "cap", "gap", "link", "disposition")
            ):
                q_rows.extend(rows)
        self.assertGreaterEqual(len(q_rows), 5, "Deliverable 4 should contain structured technical question rows")
        for r in q_rows:
            row_str = " ".join(r.values())
            self.assertRegex(
                row_str,
                r"\b(?:CAP-[A-Z0-9-]+|V?GAP-[A-Z0-9-]+|D(?:0[1-9]|1[0-2]))\b",
                f"Question row missing CAP-*/GAP-*/D01-D12 link: {row_str[:120]}",
            )

    # ------------------------------------------------------------------
    # Check 7: D01-D12 disposition consistency & repo hygiene
    # ------------------------------------------------------------------
    def test_07_dispositions_and_repo_hygiene(self):
        # Canonical D01-D12 remain unresolved-preserved
        d_jsonl = ROOT / "data" / "evidence" / "disagreements_d01_d12.jsonl"
        rows = [json.loads(ln) for ln in d_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
        self.assertEqual({r["id"] for r in rows}, {f"D{i:02d}" for i in range(1, 13)})
        self.assertTrue(all(r["status"] == "unresolved-preserved" for r in rows))

        d_csv = ROOT / "systems_engineering" / "04_dispositions_and_traceability_matrix.csv"
        with d_csv.open(encoding="utf-8") as f:
            csv_rows = list(csv.DictReader(f))
        self.assertTrue(all(r["status"] == "unresolved-preserved" for r in csv_rows))

        combined = ""
        for fname in DELIVERABLE_FILES:
            content = _read_deliverable(fname)
            # Zero absolute /home/ workstation paths
            self.assertNotIn("/home/", content, f"{fname} contains forbidden absolute '/home/' workstation path")
            # No D01-D12 falsely marked as resolved/closed
            for m in re.finditer(r"\b(D(?:0[1-9]|1[0-2]))\b[^\n]{0,40}\b(resolved|closed)\b", content, flags=re.IGNORECASE):
                snippet = m.group(0).lower()
                if "unresolved" not in snippet and "not resolved" not in snippet:
                    self.fail(f"{fname} appears to mark {m.group(1)} as resolved/closed: '{m.group(0)}'")
            combined += "\n" + content

        # All D01..D12 referenced across the assessment deliverables
        for i in range(1, 13):
            did = f"D{i:02d}"
            self.assertRegex(combined, rf"\b{did}\b", f"Disposition {did} not referenced across m0_capability_assessment/")

        # Zero *.pdf / *.html / restricted-extract files under m0_capability_assessment/
        for p in CAP_DIR.rglob("*"):
            if p.is_file():
                self.assertNotIn(p.suffix.lower(), {".pdf", ".html", ".htm"}, f"Forbidden raw file in {CAP_DIR}: {p}")
                self.assertNotIn("restricted", p.name.lower(), f"Forbidden restricted file in {CAP_DIR}: {p}")

        # Zero untracked/committed *.pdf / *.html / restricted extracts in worktree
        ls_out = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain", "--untracked-files=all"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        for line in ls_out.splitlines():
            if not line.strip():
                continue
            rel = line[3:].strip()
            low_rel = rel.lower()
            self.assertFalse(low_rel.endswith((".pdf", ".html", ".htm")), f"Forbidden raw blob in git status: {rel}")
            self.assertNotIn("text_restricted", low_rel, f"Forbidden restricted extract path in git status: {rel}")

        # Cross-document ID integrity: CAP-*, VGAP-*, HYP-* in 02..04.md must exist in 01/03
        _, matrix_rows = _get_master_matrix()
        defined_cap_ids = {_clean_cell(r["Capability ID"]) for r in matrix_rows}

        d3_text = _read_deliverable("03_ranked_gaps_and_hypotheses.md")
        vgap_sec = _extract_section(d3_text, r"Verified Gaps")
        hyp_sec = _extract_section(d3_text, r"Hypotheses")
        defined_vgap_ids: set[str] = set()
        for headers, rows in _extract_markdown_tables(vgap_sec):
            id_col = next((h for h in headers if "id" in h.lower()), headers[0])
            defined_vgap_ids.update(_clean_cell(r[id_col]) for r in rows)
        defined_hyp_ids: set[str] = set()
        for headers, rows in _extract_markdown_tables(hyp_sec):
            id_col = next((h for h in headers if "id" in h.lower()), headers[0])
            defined_hyp_ids.update(_clean_cell(r[id_col]) for r in rows)

        for fname in DELIVERABLE_FILES[1:]:
            doc_txt = _read_deliverable(fname)
            for tok in re.findall(r"(?<![A-Z0-9-])(CAP-(?!\*)[A-Z0-9]+(?:\.[A-Z0-9]+)*-\d+(?:\.\.\d+)?)", doc_txt):
                for cap_id in _expand_id_ranges(tok):
                    self.assertIn(cap_id, defined_cap_ids, f"{fname} references undefined capability ID '{cap_id}'")
            for tok in re.findall(r"(?<![A-Z0-9-])(VGAP-\d+(?:\.\.\d+)?)", doc_txt):
                for vgap_id in _expand_id_ranges(tok):
                    self.assertIn(vgap_id, defined_vgap_ids, f"{fname} references undefined gap ID '{vgap_id}'")
            for tok in re.findall(r"(?<![A-Z0-9-])(HYP-\d+(?:\.\.\d+)?)", doc_txt):
                for hyp_id in _expand_id_ranges(tok):
                    self.assertIn(hyp_id, defined_hyp_ids, f"{fname} references undefined hypothesis ID '{hyp_id}'")

        # Every relative Markdown file link in 01..04.md resolves to an existing file inside ROOT
        root_resolved = ROOT.resolve()
        for fname in DELIVERABLE_FILES:
            doc_txt = _read_deliverable(fname)
            for raw_target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", doc_txt):
                target = raw_target.strip()
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                rel_file = target.split("#", 1)[0].strip()
                if not rel_file:
                    continue
                resolved = (CAP_DIR / rel_file).resolve()
                self.assertTrue(
                    resolved.is_relative_to(root_resolved),
                    f"{fname} relative link '{raw_target}' resolves outside worktree: {resolved}",
                )
                self.assertTrue(
                    resolved.is_file(),
                    f"{fname} relative link '{raw_target}' target does not exist: {resolved}",
                )

        # Baseline files untouched
        baseline_diff = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain", "--", "m0_baseline", "evals/runs/stage_a_validator_v3.json"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        self.assertEqual(baseline_diff, "", f"Frozen baseline files modified:\n{baseline_diff}")


if __name__ == "__main__":
    unittest.main()
