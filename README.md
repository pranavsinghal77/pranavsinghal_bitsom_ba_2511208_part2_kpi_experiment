# Part 2 - KPI Framework, Business Experiment Analysis & Decision Recommendation

| | |
|---|---|
| **Author** | Pranav Singhal |
| **Student ID** | BA2511208 |
| **Student Code** | bitsom_ba_2511208 |
| **Course** | Certification in Business Analytics with Gen & Agentic AI |
| **Submission** | Part 2 of 4 - `pranavsinghal_bitsom_ba_2511208_part2_kpi_experiment` |

> **Originality & Academic Integrity Declaration**
> This submission is my own original work, produced specifically for this assignment from the provided `campaign_experiment_data.xlsx` dataset. The KPI framework, experiment analysis, hypothesis testing, guardrail evaluation, and recommendation were carried out and verified by me. I understand and can explain every output presented here. No part of this work has been copied from another student or any external source. Any analytical tooling was used only to support work that I personally reviewed and validated. - *Pranav Singhal (BA2511208)*

## Business Context
A subscription-based digital product launched a new onboarding and activation campaign to improve user conversion and early engagement. Users were split into **Control** (existing experience) and **Treatment** (new experience). Leadership must decide whether to launch the new experience to all users. This repo frames the problem, defines success metrics, analyzes the experiment, evaluates guardrails, and makes a data-backed recommendation.

## Dataset Description
`data/campaign_experiment_data.xlsx` - 1,408 users × 16 columns: assignment group, signup date, segments (region, device, traffic source, plan), funnel flags (visited landing page, started trial, completed onboarding, converted to paid), and outcomes (revenue_30d, support_tickets_30d, refund_requested, days_to_convert, engagement_score). After removing 8 duplicate `user_id`s → **1,400 clean users** (690 Control / 710 Treatment after dedupe; group sizes reported in the analysis workbook).

### Data preparation handling
- **Duplicates:** 8 duplicate `user_id`s removed (keep first).
- **Missing values:** `device_type` (18) and `traffic_source` (24) → `Unknown`; `engagement_score` (14) kept and excluded pairwise from its mean; `days_to_convert` is null by design for non-converters.
- **Invalid binary values:** none found (all flags ∈ {0,1}).
- **Revenue outliers:** 4 high values (IQR rule) retained but noted - revenue is right-skewed.

## North Star Metric
**Paid Conversion Rate** = converted_to_paid ÷ users. Rationale and the trap of optimizing it blindly are covered in `outputs/recommendation_memo.md`.

## KPI Tree Summary
North Star → three primary drivers (landing-page visit, trial start, onboarding completion), each with two sub-drivers, plus five guardrails (refund rate, support-ticket rate, revenue per converted user, days to convert, engagement). Image: `outputs/kpi_tree.png`.

## Experiment Analysis Approach
I computed all 11 required metrics by group, then broke **three metrics** (paid conversion, onboarding completion, average revenue per user) down across **four segment dimensions** (region, device type, traffic source, plan type) - see the `Segment_3Metrics` sheet. I ran significance tests on the full funnel. My outputs are in `analysis/experiment_analysis.xlsx` and `outputs/experiment_summary.xlsx`.

## Hypothesis Test Summary
Two-proportion z-test (one-tailed, α=0.05) on paid conversion: **3.19% → 7.04%, +121%, z=3.26, p=0.0005 → reject H0.** Full funnel also significant. Detail: `analysis/hypothesis_test_notes.md`.

## Guardrail Metrics Considered
Support-ticket rate (**14.8% → 24.8%, p<0.001 - risk**), revenue per converted user (**₹1,630 → ₹770 - quality dilution**), refund rate (0.0%→0.42%, ns), engagement (+5.9, better), days to convert (8.9→6.4, faster).

## Final Recommendation
**LAUNCH, with a support-capacity plan and revenue-quality monitoring**, and iterate on the Basic plan and West region where lift is negligible. Free-plan users drive most of the gain. Full reasoning in `outputs/recommendation_memo.md`.

## Assumptions & Limitations
30-day outcome window (no LTV/retention); only 72 total conversions (small segment cells); support spike may reflect onboarding confusion as well as volume; revenue right-skewed. Causal claims hold within this experiment only.

## Repository Structure
```
part2_kpi_experiment/
├── data/        campaign_experiment_data.xlsx
├── analysis/    experiment_analysis.xlsx, hypothesis_test_notes.md
├── outputs/     kpi_tree.png, experiment_summary.xlsx, recommendation_memo.md
├── screenshots/ summary_metrics.png, hypothesis_test_output.png, kpi_tree_preview.png
└── README.md
```

## Screenshots Included
`summary_metrics.png` (Control vs Treatment table), `hypothesis_test_output.png` (test evidence), `kpi_tree_preview.png` (KPI tree).

## Reproducibility (run the code yourself)
I built this in **`code/Part2_Experiment_Analysis.ipynb`** (Jupyter via Anaconda). To reproduce it, open the notebook and choose **Kernel → Restart & Run All**. It reads `data/campaign_experiment_data.xlsx`, rebuilds `experiment_analysis.xlsx`, `experiment_summary.xlsx` and the `kpi_tree.png` diagram, and runs the two-proportion z-test and Welch t-tests live. The final line prints `conversion 3.19% -> 7.04% (+3.85pp, one-sided p=0.00055)`. The `summary_metrics.png` and `hypothesis_test_output.png` in `screenshots/` are my own captures. A plain-Python version (`code/run_experiment_analysis.py`) is included too.
