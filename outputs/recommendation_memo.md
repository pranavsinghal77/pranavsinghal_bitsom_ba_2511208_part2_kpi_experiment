<!-- Author: Pranav Singhal | Student ID: BA2511208 | Course: Certification in Business Analytics with Gen & Agentic AI -->
# Recommendation Memo - Onboarding & Activation Campaign

**To:** Product & Growth Leadership  **From:** Pranav Singhal (Business Analyst)  **Re:** Should we launch the new onboarding experience to all users?

---

## Executive Summary
I tested the new onboarding/activation experience (**Treatment**) against the existing experience (**Control**) on 1,400 users. Treatment **more than doubled paid conversion (3.19% → 7.04%, +121%, p = 0.0005)** and lifted every funnel stage significantly, with higher engagement and faster time-to-convert. However, I also found it **significantly increased the support-ticket rate (14.8% → 24.8%)** and **diluted revenue per converted user (₹1,630 → ₹770)**.

**My recommendation: LAUNCH - with a support-capacity plan and revenue-quality monitoring.** The conversion gain is large, significant, and funnel-wide; the guardrail risks are manageable operational issues, not reasons to block.

## Business Problem
- **Decision:** roll the new experience out to 100% of users, or not.
- **Who it impacts:** all new signups; the growth, product, and support teams.
- **Metric that should improve:** paid conversion rate (North Star).
- **Risks to monitor:** support load, refunds, and revenue *quality* (not just count of conversions).
- **Evidence required before launch:** a statistically significant conversion lift **and** guardrails that do not break.

## North Star Metric
**Paid Conversion Rate** (`converted_to_paid / users`). It sits at the bottom of the activation funnel and is the point where the campaign's intent (better onboarding) becomes revenue. Visit/trial/onboarding rates are **supporting** metrics - they explain *how* conversion moves but are not the business outcome. Revenue is downstream and noisy at 30 days, so it serves as a quality guardrail rather than the headline metric. **Risk of optimizing blindly:** maximizing raw conversion can pull in low-intent users who convert cheaply and then churn or flood support - which is exactly the tension the data shows.

## KPI Tree (see `outputs/kpi_tree.png`)
North Star = Paid Conversion Rate, broken into three primary drivers - **Landing-Page Visit Rate**, **Trial Start Rate**, **Onboarding Completion Rate** - each with two sub-drivers (reach/UX, CTA/friction, activation steps/time-to-value). Five guardrails sit beneath: refund rate, support-ticket rate, revenue per converted user, days to convert, engagement.

## Experiment Result Summary
| Metric | Control | Treatment | Lift | Significant? |
|---|---|---|---|---|
| Landing-page visit rate | 63.6% | 72.4% | +8.8 pp | Yes (p=0.0002) |
| Trial start rate | 25.1% | 29.0% | +3.9 pp | Yes (p=0.049) |
| Onboarding completion | 15.7% | 21.1% | +5.5 pp | Yes (p=0.004) |
| **Paid conversion (North Star)** | **3.19%** | **7.04%** | **+3.85 pp** | **Yes (p=0.0005)** |

## Hypothesis Test Interpretation
I ran a two-proportion z-test, one-tailed, α=0.05: **z = 3.26, p = 0.0005 → reject H0.** The conversion improvement is real, not chance, and the non-overlapping 95% CIs (Control 2.1–4.8% vs Treatment 5.4–9.2%) confirm it. Full detail in `analysis/hypothesis_test_notes.md`.

## Guardrail Analysis
- **Support-ticket rate ↑ 14.8% → 24.8% (p<0.001) - primary concern.** More converts and more activity, but ~10 pp more users need help. Launch must be paired with support staffing/self-serve content or CSAT will fall.
- **Revenue per converted user ↓ ₹1,630 → ₹770 - quality concern.** Treatment converts more *lower-value* users (largely Free-plan), so revenue-per-user is roughly flat (₹52.0 → ₹54.3, not significant) even though conversion doubled. The win is volume, not value.
- **Refund rate 0.0% → 0.42% (p=0.087):** not significant; monitor.
- **Engagement +5.9 (p<0.001)** and **days-to-convert 8.9 → 6.4:** both improve - the experience is genuinely better, not just a conversion trick.

## Segment-Level Insight
- **Free plan:** huge lift (+6.2 pp, 3.1% → 9.3%) - the campaign's engine.
- **Premium:** solid lift (+3.5 pp).
- **Basic plan:** essentially flat (+0.26 pp) - the new flow does little here.
- **West region:** weakest regional lift (+1.7 pp) vs North (+5.4 pp).

## Final Recommendation: **LAUNCH** (with conditions)
1. I recommend rolling out to all users, because the North Star lift is large, significant, and funnel-wide, and net revenue-per-user is not negative.
2. **Condition 1 - Support capacity:** staff up / ship self-serve help before 100% rollout to absorb the +10 pp ticket load.
3. **Condition 2 - Revenue quality:** track ARPU-per-converter and 60/90-day retention; if low-value converts churn, the conversion win erodes.
4. **Condition 3 - Iterate on Basic plan & West**, where lift is negligible - don't assume the gain is universal.

## Risks & Limitations
30-day window only (no long-term retention/LTV); support-ticket spike may reflect onboarding confusion, not just volume; only 72 total conversions, so segment cells are small; revenue is right-skewed (4 outliers retained). Causality holds *within* this test only.

## Next Steps
Define a support-readiness threshold and a 60/90-day retention checkpoint; instrument ARPU-by-segment dashboards; A/B a fix for the Basic-plan flow; phase rollout (e.g., 25% → 50% → 100%) while watching guardrails.
