# SE-3: Interface Control Documents (ICD-01 to ICD-06)

**Branch:** `systems-engineering-v1`  
**Purpose:** Define exact data contracts, units, timezones, join keys, missingness semantics, and known defects across all six boundaries entering or leaving J&K electricity distribution.

---

## `ICD-01`: Upstream Supply, Dispatch & Procurement ↔ Distribution Periphery
- **Custodians:** `JKPTCL` / `SLDC J&K` / `JKPCL` / `NRLDC` (Grid-India) ↔ `KPDCL` & `JPDCL`
- **Minimum fields:** `timestamp_ist` (15-min or hourly, explicit UTC+05:30), `area_boundary` (`KPDCL` vs `JPDCL` vs `JK+Ladakh` — never mix!), `scheduled_drawal_mw`, `actual_drawal_mw`, `local_hydro_mw`, `available_cap_mw`, `curtailment_flag`, `curtailment_type` (`scheduled`, `emergency`, `fault`), `energy_purchased_mu`, `bus_bar_cost_inr_kwh`, `trade_open_access_mu`.
- **Known defects / gaps:** `jksldc.org` & `jkptcl.jk.gov.in` failed DNS (`2026-12-30`). Hunt & Bloomfield Zenodo `v1.0` combines **J&K + Ladakh**, has `55` duplicate / `236` missing / `7` conflicting daily dates (`D05`). CEA `ORDENA` `400 MW` peak diff lacks verified coincidence (`D04`).

## `ICD-02`: Operational Telemetry, AMI & NFMS ↔ Distribution Operations
- **Custodians:** Bemina SCADA/IT Circle (`KPDCL`), Jammu SCADA Cell (`JPDCL`), AMISP vendors, `REC/RECPDCL` (`NFMS`)
- **Minimum fields:** `effective_from_utc`, `effective_to_utc`, `substation_id`, `feeder_id`, `dt_site_id`, `meter_id`, `meter_lifecycle_state` (`sanctioned|installed|commissioned|communicating|retrievable`), `phase` (`R|Y|B|3ph`), `v_phase_v`, `i_phase_a`, `p_kw`, `q_kvar`, `s_kva`, `kwh_interval`, `last_gasp_flag`, `quality_flag` (`ok|zero_power|comms_loss|estimated|corrupt`).
- **Known defects / gaps:** `p.61` stale prose (`315` AMR / `400` SCADA-RT-DAS / `>250k` smart meters copied across FY24-25 & FY25-26 despite Table 12 showing `377k → 683k`!); Oct 2025 audit flags *"very few DT meters are functional"*; no open API or historical archive verified (`D07`, `D11`).

## `ICD-03`: Asset Registry, GIS & Repair Workshops ↔ Reliability & Spares
- **Custodians:** Central Workshop Pampore (`KPDCL`), Jammu Workshop (`JPDCL`), Divisional Stores & GIS cells
- **Minimum fields:** `serial_id_pseudo` (tracks asset across moves/rewinds — **distinct from `dt_site_id`!**), `kva_rating`, `hv_lv_kv`, `vector_group`, `cooling_type`, `bee_star_rating`, `rated_no_load_loss_w`, `rated_load_loss_w`, `commission_date`, `state` (`in_service|failed_pending|in_workshop|buffer|condemned`), `event_id`, `parent_event_id` (deduplicates repeat tickets), `cause_code`, `cause_evidence_type` (`test_log|protection_trip|visual|default_unverified`), `repair_cost_inr`, `energized_restore_ts`.
- **Known defects / gaps:** Public corpus has **0** serial-level records, **0** verified cause codes (`CAG 2011` gives historical `60.48%` admin-assigned overload only, `D06`), and conflicting fleet counts (`49,935` vs `49,008` in Winter Handbook; `16,383` vs `26,365` metered DTs in FY25-26 audit, `D07`).

## `ICD-04`: Consumer Billing, Collections & Subsidy Ledger ↔ Regulatory Accounts
- **Custodians:** KPDCL & JPDCL Finance/Billing Wings, ERP/AMISP, UT Finance Dept
- **Minimum fields:** `fiscal_year`, `period_type` (`monthly|quarterly|annual`), `revision_status` (`forecasted|unverified_draft|signed|restated`), `circle_id`, `division_id`, `consumer_category`, `metering_regime` (`metered|prepaid|unmetered_flat`), `billed_mu`, `revenue_billed_inr_cr` (`E`), `subsidy_booked_inr_cr`, `subsidy_received_inr_cr` (incl. arrears flag!), `opening_debtors_inr_cr` (`G`), `closing_debtors_inr_cr` (`H`), `write_offs_inr_cr` (`ii`), `atc_printed_pct`, `atc_effective_rule`, `atc_filing_rule`.
- **Known defects / gaps:** Internal FY25-26 contradictions (`T22` vs `T23`, `T25` vs `T38`, `Q4 p.3 (FORECASTED)`), `D01`–`D02` cap-rule ambiguity, `D03` imputed `0%/5%/98.68%` voltage-wise losses.

## `ICD-05`: Climate, Weather & Behind-the-Meter Context ↔ Load & Thermal Models
- **Custodians:** `IMD` stations, Copernicus `ERA5-Land` (`0.1°` hourly), household/commercial surveys (`IUST`/academic)
- **Minimum fields:** `timestamp_utc`, `lat`, `lon`, `elevation_m`, `t_ambient_c`, `t_dewpoint_c`, `wind_ms`, `snow_ice_flag`, `heating_appliance_share` (survey-only), `backup_fuel_kwh_est` (DG/inverter/LPG/wood/kangri).
- **Known defects / gaps:** Gridded `ERA5-Land` can miss Kashmir valley temperature inversions and micro-elevation differences; **no empirical Kashmir DG/inverter backup MU survey exists** (`GAP-BACKUP-GEN`).

## `ICD-06`: Regulatory & National Reporting ↔ Statutory Exports
- **Custodians:** `JERC J&K & Ladakh`, `CEA`, `BEE`, `MoP / PFC / REC`, `sansad.in`
- **Minimum fields:** `instrument_id`, `issue_date`, `effective_from_date`, `supersedes_id`, `metric_definition_hash`, `customer_denominator` (mandatory for Schedule II SAIFI/SAIDI!), `excluded_events_rule`, `source_submission_sha256`.
- **Known defects / gaps:**
  - `JERC 2023` (`376.pdf`) supersedes `2015` template (`96 h` remote DT, `6/12/24 h` temp restoration, Schedule III manual comp vs `₹150/day`); Oct 2026 amendment operative text pending full verification (`D08`).
  - `JPDCL` Oct 2026 SAIFI/SAIDI reports fit exact integer customer-weighted multipliers on `1,301/1,301` nonzero rows (`1.0×` to `5,792.0×`, `D08`).
  - `JPDCL` FY22-23/23-24 audits & FY24-25 tariff order return HTTP `404` (`D11`).
  - `MoP RS Q.4148` (`30.03.2026`) disagrees with both KPDCL FY24-25 (`38.47%` vs `33.65%`) **and** JPDCL FY21-22 (`49.81%` vs `43.26%`, not explained by cap, `D02`).
