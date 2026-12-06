# Capstone Locked Changed-Input Result

- **Executed (UTC):** 2026-12-06T02:08Z
- **Locked prediction:** [Prediction committed before execution](https://github.com/Mrigna01/FIN439-Capstone/blob/5f95493775bff1a00dd120bcb93c9ca1e2225224/docs/capstone-locked-prediction.md)
- **Baseline:** [Baseline commit](https://github.com/Mrigna01/FIN439-Capstone/commit/7c582a8bb9312860a1b08e577654ce7e43ed4e3a)
- **Evidence:** [Baseline screenshot](locked-baseline.png) · [Changed-run screenshot](locked-changed-result.png)

## Input change

In `duol/data/assumptions.csv`, I changed the `base_value` in the `gross_margin,2030` row from `0.74` to `0.72`, or 74.0% to 72.0% of revenue. The Low case subtracts one percentage point, so the 2030 gross margin used in that scenario moved from **73.0% to 71.0%**.

I held all other model assumptions, the $149.42 unadjusted DUOL close, the ETF settings, and the fictional amendment fixed. I reused the same saved AI response through Manual fallback and confirmed it against the same amendment in both runs.

```sh
env -u GENAI_API_KEY .venv/bin/python -m streamlit run app.py
```

## Results

| Output | Baseline | Changed run |
|---|---|---|
| DUOL Low-case value per share | $114.20 | $106.33 |
| Modeled DUOL downside vs. $149.42 close | 23.57% | 28.84% |
| Maximum DUOL paper weight | 1.0606% of NAV | 0.8668% of NAV |
| VT weight in the paper candidate | 23.9394% | 24.1332% |
| Binding limit | NAV-loss budget | NAV-loss budget |
| Stressed NAV loss | 25.00 bp ($2,500) | 25.00 bp ($2,500) |
| Aggregate issuer screen | Passes under stated assumptions | Passes under stated assumptions |
| Illustrative committee action | Bring the candidate to committee for paper review | Bring the candidate to committee for paper review |

## Comparison with my locked prediction

The results matched my prediction in direction and committee action. Lowering the 2030 gross margin reduced the Low-case DUOL value and increased the modeled downside. With the NAV-loss budget fixed at 25 bp, the app reduced the maximum DUOL paper weight from **1.0606% to 0.8668%**.

The loss budget stayed binding because the modeled downside remained above **12.5%**, the point at which a 2% DUOL position would use exactly 25 bp of the portfolio's NAV-loss budget. The candidate still had a positive DUOL weight and passed the modeled issuer screen, so the illustrative action remained **paper review only**. Funding and trades remained prohibited under the fictional amendment.

## Baseline restoration

After capturing the changed-run evidence, I restored the 2030 `gross_margin` `base_value` to `0.74` so the archived inputs match the published baseline.