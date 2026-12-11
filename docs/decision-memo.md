# Decision memo — Campus Scholarship Reserve

I used Codex to integrate my prior projects, build and test the app and its review controls, and draft materials. I used ChatGPT for the original manual amendment extraction and Purdue GenAI Studio for a separate restriction review.

The analysis and the decision are mine. This project is for education, not investment advice.

**To:** Scholarship Reserve Investment Committee

**Decision scope:** Fictional $1 million reserve, frozen November 19, 2026 evidence replay

The reserve size, seven-year horizon, $10,000 quarterly payout, and CPI-plus-3% objective were student-selected assumptions for the fictional Project 2 client. The $1 million scale makes NAV limits easy to translate into dollars. The quarterly payout represents $40,000 per year, or 4% of starting NAV. Seven years gives the case a multi-year planning horizon, and CPI plus 3% represents the real-growth objective. These are classroom design choices. [Original case mandate](https://github.com/Mrigna01/FIN439Project2/blob/15a6d0a3dd1bf883e264aa1d3a0f18596ad5c03b/lab13.md#project-2--own-client-mandate)

## 1. Financial action — retain the ETF-only paper pilot and hold funding

Keep the **75% SGOV / 25% VT** paper pilot and keep DUOL outside scholarship payment funding. The historical model estimates **5.66% net** with **75% eligible reserves**. The fixed allocation’s forward estimate is **4.12% net**, below the **5.50% annual screen**. That screen approximates the rolling five-year CPI-plus-3% objective. The committee should retain the paper baseline and keep funding on hold while the return case and payment readiness are evaluated. [ETF historical and scholarship checks](../data/decision-output.md) · [Forward screen](../data/forward-output.md)

The forward optimizer selects 10% SGOV, 75% USIG, and 15% VT at 5.51% modeled net. That mix falls outside the historical 70–90% SGOV monitoring range and has a materially different credit exposure. The historical range is a monitoring reference for the paper pilot. Raising the illustrative inflation input from 2.50% to 3.70% raises the CPI-plus-3% hurdle from 5.50% to 6.70%. Holding the nominal forward estimates fixed, the paper pilot misses by 2.58 percentage points and the forward-selected mix misses by 1.19 points. This sensitivity re-screens the two reported portfolios at the higher hurdle. The funding hold still applies. [Forward portfolios](../data/forward-output.md)

Under the **fictional** amendment, validated and source-confirmed terms allow a hypothetical candidate to be brought for paper review. The DUOL Low-case value is **$114.20** against the **$149.42** September 21 unadjusted close, or **23.57%** downside. The illustrative 2% direct cap is looser than the **25 bp** budget on total portfolio NAV. The result is **1.0606% DUOL**, funded from VT, leaving **23.9394% VT** and **75% SGOV**. The stress uses **25.00 bp ($2,500)**. It marks DUOL to its Low-case value with other holdings held flat. [Confirmed manual run](ai-amendment-evidence-template.md) · [Sizing output](../data/amendment-output.md)

**Reversal triggers.** Review or stop the ETF pilot if the approved allocation fails the applicable reserve or return rules or the monitoring signal is unavailable or nonpositive. Consider a funded allocation only after refreshed forward assumptions and costs support the net hurdle and the treasurer verifies the payout calendar, available balances, execution, permissions and turnover. For any DUOL proposal, require actual mandate authority, a refreshed quote and valuation, approved sizing limits and a passing issuer screen. Withdraw a paper candidate if these paper-screen inputs or approvals fail. Keep the amended portfolio’s annual return, liquidity, permissions and turnover open until verified.

## 2. System verdict — approve for supervised paper review

Approve the system for **supervised paper review and comparison of frozen scenarios**. Require the reviewer to verify source quotes before accepting extracted terms. The one-input test moved 2030 gross margin from 74% to 72% of revenue, lowered Low-case value from **$114.20 to $106.33**, and reduced illustrative DUOL size from **1.0606% to 0.8668%**. The loss budget still bound and the paper action held. The evidence supports the displayed downside and issuer screens. The broader prediction about every model check reaches beyond the screenshots. The cross-component test also shows that an adjusted quote blocks DUOL sizing while the ETF screen stays available. [Locked result](capstone-locked-result.md) · [Validation](validation-and-ai-use.md)

**Reversal triggers.** Withdraw paper-use approval if a clean run cannot reproduce the visible output, if the quote or amendment guard accepts contradictory inputs, or if data or mandate changes invalidate the replay. Restore approval after the failure is diagnosed, corrected and independently retested. This system cannot establish live market readiness, the probability of the Low case, or funded mandate compliance. A funding workflow would need a separate approval with current evidence and operational controls.
