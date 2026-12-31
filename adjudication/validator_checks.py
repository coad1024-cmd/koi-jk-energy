"""Exercise the actual AGY entry points and check evidence mutations in isolation."""

import argparse
import csv
import importlib.util
import json
from pathlib import Path
import sys
from types import ModuleType


def diagnostics(root):
    scripts = root / "scripts"
    sys.path.insert(0, str(scripts))
    import independent_verify as iv
    from evidence_schema import Observation
    from stage_a_audit_validator import evaluate_atc_record, run_suite, check_temporal_control

    records = [json.loads(line) for line in (root / "data/evidence/observations.jsonl").read_text().splitlines()
               if line.strip()]
    by_id = {record["id"]: record["value"] for record in records}
    calc = [x for x in run_suite()["atc_triple_field_cases"] if "JPDCL" in x["label"]][0]
    actual = dict(
        label="JPDCL source-ledger inputs vs parliamentary value",
        energy_input_mu=by_id["OBS-JPDCL-FY202122-NETIN"],
        energy_billed_mu=by_id["OBS-JPDCL-FY202122-BILLED"],
        collection_efficiency_pct=by_id["OBS-JPDCL-FY202122-COLL"],
        printed_atc_pct=49.81, effective_rule="capped", filing_rule="unknown",
    )
    direct = evaluate_atc_record(**actual)
    spec = importlib.util.find_spec("stage_a_audit_validator")
    assert spec and spec.origin
    file = Path(spec.origin)
    source = file.read_text()
    good = "b * min(c, 1.0)"
    assert source.count(good) == 1
    altered = ModuleType("mutation_in_memory")
    altered.__file__ = str(file)
    exec(compile(source.replace(good, "b * max(c, 1.0)"), str(file), "exec"), altered.__dict__)
    mutated = altered.evaluate_atc_record(**actual)
    assert direct["capped_recomputed_pct"] == direct["uncapped_recomputed_pct"]
    assert mutated["capped_recomputed_pct"] != direct["capped_recomputed_pct"]

    conflicts = iv.detect_scope_aware_conflicts([Observation.model_validate(record) for record in records])
    meter_values = [record for record in records if record["value"] in (16383, 26365)]
    matrix = list(csv.DictReader((root / "systems_engineering/04_dispositions_and_traceability_matrix.csv").open()))
    return {
        "observation_count": len(records),
        "declared_matrix_rows": len(matrix),
        "validator_suite_jpdcl_fixture": calc,
        "jpdcl_audit_inputs": actual,
        "jpdcl_source_recomputed": direct,
        "jpdcl_after_cap_mutation": mutated,
        "cross_period_large_change_control": check_temporal_control("a", "b", 1, 10**9),
        "same_period_large_change_control": check_temporal_control("a", "a", 1, 10**9),
        "all_conflicts_are_temporal": all(x["conflict_class"] == "temporal-change" for x in conflicts),
        "meter_observation_keys": [
            {key: record[key] for key in ("id", "metric", "value") if key in record}
            for record in meter_values
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agy_export", type=Path)
    print(json.dumps(diagnostics(parser.parse_args().agy_export.resolve()), indent=2))
