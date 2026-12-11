"""
test_listed_universe.py — the listed-universe store and the onboarding script.

  python3 -m pytest test_listed_universe.py -q

Offline: every network call is replaced by a stand-in. The last section
checks the files actually stored in the repository.
"""

from __future__ import annotations

import csv
import datetime as dt
import sys
import types
from pathlib import Path

import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_listed_universe as U      # noqa: E402
import onboard_companies as O          # noqa: E402

NSE_MAIN = (b"SYMBOL,NAME OF COMPANY, SERIES, DATE OF LISTING, PAID UP VALUE, MARKET LOT, ISIN NUMBER, FACE VALUE\n"
            b"QUICKHEAL,Quick Heal Technologies Limited,EQ,18-FEB-2016,10,1,INE306L01010,10\n"
            b"TCS,Tata Consultancy Services Limited,EQ,25-AUG-2004,1,1,INE467B01029,1\n"
            b"GOLDBEES,Nippon India ETF Gold BeES,EQ,19-MAR-2007,1,1,INF204KB17I5,1\n")
NSE_SME = (b"SYMBOL,NAME_OF_COMPANY,SERIES,DATE_OF_LISTING,PAID_UP_VALUE,ISIN_NUMBER,FACE_VALUE,\n"
           b"TAC,TAC Infosec Limited,SM,05-Apr-24,10,INE0SOY01013,10,\n")
BSE_HEAD = ("TradDt,BizDt,Sgmt,Src,FinInstrmTp,FinInstrmId,ISIN,TckrSymb,SctySrs,XpryDt,FininstrmActlXpryDt,StrkPric,"
            "OptnTp,FinInstrmNm,OpnPric\n")
BSE = (BSE_HEAD
       + "2026-12-10,2026-12-10,CM,BSE,STK,532540,INE467B01029,TCS,A,,,,,TATA CONSULTANCY SERVICES LTD.,1\n"
       + "2026-12-10,2026-12-10,CM,BSE,STK,526775,INE760B01019,VALIANT,B,,,,,VALIANT   COMMUNICATIONS LTD.,1\n"
       + "2026-12-10,2026-12-10,CM,BSE,STK,544189,INE0QUV01010,SATTRIX,M,,,,,SATTRIX INFORMATION SECURITY L,1\n"
       + "2026-12-10,2026-12-10,CM,BSE,STK,533230,INF179KC1981,HDFCGOLD,E,,,,,HDFC GOLD ETF,1\n"
       + "2026-12-10,2026-12-10,CM,BSE,STK,800177,IN0020130053,92GS2030,G,,,,,920GOI2030,1\n"
       + "2026-12-10,2026-12-10,CM,BSE,STK,540526,INE183W23014,IRBINVIT,IF,,,,,IRB InvIT Fund,1\n").encode()


def fake_get(fail=()):
    def get(url, referer, timeout=60, retries=3):
        if "EQUITY_L.csv" in url and "SME" not in url:
            return (0, b"") if "nse_main" in fail else (200, NSE_MAIN)
        if "SME_EQUITY_L" in url:
            return (0, b"") if "nse_sme" in fail else (200, NSE_SME)
        if "BhavCopy" in url:
            return (404, b"") if "bse" in fail or "20261210" not in url else (200, BSE)
        return 404, b""
    return get


@pytest.fixture
def store(tmp_path, monkeypatch):
    for name in ("OUT_CSV", "LOG_CSV", "README"):
        monkeypatch.setattr(U, name, tmp_path / getattr(U, name).name)
    return tmp_path


# ------------------------------------------------------------ the three lists

def test_the_exchange_lists_parse_and_funds_are_left_out():
    main = U.parse_nse_main(NSE_MAIN.decode())
    assert [r["symbol"] for r in main] == ["QUICKHEAL", "TCS"], "an ETF (ISIN INF…) is not a company"
    assert main[0] == {"symbol": "QUICKHEAL", "company_name": "Quick Heal Technologies Limited", "exchange": "NSE",
                       "series": "EQ", "isin": "INE306L01010", "bse_code": "", "ticker": "QUICKHEAL",
                       "listing_date": "2016-02-18"}
    sme = U.parse_nse_sme(NSE_SME.decode())
    assert sme[0]["exchange"] == "NSE-SME" and sme[0]["listing_date"] == "2024-04-05"
    bse = U.parse_bse_bhav(BSE.decode())
    assert [r["symbol"] for r in bse] == ["532540", "526775", "544189"], "ETF, government security and trust dropped"
    assert bse[1]["company_name"] == "VALIANT COMMUNICATIONS LTD." and bse[1]["ticker"] == "VALIANT"
    assert bse[2]["exchange"] == "BSE-SME" and bse[1]["exchange"] == "BSE"


