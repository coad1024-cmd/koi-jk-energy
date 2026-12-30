# Institutions, Departmental Systems, and People Map: J&K Electricity Sector

**Date:** 2026-12-30  
**Branch:** `investigation-v2`  
**Contact Policy:** All individuals and institutions below are drawn from **public official records, institutional faculty pages, peer-reviewed author affiliations, or published news**. **No one has been contacted.**

---

## 1. Physical, Institutional & Economic Architecture

```mermaid
flowchart TD
    CGS["Central Generating Stations / ISTS Imports (85-90% of winter need)"] --> JKPTCL["JKPTCL (STU) & SLDC J&K (Grid Dispatch)"]
    JKPDCL["JKPDCL / JKSPDC (Local Hydro - drops sharply in winter)"] --> JKPTCL
    JKPCL["JKPCL (Bulk Power Trading / Holding)"] -.->|Power Purchase Contracts| KPDCL["KPDCL (Kashmir DISCOM: 6 circles, 19 divisions, ~48.7k-49.9k DTs)"]
    JKPCL -.->|Power Purchase Contracts| JPDCL["JPDCL (Jammu DISCOM: summer-peaking comparator)"]
    JKPTCL --> KPDCL
    JKPTCL --> JPDCL
    JERC["JERC J&K & Ladakh (Tariffs, ARR, SoP 2015)"] -.->|Regulates| KPDCL
    JERC -.->|Regulates| JPDCL
    MOP["MoP / CEA / BEE / PFC-REC (RDSS, AT&C rules, Audit norms)"] -.->|Funding & Compliance| KPDCL
    MOP -.->|Funding & Compliance| JPDCL
    GOVJK["UT Govt Subsidy & Grants (58.1% of KPDCL FY25-26 revenue)"] -->|Budget Support| KPDCL
    KPDCL --> END_K["Kashmir Consumers (12.95L connections; ~38.9% LT unmetered)"]
    JPDCL --> END_J["Jammu Consumers"]
```

---

## 2. Core Institutions & Regulatory / Utility Roles

| Entity | Tier | Role in J&K Electricity System | Public Portal Status (checked 2026-12-30) | Key Verified Artifact / Metric |
|---|---|---|---|---|
| **KPDCL** | UT DISCOM | Kashmir distribution, billing, DT maintenance, Central Workshop Pampore | `kpdcl.jk.gov.in` (live) | FY 2025–26 audit (`48,716` DTs, `₹1,170.02 cr` subsidy); Winter Handbook (`49,935` / `49,008` DTs, `1,096` buffer, `824` backlog) |
| **JPDCL** | UT DISCOM | Jammu distribution (summer-peaking comparator) | `jpdcl.jk.gov.in` (live; 3 PDFs HTTP `404`) | FY 2021–22 audit; Oct 2026 SAIFI/SAIDI (unnormalized defect) |
| **JKPTCL / SLDC J&K** | UT STU / System Operator | Intra-state transmission, real-time scheduling/curtailment | `jkptcl.jk.gov.in` & `jksldc.org` **DNS failed** (`2026-12-30`) | Key source needed for hourly unrestricted MW & curtailment logs |
| **JKPCL** | UT Holding/Trading | Bulk power procurement & allocation to KPDCL/JPDCL | Not directly acquired | Drives power purchase cost (`₹4.59/kWh` bus-bar FY 2026–27) |
| **JKPDCL / JKSPDC** | UT GenCo | Local run-of-river hydro generation (seasonal winter dip) | Not directly acquired | Context for winter import dependence |
| **JERC J&K & Ladakh** | Regulator | ARR/tariff orders, SoP 2015 enforcement (`24/48/60h`, `₹150/day`, `≥95%`) | `jercjkl.nic.in` (DNS intermittent; FY25-26 fetched via JPDCL mirror) | FY 2026–27 Tariff Order (`₹1,779.99 cr` KPDCL gap; `₹1,142.85 cr` JPDCL gap) |
| **CEA (MoP)** | National Technical | AT&C methodology, Resource Adequacy, DT benchmark | `cea.nic.in` (live; circular PDF fetched) | Circular `30.06.2023` (uncapped AT&C); FY 2020–21 DT rates (`27.14%` / `26.00%`) |
| **BEE (MoP)** | National Efficiency | Statutory DISCOM energy audit & accounting formats | `beeindia.gov.in` (live; 2026 Gazette PDF fetched) | Nov 30, 2026 Gazette Notification superseding 2021 regs |
| **MoP / PFC / REC** | National Finance & Schemes | RDSS (`₹5,034 Cr` loss reduction + `₹1,064 Cr` smart meters for J&K) | `sansad.in` (live; RS Q.4148 fetched) | Sunset `31.03.2028`; RS Q.4148 vs KPDCL AT&C discrepancy |

---

## 3. Deployed & Under-Deployment Departmental IT/OT Systems

