# Existing Departmental Technological Architecture (As-Is Baseline)

**Branch:** `m0-capability-assessment-agy`  
**Scope:** As-is documented institutional, physical, OT/telemetry, IT/commercial, and statutory reporting architecture across **KPDCL**, **JPDCL**, **JKPTCL/SLDC**, **JKPCL**, **JERC**, and national interfaces (**CEA / MoP / BEE / REC / NFMS**).  
**Zero Replacement Design Rule:** This document depicts **only as-is documented systems and verified/unverified interfaces** from [`01_departmental_capability_matrix.md`](01_departmental_capability_matrix.md). It introduces **zero** proposed replacement platforms, target architectures, or new hardware/software procurement prescriptions.  
**Boundary & Interface Anchors:** [`M0-1`](../m0_baseline/00_system_and_quantity_dictionary.md) (`SE-0` vs `E1` boundary and four-quantity separation) and [`SE-3`](../systems_engineering/03_interface_control_documents.md) (`ICD-01`–`ICD-06`).

---

## 1. As-Is Technological & Data-Flow Architecture

**Legend:**  
- **Solid arrows (`-->`)** = Verified active or documented operational/reporting interfaces.  
- **Dashed arrows (`-.->`)** = Proposed, partial, unverified, stale-claimed, manual/paper-only, or broken/blocked interfaces (`D01`–`D12`, `LKP-01`–`LKP-05`).