def test_one_row_per_company_and_bse_only_names_are_keyed_by_code():
    rows = U.merge(U.parse_nse_main(NSE_MAIN.decode()), U.parse_nse_sme(NSE_SME.decode()), U.parse_bse_bhav(BSE.decode()))
    by = {r["symbol"]: r for r in rows}
    assert set(by) == {"QUICKHEAL", "TCS", "TAC", "526775", "544189"}
    assert by["TCS"]["bse_code"] == "532540" and by["TCS"]["exchange"] == "NSE", "dual-listed: the NSE symbol, with its BSE code"
    assert by["526775"]["exchange"] == "BSE" and by["526775"]["ticker"] == "VALIANT"
    assert len({r["isin"] for r in rows}) == len(rows)


@pytest.mark.parametrize("raw,want", [("06-OCT-2008", "2008-10-06"), ("05-Apr-24", "2024-04-05"), ("", ""), ("soon", "")])
def test_listing_dates(raw, want):
    assert U._date(raw) == want


def test_the_newest_bhavcopy_within_the_lookback_is_used():
    text, url, status = U.latest_bse_bhav(dt.date(2026, 12, 13), fake_get())       # a Sunday: Friday's file is 11th, absent
    assert status == "ok" and "20261210" in url and text.startswith("TradDt")
    assert U.latest_bse_bhav(dt.date(2026, 12, 13), fake_get(fail=("bse",)))[2].startswith("no bhavcopy")


def test_run_writes_the_store_its_log_and_its_readme(store):
    res = U.run(get=fake_get(), today=dt.date(2026, 12, 11))
    assert res["rows"] == 5 and res["by_exchange"] == {"BSE": 1, "BSE-SME": 1, "NSE": 2, "NSE-SME": 1}
    rows = list(csv.DictReader(open(store / "listed_universe.csv")))
    assert list(rows[0].keys()) == U.FIELDS and len(rows) == 5
    log = list(csv.DictReader(open(store / "_fetch_log.csv")))
    assert [r["status"] for r in log] == ["ok", "ok", "ok"]
    assert "5 companies" in (store / "_README.md").read_text()


def test_a_source_that_fails_keeps_its_stored_rows_and_says_so(store):
    U.run(get=fake_get(), today=dt.date(2026, 12, 11))
    res = U.run(get=fake_get(fail=("nse_sme", "bse")), today=dt.date(2026, 12, 11))
    assert res["rows"] == 5, "a partial pull never shrinks the list"
    status = {r["source"]: r["status"] for r in res["log"]}
    assert status["nse_main"] == "ok" and status["nse_sme"].startswith("failed") and "kept 1 stored" in status["nse_sme"]
    assert status["bse_bhavcopy"].startswith("failed") and "kept" in status["bse_bhavcopy"]
    by = {r["symbol"]: r for r in csv.DictReader(open(store / "listed_universe.csv"))}
    assert by["526775"]["exchange"] == "BSE" and by["TCS"]["bse_code"] == "532540"


# ------------------------------------------------------- writing into a store

def test_a_log_row_is_added_without_touching_the_others(tmp_path):
    p = tmp_path / "_fetch_log.csv"
    original = b'nse_symbol,status\r\nAAA,skip:existing\r\nBBB,"ok:a,b"\r\n'
    p.write_bytes(original)
    O.upsert_log(p, "TAC", "ok:consolidated,cols=3")
    assert p.read_bytes() == original + b'TAC,"ok:consolidated,cols=3"\r\n', "other rows byte for byte, line endings kept"
    O.upsert_log(p, "BBB", "none")
    assert p.read_bytes() == b'nse_symbol,status\r\nAAA,skip:existing\r\nTAC,"ok:consolidated,cols=3"\r\nBBB,none\r\n'
    q = tmp_path / "new.csv"
    O.upsert_log(q, "TAC", "ok")
    assert q.read_text() == "nse_symbol,status\nTAC,ok\n"


def test_a_log_with_other_columns_keeps_them(tmp_path):
    p = tmp_path / "_fetch_log.csv"
    p.write_text("symbol,status,annual,ppt\nAAA,ok,3,10\n")
    O.upsert_log(p, "TAC", "ok", key="symbol")
    assert p.read_text() == "symbol,status,annual,ppt\nAAA,ok,3,10\nTAC,ok,,\n"


