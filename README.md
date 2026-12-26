# NYC 311 | From Service Delays to Decision Intelligence

**6.84 million requests. 16 agencies. One question: how can NYC recognize unusually long service closures earlier, without sacrificing fairness or urgency?**

Graduate analytics capstone · George Washington University · EMSE 6577 · Fall 2026

[Executive presentation](presentations/originals/09_final_executive_presentation.pdf) · [Weekly presentations](presentations/README.md) · [Project journey](docs/project_journey.md) · [Notebooks](notebooks/) · [Technical results](results/reported/)

| 6.84M | 85.11% | 0.648 | +125 |
|:---:|:---:|:---:|:---:|
| Retained unique requests | Unified priority evidence coverage | Final risk-model ROC-AUC | Additional prolonged cases identified vs historical review rule |

## The problem

New York City's 311 system records non-emergency concerns ranging from noise complaints and illegal parking to plumbing and unsanitary housing. A citywide average cannot distinguish legitimate service complexity from an unusually long closure. City agencies need actionable information about **which requests deserve extra review, where operational pressure is concentrated, and whether comparable requests receive different outcomes in different neighborhoods.**

Our team evaluated those questions through a semester-long research and analytics workflow — from a probability sample of 10,000 requests to full-data statistical analysis, contextual enrichment, calibrated machine learning and a proposed policy experiment. We studied **recorded administrative closure** rather than claiming that a database status proves the physical issue was fixed.

## Results that matter

| Question | Finding | Why a decision-maker should care |
|---|---|---|
| How long do requests take? | Median **7.17 h** vs mean **197.35 h** across valid recorded durations. | A small long-running tail distorts the citywide average; compare like services and monitor excess duration. |
| What about equity? | Among compared requests, lower-income tracts had a **+3.27 percentage-point** higher benchmark-exceedance rate (95% CI 1.00–5.54 pp). | Audit comparable services across neighborhoods; the observational result does not prove discrimination. |
| Can data identify elevated risk earlier? | Final ensemble: **ROC-AUC 0.648**, average precision **0.355**, on 993,326 eligible later-period holdout requests. | Ranking is informative but imperfect; use a human-reviewed shortlist rather than automatic dispatch. |
| Can review capacity be used better? | The model identified **789** prolonged cases from 1,500 simulated reviews, vs **664** historical-rule and **346** random selections. | At equal capacity, the model surfaced more cases; this is retrospective identification, not demonstrated delay prevention. |
| Where should we test a policy? | HPD contributed **3.41M observed hours beyond benchmark** in the simulation pool and received fewer units under risk-only allocation than volume allocation. | Combine risk, volume, urgency and burden. These are not staff-hours or a prescription for staffing levels. |

## Research sprint timeline

Each stage in our capstone addressed a specific methodological or policy question. Follow the progression from initial proposal to final results; the full decks are included.

| Stage | Research question | What we did and learned | Evidence |
|---|---|---|---|
| **01 · Project idea** | Can city service data help identify long-running requests? | Defined the public-sector problem, potential data sources and stakeholder decision. | [Brief](presentations/originals/01_project_brief.md) |
| **02 · Research design** | Which factors are associated with closure time? | Scoped request-level observational research; distinguished descriptive, relational and causal claims. | [Slides](presentations/originals/02_research_question.pdf) |
| **03 · Sampling & external validity** | Can we build a representative pilot for recorded requests? | Defined the 6,835,775-request eligible frame; selected 10,000 requests by proportionate borough-stratified random sampling. | [Slides](presentations/previews/03_sampling_plan.pdf) · [PPTX](presentations/originals/03_sampling_plan.pptx) |
| **04 · Measurement & reliability** | Are we measuring real efficiency or administrative closure? | Audited timestamps; found 9,664 valid pilot durations, strong skew and gaps in urgency, capacity and verified repair. | [Slides](presentations/originals/04_measurement_validity.pdf) |
| **05 · Causal reasoning** | Does agency backlog cause longer closures? | Reconstructed backlog proxy; pooled ρ = +0.6713, but relationships weakened within agencies. Proposed—not implemented—a controlled experiment. | [Slides](presentations/previews/05_internal_validity.pdf) · [PPTX](presentations/originals/05_internal_validity.pptx) |
| **06 · Internal validity & matching** | Does the income gap survive a better comparison? | Matched 772 pairs by borough, complaint and proximate month. Raw median gap **4.66 h → 0.44 h** in the matched subset, with substantial retention limits and uncertainty. | [Slides](presentations/previews/06_quasi_experimental_design.pdf) · [PPTX](presentations/originals/06_quasi_experimental_design.pptx) |
| **07 · Conclusion validity** | Is the adjusted association robust and detectable? | Used log-OLS, tract-clustered inference, adjusted correlation tests and power simulations. Pilot income result was inconclusive (p = .1148). | [Slides](presentations/previews/07_conclusion_validity.pdf) · [Original archive](presentations/source_archive/stage07/README.md) |
| **Full-data build** | Can richer operational data close our measurement gaps? | Scaled to 6.84M unique requests; combined SLA, direct HPD and published DOB priority evidence; built historical workload, backlog and persistence features. | [Team implementation update](presentations/originals/08_full_dataset_team_update.pdf) · [Fadil’s research update (DOCX)](docs/NYC311_Team_Research_Update.docx) |
| **Final · Analysis & policy** | Can we compare services fairly and improve risk-informed review? | Constructed service-specific survival benchmarks, refined equity analysis, compared calibrated models and simulated resource allocation for a proposed 90-day pilot. | [Executive slides](presentations/originals/09_final_executive_presentation.pdf) · [Technical backup](presentations/previews/10_final_technical_backup.pdf) |

