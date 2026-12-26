# Project journey — from a policy question to a testable decision

[Return to project overview](../README.md) · [Presentation archive](../presentations/README.md) · [Reproduction guide](reproduction.md)

The capstone progressed through seven documented course stages and a final full-data modeling and policy synthesis. Each milestone changed our approach in response to evidence or a methodological limitation. The stages are used as the weekly progression; exact calendar-week dates and work between presentations are not independently established.

## Stage 1a — Choose a problem worth solving

**Question:** What factors are associated with longer NYC 311 service resolution times, and could historical data flag high-risk requests earlier?

**What we did:** Selected municipal service responsiveness as a real-world analytics problem; identified NYC 311 and Census ACS as the primary and enrichment data sources, respectively. Defined a planned path from data preparation to EDA, statistics, prediction and policy recommendations.

**What we got:** A feasible research plan with a clear decision audience: NYC agencies, public managers, policymakers and residents. We did not yet have empirical findings.

**Decision:** Investigate both the speed of recorded closure and possible geographic/socioeconomic differences rather than assume all delays have the same explanation.

[Stage 1 project brief](../presentations/originals/01_project_brief.md)

---

## Stage 2 — Turn the idea into a decision-oriented research question

**Question:** What factors are associated with differences in NYC 311 closure times, and how could these findings inform service delivery and resource allocation?

**What we did:**
- Compared descriptive, relational and causal research questions.
- Chose exploratory/inductive analysis to discover important patterns before testing specific relationships.
- Defined one individual service request as the unit of analysis and a retrospective observational request-level design.
- Established a critical path: quality data → defensible outcome definition → statistical analysis → predictive evaluation → policy interpretation.

**What we got:** A focused question with actionable alternatives. If historical attributes yield meaningful signals, managers can investigate where risk concentrates. If they do not, richer operational measurements and better outcome data are needed.

**Decision:** Avoid treating observed associations as causal effects; investigate competing explanations in subsequent stages.

[Original presentation](../presentations/originals/02_research_question.pdf)

---

## Stage 3 — Build a sampling plan that supports defensible inference

**Question:** How can we select a manageable sample that reflects recorded requests in the eligible NYC 311 frame?

**What we did:** Defined study coverage (Dec. 1, 2024–Sep. 20, 2026) and an eligible frame requiring a valid creation timestamp and one of five boroughs. Applied fixed-seed, proportionate random sampling within borough strata. The initial dataset had ten source fields.

| Borough | Eligible frame | Pilot sample |
|---|---:|---:|
| Brooklyn | 2,061,536 | 3,016 |
| Queens | 1,663,971 | 2,434 |
| Bronx | 1,502,585 | 2,198 |
| Manhattan | 1,340,367 | 1,961 |
| Staten Island | 267,316 | 391 |
| **Total** | **6,835,775** | **10,000** |

**What we got:** 6,841,681 accessible records, 5,906 exclusions from the sampling frame, and a 10,000-request pilot preserving borough proportions to rounding. Proportionate allocation was useful for controlled coverage but did not guarantee representation of complaint mix, agency or month. The initial N was a practical exploratory choice, not power-optimal.

**Decision:** Use the pilot for testing, then scale up once the measurement and comparison strategy are defensible. Do not generalize automatically to unreported needs or other cities/periods.

[Original PowerPoint](../presentations/originals/03_sampling_plan.pptx) · [PDF reading copy](../presentations/previews/03_sampling_plan.pdf) · [Pilot analysis notebook](../notebooks/earlier_research/NYC311_Sampling_Pilot_Analysis_CLEAN.ipynb)

---

## Stage 4 — Make sure the outcome measures what we claim

**Question:** Does elapsed request time measure service responsiveness, and what does it fail to measure?

**What we did:** Defined closure hours using timestamp differences; mapped source fields to their constructs, assessed missing values, and distinguished geographic context from socioeconomic equity. Identified missing measures of urgency, complexity, staff capacity, actual repair and satisfaction. Proposed ACS and operational linkages.

**What we got:** 9,664/10,000 requests had valid observed closure durations. The pilot median was **7.37 h** while the mean was **196.05 h** — a substantial right tail. 336 did not have a valid observed completed duration.

**Decision:** Use “recorded administrative closure time,” not “verified resolution” or a complete measure of efficiency. Retain unresolved cases with appropriate follow-up rather than treat missing closure timestamps as zero. Use medians, log transformations and later service-specific benchmarks. A deterministic field conversion is a code check, not independent evidence of construct validity.

[Original presentation](../presentations/originals/04_measurement_validity.pdf)

---

## Stage 5 — Investigate a plausible operational cause

**Question:** Could a larger existing agency backlog cause newly arriving requests to take longer to close?

**What we did:** Reconstructed a historical backlog proxy from earlier sample requests assigned to the same agency that were still open when a focal request arrived. Compared lower/typical versus higher backlog and examined associations within agencies. Evaluated plausible confounding, such as service complexity, storms, staffing, priority triage, batch administrative closures and censoring.

