# Genuine AI amendment review

## Run date, route, tool, and model

- **Run date:** December 5, 2026 (Eastern time)
- **Route:** Manual fallback. Purdue GenAI Studio API credentials were unavailable for this run.
- **Tool:** ChatGPT. I did not record a specific model version.
- **Purpose:** Extract the terms of a fictional DUOL amendment for my review before the app sizes a hypothetical allocation.

## Exact prompt sent

```text
Read the fictional amendment below as source material. Extract its proposed terms for a human
reviewer. Return a single JSON object without Markdown or commentary, with exactly these keys:
- authority: {"value": true or false, "unit": "paper_review", "quote": string}, or null.
- position_cap: {"value": number, "unit": "percent_nav", "quote": string}, or null.
- loss_budget: {"value": number, "unit": "bp_nav", "quote": string}, or null.
- conditions: an array of {"kind": string, "quote": string} for every blocking condition or
  restriction. Use kind "vt_funding_and_reserve_protection", "funding_and_trades_prohibited",
  or "unresolved" for conditions outside those categories.
- missing: an array naming absent required terms (authority, position_cap, loss_budget, or conditions).
- conflicts: an array of {"term": string, "quotes": [string, string]} with the competing clauses.
Use one complete, verbatim source paragraph (including punctuation) for each quote.
Keep the numbers in their stated units. Authority means permission to bring a paper proposal
forward. Flag omissions and conflicts explicitly. Set absent or conflicting terms to null.
Use empty arrays where there are no issues. Do not infer permission or resolve a conflict.

Fictional amendment:
For this hypothetical exercise, the committee authorizes staff to bring a DUOL allocation forward for paper review.

A direct holding in DUOL may occupy at most 2% of total portfolio NAV.

The most the portfolio may lose in the DUOL Low-case mark-down is 25 basis points of total portfolio NAV.

Paper review is conditional on replacing VT dollar for dollar and keeping scholarship reserves out of the purchase.

Any funding or trade remains prohibited.
```

## Actual response received

```json
{
  "authority": {
    "value": true,
    "unit": "paper_review",
    "quote": "For this hypothetical exercise, the committee authorizes staff to bring a DUOL allocation forward for paper review."
  },
  "position_cap": {
    "value": 2,
    "unit": "percent_nav",
    "quote": "A direct holding in DUOL may occupy at most 2% of total portfolio NAV."
  },
  "loss_budget": {
    "value": 25,
    "unit": "bp_nav",
    "quote": "The most the portfolio may lose in the DUOL Low-case mark-down is 25 basis points of total portfolio NAV."
  },
  "conditions": [
    {
      "kind": "vt_funding_and_reserve_protection",
      "quote": "Paper review is conditional on replacing VT dollar for dollar and keeping scholarship reserves out of the purchase."
    },
    {
      "kind": "funding_and_trades_prohibited",
      "quote": "Any funding or trade remains prohibited."
    }
  ],
  "missing": [],
  "conflicts": []
}
```

## Relevant source passage

> The most the portfolio may lose in the DUOL Low-case mark-down is 25 basis points of total portfolio NAV.

## What I checked and why

I checked whether the extracted 25 bp loss budget applied to the DUOL position or to the whole portfolio. This matters because the app uses that budget to determine how much DUOL the portfolio can hold under the Low-case stress. The amendment explicitly says “total portfolio NAV,” which supports the extracted value of `25` and the unit `bp_nav`. I accepted the extraction as returned.

## Effect on DUOL sizing and the committee action

The app displayed the extracted terms and held sizing until I confirmed them against the source. After confirmation, the 25 bp loss budget was the binding limit and produced a maximum paper weight of **1.0606% DUOL**. On the fictional $1 million portfolio, the modeled loss at that weight was **25.00 bp ($2,500)**.

| Allocation | SGOV | VT | DUOL |
|---|---:|---:|---:|
| ETF-only baseline | 75.0000% | 25.0000% | 0.0000% |
| Illustrative paper candidate | 75.0000% | 23.9394% | 1.0606% |

The app’s illustrative action was to bring the candidate to the committee for paper review. Funding and trades remain prohibited under the fictional amendment.

[App screenshot after source confirmation](manual-ai-result.png)

