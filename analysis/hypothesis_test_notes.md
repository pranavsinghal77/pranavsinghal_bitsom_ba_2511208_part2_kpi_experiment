<!-- Author: Pranav Singhal | Student ID: BA2511208 | Course: Certification in Business Analytics with Gen & Agentic AI -->
# Hypothesis Test Notes - Part 2

## Metric Being Tested
I tested the **Paid Conversion Rate** = `converted_to_paid / total users` per group. This is my North Star metric and the one leadership cares about most for the launch decision.

**Why I chose this metric:** the campaign's stated objective is to improve user conversion. Conversion sits at the bottom of the funnel and is the point where engagement turns into revenue, so I treat it as the cleanest single test of whether the new experience achieves its business goal.

## Hypotheses
- **H0 (null):** Paid conversion rate of Treatment ≤ Control. The new onboarding experience does **not** improve conversion (p_T − p_C ≤ 0).
- **H1 (alternate):** Paid conversion rate of Treatment > Control. The new experience improves conversion (p_T − p_C > 0).

## Test Design
- **Test:** I used a two-proportion z-test (independent groups, large samples, binary outcome).
- **Tail:** **One-tailed** (right/"larger"). I only want to launch if Treatment is *better*, so a one-sided test matches the decision I'm supporting. I also report the two-sided p-value for completeness.
- **Significance level:** **α = 0.05**.
- **Decision rule:** if p < 0.05, I reject H0 and conclude Treatment significantly improves conversion.

## Test Inputs
| Group | Converted | Users | Rate |
|-------|-----------|-------|------|
| Control | 22 | 690 | 3.19% |
| Treatment | 50 | 710 | 7.04% |

(After removing 8 duplicate `user_id`s; 1,400 clean users.)

## Test Output
- Absolute lift: **+3.85 pp**; relative lift: **+121%**.
- **z = 3.26**, **one-sided p = 0.00055**, two-sided p = 0.00110.
- Wilson 95% CIs: Control 2.1–4.8%, Treatment 5.4–9.2% - intervals do not overlap.

## Interpretation
p (0.00055) < α (0.05) → **reject H0**. The Treatment group's paid conversion rate is significantly higher than Control. The effect is both statistically significant and commercially large (conversion more than doubles). Every upstream funnel step (landing-page visit, trial start, onboarding completion) also improves significantly (one-sided p ≤ 0.049), so the conversion gain is supported by a consistently stronger funnel rather than a single noisy step.

## Connection to the Business Decision
A significant, large conversion lift is the primary evidence required to launch. However, significance on the North Star is **necessary but not sufficient** - the guardrail tests below determine whether the lift is healthy.

## Guardrail Tests (secondary)
| Guardrail | Control | Treatment | p (two-sided) | Read |
|---|---|---|---|---|
| Support-ticket rate | 14.8% | 24.8% | <0.001 | **Significant increase - operational risk** |
| Refund rate | 0.00% | 0.42% | 0.087 | Not significant |
| Engagement score (t-test) | 57.0 | 62.9 | <0.001 | Significant improvement |
| Revenue per converted user | ₹1,630 | ₹770 | - | Lower per-converter revenue (quality dilution) |
| Avg days to convert | 8.9 | 6.4 | - | Faster (better) |

**Conclusion:** the North Star result strongly favors Treatment, but the support-ticket and revenue-quality guardrails carry real risk and shape the final recommendation (see `outputs/recommendation_memo.md`).