def test_long_rows_are_appended_and_replaced_without_touching_the_others(tmp_path):
    p = tmp_path / "_all_long.csv"
    original = "nse_symbol,year,line_item,parent_line_item,value_rs_cr\nTACX,Mar 2025,Sales,,1.0\nAAA,Mar 2025,Sales,,2.5\n"
    p.write_text(original)
    rows = [{"nse_symbol": "TAC", "year": "Mar 2025", "line_item": "Sales", "parent_line_item": "", "value": 7.0},
            {"nse_symbol": "TAC", "year": "Mar 2026", "line_item": "Sales", "parent_line_item": "", "value": None}]
    assert O.upsert_long(p, "TAC", rows) == 2
    assert p.read_text() == original + "TAC,Mar 2025,Sales,,7.0\nTAC,Mar 2026,Sales,,\n", \
        "the fetcher's `value` lands in the file's own `value_rs_cr` column; TACX is another company"
    O.upsert_long(p, "TAC", rows[:1])
    assert p.read_text() == original + "TAC,Mar 2025,Sales,,7.0\n", "a second onboarding replaces, never duplicates"
    O.upsert_long(p, "TAC", [])
    assert p.read_text() == original
    assert list(pd.read_csv(p).columns) == ["nse_symbol", "year", "line_item", "parent_line_item", "value_rs_cr"]


def test_standalone_marked_years_are_stored_under_the_plain_year():
    """screener.in writes 'Mar 2022 <newline> (S)' for a year whose
    figures are standalone; every skill looks a year up as 'Mar 2022'."""
    assert O.clean_label("Mar 2022\n            \n            (S)") == ("Mar 2022", True)
    assert O.clean_label("Mar 2026") == ("Mar 2026", False) and O.clean_label("parent_line_item") == ("parent_line_item", False)
    df = pd.DataFrame({"parent_line_item": [""], "Mar 2025\n   \n   (S)": [1.0], "Mar 2026": [2.0]}, index=["Reserves"])
    rows = [{"nse_symbol": "TAC", "year": "Mar 2025\n   \n   (S)", "line_item": "Reserves", "value": 1.0},
            {"nse_symbol": "TAC", "year": "Mar 2026", "line_item": "Reserves", "value": 2.0}]
    df2, rows2, marks = O.clean_statement(df, rows)
    assert list(df2.columns) == ["parent_line_item", "Mar 2025", "Mar 2026"] and marks == 1
    assert [r["year"] for r in rows2] == ["Mar 2025", "Mar 2026"]
    assert rows[0]["year"].endswith("(S)"), "the fetcher's own rows are not altered in place"


def test_a_record_that_spans_lines_goes_or_stays_whole(tmp_path):
    p = tmp_path / "_all_long.csv"
    p.write_text('nse_symbol,year,line_item,parent_line_item,value_rs_cr\n'
                 'AAA,"Mar 2025\n   (S)",Reserves,,1.0\n'
                 'TAC,"Mar 2025\n   \n   (S)",Reserves,,2.0\n'
                 'TAC,Mar 2026,Reserves,,3.0\n'
                 'BBB,Mar 2026,"Other, net",,4.0\n')
    O.upsert_long(p, "TAC", [{"nse_symbol": "TAC", "year": "Mar 2025", "line_item": "Reserves", "parent_line_item": "",
                              "value": 2.0}])
    assert p.read_text() == ('nse_symbol,year,line_item,parent_line_item,value_rs_cr\n'
                             'AAA,"Mar 2025\n   (S)",Reserves,,1.0\n'
                             'BBB,Mar 2026,"Other, net",,4.0\n'
                             'TAC,Mar 2025,Reserves,,2.0\n'), "no stray '(S)' line of TAC's old record is left behind"
    assert len(pd.read_csv(p)) == 3


def test_relabel_cleans_companies_fetched_before_the_fix(stores):
    O.onboard(["TAC"], skip=("filings",), note=lambda m: None)
    out = stores.dirs["bs"]
    pd.DataFrame({"Mar 2025\n   \n   (S)": [1.0], "Mar 2026": [2.0]}, index=["Reserves"]).to_csv(out / "TAC.csv")
    (out / "_all_balance_sheets_long.csv").write_text(
        'nse_symbol,year,line_item,parent_line_item,value_rs_cr\nTAC,"Mar 2025\n   \n   (S)",Reserves,,1.0\n')
    stores.mods["bs.py"].reload_csv_to_long = lambda out_dir, sym: [
        {"nse_symbol": sym, "year": c, "line_item": "Reserves", "parent_line_item": "", "value": v}
        for c, v in pd.read_csv(out_dir / f"{sym}.csv", index_col=0).iloc[0].items()]
    assert O.relabel(note=lambda m: None) == {"balance_sheet": 1}
    assert list(pd.read_csv(out / "TAC.csv", index_col=0).columns) == ["Mar 2025", "Mar 2026"]
    assert (out / "_all_balance_sheets_long.csv").read_text() == (
        "nse_symbol,year,line_item,parent_line_item,value_rs_cr\nTAC,Mar 2025,Reserves,,1.0\nTAC,Mar 2026,Reserves,,2.0\n")
    assert O.relabel(note=lambda m: None) == {}, "a second pass finds nothing to clean"


