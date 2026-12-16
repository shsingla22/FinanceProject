"""
test_skill.py — the ExportTrendSkill's tests.

  python3 -m pytest scripts/test_skill.py -q

Offline: wherever the skill would ask the reading model, a test passes a
`runner` that answers in its place. The last section holds the committed
run to its own rules.
"""

from __future__ import annotations

import csv
import gzip
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze as A          # noqa: E402
import evidence as E         # noqa: E402
import quality as Q          # noqa: E402
import reader as RD          # noqa: E402
import score as S            # noqa: E402
import trade_map as TM       # noqa: E402
import trend_report as RP    # noqa: E402

TMAP = TM.load()


@pytest.fixture(autouse=True)
def _own_cache(tmp_path, monkeypatch):
    """No test reads or writes the skill's real reader cache."""
    monkeypatch.setattr(RD.J, "CACHE", tmp_path / "cache.json")
    monkeypatch.setattr(RD.J, "_MEM", None)


def doc(store, label, text):
    return {"store": store, "label": label, "ref": "", "text": text}


# ------------------------------------------------------------------ the map

def test_the_committed_map_is_sound():
    assert TMAP["as_of"] and {"uk", "eu", "us", "gulf", "anz", "efta", "other"} <= set(TMAP["markets"])
    assert TMAP["markets"]["other"]["weight"] == 0
    assert all(m.get("source", "").startswith("http") for m in TMAP["markets"].values())
    assert TMAP["sectors"]["textiles_apparel"]["benefit"]["uk"] == 3
    assert len(TMAP["concessions"]) >= 5


def test_a_faulty_map_is_refused_with_the_fault_named():
    good = {"markets": {"uk": {"name": "UK", "agreement": "a", "status": "s", "weight": 1},
                        "other": {"name": "o", "agreement": "a", "status": "s", "weight": 0}},
            "sectors": {"none": {"name": "n", "mix": {"other": 100}},
                        "tex": {"name": "t", "benefit": {"uk": 3}, "mix": {"uk": 40, "other": 60}}}}
    assert TM.parse(good)["sectors"]["tex"]["benefit"]["uk"] == 3

    def broken(change, word):
        raw = json.loads(json.dumps(good))
        change(raw)
        with pytest.raises(ValueError, match=word):
            TM.parse(raw)

    broken(lambda r: r["markets"].pop("other"), "market called 'other'")
    broken(lambda r: r["sectors"].pop("none"), "sector called 'none'")
    broken(lambda r: r["markets"]["uk"].update(weight=2), "between 0 and 1")
    broken(lambda r: r["sectors"]["tex"]["benefit"].update(uk=5), "0, 1, 2 or 3")
    broken(lambda r: r["sectors"]["tex"]["benefit"].update(mars=1), "unknown market")
    broken(lambda r: r["sectors"]["tex"]["mix"].update(other=10), "not 100")


def test_a_destination_split_is_cleaned():
    assert TM.clean_mix({"UK": "50", "eu": 50, "mars": 20, "us": 0}, TMAP) == {"uk": 50.0, "eu": 50.0}
    assert TM.clean_mix({"uk": 30}, TMAP) == {"uk": 30.0, "other": 70.0}, "what is not named went elsewhere"
    assert TM.clean_mix({"uk": 100, "eu": 100}, TMAP) == {"uk": 50.0, "eu": 50.0}
    assert TM.clean_mix(None, TMAP) is None and TM.clean_mix({}, TMAP) is None and TM.clean_mix({"x": 1}, TMAP) is None


def test_the_advantage_follows_sector_market_and_status():
    all_uk = TM.advantage("textiles_apparel", {"uk": 100}, TMAP)
    assert all_uk["score"] == 1.0 and not all_uk["assumed"]
    all_us = TM.advantage("textiles_apparel", {"us": 100}, TMAP)
    assert 0 < all_us["score"] < all_uk["score"], "an agreement not yet in force counts for less"
    assert TM.advantage("textiles_apparel", {"other": 100}, TMAP)["score"] == 0
    assert TM.advantage("metals", {"uk": 100}, TMAP)["score"] == 0, "no duty advantage for steel in the UK"
    typical = TM.advantage("textiles_apparel", None, TMAP)
    assert typical["assumed"] and 0 < typical["score"] < 1
    assert TM.advantage("no_such_sector", {"uk": 100}, TMAP)["score"] == 0
    assert TM.advantage("it_services", {"uk": 100}, TMAP)["score"] > TM.advantage("it_services", {"us": 100}, TMAP)["score"]