```mermaid
flowchart TB
    subgraph MACRO["E1 External Macro Proxy Box (Combined J&K + Ladakh — NOT SE-0 DISCOM Boundary)"]
        GI["Grid-India / POSOCO Daily Archive<br/>(daily_energy_met_MU, J&K + Ladakh, D05)"]
        WX["ERA5-Land / IMD Weather<br/>(0.1 deg Gridded Proxy, ICD-05)"]
        CEARA["CEA Planning Models<br/>ORDENA (Gen RA) & PSS/E (132 kV+ Tx)"]
        WX -.->|"External academic hindcast only<br/>(Hunt 2025/2026, D05)"| GI
    end

    subgraph UP["Upstream Generation, Transmission & Regulatory Boundary (ICD-01, ICD-06)"]
        GEN["ISTS Imports & JKPDCL Hydro<br/>(Winter Hydro Dip)"]
        JKPTCL["JKPTCL (STU) & SLDC J&K<br/>(jksldc.org / jkptcl.jk.gov.in DNS FAIL, LKP-05)"]
        JKPCL["JKPCL Bulk Procurement<br/>(PPAs, Merit Order, FPPCA)"]
        JERC["JERC J&K & Ladakh<br/>(MYT/ARR Orders, SoP 2023 & Oct 2026)"]
        NAT["MoP / CEA / BEE / REC / NFMS<br/>(RDSS, AT&C Rules, BEE Audits, NFMS Centre)"]
    end

    subgraph KPDCL_SYS["KPDCL Internal Distribution System (SE-0 Kashmir)"]
        K_GRID["Physical Grid: 353 Receiving Stns (33/11 kV),<br/>1,291 Feeders, ~48.7k-49.9k DTs, 12.95L-13.53L Consumers<br/>(+23 Off-Grid HSD DG Sets in Gurez/Tulail)"]
        K_LOG["Manual Substation Hourly Logbooks<br/>(Oil/Winding Temp & Load, Paper) +<br/>Central Workshop Pampore & Buffer Ledgers"]
        K_SCADA["Bemina SCADA / RT-DAS / MDAS Data Centre<br/>(ISO/IEC 27001:2022; GE R-APDRP; 85 AMR SS;<br/>400 SCADA/315 AMR stale prose p.61/p.63)"]
        K_AMI["AMISP HES/MDM (Lots A/B/C: Anvil, Techno, RDSS)<br/>684,046 Total / 683,046 LT Consumer Smart Meters (T11) vs<br/>16,383 DT Meters ('very few functional', p.27)"]
        K_UBS["Unified Billing System (UBS) / Cloud RMS<br/>& BillSahuliyat+ / 1912 Call Centre / JK Samadhan<br/>(ToD Design Stage; 38.9% Consumers Unmetered; eNIT-05 Middleware)"]
        K_AUD["BEE Audit Excel Annexures & PDFs<br/>(A-Z Energy Engineers: T22/T23/T25/T38 & Annex XII Defects)"]

        K_GRID -->|"Manual hourly readings (p.27)"| K_LOG
        K_GRID -->|"8 visited SS verified; 85 SS AMR"| K_SCADA
        K_GRID -->|"Consumer AMI subset (~250k-684k)"| K_AMI
        K_GRID -.->|"DT meters mostly non-functional (p.27);<br/>11 kV NFMS & RDSS SCADA proposed"| K_AMI
        K_AMI -->|"Billed consumer intervals"| K_UBS
        K_AMI -.->|"DT-to-feeder/consumer topology<br/>& last-gasp OMS join unverified"| K_SCADA
        K_SCADA -.->|"Live feeder % & post-O&M DMS status Unknown;<br/>eNIT-05 Middleware in tender (LKP-02)"| K_UBS
        K_LOG -.->|"No serial_id digital join to GIS/SCADA (D06)"| K_AUD
        K_UBS -->|"Billed/collection totals (excl. 38.9% unmetered)"| K_AUD
        K_SCADA -.->|"Stale copy-paste prose p.61/p.63 (D07)"| K_AUD
    end

    subgraph JPDCL_SYS["JPDCL Internal Distribution System (SE-0 Jammu)"]
        J_GRID["Physical Grid: ~41,526+ DTs,<br/>~10.79L-11.52L Consumers + Jammu Workshop"]
        J_SCADA["B.R. Ambedkar Chowk SCADA / DMS<br/>(54 Receiving Stns 'being integrated', tcil p.142)"]
        J_AMI["Landis+Gyr HES & Oracle Utilities MDM<br/>(Lots A/B/C: 288k+ ongoing / 3.57L PMDP + 7.21L RDSS)"]
        J_UBS["Oracle Utilities UBS / Cloud RMS & Bill Suvidha<br/>+ Cloud ERP (ERPSI Appointed, tcil RFP, ₹27.61 Cr)"]
        J_REP["Monthly Feeder SAIFI/SAIDI PDFs<br/>(1,301/1,301 unnormalized multiplier defect, D08)<br/>& BEE Audits (FY22-24 404, D11)"]

        J_GRID -.->|"54 SS SCADA/DMS integration status Unknown"| J_SCADA
        J_GRID -.->|"PMDP/RDSS smart meter subset (Installed; commissioning Unknown)"| J_AMI
        J_AMI -.->|"Oracle MDM -> UBS integration ongoing (Unknown)"| J_UBS
        J_SCADA -.->|"OMS / FPI / sectionizer loop unverified"| J_UBS
        J_GRID -->|"Feeder outage totals"| J_REP
        J_UBS -.->|"ERP MTBF/MTTR/asset modules uncommissioned"| J_REP
    end

    GEN -->|"Actual & scheduled supply"| JKPTCL
    JKPCL -.->|"Bulk PPA & cost allocation<br/>(JERC notes DISCOM mismatch p.33)"| KPDCL_SYS
    JKPCL -.->|"Bulk PPA & cost allocation"| JPDCL_SYS
    JKPTCL -->|"33/11 kV Periphery Drawal"| K_GRID
    JKPTCL -->|"33/11 kV Periphery Drawal"| J_GRID
    JKPTCL -->|"SLDC hourly inputs"| CEARA
    JKPTCL -.->|"Hourly unrestricted MW & curtailment logs<br/>UNAVAILABLE (DNS FAIL, D04/D11)"| K_AUD
    K_AUD -->|"Annual/Quarterly PDFs (D01-D03)"| JERC
    J_REP -->|"ARR/Tariff & Oct 2026 SAIFI/SAIDI (D08)"| JERC
    K_AUD -->|"AT&C & RDSS filings (D01-D02)"| NAT
    J_REP -.->|"FY22-24 JPDCL audits HTTP 404 (D11)"| NAT
    K_AMI -.->|"11 kV Feeder NFMS onboarding proposed (p.63)"| NAT
    MACRO -.->|"Boundary mismatch: E1 != KPDCL/JPDCL (M0-1)"| KPDCL_SYS
```