def test_a_long_file_without_a_final_newline_is_not_corrupted(tmp_path):
    p = tmp_path / "_all_long.csv"
    p.write_text("nse_symbol,year,metric,value\nAAA,Mar 2025,ROE %,20.0")
    O.upsert_long(p, "TAC", [{"nse_symbol": "TAC", "year": "Mar 2025", "metric": "ROE %", "value": 31.0}])
    assert p.read_text() == "nse_symbol,year,metric,value\nAAA,Mar 2025,ROE %,20.0\nTAC,Mar 2025,ROE %,31.0\n"


# ------------------------------------------------------------- the onboarding

@pytest.fixture
def stores(tmp_path, monkeypatch):
    """Every store redirected to an empty folder, every fetcher a stand-in."""
    dirs = {k: tmp_path / k for k in ("pl", "bs", "cf", "wc", "si", "calls", "ar", "ppt", "mgmt")}
    for d in dirs.values():
        d.mkdir()
    monkeypatch.setattr(O, "STATEMENTS", {
        "profit_loss": ("pl.py", "fetch_company_detailed", dirs["pl"], "_all_profit_loss_long.csv"),
        "balance_sheet": ("bs.py", "fetch_company_detailed", dirs["bs"], "_all_balance_sheets_long.csv"),
        "cash_flow": ("cf.py", "fetch_company_detailed", dirs["cf"], "_all_cash_flow_long.csv"),
        "working_capital": ("wc.py", "fetch_company", dirs["wc"], "_all_working_capital_long.csv")})
    for name, key in (("STOCKINFO_DIR", "si"), ("CALLS_DIR", "calls"), ("REPORTS_DIR", "ar"), ("DECKS_DIR", "ppt"),
                      ("MGMT_DIR", "mgmt")):
        monkeypatch.setattr(O, name, dirs[key])
    monkeypatch.setattr(O, "REGISTRY", tmp_path / "onboarded_companies.csv")
    monkeypatch.setattr(O, "ONBOARD_LOG", tmp_path / "_onboard_log.csv")
    monkeypatch.setattr(O, "LISTED", tmp_path / "listed_universe.csv")
    monkeypatch.setattr(O, "CONSTITUENTS", tmp_path / "constituents.csv")
    O.write_csv(O.LISTED, [
        {"symbol": "TAC", "company_name": "TAC Infosec Limited", "exchange": "NSE-SME", "series": "SM",
         "isin": "INE0SOY01013", "bse_code": "", "ticker": "TAC", "listing_date": "2024-04-05"},
        {"symbol": "526775", "company_name": "VALIANT COMMUNICATIONS LTD.", "exchange": "BSE", "series": "B",
         "isin": "INE760B01019", "bse_code": "526775", "ticker": "VALIANT", "listing_date": ""}], U.FIELDS)
    O.write_csv(O.CONSTITUENTS, [{"nse_symbol": "EMUDHRA", "company_name": "EMUDHRA LIMITED", "isin": "INE01QM01018"}],
                ["nse_symbol", "company_name", "isin"])
    calls: list = []

    def statement(sym):
        calls.append(("statement", sym))
        if sym == "526775":
            return None, [], "no_screener_page"
        df = pd.DataFrame({"Mar 2025": [10.0], "Mar 2026": [12.0]}, index=["Sales"])
        return df, [{"nse_symbol": sym, "year": "Mar 2026", "line_item": "Sales", "parent_line_item": "", "value": 12.0}], \
            "ok:consolidated"

    def stock(sym):
        calls.append(("stock", sym))
        code, body = mods["StockInfo/fetch_stock_info.py"]._http_get(
            f"https://query2.finance.yahoo.com/v8/finance/chart/{sym}.NS?period1=1&period2=2")
        calls.append(("yahoo", code))
        return pd.DataFrame({"Mar 2026": [100.0]}, index=["Stock Price (Rs)"]), "ok:FV=10"

    def concalls(sym, name, out_dir, years):
        calls.append(("concalls", sym, name))
        if sym == "TAC":
            raise RuntimeError("transcript host down")
        return "no_concalls_listed"

    def documents(symbols):
        calls.append(("documents", tuple(symbols)))
        (dirs["ar"] / symbols[0]).mkdir(exist_ok=True)
        (dirs["ar"] / symbols[0] / "Annual_Report_2026.txt").write_text("text")
        return [{"symbol": symbols[0], "status": "ok", "annual": 1, "ppt": 0}]

    mods = {
        "pl.py": types.SimpleNamespace(fetch_company_detailed=statement),
        "bs.py": types.SimpleNamespace(fetch_company_detailed=statement),
        "cf.py": types.SimpleNamespace(fetch_company_detailed=statement),
        "wc.py": types.SimpleNamespace(fetch_company=statement),
        "StockInfo/fetch_stock_info.py": types.SimpleNamespace(fetch_company=stock,
                                                              _http_get=lambda url, accept="text/html": (599, None)),
        "ConferenceCalls/fetch_concalls.py": types.SimpleNamespace(process_company=concalls),
        "InvestorPresentations/fetch_presentations.py": types.SimpleNamespace(run=documents),
        "ManagementInfo/fetch_management_info.py": types.SimpleNamespace(
            CACHE_DIR=tmp_path / "cache", process_company=lambda sym, out: "no_annual_reports"),
    }
    monkeypatch.setattr(O, "fetcher", lambda rel: mods[rel])
    yahoo: list = []
    monkeypatch.setattr(O, "_yahoo_get", lambda url: yahoo.append(url) or (200, "{}"))
    monkeypatch.setattr(O.time, "sleep", lambda s: None)
    return types.SimpleNamespace(dirs=dirs, calls=calls, yahoo=yahoo, root=tmp_path, mods=mods)