# ------------------------------------------------------------- the evidence

def test_passages_are_cut_at_sentences_and_merged():
    text = ("Filler sentence one. " * 30 + "Exports were 62% of revenue in FY26. Our overseas customers are mainly in Europe. "
            + "Filler sentence two. " * 60 + "The UK FTA will remove the 12% duty on our garments.")
    cuts = E.cut(text, E.EXPORT_RX)
    assert len(cuts) == 1 and cuts[0][1] == 2, "two matches close together make one passage"
    assert cuts[0][0].startswith("Exports were 62% of revenue in FY26."), "a passage starts at the sentence that carries the word"
    assert cuts[0][0].endswith("Filler sentence two.") and len(cuts[0][0]) <= E.LONGEST
    assert len(E.cut(text, E.TRADE_RX)) == 1
    assert E.cut("nothing here", E.EXPORT_RX) == []


def test_export_words_are_matched_and_look_alikes_are_not():
    for yes in ("our exports grew", "overseas customers", "revenue from outside India", "international business",
                "earnings in foreign exchange", "an export-oriented unit"):
        assert E.EXPORT_RX.search(yes), yes
    for no in ("an expert team", "internationally acclaimed", "we import coal"):
        assert not E.EXPORT_RX.search(no), no
    for yes in ("the UK FTA", "free trade agreement", "reciprocal tariffs", "CBAM", "zero-duty access"):
        assert E.TRADE_RX.search(yes), yes


def test_a_passage_with_a_figure_beside_the_word_is_worth_most():
    plain = "We also serve some overseas customers through distributors."
    figure = "Exports contributed 62% of revenue, mainly to the US and Europe."
    assert E.worth(figure, "calls", 2026, 2026, False) > E.worth(plain, "calls", 2026, 2026, False)
    assert E.worth(figure, "calls", 2026, 2026, False) > E.worth(figure, "calls", 2023, 2026, False), "recent first"
    assert E.worth(figure, "calls", 2026, 2026, False) > E.worth(figure, "annual_reports", 2026, 2026, False)
    agreement = "The UK FTA removes the duty."
    assert E.worth(agreement, "calls", 2026, 2026, True) > E.worth(agreement, "calls", 2026, 2026, False)


def test_gather_counts_by_store_and_routes_the_company():
    docs = [doc("calls", "Call, May 2026", "Exports were 62% of revenue. Export orders are strong. Our overseas "
                                           "business grew. We export to the UK. The UK FTA removes a 12% duty."),
            doc("annual_reports", "Annual Report 2025", "The company exported goods worth Rs 400 crore.")]
    ev = E.gather("X", docs)
    assert ev["hits"] == {"calls": 4, "annual_reports": 1} and ev["export_hits"] == 5 and ev["trade_hits"] >= 1
    assert ev["passages"][0]["label"] == "Call, May 2026" and ev["stamp"]
    assert E.route(ev) == "documents"
    assert E.route(E.gather("Y", [doc("calls", "Call, May 2026", "We lend to home buyers. One export credit line.")])) == "no evidence"
    assert E.route(E.gather("Z", [])) == "memory"
    assert E.gather("X", docs)["stamp"] == ev["stamp"] and E.gather("X", docs[:1])["stamp"] != ev["stamp"]


# --------------------------------------------------------------- the reader

PASSAGE = "Exports contributed 62% of revenue in FY26, mainly to the UK and Europe. The UK FTA has brought us two new customers."