---

## 2. Boundary & Interface Control Mapping (`ICD-01`–`ICD-06`, `M0-1`, `D01`–`D12`)

| Interface Link | `ICD` Ref | `M0-1` Quantity Handled | Verified / Unverified State | Governing `D01`–`D12` & Structural Join Defects |
|---|---|---|---|---|
| **1. `E1` Macro Proxy (`GI`, `WX`, `CEARA`) $\not\leftrightarrow$ `KPDCL` / `JPDCL` (`SE-0`)** | `ICD-01`, `ICD-05` | `Electricity Supplied` ($E^s_i$, MU/day) & `Network / Supply Capacity` ($A$) | **External / Non-Interchangeable** (`-.->`) | Combined **J&K + Ladakh** boundary cannot be equated with KPDCL or JPDCL distribution loads (`M0-1`, `ERR-E1-04`). Hunt Zenodo CSV has `55` duplicate / `236` missing / `7` conflicting dates and `r²` artifact discrepancy (`D05`). |
| **2. `JKPTCL / SLDC J&K` $\to$ `KPDCL` / `JPDCL` Periphery & Curtailment** | `ICD-01` | `Electricity Supplied` ($P^s$), `Network Capacity` ($A$), `Unmet Demand` ($U$), `de_energized` | **Blocked / Unverified** (`-.->`) | `jksldc.org`, `jkptcl.jk.gov.in`, and `jkpcl.jk.gov.in` all failed DNS (`2026-12-30` & `LKP-05` `2026-12-31`); KPDCL *Curtailment Schedule* page is empty (`LKP-01`). Leaves **zero** public hourly unrestricted MW ($D(t)$) or scheduled/unscheduled curtailment logs (`D04`, `GAP-UNRESTRICTED-MW`). |
| **3. `JKPCL` $\to$ `KPDCL` / `JPDCL` Bulk Procurement** | `ICD-01`, `ICD-06` | `Electricity Supplied` (MU) & Financial Cost (`₹/kWh`) | **Active with Reconciliation Mismatch** (`-.->`) | Active PPA/FPPCA allocation, but JERC FY 2026–27 Order (`p.33`) records power-purchase cost mismatches between JKPCL and DISCOM petitions and directs formal RA & PPA compliance filings (`pp.278–279`). |
| **4. Physical Grid $\to$ `Bemina` / `Jammu` SCADA & RT-DAS** | `ICD-02` | `Electricity Supplied` ($P^s$), `Auxiliary Observation State` | **Partial / Stale-Claimed** (`-->` 85 SS AMR; `-.->` SCADA/DMS) | `8` visited substations verified on AMR out of `85` (`p.27`), and Bemina DC holds ISO 27001:2022; however `400` SCADA/RT-DAS & `315` AMR counts repeat verbatim (`p.61/p.63`, `D07`), KPDCL dashboards return `"No Content Found"` (`LKP-01`), and Jammu `54`-station DMS integration remains unverified (`D08`, `D11`). |
| **5. Physical Grid $\to$ `AMISP HES/MDM` $\to$ `UBS / Cloud RMS`** | `ICD-02`, `ICD-04` | `Electricity Supplied`, `billed_energy` ($E^{\text{sold}}$), `telemetry_loss` | **Split State:** KPDCL Consumer Billing Active (`-->`); JPDCL AMI Integration & DT/NFMS Unverified/Proposed (`-.->`) | Consumer AMI feeds UBS/RMS in KPDCL (`684,046` total / `683,046` LT consumer smart meters, `Table 11`, `p.275`), while `38.9%` of KPDCL consumers (`503,348 / 1,294,733`, all LT unmetered; `39.55%` of LT) remain unmetered. JPDCL AMI/Oracle MDM integration (`288,052+`) commissioning is `Unknown` (`CAP-A1.3-02`), DT meters are *"mostly non-functional"* (`p.27`, `D07`), `11 kV` NFMS onboarding is proposed (`p.63`), and ToD billing in UBS is still in design (`p.286` §8.22). |
| **6. `Substation Logbooks` & `Workshops` $\to$ `GIS` / `SCADA` / `Audits`** | `ICD-03` | `N/A (Asset/Financial/Governance)`, `Auxiliary Observation State` | **Disconnected / Manual** (`-.->`) | Substation hourly oil/winding logs are paper-only (`p.27`). Pampore & Jammu workshops track `1,096` buffer / `824` backlog snapshots (`49,935` vs `49,008` mismatch, `D07`) with **zero verified `serial_id` $\leftrightarrow$ `dt_site_id` $\leftrightarrow$ `meter_id` join** (`D06`, `D09`). JPDCL Cloud ERP (`ERPSI`) and KPDCL Middleware (`e-NIT 05 of 2026`) are not yet commissioned. |
| **7. `KPDCL` / `JPDCL` Statutory Reporting $\to$ `JERC` / `MoP` / `BEE`** | `ICD-04`, `ICD-06` | `billed_energy`, `Electricity Supplied`, `de_energized` | **Active with Severe Integrity Defects** (`-->` / `-.->`) | KPDCL FY 2025–26 audit exhibits `T22/T23`, `T25/T38`, `Mar-26`, `Annex XII` (`26,365` vs `16,383`), and imputed `0%/5%/98.68%` voltage-loss errors (`D03`, `D07`). JPDCL Oct 2026 SAIFI/SAIDI PDF exhibits unnormalized integer multipliers (`1,301/1,301` rows, `D08`), and JPDCL FY 2022–24 audits return HTTP `404` (`D11`). Parliamentary vs audited AT&C discrepancies (`D01`, `D02`) remain unreconciled. |

