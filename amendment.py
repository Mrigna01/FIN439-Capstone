"""Offline paper sizing for the frozen November 19 committee replay."""

from dataclasses import dataclass
from datetime import date, datetime, timezone
import json
from math import isclose, isfinite
from zoneinfo import ZoneInfo

from campus import STARTING_CAPITAL, TICKERS
from duol.model import ASOF, ROOT, assumptions, run
from operations import FAIL, UNKNOWN, issuer_exposure

REPLAY_DATE = date(2026, 11, 19)
UNADJUSTED_CLOSE = "unadjusted close"
SCENARIO = "Low"
KEEP_ETFS = "Keep the ETF-only paper pilot."
PAPER_REVIEW = "Bring the illustrative DUOL allocation to committee for paper review."
UNRESOLVED = (
    "5.50% annual net return hurdle", "Five-business-day liquidity",
    "Account permissions", "Annual and cumulative turnover",
)


@dataclass(frozen=True)
class Close:
    ticker: str
    currency: str
    unit: str
    basis: str
    day: date
    price: float


def load_close():
    """Match the Nasdaq Close/Last to the archived Yahoo raw daily close."""
    sources = ROOT / "data/sources"
    nasdaq = json.loads((sources / "nasdaq-price.json").read_text())["data"]
    yahoo = json.loads((sources / "DUOL-daily.json").read_text())["chart"]["result"][0]
    market = yahoo["meta"]
    rows = nasdaq["tradesTable"]["rows"]
    row = next((r for r in rows if r["date"] == ASOF.strftime("%m/%d/%Y")), None)
    days = [datetime.fromtimestamp(t, timezone.utc).astimezone(
        ZoneInfo(market["exchangeTimezoneName"])).date() for t in yahoo["timestamp"]]
    if row is None or days.count(ASOF) != 1 or nasdaq["symbol"] != market["symbol"]:
        raise ValueError("Archived sources do not identify the same DUOL close.")
    price = float(row["close"].removeprefix("$").replace(",", ""))
    raw = yahoo["indicators"]["quote"][0]["close"][days.index(ASOF)]
    if raw is None or not isclose(price, raw, rel_tol=0, abs_tol=.00005):
        raise ValueError("Nasdaq Close/Last differs from the archived raw close.")
    return Close(market["symbol"], market["currency"], "USD/share", UNADJUSTED_CLOSE, ASOF, price)


def low_valuation():
    """Reproduce the Low case from Project 1 analysis.compute()."""
    baseline = assumptions()
    return run({
        "growth": [x - .03 for x in baseline["growth"]],
        "gross_margin": [x - .01 for x in baseline["gross_margin"]],
        "rd_ex_sbc": [x + .01 for x in baseline["rd_ex_sbc"]],
    })["valuation"]


def review(weights, funds, *, authority=False, position_cap=None, loss_budget=None):
    """Apply whole-NAV decimal limits to a VT-funded candidate."""
    close = load_close()
    if (close.ticker, close.currency, close.unit, close.basis) != (
        "DUOL", "USD", "USD/share", UNADJUSTED_CLOSE
    ):
        raise ValueError("DUOL sizing requires a USD/share unadjusted close.")
    value = low_valuation()
    low = value["value_per_share"]
    if (close.day.isoformat() != value["valuation_date"] or close.day > REPLAY_DATE
            or not isfinite(close.price) or close.price <= 0
            or not isfinite(low) or low <= 0):
        raise ValueError("DUOL sizing requires positive, date-aligned price and valuation evidence.")
    downside = max(0., 1 - low / close.price)
    result = dict(close=close, valuation=value, downside=downside, candidate=None)
    missing = []
    if not authority:
        missing.append("amendment authority is off")
    if position_cap is None:
        missing.append("direct-position cap is unset")
    if loss_budget is None:
        missing.append("NAV-loss budget is unset")
    if missing:
        return dict(result, action=KEEP_ETFS, reason="; ".join(missing) + ".")
    if any(not isfinite(limit) or not 0 <= limit <= 1 for limit in (position_cap, loss_budget)):
        raise ValueError("Position cap and loss budget must be fractions of NAV from zero to one.")
    portfolio = dict(zip(TICKERS, weights, strict=True))
    portfolio["DUOL"] = 0.
    limits = {"Available VT weight": portfolio["VT"], "Direct-position cap": position_cap}
    if downside > 0:
        limits["NAV-loss budget"] = loss_budget / downside
    weight = min(limits.values())
    binding = tuple(name for name, limit in limits.items()
                    if isclose(limit, weight, rel_tol=1e-12, abs_tol=0))
    if weight <= 0:
        return dict(result, action=KEEP_ETFS, reason=f"Zero paper weight under {', '.join(binding)}.")
    portfolio["VT"] -= weight
    portfolio["DUOL"] = weight
    coverage = {ticker: fund["issuer"] for ticker, fund in funds.items()}
    coverage["DUOL"] = {"companies": {"Duolingo, Inc.": 1.}}
    issuer = issuer_exposure(portfolio, coverage)
    if issuer["status"] in (FAIL, UNKNOWN):
        return dict(result, action=KEEP_ETFS,
                    reason=f"Aggregate issuer screen: {issuer['status']}.")
    return dict(result, action=PAPER_REVIEW, reason="Downside and modeled issuer screens pass.",
                candidate=dict(weights=portfolio, binding=binding, nav_loss=weight * downside,
                               issuer=issuer))


def valuation_summary(result):
    close = result["close"]
    return (f"**DUOL Low case:** \\${result['valuation']['value_per_share']:.2f}/share · "
            f"**{close.basis.capitalize()}:** \\${close.price:.2f}/share · "
            f"**Modeled DUOL downside:** {result['downside']:.2%}. "
            f"Valuation and quote: {close.day} · Replay: {REPLAY_DATE}.")


def candidate_summary(candidate):
    weight = candidate["weights"]["DUOL"]
    loss = candidate["nav_loss"]
    return (f"**Maximum paper weight: {weight:.4%} of NAV.** "
            f"Binding limit: {', '.join(candidate['binding'])}. "
            f"Stressed NAV loss: {loss * 10_000:.2f} bp / \\${loss * STARTING_CAPITAL:,.2f}.")
