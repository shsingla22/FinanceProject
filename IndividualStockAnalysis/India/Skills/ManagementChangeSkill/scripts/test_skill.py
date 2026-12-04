"""Offline tests of the ManagementChangeSkill — no network, no judge.

Run:  python3 -m pytest -q test_skill.py
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import sys
import zipfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import mgmt as M            # noqa: E402
import judge as J           # noqa: E402
import track as T           # noqa: E402
import analyze as AZ        # noqa: E402
import evaluate as EV       # noqa: E402

MF = M.MF
TODAY = dt.date(2026, 11, 26)


def flags(text):
    return sorted(M.kmp_flags(text))


# ------------------------------------------------------- the text, not the headline

def test_an_appointment_or_a_cessation_beside_a_top_seat_is_a_candidate():
    assert flags("Mr. Ravi Kumar has been appointed as Chief Financial Officer and KMP of the Company with effect from 1 June 2026.") == [("CFO", "appointment")]
    assert flags("Ms. Asha Rao, Chief Financial Officer, has tendered her resignation to pursue other opportunities.") == [("CFO", "cessation")]
    assert flags("Shri R K Sharma assumed charge as Director (Finance) of the Company today.") == [("CFO", "appointment")]
    assert ("MD", "cessation") in flags("Completion of Tenure of Shri K. Satyanarayana Raju as MD & CEO of the Bank on 31.12.2025.")
    assert ("CEO", "cessation") in flags("Completion of Tenure of Shri K. Satyanarayana Raju as MD & CEO of the Bank on 31.12.2025.")
    assert flags("The Board noted the sad demise of Mr. A B Shah, Chairman and Managing Director of the Company.") == [("MD", "cessation")]
    assert flags("Mr. P Nair will step down as Chief Executive Officer on 31 March 2026 and Ms. L Iyer will succeed him.") == [("CEO", "appointment")] \
        or ("CEO", "cessation") in flags("Mr. P Nair will step down as Chief Executive Officer on 31 March 2026 and Ms. L Iyer will succeed him.")


def test_a_reappointment_is_read_but_is_not_a_change():
    t = "The Board approved the re-appointment of Mr. P Q Rao as Managing Director & CEO for a further period of three years."
    assert flags(t) == []
    assert {(h["seat"], h["event"]) for h in M.kmp_hits(t)} == {("MD", "reappointment"), ("CEO", "reappointment")}
    assert flags("Extension of tenure of Shri A Kumar, Chairman & Managing Director, by one year.") == []


def test_the_disclosure_table_labels_are_not_events():
    """SEBI's table prints 'appointment, re-appointment, resignation, removal,
    death or otherwise' in every filing; that row label is not news."""
    t = ("Sr. Particulars Details 1 Reason for change viz. appointment, re-appointment, resignation, removal, death or otherwise "
         "Re-appointment of Mr. A B, Managing Director 2 Date of appointment/re-appointment/cessation (as applicable) & term of appointment "
         "1 April 2026, five years 3 Brief profile (in case of appointment) Enclosed")
    assert flags(t) == []
    t2 = ("Reason for change viz. appointment, resignation, removal, death or otherwise: Appointment of Mr. C D as Independent Director. "
          "This letter is signed by E F, Company Secretary. Copy to the Managing Director.")
    assert flags(t2) == []


def test_a_division_a_deputy_and_an_addressee_are_not_the_seat():
    assert flags("Mr. Chandrashekhar Shrotri has been appointed as Chief Executive Officer — Cable Solutions in the category of Senior Management.") == []
    assert flags("Mr. Supratik Roy has been appointed as CEO- Emerging Business of the Company w.e.f. December 01, 2025.") == []
    assert flags("Mr. S T Rao, Deputy Managing Director, retired from the services of the Bank.") == []
    assert flags("To, The Managing Director, Shree Cement Limited. I hereby tender my resignation from the position of Head - Marketing.") == []
    assert flags("I will be stepping down from my position as Chief Financial Officer of Cement Business of the group.") == []
    hits = M.kmp_hits("Mr. Vivek Abrol, Chief Executive Officer – FMEG Business, has tendered his resignation.")
    assert hits and all(h["unit"] for h in hits)


def test_the_person_nearest_the_seat_is_read():
    h = M.kmp_hits("Took note of the resignation of Mr. Anish Mathew, Chief Financial Officer, with effect from December 01, 2025.")
    assert h[0]["person"] == "Anish Mathew" and h[0]["event"] == "cessation" and "Anish Mathew" in h[0]["snippet"]


def test_a_headline_alone_decides_nothing():
    """'change in Management' is the headline of a new head of internal audit
    and of a new CEO alike: only the text separates them."""
    audit = "the Board approved the appointment of Mr. Chander Kant as EVP & Head-Internal Audit of the Company for a period of 3 years."
    row = {"category": "Change in Management", "headline": "has informed the Exchange about change in Management", "origin": "mgmt"}
    assert M.scan_filing(row, audit)["kmp_flags"] == []
    ceo = "the Board approved the appointment of Ms. Anita Rao as Managing Director & Chief Executive Officer of the Company."
    assert ("CEO", "appointment") in M.scan_filing(row, ceo)["kmp_flags"]
    # in a category that is not about management the mention must be in the opening of the document
    late = "x" * (M.KMP_OPENING_CHARS + 50) + " " + ceo
    assert M.scan_filing({**row, "category": "Press Release", "origin": "store"}, late)["kmp_flags"] == []
    assert M.scan_filing({**row, "category": "Press Release", "origin": "store"}, ceo)["kmp_flags"]


# ------------------------------------------------------------------ ownership

def test_ownership_language_counts_only_with_this_company_as_the_target():
    target = ("Open offer for acquisition of up to 26% of the equity share capital of the Company (Target Company) from the public shareholders "
              "by the Acquirer, pursuant to the share purchase agreement with the promoters of the Company.")
    assert "open_offer" in M.ownership_flags(target)
    buyer = "The Company has signed an agreement for acquisition of control of XYZ Private Limited, a maker of valves, for Rs. 200 crore."
    assert M.ownership_flags(buyer) == set()
    assert "reclassification" in M.ownership_flags("Application for re-classification of the outgoing promoters of the Company to public category under Regulation 31A.")
    assert "change_of_control" in M.ownership_flags("ABC Holdings will become the promoter of the Company and acquire control; change in control of the Company is subject to approvals.")


def test_the_shareholding_register_shows_a_change_of_hands():
    rows = [{"symbol": "RBL", "as_of": d, "promoter_pct": v} for d, v in
            (("2025-06-30", "0"), ("2025-09-30", "0"), ("2025-12-31", "0"), ("2026-06-30", "60.0"), ("2026-09-30", "59.88"))]
    rows += [{"symbol": "QIP", "as_of": d, "promoter_pct": v} for d, v in (("2025-09-30", "52.1"), ("2026-09-30", "49.2"))]
    rows += [{"symbol": "FLAT", "as_of": d, "promoter_pct": v} for d, v in (("2025-09-30", "61.2"), ("2026-09-30", "61.0"))]
    rows += [{"symbol": "SELL", "as_of": d, "promoter_pct": v} for d, v in (("2025-09-30", "40.0"), ("2026-03-31", "37.5"), ("2026-09-30", "37.4"))]
    rows += [{"symbol": "LATER", "as_of": "2027-03-31", "promoter_pct": "5"}]
    mv = M.shareholding_moves(rows, TODAY)
    assert mv["RBL"]["base"] == ("2025-09-30", 0.0) and mv["RBL"]["latest"][1] == 59.88 and mv["RBL"]["level"] == "major"
    assert set(mv["RBL"]["crossed"]) == {"above 50%", "above 25%", "from nil"}
    assert mv["QIP"]["level"] == "major" and mv["QIP"]["crossed"] == ["below 50%"]        # a small move that crosses a threshold
    assert mv["FLAT"]["level"] == "none" and mv["SELL"]["level"] == "minor" and mv["SELL"]["change"] == -2.6
    assert "LATER" not in mv                                                               # nothing after the run date


def test_reg29_disclosures_and_deals_are_summed_per_company():
    sast = [{"symbol": "A", "date": "2026-03-01", "acquirer": "Promoter One", "promoter": "Y", "pct_sold": "3.5", "pct_acquired": "", "pct_after": "40"},
            {"symbol": "A", "date": "2026-04-01", "acquirer": "Promoter One", "promoter": "Y", "pct_sold": "2.0", "pct_acquired": "", "pct_after": "38"},
            {"symbol": "A", "date": "2024-04-01", "acquirer": "Promoter One", "promoter": "Y", "pct_sold": "9.0", "pct_acquired": "", "pct_after": "49"},
            {"symbol": "B", "date": "2026-05-01", "acquirer": "Big Fund", "promoter": "N", "pct_sold": "", "pct_acquired": "6", "pct_after": "26.1"},
            {"symbol": "C", "date": "2026-05-01", "acquirer": "Small Fund", "promoter": "N", "pct_sold": "", "pct_acquired": "1", "pct_after": "5.2"}]
    s = M.sast_summary(sast, TODAY)
    assert s["A"]["promoter_sold"] == 5.5 and s["A"]["level"] == "major"                   # the 2024 row is outside the window
    assert s["B"]["level"] == "major" and s["B"]["outsiders"][0]["acquirer"] == "Big Fund" and s["C"]["level"] == "none"
    deals = [{"symbol": "E", "date": "2026-09-01", "client": "EPSILON BIDCO PTE LTD", "side": "SELL", "quantity": "2600"},
             {"symbol": "E", "date": "2026-09-01", "client": "Broker X", "side": "BUY", "quantity": "900"},
             {"symbol": "E", "date": "2026-09-01", "client": "Broker X", "side": "SELL", "quantity": "900"}]
    d = M.deals_summary(deals, TODAY, {"E": 10000.0})
    assert d["E"]["top_seller_pct"] == 26.0 and d["E"]["level"] == "major"
    assert next(c for c in d["E"]["clients"] if c["client"] == "BROKER X")["net_sold_pct"] == 0.0   # a broker crossing both sides


# ---------------------------------------------------------------------- calls

CALLS = ("Call: Nov 2025\nManagement: Mr. Anil Mehta – Managing Director & CEO; Mr. Ravi Shah – Chief Financial Officer\n"
         "Moderator: Welcome.\nAnil Mehta: Good quarter.\n"
         "Call: Aug 2026\nManagement: Mr. Anil Mehta – Managing Director & CEO; Ms. Priya Nair – Chief Financial Officer\n"
         "Anil Mehta: I would like to welcome Priya Nair who has joined us as our new CFO. Ravi has moved on.\n"
         "Analyst: Is there any change in control or open offer expected after the promoters sold their stake?\n")


def test_the_calls_roster_and_the_calls_words():
    secs = M.call_sections(CALLS)
    assert [s[0] for s in secs] == ["Nov 2025", "Aug 2026"]
    r = M.roster(secs[0][2])
    assert r["CFO"] == {"ravi shah"} and r["MD"] == {"anil mehta"} and r["CEO"] == {"anil mehta"}
    ch = M.roster_changes("X", TODAY, text=CALLS)
    assert [(c["seat"], c["before"], c["after"]) for c in ch] == [("CFO", ["ravi shah"], ["priya nair"])]
    hits = M.call_hits("X", TODAY, text=CALLS)
    assert {h["kind"] for h in hits} == {"kmp", "ownership"} and all(h["call"] == "Aug 2026" for h in hits)
    assert M.same_person("R. Shah", "Ravi Shah") and not M.same_person("Ravi Shah", "Priya Nair")


# ---------------------------------------------------------------- the numbers