---

## 3. Summary Architectural Diagnosis (As-Is Constraints)

1. **Commercial-First Islands, Reliability-Blind Silos:** The most mature active digital pipeline runs from KPDCL consumer smart/prepaid meters through AMISP HES/MDM into **Oracle Utilities UBS / Cloud RMS** for revenue billing (`CAP-A1.3-01`, `CAP-A1.3-05`), whereas JPDCL's Landis+Gyr HES $\to$ Oracle MDM $\to$ UBS commissioning status remains `Unknown` (`CAP-A1.3-02`). Asset-health, DT loading, substation thermal logs, workshop repair queues, and outage-duration telemetry operate on disconnected paper/spreadsheet workflows or unverified/uncommissioned OT islands.
2. **Broken Key Joins Across `ICD-02` $\leftrightarrow$ `ICD-03` $\leftrightarrow$ `ICD-04`:** Even where telemetry exists (`85` AMR substations, `684k` KPDCL consumer smart meters, `1,291` 11 kV feeders), there is **no verified end-to-end digital join** linking `substation_id` $\to$ `feeder_id` $\to$ `dt_site_id` $\to$ `serial_id` $\to$ `consumer_id` $\to$ `outage_event_id`.
3. **Observational Blindness at the Winter Peak Boundary:** Because SLDC hourly drawal and curtailment logs are inaccessible (`LKP-05`) and DT meters are largely non-functional (`p.27`), the administration cannot currently separate **electricity supplied** ($P^s$), **network capacity** ($A$), **unmet demand** ($U$), **cold-load rebound**, and **latent consumer demand** ($D$) at feeder or DT resolution (`M0-1`).
