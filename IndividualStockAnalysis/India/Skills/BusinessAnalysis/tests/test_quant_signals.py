"""End-to-end test of the quantitative engine against a bundled fixture universe.

Uses tests/fixtures/universe as the data base so it runs anywhere, with or
without the full repo dataset present.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import quant_signals as Q  # noqa: E402

FIXTURE_BASE = HERE / "fixtures" / "universe"


def _compute():
    return Q.compute("TESTCO", base=FIXTURE_BASE, universe="TestUniverse")


def test_returns_all_expected_quant_params():
    res = _compute()
    # every quantitative-touching parameter id must be present in the output
    for pid in ["ROC.headline", "ROC.asset_turn", "ROC.profit_margin",
                "CAP.working_capital_cost", "CAP.growth_capex",
                "CAP.shareholder_distribution", "GRW.persistence",
                "GRW.pricing_mix_volume", "IND.barriers_entry_rationality",
                "CUS.intangible_benefits"]:
        assert pid in res, f"{pid} missing from quant output"


def test_asset_turn_value():
    res = _compute()
    # Sales 1150 / Total Assets 1300 = 0.8846
    assert abs(res["ROC.asset_turn"]["value"] - 1150 / 1300) < 1e-6
    assert res["ROC.asset_turn"]["data_available"]


def test_croci_proxy():
    res = _compute()
    # CFO 240 / (100+700+200)=1000 -> 0.24
    croci = res["ROC.headline"]["value"]["croci_proxy"]
    assert abs(croci - 0.24) < 1e-6


def test_profit_margin_stability():
    res = _compute()
    v = res["ROC.profit_margin"]["value"]
    assert v["opm_latest"] == 23
    assert v["gross_margin_proxy_latest"] == 60  # 100 - 40
    assert v["opm_std"] is not None and v["opm_std"] < 2  # very stable margins


def test_working_capital_negative_ccc():
    res = _compute()
    v = res["CAP.working_capital_cost"]["value"]
    assert v["ccc_latest"] == -8
    # 3y change = FY26 (-8) minus 3-years-back FY23 (10) = -18 (a big improvement)
    assert v["ccc_3y_change"] == -8 - 10


def test_persistence_band():
    res = _compute()
    v = res["GRW.persistence"]["value"]
    # sales 800->1150 over 3 yrs -> ~12.8% CAGR, inside 10-15% band
    assert v["in_10_15_band"] is True


def test_buyback_detected():
    res = _compute()
    v = res["CAP.shareholder_distribution"]["value"]
    assert v["buyback_indicated"] is True   # Proceeds from shares = -20


def test_unavailable_params_flagged():
    res = _compute()
    for pid in ["CAP.advertising_promotion", "CAP.research_development",
                "MOAT.technology", "GRW.market_share_gain"]:
        assert res[pid]["data_available"] is False


def test_missing_company_is_graceful():
    res = Q.compute("NOSUCHCO", base=FIXTURE_BASE, universe="TestUniverse")
    # should not raise; signals simply unavailable
    assert res["ROC.asset_turn"]["data_available"] is False


def _frames(rows):
    """rows: {year: {item: value}} -> a pivot like _pivot_symbol's (years × items)."""
    import pandas as pd
    return pd.DataFrame.from_dict(rows, orient="index")


def test_return_on_capital_is_the_median_of_three_years_leaving_out_new_money():
    years = ["Mar 2021", "Mar 2022", "Mar 2023", "Mar 2024", "Mar 2025", "Mar 2026"]
    bs = _frames({y: {"Equity Capital": 10, "Reserves": r, "Borrowings": 10} for y, r in zip(years, [80, 90, 100, 110, 300, 320])})
    pl = _frames({y: {"Net Profit": 10, "Operating Profit": 20} for y in years})
    cf = _frames({y: {"Cash from Operating Activity": c} for y, c in zip(years, [10, 30, 12, 20, 6, 33])})
    r = Q.return_on_capital(pl, bs, cf)
    # Mar 2025: reserves +190 against a profit of 10 -> 180 of new equity on 130 of capital: left out
    assert [x["year"] for x in r["fund_raise_years"]] == ["Mar 2025"] and "new equity" in r["fund_raise_years"][0]["why"]
    assert r["years_used"] == ["Mar 2023", "Mar 2024", "Mar 2026"]
    assert abs(r["croci_median"] - 12 / 120) < 1e-9                      # 12/120, 20/130, 33/340 -> the middle one, 0.10
    assert abs(r["croci_latest"] - 33 / 340) < 1e-9


def test_the_ipo_year_and_big_borrowing_are_years_of_new_money():
    years = ["Mar 2023", "Mar 2024", "Mar 2025", "Mar 2026"]
    bs = _frames({y: {"Equity Capital": 10, "Reserves": 40, "Borrowings": b} for y, b in zip(years, [10, 10, 50, 50])})
    pl = _frames({y: {"Net Profit": 0, "Operating Profit": 15} for y in years})
    cf = _frames({y: {"Cash from Operating Activity": 9} for y in years})
    r = Q.return_on_capital(pl, bs, cf, listed="2025-08-01")             # listed in FY2026
    why = {x["year"]: x["why"] for x in r["fund_raise_years"]}
    assert "new borrowing" in why["Mar 2025"] and why["Mar 2026"].startswith("the year of the IPO")
    assert r["years_used"] == ["Mar 2023", "Mar 2024"] and abs(r["croci_median"] - 9 / 60) < 1e-9
    small = _frames({y: {"Equity Capital": 10, "Reserves": 40, "Borrowings": b} for y, b in zip(years, [10, 20, 20, 20])})
    assert Q.return_on_capital(pl, small, cf)["fund_raise_years"] == []    # +10 of debt on 60 is under half: not new money
    assert Q._fiscal_year_of("2026-02-27") == "Mar 2026" and Q._fiscal_year_of("2026-04-01") == "Mar 2027"


def test_return_on_capital_without_a_cash_flow_statement_uses_profit():
    import pandas as pd
    years = ["Mar 2024", "Mar 2025"]
    bs = _frames({y: {"Equity Capital": 10, "Reserves": 90, "Borrowings": 0} for y in years})
    pl = _frames({y: {"Net Profit": 0, "Operating Profit": 25} for y in years})
    r = Q.return_on_capital(pl, bs, pd.DataFrame())
    assert r["croci_median"] is None and abs(r["roce_median"] - 0.25) < 1e-9 and r["years_used"] == years