**What we got:**
- Lower/typical backlog: median **3.81 h**.
- Higher backlog: median **26.37 h**.
- Pooled Spearman correlation **+0.6713**; associations were much weaker within agencies.

**Decision:** The timeline and pooled association justify further investigation but do not establish that backlog caused the delay. Proposed a hypothetical randomized comparison of comparable service units, with capacity, workflow and follow-up held comparable; the experiment was not run. Such an experiment would require operational and ethical safeguards, including urgent-case protection.

[Original PowerPoint](../presentations/originals/05_internal_validity.pptx) · [PDF reading copy](../presentations/previews/05_internal_validity.pdf)

---

## Stage 6 — Compare like with like before interpreting income differences

**Question:** Does the income gap survive when lower- and higher-income requests have more comparable service characteristics?

**What we did:** Linked pilot requests to Census tract income, defined bottom/top tract income quartiles (≤ $59,940 and ≥ $107,442), and implemented one-to-one matching without replacement on exact borough and complaint type, and calendar month within ±1 month.

| Comparison | Lower-income median | Higher-income median | Reported median gap |
|---|---:|---:|---:|
| Raw comparison | 9.89 h | 5.23 h | 4.66 h |
| Matched comparison | 4.32 h | 3.87 h | 0.44 h |

**What we got:** 772 matched pairs (1,544 requests); 577 pairs were same-month and 195 adjacent-month. Observed borough and complaint imbalances were removed by the exact-match conditions, but retention fell to 26.36% of lower-income and 35.11% of higher-income requests. The paired log-duration 95% CI (−0.206 to +0.169) includes zero.

**Decision:** The gap narrowed substantially in the smaller comparable subset; this is not proof of a causal income effect or absence of inequity. Geographic boundary comparison and difference-in-differences were proposed, not implemented. Matching-induced selection, unmeasured bias and regression-to-the-mean concerns remain.

[Original PowerPoint](../presentations/originals/06_quasi_experimental_design.pptx) · [PDF reading copy](../presentations/previews/06_quasi_experimental_design.pdf) · [Matching notebook](../notebooks/earlier_research/07_internal_validity_quasi_experiment.ipynb)

---

## Stage 7 — Test whether the evidence is strong enough to conclude anything

**Question:** After adjusting for complaint type, borough and month, does tract income remain associated with recorded closure hours? Could the pilot detect a small relationship?

**What we did:** Used the 2020–2024 ACS linkage, exploratory Spearman correlations with Holm correction, log-OLS adjusted for complaint type, borough and month, tract-clustered inference, exact-month matching as robustness and 500 cluster-aware power simulations.

**What we got:**
- 10,000 sampled → 9,843 Census-linked → 9,342 eligible requests across 2,009 tracts.
- Raw outcome skewness 7.39 → 0.67 after log1p transformation.
- Adjusted income coefficient −0.00510 (approximately −0.51% per $10,000 on the transformed outcome); CI −0.01143 to +0.00124; p = .1148. Evidence for a small independent association was inconclusive.
- Exact-month matching yielded 577 pairs and a 0.60-hour median gap, with 22.5% retention; this is a stricter specification than Stage 6.
- Simulated power: 38.4% for β = −0.005, 87.4% for β = −0.010, and 100% for β = −0.020 under the modeled assumptions.

**Decision:** Do not equate a non-significant result with evidence of no relationship. Expand to full retained data and richer operational/urgency variables. The preliminary estimate of independent tracts needed for very small effects exceeded those available in NYC; simply collecting more requests does not guarantee sufficient independent clusters.

[Original presentation](../presentations/previews/07_conclusion_validity.pdf) · [Earlier full-data robustness notebook](../notebooks/earlier_research/09_earlier_full_data_robustness.ipynb)

---

## Post-Stage 7 — Scale from 10,000 to 6.84 million

**Question:** Can a fuller data foundation and independently documented priority information make comparisons more meaningful?

**What we did:**
- Audited all 6,841,681 retained unique requests (16 agencies); 6,596,140 valid observed durations.
- Enriched records with tract socioeconomic measures, service targets, direct HPD priority classifications where linked, and published DOB category classifications.
- Created a five-level unified research framework: Critical, High, Routine, Lower, Unknown. Retained unknown where evidence was insufficient.
- Developed historical request persistence features over 7-, 30-, 90-day windows; constructed workload and backlog features and checked that future reports were excluded from historical persistence.
- Used DuckDB and Parquet with partitioned processing to work at full-dataset scale.

| Priority evidence stage | Classified requests | Coverage |
|---|---:|---:|
| SLA-only proxy | 5,499,519 | 80.38% |
| SLA + direct HPD | 5,727,326 | 83.71% |
| Final unified V5 | 5,822,696 | 85.11% |

**What we got:** 323,177 more classified records than SLA-only; 14.89% remained unknown. Historical 90-day persistence was complete for 84.94% of requests. Direct/provisional DOB record linkage was investigated but uncertain matches were not promoted into the final primary classification.