| System | Utility / Location | Vendor / Scheme | Verified Status | Public Data Accessibility |
|---|---|---|---|---|
| **Srinagar SCADA/DMS** | KPDCL, Bemina, Srinagar | **GE T&D India Ltd.** / R-APDRP Part-A (`₹79.26 cr`, incl. 5-yr O&M) | Launched **28 Dec 2019** (18-mo target); Bemina Data Centre **ISO/IEC 27001 certified Oct 2024** covering SCADA, smart metering, Call Centre, Bill Sahuliyat, Performance Portals | **Closed / internal**; live feeder coverage % not published (`GAP-SCADA-OPERATIONAL-COVERAGE`) |
| **Jammu SCADA/DMS** | JPDCL, Jammu | **GE T&D India Ltd.** / R-APDRP Part-A (~`₹93.73 cr`) | LOA late 2019; delayed by COVID, cyber incidents, substation scope revisions; integration with AMI/OMS noted in tenders | **Closed / internal**; completion % unpublished |
| **Smart Metering / AMI (AMISP)** | KPDCL & JPDCL | RDSS + prior schemes (`₹1,064 Cr` sanctioned under RDSS) | **RS Q.4148 (`30.03.2026`):** `13.39L` installed across schemes (`6.8L` RDSS). **Press LS reply (`30.11.2026`):** `12,84,310` installed (`12,38,168` consumer incl. `10,37,244` prepaid, `44,664` DT, `1,478` feeder) | **Closed / MDAS/HES internal**; KPDCL FY 2025–26 audit flags *"very few DT meters are functional"* |
| **BillSahuliyat / BillSahuliyat+** | KPDCL consumer portal/app | UT / KPDCL IT | Operational; covered under Bemina ISO/IEC 27001 scope | Consumer-account only; no open aggregate API |
| **Bill Suvidha** | JPDCL consumer app | UT / JPDCL IT | Operational | Consumer-account only |
| **JK Samadhan** | UT grievance portal | UT e-Governance | Operational (utility complaints) | No open anonymized outage CSV |
| **Central Workshop Pampore** | KPDCL (DT repair hub) | Departmental | Active; repairs damaged DTs (`824` backlog across workshops as of `01.11.2026`) | Paper/ERP internal; no public failure-cause register |

---

## 4. Publicly Identified Academic Researchers & Technical Roles

### 4.1 National Institute of Technology (NIT) Srinagar
| Researcher | Public Affiliation / Role | Verified Research Relevance |
|---|---|---|
| **Nasir Ul Islam Wani** | NIT Srinagar | Lead author, *IEEE TDEI* (2026, `10.1109/tdei.2026.3757810`): GRA-AHP-ANN cold-climate Health Index on 730 KPDCL+HPSEB power transformers |
| **Dr. Neeraj Gupta** | NIT Srinagar | Co-author, *IEEE TDEI* (2026) cold-climate transformer Health Index |
| **Prof. Aijaz Ahmad** | NIT Srinagar (EE) | Power systems & distribution engineering |
| **Prof. Mairaj ud-din Mufti** | NIT Srinagar (EE) | Power system dynamics, hydro & control |
| **Prof. Shamim Ahmad Lone** | NIT Srinagar (EE) | Electrical machines, power quality & systems |
| **Prof. Mohammad Abid Bazaz** | NIT Srinagar (EE) | Modelling, control & power electronics |
| **Dr. Asadur Rahman** | NIT Srinagar (EE) | Power system operation & renewable integration |
| **Dr. Farhad Ilahi Bakhsh** | NIT Srinagar (EE) | Power electronics & renewable energy systems |
| **Dr. Sheikh Javed Iqbal** | NIT Srinagar (EE) | Power systems & control |

### 4.2 Indian Institute of Technology (IIT) Jammu
| Researcher | Public Affiliation / Role | Verified Research Relevance |
|---|---|---|
| **Dr. Priyanka Mishra** | Assistant Professor, EE | Power system relaying/protection; high-permeability core transformer inrush detection & distribution relaying |
| **Dr. Arun Kumar Verma** | Associate Professor, EE | Power electronics, smart grids, EV charging & renewable integration |
| **Dr. Anup Shukla** | Associate Professor & Dean, EE | Power system operation/planning, uncertainty, microgrids; explicitly lists **KPDCL & JPDCL** as target stakeholders |
| **Dr. Badri Narayan Subudhi** | IIT Jammu | Signal/image analysis & AI (potential diagnostic/thermal-imaging collaborator) |

### 4.3 Islamic University of Science and Technology (IUST), Awantipora & External Collaborators
| Researcher | Public Affiliation / Role | Verified Research Relevance |
|---|---|---|
| **Dr. Ahmed Sharique Anees** | IUST Kashmir | Lead author, *e-Prime* (2024, `10.1016/j.prime.2024.100872`): Kashmir space heating & window retrofits |
| **Dr. Zahoor Ahmad Ganie** | IUST Kashmir | Co-author, *e-Prime* (2024) |
| **Dr. Rayes Ahmad Lone** | IUST Kashmir | Co-author, *e-Prime* (2024) |
| **Dr. Salman Ahmad** | IUST Kashmir | Co-author, *e-Prime* (2024) |
| **Dr. Mubashar Yaqoob Zargar** | IUST Kashmir | Electrical engineering / power systems |
| **Dr. Chilaka Ranga / Aluri Aiswarya** | NIT Raipur | Co-authors on the KPDCL/HPSEB power transformer HI paper (`10.1109/tdei.2026.3757810`) |

### 4.4 Key Departmental Engineering Roles (Role-Level, No Unverified Names)
- **Chief Engineer (Distribution), KPDCL** — note public press attribution in Dec 2024 names *Aaquib Waheed Deva* (`press_kashmirlife_dt50_winter`); verify current incumbent before any approved outreach.
- **Executive Engineer, Central Workshop Pampore (KPDCL)** — DT failure, rewinding, oil/repair cost ledgers.
- **IT / SCADA Circle Head (Bemina, Srinagar)** & **JPDCL SCADA Cell (Jammu)** — operational feeder telemetry, AMI/MDM integration, ISO 27001 boundaries.
- **Designated Energy Manager / Energy Audit Nodal Officer (KPDCL & JPDCL)** — statutory BEE 2026 quarterly/annual submissions and reconciliation of FY 2025–26 audit anomalies.
- **System Operator / Chief Engineer, SLDC J&K (JKPTCL)** — 15-min/hourly schedule vs actual drawal & curtailment logs.
