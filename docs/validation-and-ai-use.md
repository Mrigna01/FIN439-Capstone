# Validation and AI use

## Capstone manual AI run

On December 5, 2026 (Eastern time), I used ChatGPT through the manual fallback to extract terms from the fictional DUOL amendment. Purdue GenAI Studio API credentials were unavailable for this run. I did not record a specific ChatGPT model version. I pasted the actual JSON into the app, which checked the terms against the source and held sizing until I confirmed them. [Exact prompt](ai-amendment-evidence-template.md#exact-prompt-sent) · [Original ChatGPT response](ai-amendment-evidence-template.md#actual-response-received)

I checked whether the extracted 25 bp loss budget applied to the DUOL position or to the whole portfolio. The source says “25 basis points of total portfolio NAV,” which supports the extracted value of `25` and the unit `bp_nav`. I accepted the extraction as returned and confirmed it against the source in the app. [Source passage and student check](ai-amendment-evidence-template.md#relevant-source-passage)

After confirmation, the app sized the hypothetical allocation at **1.0606% DUOL** for committee paper review, funded from VT. The **25 bp NAV-loss budget** bound, equivalent to **$2,500** on $1 million of NAV. The ETF-only baseline was 75% SGOV and 25% VT. The illustrative candidate held 75% SGOV, 23.9394% VT, and 1.0606% DUOL. Funding and trades remained prohibited under the fictional amendment. [Confirmed app result](manual-ai-result.png)

## Separate Purdue API smoke check

On December 6, 2026, at 02:21:24 UTC, one call to Purdue GenAI Studio using the configured local environment returned a response that passed `validate_extraction()`. The returned model identifier and raw reply were not retained in the smoke record. The check stopped before source confirmation or sizing and did not run a portfolio scenario. The December 5 ChatGPT manual run remains the documented student source challenge. [API implementation](../amendment_ai.py#L68) · [Validation guard](../amendment_ai.py#L105)

## Separate restriction-review case

The new fictional case asks the model to interpret the additional payment-impact language and propose a question for a human reviewer. Purdue GenAI Studio’s retained response identifies the treasurer’s judgment and the insufficiency of an informal investment-team assurance. The guard verifies JSON shape, bounds on text length and an exact source match. If the model quotes the full source verbatim, the app shows the exact additional passage alongside the unverified interpretation and question. It blocks sizing for that case because the judgment is unresolved. The app has no control to clear that restriction. The original prompt, source, confirmation path and deterministic sizing are preserved. [Exact Purdue prompt and response, guard disposition, and student source check](ai-restriction-review.md)

## Capstone AI use and disposition

| Interaction | Tool and use | Disposition |
|---|---|---|
| December 5–6, 2026 | Codex assisted repository review, integration, validation, test fixtures, and drafting. Model version is unrecorded here. | Routine deterministic tests and evidence reconciliation checked the work. The locked prediction was student-authored with AI closed. The student approved both committee recommendations. |
| December 5, 2026, Eastern | ChatGPT through Manual fallback extracted the fictional amendment. No specific model version was recorded. | I checked the whole-portfolio NAV denominator and accepted the response as returned. |
| December 6, 2026, UTC | Purdue GenAI Studio ran a separate API extraction smoke check. | The response passed the guard. It was not used in sizing or in the locked run. |
| December 6, 2026, UTC | Purdue GenAI Studio (`gpt-oss:120b`) interpreted a separate treasurer restriction. | The full-source quote matched verbatim and the app displayed the relevant clause with the model’s question. Sizing was blocked. The student agreed with the treasurer’s role and rephrased the question to ask whether the allocation could affect the next payment. |

## AI prompt evidence and reflection

The exact [ChatGPT extraction prompt and response](ai-amendment-evidence-template.md#exact-prompt-sent) and [Purdue restriction prompt and response](ai-restriction-review.md#exact-prompt-sent) are retained with the source checks. For the same restriction prompt, a [separate ChatGPT comparison](ai-restriction-review.md#same-prompt-comparison-with-chatgpt) was recorded after the videos. This compares two model outputs on the same input. The app and report use a shared calculation engine.

ChatGPT successfully turned the original clause into structured terms with quotes that could be checked. Purdue identified the right decision-maker and the payment issue, but quoted more text than requested and made the review question stronger than the source. The quote guard verified attribution. The human source check resolved what the text actually required. The response supplied no authority to override the treasurer restriction.

## Data redistribution boundary

The frozen third-party inputs include Yahoo Finance quotes and Invesco capital-market assumptions. Yahoo Finance's data-provider notice prohibits redistribution. This repository has no documented separate redistribution permission for its Yahoo archives or the Invesco inputs. The checked-in data are a reproducibility record for the classroom analysis, and public reuse of those data requires permission or replacement with appropriately licensed inputs. [Yahoo Finance data notice](https://help.yahoo.com/kb/finance/article-exchanges-data-delays-sln2310.html) · [Forward input provenance](../data/forward-assumptions.json)

## Financial sensitivity follow-up

The forward optimizer selects 10% SGOV, 75% USIG, and 15% VT at 5.51% modeled net. That mix falls outside the historical 70–90% SGOV monitoring range and has a materially different credit exposure. The historical range is a monitoring reference for the paper pilot. Raising the illustrative inflation input from 2.50% to 3.70% raises the CPI-plus-3% hurdle from 5.50% to 6.70%. Holding the nominal forward estimates fixed, the paper pilot misses by 2.58 percentage points and the forward-selected mix misses by 1.19 points. This sensitivity re-screens the two reported portfolios at the higher hurdle. The funding hold still applies. [Forward portfolios](../data/forward-output.md)

## Capstone routine verification

The previously executed capstone suite passed 34 tests on Python 3.13.18. Handwritten fixtures exercised the confirmation gate, rejected unsupported or contradictory inputs, and covered the API failure path with a mocked client. The offline sizing report used fixed illustrative terms. [Routine tests](../tests/test_amendment.py) · [Fixture](../tests/fixtures/amendment-extraction.json) · [Offline sizing report](../data/amendment-output.md)

### README-only cold check

On December 5, 2026, Eastern time, a disposable copy of published commit `1d5c4443fdc8dc9647237946e07ba6880dc478a4` used the revised draft README and a new Python 3.13.18 environment on macOS. Dependency installation succeeded. A localhost Streamlit server started, its root page and health endpoint responded, and the app opened through Streamlit AppTest without an API key. The initial automated suite had one first-render test timeout at 15 seconds. A rerun in the same clean environment passed all **34 tests** without changes. Cold first render can therefore take longer than the test timeout on this machine.

The two README report commands reproduced the saved amendment and forward outputs byte for byte. A separate AppTest check pasted the saved genuine JSON in Manual fallback, observed no candidate before confirmation, then confirmed the displayed **1.0606%** maximum DUOL weight and **$2,500** modeled loss. The test used the restored 74% gross margin. The published locked scenario was not rerun.

### Final pre-recording cold check

Codex executed this cold check in a disposable environment.

A new disposable copy of published commit `f25ffe352c9a28b8e709c099a18ddf0b6c44021a` used the local app revisions and the README’s Python 3.13.18 and virtual environment commands. Dependency installation and the localhost Streamlit health and root checks succeeded in about 16 seconds. The first health poll arrived before the listener started and the retry succeeded. With no API key, AppTest rendered the default decision, replayed the original genuine ChatGPT JSON to **1.0606% DUOL** after confirmation, and displayed the retained genuine Purdue restriction finding with sizing blocked. All **38 tests passed** in 4.65 seconds. Historical, forward, and amendment reports matched their saved outputs byte for byte. Total elapsed time was about 39 seconds. The locked run was reviewed from published artifacts. [Run commands](../README.md#run-locally) · [Visible baseline output](../data/amendment-output.md)

### Cross-component test

A routine fixture replaces the quote-basis metadata with “adjusted close” while keeping the original ETF comparison and mandate tables available. The app blocks DUOL sizing and reports that an unadjusted USD-per-share close is required. This tests the interface between the valuation reference price and portfolio sizing. [Test](../tests/test_amendment.py#L52)

## Capstone Locked Changed-Input Record

The student locked the AI-off prediction on GitHub before the reported December 6, 2026, 02:08 UTC execution. The run changed only the 2030 gross-margin base input from 0.74 to 0.72 (74.0% to 72.0% of revenue). The Low-case margin moved from 73.0% to 71.0%. Both runs used the saved, source-confirmed response through Manual fallback. [Immutable prediction commit](https://github.com/Mrigna01/FIN439-Capstone/commit/5f95493775bff1a00dd120bcb93c9ca1e2225224) · [Result record](capstone-locked-result.md) · [Baseline screenshot](locked-baseline.png) · [Changed-run screenshot](locked-changed-result.png)

| Prediction | Observed comparison |
|---|---|
| Low-case value near $106, down roughly 7% | $114.20 → $106.33 per share, down 6.89% using displayed values |
| Downside near 29% | 23.57% → 28.84% against the unchanged $149.42 close |
| DUOL paper weight near 0.87% of NAV, with VT taking the difference | DUOL 1.0606% → 0.8668% and VT 23.9394% → 24.1332%, an offset of 0.1938 percentage points |
| NAV-loss budget binds above 12.5% downside, with 25.00 bp ($2,500) stressed loss | 28.84% was above 12.5%. The loss budget still bound, with 25.00 bp ($2,500) stressed loss |
| Positive weight, issuer screen passes, paper-review action stays the same | The candidate remained positive, passed the modeled issuer screen under stated assumptions, and remained eligible for paper review only |

The result supports the stated directions and approximate magnitudes. The baseline screenshot is cropped to sizing and loss. Other baseline figures are corroborated by the saved sizing output and manual AI evidence. The screenshots do not show separate EBIT, FCFF, or terminal-value outputs. The changed run establishes passage of the displayed paper-review screens. The amended portfolio’s annual return hurdle, liquidity, permissions, and turnover remain unresolved. The published assumptions file retains the 0.74 base value. [Baseline sizing output](../data/amendment-output.md) · [Confirmed manual run](manual-ai-result.png)

## Week 15 claim-to-evidence map

| Claim and decision use | Component and source/as-of | Convention and units | Output and verified evidence | Owner and reversal trigger |
|---|---|---|---|---|
| Retain the ETF-only paper pilot | Campus engine. USD adjusted ETF closes through Sep. 30, 2026, retrieved Oct. 22. Nov. 17 historical case. | Annualized arithmetic total-return proxy net of 10 bp additional annual cost. Weights and reserve share of NAV. | 75% SGOV / 25% VT, 5.66% modeled net, 75% eligible reserve. Historical output and constraint tests reproduce. [Historical output](../data/decision-output.md) | Analyst and committee. Review if the pilot fails its return or reserve rule or the signal is unavailable or nonpositive. |
| Hold funding | Fixed ETF allocation on the Nov. 19, 2026 forward estimates and operational evidence. | Nominal annual net return, 5.50% hurdle. Liquidity in business days and turnover as share of NAV. | 4.12% net for the fixed pilot. Scholarship payment schedules are illustrative. Operational readiness stays open. [Forward output](../data/forward-output.md) | Treasurer and committee. Revisit funding with refreshed inputs that support the return hurdle and independently verified payment, execution and permission checks. |
| Size only a hypothetical DUOL paper candidate after source confirmation | Sep. 21, 2026 DUOL DCF and close, Nov. 19 replay. Dec. 5 Eastern genuine manual run. | USD per diluted share compared with unadjusted USD close. Loss and position limits use total portfolio NAV. | $114.20 vs. $149.42, 23.57% downside, 1.0606% DUOL, 25 bp ($2,500) loss binding. Original confirmed run reproduces. [Manual evidence](ai-amendment-evidence-template.md) | Analyst verifies quote and inputs. Committee owns authority and limits. Withdraw the candidate on invalid or stale inputs, unresolved terms, or a failed issuer screen. |
| A weaker operating assumption changes size while the paper decision holds | Dec. 6, 2026 UTC locked record. Changed 2030 gross margin from 74% to 72% of revenue. | Low-case USD/share, stock downside and position fraction of portfolio NAV. | $106.33, 28.84%, 0.8668% DUOL. Budget still binds and paper review remains the displayed action. The screenshots establish the displayed screens only. [Locked evidence](capstone-locked-result.md) | Student owns the locked record. Withdraw this sensitivity claim if source assumptions or saved results fail reconciliation. |
| Approve supervised paper review only | App and guards as verified in the pre-recording cold run, original manual check, and separate Dec. 6 UTC restriction response. | Exact source evidence and human confirmation for original terms. Quote and format checks only for the new interpretation. | Adjusted quote fixture blocks DUOL and preserves ETF checks. Genuine restriction replay shows the question and remains blocked. [Tests](../tests/test_amendment.py) · [Restriction finding](ai-restriction-review.md) | Reviewer checks meaning and committee owns scope. Suspend paper use on accepted bad inputs, bypassed confirmation, or failed cold reproduction. No funded mandate claim. |

## Interface audit

| Interface | Expected contract | Observed input and handling | Decision consequence |
|---|---|---|---|
| DUOL FCFF `low_valuation()` and `load_close()` → `review()` | Same DUOL entity, positive finite USD per share, unadjusted close and identical Sep. 21 valuation and quote date at or before the replay. Explicit frozen Low case and archived model version. | Close matched from Nasdaq and Yahoo archives. $114.20 Low and $149.42 close give `max(0, 1 − low / close)`. The loss is a dimensionless scenario fraction, with no frequency or annualization. Bad basis, date, or positive-value checks block the DUOL path. Adjusted-basis rejection is tested. [Interface code](../amendment.py) | Wrong basis can distort the denominator and paper weight. ETF baseline remains available when DUOL evidence is rejected. |
| Confirmed amendment and downside → paper-size rule | Original case authorizes hypothetical review, cap as % of total NAV, budget as bp of total NAV, both converted to decimal fractions. Confirmed quotes and conditions must match the source. | Min of available VT, direct cap and budget divided by positive downside. Verified cases preserve the ETF checks and reassign weight from VT. Missing, contradictory, unconfirmed or invalid terms give no sizing authority. | Protects the reserve and keeps trade and funding permissions outside the app. |
| Restricted prose → human review | Model identifies the condition and provides a verbatim quote. Additional restriction stays unresolved. | The guard matches the source exactly and bounds the output shape. Interpretation and proposed question remain subject to human review. This case returns no terms to the sizing function, including after a case switch. | A fabricated quote is rejected. Even a genuine accepted quote cannot clear the block. |

## Three-item failure budget

| Priority | Failure mode and decision impact | Decisive test and status | Response and owner |
|---:|---|---|---|
| 1 | DUOL quote/date basis, stale valuation, or wrong scenario distorts downside and the sizing limit. | Adjusted-quote rejection and frozen output reproduction verified. A funded review would require independently refreshed matched-date sources and sensitivity checks. | Analyst blocks the candidate on mismatch and refreshes evidence before any new mandate decision. |
| 2 | Misread amendment terms, stale confirmation or an unresolved restriction permits a paper proposal that should stay blocked. | Fixtures cover source/units/authority errors and case switching. Genuine restriction replay displayed a blocked result. The student checked the interpretation and narrowed the question to possible payment impact. | Analyst compares the quoted clause and model interpretation. Treasurer owns payment-impact judgment. Committee owns any new authority. |
| 3 | A modeled allocation is mistaken for evidence of funding readiness. | Forward shortfall verified. Five-day liquidity, payout readiness, permissions, cumulative turnover and amended annual return require actual evidence. | Treasurer reconciles dates, balances, permitted orders and costs. Committee maintains funding hold until these checks and the forward hurdle are resolved. |

## Evidence inherited from Project 2

The sections below document the original ETF project, including its earlier cost experiment, cold run, and AI use. The capstone uses the November 19 evidence replay for the amendment review. [Project 2 source commit](https://github.com/Mrigna01/FIN439-Campus-Reserve/commit/463184effb38276722e7e81398e39d625860256c)

### Data and decision boundary

The fictional case decision is dated November 17, 2026. The frozen [CSV](../prices.csv) has 61 aligned USD observations per fund from September 30, 2021 to September 30, 2026. The [archive metadata](../data/prices_source.json) records October 22, 2026 at 19:41:10 UTC as retrieval time and preserves the source query URLs and per-fund records. The loader compares each CSV value and trading date against both the combined source rows and ticker-specific metadata. It rejects gaps, duplicates, nonpositive or nonfinite prices, unexpected funds and zero sample variation. There is no filling, interpolation or live refresh.

| Fund | Exposure and model use | Sources |
|---|---|---|
| SGOV | Very short U.S. Treasuries, the primary reserve proxy; future yield is sensitive to reinvestment rates | [iShares prospectus](https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-0-3-month-treasury-bond-etf-2-28.pdf) · [Yahoo history](https://finance.yahoo.com/quote/SGOV/history/) |
| SCHR | Intermediate U.S. Treasuries, eligible under the classroom rule with more duration exposure than SGOV | [Schwab](https://www.schwabassetmanagement.com/products/schr) · [Yahoo history](https://finance.yahoo.com/quote/SCHR/history/) |
| USIG | USD investment-grade corporate credit, the bond side of the benchmark | [iShares](https://www.ishares.com/us/literature/fact-sheet/usig-ishares-broad-usd-investment-grade-corporate-bond-etf-fund-fact-sheet-en-us.pdf) · [Yahoo history](https://finance.yahoo.com/quote/USIG/history/) |
| VT | Broad global equity, the benchmark growth sleeve and source of the review signal | [Vanguard](https://investor.vanguard.com/investment-products/etfs/profile/vt) · [Yahoo history](https://finance.yahoo.com/quote/VT/history/) |

The parser uses the last observed adjusted close of each month. Monthly simple return is current adjusted close divided by previous adjusted close, less one. The default first return is October 29, 2021; the 36-return window begins October 31, 2023. Return is the arithmetic monthly mean times 12, covariance uses monthly sample risk scaled by 12, and portfolio volatility is the square root of the weight-covariance-weight product. There is no compounding or distribution cash-flow simulation. Adjustments account for distributions and splits. Historical fund prices already reflect fund-level operating expenses. Subtract the separate annual cost in basis points once from each portfolio’s estimate. The 10 and 30 bp cost cases are explicit budgeting assumptions. They do not represent prices quoted by a broker or custodian.

The 2.50% inflation input is inherited from the lab and isolates portfolio effects. The BLS CPI measures changes in consumer prices. The case assumption is not a BLS forecast. The historical 3.72% SGOV and 11.90% VT arithmetic estimates are descriptive. Treasury reinvestment, equity drawdowns and the differing sample windows argue against underwriting either estimate as a forward rate. Before funding, obtain current Treasury reinvestment yields, an approved forward equity assumption and executable cost estimates. The benchmark is a fixed Lab 14 comparison of global equity and corporate credit. It omits a dedicated reserve sleeve by construction. [BLS CPI](https://www.bls.gov/cpi/) · [Original benchmark](https://github.com/Mrigna01/FIN439Project2/blob/15a6d0a3dd1bf883e264aa1d3a0f18596ad5c03b/lab14.md)

As a cross-check, the U.S. Treasury's September 30, 2026 coupon-equivalent yield for a 13-week bill was 4.13%. That is a relevant reinvestment reference for SGOV's short maturity, with a different measurement basis than its 3.72% five-year historical fund estimate. The October 14 BLS release reported September 12-month CPI-U inflation of 3.7%, above the 2.50% case input. That realized reading is not a five-year inflation expectation. The comparisons explain why the modeled hurdle and historical returns should be reviewed before allocating capital. Neither source feeds the optimizer. [Treasury September 2026 bill rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202609&type=daily_treasury_bill_rates) · [BLS September CPI release](https://www.bls.gov/news.release/archives/cpi_10142026.htm)

### Point-in-time data card

- **Feature and source.** Real VT USD adjusted-close ratio over 12 months, less one, from the same archived Yahoo snapshot. It is a total-return proxy.
- **Observation and availability.** September 30, 2025 to September 30, 2026. The archived series was verified available October 22, 2026 at 19:41:10 UTC. The date-based gate treats October 22 as an end-of-day cutoff, 22 calendar days after the last observation. No earlier availability is assumed.
- **Cutoff and missing values.** At the November 17 cutoff, the signal is 16.45%. Before archive availability, the app refuses to evaluate the price vintage; fewer than 13 observations produce no signal. Missing, malformed or misaligned data stop evaluation.
- **Decision role.** Positive trend allows the paper recommendation to proceed if modeled rules pass. A nonpositive or missing trend puts the decision on hold. This simple review gate is a case design choice. It has no role in the optimizer or return forecasts. The single vintage cannot establish how provider-adjusted history looked on earlier dates, a predictive edge, or an investable backtest.

### Stress evidence

The [generated report](../data/decision-output.md) uses the same engine as the app. One change at a time is applied to the 60-return, 10 bp, 4%-reserve case. The fixed check answers whether the original pilot survives; the fresh search answers whether a different five-point allocation qualifies. Lower VT estimates and higher costs separately fail the original mix. The 36-return window keeps the original feasible and changes the lowest-risk weights. The 80% reserve stress has no feasible result. Five-day liquidity, account permissions, and annual cumulative turnover remain unestablished across the scenarios.

<a id="locked-changed-input-record"></a>

### Project 2 Locked Changed-Input Record
Authored at (UTC): 2026-11-19T22:23:08Z 

Input change:
Additional annual cost increases from 10 bp to 17 bp. All other default inputs remain fixed.

Expected fixed-weight net return:
I expect net return to decrease by 0.07 percentage points, from approximately 5.66% to 5.59%, because the additional annual cost increases by 7 basis points.

Expected optimized allocation and risk:
I expect the allocation to remain 75% SGOV and 25% VT, with annual volatility around 3.82%. The original minimum-volatility portfolio should still meet the return target, and the uniform cost increase does not change the risk estimates.

Decision threshold:
The net-return target is 5.50%. I expect the original portfolio to remain above it, with a smaller cushion of approximately 0.09 percentage points.

Expected committee action:
I would continue the paper pilot with funding held. The modeled return and reserve checks should still pass, but forward return assumptions and operational mandate checks still need verification.

I wrote this prediction with AI off and committed it before running the 17 bp scenario.

Prediction snapshot:
https://github.com/Mrigna01/FIN439-Campus-Reserve/commit/27d745222fe4b6c37c0058303c4ae071a6f1e398

#### Actual results and comparison

Execution timestamp recorded before run (UTC): 2026-11-19T22:41:22Z
Elapsed time: 0.073 seconds

The 17 bp report ran from the Campus Reserve repository using Python 3.13.18 in the original lab project's virtual environment (`FIN439Project2/.venv`).

Command:
`python report.py --cost-bp 17 > data/locked-cost-result.md`

Actual result:
Increasing annual cost from 10 to 17 bp reduced the
original portfolio’s estimated net return from 5.66%
to 5.59%, a decrease of 0.07 percentage points.
The optimized allocation remained 75% SGOV and 25% VT.
Annual volatility remained 3.82%, and eligible reserves
remained 75%. Feasible grid allocations decreased
from 392 to 380 out of 1,771.

Comparison with prediction:
The result matched the locked prediction. The uniform
cost increase reduced net return without changing estimated
risk. The original minimum-volatility allocation still
passed the return hurdle, so it remained the selected mix.

Decision impact:
Continue the paper pilot with funding held. The estimated
net return remains approximately 0.09 percentage points
above the 5.50% target. Operational mandate checks and
forward return assumptions still need verification.

Evidence:
[Actual experiment output](../data/locked-cost-result.md)
[Default baseline](../data/decision-output.md)

### Execution and cold run

On November 17, 2026, Codex ran an authenticated fresh clone of [the app evidence commit](https://github.com/Mrigna01/FIN439-Campus-Reserve/commit/932aab6a1d71fe7de4fd93e05a998ab4f4e66306) in a disposable folder on macOS ARM64. Python 3.13.18 and Streamlit 1.67.0 were used. The clean run found no setup failure and tested the README procedure with the supported interpreter on PATH. The [original run record](https://github.com/Mrigna01/FIN439-Campus-Reserve/blob/27d7452/docs/validation-and-ai-use.md) identifies this as an agent run.

| Command or check | Result | Wall time |
|---|---|---:|
| `git clone` | New folder from the private GitHub remote | 0.59 s |
| `python3.13 -m venv .venv` | Created an independent environment | 1.75 s |
| `python -m pip install -r requirements.txt` | Installed successfully | 10.59 s |
| `python -m unittest discover -s tests -v` | 10 passed, including interactive Streamlit default, cost and reserve checks | 13.32 s |
| `python report.py` followed by `cmp` | Regenerated report matched checked-in output byte for byte | 0.06 s for regeneration |
| `python -m streamlit run app.py` headless on localhost | Health endpoint and root page returned successfully | 0.60 s to health response |
| Whole cold run | Passed | 27.53 s |

The earlier development run caught Streamlit resolving the test script path relative to the test file. Resolving the app path from the project root fixed it. The fresh run covered exact cost and reserve boundaries, the two baseline failures, weight validity, a hand-worked covariance example, bad price inputs, exclusion before vintage availability, an infeasible reserve floor, and report/app agreement on decision numbers.

### Operational mandate evidence (November 19, 2026)

The [Campus mandate](https://github.com/Mrigna01/FIN439Project2/blob/15a6d0a3dd1bf883e264aa1d3a0f18596ad5c03b/lab13.md#project-2--own-client-mandate) specifies $10,000 quarterly, cash or daily-liquid government securities for reserves, at least 90% redeemable within five business days, an 8% aggregate company cap with cash, U.S. Treasury and diversified-fund exemptions, and annual rebalancing with approval when annual turnover is above 25%. It supplies neither actual dates nor actual account holdings, orders or permissions.

The [saved evidence](../data/operational-evidence.json) records source URLs, measurement dates, collection date and fund classifications. The [generated operational report](../data/decision-output.md#operational-mandate-evidence) shows the assumptions, calculated tables and next actions using the same functions as the app. This operational review is dated after the original portfolio decision and does not enter the point-in-time signal or portfolio search. The dated facts support the screening inputs. A normal payout schedule under a weekday calendar, a diversified-fund exemption interpretation and a no-flow rebalance are conditional. A historical volume screen uses mixed measurement windows and demonstrates trade scale without establishing execution or cash access.

The standalone payment illustration deducts opening cash from its own USD 1 million balance and applies the selected ETF weights to the remainder. Initial eligible securities are a subset of that invested balance. The main portfolio remains fully invested in ETFs, and its allocation, return, risk, reserve dollars, turnover and liquidity are independent of the illustration. The schedule does not establish payment readiness for the main portfolio.

Before funding, confirm the scholarship calendar, available balances and custodian cutoffs; confirm the issuer exemption interpretation and refresh holdings; reconcile cumulative turnover and annual review with a trade and flow ledger; and obtain execution and account permission evidence. Retain the paper pilot and funding hold.

Local automated verification in the original lab virtual environment passed all 10 pre-change tests and all 17 post-change tests. The expanded suite exercised cash timing and sale losses, incomplete issuer mapping, the exact turnover boundary and changes to the Streamlit controls. The generated default report matched the saved report byte for byte.

### Forward assumptions (November 19, 2026)

The [source record](../data/forward-assumptions.json) and [separate forward report](../data/forward-output.md) distinguish the input vintages, publication information, retrieval and analysis dates. Invesco’s USD arithmetic index total returns are used as nominal before-fund-expense proxies. The inputs deduct the provider expense ratios once. SGOV and SCHR use the older nearer-term-maturity index categories, while USIG and VT use the newer broad corporate and global equity estimates. The November 18 bill yield and dated fund yields are cross-checks. The optimizer uses historical ETF covariance and retains the 2.50% case inflation assumption and 5.50% net annual screen. A modeled pass cannot demonstrate rolling five-year CPI + 3% performance.

The base retains 10 bp of recurring additional annual costs. The 0 and 30 bp scenarios bracket that assumption. Schwab’s April 2026 retail pricing guide informs the commission illustration. The separate 5–20 bp spread/slippage range is an analyst assumption per dollar traded and is excluded from annual returns. Custody, advisory fees, execution and account terms remain unverified. The November 17 signal is displayed only as historical evidence. The forward screen holds funding pending updated monitoring and resolution of operational checks.

### Material AI uses

| Date | Tool and exposed information | Use and disposition | Check |
|---|---|---|---|
| 2026-11-17 | ChatGPT through Codex (GPT-6.2-Sol, default) | Adapted lab code, introduced uniform client cost, rule verdicts and common stress execution. Qualified the old pilot as paper-only. | Independent two-asset risk calculation, exact-boundary and cost tests, and app/report comparisons. |
| 2026-11-17 | ChatGPT through Codex (GPT-6.2-Sol, default) | Checked the prior assumption that an unchanged VT stress allocation was adequate. The earlier gross-style test left 5.51%; the modeled 10 bp base charge moves the same fixed stress to 5.41%. | Generated report and fixed-weight stress test; reviewed the original Lab 15 outputs. |
| 2026-11-17 | ChatGPT through Codex (GPT-6.2-Sol, default) | Adapted the lab cutoff concept to the real archived VT series, drafted supporting documents and recording scripts. | Tested archive cutoff and checked the GitHub commit objects and date order. |
| 2026-11-19 | ChatGPT through Codex. Exact model/version unrecorded. | Reviewed the original mandate and official fund and settlement sources. Implemented the operational schedule, issuer bound, turnover and liquidity screens plus their tests and documentation. Used dated fund evidence and explicit fictional starting conditions. | Baseline and expanded automated tests, saved report comparison and Streamlit control checks. This operational review was AI-assisted. |
| 2026-11-19 | ChatGPT through Codex. Exact model/version unrecorded. | Researched and documented the forward return proxies and cost references, integrated the optional scenario through the existing engine, and added regression and scenario tests. | Checked publication and measurement dates and arithmetic versus geometric columns. Compared app and generated output. |
