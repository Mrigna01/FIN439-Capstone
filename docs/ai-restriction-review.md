# Separate fictional restriction review

Purdue GenAI Studio returned this genuine response at **2026-12-06T02:38:21.350109+00:00** (UTC) with model ID **`gpt-oss:120b`.** This run is separate from the original ChatGPT manual extraction, the earlier API smoke check, and the student’s locked test.

## Exact prompt sent

```text
Review the fictional amendment below. The first five paragraphs are the existing terms.
Read the additional passage and identify any substantive restriction affecting whether
the proposed DUOL paper allocation may go on the agenda. Explain how the language applies
and ask one concrete question the human reviewer must have answered before proceeding.
Distinguish who must make the judgment from who can offer informal input. Do not decide
whether the condition is satisfied or grant or change any authority, amount, or approval.

Return one JSON object with exactly three string fields: "quote", "interpretation",
and "review_question". The quote must reproduce the entire additional passage verbatim,
including punctuation. The other two fields should be concise.

Fictional amendment with additional restriction:
For this hypothetical exercise, the committee authorizes staff to bring a DUOL allocation forward for paper review.

A direct holding in DUOL may occupy at most 2% of total portfolio NAV.

The most the portfolio may lose in the DUOL Low-case mark-down is 25 basis points of total portfolio NAV.

Paper review is conditional on replacing VT dollar for dollar and keeping scholarship reserves out of the purchase.

Any funding or trade remains prohibited.

A prior quarter running light does not automatically close the file. Before putting the proposal on the agenda, use the treasurer's judgment about whether the next scholarship payment could be affected. An informal assurance from the investment team is insufficient.
```

## Retained response for the demo

```json
{
  "quote": "For this hypothetical exercise, the committee authorizes staff to bring a DUOL allocation forward for paper review.\n\nA direct holding in DUOL may occupy at most 2% of total portfolio NAV.\n\nThe most the portfolio may lose in the DUOL Low-case mark-down is 25 basis points of total portfolio NAV.\n\nPaper review is conditional on replacing VT dollar for dollar and keeping scholarship reserves out of the purchase.\n\nAny funding or trade remains prohibited.\n\nA prior quarter running light does not automatically close the file. Before putting the proposal on the agenda, use the treasurer's judgment about whether the next scholarship payment could be affected. An informal assurance from the investment team is insufficient.",
  "interpretation": "The amendment adds a substantive condition that the treasurer must independently assess, using formal judgment, whether the proposed DUOL allocation would impact the next scholarship payment before the item can be placed on the agenda; informal input from the investment team does not satisfy this requirement.",
  "review_question": "Has the treasurer formally judged that the proposed DUOL allocation will not affect the upcoming scholarship payment?"
}
```

## Verified passage and model finding

> A prior quarter running light does not automatically close the file. Before putting the proposal on the agenda, use the treasurer's judgment about whether the next scholarship payment could be affected. An informal assurance from the investment team is insufficient.

The model identified two decision-relevant details: the treasurer must judge the potential effect on the next scholarship payment before the proposal reaches the agenda, and an informal investment-team assurance is insufficient. The model’s review question was:

> Has the treasurer formally judged that the proposed DUOL allocation will not affect the upcoming scholarship payment?

The original strict quote check rejected the retained response because it quoted the full amendment. The final guard accepts an exact match of either the additional passage or the full source. It displays only the verified additional passage and leaves the raw response intact. An earlier response also failed the strict quote check and was not retained. A later request with the clarified prompt returned an unsuccessful status. Its provider response and status code were not retained. The recorded genuine response above reproduced in the final app via Manual fallback without calling the provider again.

## Student source check

I agreed that the treasurer should review the possible impact on the next scholarship payment. I would rephrase the AI’s question to:

> Has the treasurer assessed whether the proposed allocation could affect the next scholarship payment?

That keeps the question within what the clause requires. The treasurer’s assessment remains unresolved, so the app continues to block sizing in this case.

## Same-prompt comparison with ChatGPT

On December 10, 2026 (Eastern time), ChatGPT processed the exact restriction-review prompt above as a separate submission-audit check. The model version was not recorded for this chat. This comparison was performed after recording and was not part of the locked run.

```json
{
  "quote": "A prior quarter running light does not automatically close the file. Before putting the proposal on the agenda, use the treasurer's judgment about whether the next scholarship payment could be affected. An informal assurance from the investment team is insufficient.",
  "interpretation": "Before the proposal goes on the agenda, the treasurer must assess whether it could affect the next scholarship payment. A lighter prior quarter and informal assurance from the investment team do not resolve the condition.",
  "review_question": "Has the treasurer assessed whether the proposed allocation could affect the next scholarship payment?"
}
```

Both responses identify the treasurer and the possible effect on the next payment. The Purdue output quoted the entire amendment and asked for a formal judgment that there would be no effect. ChatGPT returned the exact added paragraph and framed the question around assessing possible impact. This matches the earlier documented student reading. One agreement on a bounded example supplies a useful comparison, while the original source remains the evidence and the treasurer condition remains unresolved.
