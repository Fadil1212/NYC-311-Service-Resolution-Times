# NYC 311 request priority research — preliminary

Input: original NYC311_Pilot_Sample_10000.csv (10,000 requests, 10 fields). All original rows and unique keys were preserved in the derived CSV. No original file was changed.

## What was created
- NYC311_Pilot_With_Priority_PRELIMINARY.csv: original data + eight new columns.
- Priority_Policy_Crosswalk.csv: 29 selected policy rules; 28 DOB descriptor mappings and one HPD complaint-family mapping.
- Priority_Coverage_By_Agency.csv: counts and coverage by agency.
- Priority_Source_Catalog.csv: official source links, join concepts, and limitations.
- download_priority_sources.py: unexecuted network-enabled downloader for official SLA, HPD problem records, and policy PDFs. The network requests from this environment failed; the raw external files have NOT been downloaded.

## Semantics
- official_priority: actual agency-assigned priority; null for every row because not retrieved and verified.
- policy_category_code: DOB published complaint code inferred by descriptor; not observed case code.
- policy_priority: published category priority or documented HPD emergency problem family.
- standardized_urgency: preliminary researcher interpretation (A Critical, B High, C Routine, D Lower; HPD heat/hot water High); not an official cross-agency scale.
- priority_basis: source of classification or unknown.
- priority_source_url and priority_source_version: provenance.
- sla_target_raw: null until SLA dataset is downloaded and joined.
Unknown is not low priority.

## Initial results
10,000 unique input and output requests. 1,012 policy-classified (10.12%): 190 DOB and 822 HPD. No actual case-level priority observed; 8,988 have no policy mapping. Preliminary classifications are subject to validation. The DOB lookup is revised December 2018, not verified as operative throughout December 2024–September 2026. HPD MMR is FY2026 reporting; a heat/hot-water family is not a case-level urgency rating. SLA catalog was updated March 5, 2024, so historical applicability must be checked. No priority inferred from response time, resolution, or neighborhood income.

## Next steps (not yet implemented)
1. Run downloader in Colab or another environment with internet. Input should be the original pilot CSV. It creates an official_sources directory inside Request Priority Research unless --output is supplied.
2. Verify HPD `unique_key` matches the 311 IDs and the timing of type assignment; if there are multiple problems per request, audit discordant types before a pre-specified aggregation. Use actual type only after documentation confirms meaning and timing.
3. Inspect agency values and detailed SLA keys. Only merge unambiguous matching rows; do not average conflicting SLA targets or assign a single target when additional detail is missing. Preserve raw target and units; response targets are not necessarily repair deadlines.
4. Validate DOB historical category priority and the 311-to-DOB crosswalk. Unmapped descriptors stay unknown. Do not infer actual assignment.
5. For DOT, spatially match coordinates to a dated centerline, check ambiguous matches, and construct road context separately; no verified DOT assigned priority available here. Avoid using closed pothole work orders as a pre-request predictor.
6. For repeat demand, use preceding reports from the full request frame, not counts in a 10,000-row sample and not subsequent reports. Reporting volume may reflect reporting behavior rather than risk.
7. Do not use the preliminary cross-agency tiers for causal inference or compare their meaning across agencies until validated. No outcome modeling, matching, or full-data enrichment has been run.