def test_a_company_is_brought_into_every_store(stores):
    rows = O.onboard(["TAC"], reason="a lead", skip=("filings",), note=lambda m: None)
    r = rows[0]
    assert r["symbol"] == "TAC" and r["exchange"] == "NSE-SME" and r["in_constituents"] == "no" and r["reason"] == "a lead"
    for key in ("pl", "bs", "cf", "wc", "si"):
        assert (stores.dirs[key] / "TAC.csv").exists(), key
    assert (stores.dirs["pl"] / "_all_profit_loss_long.csv").read_text().endswith("TAC,Mar 2026,Sales,,12.0\n")
    assert "TAC,ok:consolidated" in (stores.dirs["pl"] / "_fetch_log.csv").read_text()
    assert r["profit_loss"].startswith("ok") and r["stock_info"].startswith("ok")
    assert r["annual_reports"] == "ok: 1 report(s)" and r["presentations"] == "none listed"
    assert r["management_info"] == "none: no_annual_reports"
    assert list(csv.DictReader(open(O.REGISTRY)))[0]["symbol"] == "TAC"
    assert list(csv.DictReader(open(O.ONBOARD_LOG)))[0]["status"] == "onboarded"


def test_one_store_failing_does_not_stop_the_others(stores):
    r = O.onboard(["TAC"], skip=("filings",), note=lambda m: None)[0]
    assert r["concalls"].startswith("failed: RuntimeError: transcript host down")
    assert r["annual_reports"].startswith("ok"), "the stores after the failure were still filled"


def test_a_store_with_nothing_for_the_company_says_so(stores):
    r = O.onboard(["526775"], skip=("filings",), note=lambda m: None)[0]
    assert r["profit_loss"] == "none: no_screener_page" and not (stores.dirs["pl"] / "526775.csv").exists()
    assert "526775,no_screener_page" in (stores.dirs["pl"] / "_fetch_log.csv").read_text()
    assert r["concalls"] == "none: no_concalls_listed"


def test_a_bse_only_company_is_priced_under_its_bse_ticker(stores):
    O.onboard(["526775", "TAC"], skip=("filings",), note=lambda m: None)
    assert stores.yahoo[0] == "https://query2.finance.yahoo.com/v8/finance/chart/VALIANT.BO?period1=1&period2=2"
    assert "/TAC.NS?" in stores.yahoo[1]
    assert stores.mods["StockInfo/fetch_stock_info.py"]._http_get("x")[0] == 599, "the store's own getter is put back"


def test_what_is_on_file_is_not_fetched_again_unless_forced(stores):
    O.onboard(["TAC"], skip=("filings",), note=lambda m: None)
    n = len(stores.calls)
    r = O.onboard(["TAC"], skip=("filings",), note=lambda m: None)[0]
    assert r["profit_loss"] == "on file" and r["stock_info"] == "on file" and r["annual_reports"] == "on file"
    assert [c for c in stores.calls[n:] if c[0] in ("statement", "stock", "documents")] == []
    assert len(list(csv.DictReader(open(O.REGISTRY)))) == 1
    O.onboard(["TAC"], skip=("filings",), force=True, note=lambda m: None)
    assert ("statement", "TAC") in stores.calls[n:]
    assert (stores.dirs["pl"] / "_all_profit_loss_long.csv").read_text().count("TAC,") == 1