See [the detailed project journey](docs/project_journey.md) for each stage's methods, results, lessons and how it led to the next milestone. See [the presentation gallery](presentations/README.md) for visual previews and original files.

## End-to-end analytical workflow

```mermaid
flowchart TD
    A["NYC 311 • 6.84M requests"] --> B["Data audit + pilot • 10K requests"]
    B --> C["Measurement + internal validity"]
    C --> D["Full-data enrichment"]
    S["ACS / Census tracts"] --> D
    T["SLA + HPD + DOB"] --> D
    D --> F["As-of historical features • 7/30/90-day persistence"]
    F --> G["Service-relative P80 benchmark • Kaplan–Meier"]
    G --> H["Matched strata + fixed effects"]
    G --> I["Time-split ML: selection, calibration, holdout"]
    H --> J["Equity audit"]
    I --> K["Expected risk + review simulation"]
    J --> L["Policy proposal"]
    K --> L
```

**Stack:** Python · SQL/DuckDB · Parquet · pandas · NumPy · SciPy · scikit-learn · CatBoost · LightGBM · XGBoost · Jupyter · Matplotlib

### 1. Data engineering & outcome construction

The study period spans Dec. 1, 2024–Sep. 20, 2026. The original pilot used 10 source fields and 10,000 proportionately sampled requests; the final full-data audit retained 6,841,681 unique rows across 16 agencies, including 6,596,140 valid observed durations.

We used historical workload/backlog and location-specific reporting history, along with contextual enrichment from ACS, service targets, HPD records and published DOB categories. Priority evidence coverage improved from 80.38% (SLA proxy only) to **85.11%** (5,822,696 requests). Unknown priority remained unknown, rather than being treated as low priority.

Instead of a single “late” threshold, the final model defines a prolonged closure relative to the historical agency-and-complaint P80, estimated with Kaplan–Meier. Unresolved requests beyond their benchmark count as prolonged; shorter open cases with insufficient follow-up remain unknown. P80 is an empirical comparison, not an official deadline or acceptable service standard.

![Different NYC services require different comparison benchmarks](figures/Slide04_Service_Benchmarks.png)

[Service-relative analysis](notebooks/10_NYC311_Service_Relative_Final_Analysis.ipynb) · [Data sources](docs/reproduction.md) · [Preliminary priority source catalog](docs/priority_preliminary/)

### 2. Statistical analysis & equity

The first pilot suggested a large income-related median gap, but a more comparable matched sample produced a much smaller difference. We therefore extended the analysis using service-aware outcomes, stratified comparisons, fixed effects and tract-clustered inference.

![Pilot-to-final equity interpretation](figures/Slide09_Equity_Confidence_Intervals.png)

For the service P80 outcome, the final adjusted gap was +3.27 pp (375,261 compared requests in 727 strata and 1,100 Census tract clusters). Sensitivity estimates for alternative outcome benchmarks were also positive, but are not independent replications. The adjusted geometric transformed-duration result differed in direction (−3.17%); these outcomes need not agree.

This is evidence of an observed association among comparable requests, not proof that income causes a delay or that resident-level discrimination occurred.

[Earlier matching notebook](notebooks/earlier_research/07_internal_validity_quasi_experiment.ipynb) · [Adjusted results](results/reported/adjusted_equity.csv)

### 3. Machine learning: evaluate before trusting

The final comparison used 41 predictors including historical workloads, backlog, recent closure behavior and complaint persistence. Candidate models used a sampled training set of one million records, then later periods for model selection (March–April), calibration (May) and holdout (June–September 2026).

| Model / baseline | ROC-AUC | Average precision |
|---|---:|---:|
| Constant baseline | 0.500 | 0.231 |
| Advanced historical baseline | 0.573 | 0.276 |
| Optimized CatBoost (Notebook 11) | 0.605 | 0.297 |
| Advanced CatBoost | 0.638 | 0.349 |
| XGBoost | 0.641 | 0.344 |
| LightGBM | 0.646 | 0.352 |
| **Final ensemble (75% LightGBM + 25% XGBoost)** | **0.648** | **0.355** |

![Chronological holdout model comparison](figures/Slide13_Model_Comparison.png)

