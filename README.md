<picture>
  <source media="(max-width: 640px)" srcset="assets/banner-mobile.jpg">
  <img src="assets/banner-framed.svg" alt="Dayanand P C — One more why beneath the obvious. Analytics · Operations · Supply Chain." width="100%">
</picture>

<p align="center">
  <a href="#ongoing-work">Ongoing</a> &nbsp;&middot;&nbsp;
  <a href="#selected-work">Work</a> &nbsp;&middot;&nbsp;
  <a href="#toolkit">Toolkit</a> &nbsp;&middot;&nbsp;
  <a href="#experience--leadership">Experience</a> &nbsp;&middot;&nbsp;
  <a href="#achievements">Achievements</a> &nbsp;&middot;&nbsp;
  <a href="#certifications">Credentials</a> &nbsp;&middot;&nbsp;
  <a href="https://linkedin.com/in/dayanand-p-c2508">LinkedIn</a>
</p>

I study mechanical engineering, with a focus on supply chain and operations analytics. My work explores delivery performance, freight economics, inventory risk and the quality of the data behind operational decisions. I am working towards strategy consulting with an operations focus.

**Working method:** Audit the data → Diagnose the mechanism → Decide what the evidence supports.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

<!-- ongoing-work:start -->
## Ongoing Work

### VANTA — Corporate Performance & Competitive Intelligence

**In development** · FMCG · V1

A corporate intelligence platform designed to investigate and compare business performance through evidence-backed strategic diagnostics.  
V1 focuses on FMCG peer benchmarking, profitability decomposition and source-level financial traceability.

![Active project milestone and repository activity HUD](assets/ongoing-work.svg)

