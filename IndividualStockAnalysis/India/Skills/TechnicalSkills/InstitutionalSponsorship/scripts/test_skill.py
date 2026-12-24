"""Tests of the InstitutionalSponsorship skill: each rule on made-up shareholdings, deals and prices, and the model's
answers held to the names it was given.

    python3 -m pytest -q test_skill.py
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
sys.path.insert(0, str(HERE))
import md as M                # noqa: E402
import stocks as S            # noqa: E402

import config as K           # noqa: E402
import judge as J            # noqa: E402
import rules as R            # noqa: E402
import scan as SC            # noqa: E402

QS = ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]


def shp(fii, dii, holders=None, total=1000.0):
    cats = {}
    for q, f, d in zip(QS, fii, dii):
        cats[q] = {"InstitutionsForeign": {"shares": f * total, "pct": f, "holders": None}, "InstitutionsDomestic": {"shares": d * total, "pct": d, "holders": None},
                   "ShareholdingPattern": {"shares": total, "pct": 1.0, "holders": None}}
    return {"categories": cats, "holders": holders or {}, "quarters": sorted(cats, reverse=True)}


def test_twelve_months_of_ownership_rising_up_flat_or_down():
    rising = R.trend(R.series(shp([0.10, 0.11, 0.12, 0.12, 0.14], [0.05] * 5)))
    assert rising["kind"] == "rising" and rising["change"] == pytest.approx(0.04) and rising["steps_up"] == 3 and rising["score"] == 100
    up = R.trend(R.series(shp([0.10, 0.12, 0.11, 0.10, 0.12], [0.05] * 5)))
    assert up["kind"] == "up" and up["score"] == 70
    assert R.trend(R.series(shp([0.10] * 5, [0.05] * 5)))["kind"] == "flat"
    assert R.trend(R.series(shp([0.14, 0.13, 0.12, 0.11, 0.10], [0.05] * 5)))["kind"] == "down"
    assert R.trend([])["score"] is None and R.series(None) == []


def test_the_latest_quarter_is_counted_in_shares():
    lt = R.latest(R.series(shp([0.1, 0.1, 0.1, 0.10, 0.14], [0.05, 0.05, 0.05, 0.05, 0.05])))
    assert lt["fii"] == pytest.approx(0.4) and lt["fii_material"] and lt["dii"] == pytest.approx(0) and not lt["dii_material"]
    assert lt["both"] == pytest.approx(0.04 / 0.15 * 1) and lt["material"] is False and lt["score"] == pytest.approx(M.scale(0.04 / 0.15, K.RATE_LATEST))
    assert M.scale(0.30, K.RATE_LATEST) == 100 and M.scale(-0.10, K.RATE_LATEST) == 0


def test_named_holders_new_raised_and_gone():
    h = {"2026-06-30": [{"category": "MutualFundsOrUTI", "name": "ALPHA FUND", "shares": 10, "pct": 0.01}, {"category": "MutualFundsOrUTI", "name": "Beta Fund", "shares": 20, "pct": 0.02},
                        {"category": "IndividualsOrHUF", "name": "Promoter", "shares": 500, "pct": 0.5}, {"category": "MutualFundsOrUTI", "name": "Gone Fund", "shares": 12, "pct": 0.012}],
         "2026-09-30": [{"category": "MutualFundsOrUTI", "name": "Alpha Fund", "shares": 15, "pct": 0.015}, {"category": "MutualFundsOrUTI", "name": "Beta Fund", "shares": 20, "pct": 0.02},
                        {"category": "MutualFundsOrUTI", "name": "New Fund", "shares": 11, "pct": 0.011}, {"category": "IndividualsOrHUF", "name": "Promoter", "shares": 500, "pct": 0.5}]}
    ch = R.named_changes(shp([0.1] * 5, [0.1] * 5, h))
    assert [x["name"] for x in ch["new"]] == ["New Fund"] and [x["name"] for x in ch["up"]] == ["Alpha Fund"] and ch["up"][0]["change"] == pytest.approx(0.5)
    assert [x["name"] for x in ch["same"]] == ["Beta Fund"] and [x["name"] for x in ch["gone"]] == ["Gone Fund"] and ch["quarters"] == ("2026-06-30", "2026-09-30")
    assert R.passive("SBI NIFTY SMALLCAP 250 INDEX FUND") and R.passive("Mirae Asset ETF") and not R.passive("HDFC Mid-Cap Opportunities Fund")


def test_a_growth_investors_status_from_the_quarters_and_the_deals():
    q = lambda *xs: [{"quarter": QS[k], "shares": x, "pct": x / 1000} for k, x in enumerate(xs)]   # noqa: E731
    assert R.investor_status(q(0, 0, 0, 0, 20), []) == "new" and R.investor_status(q(0, 0, 10, 10, 14), []) == "increased"
    assert R.investor_status(q(10, 10, 10, 10, 10), []) == "held" and R.investor_status(q(10, 10, 10, 10, 5), []) == "reduced"
    assert R.investor_status(q(10, 10, 10, 10, 0), []) == "exited"
    assert R.investor_status(q(0, 0, 0, 0, 0), [{"side": "BUY", "quantity": 100}]) == "new"
    assert R.investor_status(q(0, 0, 0, 0, 0), [{"side": "SELL", "quantity": 100}]) == "exited"
    assert R.investors_score(["held"]) == 50 and R.investors_score(["new", "increased", "held"]) == 100 and R.investors_score([]) == 0
    assert R.investors_score(["increased", "new"]) == 100 and R.investors_score(["increased"]) == 90


def days(n, start="2025-10-01"):
    d0, out = dt.date.fromisoformat(start), []
    while len(out) < n:
        if d0.weekday() < 5:
            out.append(d0.isoformat())
        d0 += dt.timedelta(days=1)
    return out


def test_large_lot_days_and_the_deals_on_them():
    n = 120
    v = np.ones(n) * 1000
    t = np.ones(n) * 100                               # 10 shares a trade
    v[100], t[100] = 3000, 50                          # 60 a trade on 3× the volume: a large-lot day
    v[110], t[110] = 3000, 300                         # 10 a trade: heavy volume, ordinary trades
    c = np.linspace(100, 120, n)
    b = S.Bars("X", days(n), c, c, c, v, t, v.copy())
    deals = [{"date": b.dates[100], "client": "BIG FUND", "side": "BUY", "quantity": 900, "kind": "bulk"}]
    lots = R.large_lots(b, deals, n - 1, days=400)
    assert [d["date"] for d in lots] == [b.dates[100]] and lots[0]["trade_size"] == 60 and lots[0]["usual"] == 10 and lots[0]["deals"] == deals
    kinds = {"BIG FUND": "fund", "HFT": "trading_firm"}
    nb = R.net_buying(deals + [{"date": b.dates[101], "client": "HFT", "side": "SELL", "quantity": 900}], kinds, b.dates[0])
    assert nb["bought"] == 900 and nb["sold"] == 0 and nb["net"] == 1.0 and nb["score"] == 100
    assert R.net_buying([], kinds, b.dates[0])["score"] is None


def test_over_owned_against_the_universe():
    everyone = [k / 250 for k in range(100)]           # 0% to 39.6%
    assert R.over_owned(0.39, everyone)["kind"] == "over-owned" and R.over_owned(0.33, everyone)["kind"] == "crowded"
    assert R.over_owned(0.20, everyone)["points"] == 0 and R.over_owned(0.55, [0.9] * 10)["kind"] == "over-owned"   # half the shares or more
    assert R.over_owned(None, everyone)["kind"] is None


def test_the_names_are_held_to_the_ids_given(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "STORE", tmp_path)
    s = shp([0.1] * 5, [0.1] * 5, {"2026-09-30": [{"category": "DetailsOfSharesHeldByResidentIndividualShareholdersHoldingNominalShareCapitalInExcessOfRsTwoLakh",
                                                   "name": "ASHISH KACHOLIA", "shares": 20, "pct": 0.02},
                                                  {"category": "IndividualsOrHUF", "name": "Promoter Person", "shares": 500, "pct": 0.5}]})
    deals = [{"date": "2026-08-01", "client": "GRAVITON RESEARCH CAPITAL LLP", "side": "BUY", "quantity": 5, "kind": "bulk"}]
    ans = json.dumps({"kinds": {"H1": "growth_investor", "D1": "trading_firm", "H9": "fund"},
                      "investors": [{"investor": "Ashish Kacholia", "ids": ["H1", "H7"], "how": "direct", "note": ""}, {"investor": "Somebody Else", "ids": ["H1"]}]})
    asked = []
    got = J.judge("X Ltd", "X", s, deals, "2026-01-01", runner=lambda p: asked.append(p) or {"ok": True, "text": ans, "model": "m"})
    assert got["ids"] == {"H1": "ASHISH KACHOLIA", "D1": "GRAVITON RESEARCH CAPITAL LLP"} and "Promoter Person" not in asked[0]
    assert got["kinds"] == {"ASHISH KACHOLIA": "growth_investor", "GRAVITON RESEARCH CAPITAL LLP": "trading_firm"}
    assert got["investors"] == [{"investor": "Ashish Kacholia", "names": ["ASHISH KACHOLIA"], "how": "direct", "note": ""}]
    assert [x["investor"] for x in SC.by_name(got["ids"])] == ["Ashish Kacholia"]


def test_the_rating_takes_over_ownership_off():
    r = R.rate({"trend": 100.0, "latest": 50.0, "investors": 0.0, "buying": None, "new_positions": 100.0}, 10)
    assert r["base"] == pytest.approx((100 * 25 + 50 * 25 + 0 + 100 * 10) / 85) and r["score"] == pytest.approx(r["base"] - 10)
    assert sum(w for _, _, w in K.WEIGHTS) == 100 and len(K.GROWTH_INVESTORS) == 12


def test_the_assertion_check_counts_only_named_deals():
    recs = [{"large_lots": [{"deals": [{"client_kind": "fund"}]}, {"deals": [{"client_kind": "trading_firm"}]}, {"deals": []}]}]
    v = SC.verification(recs)
    assert v["large_lot_days"] == 3 and v["with_a_deal"] == 2 and v["funds_or_investors"] == 1 and v["only_trading_firms"] == 1 and v["share"] == 0.5 and v["holds"]