def test_a_symbol_on_no_exchange_list_is_refused_and_logged(stores):
    said = []
    assert O.onboard(["PRAMATECH"], skip=("filings",), note=said.append) == []
    assert "not on the NSE or BSE lists" in said[0]
    assert list(csv.DictReader(open(O.ONBOARD_LOG)))[0]["status"] == "not on the exchange lists"
    assert not O.REGISTRY.exists()


def test_a_universe_member_with_nothing_on_file_can_be_onboarded(stores):
    r = O.onboard(["EMUDHRA"], skip=("filings",), note=lambda m: None)[0]
    assert r["in_constituents"] == "yes" and r["company_name"] == "EMUDHRA LIMITED" and r["exchange"] == "NSE"


def test_skipped_steps_are_left_alone(stores):
    r = O.onboard(["TAC"], skip=("filings", "concalls", "documents", "management_info", "stock_info"),
                  note=lambda m: None)[0]
    assert r["concalls"] == "" and r["annual_reports"] == "" and r["stock_info"] == ""
    assert not any(c[0] in ("concalls", "documents", "stock") for c in stores.calls)


def test_filings_come_from_the_exchange_feed_and_are_merged_into_the_store(stores, monkeypatch):
    store = {"1": {"ann_id": "1", "symbol": "AAA", "date": "2025-01-01"}}
    saved = {}
    dr = types.SimpleNamespace(
        load_all=lambda: dict(store),
        save_all=lambda rows: saved.update(rows),
        feed_to_all=lambda feed, members: [{"ann_id": f["id"], "symbol": "TAC", "company": members["TAC"],
                                            "category": f["cat"], "attachment": "x.pdf"} for f in feed],
        eligible=lambda r: "noise-category" if r["category"] == "Trading Window" else "",
        read_one=lambda r: {**r, "read_status": "read", "first_text": "text/first/TAC_x.txt"})
    asked = []

    def get(url, timeout=60, headers=None):
        asked.append(url)
        return 200, b'[{"id": "9", "cat": "Press Release"}, {"id": "10", "cat": "Trading Window"}]' \
            if "from_date=01-04-2024" in url else b"[]"
    fa = types.SimpleNamespace(_get=get)
    stores.mods["Announcements/deep_read.py"] = dr
    stores.mods["Announcements/fetch_announcements.py"] = fa
    res = O.step_filings({"TAC": {"exchange": "NSE-SME", "company_name": "TAC Infosec Limited"},
                          "526775": {"exchange": "BSE", "company_name": "Valiant"}}, force=False, note=lambda m: None)
    assert res == {"TAC": "ok: 2 filing(s)", "526775": "none: no NSE feed for a BSE-only company"}
    assert all("index=sme&symbol=TAC" in u for u in asked) and len(asked) >= 2, "the SME board has its own feed; a year at a time"
    assert set(saved) == {"1", "9", "10"} and saved["9"]["read_status"] == "read"
    assert saved["10"]["read_status"] == "noise-category", "a routine filing is listed, its attachment not read"
    # a company whose filings are already in the store is not asked for again
    stores.mods["Announcements/deep_read.py"].load_all = lambda: {"9": {"ann_id": "9", "symbol": "TAC"}}
    asked.clear()
    assert O.step_filings({"TAC": {"exchange": "NSE", "company_name": "x"}}, force=False,
                          note=lambda m: None) == {"TAC": "on file"} and not asked


def test_a_feed_that_fails_is_that_company_status_not_a_crash(stores):
    stores.mods["Announcements/deep_read.py"] = types.SimpleNamespace(load_all=lambda: {}, save_all=lambda r: None)
    stores.mods["Announcements/fetch_announcements.py"] = types.SimpleNamespace(_get=lambda *a, **k: (403, b""))
    res = O.step_filings({"TAC": {"exchange": "NSE", "company_name": "x"}}, force=False, note=lambda m: None)
    assert res["TAC"].startswith("none: NSE feed for TAC: HTTP 403")


