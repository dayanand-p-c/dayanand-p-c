<picture>
  <source media="(max-width: 640px)" srcset="assets/banner-mobile.jpg">
  <img src="assets/banner.jpg" alt="Dayanand P C — One more why before the recommendation. Supply Chain and Operations Analytics." width="100%">
</picture>

<p align="center">
  <a href="#selected-work">Work</a> &nbsp;&middot;&nbsp;
  <a href="#research">Research</a> &nbsp;&middot;&nbsp;
  <a href="#toolkit">Toolkit</a> &nbsp;&middot;&nbsp;
  <a href="#education">Education</a> &nbsp;&middot;&nbsp;
  <a href="https://linkedin.com/in/dayanand-p-c2508">LinkedIn</a>
</p>

I study mechanical engineering, with a focus on supply chain and operations analytics. My work explores delivery performance, freight economics, inventory risk and the quality of the data behind operational decisions. I am working towards strategy consulting with an operations focus.

**Working method:** Audit the data → Diagnose the mechanism → Decide what the evidence supports.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <img src="assets/divider-light.svg" alt="" width="100%">
  </picture>
</p>

## Selected Work

### 1. The 1-Day Promise · July 2026

**SLA diagnostics | Tableau**

- **Finding:** No observed First Class shipment met the promised one-day delivery window. The analysis identified a potential SLA calibration failure and estimated $26,955 in associated lost profit.
- **Approach:** Analysed 180,519 order-line records from the DataCo Smart Supply Chain dataset.
- **Limitation:** Public dataset; the profit impact is an estimate, not a verified financial loss.

[Explore repository](https://github.com/dayanand-p-c/SCM-Analytics_1Day-Promise)

---

### 2. Global Health Supply Chain Data Audit · September 2026

**Data quality | Freight economics | MySQL · Python**

- **Finding:** For records with usable weight and freight cost, RDC fulfilment had a blended cost of **$2.53/kg**, against **$4.55/kg** for Direct Drop (44% lower). Yet all 5,404 RDC records lacked a PO-sent date.
- **Approach:** Audited 10,324 USAID/PEPFAR shipment records, classified missing and placeholder values, and reconciled cleaned counts against the SQL audit.
- **Limitation:** Observational comparison; shipment mode and size were not controlled for.

[Explore repository](https://github.com/dayanand-p-c/Global-health-shipment-analysis)

<details>
<summary>Data quality and aggregation detail</summary>

- Usable records: weight 61.7%; freight cost 60.0%; PO-sent date 44.5%.
- Freight comparison: 3,193 RDC records and 2,982 Direct Drop records.
- The unweighted mean of individual cost-per-kg ratios suggested RDC was 54% more expensive. Aggregating total freight over total weight reversed the comparison.
- The source cautions against precise conclusions on narrow line-item subsets.

</details>

---

### 3. skeW · Inventory Imbalance Detection

**Inventory risk | ERP concepts | Full-stack prototype**

- **January 2026 — Concept:** IIDS, a proposed ERP plug-in framework combining five signals (EMA, IIS, ROP, CCR, POR) into an Inventory Imbalance Index.
- **November 2026 — Prototype:** Academic drug inventory tracking system developed with Harish S S, featuring batch-level expiry tracking, reorder points, demand-spike detection and a risk dashboard.
- **Limitation:** Rule-based, synthetic data, single stock location and not benchmarked. The prototype does not implement all five conceptual IIDS signals.

[Explore repository](https://github.com/dayanand-p-c/skeW_IIDS)

<details>
<summary>Prototype mechanics and technology</summary>

- Earliest-expiry-first dispensing; reorder points based on average demand, supplier lead time and safety stock.
- Demand spike flag: 7-day moving average exceeds 1.5 times the 30-day average.
- Composite risk score (0–100): stock risk (40%), expiry risk (40%) and demand variability (20%); Safe, Watch and Critical bands.
- Role-based dashboard and deduplicated alerts.
- Java 17, Spring Boot, MySQL, React, Chart.js and Python (synthetic data).

</details>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <img src="assets/divider-light.svg" alt="" width="100%">
  </picture>
</p>

## Research

**Digital Integration of Manufacturing and Supply Chain Networks through Cloud-Based ERP Systems: A Comprehensive Review**

**Best Paper Award — ICAME 2026**, Chennai · 18–20 March 2026 · Paper ID M343

Examines cloud-based ERP integration, continuous supply chain planning, AI/ML demand sensing, the bullwhip effect, and migration, security and change-management barriers. Proposes a strategic roadmap for adoption.

First and corresponding author, with Anandha Moorthy A, Harish S S and Anguratchahan G.

*Conference review paper; not an experimental study or journal publication. No public link.*

**Additional research:** Literature review on semantic interoperability failures across ERP, WMS and TMS systems (March 2026).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <img src="assets/divider-light.svg" alt="" width="100%">
  </picture>
</p>

## Toolkit

| Area | Tools and concepts |
|---|---|
| Data analysis | SQL (MySQL), Python (pandas), Excel |
| Visualisation | Tableau, Power BI |
| Operations | Inventory control, SLA/KPI monitoring, demand-supply reconciliation, ERP concepts |
| Engineering and communication | Java, SolidWorks, PowerPoint, Canva |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <img src="assets/divider-light.svg" alt="" width="100%">
  </picture>
</p>

## Education

**B.E. Mechanical Engineering** · Class of 2028 · CGPA: 9.11

---

<p align="center">
  Dayanand P C &nbsp;&middot;&nbsp; <a href="https://linkedin.com/in/dayanand-p-c2508">LinkedIn</a>
</p>
