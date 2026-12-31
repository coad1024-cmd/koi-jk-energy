# M0 scientific adjudication

**E1 stays stopped.** The reported 97.8% result reproduces. It demonstrates that a weak calendar baseline leaves predictable structure in synthetic supplied energy, even without a direct temperature effect. It does not establish a 97.8% false-positive rate for E1’s predictive question. A defensible next version needs a stronger baseline, verified observation scope and a named decision. **Redesign E2** around competing physical effects and separate service and thermal outcomes. Prioritize an evidence-backed test of the public accounting validator. [Scientific rationale](SCIENCE.md) · [Feasibility and priorities](FEASIBILITY.md)

The report classifies every original and addendum finding and leaves the approval decision with the programme lead. No registered protocol was revised. No real-world energy targets from December 2023 onward entered a fit or score. [Adjudication register](FINDINGS.md)

**Follow-up.** A fresh public ERA5 reconstruction independently verified the published weather series on UTC days and narrowed the spatial rule to equal weighting over the native-grid points in the legacy combined mask. The follow-up supersedes the weather retrieval limitation in the original replay. [Weather verification](WEATHER_FOLLOWUP.md)

## Frozen inputs

| Role | Commit |
| --- | --- |
| Mathematical model and E1/E2 protocols | `adf7c8bf1ec0a1c440e3077d45d480f1497c0de5` |
| E1 reproducible input audit and worktree base | `86e3434bc7d2159a7b657e9a6f9caeec83f879a6` |
| AGY architecture and Stage A validation | `c2b9a9d4bc64e4ae3d2e0fc4980d26c21ddeee89` |
| AGY M0 gate contract | `13e929ea2297c057e2defe08d686830cd30c7cea` |
| Claude published original | `15c8a4c599c1279ef8ec381d459edb82473cee42` |
| Claude follow-up, also verified at the remote branch tip before completion | `5f29d1a318a7917b69dab68f12b5d31743e1c1b7` |

## Reproduction record

- V1–V4 reproduced byte-for-byte, including V1b with its recorded town weather values. V5 reproduced its independent date, fold and 2019 computations byte-for-byte while carrying forward the recorded hourly-weather-derived outputs. The fresh Open-Meteo request and two additional period probes timed out. No cached weather result is represented as an independent acquisition. [Replay ledger](results/replay.json)
- Running the AGY suite with the working tree’s project interpreter and a complete checksum-backed corpus passed 20/20 tests. All seven mutations also passed 20/20. The system interpreter initially failed on the database storage version. Two additional PDFs and the manifest HTML blobs needed to be staged in the scratch corpus. Using the project interpreter and recovering the matching blobs resolved those baseline issues. The direct production call exposed the cap mutation that the tests missed. [Validator checks](results/validator.json)
- The Codex M0 manifest, exclusions and audit outputs reproduced byte-for-byte. The added synthetic checks and thermal cases report findings under their own protocols and label illustrative parameters. [Synthetic checks](results/e1-synthetic.json) · [Thermal checks](results/thermal.json)

To replay, supply a local `RAW_DIR` containing the checksum-named files for AGY's `c2b9a9d` acquisition manifest, including the two later CAG/JERC PDFs and the HTML entries, and a `ZENODO_DIR` with the pinned release files from the [M0 manifest](../mathematical-research/e1-m0/results/manifest.json). The fresh output directory must not exist. Use the project's AGY Python environment with DuckDB 2.0.1 for the suite. The main reproduction used Python 3.13.12, NumPy 2.3.5, pandas 3.0.2 and Poppler 25.07.0 for the numeric and PDF replays. The optional weather path contacts Open-Meteo and is time-bounded.

```bash
bash adjudication/replay.sh "$raw_dir" "$zenodo_dir" "$fresh_dir" "$agy_python"
```

The replay assembles scratch copies and never runs Claude's writers against the original worktree. The V3a checksum audit masks numeric held-out values before descriptive energy summaries. V3b and V5 receive a blinded raw series with presence and duplicate equality preserved. The independent simulation uses held-out presence and date support, synthetic outcomes and published weather covariates. Its Python process never builds a numeric held-out energy target. The held-out winter remains reserved.
