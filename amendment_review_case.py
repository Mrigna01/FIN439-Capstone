"""A separate fictional amendment with an unresolved cash-flow condition."""

import json

from amendment_ai import SOURCE, ReviewError, _unique_fields

ADDITIONAL_PASSAGE = (
    "A prior quarter running light does not automatically close the file. Before putting the proposal "
    "on the agenda, use the treasurer's judgment about whether the next scholarship payment could "
    "be affected. An informal assurance from the investment team is insufficient."
)
EXTENDED_SOURCE = SOURCE + "\n\n" + ADDITIONAL_PASSAGE


def build_review_prompt():
    """Ask the model to interpret the additional restriction and identify missing evidence."""
    return """Review the fictional amendment below. The first five paragraphs are the existing terms.
Read only the passage under ADDITIONAL PASSAGE TO QUOTE and identify any substantive restriction affecting whether
the proposed DUOL paper allocation may go on the agenda. Explain how the language applies
and ask one concrete question the human reviewer must have answered before proceeding.
Distinguish who must make the judgment from who can offer informal input. Do not decide
whether the condition is satisfied or grant or change any authority, amount, or approval.

Return one JSON object with exactly three string fields: "quote", "interpretation",
and "review_question". The quote must reproduce the entire additional passage verbatim,
including punctuation. Exclude everything under BACKGROUND from the quote.
The other two fields should be concise.

BACKGROUND (existing fictional terms, do not quote):
""" + SOURCE + "\n\nADDITIONAL PASSAGE TO QUOTE:\n" + ADDITIONAL_PASSAGE


def validate_review_finding(raw):
    """Verify attribution and format. The additional restriction always requires human review."""
    try:
        finding = json.loads(raw, object_pairs_hook=_unique_fields)
    except (ValueError, TypeError):
        raise ReviewError("Provide one valid JSON response from the displayed review prompt.") from None
    if not isinstance(finding, dict) or set(finding) != {"quote", "interpretation", "review_question"}:
        raise ReviewError("The restriction finding has missing or unexpected fields.")
    quote = finding["quote"]
    if quote not in (ADDITIONAL_PASSAGE, EXTENDED_SOURCE):
        raise ReviewError("The quote must match the additional passage or the entire source verbatim.")
    for field in ("interpretation", "review_question"):
        value = finding[field]
        if not isinstance(value, str) or not value.strip() or len(value) > 600:
            raise ReviewError("The interpretation and review question must be concise text.")
    # An exact whole-source quote is redundant, but the added passage can be shown without inference.
    return {**finding, "quote": ADDITIONAL_PASSAGE, "quoted_full_source": quote == EXTENDED_SOURCE}