def answer(**over):
    base = {"exports": "goods", "sector": "textiles_apparel", "what_it_exports": "garments",
            "export_share_pct": 62, "export_share_quote": "Exports contributed 62% of revenue in FY26",
            "export_share_period": "FY26", "export_share_band": "over 50%", "made_abroad_pct": None,
            "destinations": {"uk": 60, "eu": 40}, "destinations_basis": "inferred", "trend": "growing",
            "trend_quote": "The UK FTA has brought us two new customers",
            "trade": [{"market": "uk", "effect": "helps", "says": "two new customers from the FTA",
                       "quote": "The UK FTA has brought us two new customers."}],
            "trade_action": "concrete", "tariff_hurt": "", "import_risk": "none", "import_risk_why": "", "confidence": "high"}
    base.update(over)
    return base


def read_with(ans, how="documents", text=PASSAGE):
    ev = E.gather("X", [doc("calls", "Call, May 2026", text + " Export export export.")]) if how != "memory" else E.gather("X", [])
    return RD.read("X", {"company": "X Ltd", "industry": "Textiles"}, ev, how, TMAP, runner=lambda p: json.dumps(ans))


def test_a_grounded_answer_is_kept_whole():
    rec = read_with(answer())
    assert rec["status"] == "read" and rec["export_share_pct"] == 62 and rec["export_share_period"] == "FY26"
    assert rec["destinations"] == {"uk": 60.0, "eu": 40.0} and rec["trade_action"] == "concrete" and rec["notes"] == []


def test_a_figure_with_no_true_quotation_is_set_aside():
    rec = read_with(answer(export_share_quote="Exports were 80% of our sales last year"))
    assert rec["export_share_pct"] is None and rec["export_share_quote"] == "" and rec["export_share_band"] == "over 50%"
    assert any("set aside" in n for n in rec["notes"])
    assert read_with(answer(export_share_pct=150))["export_share_pct"] is None


def test_quotations_survive_pdf_spacing_damage_but_not_invention():
    hay = RD._norm("Exports contri buted 62 % of revenue in FY26 , mainly to the UK")
    assert RD.grounded("Exports contri buted 62% of revenue in FY26", hay)
    assert not RD.grounded("Exports contributed 26% of revenue in FY26", hay)
    assert not RD.grounded("62%", hay) and not RD.grounded(None, hay)


def test_talk_about_agreements_counts_only_when_quoted_and_helpful():
    unquoted = read_with(answer(trade=[{"market": "uk", "effect": "helps", "says": "big gain", "quote": "We will double"}]))
    assert unquoted["trade"] == [] and unquoted["trade_action"] == "none"
    complaint = read_with(answer(trade=[{"market": "uk", "effect": "hurts", "says": "hurt",
                                         "quote": "The UK FTA has brought us two new customers."}]))
    assert complaint["trade"] and complaint["trade_action"] == "none", "a complaint is not a gain"
    assert read_with(answer(trade=[{"market": "mars", "effect": "helps", "says": "x", "quote": PASSAGE}]))["trade"] == []


def test_a_company_serving_india_is_cleared_of_export_fields():
    rec = read_with(answer(exports="none"))
    assert rec["sector"] == "none" and rec["export_share_pct"] is None and rec["export_share_band"] == "none"
    assert rec["destinations"] is None and rec["trade_action"] == "none"


def test_memory_gives_a_range_and_never_a_figure_or_a_quotation():
    rec = read_with(answer(), how="memory")
    assert rec["route"] == "memory" and rec["export_share_pct"] is None and rec["export_share_band"] == "over 50%"
    assert rec["trade"] == [] and rec["trend_quote"] == "" and rec["confidence"] == "low" and rec["trend"] == "unknown"
    assert any("memory" in n for n in rec["notes"])


def test_documents_that_barely_mention_exports_need_no_model():
    called = []
    ev = E.gather("B", [doc("calls", "Call, May 2026", "We lend to home buyers.")])
    rec = RD.read("B", {"company": "B"}, ev, E.route(ev), TMAP, runner=lambda p: called.append(1) or "{}")
    assert rec["exports"] == "none" and rec["status"] == "read" and not called


def test_unknown_values_fall_back_and_a_failed_read_says_so():
    rec = read_with(answer(sector="spaceships", trend="soaring", import_risk="huge", confidence="total", exports="lots"))
    assert (rec["sector"], rec["trend"], rec["import_risk"], rec["confidence"], rec["exports"]) == ("none", "unknown", "none", "low", "unclear")
    ev = E.gather("X", [doc("calls", "Call, May 2026", PASSAGE + " Export export export.")])
    bad = RD.read("X", {"company": "X"}, ev, "documents", TMAP, runner=lambda p: "not json")
    assert bad["status"].startswith("judge failed")
    off = RD.read("X", {"company": "X"}, ev, "documents", TMAP, allow_ai=False)
    assert off["status"] == "not assessed"


