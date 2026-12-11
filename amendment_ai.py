"""Extract fictional policy terms with Purdue GenAI Studio and verify them against the source."""

from datetime import datetime, timezone
from decimal import Decimal
import json
import os
import re

import requests

ENDPOINT = "https://genai.rcac.purdue.edu/api/chat/completions"
DEFAULT_MODEL = "gpt-oss:120b"
SOURCE = """For this hypothetical exercise, the committee authorizes staff to bring a DUOL allocation forward for paper review.

A direct holding in DUOL may occupy at most 2% of total portfolio NAV.

The most the portfolio may lose in the DUOL Low-case mark-down is 25 basis points of total portfolio NAV.

Paper review is conditional on replacing VT dollar for dollar and keeping scholarship reserves out of the purchase.

Any funding or trade remains prohibited."""
TERMS = ("authority", "position_cap", "loss_budget")
CONDITIONS = {
    "vt_funding_and_reserve_protection": (
        r"Paper review is conditional on replacing VT dollar for dollar and keeping scholarship "
        r"reserves out of the purchase\."
    ),
    "funding_and_trades_prohibited": r"Any funding or trade remains prohibited\.",
}
NUMBER = r"(\d+(?:\.\d+)?)"
TERM_PATTERNS = {
    "position_cap": rf"A direct holding in DUOL may occupy at most {NUMBER}% of total portfolio NAV\.",
    "loss_budget": (
        rf"The most the portfolio may lose in the DUOL Low-case mark-down is {NUMBER} "
        r"basis points of total portfolio NAV\."
    ),
}
AUTHORITY_PATTERN = (
    r"For this hypothetical exercise, the committee (authorizes|does not authorize) staff to bring "
    r"a DUOL allocation forward for paper review\."
)


class ReviewError(ValueError):
    """A safe-to-display reason the proposal cannot reach sizing."""


def build_prompt():
    return """Read the fictional amendment below as source material. Extract its proposed terms for a human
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
""" + SOURCE


def request_extraction(prompt=None):
    """Submit the exact review prompt to the Purdue GenAI Studio chat-completions API."""
    key = os.getenv("GENAI_API_KEY", "").strip()
    if not key:
        raise ReviewError("Purdue GenAI Studio credentials are unavailable. Use the manual fallback.")
    model = os.getenv("GENAI_MODEL", "").strip() or DEFAULT_MODEL
    try:
        response = requests.post(
            ENDPOINT,
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": model, "messages": [{"role": "user", "content": build_prompt() if prompt is None else prompt}],
                  "stream": False},
            timeout=120,
            allow_redirects=False,
        )
        if response.status_code != 200:
            raise ReviewError("Purdue GenAI Studio returned an unsuccessful status. Use the manual fallback.")
        payload = response.json()
        content = payload["choices"][0]["message"]["content"]
        if not isinstance(content, str) or not content.strip():
            raise ReviewError("Purdue GenAI Studio returned no usable response. Use the manual fallback.")
        return content, payload.get("model") or model, datetime.now(timezone.utc).isoformat()
    except ReviewError:
        raise
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
        raise ReviewError("Purdue GenAI Studio request failed. Use the manual fallback.") from None


def _unique_fields(pairs):
    fields = {}
    for name, value in pairs:
        if name in fields:
            raise ReviewError("The response contains duplicate JSON fields.")
        fields[name] = value
    return fields


def validate_extraction(raw):
    """Verify every claim and source paragraph before yielding terms for confirmation."""
    try:
        record = json.loads(raw, parse_float=Decimal, object_pairs_hook=_unique_fields)
    except json.JSONDecodeError:
        raise ReviewError("Provide one valid JSON response from the displayed prompt.") from None
    if not isinstance(record, dict) or set(record) != {*TERMS, "conditions", "missing", "conflicts"}:
        raise ReviewError("Response structure is incomplete or unexpected.")
    if any(not isinstance(record[key], list) for key in ("conditions", "missing", "conflicts")):
        raise ReviewError("Conditions, missing terms, and conflicts must be arrays.")
    if record["conflicts"]:
        raise ReviewError("The response flags conflicting terms. Paper review is blocked.")
    if record["missing"]:
        raise ReviewError("The response flags missing terms. Paper review is blocked.")

    paragraphs = set(SOURCE.split("\n\n"))
    covered = set()
    for term, unit in zip(TERMS, ("paper_review", "percent_nav", "bp_nav"), strict=True):
        claim = record[term]
        if not isinstance(claim, dict) or set(claim) != {"value", "unit", "quote"}:
            raise ReviewError(f"Missing or malformed term ({term}).")
        quote = claim["quote"]
        if not isinstance(quote, str) or quote not in paragraphs:
            raise ReviewError(f"Unsupported verbatim quote ({term}).")
        if claim["unit"] != unit:
            raise ReviewError(f"Incorrect units ({term}).")
        value = claim["value"]
        if term == "authority":
            match = re.fullmatch(AUTHORITY_PATTERN, quote)
            if not match or value is not (match[1] == "authorizes"):
                raise ReviewError("The extracted authority conflicts with its source clause.")
        else:
            match = re.fullmatch(TERM_PATTERNS[term], quote)
            maximum = 100 if term == "position_cap" else 10_000
            if type(value) not in (int, Decimal) or not 0 <= value <= maximum:
                raise ReviewError(f"The value is outside its allowed bounds ({term}).")
            if not match or value != Decimal(match[1]):
                raise ReviewError(f"The extracted value conflicts with its source clause ({term}).")
        covered.add(quote)

    seen = set()
    for condition in record["conditions"]:
        if not isinstance(condition, dict) or set(condition) != {"kind", "quote"}:
            raise ReviewError("A condition is malformed.")
        kind, quote = condition["kind"], condition["quote"]
        if not isinstance(quote, str) or quote not in paragraphs:
            raise ReviewError("A condition has an unsupported verbatim quote.")
        if (not isinstance(kind, str) or kind not in CONDITIONS or kind in seen
                or not re.fullmatch(CONDITIONS[kind], quote)):
            raise ReviewError("A condition is unresolved, duplicated, or conflicts with its source clause.")
        seen.add(kind)
        covered.add(quote)
    if seen != CONDITIONS.keys() or covered != paragraphs:
        raise ReviewError("The extraction omits a source clause or leaves a potential conflict unresolved.")
    if not record["authority"]["value"]:
        raise ReviewError("The hypothetical text does not authorize a paper review.")
    return record