[Repository](https://github.com/dayanand-p-c/VantA) · [Development activity](https://github.com/dayanand-p-c/VantA/commits) · [Open issues](https://github.com/dayanand-p-c/VantA/issues)

<sub>Milestones are manually verified. Commits are from the default branch over the last 30 days; open issues exclude pull requests. Counts are activity indicators, not measures of completion.</sub>
<!-- ongoing-work:end -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

## Selected Work

### 01 / The 1-Day Promise

**SLA diagnostics · Tableau · July 2026**

<a href="https://github.com/dayanand-p-c/SCM-Analytics_1Day-Promise"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/sla-overview-gradient.svg"><img src="assets/projects/sla-overview-motion-reveal.svg" alt="Scheduled and actual delivery days, First Class lateness and the Second Class margin estimate" width="100%"></picture></a>

Why did the fastest shipping tier have the poorest on-time performance? The analysis of 180,519 DataCo order-line records points to a mismatch between the promised and observed delivery windows. First Class was 100% late among eligible records; the separate Second Class margin comparison produced an estimated $26,955 impact.

The financial figure is an observational estimate, not an audited loss. The next step would be to validate the SLA assumptions against operational capacity.

[Case study](https://github.com/dayanand-p-c/SCM-Analytics_1Day-Promise/blob/main/case_study.md) &nbsp;·&nbsp; [Tableau dashboard](https://public.tableau.com/app/profile/dayanand.p.c/viz/Kaggle_DataCo_SCM_Dayanand_P_C/ScheduledvsActualFindingaSilentSLAFailureinSupplyChainData) &nbsp;·&nbsp; [Repository](https://github.com/dayanand-p-c/SCM-Analytics_1Day-Promise)

---

### 02 / Global Health Supply Chain Data Audit

**Data integrity · Freight economics · MySQL / Python · September 2026**

<a href="https://github.com/dayanand-p-c/Global-health-shipment-analysis"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/freight-overview-gradient.svg"><img src="assets/projects/freight-overview-motion-reveal.svg" alt="10,324 records, RDC 2.53 dollars per kilogram versus Direct Drop 4.55, and source-field completeness" width="100%"></picture></a>

A freight comparison reversed direction when I replaced the unweighted mean of individual cost-per-kg ratios with total cost divided by total weight. RDC fulfilment showed a blended cost of **$2.53/kg** versus **$4.55/kg** for Direct Drop; all 5,404 RDC records also carried a structured PO-date placeholder.

The analysis preserves the reasons behind missing values, reconciles the cleaned data against the SQL audit and distinguishes a cost association from causal savings.

[Analytical workflow and findings](https://github.com/dayanand-p-c/Global-health-shipment-analysis) &nbsp;·&nbsp; [Cost–visibility analysis](https://github.com/dayanand-p-c/Global-health-shipment-analysis/blob/main/Documentation/Phase3_findings.md)

---

### 03 / skeW — Inventory Intelligence

**Inventory risk · Pharmaceutical supply chain · Collaborative prototype**

<a href="https://github.com/dayanand-p-c/skeW_IIDS"><img src="assets/projects/risk-engine-motion-v2.svg" alt="Inventory decision model combining stock, expiry and demand variability risks" width="100%"></a>

Can available stock meet demand before expiry, and can replenishment arrive before the safety buffer runs out? skeW combines batch-level expiry, demand variability and stock thresholds into a configurable risk index, supported by FEFO dispensing and prioritised alerts.

The prototype uses Java 17, Spring Boot, MySQL, React and Docker. It is rule-based and uses synthetic data; real-world performance has not been established. Developed with Harish S S.

[Decision logic and architecture](https://github.com/dayanand-p-c/skeW_IIDS) &nbsp;·&nbsp; [Risk engine source](https://github.com/dayanand-p-c/skeW_IIDS/tree/main/backend/src/main/java/com/dis/engine)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

## Toolkit

<table>
<tr><td><strong>Data &amp; Analytics</strong></td><td><img src="assets/logos/python.svg" width="28" height="28" alt="Python logo" valign="middle"> &nbsp;Python &nbsp;&nbsp; <img src="assets/logos/pandas.svg" width="28" height="28" alt="pandas logo" valign="middle"> &nbsp;pandas &nbsp;&nbsp; <img src="assets/logos/mysql.svg" width="28" height="28" alt="MySQL logo" valign="middle"> &nbsp;MySQL &nbsp;&nbsp; <img src="assets/logos/excel.svg" width="28" height="28" alt="Excel logo" valign="middle"> &nbsp;Excel</td></tr>
<tr><td><strong>Business Intelligence</strong></td><td><img src="assets/logos/tableau.svg" width="28" height="28" alt="Tableau logo" valign="middle"> &nbsp;Tableau &nbsp;&nbsp; <img src="assets/logos/powerbi.svg" width="28" height="28" alt="Power BI logo" valign="middle"> &nbsp;Power BI</td></tr>
<tr><td><strong>Engineering &amp; Design</strong></td><td><img src="assets/logos/dassault.svg" width="28" height="28" alt="SolidWorks logo" valign="middle"> &nbsp;SolidWorks &nbsp;&nbsp; <img src="assets/logos/autodesk.svg" width="28" height="28" alt="Autodesk Fusion 360 logo" valign="middle"> &nbsp;Autodesk Fusion 360</td></tr>
<tr><td><strong>Supply Chain &amp; Operations</strong></td><td>Inventory management · ERP concepts · KPI analysis · Freight economics · SLA diagnostics</td></tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

## Experience & Leadership

**Titan Company Ltd. — Manufacturing Intern** · Hosur  
Exposure to watch manufacturing, production planning, quality checks, tooling, surface finishing and assembly in the Ebauche department.

**TEDxBITSathy** · Board Member  
**MESA-BITSATHY** · Vice President, Mechanical Engineering Students Association

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

## Achievements

**Best Paper Award — ICAME 2026** · Chennai · 18–20 March 2026

*Digital Integration of Manufacturing and Supply Chain Networks through Cloud-Based ERP Systems: A Comprehensive Review* (Paper M343).

The review examines cloud-based ERP integration, continuous planning, AI/ML demand sensing and the organisational barriers to adoption. First and corresponding author, with Anandha Moorthy A, Harish S S and Anguratchahan G. Conference review paper; no public publication link.

Additional research: semantic interoperability across ERP, WMS and TMS systems (March 2026).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

## Certifications

**Logistics and Supply Chain Management — NPTEL Gold**  
Indian Institute of Technology, Kharagpur · November 2025

<details>
<summary><strong>Supply Chain &amp; Operations</strong></summary>

| Credential | Issuer | Issued |
|---|---|---|
| Supply Chain Foundations: Managing the Process | LinkedIn | May 2026 |
| Job Skills: Supply Chain and Operations | LinkedIn | April 2026 |
| Careers in Supply Chain and Operations | LinkedIn | April 2026 |
| Inventory Management | HP LIFE | September 2025 |
| Introduction to Supply Chain Management | upGrad | September 2025 |

</details>

<details>
<summary><strong>Analytics &amp; Technology</strong></summary>

| Credential | Issuer | Issued |
|---|---|---|
| Advanced Diploma in Python Programming | CSC Computer Education | — |
| Microsoft – Power BI for Beginners | Simplilearn | October 2025 |
| Data Science &amp; Analytics | HP LIFE | September 2025 |

</details>

<details>
<summary><strong>Strategy &amp; additional credentials</strong></summary>

| Credential | Issuer | Issued |
|---|---|---|
| Introduction to Strategy Consulting — Job Simulation | BCG / Forage | September 2025 |
| TATA Crucible Campus Quiz 2025 — Participation | Unstop | November 2025 |

</details>

[LinkedIn credentials](https://www.linkedin.com/in/dayanand-p-c2508/details/certifications/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-mesh-clear-dark.svg">
  <img src="assets/divider-mesh-clear-light.svg" alt="" width="100%">
</picture>

## Education

**Bannari Amman Institute of Technology**  
B.E. Mechanical Engineering · 2024–2028 · CGPA: 9.11

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/name-brush-white.svg">
    <img src="assets/name-brush-navy.svg" alt="Dayanand P C — brush-lettered name" width="250">
  </picture>
</p>

<p align="center">
  <a href="https://open.spotify.com/track/6Ec5LeRzkisa5KJtwLfOoW"><img src="assets/currently-listening-vinyl-final.svg" width="520" alt="Currently listening to: Am I Dreaming — Metro Boomin, A$AP Rocky and Roisee."></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-mesh-twinkle-dark.svg">
  <img src="assets/footer-mesh-twinkle-light.svg" alt="" width="100%">
</picture>