# ----------------------------------------------------------------- the score

def record(**over):
    rec = {"status": "read", "route": "documents", "exports": "goods", "sector": "textiles_apparel",
           "export_share_pct": 70.0, "export_share_band": "over 50%", "destinations": {"uk": 100.0},
           "trend": "growing", "trade_action": "concrete", "import_risk": "none"}
    rec.update(over)
    return rec


def test_the_score_is_the_sum_of_its_parts():
    sc = S.export_score(record(), TMAP)
    assert sc["parts"] == {"intensity": 35.0, "advantage": 45.0, "showing": 20.0, "import_competition": 0}
    assert sc["score"] == 100.0 and sc["tier"] == "Top" and sc["share_basis"] == "stated by the company"
    half = S.export_score(record(export_share_pct=35.0, trade_action="none", trend="steady"), TMAP)
    assert half["parts"] == {"intensity": 17.5, "advantage": 31.5, "showing": 3.0, "import_competition": 0}
    risky = S.export_score(record(import_risk="high"), TMAP)
    assert risky["score"] == 90.0 and risky["parts"]["import_competition"] == -10


def test_a_range_stands_in_for_a_missing_figure_and_is_marked():
    sc = S.export_score(record(export_share_pct=None, export_share_band="25-50%"), TMAP)
    assert sc["share"] == 37.0 and sc["share_basis"].startswith("read as a range")
    mem = S.export_score(record(export_share_pct=None, export_share_band="10-25%", route="memory"), TMAP)
    assert mem["share_basis"].startswith("from memory")
    unknown = S.export_score(record(export_share_pct=None, export_share_band="unknown"), TMAP)
    assert unknown["share"] is None and unknown["parts"]["intensity"] == 0 and unknown["score"] == 0


def test_a_small_exporter_gets_little_credit_for_good_news():
    tiny = S.export_score(record(export_share_pct=1.5), TMAP)
    assert tiny["parts"]["showing"] == 2.0, "20 points scaled by 1.5% of the 15% that counts in full"
    assert S.export_score(record(exports="none", export_share_pct=None), TMAP)["score"] == 0
    assert S.export_score({"status": "judge failed: x"}, TMAP)["score"] is None


def test_the_rating_blends_export_score_and_quality():
    assert S.rating(80, 60, 50) == (73.0, False)
    assert S.rating(80, None, 50) == (69.5, True), "no quality rating: the middle one is used, and marked"
    assert S.rating(None, 60, 50) == (None, False)
    assert [S.tier_of(x) for x in (80, 55, 35, 12, 3)] == ["Top", "High", "Moderate", "Low", "Serves India"]
    assert [S.gain_word(x) for x in (30, 20, 8, 1)] == ["large", "meaningful", "small", "little"]


# --------------------------------------------------------------- the quality

def test_a_stored_report_gives_the_rating_and_its_direction(tmp_path):
    (tmp_path / "ABC_analysis.md").write_text("# ABC\n\n## The verdict: Strong — a good business\n\nRated 71 out of 100.\n")
    (tmp_path / "ABC_comparison.md").write_text("## Step 1 — The overall rating: 📈 Improved in the last year\n")
    assert Q.stored("ABC", tmp_path) == {"score": 71, "grade": "Strong", "basis": "full analysis", "direction": "improved"}
    (tmp_path / "NR_analysis.md").write_text("## The verdict: Not rated\n\nnothing\n")
    assert Q.stored("NR", tmp_path)["score"] is None
    assert Q.stored("MISSING", tmp_path) is None
    (tmp_path / "M_AND_M_analysis.md").write_text("## The verdict: Decent\n\n55 out of 100\n")
    assert Q.stored("M&M", tmp_path)["score"] == 55