The initial full-data analysis compared fixed 112.19-hour, seven-day and nominal SLA-relative delay definitions. Observed rates varied substantially (22.27%, 18.45%, 23.05% among their respective eligible populations), illustrating why the outcome definition matters.

**Decision:** Treat priority as evidence coverage, not a uniform accuracy claim or immutable dispatch rule. Replace the fixed citywide delay cut-off as the headline outcome with historical agency × complaint P80 benchmarks estimated using Kaplan–Meier; test P75, P90 and priority-specific alternatives. This approach handles different service time distributions and open requests with sufficient follow-up, but historical benchmarks do not define an acceptable service level.

[Full-data team update](../presentations/originals/08_full_dataset_team_update.pdf) · [Enrichment notes and sources](reproduction.md) · [Notebook 10](../notebooks/10_NYC311_Service_Relative_Final_Analysis.ipynb)

---

## Final analysis — Predict risk and translate results into a decision

**Questions:**
1. Which services and locations exceed their own historical closure benchmark more often?
2. Does an adjusted socioeconomic difference persist when we compare similar services?
3. Can an ML model rank requests at higher risk using historical information?
4. Would risk-ranked review help limited-capacity managers identify more prolonged closures?

**What we did:** Estimated service-specific benchmarks with right-censoring awareness and minimum historical support. Compared eligible requests by service, priority, geography and period; fitted fixed-effects regressions with tract-clustered inference; compared time-split classifiers and calibrated probabilities. Evaluated what policy simulations can and cannot tell us.

**What we got:**
- Historical benchmarks varied widely: residential noise (NYPD) 4.38 h, HPD heat/hot water 72.86 h, DOT street condition 97.78 h, HPD plumbing 842.20 h. They are empirical comparisons, not official deadlines.
- In June–September 2026, 229,723/993,326 eligible requests (23.13%) exceeded the P80 benchmark.
- Lower-income tracts had a **+3.27 pp adjusted P80 gap** (95% CI 1.00–5.54 pp; 375,261 compared requests in 727 strata across 1,100 tract clusters). The adjusted geometric transformed-duration comparison had a different direction (−3.17%), underscoring that prolonged-closure risk and average transformed duration differ in meaning. This is not a causal discrimination finding.
- Full-data regression: 4,176,520 observations; 2,199 tract clusters. Workload and backlog had positive conditional associations; the within-group R² was small and staffing was absorbed by fixed effects.
- Advanced ensemble: **ROC-AUC 0.648**, average precision 0.355 on the later-period previously examined holdout (constant baseline 0.500 / 0.231). The final selected combination was 75% LightGBM and 25% XGBoost. Separate CatBoost duration model: MAE 70.31 h versus 73.15 h baseline, for observed closures.
- Retrospective review simulation: 100 reviews/week × 15 weeks; model identified 789 prolonged cases versus 664 historical-rule and 346 random (52.6%, 44.3%, 23.1% precision). It flagged no recorded critical requests without explicit safeguards; overall capture was only 0.36% of prolonged cases.

**Policy decision:** Pilot risk-informed, human-reviewed HPD queues for plumbing and unsanitary conditions, conditional on feasible capacity, actual repair verification and urgent-case protection. Test in a time-limited 90-day evaluation against a comparable control; assess service-relative exceedance, total and per-request burden, urgency, verified work completion and socioeconomic differences. Treat review as identification, not demonstrated prevention.

[Executive presentation](../presentations/originals/09_final_executive_presentation.pdf) · [Technical backup PowerPoint](../presentations/originals/10_final_technical_backup.pptx) · [Technical backup PDF](../presentations/previews/10_final_technical_backup.pdf) · [Final notebooks](../notebooks/) · [Reported aggregate results](../results/reported/)

---

## How the research matured

| Early question | Evidence that changed our approach | Final response |
|---|---|---|
| Is a long closure automatically inefficient? | Mean greatly exceeded median; services have dissimilar workflows. | Report closure duration and benchmark-relative prolonged closure separately. |
| Does geography/income cause delays? | Raw gaps shrank after comparison; pilot adjusted association inconclusive. | Use matched strata, clustered uncertainty and multiple outcome definitions; remain non-causal. |
| Is a high backlog automatically the explanation? | Pooled association weakened within agencies. | Include service composition and operational context; keep plausible confounds visible. |
| Can urgency be inferred from reported time? | Service targets cover imperfectly and are not pure severity measures. | Document priority sources; preserve Unknown and protect urgent requests independently. |
| Can we use a model to prevent delay? | Retrospective risk ranking improved identification but capture was small and critical cases were missed. | Use a limited prospective policy pilot with human review, not autonomous dispatch. |

**Scope:** This chronology describes team work and verified presentations. It does not assign individual authorship or imply completed prospective deployment.


### Additional research documentation

[November 26, 2026 research update (original Word document)](NYC311_Team_Research_Update.docx) describes Fadil’s priority-policy research, roadway context, historical complaint persistence, ACS enrichment, and matched pilot sensitivity analyses. Its pilot-specific coverage and associations precede the final full-data analysis.