def test_the_long_files_can_be_rebuilt_from_the_company_files(stores):
    O.onboard(["TAC"], skip=("filings",), note=lambda m: None)
    long = stores.dirs["pl"] / "_all_profit_loss_long.csv"
    long.write_text("nse_symbol,year,line_item,parent_line_item,value\nAAA,Mar 2026,Sales,,1.0\n")   # a full re-fetch
    for rel in ("pl.py", "bs.py", "cf.py", "wc.py"):
        stores.mods[rel].reload_csv_to_long = lambda out_dir, sym: [
            {"nse_symbol": sym, "year": "Mar 2026", "line_item": "Sales", "parent_line_item": "", "value": 12.0}]
    counts = O.rebuild_long(note=lambda m: None)
    assert counts["profit_loss"] == 1 and counts["stock_info"] == 1
    assert long.read_text() == ("nse_symbol,year,line_item,parent_line_item,value\nAAA,Mar 2026,Sales,,1.0\n"
                                "TAC,Mar 2026,Sales,,12.0\n")


def test_has_business_documents(stores):
    assert not O.has_business_documents("TAC")
    (stores.dirs["calls"] / "TAC.pdf").write_bytes(b"%PDF")
    assert O.has_business_documents("TAC")
    (stores.dirs["ppt"] / "XYZ").mkdir()
    (stores.dirs["ppt"] / "XYZ" / "2026-05_presentation.txt").write_text("x")
    assert O.has_business_documents("XYZ")


# ------------------------------------- the two store parsers that were repaired

PAGE_NOW = """
<div class="documents annual-reports flex-column" style="flex: 1 1 180px"><h3>Annual reports</h3>
 <div class="show-more-box"><ul class="list-links">
  <li><a href="https://www.bseindia.com/xml-data/corpfiling/AttachHis/aaa.pdf" class="plausible" target="_blank">Annual Report 2026</a>
      <button data-url="/annual-reports/summary/1/">Summary</button> """ + "x" * 7000 + """</li>
  <li><a href="https://archives.nseindia.com/annual_reports/AR_2025.zip" target="_blank">Annual Report 2025</a></li>
 </ul></div></div>
<div class="documents concalls flex-column"><h3 class="margin-0">Concalls</h3><div class="show-more-box"><ul class="list-links">
  <li class="flex"><div class="ink-600">Nov 2026</div>
     <a class="button-chip" href="https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=t1.pdf&amp;x=1" target="_blank" title="Raw Transcript">Transcript</a>
     <button class="button-chip" data-url="/concalls/summary/1/">AI Summary</button>
     <a href="https://www.bseindia.com/p1.pdf" class="button-chip" target="_blank">PPT</a></li>
  <li class="flex"><div class="ink-600">Aug 2026</div><a href="https://www.bseindia.com/p2.pdf" class="button-chip">PPT</a></li>
</ul></div></div>"""
PAGE_BEFORE = """
<div class="documents annual-reports flex-column"><ul class="list-links">
  <li><a href="https://www.bseindia.com/bseplus/AnnualReport/500/2024.pdf">Financial Year 2024 <span>from bse</span></a></li></ul></div>
<div class="documents concalls flex-column"><ul class="list-links">
  <li>Nov 2023 <a class="concall-link" href="https://x/t.pdf" title="Raw Transcript">Transcript</a></li></ul></div>"""


def test_the_call_store_finds_transcripts_on_the_page_as_it_is_and_as_it_was():
    """screener.in renamed the transcript link's class; the store's parser
    had been finding no transcript for any company."""
    fc = O.fetcher("ConferenceCalls/fetch_concalls.py")
    assert fc.parse_concalls(PAGE_NOW) == [("Nov 2026", "https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=t1.pdf&x=1")], \
        "the transcript, not the presentation; a call with only a presentation has no transcript"
    assert fc.parse_concalls(PAGE_BEFORE) == [("Nov 2023", "https://x/t.pdf")]
    assert fc.parse_concalls("<html>nothing</html>") == []


def test_the_management_store_finds_annual_reports_on_the_page_as_it_is_and_as_it_was(monkeypatch):
    mi = O.fetcher("ManagementInfo/fetch_management_info.py")
    monkeypatch.setattr(mi, "_http_get", lambda url, timeout=25: PAGE_NOW.encode())
    assert mi.list_annual_reports("TAC") == [(2025, "https://archives.nseindia.com/annual_reports/AR_2025.zip"),
                                              (2026, "https://www.bseindia.com/xml-data/corpfiling/AttachHis/aaa.pdf")], \
        "an item made long by its summary buttons is still read to the end of the list"
    monkeypatch.setattr(mi, "_http_get", lambda url, timeout=25: PAGE_BEFORE.encode())
    assert mi.list_annual_reports("TAC") == [(2024, "https://www.bseindia.com/bseplus/AnnualReport/500/2024.pdf")]
    monkeypatch.setattr(mi, "_http_get", lambda url, timeout=25: None)
    assert mi.list_annual_reports("TAC") == []