def test_numbers_only_ratings_are_marked_and_failures_are_not_ratings(monkeypatch):
    monkeypatch.setattr(Q, "has_statements", lambda s: s != "NOFILE")
    assert Q.numbers_only("X", run=lambda s: json.dumps({"rating": {"score": 61.4, "grade": "Decent"}})) == \
        {"score": 61, "grade": "Decent", "basis": "numbers only", "direction": ""}
    assert Q.numbers_only("X", run=lambda s: json.dumps({"rating": {"score": None}}))["basis"] == "too little data to rate"
    assert Q.numbers_only("X", run=lambda s: "garbage")["score"] is None
    assert Q.numbers_only("NOFILE")["basis"] == "no statements on file"


# ---------------------------------------------------------------- the report

def tiny_run():
    uni = {"AAA": {"symbol": "AAA", "company": "Aaa Garments", "industry": "Textiles", "mcap_rank": 1},
           "BBB": {"symbol": "BBB", "company": "Bbb Bank", "industry": "Financial Services", "mcap_rank": 2},
           "CCC": {"symbol": "CCC", "company": "Ccc | Software", "industry": "IT", "mcap_rank": 3},
           "DDD": {"symbol": "DDD", "company": "Ddd Unread", "industry": "", "mcap_rank": 4}}
    records = {"AAA": {**record(), "symbol": "AAA", "what_it_exports": "garments", "export_share_quote": "Exports were 70% of revenue",
                       "export_share_period": "FY26", "destinations_basis": "stated", "tariff_hurt": "", "import_risk_why": "",
                       "trade": [{"market": "uk", "effect": "helps", "says": "new customers", "quote": "two new customers"}], "notes": []},
               "BBB": {"status": "read", "route": "no evidence", "exports": "none", "sector": "none", "export_share_pct": None,
                       "export_share_band": "none", "destinations": None, "trend": "unknown", "trade_action": "none",
                       "import_risk": "none", "trade": [], "notes": []},
               "CCC": {**record(sector="it_services", exports="services", export_share_pct=None, destinations=None,
                                trade_action="none", trend="unknown", route="memory"), "symbol": "CCC",
                       "what_it_exports": "software services", "trade": [], "notes": [], "tariff_hurt": "US visa fees rose"},
               "DDD": {"status": "judge failed: timeout", "route": "documents"}}
    ev = {s: {"documents": 3, "stores": ["calls"]} for s in uni}
    qual = {"AAA": {"score": 40, "grade": "Mixed", "basis": "full analysis", "direction": "improved"},
            "BBB": {"score": 80, "grade": "Outstanding", "basis": "numbers only", "direction": ""},
            "CCC": {"score": None, "grade": "Not rated", "basis": "no statements on file", "direction": ""}}
    return A.build(uni, ev, records, qual, TMAP)


def test_the_run_is_ordered_best_first_and_unread_companies_come_last():
    run = tiny_run()
    assert [r["symbol"] for r in run["rows"]] == ["AAA", "CCC", "BBB", "DDD"]
    assert [r["rank"] for r in run["rows"]] == [1, 2, 3, 4] and run["middle_quality"] == 60
    assert run["rows"][0]["rating"] == round(0.65 * 100 + 0.35 * 40, 1)
    assert run["rows"][1]["quality_assumed"] and run["rows"][3]["rating"] is None


def test_the_report_lists_every_company_with_well_formed_tables(tmp_path):
    run = tiny_run()
    res = RP.write_all(run, {}, TMAP, tmp_path)
    assert res == {"companies": 4, "exporters": 2}
    md = (tmp_path / "EXPORT_TREND_REPORT.md").read_text()
    for s in ("AAA", "BBB", "CCC", "DDD"):
        assert f"**{s}**" in md
    assert md.index("**AAA**") < md.index("**BBB**") and "Ccc / Software" in md, "a bar in a name must not break a table"
    assert "80 †" in md and "not rated ‡" in md and "ᵐ" in md and "### Not rated (1)" in md
    assert [h for h in re.findall(r"^## (\d+)\.", md, re.M)] == [str(i) for i in range(1, 11)]
    width = None
    for line in md.splitlines():
        if line.startswith("|"):
            cells = line.count("|")
            width = cells if width is None else width
            assert cells == width, line[:80]
        else:
            width = None
    rows = list(csv.DictReader(open(tmp_path / "_export_trend.csv")))
    assert [r["symbol"] for r in rows] == ["AAA", "CCC", "BBB", "DDD"] and rows[0]["points_advantage"] == "45.0"
    quotes = list(csv.DictReader(open(tmp_path / "_export_evidence.csv")))
    assert {q["about"] for q in quotes} >= {"export share", "trade agreement or tariff"}