def _write(path: Path, header: list[str], rows: list[list]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


@pytest.fixture(autouse=True)
def no_real_price_files(tmp_path, monkeypatch):
    """Every test reads only the price files it writes itself."""
    monkeypatch.setattr(T, "BUNDLES", tmp_path / "_no_bundles")
    monkeypatch.setattr(T, "SYMBOL_CHANGES", tmp_path / "_no_symbol_changes.csv")
    T.reset_price_caches()
    yield
    T.reset_price_caches()


@pytest.fixture
def statements(tmp_path, monkeypatch):
    ys = ["Mar 2021", "Mar 2022", "Mar 2023", "Mar 2024", "Mar 2025", "Mar 2026"]
    for name in ("PNL", "BS", "CASH", "WC", "MGMT_INFO"):
        monkeypatch.setattr(T, name, tmp_path / name)
    _write(tmp_path / "PNL" / "CO.csv", ["", "parent_line_item"] + ys,
           [["Sales", ""] + [100, 110, 121, 133.1, 146.4, 161.1], ["Operating Profit", ""] + [10, 12, 15, 18, 22, 26],
            ["Net Profit", ""] + [5, 6, 8, 10, 12, 15], ["EPS in Rs", ""] + [1, 1.2, 1.6, 2, 2.4, 3]])
    _write(tmp_path / "BS" / "CO.csv", ["", "parent_line_item"] + ys,
           [["Equity Capital", ""] + [10] * 6, ["Reserves", ""] + [40, 45, 52, 60, 70, 82], ["Borrowings", ""] + [30, 28, 25, 20, 15, 10]])
    _write(tmp_path / "CASH" / "CO.csv", ["", "parent_line_item"] + ys,
           [["Cash from Operating Activity", ""] + [8, 9, 11, 13, 16, 19], ["Free Cash Flow", ""] + [3, 4, 5, 6, 8, 10]])
    _write(tmp_path / "WC" / "CO.csv", ["metric"] + ys, [["ROCE %"] + [12, 14, 16, 18, 20, 22], ["Working Capital Days"] + [60, 58, 55, 50, 48, 45]])
    _write(tmp_path / "PNL" / "BANK.csv", ["", "parent_line_item"] + ys,
           [["Revenue", ""] + [50, 55, 60, 70, 80, 90], ["Financing Profit", ""] + [5, 6, 7, 9, 10, 12], ["Net Profit", ""] + [4, 5, 6, 7, 8, 9]])
    _write(tmp_path / "MGMT_INFO" / "CO.csv", ["role", "name", "qualification", "experience", "years_present", "status", "first_seen_in_ar"],
           [["CFO", "Ravi  Shah", "", "", "FY2022–FY2025", "current", ""], ["Managing Director", "Anil Mehta-", "", "", "FY2021–FY2025", "current", ""]])
    _write(tmp_path / "MGMT_INFO" / "OTHER.csv", ["role", "name", "qualification", "experience", "years_present", "status", "first_seen_in_ar"],
           [["CFO", "Priya Nair", "", "", "FY2022–FY2024", "exited", ""]])
    _write(tmp_path / "PNL" / "OTHER.csv", ["", "parent_line_item"] + ys,
           [["Sales", ""] + [200, 220, 260, 300, 310, 320], ["Operating Profit", ""] + [20, 24, 30, 36, 37, 38], ["Net Profit", ""] + [10, 12, 16, 20, 20, 21]])
    monkeypatch.setattr(T, "_INFO", None)
    return tmp_path


def test_three_years_of_financials_computed_here(statements):
    f = T.financials("CO")
    rows = {r["metric"]: r["values"] for r in f["rows"]}
    assert f["years"] == ["Mar 2024", "Mar 2025", "Mar 2026"]
    assert rows["Sales (₹ cr)"] == [133.1, 146.4, 161.1] and rows["Sales growth (%)"] == [10.0, 10.0, 10.0]
    assert rows["Operating profit margin (%)"] == [13.5, 15.0, 16.1] and rows["ROCE (%)"] == [18.0, 20.0, 22.0]
    assert rows["ROE (%)"] == [14.3, 15.0, 16.3] and rows["Debt / equity (x)"] == [0.29, 0.19, 0.11]
    b = T.financials("BANK")                                  # a lender's statement uses other line names
    assert b["lender"] and [r["metric"] for r in b["rows"]][:3] == ["Revenue (₹ cr)", "Revenue growth (%)", "Financing profit (₹ cr)"]
    assert not T.financials("NOPE")["available"]


def test_a_tenure_record_runs_from_the_year_before_to_the_last_full_year(statements):
    rec = T.tenure_record("CO", 2023, 2026)                   # took the seat in FY2023; base is FY2022
    assert (rec["from"], rec["to"], rec["years"]) == ("Mar 2022", "Mar 2026", 4)
    rows = {r["metric"]: r for r in rec["rows"]}
    assert rows["Sales (₹ cr)"]["change"] == "+10.0% a year over 4 years" and rows["ROCE (%)"]["change"] == "+8.0 pts"
    assert rows["Borrowings (₹ cr)"]["change"] == "-18"
    assert T.tenure_record("CO", 2015, 2026)["clipped"]       # the statements on file start later than the tenure
    assert not T.tenure_record("CO", None, 2026)["available"] and not T.tenure_record("CO", 2027, 2026)["available"]
    assert T.tenure_record("CO", 2026, 2026)["years"] == 1
    assert (T.fy_of("2019-07-01"), T.fy_of("2019-02-15"), T.fy_of("2019"), T.fy_of("FY2021"), T.fy_of("April 2022"), T.fy_of("not stated")) == (2020, 2019, 2020, 2021, 2023, None)


def test_people_are_matched_across_spellings_never_on_one_word(statements):
    assert T.same_person("K. Krithivasan Iyer", "K Krithivasan Iyer") and T.same_person("Sandeep Tandon", "Sandeep Kumar Tandon")
    assert not T.same_person("Amit Shah", "Anil Shah") and not T.same_person("Shah", "Ravi Shah")
    assert T.seat_since("CO", "Ravi Shah", "CFO") == 2022 and T.seat_since("CO", "Anil Mehta", "MD") == 2021
    assert [(s["symbol"], s["role"], s["first_fy"], s["last_fy"]) for s in T.seats_held("Priya Nair", exclude_symbol="CO")] == [("OTHER", "CFO", 2022, 2024)]


def test_track_records_of_outgoing_and_incoming(statements):
    ch = {"group": "CFO", "seat": "CFO", "announced_on": "2026-06-10",
          "outgoing": {"name": "Ravi Shah", "last_day": "2026-06-30", "in_seat_since": "not stated"},
          "incoming": {"name": "Priya Nair", "from_where": "external", "experience_years": "22 years", "profile": "A chartered accountant.",
                       "previous_roles": [{"company": "Other Limited", "role": "Chief Financial Officer", "from": "2021", "to": "2024"},
                                          {"company": "Other Limited", "role": "Deputy CFO", "from": "2018", "to": "2021"}]}}
    out = AZ.outgoing_record("CO", ch)
    assert out["since_fy"] == 2022 and "annual reports" in out["since_basis"] and (out["from"], out["to"]) == ("Mar 2021", "Mar 2026")
    inc = AZ.incoming_record("CO", ch, {"CO": "Co Ltd.", "OTHER": "Other Ltd."})
    assert inc["previous_roles"][0]["symbol"] == "OTHER" and len(inc["records"]) == 1          # the deputy seat draws no record
    assert inc["records"][0]["company"] == "Other Limited" and inc["records"][0]["from"] == "Mar 2021"
    # nothing on file about when they took the seat: the last five years, marked as context only
    ch2 = {**ch, "outgoing": {"name": "Unknown Person", "last_day": "2026-06-30", "in_seat_since": ""}}
    ctx = AZ.outgoing_record("CO", ch2)
    assert ctx["context_only"] and ctx["since_fy"] is None and ctx["years"] == 5
    assert not AZ.incoming_record("CO", {**ch, "incoming": {"name": ""}}, {})["available"]


def test_a_price_across_a_split_or_demerger_is_not_compared(monkeypatch):
    monkeypatch.setattr(T, "price_since", lambda s, a, t: {"available": True, "before": ("2026-04-17", 787.5), "latest": ("2026-11-13", 259.7), "change_pct": -67.0})
    p = AZ.price_block("VEDL", "2026-04-20", TODAY, {"VEDL": [("2026-05-01", "Demerger")]})
    assert "Demerger on 2026-05-01" in p["not_comparable"]
    monkeypatch.setattr(T, "price_since", lambda s, a, t: {"available": True, "before": ("2026-04-17", 100.0), "latest": ("2026-11-13", 112.0), "change_pct": 12.0})
    assert "not_comparable" not in AZ.price_block("X", "2026-04-20", TODAY, {})


# ------------------------------------------------------------------ the judge

def test_the_judge_is_cached_and_a_bad_answer_is_asked_again(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(J, "_MEM", None)
    calls = []
    def runner(q):
        calls.append(q)
        return "not json" if len(calls) == 1 else 'Here: ```json\n{"changes": [], "read": "nothing",}\n```'
    a = J.ask("K::seat", "s1", "prompt", runner=runner)
    assert a["status"] == "judged" and a["read"] == "nothing" and len(calls) == 2 and "previous answer was not valid JSON" in calls[1]
    assert J.ask("K::seat", "s1", "prompt", runner=runner)["status"] == "cached" and len(calls) == 2
    assert J.ask("K::seat", "s2", "prompt", allow_ai=False)["status"] == "not assessed"          # a new stamp is a new question
    assert J.ask("Z", "s", "p", runner=lambda q: "no braces at all")["status"].startswith("judge failed")
    assert json.loads((tmp_path / "cache.json").read_text())["K::seat"]["stamp"] == "s1"


def _cand(tmp_path, texts: dict[str, str], own: bool = False):
    rows = []
    for i, (date, text) in enumerate(texts.items()):
        p = tmp_path / f"f{i}.txt"
        p.write_text(text)
        rows.append({"date": date, "symbol": "CO", "company": "Co Ltd.", "category": "Change in Management", "headline": "change in Management",
                     "attachment": f"https://x/{i}.pdf", "ann_id": str(i), "text_path": str(p), "origin": "mgmt", "flags": [], "hits": []})
    return {"symbol": "CO", "company": "Co Ltd.",
            "seat": {"candidate": True, "why": ["x"], "filings": [] if own else rows, "calls": [], "roster": []},
            "own": {"candidate": own, "why": [], "filings": rows if own else [], "calls": [], "shareholding": {}, "sast": {}, "sast_rows": [],
                    "deals": {}, "notes": [], "minor": []}}


def test_every_name_and_quote_must_be_in_the_documents(tmp_path):
    c = _cand(tmp_path, {"2026-06-10": "The Board took note of the resignation of Mr. Ravi  Shah, Chief Financial\nOfficer of the Company, "
                                       "with effect from June 30, 2026, and approved the appointment of Ms. Priya Nair as Chief Financial Officer."})
    res = {"status": "judged", "changes": [
        {"seat": "CFO", "designation_as_written": "Chief Financial Officer", "is_change": True,
         "outgoing": {"name": "Ravi Shah", "last_day": "2026-06-30", "reason": "resignation"},
         "incoming": {"name": "Priya Nair", "effective": "2026-07-01"}, "status": "announced, not yet effective", "announced_on": "2026-06-10",
         "quote": "took note of the resignation of Mr. Ravi Shah, Chief Financial Officer of the Company, with effect from June 30, 2026"},
        {"seat": "CEO", "is_change": True, "outgoing": {"name": "Invented Person"}, "incoming": {"name": ""}, "announced_on": "2026-06-10", "quote": "made up"},
        {"seat": "MD", "is_change": False, "not_a_change_because": "re-appointment", "outgoing": {"name": "Anil Mehta"}, "incoming": {}},
        {"seat": "CFO", "is_change": True, "outgoing": {"name": "Ravi Shah"}, "incoming": {"name": "Priya Nair"}, "announced_on": "2026-06-10", "quote": "x"}]}
    out = AZ.settle_seat(c, res, "2025-11-26", "2026-11-26")
    kept = [ch for ch in out if not ch.get("dropped")]
    assert len(kept) == 1 and kept[0]["verified"] and kept[0]["group"] == "CFO" and kept[0]["sources"][0]["attachment"] == "https://x/0.pdf"
    assert {ch["dropped"] for ch in out if ch.get("dropped")} == {"a name the judge gave is not in the documents", "not a change: re-appointment"}
    assert len(out) == 3                                                          # the repeated CFO entry is one change
    assert AZ.settle_seat(c, {"status": "judge failed: x"}, "2025-11-26", "2026-11-26") == []


def test_a_change_outside_the_window_is_dropped(tmp_path):
    c = _cand(tmp_path, {"2026-01-05": "Mr. Old Timer retired as Managing Director on 30 June 2024. Ms. New Chief was appointed Managing Director."})
    res = {"status": "judged", "changes": [{"seat": "MD", "is_change": True, "outgoing": {"name": "Old Timer", "last_day": "2024-06-30"},
                                            "incoming": {"name": "New Chief", "effective": "2024-07-01"}, "announced_on": "2024-06-01",
                                            "quote": "Mr. Old Timer retired as Managing Director on 30 June 2024"}]}
    out = AZ.settle_seat(c, res, "2025-11-26", "2026-11-26")
    assert out[0]["dropped"].startswith("before the window")
    assert AZ.seat_group("MD & CEO", "Managing Director & CEO") == "CEO/MD" and AZ.seat_group("CFO", "Whole-time Director & CFO") == "CFO"
    assert AZ.seat_group("CMD", "Chairman and Managing Director (also Director Finance)") == "CEO/MD"


def test_ownership_verdicts_are_kept_or_set_aside(tmp_path):
    c = _cand(tmp_path, {"2026-06-19": "Pursuant to the Open Offer and the Preferential Issue, the Acquirer Emirates NBD Bank has acquired control over the "
                                       "Target Company and has become the promoter of the Target Company."}, own=True)
    res = {"status": "judged", "verdict": "change_of_control", "what_happened": "Emirates NBD took 60%.", "outgoing_owner": {"name": "not stated"},
           "incoming_owner": {"name": "Emirates NBD Bank (P.J.S.C.)", "stake_after": "60%"}, "mode": "preferential issue", "control_changes": True,
           "dates": [{"event": "completion", "date": "2026-06-18"}, {"event": "bad", "date": "soon"}], "announced_on": "2025-10-18",
           "quote": "the Acquirer Emirates NBD Bank has acquired control over the Target Company and has become the promoter"}
    o = AZ.settle_own(c, res)
    assert o["keep"] and o["verified"] and o["label"] == "New controlling owner" and len(o["dates"]) == 1 and o["outgoing_owner"] == {}
    assert o["arriving"][0]["name"] == "Emirates NBD Bank (P.J.S.C.)" and o["leaving"] == [] and o["status"] == "completed"
    assert not AZ.settle_own(c, {**res, "verdict": "dilution_only"})["keep"]
    assert not AZ.settle_own(c, {**res, "incoming_owner": {"name": "Zebra Capital Partners"}})["verified"]
    assert AZ.settle_own(c, {"status": "not assessed"}) == {}


def test_documents_fit_the_budget_without_losing_a_filing(tmp_path):
    c = _cand(tmp_path, {"2026-03-01": "OLD " + "o" * 500, "2026-06-01": "MID " + "m" * 9000, "2026-09-01": "NEW " + "n" * 9000})
    full = AZ.docs_text(c["seat"]["filings"], budget=50_000)
    assert full.index("NEW ") < full.index("MID ") < full.index("OLD ") and "characters]" not in full
    tight = AZ.docs_text(c["seat"]["filings"], budget=7_000)
    assert all(k in tight for k in ("NEW ", "MID ", "OLD ")) and "characters]" in tight and len(tight) < 7_400


# -------------------------------------------------------------- end to end

def test_run_end_to_end_with_a_fake_judge(tmp_path, monkeypatch, statements):
    data = tmp_path / "data"
    texts = {
        "1": ("CO", "2026-06-10", "Change in Management", "The Board took note of the resignation of Mr. Anil Mehta, Managing Director of the Company, "
              "with effect from June 30, 2026 and approved the appointment of Ms. Priya Nair as Managing Director & CEO with effect from July 1, 2026. "
              "The Board also took note of the resignation of Mr. Ravi Shah, Chief Financial Officer, and appointed Mr. Dev Rao as Chief Financial Officer."),
        "2": ("CO", "2026-02-01", "Appointment", "The Board approved the re-appointment of Mr. Anil Mehta as Managing Director for five years."),
        "3": ("OTHER", "2026-03-03", "Change in Management", "Appointment of Mr. Chander Kant as Head-Internal Audit of the Company."),
        "4": ("OTHER", "2026-07-07", "Updates", "Open offer for acquisition of up to 26% of the equity share capital of the Company (Target Company) by "
              "Big Buyer Limited. Big Buyer Limited will acquire control and become the promoter of the Company. Big Buyer Limited is a maker of valves."),
        "5": ("QUIET", "2026-05-05", "Updates", "The promoters of the Company sold 3% of the equity share capital of the Company in the open market; "
              "the promoters of the Company continue to hold 57% and there is no change in control of the Company."),
    }
    rows = []
    for aid, (sym, date, cat, text) in texts.items():
        p = data / f"{aid}.txt"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        rows.append({"date": date, "symbol": sym, "company": f"{sym.title()} Ltd.", "category": cat, "headline": "has informed the Exchange",
                     "attachment": f"https://x/{aid}.pdf", "ann_id": aid, "text_path": str(p), "origin": "mgmt"})
    monkeypatch.setattr(M, "load_filings", lambda today, days=365: list(rows))
    monkeypatch.setattr(M.FA, "universe", lambda: {"CO": "Co Ltd.", "OTHER": "Other Ltd.", "QUIET": "Quiet Ltd."})
    monkeypatch.setattr(AZ, "SCAN_CACHE", tmp_path / "scan.json.gz")
    monkeypatch.setattr(M, "call_text", lambda s: "")
    monkeypatch.setattr(AZ, "warm_calls", lambda syms, workers=6: None)
    monkeypatch.setattr(AZ, "scan_all", lambda filings, workers=6: {r["ann_id"]: AZ._scan_job(r)[1] for r in filings})
    shp = [{"symbol": "OTHER", "as_of": "2025-09-30", "promoter_pct": "55", "notes": ""}, {"symbol": "OTHER", "as_of": "2026-09-30", "promoter_pct": "0", "notes": ""},
           {"symbol": "QUIET", "as_of": "2025-09-30", "promoter_pct": "60", "notes": ""}, {"symbol": "QUIET", "as_of": "2026-09-30", "promoter_pct": "54", "notes": ""}]
    monkeypatch.setattr(M.MF, "read_csv", lambda path: shp if path == M.MF.SHP else [])
    monkeypatch.setattr(M, "shares_outstanding", lambda as_of=None: {})
    monkeypatch.setattr(AZ, "corporate_actions", lambda today, days: {})
    monkeypatch.setattr(T, "price_since", lambda s, a, t: {"available": False})
    monkeypatch.setattr(T, "trading_statuses", lambda today, sessions=5, reach=45: {
        "as_of": "2026-11-26", "days": ["2026-11-25", "2026-11-26"],
        "symbols": {s: {"trading": True, "last_traded": "2026-11-26", "close": 100.0, "series": "EQ", "days_traded": 2} for s in ("CO", "OTHER", "QUIET")}})
    monkeypatch.setattr(AZ, "current_symbols", lambda: {})
    monkeypatch.setattr(J, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(J, "_MEM", None)
    AZ.set_out_dir(tmp_path / "out")
    asked = []
    def runner(q):
        asked.append(q)
        if "HOW THE CHANGE OF OWNERSHIP WAS STRUCTURED" in q:
            return json.dumps({"structure": "A share purchase agreement for 29%, then a mandatory open offer for 26%.",
                               "legs": [{"leg": "share purchase agreement", "from": "the old promoters", "to": "Big Buyer Limited", "shares": "2,900",
                                         "pct_of_capital": "29%", "price": "Rs 100", "value": "Rs 2.9 lakh", "status": "completed", "waits_on": "none"},
                                        {"leg": "open offer", "from": "public shareholders", "to": "Big Buyer Limited", "shares": "2,600",
                                         "pct_of_capital": "26%", "price": "Rs 100", "value": "", "status": "pending", "waits_on": "SEBI observations"}],
                               "timeline": [{"date": "2026-08-20", "event": "Shares under the agreement transferred", "leg": "share purchase agreement",
                                             "moved": "2,900 shares, 29%", "price": "Rs 100", "incoming_owner_holds": "29%", "outgoing_owner_holds": "0%",
                                             "promoter_group_holds": "29%", "who_controls": "Big Buyer Limited", "source": "filing of 2026-08-20"},
                                            {"date": "2026-07-07", "event": "Agreement signed and open offer announced", "leg": "agreement signed",
                                             "moved": "none", "incoming_owner_holds": "0%", "outgoing_owner_holds": "55%", "source": "filing of 2026-07-07"},
                                            {"date": "soon", "event": "junk without a date"}],
                               "before": "Old promoters 55%, public 45%", "after": "Big Buyer 29% and up to 55% after the offer",
                               "still_to_come": "The open offer, expected in October 2026."})
        if "profile of the INCOMING OWNER" in q:
            return json.dumps({"incoming_owner": "Big Buyer Limited", "who_they_are": "A maker of valves.", "who_controls_them": "the Buyer family",
                               "kind": "strategic buyer from another industry", "size": "revenue Rs 900 crore in FY2026",
                               "financials": [{"year": "FY2026", "revenue": "Rs 900 crore", "profit": "Rs 80 crore", "net_worth": "Rs 500 crore"}],
                               "other_holdings": ["Valve Co"], "record": "not stated", "why_they_are_buying": "to enter the business",
                               "plans_for_the_company": "not stated", "quote": "Big Buyer Limited is a maker of valves"})
        if "PROMOTERS / OWNERS" in q and "Quiet" in q:
            return json.dumps({"verdict": "stake_change_no_control_change", "stage": "completed", "what_happened": "Promoters sold 3% and keep control.",
                               "leaving": [], "staying": [{"name": "the Quiet family", "ultimate_owner": "the Quiet family", "stake_before": "60%", "stake_after": "54%"}],
                               "arriving": [], "quote": "there is no change in control of the Company"})
        if "PROMOTERS / OWNERS" in q:
            return json.dumps({"verdict": "change_of_control", "stage": "in progress", "what_happened": "Big Buyer is taking control from the old promoters.",
                               "leaving": [{"name": "Old Promoter Holdings Private Limited", "ultimate_owner": "the Old family", "kind": "founder family",
                                            "stake_before": "55%", "stake_after": "0%", "why": "to exit the business"}],
                               "staying": [],
                               "arriving": [{"name": "Big Buyer Limited", "ultimate_owner": "the Buyer family", "kind": "strategic buyer",
                                             "stake_after": "29%", "who_they_are": "a buyer"}],
                               "control_before": "the Old family", "control_after": "Big Buyer (sole)",
                               "mode": "open offer", "open_offer": {"made": True, "price": "100", "size": "26%", "status": "announced"},
                               "final_holding": {"outgoing": "Nil (0.00%)", "incoming": "55.00% (on completion)", "staying": "not applicable",
                                                 "basis": "on completion of the share purchase and the open offer at full acceptance"},
                               "acquired_by": ["share purchase from the earlier promoter", "open offer to public shareholders"],
                               "how_acquired": "Big Buyer buys 29% from the old promoters at ₹100 and offers to buy 26% from the public at ₹100.",
                               "control_changes": True, "dates": [], "announced_on": "2026-07-07",
                               "quote": "Big Buyer Limited will acquire control and become the promoter of the Company"})
        return json.dumps({"changes": [
            {"seat": "MD & CEO", "designation_as_written": "Managing Director & CEO", "is_change": True,
             "outgoing": {"name": "Anil Mehta", "last_day": "2026-06-30", "reason": "resignation", "in_seat_since": "not stated"},
             "incoming": {"name": "Priya Nair", "effective": "2026-07-01", "from_where": "external", "qualifications": "chartered accountant",
                          "profile": "Ms. Nair has led finance and operations for two decades.",
                          "previous_roles": [{"company": "Other Limited", "role": "Chief Executive Officer", "from": "2021", "to": "2024"}]},
             "status": "announced, not yet effective", "announced_on": "2026-06-10",
             "quote": "approved the appointment of Ms. Priya Nair as Managing Director & CEO with effect from July 1, 2026"},
            {"seat": "CFO", "designation_as_written": "Chief Financial Officer", "is_change": True,
             "outgoing": {"name": "Ravi Shah", "last_day": "2026-06-30", "reason": "resignation"}, "incoming": {"name": "Dev Rao", "effective": "2026-07-01"},
             "status": "effective", "announced_on": "2026-06-10", "quote": "appointed Mr. Dev Rao as Chief Financial Officer"},
            {"seat": "MD", "is_change": False, "not_a_change_because": "re-appointment", "outgoing": {"name": "Anil Mehta"}, "incoming": {}}]})
    class A:                                   # noqa: D401
        as_of, days, only, quick, workers, out = "2026-11-26", 365, "", False, 2, None
    rec = AZ.cmd_run(A, runner=runner)
    cos = {c["symbol"]: c for c in rec["companies"]}
    # the head of internal audit was never put to the judge; the seats, the two ownership cases and the buyer were
    assert len(asked) == 5 and not cos["OTHER"]["seat"]["candidate"] and cos["OTHER"]["own"]["candidate"]
    assert cos["CO"]["has_change"] and cos["OTHER"]["ownership"]["verdict"] == "change_of_control"
    md = (tmp_path / "out" / "MANAGEMENT_CHANGE_REPORT.md").read_text()
    heads = ["## 1. Companies where the ownership is changing", "## 2. The incoming owners", "## 3. MD / CEO changes", "## 4. The new MDs and CEOs"]
    assert [h for h in heads if h in md] == heads and md.index(heads[0]) < md.index(heads[1]) < md.index(heads[2]) < md.index(heads[3])
    # 1 and 2: only the change of control; the promoter who sold 3% and kept control is read, kept in the CSV, and not listed
    assert "**Incoming owner: Big Buyer Limited** · ultimately the Buyer family · New controlling owner · in progress" in md
    assert "| FY2026 | Rs 900 crore | Rs 80 crore | Rs 500 crore |" in md
    # section 1's row: the kind of change; the outgoing promoter and its final holding; the new promoter and its final holding
    # (each by its ultimate owner, the vehicle in brackets); how the stake was acquired; who stays; the register; the status
    assert ("| Outgoing promoter | Outgoing promoter's final holding | New promoter | New promoter's final holding | Staying promoter | "
            "Promoter group (NSE register) | Status | Share price at announcement | Present share price | Return till today | CAGR | How the change happened |") in md
    assert ("| **OTHER** — Other Ltd. | New controlling owner | the Old family (Old Promoter Holdings Private Limited) | **0%** (was 55%) on completion | "
            "the Buyer family (Big Buyer Limited) | **55%** on completion | nobody | 55.0% → 0.0% | in progress, first shown 2026-07-07 | "
            "— | — | — | — | **Share purchase from the promoter** (with Open offer) |") in md
    # and the same two things in the explanation under it
    assert ("**Final shareholding:** Outgoing promoter — the Old family (Old Promoter Holdings Private Limited): **0%** (was 55%) on completion; "
            "New promoter — the Buyer family (Big Buyer Limited): **55%** on completion. "
            "*Basis: on completion of the share purchase and the open offer at full acceptance.*") in md
    assert ("**How the stake was acquired:** Share purchase (buyout) + Open offer — Big Buyer buys 29% from the old promoters at ₹100 "
            "and offers to buy 26% from the public at ₹100.") in md
    own_csv = list(csv.DictReader(open(tmp_path / "out" / "_ownership_changes.csv")))
    row = next(r for r in own_csv if r["symbol"] == "OTHER")
    assert (row["outgoing_final_pct"], row["incoming_final_pct"], row["acquired_by"]) == ("0.0", "55.0", "Share purchase (buyout) + Open offer")
    assert "- **Control:** the Old family → Big Buyer (sole)" in md and "…" not in md.split("## 3.")[0]            # nothing is cut
    assert cos["QUIET"]["ownership"]["verdict"] == "stake_change_no_control_change" and not cos["QUIET"]["has_change"] and "QUIET" not in md.split("---")[0]
    # the structure and the timeline: the legs, then the documents' steps and the exchange's register in one dated order
    assert "### How each change was structured — the timelines" in md and "**How it was structured:** A share purchase agreement for 29%" in md
    assert "| share purchase agreement | the old promoters | Big Buyer Limited | 2,900 | 29% | ₹100 | ₹2.9 lakh | completed |" in md
    assert "| open offer | public shareholders | Big Buyer Limited | 2,600 | 26% | ₹100 | — | pending |" in md
    assert "*Still pending:* open offer (Big Buyer Limited): waits on SEBI observations." in md
    tl = [ln for ln in md.splitlines() if ln.startswith("| 20")]
    assert [ln[2:12] for ln in tl[:4]] == ["2025-09-30", "2026-07-07", "2026-08-20", "2026-09-30"]              # oldest first, both sources merged
    assert "the starting point" in tl[0] and "**55.0%**" in tl[0] and "*NSE shareholding register*" in tl[0]
    assert "Shares under the agreement transferred **Control: Big Buyer Limited.**" in tl[2] and "| 2,900 shares (29%) | ₹100 | — | — | — | 29% | 0% | 29% |" in tl[2]
    assert "(was 55.0%)" in tl[3] and "**0.0%**" in tl[3] and "junk without a date" not in md
    assert "**Before:** Old promoters 55%, public 45%" in md and "**Still to come:** The open offer, expected in October 2026." in md
    assert "**Listed companies only.** Every company below traded on NSE in the 2 sessions to 2026-11-26" in md and "## Left out" not in md
    # 3 and 4: the MD & CEO only — the CFO change is read, kept in the CSV, and not listed
    assert "**Replaces:** Anil Mehta — resignation; last day 2026-06-30" in md and "**Priya Nair** · Managing Director & CEO" in md
    assert "Dev Rao" not in md and "Ravi Shah" not in md
    assert "**Has run a company before:** yes — Chief Executive Officer, Other Limited" in md
    assert "**Record at Other Limited as Chief Executive Officer**" in md and "**The company they take over:** Mar 2026: sales ₹161 cr (+10.0%)" in md
    seat_csv = (tmp_path / "out" / "_seat_changes.csv").read_text()
    assert "Dev Rao" in seat_csv and "Priya Nair" in seat_csv
    assert (tmp_path / "out" / "companies" / "CO.md").exists() and (tmp_path / "out" / "companies" / "OTHER.md").exists()
    assert not (tmp_path / "out" / "companies" / "QUIET.md").exists()
    k = rec["meta"]["counts"]
    assert (k["ownership_changing"], k["ceo_md_changes"], k["chiefs_analysed"], k["cfo_changes"], k["stake_change_no_control_change"]) == (1, 1, 1, 1, 1)
    assert "| **CO** — Co Ltd. | MD & CEO | Anil Mehta | resignation | Priya Nair | external | 2026-07-01 | announced |" in md
    # the evaluation: the register's major moves carry a verdict, the quotes are verified
    monkeypatch.setattr(EV, "LABELS", tmp_path / "none.csv")
    monkeypatch.setattr(EV, "REVIEWED", tmp_path / "none2.csv")
    ev = EV.evaluate(json.loads((tmp_path / "out" / "management_change_latest.json").read_text()))
    assert ev["E2"]["major_moves"] == 2 and ev["E2"]["no_verdict"] == [] and ev["E8"]["verified_pct"] == 100.0
    assert "E2 — every major move" in EV.render(ev)
    # a second run asks nothing new
    AZ.cmd_run(A, runner=runner)
    assert len(asked) == 5
    AZ.set_out_dir(AZ.INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "ManagementChangeAnalysis")


def test_an_interim_holder_who_has_handed_over_is_listed_but_not_analysed():
    c = {"seat_changes": [
        {"group": "CEO/MD", "seat": "CMD", "outgoing": {"name": "S C Mudgerikar", "last_day": "2025-12-31"}, "incoming": {"name": "Nazhat J. Shaikh", "effective": "2026-01-01", "interim": True}},
        {"group": "CEO/MD", "seat": "CMD", "outgoing": {"name": "Nazhat J Shaikh", "last_day": "2026-02-12"}, "incoming": {"name": "Shivakumar Subramaniam", "effective": "2026-02-13"}},
        {"group": "CEO/MD", "seat": "CEO", "outgoing": {"name": "Left Vacant", "last_day": "2026-03-01"}, "incoming": {"name": ""}},
        {"group": "CFO", "seat": "CFO", "outgoing": {"name": "A B"}, "incoming": {"name": "C D", "effective": "2026-04-01"}},
        {"group": "CEO/MD", "seat": "MD", "dropped": "not a change: re-appointment", "outgoing": {"name": "X Y"}, "incoming": {"name": "X Y"}}]}
    assert len(AZ.seats_in_scope(c)) == 3                                         # no CFO, nothing dropped
    assert [ch["incoming"]["name"] for ch in AZ.analysed_changes(c)] == ["Shivakumar Subramaniam"]
    assert AZ.own_in_scope({"ownership": {"verdict": "new_co_promoter"}}) and not AZ.own_in_scope({"ownership": {"verdict": "within_promoter_family"}})
    assert not AZ.own_in_scope({"ownership": {"verdict": "same_owner_different_vehicle"}})
    assert AZ.led_before({"previous_roles": [{"role": "Deputy Managing Director", "company": "X"}], "profile": "p"}).startswith("not shown")
    assert AZ.led_before({"previous_roles": [{"role": "Managing Director", "company": "X Ltd"}]}) == "yes — Managing Director, X Ltd"
    assert AZ.led_before({}).startswith("not known")


# ---------------------------------------------------------------- evaluation and fetch

def test_a_headline_that_names_a_seat_is_an_independent_check():
    assert EV.seat_of_headline("Appointment of Mr X as Chief Financial Officer") == "CFO"
    assert EV.seat_of_headline("Resignation of Managing Director & CEO") == "CEO/MD"
    assert EV.seat_of_headline("Re-appointment of Managing Director") == "" and EV.seat_of_headline("Appointment of Independent Director") == ""
    assert EV.seat_of_headline("has informed the Exchange about change in Management") == ""


def test_the_fetcher_reads_dates_zips_and_the_register(monkeypatch):
    assert (MF.iso("12-NOV-2026 to 13-NOV-2026"), MF.iso("26-Nov-2026 12:48"), MF.iso("30-SEP-2026"), MF.iso("soon")) == ("2026-11-12", "2026-11-26", "2026-09-30", "")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("letter.txt", "not a pdf")
    assert MF.text_of(buf.getvalue()) == ("", 0) and MF.text_of(b"<html>") == ("", 0)
    monkeypatch.setattr(MF, "get_json", lambda url, timeout=60: [
        {"date": "30-SEP-2026", "pr_and_prgrp": "54.72", "public_val": "45.12", "submissionDate": "16-OCT-2026", "remarksWeb": "a  note"},
        {"date": "30-SEP-2026", "pr_and_prgrp": "54.70", "public_val": "45.14", "submissionDate": "10-OCT-2026"},
        {"date": "30-JUN-2026", "pr_and_prgrp": "56.38", "public_val": "43.47", "submissionDate": "15-JUL-2026"}, {"date": "bad"}])
    rows = sorted(MF.shareholding_of("VEDL"), key=lambda r: r["as_of"])
    assert [(r["as_of"], r["promoter_pct"]) for r in rows] == [("2026-06-30", "56.38"), ("2026-09-30", "54.72")]   # the later filing of a quarter wins
    assert rows[1]["notes"] == "a note"


# ------------------------------------------------- found by the evaluation of the first full run

def test_a_pdf_whose_words_run_together_still_verifies(tmp_path):
    """Capri Global's CEO resignation: the PDF's text has no spaces at all.
    The judge read it; the name-and-quote check must not then drop it."""
    c = _cand(tmp_path, {"2026-01-19": "weherebyinformthatMr.MonuRatra,whowasappointedastheChiefExecutiveOfficer(‘CEO’)oftheCompany,hastenderedhisresignation."
                                       "HisresignationasCEO(KMP)iseffectivefromJanuary19,2026andhislastworkingdaywillbeatthecloseofbusinesshoursonJanuary31,2026."})
    res = {"status": "judged", "changes": [{"seat": "CEO", "is_change": True, "outgoing": {"name": "Monu Ratra", "last_day": "2026-01-31", "reason": "resignation"},
                                            "incoming": {"name": ""}, "status": "seat vacant — no successor named", "announced_on": "2026-01-19",
                                            "quote": "His resignation as CEO (KMP) is effective from January 19, 2026 and his last working day will be at the close of business hours on January 31, 2026."}]}
    out = AZ.settle_seat(c, res, "2025-11-26", "2026-11-26")
    assert not out[0].get("dropped") and out[0]["verified"]
    assert not AZ.name_in("Zed Qux", AZ._flat("weherebyinformthatMr.MonuRatra")) and not AZ.quote_in("a quote that is nowhere in the text at all today", AZ._flat("x y z"))
    assert MF.space_ratio("ChiefExecutiveOfficerresigned") < MF.LOW_SPACE < MF.space_ratio("the Chief Executive Officer resigned today")


def test_an_inner_object_is_not_the_judges_answer(tmp_path, monkeypatch):
    """GMDC's new MD: the model's JSON was broken at the top and the first
    object that parsed was the inner 'incoming' block. That is a malformed
    answer — asked again — never an answer with no changes."""
    monkeypatch.setattr(J, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(J, "_MEM", None)
    calls = []
    def runner(q):
        calls.append(q)
        if len(calls) == 1:
            return '{"changes": [{"seat": "MD", "quote": "an "unescaped" quote", "incoming": {"name": "Ajay Bhadoo", "effective": "2026-09-29"}}]}'
        return '{"changes": [{"seat": "MD", "incoming": {"name": "Ajay Bhadoo"}}], "read": ""}'
    a = J.ask("G::seat", "s", "p", runner=runner, require=("changes",))
    assert len(calls) == 2 and a["changes"][0]["incoming"]["name"] == "Ajay Bhadoo"
    # an answer cached before the rule, without the key, is not served
    J._cache()["H::seat"] = {"stamp": "s", "answer": {"name": "inner"}}
    assert J.ask("H::seat", "s", "p", allow_ai=False, require=("changes",))["status"] == "not assessed"
    assert J.ask("I::seat", "s", "p", runner=lambda q: '{"name": "inner only"}', require=("changes",))["status"].startswith("judge failed")


def test_a_change_with_no_date_takes_the_filings_date_or_is_dropped(tmp_path):
    c = _cand(tmp_path, {"2026-09-01": "Speaking on the new brand, Mr. Tejas Mehta, Chief Financial Officer, who succeeded Mr. Murthy Rao, said growth continues."})
    res = {"status": "judged", "changes": [{"seat": "CFO", "is_change": True, "outgoing": {"name": "Murthy Rao"}, "incoming": {"name": "Tejas Mehta"},
                                            "announced_on": "", "quote": "Mr. Tejas Mehta, Chief Financial Officer, who succeeded Mr. Murthy Rao"}]}
    out = AZ.settle_seat(c, res, "2025-11-26", "2026-11-26")
    assert out[0]["when"] == "2026-09-01" and out[0]["date_basis"].startswith("the date of the filing") and not out[0].get("dropped")
    c["seat"]["filings"], c["seat"]["calls"] = [], [{"snippet": "Tejas Mehta has succeeded Murthy Rao as CFO", "call": "May 2026"}]
    out = AZ.settle_seat(c, res, "2025-11-26", "2026-11-26")
    assert out[0]["dropped"].startswith("no date in the documents")


def test_roster_names_broken_by_the_pdf_are_one_person():
    assert M.same_person("she nu agarwal", "shenu agarwal") and M.same_person("kishor patil", "kishore patil")
    assert M.same_person("rajesh vishwanathan", "rajesh viswanathan") and not M.same_person("kapil sharma", "mayank sharma")
    assert EV.seat_of_headline("Appointment of interim Chief Financial Officer and Key Managerial Personnel; signed by the Managing Director") == "CFO"
    assert EV.seat_of_headline("Appointment of Mr X as Deputy Managing Director") == "" and EV.seat_of_headline("Cessation of Mr Y as Chief Executive Officer Consumer Business") == ""


def test_the_event_decides_the_window_not_a_later_vote(tmp_path):
    """A shareholders' vote inside the window on an appointment that took
    effect before it does not make it this year's change; an appointment
    announced now for next year does count."""
    c = _cand(tmp_path, {"2025-12-10": "Postal ballot: appointment of Mr. Shailesh Chandra as Managing Director and Chief Executive Officer with effect from October 1, 2025. "
                                       "The Board also approved the appointment of Mr. Sanjay Banga as CEO and Managing Director with effect from May 1, 2027."})
    res = {"status": "judged", "changes": [
        {"seat": "MD & CEO", "is_change": True, "outgoing": {"name": ""}, "incoming": {"name": "Shailesh Chandra", "effective": "2025-10-01"},
         "announced_on": "2025-12-10", "quote": "appointment of Mr. Shailesh Chandra as Managing Director and Chief Executive Officer with effect from October 1, 2025"},
        {"seat": "MD & CEO", "is_change": True, "outgoing": {"name": ""}, "incoming": {"name": "Sanjay Banga", "effective": "2027-05-01"},
         "announced_on": "2025-12-10", "quote": "approved the appointment of Mr. Sanjay Banga as CEO and Managing Director with effect from May 1, 2027"}]}
    out = {ch["incoming"]["name"]: ch for ch in AZ.settle_seat(c, res, "2025-11-26", "2026-11-26")}
    assert out["Shailesh Chandra"]["dropped"] == "before the window (2025-10-01)" and not out["Sanjay Banga"].get("dropped")
    # a quote that is only a signature line is in the documents but states no change: kept, flagged
    c2 = _cand(tmp_path, {"2025-12-05": "Yours faithfully, Mr. Sunder Subramanian Joint Managing Director & Chief Financial Officer"})
    r2 = {"status": "judged", "changes": [{"seat": "CFO", "is_change": True, "outgoing": {"name": ""}, "incoming": {"name": "Sunder Subramanian", "effective": "2025-12-05"},
                                           "announced_on": "2025-12-05", "quote": "Mr. Sunder Subramanian Joint Managing Director & Chief Financial Officer"}]}
    o2 = AZ.settle_seat(c2, r2, "2025-11-26", "2026-11-26")[0]
    assert not o2["verified"] and o2["checks"] == {"names_in_documents": True, "quote_in_documents": True, "quote_states_a_change": False}


def test_a_small_stake_change_is_not_listed(tmp_path):
    c = _cand(tmp_path, {"2026-10-01": "Promoter group members of the Company sold about 0.51% of the capital."}, own=True)
    res = {"status": "judged", "verdict": "stake_change_no_control_change", "what_happened": "Promoters sold 0.51%.",
           "outgoing_owner": {"name": "Promoter group"}, "incoming_owner": {"name": ""}, "quote": ""}
    c["own"]["shareholding"] = {"change": 0.07, "max_step": 0.3}
    c["own"]["sast"] = {"promoter_sold": 0.51, "promoter_bought": 0}
    small = AZ.settle_own(c, res)
    assert not small["keep"] and small["moved_pct"] == 0.51 and "under 2 points" in small["label"]
    c["own"]["sast"] = {"promoter_sold": 6.0, "promoter_bought": 0}
    assert AZ.settle_own(c, res)["keep"]
    assert AZ.settle_own(c, {**res, "verdict": "change_of_control"})["keep"]            # the floor is only for same-controller stake changes


def test_the_exchanges_dated_record_of_a_change(monkeypatch):
    """Beside the documents' timeline: every quarter the promoter holding
    moved, Reg 29 disclosures of half a point or more, deals of 1% or more."""
    c = {"symbol": "EPL", "own": {"shareholding": {"series": [("2025-09-30", 26.4), ("2025-12-31", 26.4), ("2026-06-30", 26.38), ("2026-09-30", 0.0)]}},
         "ownership": {"leaving": [{"name": "Epsilon Bidco Pte. Ltd.", "ultimate_owner": "Blackstone"}]}}
    sast = [{"symbol": "EPL", "date": "2026-09-03", "acquirer": "Epsilon Bidco Pte Ltd", "promoter": "Y", "mode": "Open Market", "period": "01-SEP-2026",
             "pct_sold": "26.37", "pct_acquired": "", "pct_after": "0"},
            {"symbol": "EPL", "date": "2026-02-01", "acquirer": "Small Seller", "promoter": "N", "pct_sold": "0.2", "pct_acquired": "", "pct_after": "4.9"},
            {"symbol": "EPL", "date": "2026-03-01", "acquirer": "Some Mutual Fund", "promoter": "N", "pct_sold": "", "pct_acquired": "2.2", "pct_after": "7.0"},
            {"symbol": "OTHER", "date": "2026-09-03", "acquirer": "X", "promoter": "Y", "pct_sold": "9", "pct_acquired": "", "pct_after": "1"}]
    deals = [{"symbol": "EPL", "date": "2026-09-01", "deal": "block", "client": "EPSILON BIDCO PTE LTD", "side": "SELL", "quantity": "2637", "price": "250.5"},
             {"symbol": "EPL", "date": "2026-09-01", "deal": "bulk", "client": "TINY FUND", "side": "BUY", "quantity": "50", "price": "250.5"}]
    monkeypatch.setattr(M.MF, "read_csv", lambda path: sast if path == M.MF.SAST else deals if path == M.MF.DEALS else [])
    ev = AZ.exchange_events(c, TODAY, 365, {"EPL": 10000.0})
    assert [(e["date"], e["kind"]) for e in ev] == [("2025-09-30", "NSE shareholding register"), ("2026-09-01", "block deal"),
                                                    ("2026-09-03", "Reg 29 disclosure"), ("2026-09-30", "NSE shareholding register")]
    assert ev[1]["moved"] == "2,637 shares, 26.37% of the capital" and ev[2]["holder_after"] == "0%" and "(promoter) sold via open market" in ev[2]["event"]
    assert ev[3]["promoter_group_holds"] == "0.0%" and "(was 26.38%)" in ev[3]["event"]         # unchanged quarters are not repeated
    assert AZ.settle_structure({"status": "judge failed: x"}) == {"status": "judge failed: x"}
    st = AZ.settle_structure({"status": "judged", "structure": "s", "timeline": [{"date": "2026-05", "event": "a"}, {"date": "2026-01-10", "event": "b", "moved": "none"}]})
    assert [(r["date"], r["event"], r["moved"]) for r in st["timeline"]] == [("2026-01-10", "b", ""), ("2026-05-01", "a", "")]


def test_the_report_timeline_keeps_the_steps_that_matter():
    """RBL Bank's timeline has 37 dated steps in the documents; the report
    shows the ones that move shares, change a holding, pass control or are a
    milestone — not the notices, publications and deadlines around them."""
    tl = [
        {"date": "2025-10-18", "event": "Investment Agreement executed: ENBD to subscribe 60% at INR 280", "incoming_owner_holds": "Nil (0.00%)", "promoter_group_holds": "0.0% (NSE register)"},
        {"date": "2025-10-28", "event": "Detailed Public Statement published in Financial Express and Jansatta", "incoming_owner_holds": "Nil (0.00%)"},
        {"date": "2025-11-03", "event": "Corrigendum to the Public Announcement issued", "incoming_owner_holds": "Nil (0.00%)"},
        {"date": "2025-11-12", "event": "EGM approved the preferential issue to ENBD", "incoming_owner_holds": "Nil (0.00%)"},
        {"date": "2026-05-14", "event": "DPIIT Approval received — the last statutory approval", "incoming_owner_holds": "Nil (0.00%)"},
        {"date": "2026-05-25", "event": "Last date for dispatch of the Letter of Offer", "incoming_owner_holds": "Nil (0.00%)"},
        {"date": "2026-06-01", "event": "Open offer opens (tendering period commences)", "incoming_owner_holds": "Nil (0.00%)"},
        {"date": "2026-06-18", "event": "Preferential allotment of 929,134,820 shares to ENBD", "moved": "929,134,820 new shares, 60.00%", "price": "INR 280",
         "incoming_owner_holds": "60.00% (929,134,820 shares)", "promoter_group_holds": "60.0%", "who_controls": "Emirates NBD Bank"},
        {"date": "2026-06-29", "event": "Last date for payment of consideration; not applicable", "incoming_owner_holds": "60.00%", "who_controls": "Emirates NBD Bank"},
        {"date": "2026-09-30", "event": "Quarter-end shareholding: promoter group 59.88% on the enlarged share count", "incoming_owner_holds": "59.88%", "who_controls": "Emirates NBD Bank"},
    ]
    kept = [r["date"] for r in AZ.key_steps(tl)]
    assert kept == ["2025-10-18", "2025-11-12", "2026-05-14", "2026-06-01", "2026-06-18"]     # a restated quarter-end is the exchange row's job
    assert (AZ._hold("Nil (0.00%)"), AZ._hold("60.00% (929,134,820 shares)"), AZ._hold("not applicable — no promoter"), AZ._hold("")) == ("0%", "60%", "—", "—")
    c = {"symbol": "RBLBANK", "company": "RBL Bank Ltd.", "ownership": {"what_happened": "x", "structure": {"structure": "s", "legs": [], "timeline": tl}, "exchange_events": []}}
    short, whole = AZ.structure_block(c), AZ.structure_block(c, full=True)
    assert sum(ln.startswith("| 20") for ln in short) == 5 and sum(ln.startswith("| 20") for ln in whole) == 10
    assert any("5 other dated steps" in ln for ln in short) and not any("other dated steps" in ln for ln in whole)
    # a long deal is cut further: the steps that move something and the firm milestones; intermediate approvals go
    long = [{"date": f"2026-01-{d:02d}", "event": "Board approved a further step of the process"} for d in range(1, 21)]
    long += [{"date": "2026-02-01", "event": "Share purchase agreement signed"}, {"date": "2026-03-01", "event": "Tranche transferred", "moved": "5%"}]
    assert [r["date"] for r in AZ.key_steps(long)] == ["2026-02-01", "2026-03-01"]
    row = next(ln for ln in short if ln.startswith("| 2026-06-18"))
    assert "**Control: Emirates NBD Bank.**" in row and "| 929,134,820 shares (60%) | ₹280 | — | — | — | 60% | — | 60% |" in row
    assert sum("**Control:" in ln and ln.startswith("| 20") for ln in short) == 1                      # said once, where it passes


# ------------------------------------------- who is leaving, who is staying, who is arriving

def _own(tmp_path, text, **answer):
    c = _cand(tmp_path, {"2026-06-01": text}, own=True)
    return AZ.settle_own(c, {"status": "judged", "what_happened": "x", "quote": "", **answer})


def test_the_same_sponsor_in_another_fund_is_not_a_new_owner(tmp_path):
    """Aadhar Housing: BCP Topco VII sold its stake to BCP Asia II Holdco VII.
    Both are Blackstone — the fund changed, the owner did not — whatever the
    reading called it and although the transfer needed an open offer."""
    text = "BCP Topco VII Pte. Ltd. sold its shares to BCP Asia II Holdco VII Pte. Ltd., an affiliate of Blackstone, after an open offer."
    o = _own(tmp_path, text, verdict="change_of_control", stage="completed",
             leaving=[{"name": "BCP Topco VII Pte. Ltd.", "ultimate_owner": "Blackstone", "stake_before": "75.19%", "stake_after": "0%"}], staying=[],
             arriving=[{"name": "BCP Asia II Holdco VII Pte. Ltd.", "ultimate_owner": "Blackstone funds", "stake_after": "65%"}])
    assert o["verdict"] == "same_owner_different_vehicle" and "blackstone" in o["looked_through"] and not AZ.own_in_scope({"ownership": o})
    # the entities' own names are enough when no ultimate owner is given
    o = _own(tmp_path, text, verdict="change_of_control", leaving=[{"name": "BCP Topco VII Pte. Ltd."}], arriving=[{"name": "BCP Asia II Holdco VII Pte. Ltd."}])
    assert o["verdict"] == "same_owner_different_vehicle"
    # a different owner on the other side is a change of control
    o = _own(tmp_path, "BP p.l.c. sold Castrol to Motion JVCo Limited, owned by Stonepeak.", verdict="change_of_control",
             leaving=[{"name": "BP p.l.c.", "ultimate_owner": "BP"}], arriving=[{"name": "Motion JVCo Limited", "ultimate_owner": "Stonepeak"}])
    assert o["verdict"] == "change_of_control" and o["kind"] == "New controlling owner" and AZ.own_in_scope({"ownership": o})
    assert AZ.owner_name(o["arriving"][0]) == "Stonepeak (Motion JVCo Limited)" and AZ.owner_name({"name": "Emirates NBD Bank (P.J.S.C.)", "ultimate_owner": "Emirates NBD"}) == "Emirates NBD"


def test_a_promoter_who_stays_is_never_shown_as_leaving(tmp_path):
    """Aster DM: the merger made Blackstone a promoter beside the Moopen
    family, who remain promoters with a smaller stake. Nobody left: it is a
    new co-promoter, not a change of control with an 'outgoing' founder."""
    text = "Under the scheme BCP Asia II Topco IV Pte. Ltd. became a promoter of the Company alongside Dr. Azad Moopen and the existing promoter group."
    moopen = {"name": "Dr. Azad Moopen and family", "ultimate_owner": "the Moopen family", "stake_before": "40.39%", "stake_after": "24.08%"}
    bcp = {"name": "BCP Asia II Topco IV Pte. Ltd.", "ultimate_owner": "Blackstone", "stake_after": "29.71%"}
    # the reading sorted them correctly but still called it a change of control
    o = _own(tmp_path, text, verdict="change_of_control", leaving=[], staying=[moopen], arriving=[bcp], control_after="the Moopen family and Blackstone jointly")
    assert o["verdict"] == "new_co_promoter" and o["kind"] == "New co-promoter" and o["leaving"] == [] and o["outgoing_owner"] == {}
    assert "nobody is leaving" in o["looked_through"] and AZ.own_in_scope({"ownership": o})
    # the reading put the founder in BOTH lists: he stays
    o = _own(tmp_path, text, verdict="change_of_control", leaving=[dict(moopen)], staying=[moopen], arriving=[bcp], mode="scheme of arrangement")
    assert o["verdict"] == "new_co_promoter" and o["leaving"] == [] and [x["name"] for x in o["staying"]] == ["Dr. Azad Moopen and family"]
    c = {"symbol": "ASTERDM", "company": "Aster DM Quality Care Ltd.", "own": {"shareholding": {"base": ("2025-09-30", 40.39), "latest": ("2026-09-30", 53.79)}, "filings": []},
         "ownership": {**o, "mode": "scheme of arrangement", "announced_on": "2026-07-01"}, "financials": {}}
    row = AZ.ownership_list([c])[2]
    assert ("| New co-promoter | nobody | — | Blackstone (BCP Asia II Topco IV Pte. Ltd.) | **29.71%** | "
            "the Moopen family (Dr. Azad Moopen and family): **24.08%** (was 40.39%) | 40.39% → 53.79% |") in row
    assert row.endswith("| **Merger / scheme** |")
    block = "\n".join(AZ.structure_block(c))
    assert "- **Leaving as promoter:** nobody" in block and "- **Staying as promoter:** the Moopen family" in block
    # a promoter leaves and nobody arrives (EPL sold to the market; India Shelter's founder reclassified): a promoter exit
    o = _own(tmp_path, "Epsilon Bidco Pte. Ltd. sold its entire holding in the open market.", verdict="change_of_control",
             leaving=[{"name": "Epsilon Bidco Pte. Ltd.", "ultimate_owner": "Blackstone", "stake_before": "26.4%", "stake_after": "0%"}], staying=[], arriving=[])
    assert o["verdict"] == "promoter_exit" and o["incoming_owner"] == {} and AZ.own_in_scope({"ownership": o})
    c2 = {"symbol": "EPL", "company": "EPL Ltd.", "own": {"shareholding": {}, "filings": []}, "ownership": o, "financials": {}}
    assert any("**No new owner arrives**" in ln for ln in AZ.owner_analysis(c2))


def test_nothing_is_cut_in_the_middle():
    assert AZ._fit("Short.", 50) == "Short."
    long = "The first sentence says what happened. The second sentence adds a detail that runs on. The third is left out."
    assert AZ._fit(long, 90) == "The first sentence says what happened. The second sentence adds a detail that runs on."
    assert AZ._fit("One very long sentence without any stop that simply keeps going past the limit set for it", 40).endswith("…")
    assert (AZ._amount("INR 280 per equity share (Subscription Price)"), AZ._amount("Rs. 2,993.59 crore"), AZ._amount("")) == ("₹280", "₹2,993.59 crore", "—")
    assert (AZ._shares("929,134,820 Equity Shares allotted (against 959,045,636)"), AZ._shares("7,38,60,062 equity shares"), AZ._shares("not stated")) == ("929,134,820", "7,38,60,062", "—")
    assert (AZ._moved("929,134,820 new shares issued, 60.00% of the total paid-up share capital"), AZ._moved("none (status change)")) == ("929,134,820 shares (60%)", "—")


def test_a_field_named_status_in_an_answer_does_not_hide_the_answer(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(J, "_MEM", None)
    a = J.ask("K::own", "s", "p", runner=lambda q: '{"verdict": "none", "status": "completed"}', require=("verdict",))
    assert a["status"] == "judged" and J.ok(a) and J.ok(J.ask("K::own", "s", "p", allow_ai=False, require=("verdict",)))


def test_a_promoter_leaving_with_a_small_holding_is_called_out(tmp_path):
    """India Shelter: the founder reclassified as public held 1.45%; the
    controlling promoter is unchanged. Listed, and said to be small — in the
    table and under it."""
    o = _own(tmp_path, "Mr. Anil Mehta was reclassified from promoter to public; WestBridge remains the promoter.", verdict="promoter_exit",
             leaving=[{"name": "Anil Mehta", "ultimate_owner": "Anil Mehta", "stake_before": "1.45%", "stake_after": "1.44% (now held as public)"}],
             staying=[{"name": "WestBridge Crossover Fund, LLC", "ultimate_owner": "WestBridge", "stake_before": "46.26%", "stake_after": "45.91%"}],
             arriving=[], control_after="WestBridge, sole promoter", mode="reclassification of promoters")
    assert o["small_exit"] and o["leaving_pct"] == 1.45
    c = {"symbol": "INDIASHLTR", "company": "India Shelter Finance Corporation Ltd.", "own": {"shareholding": {}, "filings": []}, "ownership": o, "financials": {}}
    row = AZ.ownership_list([c])[2]
    assert "Promoter exit — **small holding: the leaving promoter held 1.45%**" in row
    assert "| Anil Mehta | **1.44%** (was 1.45%), kept as a public shareholder | nobody | — | WestBridge" in row and row.endswith("| **Reclassified as public** |")
    assert any("**How the promoter left:** Reclassification" in ln for ln in AZ.structure_block(c))
    akzo = [{"name": "Imperial Chemical Industries Limited", "ultimate_owner": "Akzo Nobel N.V."}, {"name": "Akzo Nobel Coatings International B.V.", "ultimate_owner": "Akzo Nobel N.V."}]
    assert AZ.owners_names(akzo) == "Akzo Nobel N.V. (Imperial Chemical Industries Limited; Akzo Nobel Coatings International B.V.)" and AZ.owners_names([]) == "nobody"
    note = "**Small holding.** The promoter who left held only 1.45% of the company; the promoter who stays — WestBridge, 46.26% → 45.91% — is unchanged."
    assert any(note in ln for ln in AZ.structure_block(c)) and any(note in ln for ln in AZ.owner_analysis(c))
    # a promoter who leaves with a large holding is not marked
    big = _own(tmp_path, "Epsilon Bidco Pte. Ltd. sold its entire holding.", verdict="promoter_exit",
               leaving=[{"name": "Epsilon Bidco Pte. Ltd.", "ultimate_owner": "Blackstone", "stake_before": "26.4%", "stake_after": "0%"}], staying=[], arriving=[])
    assert not big["small_exit"] and big["leaving_pct"] == 26.4 and AZ.small_note(big) == ""


def test_only_companies_still_listed_and_trading_are_reported(monkeypatch):
    """A company bought out and taken off the exchange is not reported. The
    test is the exchange's own price files (no trade in the last sessions)
    and the ownership documents (the change itself delists the company) —
    never a guess: with no price files, nothing is left out."""
    ts = {"as_of": "2026-11-26", "days": ["2026-11-25", "2026-11-26"],
          "symbols": {"LIVE": {"trading": True, "last_traded": "2026-11-26", "close": 13.06, "series": "EQ", "days_traded": 2},
                      "HALTED": {"trading": False, "last_traded": "", "close": None, "series": "EQ", "days_traded": 0},
                      "ICICILIFE": {"trading": True, "last_traded": "2026-11-26", "close": 430.0, "series": "EQ", "days_traded": 2}}}
    live, gone, halted = AZ.listing_of("LIVE", ts), AZ.listing_of("GONE", ts), AZ.listing_of("HALTED", ts)
    assert live["trading"] and not gone["trading"] and gone["known"] and not halted["trading"]
    # a changed symbol is not a delisting: the same ISIN trades under its new symbol
    renamed = AZ.listing_of("ICICIPRULI", ts, {"ICICIPRULI": "ICICILIFE"})
    assert renamed["trading"] and renamed["traded_as"] == "ICICILIFE" and AZ.listing_of("X", {}) == {"known": False}
    own = {"verdict": "change_of_control", "listing_after": "stays listed"}
    seat = [{"group": "CEO/MD", "seat": "CEO", "outgoing": {"name": "A B"}, "incoming": {"name": "C D"}}]
    assert AZ.own_in_scope({"ownership": own, "listing": live}) and AZ.seats_in_scope({"seat_changes": seat, "listing": live})
    c = {"ownership": own, "seat_changes": seat, "listing": gone}
    assert AZ.own_in_scope(c) is None and AZ.seats_in_scope(c) == [] and AZ.left_out(c).startswith("not trading on NSE: no trade in the 2 sessions to 2026-11-26")
    # the documents say the change takes THIS company off the exchange, though it still trades today
    d = {"ownership": {"verdict": "change_of_control", "listing_after": "delisting announced or under way", "listing_note": "the acquirer has made a delisting offer"},
         "listing": live}
    assert AZ.own_in_scope(d) is None and AZ.left_out(d) == "delisting announced or under way: the acquirer has made a delisting offer"
    # no price files on hand: unknown is not a reason
    assert AZ.own_in_scope({"ownership": own, "listing": {"known": False}}) and AZ.left_out({"ownership": own}) == ""
    # a stake change that is not in the report is not 'left out' of it
    assert AZ.left_out({"ownership": {"verdict": "stake_change_no_control_change", "listing_after": "delisted"}, "listing": live}) == ""


def test_trading_status_reads_the_last_sessions(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "BUNDLES", tmp_path)
    head = "MKT,SERIES,SYMBOL,SECURITY,PREV_CL_PR,OPEN_PRICE,HIGH_PRICE,LOW_PRICE,CLOSE_PRICE,NET_TRDVAL,NET_TRDQTY\n"
    def bundle(day, lines):
        with zipfile.ZipFile(tmp_path / f"PR{day:%d%m%y}.zip", "w") as z:
            z.writestr(f"pd{day:%d%m%Y}.csv", head + "".join(lines))
    bundle(dt.date(2026, 11, 25), ["N,EQ,LIVE,LIVE LTD,10,10,10,10,10.5,100,900\n", "N,EQ,OLD,OLD LTD,5,5,5,5,5,50,40\n"])
    bundle(dt.date(2026, 11, 26), ["N,EQ,LIVE,LIVE LTD,10,10,10,10,11.0,100,800\n", "N,EQ,HALTED,HALTED LTD,7,7,7,7,7,0,0\n"])
    bundle(dt.date(2026, 12, 1), ["N,EQ,LATER,LATER LTD,1,1,1,1,1,1,1\n"])
    ts = T.trading_statuses(dt.date(2026, 11, 26))
    assert ts["as_of"] == "2026-11-26" and ts["days"] == ["2026-11-25", "2026-11-26"] and "LATER" not in ts["symbols"]       # nothing after the run date
    assert ts["symbols"]["LIVE"] == {"trading": True, "last_traded": "2026-11-26", "close": 11.0, "series": "EQ", "days_traded": 2}
    assert ts["symbols"]["OLD"]["last_traded"] == "2026-11-25" and not ts["symbols"]["HALTED"]["trading"]
    monkeypatch.setattr(T, "BUNDLES", tmp_path / "none")
    assert T.trading_statuses(dt.date(2026, 11, 26)) == {}


def test_final_holdings_and_the_route_of_acquisition(tmp_path):
    """Two things every ownership change states: what the outgoing and the
    new promoter hold at the end, and how the new promoter got its stake —
    a buyout and an open offer, a preferential issue, a merger. The total the
    answer states is used; without one, the holders' own final stakes are
    added up; a figure is never invented."""
    o = _own(tmp_path, "Emirates NBD was allotted 60.00% of the capital by preferential issue and made an open offer; 0.02% was tendered.",
             verdict="change_of_control", leaving=[], staying=[],
             arriving=[{"name": "Emirates NBD Bank (P.J.S.C.)", "ultimate_owner": "Emirates NBD", "stake_after": "60%"}],
             final_holding={"outgoing": "not applicable", "incoming": "60.00% (929,134,820 shares)", "basis": "after the allotment of 12 May 2026"},
             acquired_by=["Preferential issue of new shares", "open offer", "something unheard of"], how_acquired="Subscribed to new shares at ₹280.")
    assert o["routes"] == ["preferential issue of new shares", "open offer to public shareholders", "other"]
    assert AZ.routes_cell(o) == "Preferential issue + Open offer + Other" and o["final"]["incoming"] == {"pct": 60.0, "from": "stated"}
    assert AZ.final_cell(o, "incoming") == "**60%**" and AZ.final_cell(o, "outgoing") == "—" and o["checks"]["final_holdings_in_record"] is True
    assert AZ.final_line(o) == "New promoter — Emirates NBD: **60%**. *Basis: after the allotment of 12 May 2026.*"
    # no total stated: two sellers' own final stakes are added; one of them unknown, and nothing is said
    two = [{"name": "Founder A", "stake_before": "20%", "stake_after": "Nil"}, {"name": "Founder B", "stake_before": "11%", "stake_after": "2.5%"}]
    o2 = _own(tmp_path, "Founder A and Founder B sold to Acquirer Limited under a share purchase agreement.", verdict="change_of_control", leaving=two, staying=[],
              arriving=[{"name": "Acquirer Limited", "stake_after": "28.5%"}], mode="share purchase agreement", open_offer={"made": True})
    assert o2["final"]["outgoing"] == {"pct": 2.5, "from": "sum of the holders"} and AZ.final_cell(o2, "outgoing") == "**2.5%** (was 31%), kept as a public shareholder"
    assert o2["routes"] == ["share purchase from the earlier promoter", "open offer to public shareholders"]       # from the single mode and the open offer
    o3 = _own(tmp_path, "Founder A and Founder B sold to Acquirer Limited.", verdict="change_of_control", staying=[],
              leaving=[two[0], {"name": "Founder B", "stake_before": "11%"}], arriving=[{"name": "Acquirer Limited"}])
    assert o3["final"]["outgoing"]["pct"] is None and AZ.final_cell(o3, "outgoing") == "not stated" and AZ.final_cell(o3, "incoming") == "not stated"
    assert AZ.routes_cell(o3) == "not stated"
    # a stated total that is nowhere in the record is marked
    o4 = _own(tmp_path, "Acquirer Limited bought the shares of Founder A.", verdict="change_of_control", leaving=[two[0]], staying=[],
              arriving=[{"name": "Acquirer Limited", "stake_after": "20%"}], final_holding={"outgoing": "0%", "incoming": "47.3%"})
    assert o4["checks"]["final_holdings_in_record"] is False


def test_two_holders_of_like_name_are_not_one_and_long_lists_stay_short(tmp_path):
    """Siemens Ltd.: Siemens Energy's vehicles leave and Siemens AG's stay —
    two owners whose names begin alike, so the leaving one is not folded
    into the staying one. And a cell names at most three owners, each with
    at most two vehicles, and never cuts a name."""
    o = _own(tmp_path, "Siemens Energy Holdco B.V. transferred its shares to Siemens International Holding B.V. and asked to be reclassified.", verdict="promoter_exit",
             leaving=[{"name": "Siemens Energy Holdco B.V.", "ultimate_owner": "Siemens Energy", "stake_before": "5.00%", "stake_after": "Nil"},
                      {"name": "Siemens Energy Holding B.V.", "ultimate_owner": "Siemens Energy", "stake_before": "1.00%", "stake_after": "Nil"}],
             staying=[{"name": "Siemens International Holding B.V.", "ultimate_owner": "Siemens AG", "stake_before": "47.70%", "stake_after": "51.77%"},
                      {"name": "Siemens Aktiengesellschaft", "ultimate_owner": "Siemens AG", "stake_before": "18.00%", "stake_after": "not stated"}],
             arriving=[], final_holding={"outgoing": "0%", "staying": "75.0%"}, acquired_by=["other", "reclassification of promoters as public"])
    assert [x["name"] for x in o["leaving"]] == ["Siemens Energy Holdco B.V.", "Siemens Energy Holding B.V."] and o["leaving_pct"] == 6.0
    assert AZ.owners_names(o["leaving"]) == "Siemens Energy"                 # the vehicles' names only repeat the owner's
    assert AZ.final_cell(o, "outgoing") == "**0%** (was 6%)"
    assert AZ.staying_cell(o) == "Siemens AG (Siemens International Holding B.V.; Siemens Aktiengesellschaft): **75%** (was 65.7%)"
    many = [{"name": f"Holder {k}", "ultimate_owner": f"Family {k}"} for k in "ABCDE"]
    assert AZ.owners_names(many, most=3) == "Family A (Holder A); Family B (Holder B); Family C (Holder C); and 2 others"
    long = {"name": "Aayush Madhusudan Agrawal, Aayush Agrawal Trust, Inspira Foodworks Private Limited and Inspira Agro Trading LLC", "ultimate_owner": "Inspira Global (Agrawal family)"}
    assert AZ.owners_names([{"name": "Lenexis Foodworks Private Limited", "ultimate_owner": "Inspira Global (Agrawal family)"}, long]) == \
        "Inspira Global (Lenexis Foodworks Private Limited; Aayush Madhusudan Agrawal and others)"


def _bundle(folder, day, closes, actions=()):
    head = "MKT,SERIES,SYMBOL,SECURITY,PREV_CL_PR,OPEN_PRICE,HIGH_PRICE,LOW_PRICE,CLOSE_PRICE,NET_TRDVAL,NET_TRDQTY\n"
    folder.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(folder / f"PR{day:%d%m%y}.zip", "w") as z:
        z.writestr(f"pd{day:%d%m%Y}.csv", head + "".join(f"N,EQ,{s},{s} LTD,1,1,1,1,{px},100,100\n" for s, px in closes.items())
                   + f" ,,,Nifty 500,1,1,1,1,{closes.get('^IDX', 20000)},0,0\n")
        z.writestr(f"bc{day:%d%m%Y}.csv", "SERIES,SYMBOL,SECURITY,RECORD_DT,BC_STRT_DT,BC_END_DT,EX_DT,ND_STRT_DT,ND_END_DT,PURPOSE\n"
                   + "".join(f"EQ,{s},{s} LTD,{ex},,,{ex},,,{why}\n" for s, ex, why in actions))


def test_the_share_price_beside_every_step_of_a_timeline(tmp_path, monkeypatch):
    """Each dated step carries the close on that date, the move on the day
    and the move since the previous step. A date the market was shut takes
    the NEXT session; a symbol that was changed is followed back; a split or
    bonus in between is allowed for; a demerger in between is marked; a date
    the price files do not cover is a dash, never a guess."""
    b = tmp_path / "bundles"
    monkeypatch.setattr(T, "BUNDLES", b)
    monkeypatch.setattr(T, "SYMBOL_CHANGES", tmp_path / "changes.csv")
    (tmp_path / "changes.csv").write_text("name,old_symbol,new_symbol,effective_date\nNew Co,OLDCO,NEWCO,2026-07-08\nAncient,ANCIENT,OLDCO,2010-01-01\n")
    D = dt.date
    _bundle(b, D(2026, 7, 2), {"OLDCO": 100.0, "^IDX": 20000})                     # Thursday
    _bundle(b, D(2026, 7, 3), {"OLDCO": 110.0, "^IDX": 20200})                     # Friday — the agreement
    _bundle(b, D(2026, 7, 6), {"OLDCO": 121.0})                                     # Monday: Saturday's step is priced here
    _bundle(b, D(2026, 7, 7), {"OLDCO": 120.0}, [("OLDCO", "08/07/2026", "FVSPLT FRM RS 10 TO RS 2"), ("NEWCO", "2026-07-10", "DEMERGER"),
                                                    ("OLDCO", "08/07/2026", "DIV-RS 2 PER SH")])
    _bundle(b, D(2026, 7, 8), {"NEWCO": 25.0})                                      # ex-split 1:5, and the new symbol
    _bundle(b, D(2026, 7, 9), {"NEWCO": 26.0, "^IDX": 20400})
    _bundle(b, D(2026, 7, 10), {"NEWCO": 13.0, "^IDX": 20400})                      # ex-demerger
    T.reset_price_caches()
    assert (T.symbol_on("NEWCO", "2026-07-07"), T.symbol_on("NEWCO", "2026-07-08"), T.symbol_on("OLDCO", "2026-07-09")) == ("OLDCO", "NEWCO", "NEWCO")
    assert T.action_factor("BONUS 1:1") == (0.5, False) and T.action_factor("FV SPLT FRM RS 10 TO RE 1") == (0.1, False)
    assert T.action_factor("DEMERGER") == (None, True) and T.action_factor("SPLDIV - RS 5 PER SH") == (None, False) and T.action_factor("RIGHTS 1:4 @ PRM RS 90") == (None, False)
    px = T.step_prices("NEWCO", ["2026-07-03", "2026-07-03", "2026-07-04", "2026-07-08", "2026-07-10", "2027-01-15"])
    assert px[0] == {"session": "2026-07-03", "close": 110.0, "shifted": False, "day_pct": 10.0, "since_prev_pct": None, "adjusted": [], "breaks": []}
    assert px[1]["day_pct"] == 10.0 and px[1]["since_prev_pct"] is None                                    # a second step on the same day
    assert (px[2]["session"], px[2]["shifted"], px[2]["close"], px[2]["day_pct"], px[2]["since_prev_pct"]) == ("2026-07-06", True, 121.0, 10.0, 10.0)
    # ₹120 before a 10-into-2 split is ₹24 a share after it: 25 is +4.2% on the day, and +3.3% on Monday's 121
    assert (px[3]["close"], px[3]["day_pct"], px[3]["since_prev_pct"], px[3]["adjusted"]) == (25.0, 4.17, 3.31, ["FVSPLT FRM RS 10 TO RS 2 on 2026-07-08"])
    assert px[4]["breaks"] == ["DEMERGER on 2026-07-10"] and px[4]["day_pct"] == -50.0 and px[5] == {}
    span = T.price_span("NEWCO", "2026-07-03", "2026-07-09")
    assert span["from"] == ("2026-07-02", 100.0) and span["to"] == ("2026-07-09", 26.0) and span["change_pct"] == 30.0 and span["index_change_pct"] == 2.0
    # in the report: three columns beside each date, and what the moves allow for under the table
    c = {"symbol": "NEWCO", "company": "New Co Ltd.", "own": {"shareholding": {}, "filings": []}, "financials": {}, "listing": {"as_of": "2026-07-10"},
         "ownership": {"verdict": "change_of_control", "label": "New controlling owner", "what_happened": "x", "leaving": [], "staying": [], "arriving": [],
                       "structure": {"status": "judged", "structure": "A purchase.", "legs": [], "timeline": [
                           {"date": "2026-07-03", "event": "Share purchase agreement signed", "price": "₹105"},
                           {"date": "2026-07-04", "event": "Public announcement of the open offer"},
                           {"date": "2026-07-08", "event": "Shares transferred", "moved": "500 shares (26%)"},
                           {"date": "2026-07-10", "event": "The acquirer was classified as promoter"},
                           {"date": "2027-01-15", "event": "The last tranche is to be completed by this date"}]},
                       "exchange_events": []}}
    blk = AZ.structure_block(c, full=True)
    assert any(ln.startswith("| Date | What happened | Shares moved | Deal price | Share price (NSE close) | Move on the day | Move since the previous step |") for ln in blk)
    row = lambda d: next(ln for ln in blk if ln.startswith(f"| {d} "))                                     # noqa: E731
    assert "| ₹105 | ₹110.00 | +10.0% | — |" in row("2026-07-03")
    assert "| — | ₹121.00 (next session, 2026-07-06) | +10.0% | +10.0% |" in row("2026-07-04")
    assert "| 26% of the capital | — | ₹25.00 | +4.2% | +3.3% |" in row("2026-07-08")
    assert "| ₹13.00 | −50.0%† | −48.0%† |" in row("2026-07-10") and "| — | — | — | — |" in row("2027-01-15")
    assert "**Share price over the change:** ₹100.00 on 2026-07-02, the last close before the first step → ₹13.00 on 2026-07-10: **−35.0%** (Nifty 500 +2.0% over the same days).†" in blk
    assert "*The moves allow for: FVSPLT FRM RS 10 TO RS 2 on 2026-07-08. The prices shown are the closes as they traded on each date.*" in blk
    assert "*† DEMERGER on 2026-07-10 fell between these two prices: they are not directly comparable.*" in blk
    rows = AZ.timeline_csv_rows([c])
    assert [(r["date"], r["price_session"], r["share_price_close"], r["move_on_the_day_pct"], r["move_since_previous_step_pct"]) for r in rows][:3] == \
        [("2026-07-03", "2026-07-03", 110.0, 10.0, ""), ("2026-07-04", "2026-07-06", 121.0, 10.0, 10.0), ("2026-07-08", "2026-07-08", 25.0, 4.17, 3.31)]
    # with no price files at all the columns are dashes and the block says why
    monkeypatch.setattr(T, "BUNDLES", tmp_path / "none")
    T.reset_price_caches()
    blk = AZ.structure_block(c)
    assert "*Share price: the exchange's price files on hand do not cover these dates.*" in blk and "| ₹105 | — | — | — |" in "\n".join(blk)


def test_several_years_are_one_list_and_a_change_across_two_years_is_listed_once(tmp_path):
    """The multi-year report reads a year at a time. A change announced in
    one year and completed in the next is read in both windows; it is listed
    once — the completed reading — with the day it was first shown. A second,
    different change at the same company stays a second entry."""
    live = {"known": True, "trading": True, "as_of": "2026-11-26", "sessions": 5}
    def co(sym, window_text, verdict="change_of_control", stage="completed", announced="", arriving=None, leaving=None, **kw):
        o = _own(tmp_path, window_text, verdict=verdict, stage=stage, announced_on=announced, staying=[],
                 arriving=arriving if arriving is not None else [{"name": "Big Buyer Limited", "ultimate_owner": "Buyer group", "stake_after": "51%"}],
                 leaving=leaving if leaving is not None else [{"name": "Old Holdings", "ultimate_owner": "Old family", "stake_before": "51%", "stake_after": "0%"}], **kw)
        return {"symbol": sym, "company": f"{sym} Ltd.", "own": {"shareholding": {}, "filings": []}, "ownership": o, "financials": {}, "listing": live}
    def rec(frm, to, cos):
        return {"meta": {"window_from": frm, "window_to": to, "universe": 752, "run_date": to}, "companies": cos}
    text = "Big Buyer Limited agreed to buy the shares of Old Holdings and will become the promoter."
    newest = rec("2025-11-26", "2026-11-26", [
        co("AAA", text, announced="2025-12-05"),                                                             # completed here
        co("BBB", "Founder X sold on the market and was reclassified.", verdict="promoter_exit", arriving=[],
           leaving=[{"name": "Founder X", "stake_before": "3%", "stake_after": "0%"}], announced="2026-03-01", mode="offer for sale"),
        co("SAME", "BCP Topco VII sold to BCP Asia II Holdco VII, both Blackstone.", arriving=[{"name": "BCP Asia II Holdco VII", "ultimate_owner": "Blackstone"}],
           leaving=[{"name": "BCP Topco VII", "ultimate_owner": "Blackstone"}]),
        {**co("GONE", text, listing_after="delisted", listing_note="taken private by the acquirer"), "listing": live}])
    older = rec("2024-11-26", "2025-11-26", [
        co("AAA", text, stage="in progress", announced="2025-10-20"),                                        # the same change, a year earlier
        co("BBB", "Sponsor fund Y sold its whole holding on the market.", verdict="promoter_exit", arriving=[],
           leaving=[{"name": "Sponsor Fund Y", "ultimate_owner": "Sponsor Y", "stake_before": "22%", "stake_after": "0%"}], announced="2025-02-10")])
    m = AZ.merge_history([newest, older])
    assert [(c["symbol"], c["window"][1], c["ownership"]["status"]) for c in m["events"]] == \
        [("AAA", "2026-11-26", "completed"), ("BBB", "2026-11-26", "completed"), ("BBB", "2025-11-26", "completed")]
    aaa = m["events"][0]
    assert aaa["ownership"]["announced_on"] == "2025-10-20" and aaa["also_read_in"] == ["2025-11-26"]
    assert [c["symbol"] for c in m["same"]] == ["SAME"] and [c["symbol"] for c in m["left_out"]] == ["GONE"]
    AZ.LINKS = False
    try:
        md = AZ.render_history([newest, older], m, 2)
    finally:
        AZ.LINKS = True
    assert "# Promoter change — NiftyTotalMarket, 2 years" in md and "*2024-11-26 → 2026-11-26 · 752 companies" in md
    assert "| 2025-11-26 → 2026-11-26 | **2** | 1 | 0 | 1 | 1 | 1 |" in md and "| 2024-11-26 → 2025-11-26 | **1** | 0 | 0 | 1 | 0 | 0 |" in md
    assert "| **All 2 years** | **3** | 1 | 0 | 2 | 1 | 1 |" in md
    assert "### 2025-11-26 → 2026-11-26 — 2 changes" in md and "### 2024-11-26 → 2025-11-26 — 1 change" in md
    assert "completed, first shown 2025-10-20 |" in md and "*Also read in the year to 2025-11-26; listed once, here.*" in md
    assert "| **GONE** — GONE Ltd. | 2025-11-26 → 2026-11-26 |" in md and "delisted: taken private by the acquirer" in md
    assert "companies/" not in md and "[full detail]" not in md                                             # no per-company files to link
    assert md.count("#### AAA — AAA Ltd.") == 1 and md.count("### AAA — AAA Ltd.") == 2                       # one timeline, one owner analysis


def test_the_price_at_the_announcement_the_present_price_and_the_cagr(tmp_path, monkeypatch):
    """Each change carries the share price on the day it was announced, the
    present price and the return between them: the CAGR once a year has
    passed, the plain move before that. A split since the announcement is
    allowed for (and the old price also given in today's shares); the index
    stands beside it; with no price for the day, a dash."""
    b = tmp_path / "bundles"
    monkeypatch.setattr(T, "BUNDLES", b)
    D = dt.date
    _bundle(b, D(2024, 11, 22), {"CO": 190.0, "^IDX": 9900})
    _bundle(b, D(2024, 11, 25), {"CO": 200.0, "^IDX": 10000})                      # Monday: Saturday's announcement is priced here
    _bundle(b, D(2025, 6, 2), {"CO": 250.0, "^IDX": 10500}, [("CO", "2025-06-03", "FV SPLT FRM RS 10 TO RS 5")])
    _bundle(b, D(2026, 11, 25), {"CO": 144.0, "YOUNG": 110.0, "^IDX": 12100})       # after a 2-for-1 split: ₹144 is ₹288 of the old shares
    _bundle(b, D(2026, 6, 1), {"YOUNG": 100.0, "^IDX": 11000})
    T.reset_price_caches()
    r = T.returns_since("CO", "2024-11-23", "2026-11-26")
    assert r["then"] == ("2024-11-25", 200.0) and r["then_today"] == 100.0 and r["now"] == ("2026-11-25", 144.0)
    assert r["total_pct"] == 44.0 and r["years"] == 2.0 and r["cagr_pct"] == 20.0 and (r["index_total_pct"], r["index_cagr_pct"]) == (21.0, 10.0)
    assert r["adjusted"] == ["FV SPLT FRM RS 10 TO RS 5 on 2025-06-03"]
    young = T.returns_since("YOUNG", "2026-06-01", "2026-11-26")
    assert young["total_pct"] == 10.0 and young["cagr_pct"] is None and young["index_cagr_pct"] is None      # under a year: not annualised
    assert T.returns_since("CO", "2019-01-10", "2026-11-26") == {} and T.returns_since("NOPE", "2024-11-25", "2026-11-26") == {}
    def co(sym, day):
        o = _own(tmp_path, "Big Buyer Limited bought the shares of Old Holdings.", verdict="change_of_control", announced_on=day, staying=[],
                 leaving=[{"name": "Old Holdings", "stake_before": "51%", "stake_after": "0%"}], arriving=[{"name": "Big Buyer Limited", "stake_after": "51%"}])
        return {"symbol": sym, "company": f"{sym} Ltd.", "own": {"shareholding": {}, "filings": []}, "ownership": o, "financials": {}, "listing": {"as_of": "2026-11-26"}}
    a, y, old = co("CO", "2024-11-23"), co("YOUNG", "2026-06-01"), co("CO", "2019-01-10")
    rows = AZ.ownership_list([a, y, old])
    assert rows[0].endswith("| Status | Share price at announcement | Present share price | Return till today | CAGR | How the change happened |")
    assert rows[2].endswith("| ₹200.00 (2024-11-25); ₹100.00 in today's shares | ₹144.00 | **+44.0%** in 2.0 years | +20.0% a year | **Other / not stated** |")
    assert rows[3].endswith("| ₹100.00 (2026-06-01) | ₹110.00 | **+10.0%** in 6 months | under a year | **Other / not stated** |")
    assert rows[4].endswith("| — | — | — | — | **Other / not stated** |")
    line = AZ.returns_line(a)
    assert line == ("**Share price since the announcement:** ₹200.00 (2024-11-25); ₹100.00 in today's shares → ₹144.00 on 2026-11-25: "
                    "**+20.0% a year** (+44.0% in 2.0 years); Nifty 500 +10.0% a year (+21.0%). Price only, dividends not included. "
                    "Allows for: FV SPLT FRM RS 10 TO RS 5 on 2025-06-03.")
    assert line in AZ.structure_block(a) and AZ.returns_line(old) == ""
    tbl = AZ.returns_table([y, old, a])
    assert len(tbl) == 4 and tbl[2].startswith("| **CO** — CO Ltd. | New controlling owner | 2024-11-23 |")            # the dated return first; no price, no row
    assert tbl[2].endswith("| ₹144.00 | +44.0% | **+20.0%** | +10.0% | +10.0 pts | **Other / not stated** |")
    assert tbl[3].endswith("| ₹110.00 | +10.0% | under a year | +10.0% (total) | — | **Other / not stated** |")
    csv_row = AZ.own_rows([a])[0]
    assert (csv_row["announcement_price"], csv_row["present_price"], csv_row["total_return_pct"], csv_row["cagr_pct"], csv_row["nifty500_cagr_pct"]) == (200.0, 144.0, 44.0, 20.0, 10.0)


def test_a_large_preferential_allotment_puts_a_company_up_for_reading(tmp_path, monkeypatch):
    """CG Power, November 2020: 817.8 million new shares went to Tube
    Investments — control passed with no open offer, no word of 'promoter'
    in the announcement and no register to show it. New shares on that scale
    are themselves the signal: sized against the shares in issue, a tenth or
    more of the company flags it; a small allotment does not."""
    line = "CG Power and Industrial Solutions Limited has informed the Exchange regarding allotment of 817757010 securities pursuant to Preferential Issue at its meeting held on November 26, 2020"
    assert M.preferential_allotment(line) == 817757010
    assert M.preferential_allotment("The Committee allotted 68,728,522 fully paid-up equity shares of the Company on a preferential basis.") == 68728522
    assert M.preferential_allotment("allotment of 20000 securities pursuant to Non Convertible Securities") == 0
    assert M.preferential_allotment("allotment of 1,25,000 equity shares pursuant to exercise of stock options under the ESOP scheme") == 0
    monkeypatch.setattr(T, "adjustment", lambda sym, a, b: {"factor": 1.0, "notes": [], "breaks": []})
    issued = {"CGPOWER": 1575450059.0}
    row = {"date": "2020-11-26", "symbol": "CGPOWER"}
    assert AZ.big_allotment("CGPOWER", row, 817757010, issued) == {"date": "2020-11-26", "shares": 817757010, "pct": 51.9}
    assert AZ.big_allotment("CGPOWER", row, 68728522, issued) is None and AZ.big_allotment("NOPE", row, 817757010, issued) is None
    # a 2-for-1 split since then: today's count is twice what it was, so the same allotment was a larger part of the company
    monkeypatch.setattr(T, "adjustment", lambda sym, a, b: {"factor": 0.5, "notes": [], "breaks": []})
    assert AZ.big_allotment("CGPOWER", row, 157545006, issued)["pct"] == 20.0


def test_the_archive_of_a_year_is_read_whole_not_one_line_at_a_time(tmp_path, monkeypatch):
    """Where only the exchange's summaries are on file, the reading is given
    every announcement of the company for the year that could bear on who
    owns or runs it — the allotment, the acquirer's disclosure and the new
    directors together — and none of the routine ones."""
    rows = [
        {"ann_id": "an1", "symbol": "CG", "date": "2020-09-07", "category": "Updates", "headline": "SEBI letter granting relaxation in relation to the proposed re-classification of promoters"},
        {"ann_id": "an2", "symbol": "CG", "date": "2020-11-18", "category": "Disclosure under SEBI (PIT) Reg 2015", "headline": "information shared with Tube Investments of India Limited in connection with the potential investment in the Company"},
        {"ann_id": "an3", "symbol": "CG", "date": "2020-11-26", "category": "Allotment of Securities", "headline": "allotment of 817757010 securities pursuant to Preferential Issue"},
        {"ann_id": "an4", "symbol": "CG", "date": "2020-11-27", "category": "Trading Window", "headline": "closure of trading window"},
        {"ann_id": "an5", "symbol": "CG", "date": "2020-12-21", "category": "Disclosure under SEBI Takeover Regulations", "headline": "Tube Investments of India Limited has submitted a disclosure under Regulation 10(6)"},
        {"ann_id": "an6", "symbol": "CG", "date": "2020-12-01", "category": "Loss of Share Certificates", "headline": "loss of share certificates"},
        {"ann_id": "an7", "symbol": "CG", "date": "2019-01-05", "category": "Updates", "headline": "an earlier year"},
        {"ann_id": "777", "symbol": "CG", "date": "2020-11-26", "category": "Updates", "headline": "a filing from the feed, read with its attachment elsewhere"},
        {"ann_id": "an8", "symbol": "OTHER", "date": "2020-11-26", "category": "Updates", "headline": "another company"}]
    monkeypatch.setattr(M, "_ARCHIVE", None)
    monkeypatch.setattr(M.MF, "read_csv", lambda p: rows if str(p).endswith("_history_index.csv.gz") else [])
    got = M.archive_context("CG", "2020-06-01", "2020-12-31")
    assert [x["date"] for x in got] == ["2020-09-07", "2020-11-18", "2020-11-26", "2020-12-21"]
    assert "potential investment" in got[1]["text"] and M.archive_context("CG", "2022-01-01", "2022-12-31") == []
    monkeypatch.setattr(M, "_ARCHIVE", None)


def test_the_fallback_model_answers_only_when_the_main_one_is_at_its_limit(tmp_path, monkeypatch):
    """A usage limit on the main reading model hands the question to the
    fallback; the answer is cached under the main model's stamp (so what the
    main model already read is never asked again) and says who answered. Any
    other failure is not passed on."""
    monkeypatch.setattr(J, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(J, "_MEM", None)
    monkeypatch.setattr(J, "MODEL", "main-model")
    monkeypatch.setattr(J, "FALLBACK", "other-model")
    asked = []
    def call(model, prompt):
        asked.append(model)
        if model == "main-model":
            return 1, "", "You've hit your Main limit · resets Dec 6, 1pm (UTC). Switch to another model to continue."
        return 0, '{"verdict": "none"}', ""
    monkeypatch.setattr(J, "_call", call)
    res = J.ask("X::own", "stamp1", "question", require=("verdict",))
    assert res["status"] == "judged" and res["verdict"] == "none" and res["_model"] == "other-model" and asked == ["main-model", "other-model"]
    assert J.ask("X::own", "stamp1", "question", require=("verdict",))["status"] == "cached" and len(asked) == 2
    # a failure that is not a usage limit is reported, not passed on
    monkeypatch.setattr(J, "_call", lambda model, prompt: (asked.append(model) or (1, "", "network unreachable")))
    assert J.ask("Y::own", "stamp2", "question")["status"].startswith("judge failed: network unreachable") and asked[-1] == "main-model"
    # no fallback named: the limit is reported as a failure
    monkeypatch.setattr(J, "FALLBACK", "")
    monkeypatch.setattr(J, "_call", call)
    assert J.ask("Z::own", "stamp3", "question")["status"].startswith("judge failed")
    monkeypatch.setattr(J, "_MEM", None)


def test_each_change_says_how_it_happened_and_like_changes_sit_together(tmp_path, monkeypatch):
    """One way per change — the one that decided it — beside the return, and
    the table grouped by it: every preferential issue together, every
    insolvency together. A median return per way sums the groups up."""
    way = lambda routes, arriving=True: AZ.change_way({"routes": routes, "arriving": [{"name": "X"}] if arriving else []})   # noqa: E731
    R = AZ.ROUTES
    assert way(["open offer to public shareholders", "preferential issue of new shares"]) == "Preferential issue"            # RBL Bank, CG Power
    assert way(["share purchase from the earlier promoter", "open offer to public shareholders"]) == "Share purchase from the promoter"
    assert way(["block or bulk deal on the exchange", "open offer to public shareholders"]) == "Open offer / market purchases"
    assert way(["insolvency resolution plan", "preferential issue of new shares"]) == "Insolvency resolution"
    assert way(["acquisition of the parent company (indirect)", "open offer to public shareholders"]) == "Parent company acquired"
    assert way(["merger or scheme of arrangement"]) == "Merger / scheme"
    assert way(["block or bulk deal on the exchange", "reclassification of promoters as public"], False) == "Promoter sold on the market"
    assert way(["share purchase from the earlier promoter"], False) == "Promoter sold in a private sale"
    assert way(["reclassification of promoters as public"], False) == "Reclassified as public" and way([], False) == "Other / not stated"
    assert set(AZ.WAYS) >= {way([r]) for r in R} | {way([r], False) for r in R}
    o = {"routes": ["open offer to public shareholders", "preferential issue of new shares"], "arriving": [{"name": "Emirates NBD"}]}
    assert AZ.way_cell(o) == "**Preferential issue** (with Open offer)"
    def co(sym, routes, arriving=True):
        return {"symbol": sym, "company": sym, "own": {"shareholding": {}}, "listing": {},
                "ownership": {"verdict": "change_of_control" if arriving else "promoter_exit", "label": "x", "routes": routes,
                              "arriving": [{"name": "A"}] if arriving else [], "leaving": [], "staying": []}}
    cos = [co("INS1", ["insolvency resolution plan"]), co("PREF1", ["preferential issue of new shares"]), co("EXIT", ["reclassification of promoters as public"], False),
           co("SPA", ["share purchase from the earlier promoter"]), co("INS2", ["insolvency resolution plan"]), co("PREF2", ["open offer to public shareholders", "preferential issue of new shares"])]
    assert [c["symbol"] for c in AZ.by_way(cos)] == ["SPA", "PREF1", "PREF2", "INS1", "INS2", "EXIT"]
    rows = AZ.ownership_list(cos)
    assert [r.split(" — ")[0] for r in rows[2:]] == ["| **SPA**", "| **PREF1**", "| **PREF2**", "| **INS1**", "| **INS2**", "| **EXIT**"]
    # the returns per way: medians, and how many beat the index
    fake = {"SPA": {"total_pct": 50.0, "cagr_pct": 20.0, "index_cagr_pct": 10.0, "years": 2.0},
            "PREF1": {"total_pct": 100.0, "cagr_pct": 40.0, "index_cagr_pct": 12.0, "years": 2.1},
            "PREF2": {"total_pct": -10.0, "cagr_pct": -5.0, "index_cagr_pct": 8.0, "years": 2.0},
            "INS1": {"total_pct": 5.0, "cagr_pct": None, "index_cagr_pct": None, "years": 0.5}}
    monkeypatch.setattr(AZ, "returns_of", lambda c: fake.get(c["symbol"], {}))
    tbl = AZ.returns_by_way(cos)
    assert tbl[0].startswith("| How the change happened | Changes priced | Median return till today | Median CAGR |")
    assert tbl[2] == "| **Share purchase from the promoter** | 1 | +50.0% | +20.0% a year (1 of a year or more) | +10.0 pts | 1 of 1 |"
    assert tbl[3] == "| **Preferential issue** | 2 | +45.0% | +17.5% a year (2 of a year or more) | +7.5 pts | 1 of 2 |"
    assert tbl[4] == "| **Insolvency resolution** | 1 | +5.0% | — (0 of a year or more) | — | 0 of 0 |" and len(tbl) == 5


def test_the_md_ceo_table_carries_the_return_since_the_change(tmp_path, monkeypatch):
    b = tmp_path / "bundles"
    monkeypatch.setattr(T, "BUNDLES", b)
    _bundle(b, dt.date(2024, 7, 1), {"CO": 100.0, "^IDX": 10000})
    _bundle(b, dt.date(2026, 11, 25), {"CO": 121.0, "^IDX": 11000})
    T.reset_price_caches()
    c = {"symbol": "CO", "company": "Co Ltd.", "listing": {"as_of": "2026-11-26"}}
    ch = {"seat": "MD & CEO", "outgoing": {"name": "A B", "reason": "retirement"}, "incoming": {"name": "C D", "effective": "2024-07-01", "from_where": "external"},
          "status": "effective"}
    row = AZ.chief_list([(c, ch)])
    assert row[0].endswith("| Status | Share price then | Present share price | Return till today | CAGR |")
    assert row[2].endswith("| 2024-07-01 | effective | ₹100.00 (2024-07-01) | ₹121.00 | **+21.0%** in 2.4 years | +8.3% a year |")
    # announced, not yet in the seat: the return runs from the announcement
    ch2 = {**ch, "incoming": {"name": "E F", "effective": "2027-01-01"}, "announced_on": "2024-07-01", "status": "announced, not yet effective"}
    assert AZ.chief_list([(c, ch2)])[2].endswith("| ₹100.00 (2024-07-01) | ₹121.00 | **+21.0%** in 2.4 years | +8.3% a year |")
