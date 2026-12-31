# E1 weather-source verification follow-up

**The published temperature series is reproducible as an equal-point average on the native 0.25° ERA5 grid over the legacy combined J&K–Ladakh boundary, aggregated on UTC days.** The reconstruction resolves the weather-side clock and mask question for the tested periods. E1 remains stopped. The electricity reporting window and continuity of its reporting geography still require evidence. This follow-up adds evidence to F15, A2, and gates G-E1-03–05 without editing the original M0 adjudication or its protocol. [Original findings](FINDINGS.md) · [Weather results](results/weather-followup.json)

## Independent reconstruction

Open-Meteo still timed out. An independently hosted public ERA5 mirror on AWS supplied hourly 2 m temperatures from Icechunk snapshot `VKGPX45BPEQJMVZZXZEG`. The mirror consists of Copernicus ERA5 reanalysis served by Earthmover and was accessed on 31 December 2026 under CC BY 4.0. The script checks the Zenodo file digest and the four geometry-file digests. All comparisons use the same published days in each month. [Public ERA5 registry](https://registry.opendata.aws/earthmover-era5/) · [ERA5 source](https://doi.org/10.24381/cds.adbb2d47) · [Published weather release](https://zenodo.org/records/14983362)

1. Replicate Claude’s 42-point, latitude-weighted 0.50° calculation over the legacy GADM 3.6 mask. Compare it with a 0.50° equal-point average, the two alternative UT geometries and aggregation on either UTC or IST days. Hourly data are treated as piecewise constant for the IST comparison, so each half-hour boundary contributes half an hourly bin. The clock comparison uses RMSE of the reconstructed daily series, not an average of offset-specific residual spreads.
2. Evaluate the 167 centers of the native 0.25° grid inside the same legacy geometry. The cosine-latitude result retained a small systematic warm bias. Adding an equal-point version after that diagnostic removed the bias almost completely. The native equal-point reconstruction matches all original and both new test months. November 2019 was added as a separate check near the administrative transition, after the candidate mask and averaging rule were selected from the first six windows. [Machine-readable comparison](results/weather-followup.json)

| Month | Native equal-point UTC RMSE (K) | Native equal-point IST RMSE (K) |
| --- | ---: | ---: |
| January 2014 | 0.00004 | 0.87267 |
| February 2018 | 0.00004 | 0.76690 |
| November 2019 | 0.00003 | 0.75359 |
| January 2020 | 0.00004 | 0.76627 |
| January 2022 | 0.00004 | 0.73854 |
| July 2022 | 0.00014 | 0.16272 |
| February 2023 | 0.00004 | 0.77144 |

In January 2022, the 0.50° area-weighted reconstruction had a UTC RMSE of 0.07359 K. The 0.25° area-weighted version reduced it to 0.03363 K. Equal weighting at 0.25° reduced it to 0.00004 K. This confirms Claude’s objection to the population-weighted label in the sampled windows and refines the coarse-grid explanation. The broader paper workflow and the physical interpretation of the temperature series remain separate questions.

## Electricity reporting boundary

The revised CEA monthly reports label October 2019 “Jammu & Kashmir” and November 2019 “UT of Jammu & Kashmir and Ladakh.” The checksum-pinned raw Hunt file contains 30 unique usable November days totaling **1,185.8 MU**, which rounds to the revised CEA November total of **1,186 MU**. October contains 30 usable days totaling **1,184.9 MU**, with 22 October absent, so that subtotal cannot be compared to the revised full-month figure of **1,237 MU**. The November check materially corroborates the combined scope on that side of the transition. A rounded monthly match cannot validate day cutovers, daily scope, or continuity across the transition. The source observations here are CEA’s monthly tables, not the underlying dated daily Grid-India reports. [CEA October 2019 revised, energy table](https://www.cea.nic.in/api/dashboardReports/download-pdf/en/3f8381a9-25e8-44f7-aa69-38487e036a42#page=2) · [CEA November 2019 revised, energy table](https://www.cea.nic.in/api/dashboardReports/view-pdf/en/e310871b-e03c-4f1d-8e93-361cfbd7ff8e#page=38)

**Disposition.** G-E1-03 passes for identifying the weather day as UTC and remains open for temporal alignment with the electrical day. G-E1-04 now has a documented, empirically identified combined-area proxy in the sampled windows. Adequacy for a particular forecasting workflow is a separate empirical question. G-E1-05 gains independent monthly corroboration for November and remains open for daily continuity across October. Treat the published temperature as a combined-area external predictor in any proposed revision. Reserve a population-weighted, operating-day series for hypotheses about exposure where the weighting and aggregation are justified. No model was fitted and no reserved winter outcome entered these checks.

## Reproduce

Use the pinned release file, plus `gadm36_IND_1.shp`, `gadm36_IND_1.dbf`, `india_states_fixed.shp` and `india_states_fixed.dbf` from the authors’ `notebooks/other-files` directory at the revision below. The command uses anonymous reads from the public snapshot and installs its readers in the isolated runner environment. It requires no departmental data. [Pinned geometry directory](https://github.com/kieranmrhunt/india-renewable/tree/888794c99937af0b338ebb5021207c4e326257fd/notebooks/other-files)

```bash
uv run --no-project --python 3.13 \
  --with icechunk==2.6.1 --with xarray==2026.12.0 --with zarr==3.5.0 \
  --with numpy==2.6.0 --with pyshp==3.2.1 \
  --with 'numcodecs[pcodec]==0.18.0' --with pcodec==1.1.0 \
  python adjudication/weather_followup.py "$weather_csv" "$geometry_dir"
```

For the electricity check, select each month in the raw release, collapse equal duplicates by date and sum only dates with exactly one distinct usable value, then compare with each printed monthly scope and period. No missing October value is imputed.