def test_who_gains_from_a_market_is_ranked_by_points():
    run = tiny_run()
    aaa = next(r for r in run["rows"] if r["symbol"] == "AAA")
    assert RP.market_points(aaa, "uk") == pytest.approx(45.0) and RP.market_points(aaa, "eu") == 0
    md = RP.render(run, TMAP)
    assert md.index("### United Kingdom") < md.index("### European Union")


def test_a_whole_run_with_a_stand_in_reader(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "universe", lambda: {"AAA": {"symbol": "AAA", "company": "Aaa", "industry": "Textiles", "mcap_rank": 1},
                                                 "BBB": {"symbol": "BBB", "company": "Bbb", "industry": "", "mcap_rank": 2}})
    docs = {"AAA": [doc("calls", "Call, May 2026", PASSAGE + " Export export export.")], "BBB": []}
    monkeypatch.setattr(E.C, "documents", lambda s: docs[s])
    monkeypatch.setattr(Q, "collect", lambda syms, **k: {"AAA": {"score": 50, "grade": "Decent", "basis": "full analysis", "direction": ""},
                                                          "BBB": {"score": None, "grade": "Not rated", "basis": "no statements on file", "direction": ""}})
    monkeypatch.setattr(RD, "use_own_cache", lambda: None)
    args = type("a", (), {"only": "", "quick": False, "workers": 1, "readers": 1, "out": str(tmp_path), "no_memory": True})
    run = A.cmd_run(args, runner=lambda p: json.dumps(answer()))
    assert run["rows"][0]["symbol"] == "AAA" and run["rows"][0]["export"]["score"] > 60
    assert run["rows"][1]["record"]["status"] == "nothing on file yet" and run["rows"][1]["rating"] is None
    saved = json.load(gzip.open(tmp_path / "export_trend_run.json.gz", "rt"))
    before = (tmp_path / "EXPORT_TREND_REPORT.md").read_text()
    A.cmd_render(type("a", (), {"out": str(tmp_path)}))
    assert (tmp_path / "EXPORT_TREND_REPORT.md").read_text() == before, "render reproduces the report"
    assert len(saved["run"]["rows"]) == 2


# ------------------------------------------------------------ the committed run

RUN = A.OUT / "export_trend_run.json.gz"


@pytest.mark.skipif(not RUN.exists(), reason="no committed run yet")
def test_the_committed_run_keeps_its_own_rules():
    run = json.load(gzip.open(RUN, "rt"))["run"]
    rows = run["rows"]
    assert {r["symbol"] for r in rows} == set(A.universe()), "every company of the universe is listed"
    rated = [r["rating"] for r in rows if r["rating"] is not None]
    assert rated == sorted(rated, reverse=True) and [r["rank"] for r in rows] == list(range(1, len(rows) + 1))
    for r in rows:
        rec, e = r["record"], r["export"]
        if rec.get("status") != "read":
            assert r["rating"] is None
            continue
        assert 0 <= e["score"] <= 100 and rec["sector"] in TMAP["sectors"]
        p = e["parts"]
        assert e["score"] == pytest.approx(max(0, min(100, p["intensity"] + p["advantage"] + p["showing"] + p["import_competition"])), abs=0.11)
        if rec.get("export_share_pct") is not None:
            assert rec["export_share_quote"], f"{r['symbol']}: a stated share without the company's words"
        if rec.get("route") == "memory":
            assert rec["export_share_pct"] is None and not rec["trade"]
        if rec["exports"] == "none":
            assert e["score"] == 0
    md = (A.OUT / "EXPORT_TREND_REPORT.md").read_text()
    assert md == RP.render(run, TM.load()), "the stored report is what render writes"
    assert all(f"**{r['symbol']}**" in md for r in rows)