def test_both_page_parsers_agree_on_the_calls():
    """The presentations store and the call store read the same list."""
    fc = O.fetcher("ConferenceCalls/fetch_concalls.py")
    fp = O.fetcher("InvestorPresentations/fetch_presentations.py")
    page = fp.parse_company_page(PAGE_NOW)
    assert [(label, tr) for label, tr, _ppt in page["calls"] if tr] == fc.parse_concalls(PAGE_NOW)
    assert [y for y, _ in page["annual_reports"]] == [2026, 2025]


# ---------------------------------------------- the files stored in the repo

def test_the_stored_list_covers_all_three_boards():
    rows = list(csv.DictReader(open(HERE / "listed_universe.csv")))
    by = {r["symbol"]: r for r in rows}
    assert len(rows) > 4000 and len(by) == len(rows), "one row per symbol"
    assert len({r["isin"] for r in rows}) == len(rows), "one row per company"
    counts = {x: sum(1 for r in rows if r["exchange"] == x) for x in ("NSE", "NSE-SME", "BSE", "BSE-SME")}
    assert counts["NSE"] > 2000 and counts["NSE-SME"] > 300 and counts["BSE"] > 500 and counts["BSE-SME"] > 100
    assert all(r["isin"].startswith("INE") for r in rows)
    assert by["TCS"]["exchange"] == "NSE" and by["TCS"]["bse_code"] == "532540"
    assert by["QUICKHEAL"]["company_name"].startswith("Quick Heal")
    assert by["TAC"]["exchange"] == "NSE-SME" and by["526775"]["ticker"] == "VALIANT"
    log = {r["source"]: r["status"] for r in csv.DictReader(open(HERE / "_fetch_log.csv"))}
    assert log == {"nse_main": "ok", "nse_sme": "ok", "bse_bhavcopy": "ok"}


def test_every_onboarded_company_is_where_the_skills_look():
    """The registry against the stores: what it says is on file is on
    file, in the per-company file AND in the long file every skill reads."""
    reg = list(csv.DictReader(open(HERE / "onboarded_companies.csv"))) if (HERE / "onboarded_companies.csv").exists() else []
    if not reg:
        pytest.skip("nothing onboarded")
    listed = {r["symbol"] for r in csv.DictReader(open(HERE / "listed_universe.csv"))}
    const = {r["nse_symbol"] for r in csv.DictReader(open(O.CONSTITUENTS))}
    long_syms = {store: set(pd.read_csv(out_dir / long_name, usecols=["nse_symbol"], dtype=str)["nse_symbol"])
                 for store, (_rel, _fn, out_dir, long_name) in O.STATEMENTS.items()}
    for r in reg:
        sym = r["symbol"]
        assert sym in listed or sym in const, f"{sym} is on no list"
        assert (r["in_constituents"] == "yes") == (sym in const)
        for store, (_rel, _fn, out_dir, _long) in O.STATEMENTS.items():
            on_file = (out_dir / f"{O.safe(sym)}.csv").exists()
            assert on_file == r[store].startswith(("ok", "on file")), (sym, store, r[store])
            assert on_file == (sym in long_syms[store]), f"{sym}: {store} per-company file and long file disagree"
        if r["concalls"].startswith("ok"):
            assert (O.CALLS_DIR / f"{O.safe(sym)}.pdf").exists(), sym
        if r["annual_reports"].startswith("ok"):
            assert any((O.REPORTS_DIR / sym).glob("Annual_Report_*.txt")), sym
            assert (O.REPORTS_DIR / sym / "_index.csv").exists(), sym
        if r["presentations"].startswith("ok"):
            assert any((O.DECKS_DIR / sym).glob("*_presentation.txt")), sym


def test_the_long_files_still_read_as_the_skills_read_them():
    """Appending onboarded companies must leave each long file one clean
    table: its own header once, numeric values, the old companies intact."""
    for store, (_rel, _fn, out_dir, long_name) in O.STATEMENTS.items():
        df = pd.read_csv(out_dir / long_name, dtype={"nse_symbol": str})
        value = [c for c in df.columns if c.startswith("value")][0]
        assert (df["nse_symbol"] != "nse_symbol").all(), f"{store}: a second header inside the file"
        assert pd.api.types.is_numeric_dtype(df[value]), f"{store}: non-numeric values"
        assert df["nse_symbol"].nunique() >= 742 and {"TCS", "INFY", "RELIANCE"} <= set(df["nse_symbol"])
        assert df["year"].astype(str).str.match(r"^[A-Z][a-z]{2} \d{4}$|^TTM$").all(), f"{store}: a malformed year"
    assert (O.STATEMENTS["profit_loss"][2] / "_all_profit_loss_long.csv").read_bytes().endswith(b"\n")