At the optimized threshold (~0.192), holdout precision was 29.02%, recall 73.48% and F1 0.416. The evaluation was on 993,326 eligible requests, with 23.13% prolonged. A separate CatBoost duration estimator achieved mean absolute error of 70.31 h vs 73.15 h for a historical-median baseline, on observed closures; it underpredicted on average and did not outperform on median absolute error.

**Interpretation:** useful risk-ranking signal, not high-confidence individual forecasting. The later-period holdout had been examined in earlier iterations; prospective validation and an intake-time feature audit remain necessary.

[ML optimization](notebooks/11_NYC311_Final_ML_Optimization.ipynb) · [Advanced comparison](notebooks/12_NYC311_Advanced_Model_Comparison.ipynb) · [Evaluation tables](results/reported/model_comparison.csv)

### 4. Turn predictions into the operational question

![Same review capacity, different identification results](figures/Slide14_Weekly_Review.png)

A simulated policy of reviewing 100 requests each week over 15 complete weeks identified 789 prolonged closures (52.6% precision) vs 664 using a historical rule (44.3%) and 346 using random selections (23.1%). The model captured only about 0.36% of all prolonged cases in the simulation pool and selected no recorded critical cases without explicit safeguards.

![Resource allocation simulation and different burden by agency](figures/Slide15_Excess_Closure_Hours.png)

**Recommendation:** A 90-day, human-reviewed HPD pilot focused on plumbing and unsanitary-condition queues is a candidate for testing—not citywide deployment. Preserve urgent-case safeguards; assess benchmark exceedance, burden, verified repairs and equity relative to a comparable control. Monitor false positives and operational capacity.

The companion summarization script organizes pre-scored requests into agency-wide expected prolonged counts, each agency's top five complaint types and priority breakdowns. It can support the reporting layer of a future intake scoring process but does not forecast the arrival counts of future complaints.

[Simulation table](results/reported/weekly_review_simulation.csv) · [Agency allocation](results/reported/agency_resource_allocation.csv) · [Summary utility](scripts/summarize_predictions.py)

## What this project demonstrates

| Capability | Concrete evidence |
|---|---|
| Data engineering at scale | Multi-million-row DuckDB/Parquet analysis, evidence-backed joins, eligibility rules, historical feature construction |
| Exploratory analytics | Distribution/skew analysis, temporal and geographic comparisons, agency-specific benchmarks |
| Statistical reasoning | Probabilistic sampling, construct validity, matching diagnostics, fixed-effects regression, clustered inference and sensitivity tests |
| Applied machine learning | Chronological splitting, multiple boosted-tree candidates, ensemble selection, threshold calibration, subgroup and risk-ranking evaluation |
| Decision analytics | Equal-capacity retrospective review comparisons, risk/volume/urgency/burden trade-offs, proposed pilot design |
| Executive communication | Seven research stages, executive presentation and technical backup for decision-makers |

## Repository guide

```text
presentations/             Original weekly artifacts, final deck, backup, PDF reading copies
docs/                      Project journey, source notes, reproduction & priority research
notebooks/earlier_research Early pilot and internal-validity notebooks
notebooks/10...13         Final data analysis, ML optimization, comparison and charts
figures/                   Original evidence charts and presentation previews
results/reported/          Aggregate tables extracted from reported notebook outputs
scripts/                   Agency / complaint / priority summarization
tests/                     Synthetic aggregation test
requirements.txt           Indicative Python dependencies
```

### Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Order: Notebooks **10 → 11 → 12 → 13**. The original team's enriched database from Notebook 09 is a required dependency and is not bundled; see [reproduction guide](docs/reproduction.md). Full request-level datasets and model artifacts are intentionally omitted. Reported aggregate tables and figures are included so the case study can be reviewed without the original data. Earlier pilot notebooks are historical research stages, not a replacement for the missing full-data construction stage.

After Notebook 12, aggregate already scored requests:

```bash
python scripts/summarize_predictions.py \
  --input results/advanced_model_comparison/advanced_test_predictions.parquet \
  --output results/local_summaries
```

### Limits & responsible interpretation

- Administrative closure does not verify physical resolution; residents who do not report issues are absent.
- Neighborhood socioeconomic measures are not individual incomes; matched and regression associations do not prove causal effects.
- Some urgency classifications are proxies. Historical timing and training inputs require production validation.
- Holdout and retrospective review are not independent prospective field trials. The repository does not claim deployment, service delays prevented, or successful city policy adoption.
- Final notebooks were packaged with the original reported aggregate results and figures; full-data models were not rerun for this portfolio.

## Team & attribution

**George Washington University · Data-Driven Policy for Analytics (EMSE 6577) · Fall 2026**

Srinadh Doppalapudi · Fadil Surur · Nandini Gogineni · Sisay Beyene Juja · Bealu Girma Gebresilassie

This is a collaborative capstone. Fadil Surur is a team member and curator of the portfolio edition. Specific individual ownership is not asserted without confirmation by the team. Obtain contributor approval before making team slides and code publicly available; no open-source license is assigned here.

