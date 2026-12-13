"""
test_skill.py — the CategoryResearchSkill's tests.

  python3 -m pytest scripts/test_skill.py -q

Offline by construction: wherever the skill would ask the reading model,
a test passes a `runner` that answers in its place. The tests in the last
two sections run the sibling skills and the sweep on the repository's own
stored data (no network, no model); `RUN_PRICE_FETCH=1` adds the one test
that fetches prices.
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import os
import re
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze as A         # noqa: E402
import bridge as B          # noqa: E402
import category as CAT      # noqa: E402
import corpus as C          # noqa: E402
import discover as D        # noqa: E402
import identify as I        # noqa: E402
import judge as J           # noqa: E402
import report as R          # noqa: E402

CYBER = CAT.load("Cyber security")


@pytest.fixture(autouse=True)
def _isolated_judge_cache(tmp_path, monkeypatch):
    """No test reads or writes the skill's real judge cache."""
    monkeypatch.setattr(J, "CACHE", tmp_path / "judge_cache.json")
    monkeypatch.setattr(J, "_MEM", None)


# ------------------------------------------------------------- the category

def test_slug_is_stable_and_refuses_an_empty_name():
    assert CAT.slug("Cyber security") == "cyber_security"
    assert CAT.slug("  Cyber-Security!! ") == "cyber_security"
    assert CAT.slug("EV & batteries (2W)") == "ev_batteries_2w"
    with pytest.raises(ValueError):
        CAT.slug("  ?? ")
    with pytest.raises(ValueError):
        CAT.load("")


@pytest.mark.parametrize("text", ["cybersecurity", "Cyber Security", "cyber-security", "CYBER  SECURITY",
                                  "cyber\nsecurity", "our cyber security offerings", "(cybersecurity)"])
def test_a_term_matches_its_spellings(text):
    assert re.search(CAT.term_pattern("cyber security"), text, re.I)


@pytest.mark.parametrize("text", ["cybersecurityx", "xcyber security", "securities", "cyber", "cyberspace security"])
def test_a_term_does_not_match_inside_other_words(text):
    assert not re.search(CAT.term_pattern("cyber security"), text, re.I)


def test_longest_term_wins_in_the_alternation():
    rx = CAT.compile_terms(["zero trust", "zero trust network access"])
    assert rx.search("a zero trust network access product").group(0) == "zero trust network access"


def test_curated_category_loads_by_name_and_by_alias():
    for name in ("Cyber security", "cybersecurity", "CYBER-SECURITY", "Information Security"):
        cat = CAT.load(name)
        assert cat.source == "curated" and cat.slug == "cyber_security", name
        assert cat.stamp() == CYBER.stamp(), "one category, one stamp, however it was asked for"
    assert CAT.load("CYBER  security").name == "CYBER security" and CAT.load("infosec").name == "Cyber security"
    assert "cyber security" in CYBER.strong
    assert CYBER.in_scope and CYBER.out_of_scope and CYBER.own_use
    assert not set(CYBER.strong) & set(CYBER.supporting)


def test_unknown_category_without_the_model_is_its_own_name(tmp_path, monkeypatch):
    monkeypatch.setattr(CAT, "LEARNED", tmp_path)
    cat = CAT.load("Drone  manufacturing")
    assert cat.source == "name-only" and cat.strong == ["Drone manufacturing"]
    assert cat.strong_rx.search("a drone-manufacturing company")


def test_unknown_category_is_learned_once_and_saved_for_review(tmp_path, monkeypatch):
    monkeypatch.setattr(CAT, "LEARNED", tmp_path)
    asked = []

    def ask(prompt):
        asked.append(prompt)
        return {"strong": ["unmanned aerial vehicle", "drone"], "supporting": ["payload"], "own_use": ["drone survey"],
                "in_scope": "Sells drones.", "out_of_scope": "Uses drones."}
    cat = CAT.load("Drone manufacturing", ask=ask)
    assert cat.source == "learned" and len(asked) == 1
    assert cat.strong[0] == "drone manufacturing", "the name itself always defines the category"
    assert (tmp_path / "drone_manufacturing.yaml").exists()
    again = CAT.load("Drone manufacturing", ask=lambda p: pytest.fail("a learned category must not be asked again"))
    assert again.source == "learned" and again.strong == cat.strong and again.stamp() == cat.stamp()


def test_a_useless_definition_from_the_model_falls_back_to_the_name(tmp_path, monkeypatch):
    monkeypatch.setattr(CAT, "LEARNED", tmp_path)
    for bad in (None, {}, {"strong": []}, "nonsense"):
        assert CAT.load("Quantum computing", ask=lambda p, b=bad: b).source == "name-only"
    assert not list(tmp_path.glob("*.yaml"))


def test_the_stamp_follows_the_definition():
    a = CAT.Category("x", {"strong": ["alpha"]}, "curated")
    b = CAT.Category("x", {"strong": ["alpha", "beta"]}, "curated")
    assert a.stamp() != b.stamp() and a.stamp() == CAT.Category("x", {"strong": ["alpha"]}, "learned").stamp()
    with pytest.raises(ValueError):
        CAT.Category("x", {"strong": []}, "curated")


# ---------------------------------------------------------------- the sweep

SELL = ("Our cyber security practice won three large deals this quarter and revenue from managed security "
        "services grew 30%. Customers are consolidating vendors.")
OWN = ("The Risk Management Committee reviewed the cyber security policy and the cyber risk framework. "
       "Awareness training was conducted for all employees and an audit was completed.")


def test_role_separates_the_seller_from_the_buyer():
    assert C.role_of(SELL, CYBER.own_use_rx) == "sells"
    assert C.role_of(OWN, CYBER.own_use_rx) == "own use"
    assert C.role_of("Cyber security.") == "mention"
    assert C.role_of("We had a cyber security incident; our customers were informed.", CYBER.own_use_rx) == "own use"


def test_passages_are_cut_merged_counted_and_paged():
    filler = "The quarter was steady. " * 40
    text = (f"=== page 1 ===\n{filler}\n=== page 7 ===\n{SELL} We also sell endpoint security. {filler}"
            f"\n=== page 9 ===\n{OWN}")
    strong, supporting, ps = C.passages_in(text, CYBER)
    assert strong == 4 and len(ps) == 2, "two separate regions → two passages; overlapping windows merge"
    assert ps[0]["role"] == "sells" and ps[0]["page"] == 7 and "endpoint security" in ps[0]["terms"]
    assert ps[1]["role"] == "own use" and ps[1]["page"] == 9
    assert all(len(p["text"]) <= 1400 for p in ps)


def test_supporting_terms_alone_make_no_passage():
    strong, supporting, ps = C.passages_in("We upgraded the firewall and encryption. Ransomware is a concern.", CYBER)
    assert strong == 0 and supporting == 3 and ps == []


def test_per_document_cap_keeps_the_selling_passages():
    gap = " Nothing to add here." * 40
    text = (OWN + gap) * 8 + SELL + gap
    _, _, ps = C.passages_in(text, CYBER, per_doc=3)
    assert len(ps) == 3 and ps[0]["role"] == "sells"


def _fake_docs(monkeypatch, docs, filings=()):
    monkeypatch.setattr(C, "documents", lambda sym: [dict(d) for d in docs])
    monkeypatch.setattr(C, "filing_documents", lambda sym, rows: [dict(d) for d in filings])


def test_sweep_company_counts_by_store(monkeypatch):
    _fake_docs(monkeypatch,
               [{"store": "overview", "label": "About", "ref": "", "text": "It sells cyber security services."},
                {"store": "calls", "label": "Call, May 2026", "ref": "c.pdf", "text": SELL},
                {"store": "calls", "label": "Call, Feb 2026", "ref": "c.pdf", "text": "Margins improved."},
                {"store": "annual_reports", "label": "Annual Report 2026", "ref": "a.txt", "text": OWN}],
               [{"store": "filings", "label": "Filing, 2026-05-01 — Press Release", "ref": "http://x", "date": "2026-05-01",
                 "text": "Order received for a cyber security operations centre from a customer."}])
    ev = C.sweep_company("ACME", {"company": "Acme Ltd.", "industry": "Information Technology"}, CYBER)
    assert ev["documents"] == {"name": 1, "overview": 1, "calls": 2, "presentations": 0, "annual_reports": 1, "filings": 1}
    assert ev["strong"]["overview"] == 1 and ev["strong"]["calls"] >= 2 and ev["strong"]["filings"] >= 1
    assert ev["roles"]["calls"] == {"sells": 1} and ev["roles"]["annual_reports"] == {"own use": 1}
    assert {p["store"] for p in ev["passages"]} == {"overview", "calls", "annual_reports", "filings"}
    assert ev["strong"]["name"] == 0


def test_a_name_that_carries_the_category_is_evidence(monkeypatch):
    _fake_docs(monkeypatch, [])
    ev = C.sweep_company("SECURE", {"company": "Secure Cyber Security Ltd.", "industry": ""}, CYBER)
    assert ev["strong"]["name"] == 1 and ev["passages"][0]["store"] == "name"


def test_newest_passages_come_first_within_a_role():
    older = {"label": "Call, May 2023"}
    newer = {"label": "Call, Feb 2026"}
    dated = {"label": "Filing", "date": "2026-11-03"}
    assert sorted([older, newer, dated], key=C._recency) == [dated, newer, older]
    assert C._recency({"label": "Presentation, 2025-08"}) < C._recency({"label": "Annual Report 2024"})


# ----------------------------------------------------------- identification

def _ev(sym="ACME", company="Acme Ltd.", overview=0, roles=None, docs=None, name=0, passages=None, supporting=0):
    roles = roles or {}
    ev = {"symbol": sym, "company": company, "industry": "Information Technology",
          "documents": {s: 0 for s in C.STORES}, "strong": {s: 0 for s in C.STORES},
          "supporting": {s: 0 for s in C.STORES}, "roles": {s: {} for s in C.STORES}, "passages": passages or []}
    ev["documents"].update(docs or {"name": 1, "overview": 1, "calls": 8, "annual_reports": 2})
    ev["strong"]["overview"], ev["strong"]["name"] = overview, name
    for store, r in roles.items():
        ev["roles"][store] = r
        ev["strong"][store] = sum(r.values())
    ev["supporting"]["calls"] = supporting
    return ev


def test_mechanical_score_states_its_arithmetic():
    m = I.mechanical(_ev(overview=1, roles={"calls": {"sells": 3, "mixed": 1}, "annual_reports": {"sells": 2}},
                         supporting=4))
    assert m["score"] == 8 + (2 * 3 + 1) + 2 + 1 and m["business_score"] == 7 and m["report_score"] == 2
    assert m["guess"] == "likely member"
    for bit in ("+8", "+7", "+2", "+1"):
        assert bit in m["derivation"]
    assert I.mechanical(_ev())["guess"] == "no mention"


def test_each_store_is_capped():
    m = I.mechanical(_ev(roles={"calls": {"sells": 500}, "annual_reports": {"sells": 500}}))
    assert m["business_score"] == 20 and m["report_score"] == 8


def test_annual_reports_alone_do_not_shortlist_unless_they_are_all_there_is():
    boiler = _ev(roles={"annual_reports": {"sells": 30}})
    assert not I.shortlisted(boiler, I.mechanical(boiler)), "every annual report discusses the company's own cyber risk"
    only = _ev(roles={"annual_reports": {"sells": 30}}, docs={"name": 1, "annual_reports": 2})
    assert I.shortlisted(only, I.mechanical(only))
    seller = _ev(roles={"calls": {"sells": 2}})
    assert I.shortlisted(seller, I.mechanical(seller))
    one_off = _ev(roles={"calls": {"sells": 1}})
    assert not I.shortlisted(one_off, I.mechanical(one_off))
    described = _ev(overview=1)
    assert I.shortlisted(described, I.mechanical(described))


def _p(store, text, role="sells", label=None, page=None):
    return {"store": store, "label": label or store, "ref": f"{store}.txt", "text": text, "terms": [], "page": page,
            "role": role}


def test_pick_passages_keeps_to_the_budget_and_leads_with_the_business():
    ps = [_p("annual_reports", "A" * 900, "own use") for _ in range(20)] + \
         [_p("calls", "C" * 900) for _ in range(20)] + [_p("overview", "O" * 300)]
    picked = I.pick_passages({"passages": ps}, budget=6000)
    assert picked[0]["store"] == "overview"
    assert sum(len(p["text"]) + 60 for p in picked) <= 6000
    assert sum(1 for p in picked if p["store"] == "calls") > sum(1 for p in picked if p["store"] == "annual_reports")
    assert I.pick_passages({"passages": []}) == []


PASSAGES = [_p("overview", "Acme runs a managed security services business for banks."),
            _p("calls", "Our cyber security practice won three large deals; revenue grew 30% year on year.",
               label="Call, May 2026"),
            _p("annual_reports", "The Risk Management Committee reviewed the Company's cyber security policy.", "own use",
               page=41)]


def test_grounding_keeps_only_quotes_that_are_in_the_passages():
    ans = {"evidence": [
        {"passage": 2, "quote": "Our cyber security practice won three large deals"},
        {"passage": 1, "quote": "OUR  CYBER-SECURITY practice won three   large deals"},        # wrong number, odd spacing
        {"passage": 2, "quote": "Our cyber security practice … revenue grew 30% year on year"},   # an ellipsis
        {"passage": 2, "quote": "Cyber security is 40% of revenue"},                             # invented
        {"passage": 9, "quote": "won"},                                                          # too short to prove anything
        "not an object"]}
    kept = I.ground(ans, PASSAGES)
    assert len(kept) == 3 and all(k["label"] == "Call, May 2026" for k in kept)
    assert I.ground({"evidence": None}, PASSAGES) == [] and I.ground({}, PASSAGES) == []


def _answer(membership="core segment", quote="Our cyber security practice won three large deals", **kw):
    return json.dumps({"membership": membership, "what_it_sells": "Managed security services.",
                       "share_of_business": "not stated", "why": "It sells them.",
                       "evidence": [{"passage": 2, "quote": quote}] if quote else [], "confidence": "high", **kw})


def test_the_judge_places_a_member_on_a_grounded_quote():
    v = I.judge_company(CYBER, _ev(passages=PASSAGES), runner=lambda p: _answer())
    assert v["status"] == "judged" and v["membership"] == "core segment" and v["grounded"]
    assert v["evidence"][0]["store"] == "calls" and v["passages_read"] == 3


def test_the_judge_is_given_the_rule_and_the_passages():
    seen = []
    I.judge_company(CYBER, _ev(passages=PASSAGES), runner=lambda p: seen.append(p) or _answer())
    assert CYBER.in_scope in seen[0] and CYBER.out_of_scope in seen[0]
    assert "[2] (Call, May 2026)" in seen[0] and "page 41" in seen[0] and "Acme Ltd. (ACME)" in seen[0]
    assert "Use ONLY the passages" in seen[0]


def test_a_member_whose_quote_is_invented_is_not_grounded():
    v = I.judge_company(CYBER, _ev(passages=PASSAGES), runner=lambda p: _answer(quote="Cyber is 80% of our revenue today"))
    assert v["membership"] == "core segment" and v["grounded"] is False and v["evidence"] == []
    row = I.decide(_ev(), I.mechanical(_ev()), v, None, True)
    assert row["tier"] == "unverified" and "none of its quotes" in row["set_aside"]


def test_not_a_member_needs_no_quote():
    v = I.judge_company(CYBER, _ev(passages=PASSAGES), runner=lambda p: _answer("not a member", quote=""))
    assert v["grounded"] and I.decide(_ev(), I.mechanical(_ev()), v, None, True)["tier"] == "not a member"


def test_a_bad_answer_is_asked_once_more_then_reported():
    calls = []

    def flaky(prompt):
        calls.append(prompt)
        return "I think it is a member." if len(calls) == 1 else _answer()
    v = I.judge_company(CYBER, _ev(passages=PASSAGES), runner=flaky)
    assert v["status"] == "judged" and len(calls) == 2 and "not valid JSON" in calls[1]
    v = I.judge_company(CYBER, _ev(passages=PASSAGES), runner=lambda p: "no json at all")
    assert v["status"].startswith("judge failed") and "membership" not in v
    v = I.judge_company(CYBER, _ev(passages=PASSAGES), runner=lambda p: _answer("definitely maybe"))
    assert v["status"].startswith("judge failed: unknown membership")


def test_no_passages_means_no_question():
    v = I.judge_company(CYBER, _ev(), runner=lambda p: pytest.fail("nothing to read, nothing to ask"))
    assert v["membership"] == "not a member" and v["status"] == "no passages"


def test_a_failed_judge_falls_back_to_the_mechanical_placement_and_says_so():
    ev = _ev(overview=1, roles={"calls": {"sells": 4}})
    row = I.decide(ev, I.mechanical(ev), {"status": "judge failed: timeout"}, None, True)
    assert row["basis"] == "mechanical" and row["tier"] == "likely member (mechanical)"
    assert "judge failed: timeout" in row["why"]


def test_knowledge_names_but_documents_decide():
    ev = _ev()
    known = {"what": "Sells antivirus.", "confidence": "high"}
    not_member = {"status": "judged", "membership": "not a member", "grounded": True, "evidence": []}
    assert I.decide(ev, I.mechanical(ev), not_member, known, True)["tier"] == "not a member", \
        "documents on file that show no selling outrank the model's memory"
    bare = _ev(docs={"name": 1, "filings": 3})
    row = I.decide(bare, I.mechanical(bare), not_member, known, False)
    assert row["tier"] == "known, unconfirmed" and row["basis"] == "knowledge" and row["what_it_sells"] == "Sells antivirus."
    row = I.decide(bare, I.mechanical(bare), None, known, False)
    assert row["tier"] == "known, unconfirmed"
    assert I.decide(bare, I.mechanical(bare), None, None, False)["tier"] == "not a member"


def test_knowledge_sweep_drops_invented_symbols_and_reports_failure():
    uni = {s: {"company": s.title(), "industry": ""} for s in ("AAA", "BBB", "CCC")}
    reply = json.dumps({"members": [{"symbol": "aaa", "what": "x", "confidence": "high"},
                                    {"symbol": "ZZZ", "what": "invented", "confidence": "high"}, "junk"]})
    k = I.knowledge_sweep(CYBER, uni, runner=lambda p: reply)
    assert k["status"] == "ok" and list(k["named"]) == ["AAA"]
    k = I.knowledge_sweep(CYBER, uni, runner=lambda p: "sorry")
    assert k["named"] == {} and k["status"].startswith("judge failed")
    assert I.knowledge_sweep(CYBER, uni, allow_ai=False)["status"] == "not assessed"


def test_knowledge_sweep_asks_in_chunks_and_never_credits_a_symbol_to_the_wrong_chunk():
    uni = {f"S{i:03d}": {"company": f"Co {i}", "industry": ""} for i in range(25)}
    prompts = []

    def runner(p):
        prompts.append(p)
        return json.dumps({"members": [{"symbol": "S000", "what": "x"}, {"symbol": "S024", "what": "y"}]})
    k = I.knowledge_sweep(CYBER, uni, runner=runner, chunk=10)
    assert len(prompts) == 3 and sorted(k["named"]) == ["S000", "S024"]


def _universe_runner(members=("SELLR",)):
    """Answers the three questions the skill asks, from the prompt's own text."""
    def runner(prompt):
        if "THE LIST" in prompt:
            return json.dumps({"members": [{"symbol": "GHOST", "what": "Sells antivirus.", "confidence": "high"}]})
        if "THE RECORDS" in prompt:
            return json.dumps({k: "Text." for k in ("headline", "strongest", "weakest", "exposure", "shared_patterns",
                                                    "shared_risks", "momentum", "events")} | {"watch": ["One."]})
        sym = re.search(r"COMPANY: .*\((\w+)\)", prompt).group(1)
        if sym in members:
            return _answer()
        return _answer("not a member", quote="")
    return runner


def test_identify_end_to_end_on_a_synthetic_universe(monkeypatch):
    evidence = {
        "SELLR": _ev("SELLR", "Seller Ltd.", overview=1, roles={"calls": {"sells": 5}}, passages=PASSAGES),
        "BANK": _ev("BANK", "Bank Ltd.", roles={"calls": {"sells": 3}}, passages=PASSAGES),
        "BOILER": _ev("BOILER", "Boiler Ltd.", roles={"annual_reports": {"sells": 9}}, passages=PASSAGES[2:]),
        "GHOST": _ev("GHOST", "Ghost Ltd.", docs={"name": 1, "filings": 2}),
        "QUIET": _ev("QUIET", "Quiet Ltd."),
    }
    monkeypatch.setattr(C, "universe", lambda: {s: {"company": e["company"], "industry": ""} for s, e in evidence.items()})
    res = I.identify(CYBER, evidence, runner=_universe_runner())
    tiers = {s: r["tier"] for s, r in res["rows"].items()}
    assert tiers == {"SELLR": "core segment", "BANK": "not a member", "BOILER": "not a member",
                     "GHOST": "known, unconfirmed", "QUIET": "not a member"}
    assert res["rows"]["BOILER"]["shortlisted"] is False and res["rows"]["BANK"]["shortlisted"] is True
    assert res["queue"] == 3 and res["judge_failed"] == []
    assert I.members(res) == ["SELLR", "GHOST"]
    assert I.members(res, include_unconfirmed=False) == ["SELLR"]
    assert sum(res["counts"].values()) == len(evidence)


def test_without_the_model_the_placement_is_mechanical_and_labelled(monkeypatch):
    evidence = {"SELLR": _ev("SELLR", overview=1, roles={"calls": {"sells": 5}}, passages=PASSAGES),
                "MAYBE": _ev("MAYBE", roles={"calls": {"sells": 2}}, passages=PASSAGES)}
    monkeypatch.setattr(C, "universe", lambda: {s: {"company": s, "industry": ""} for s in evidence})
    res = I.identify(CYBER, evidence, allow_ai=False)
    assert res["rows"]["SELLR"]["tier"] == "likely member (mechanical)"
    assert res["rows"]["MAYBE"]["tier"] == "possible member (mechanical)"
    assert all(r["basis"] == "mechanical" for r in res["rows"].values())
    assert res["judge"].startswith("not run") and res["judged"] == 0
    assert I.members(res) == ["SELLR"], "only a likely member is analysed without the model"


def test_the_judge_cache_answers_a_repeat_and_asks_again_when_the_passages_change():
    n = []

    def runner(p):
        n.append(1)
        return _answer()
    # a runner's answers are not cached (tests); the CLI path is — exercised through ask() directly
    J._cache()["k"] = {"stamp": "s1", "answer": {"membership": "offering"}}
    assert J.ask("k", "s1", "q", runner=runner, require=("membership",))["status"] == "cached" and not n
    assert J.ask("k", "s2", "q", runner=runner, require=("membership",))["status"] == "judged" and len(n) == 1
    assert J.ask("k", "s1", "q", allow_ai=False, require=("nope",))["status"] == "not assessed"


@pytest.mark.parametrize("out,want", [
    ('```json\n{"a": 1}\n```', {"a": 1}), ('Here you go: {"a": [1, 2,], }', {"a": [1, 2]}),
    ("no object", None), ('{"a": "x"} trailing prose', {"a": "x"})])
def test_parse_json_is_tolerant(out, want):
    assert J.parse_json(out) == want


# ------------------------------------------------ leads from beyond the stores

LISTED = {
    "QUICKHEAL": {"symbol": "QUICKHEAL", "company_name": "Quick Heal Technologies Limited", "exchange": "NSE"},
    "TAC": {"symbol": "TAC", "company_name": "TAC Infosec Limited", "exchange": "NSE-SME"},
    "TECHD": {"symbol": "TECHD", "company_name": "TechD Cybersecurity Limited", "exchange": "NSE-SME"},
    "526775": {"symbol": "526775", "company_name": "VALIANT COMMUNICATIONS LTD.", "exchange": "BSE"},
    "VALIANTLAB": {"symbol": "VALIANTLAB", "company_name": "Valiant Laboratories Limited", "exchange": "NSE"},
    "TATACOMM": {"symbol": "TATACOMM", "company_name": "Tata Communications Limited", "exchange": "NSE"},
    "TATAELXSI": {"symbol": "TATAELXSI", "company_name": "Tata Elxsi Limited", "exchange": "NSE"},
    "SECURITIES": {"symbol": "SECURITIES", "company_name": "Cyber Securities Broking Limited", "exchange": "BSE"},
    "GUARDS": {"symbol": "GUARDS", "company_name": "Security And Intelligence Services Limited", "exchange": "NSE"},
}


@pytest.fixture
def listed_world(tmp_path, monkeypatch):
    """A small listed universe, empty stores, an empty onboarding registry."""
    monkeypatch.setattr(D, "listed", lambda: dict(LISTED))
    monkeypatch.setattr(D, "registry", lambda: {})
    monkeypatch.setattr(D, "NOMINATED", tmp_path / "nominated")
    monkeypatch.setattr(D, "has_documents", lambda s: s in ("TATACOMM", "TATAELXSI"))
    monkeypatch.setattr(C, "universe", lambda: {
        "TATACOMM": {"company": "Tata Communications Ltd.", "industry": "Telecommunication"},
        "TATAELXSI": {"company": "Tata Elxsi Ltd.", "industry": "Information Technology"},
        "EMUDHRA": {"company": "EMUDHRA LIMITED", "industry": ""}})
    (tmp_path / "nominated").mkdir()
    return tmp_path


def test_a_name_is_compared_on_its_meaningful_words():
    assert D.name_key("Quick Heal Technologies Ltd.") == ("quick", "heal", "technologies")
    assert D.name_key("L&T Technology Services Limited") == ("l", "t", "technology", "services")
    assert D.name_key("The India Cements Co. Ltd") == ("cements",)


def test_a_put_forward_name_resolves_only_when_it_is_unambiguous():
    assert D.resolve_name("Quick Heal", LISTED) == ("QUICKHEAL", "")
    assert D.resolve_name("TAC Infosec Ltd", LISTED) == ("TAC", "")
    assert D.resolve_name("Valiant Communications", LISTED) == ("526775", ""), "a BSE-only company resolves to its code"
    sym, why = D.resolve_name("Valiant", LISTED)
    assert sym == "" and "several" in why and "526775" in why and "VALIANTLAB" in why
    assert D.resolve_name("Prama Tech", LISTED) == ("", "not found on the NSE or BSE lists")
    assert D.resolve_name("Ltd.", LISTED)[1] == "no name given"


def test_nominated_names_are_placed_on_the_exchange_lists_or_reported(listed_world):
    (listed_world / "nominated" / "cyber_security.csv").write_text(
        "symbol,name,source,note\n"
        "QUICKHEAL,Quick Heal,a chart,\n"
        ",TAC Infosec,a chart,\n"
        ",Prama Tech,a chart,\n"
        "NOSUCH,Made Up Ltd,a chart,\n"
        "EMUDHRA,eMudhra,a chart,\n")
    found, lost = D.nominated(CYBER)
    assert set(found) == {"QUICKHEAL", "TAC", "EMUDHRA"}, "a symbol in the stores counts even if it left the exchange lists"
    assert [(r["name"], r["why"]) for r in lost] == [
        ("Prama Tech", "not found on the NSE or BSE lists"), ("Made Up Ltd", "symbol NOSUCH is not on the NSE or BSE lists")]
    assert D.nominated(CAT.Category("Nothing here", {"strong": ["x"]}, "curated")) == ({}, [])


def test_a_company_whose_own_name_carries_the_category_is_a_lead():
    got = D.name_leads(CYBER, LISTED)
    assert set(got) == {"TAC", "TECHD"}, "'Infosec' and 'Cybersecurity' inside the name; brokers and guards are not"
    assert "SECURITIES" not in got and "GUARDS" not in got


def test_leads_carry_every_route_that_gave_them(listed_world):
    (listed_world / "nominated" / "cyber_security.csv").write_text(
        "symbol,name,source,note\nTAC,TAC Infosec,a chart,\n526775,Valiant Communications,a chart,\n,Prama Tech,a chart,\n")
    seen = []

    def model(prompt):
        seen.append(prompt)
        return json.dumps({"members": [{"symbol": "QUICKHEAL", "what": "Antivirus.", "confidence": "high"},
                                       {"symbol": "TAC", "what": "Vulnerability management."},
                                       {"symbol": "TATACOMM", "what": "Managed security."},
                                       {"symbol": "INVENTED", "what": "Nothing."}]})
    L = D.leads(CYBER, runner=model)
    rows = L["rows"]
    assert set(rows) == {"QUICKHEAL", "TAC", "TECHD", "526775", "TATACOMM"}, "an invented symbol is not a lead"
    assert rows["TAC"]["routes"] == ["name", "knowledge", "nominated"]
    assert rows["QUICKHEAL"]["routes"] == ["knowledge"] and rows["QUICKHEAL"]["note"] == "Antivirus."
    assert rows["526775"] == {"symbol": "526775", "company": "Valiant Communications Ltd.", "exchange": "BSE",
                              "routes": ["nominated"], "note": "a chart"}
    assert L["listed"] == len(LISTED) and [r["name"] for r in L["not_listed"]] == ["Prama Tech"]
    assert "QUICKHEAL | Quick Heal Technologies Limited | NSE" in seen[0], "the model is shown every listed name"
    assert "EMUDHRA | EMUDHRA LIMITED" in seen[0], "and every company in the stores"


def test_a_lead_stays_a_lead_in_later_runs(listed_world, monkeypatch):
    """The model's list of names varies from run to run; a company once
    fetched as a lead for this category is read again whoever names it."""
    monkeypatch.setattr(D, "registry", lambda: {
        "QUICKHEAL": {"symbol": "QUICKHEAL", "reason": "category lead: Cyber security"},
        "TATACOMM": {"symbol": "TATACOMM", "reason": "category lead: CDMO"},
        "TATAELXSI": {"symbol": "TATAELXSI", "reason": ""}})
    L = D.leads(CYBER, runner=lambda p: '{"members": []}')
    assert L["rows"]["QUICKHEAL"]["routes"] == ["earlier lead"]
    assert "TATACOMM" not in L["rows"] and "TATAELXSI" not in L["rows"], "another category's leads are not this one's"
    assert D.to_onboard(L["rows"])[0] == ["TAC", "TECHD"], "already fetched once: read again, not fetched again"


def test_without_the_model_the_name_and_the_nominations_still_give_leads(listed_world):
    (listed_world / "nominated" / "cyber_security.csv").write_text("symbol,name,source,note\nQUICKHEAL,Quick Heal,x,\n")
    L = D.leads(CYBER, allow_ai=False)
    assert set(L["rows"]) == {"TAC", "TECHD", "QUICKHEAL"} and L["knowledge"]["status"] == "not assessed"


def test_only_leads_with_nothing_on_file_are_fetched_and_only_once(listed_world, monkeypatch):
    rows = {"TAC": {"routes": ["name", "knowledge", "nominated"]}, "QUICKHEAL": {"routes": ["knowledge"]},
            "526775": {"routes": ["nominated"]}, "TATACOMM": {"routes": ["knowledge"]},
            "TECHD": {"routes": ["name", "knowledge"]}, "OLD": {"routes": ["knowledge"]}}
    monkeypatch.setattr(D, "registry", lambda: {"OLD": {"symbol": "OLD"}})
    now, later = D.to_onboard(rows)
    assert now == ["TAC", "TECHD", "526775", "QUICKHEAL"] and later == [], \
        "most routes first, then nominated; TATACOMM has documents; OLD was tried before"
    assert D.to_onboard(rows, limit=2) == (["TAC", "TECHD"], ["526775", "QUICKHEAL"])


def test_onboarding_is_the_stores_own_script_in_its_own_process(tmp_path, monkeypatch):
    assert D.onboard([], "x") == "nothing to onboard"
    script = tmp_path / "onboard_companies.py"
    script.write_text("import sys\nprint('[TAC] ok', file=sys.stderr)\nprint(' '.join(sys.argv[1:]))\n")
    monkeypatch.setattr(D, "ONBOARD", script)
    monkeypatch.setattr(D, "LISTED_DIR", tmp_path)
    said = []
    assert D.onboard(["TAC", "526775"], "category lead: Cyber security", note=said.append) == "ok"
    assert said[-1] == "[onboard] --only TAC,526775 --reason category lead: Cyber security"
    script.write_text("import sys\nprint('the exchange refused')\nsys.exit(3)\n")
    assert D.onboard(["TAC"], "x", note=lambda m: None) == "failed: the exchange refused"
    monkeypatch.setattr(D, "ONBOARD", tmp_path / "gone.py")
    assert D.onboard(["TAC"], "x").startswith("failed: ListedUniverse/onboard_companies.py is missing")


def test_a_lead_is_read_whatever_its_score_and_a_name_outside_the_stores_is_not(monkeypatch):
    evidence = {"SELLR": _ev("SELLR", "Seller Ltd.", overview=1, roles={"calls": {"sells": 5}}, passages=PASSAGES),
                "SMALL": _ev("SMALL", "Small Ltd.", roles={"annual_reports": {"sells": 2}}, passages=PASSAGES,
                             docs={"name": 1, "calls": 2, "annual_reports": 1}),
                "QUIET": _ev("QUIET", "Quiet Ltd.")}
    monkeypatch.setattr(C, "universe", lambda: {s: {"company": e["company"], "industry": ""} for s, e in evidence.items()})
    know = {"status": "ok", "named": {"SELLR": {"what": "x"}, "NOTINSTORES": {"what": "y"}}}
    res = I.identify(CYBER, evidence, runner=_universe_runner(members=("SELLR", "SMALL")), knowledge=know,
                     knowledge_runner=lambda p: pytest.fail("a knowledge sweep already made is not made again"),
                     leads={"SMALL"})
    assert res["rows"]["SMALL"]["tier"] == "core segment" and res["rows"]["SMALL"]["lead"] is True
    assert res["rows"]["SMALL"]["shortlisted"] and res["queue"] == 2
    assert "NOTINSTORES" not in res["rows"] and res["knowledge"] is know
    assert res["rows"]["QUIET"]["lead"] is False


def test_a_lead_described_in_other_words_is_still_read(monkeypatch):
    """Odyssey Technologies never writes 'cyber security': it sells PKI and
    digital-signature software. A lead like that is read on the
    supporting terms; a company nobody pointed to is not."""
    doc = {"store": "annual_reports", "label": "Annual Report 2026", "ref": "ar.txt",
           "text": "Our products are built on public key infrastructure and encryption; we sell digital signature "
                   "certificate solutions to banks and customers. " + "The year was steady. " * 30}
    monkeypatch.setattr(C, "documents", lambda sym: [dict(doc)] if sym in ("PKICO", "NOBODY") else [])
    monkeypatch.setattr(C, "filing_documents", lambda sym, rows: [])
    monkeypatch.setattr(C, "filings_by_symbol", lambda: {})
    loose = C.supporting_passages("PKICO", CYBER)
    assert len(loose) == 1 and loose[0]["supporting_only"] and "public key infrastructure" in loose[0]["text"]
    assert C.supporting_passages("EMPTY", CYBER) == []
    docs = {"name": 1, "annual_reports": 2}
    evidence = {"PKICO": _ev("PKICO", "Pki Co Ltd.", docs=docs), "NOBODY": _ev("NOBODY", "Nobody Ltd.", docs=docs),
                "SILENT": _ev("SILENT", "Silent Ltd.", docs=docs)}
    monkeypatch.setattr(C, "universe", lambda: {s: {"company": e["company"], "industry": ""} for s, e in evidence.items()})
    asked = []

    def model(prompt):
        asked.append(re.search(r"COMPANY: .*\((\w+)\)", prompt).group(1))
        return json.dumps({"membership": "pure play", "what_it_sells": "PKI software.", "share_of_business": "not stated",
                           "why": "It sells it.", "confidence": "high",
                           "evidence": [{"passage": 1, "quote": "we sell digital signature certificate solutions to banks"}]})
    know = {"status": "ok", "named": {"PKICO": {"what": "PKI."}, "SILENT": {"what": "Something."}}}
    res = I.identify(CYBER, evidence, runner=model, knowledge=know, leads={"PKICO"})
    assert asked == ["PKICO"], "NOBODY is no lead; SILENT is one but has nothing to read"
    assert res["rows"]["PKICO"]["tier"] == "pure play" and res["rows"]["PKICO"]["evidence"][0]["label"] == "Annual Report 2026"
    assert evidence["PKICO"]["passages"] and evidence["PKICO"]["passages"][0]["supporting_only"], \
        "what the model read is kept with the evidence, so the quote can be checked against it later"
    assert res["rows"]["NOBODY"]["tier"] == "not a member" and res["rows"]["NOBODY"]["shortlisted"] is False
    silent = res["rows"]["SILENT"]
    assert silent["tier"] == "not a member" and "none of its stored documents uses the category's terms" in silent["why"]


def test_two_lists_never_answer_for_each_other():
    uni = {"AAA": {"company": "A", "industry": ""}}
    J._cache()[f"{CYBER.slug}::knowledge::0"] = {"stamp": "other", "answer": {"members": []}}
    seen = []
    I.knowledge_sweep(CYBER, uni, runner=lambda p: seen.append(1) or '{"members": []}', key="knowledge-listed")
    I.knowledge_sweep(CYBER, uni, runner=lambda p: seen.append(1) or '{"members": []}')
    assert len(seen) == 2


def test_the_stores_universe_includes_the_onboarded_companies(tmp_path, monkeypatch):
    const = tmp_path / "c.csv"
    const.write_text("nse_symbol,company_name,industry,series,isin,source,mcap_rank\n"
                     "TCS,Tata Consultancy Services Ltd.,Information Technology,EQ,INE467B01029,both,6\n"
                     "EMUDHRA,EMUDHRA LIMITED,,EQ,,mcap1250,806\n")
    reg = tmp_path / "o.csv"
    reg.write_text("symbol,company_name,exchange,ticker\nTAC,TAC Infosec Limited,NSE-SME,TAC\n"
                   "526775,VALIANT COMMUNICATIONS LTD.,BSE,VALIANT\nEMUDHRA,eMudhra Limited,NSE,EMUDHRA\n")
    monkeypatch.setattr(C, "CONSTITUENTS", const)
    monkeypatch.setattr(C, "ONBOARDED", reg)
    uni = C.universe()
    assert list(uni) == ["TCS", "EMUDHRA", "TAC", "526775"]
    assert uni["TAC"]["source"] == "onboarded" and uni["TAC"]["exchange"] == "NSE-SME" and uni["TAC"]["onboarded"]
    assert uni["526775"]["company"] == "Valiant Communications Ltd." and uni["526775"]["ticker"] == "VALIANT"
    assert uni["EMUDHRA"]["source"] == "mcap1250" and uni["EMUDHRA"]["onboarded"], "a constituent stays a constituent"
    assert uni["TCS"]["exchange"] == "NSE" and "onboarded" not in uni["TCS"]
    monkeypatch.setattr(C, "ONBOARDED", tmp_path / "none.csv")
    assert list(C.universe()) == ["TCS", "EMUDHRA"]


def test_the_saved_sweep_is_reused_company_by_company(tmp_path, monkeypatch):
    world = {"AAA": "c1", "BBB": "c1"}
    monkeypatch.setattr(C, "universe", lambda: {s: {"company": s, "industry": ""} for s in world})
    monkeypatch.setattr(C, "fingerprints", lambda syms: {s: world[s] for s in syms})
    swept = []

    def sweep(cat, symbols=None, workers=4, progress=None):
        swept.append(sorted(symbols))
        return {s: {"symbol": s, "v": world[s]} for s in symbols}
    monkeypatch.setattr(C, "sweep", sweep)
    assert set(A.load_sweep(CYBER, tmp_path, None, False)) == {"AAA", "BBB"} and swept == [["AAA", "BBB"]]
    A.load_sweep(CYBER, tmp_path, None, False)
    assert len(swept) == 1, "nothing changed: nothing is read"
    world["BBB"] = "c2"                      # a new annual report arrived
    world["TAC"] = "c1"                      # a company was onboarded
    ev = A.load_sweep(CYBER, tmp_path, None, False)
    assert swept[-1] == ["BBB", "TAC"] and ev["BBB"]["v"] == "c2" and set(ev) == {"AAA", "BBB", "TAC"}
    assert set(A.load_sweep(CYBER, tmp_path, ["AAA"], False)) == {"AAA"} and len(swept) == 2, "a narrower run reads nothing new"
    A.load_sweep(CYBER, tmp_path, None, True)
    assert swept[-1] == ["AAA", "BBB", "TAC"], "--resweep reads everything again"
    other = CAT.Category("Cyber security", {"strong": ["cyber security", "new term"]}, "curated")
    A.load_sweep(other, tmp_path, None, False)
    assert swept[-1] == ["AAA", "BBB", "TAC"], "a changed definition invalidates the saved sweep"


def test_a_companys_fingerprint_follows_its_documents(tmp_path, monkeypatch):
    for name in ("CALLS", "REPORTS", "DECKS"):
        monkeypatch.setattr(C, name, tmp_path / name)
        (tmp_path / name).mkdir()
    monkeypatch.setattr(C, "overview_text", lambda s: "")
    a = C.fingerprint("TAC", 0)
    (tmp_path / "REPORTS" / "TAC").mkdir()
    (tmp_path / "REPORTS" / "TAC" / "Annual_Report_2026.txt").write_text("text")
    b = C.fingerprint("TAC", 0)
    c = C.fingerprint("TAC", 12)
    (tmp_path / "CALLS" / "TAC.pdf").write_bytes(b"%PDF")
    d = C.fingerprint("TAC", 12)
    assert len({a, b, c, d}) == 4 and C.fingerprint("TAC", 12) == d


def _discovery():
    return {"ran": True, "listed": 5088, "onboarded": ["TAC", "526775"], "deferred": ["LATER"], "onboard_status": "ok",
            "not_listed": [{"name": "Prama Tech", "why": "not found on the NSE or BSE lists"}],
            "rows": {
                "AAA": {"symbol": "AAA", "company": "Aaa Ltd.", "exchange": "NSE-SME", "routes": ["name", "knowledge"],
                        "in_stores": True, "tier": "pure play",
                        "onboarding": {"profit_loss": "ok: x", "concalls": "none: no_concalls_listed",
                                       "annual_reports": "ok: 1 report(s)", "presentations": "none listed",
                                       "filings": "ok: 12 filing(s)"}},
                "526775": {"symbol": "526775", "company": "Valiant Communications Ltd.", "exchange": "BSE",
                           "routes": ["nominated"], "in_stores": True, "tier": "not a member",
                           "onboarding": {"profit_loss": "none: no_screener_page", "concalls": "", "annual_reports": "",
                                          "presentations": "", "filings": "none: no NSE feed"}},
                "LATER": {"symbol": "LATER", "company": "Later Ltd.", "exchange": "BSE-SME", "routes": ["knowledge"],
                          "in_stores": False, "tier": "", "onboarding": {}},
                "BBB": {"symbol": "BBB", "company": "Bbb Ltd.", "exchange": "NSE", "routes": ["knowledge"],
                        "in_stores": True, "tier": "core segment", "onboarding": {}}}}


def test_the_report_shows_where_the_search_looked_and_what_became_of_each_lead(tmp_path):
    run = _run()
    run["identification"]["discovery"] = _discovery()
    run["facts"][0].update(exchange="NSE-SME", outside_constituents=True)
    md = R.render_report(run, tmp_path)
    assert "listed companies searched for leads: 5,088" in md
    assert "**Where the search looked.**" in md and "**4** leads" in md
    assert "**2** of them had nothing on file until they were fetched into the stores" in md and "(2 of them in this run)" in md
    sec = md[md.index("### Leads from beyond the stores (3)"):md.index("### The second route")]
    assert "| AAA — Aaa Ltd. | NSE Emerge (SME board) | its own name, the reading model's knowledge | " \
           "statements, annual reports, filings | pure play |" in sec
    assert "| 526775 — Valiant Communications Ltd. | BSE only | put forward | nothing found | not a member |" in sec
    assert "| LATER — Later Ltd. | BSE SME board | the reading model's knowledge | not fetched | not in the stores |" in sec
    assert "BBB — Bbb Ltd." not in sec, "a lead that was already in the stores is not 'beyond' them"
    assert "Leads not fetched in this run: LATER" in sec and "Prama Tech (not found on the NSE or BSE lists)" in sec
    assert "*Listing:* NSE Emerge (SME board) — outside the NiftyTotalMarket constituents" in md
    assert "onboard_companies.py" in md[md.index("## 6."):]
    assert not JARGON.search(md), JARGON.search(md)


def test_a_mechanical_run_says_how_many_it_placed_without_the_model(tmp_path):
    rows = {"AAA": _row("AAA", "likely member (mechanical)", basis="mechanical", evidence=[]),
            "MAYBE": _row("MAYBE", "possible member (mechanical)", basis="mechanical", evidence=[])}
    md = R.render_report(_run(rows=rows, records={"AAA": _record()}), tmp_path)
    assert "The reading model was not run for 2 of them: **1** is listed as a likely member" in md
    assert "**1** is left as possible" in md and "### Possible members the model did not read (1)" in md


def test_a_run_without_the_wider_search_says_nothing_of_it(tmp_path):
    md = R.render_report(_run(), tmp_path)
    assert "Where the search looked" not in md and "Leads from beyond the stores" not in md


def test_a_failed_fetch_is_reported(tmp_path):
    run = _run()
    run["identification"]["discovery"] = {**_discovery(), "onboard_status": "failed: timed out"}
    assert "*The fetch did not complete: failed: timed out.*" in R.render_report(run, tmp_path)


def test_a_bse_only_company_is_priced_under_its_bse_ticker(monkeypatch):
    seen = []

    def run(argv, **kw):
        seen.append(argv)
        return types.SimpleNamespace(returncode=0, stderr="", stdout=json.dumps(
            {"meta": {"fetched": 1}, "records": [{"symbol": "526775", "status": "ok"}]}))
    monkeypatch.setattr(B.subprocess, "run", run)
    out = B.darvas(["526775", "TAC"], fetch=True, tickers={"526775": "VALIANT.BO", "OTHER": "X.BO"})
    assert seen[0][seen[0].index("--tickers") + 1] == "526775=VALIANT.BO"
    assert out["companies"]["526775"]["status"] == "ok"
    B.darvas(["TAC"], fetch=False, tickers={"526775": "VALIANT.BO"})
    assert "--tickers" not in seen[1] and "--fetch" not in seen[1]


def test_stored_sibling_reports_are_written_only_where_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "QUALITY", tmp_path)
    monkeypatch.setattr(B, "MGMT_OUT", tmp_path / "m")
    monkeypatch.setattr(B, "SPIN_OUT", tmp_path / "s")
    (tmp_path / "TAC_analysis.md").write_text("already there")
    ran = []

    def run(argv, **kw):
        ran.append(Path(argv[1]).parts[-3])
        if "ComparisonSkill" in argv[1]:
            return types.SimpleNamespace(returncode=1, stderr="no one-year data", stdout="")
        Path(argv[-1]).write_text("report")
        return types.SimpleNamespace(returncode=0, stderr="", stdout="")
    monkeypatch.setattr(B.subprocess, "run", run)
    res = B.ensure_reports("TAC")
    assert ran == ["ComparisonSkill", "StockToIndexPriceEarningsRatio"], "the analyst's report was on file"
    assert res == {"comparison": "failed: no one-year data", "stock_to_index": "written"}
    assert (tmp_path / "TAC_analysis.md").read_text() == "already there"
    assert set(B.stored_reports("TAC")) == {"analysis", "stock_to_index"}

# ------------------------------------------------- highlights inside a category

CDMO = CAT.Category("CDMO", {
    "strong": ["CDMO", "custom synthesis"], "supporting": ["drug substance"],
    "in_scope": "Sells contract development and manufacturing.", "out_of_scope": "Makes only its own products.",
    "highlights": {"peptides": {"title": "Peptides", "terms": ["peptide", "GLP-1", "semaglutide"],
                                "about": "peptides made for customers"}}}, "curated")
PEP = ("Our CDMO business commissioned a dedicated peptide block with 2,000 litres of solid phase capacity and is "
       "supplying GLP-1 intermediates to two innovator customers. Revenue from peptides was Rs 120 crore.")


def test_a_category_can_single_out_sub_themes():
    assert list(CDMO.highlights) == ["peptides"] and CDMO.highlights["peptides"]["title"] == "Peptides"
    assert CDMO.highlights["peptides"]["rx"].findall("Peptides, GLP 1 and Semaglutide; glp1; polypeptide") == \
        ["Peptides", "GLP 1", "Semaglutide", "glp1"], "whole words, the same spellings rule as the category's own terms"
    plain = CAT.Category("CDMO", {"strong": ["CDMO", "custom synthesis"], "supporting": ["drug substance"],
                                  "in_scope": "Sells contract development and manufacturing.",
                                  "out_of_scope": "Makes only its own products."}, "curated")
    assert plain.stamp() == CDMO.stamp(), "a highlight does not change what the category IS — placements stay cached"
    assert plain.highlight_stamp() == "" and CDMO.highlight_stamp() and CYBER.highlights == {}
    again = CAT.Category(CDMO.name, CDMO.as_dict(), "curated", key=CDMO.slug)
    assert again.highlights["peptides"]["terms"] == ["peptide", "GLP-1", "semaglutide"]
    assert again.highlight_stamp() == CDMO.highlight_stamp(), "survives the trip to a worker process"
    real = CAT.load("CDMO")
    assert real.source == "curated" and "peptides" in real.highlights and CAT.load("crams").slug == "cdmo"


def test_the_sweep_gathers_each_highlight_separately(monkeypatch):
    _fake_docs(monkeypatch,
               [{"store": "calls", "label": "Call, May 2026", "ref": "c.pdf", "text": PEP},
                {"store": "calls", "label": "Call, Feb 2026", "ref": "c.pdf", "text": "Our CDMO pipeline grew."},
                {"store": "annual_reports", "label": "Annual Report 2026", "ref": "a.txt",
                 "text": "Peptide therapies are a growing global market. " + "Filler. " * 80}])
    ev = C.sweep_company("ACME", {"company": "Acme Ltd.", "industry": "Healthcare"}, CDMO)
    h = ev["highlights"]["peptides"]
    assert h["hits"] == {"calls": 3, "annual_reports": 1}
    assert [p["store"] for p in h["passages"]] == ["calls", "annual_reports"], "the stores that describe the business first"
    assert "dedicated peptide block" in h["passages"][0]["text"]
    assert ev["strong"]["calls"] == 2, "the category's own counts are untouched by the highlight"
    assert "highlights" not in C.sweep_company("ACME", {"company": "Acme Ltd.", "industry": ""}, CYBER)


def _hev(passages=None, hits=None):
    ev = _ev("ACME", "Acme Ltd.")
    ev["highlights"] = {"peptides": {"hits": hits if hits is not None else {"calls": 3},
                                     "passages": passages if passages is not None else [_p("calls", PEP, label="Call, May 2026")]}}
    return ev


def _focus(focus="significant", quote="commissioned a dedicated peptide block with 2,000 litres of solid phase capacity", **kw):
    return json.dumps({"focus": focus, "what": "Peptide intermediates for innovators.", "made_for": "customers",
                       "scale": "2,000 litres; Rs 120 crore", "evidence": [{"passage": 1, "quote": quote}] if quote else [],
                       **kw})


def test_a_highlight_focus_stands_on_a_quote():
    seen = []
    r = I.judge_highlight(CDMO, "peptides", _hev(), runner=lambda p: seen.append(p) or _focus())
    assert r["focus"] == "significant" and r["basis"] == "judge" and r["hits"] == 3 and r["made_for"] == "customers"
    assert r["scale"] == "2,000 litres; Rs 120 crore" and r["evidence"][0]["label"] == "Call, May 2026"
    assert "peptides made for customers" in seen[0] and "Acme Ltd. (ACME)" in seen[0] and "[1] (Call, May 2026)" in seen[0]
    r = I.judge_highlight(CDMO, "peptides", _hev(), runner=lambda p: _focus("core", quote="Peptides are 90% of our revenue"))
    assert r["focus"] == "unverified" and r["evidence"] == [], "a focus claimed on an invented quote is not shown as a focus"
    r = I.judge_highlight(CDMO, "peptides", _hev(), runner=lambda p: _focus("none", quote=""))
    assert r["focus"] == "none" and r["hits"] == 3


def test_a_highlight_nobody_mentions_is_never_asked_about():
    r = I.judge_highlight(CDMO, "peptides", _hev(passages=[], hits={}), runner=lambda p: pytest.fail("nothing to read"))
    assert r["focus"] == "none" and r["basis"] == "no mention" and r["hits"] == 0
    r = I.judge_highlight(CDMO, "peptides", _ev(), runner=lambda p: pytest.fail("no highlight evidence at all"))
    assert r["focus"] == "none"


def test_without_the_model_a_highlight_is_only_marked_as_mentioned():
    r = I.judge_highlight(CDMO, "peptides", _hev(), allow_ai=False)
    assert r == {"focus": "mentioned", "hits": 3, "basis": "mechanical", "what": "", "scale": "not stated",
                 "evidence": [], "made_for": ""}
    assert I.judge_highlight(CDMO, "peptides", _hev(), runner=lambda p: "no json")["basis"].startswith("judge failed")
    assert I.judge_highlight(CDMO, "peptides", _hev(), runner=lambda p: _focus("huge"))["focus"] == "mentioned"


def test_only_members_are_read_for_a_highlight(monkeypatch):
    cdmo_passages = [_p("calls", "Our CDMO business won three innovator customer programmes; custom synthesis revenue grew.",
                        label="Call, May 2026")]
    member = _ev("MAKER", "Maker Ltd.", overview=1, roles={"calls": {"sells": 5}}, passages=cdmo_passages)
    member["highlights"] = _hev()["highlights"]
    buyer = _ev("BUYER", "Buyer Ltd.", roles={"calls": {"sells": 5}}, passages=cdmo_passages)
    buyer["highlights"] = _hev()["highlights"]
    evidence = {"MAKER": member, "BUYER": buyer}
    monkeypatch.setattr(C, "universe", lambda: {s: {"company": e["company"], "industry": ""} for s, e in evidence.items()})
    asked = []

    def model(prompt):
        if "THE LIST" in prompt:
            return '{"members": []}'
        if "SUB-THEME" in prompt:
            asked.append(re.search(r"COMPANY: .*\((\w+)\)", prompt).group(1))
            return _focus("core")
        sym = re.search(r"COMPANY: .*\((\w+)\)", prompt).group(1)
        return json.dumps({"membership": "pure play" if sym == "MAKER" else "not a member", "what_it_sells": "CDMO.",
                           "share_of_business": "not stated", "why": "x", "confidence": "high",
                           "evidence": [{"passage": 1, "quote": "Our CDMO business won three innovator customer programmes"}]
                           if sym == "MAKER" else []})
    res = I.identify(CDMO, evidence, runner=model)
    assert asked == ["MAKER"], "a company that is not in the category is not read for a theme inside it"
    assert res["rows"]["MAKER"]["highlights"]["peptides"]["focus"] == "core"
    assert "highlights" not in res["rows"]["BUYER"]
    plain = I.identify(CYBER, {"SELLR": _ev("SELLR", overview=1, roles={"calls": {"sells": 5}}, passages=PASSAGES)},
                       runner=_universe_runner())
    assert "highlights" not in plain["rows"]["SELLR"]


def _highlight_run():
    def mark(focus, **kw):
        return {"peptides": {"focus": focus, "hits": 4, "basis": "judge", "made_for": "customers",
                             "what": "Peptide APIs for innovators.", "scale": "2,000 litres of capacity",
                             "evidence": [{"quote": "a dedicated peptide block", "store": "calls", "label": "Call, May 2026",
                                           "ref": "ConferenceCalls/NiftyTotalMarket/X.pdf", "page": None}], **kw}}
    rows = {"AAA": _row("AAA", "pure play", highlights=mark("significant")),
            "BBB": _row("BBB", highlights=mark("core")),
            "CCC": _row("CCC", "offering", highlights=mark("emerging", made_for="its own products")),
            "DDD": _row("DDD", "offering", highlights=mark("none", what="", evidence=[])),
            "EEE": _row("EEE", "offering", highlights={"peptides": {"focus": "none", "hits": 0, "evidence": []}}),
            "FFF": _row("FFF", "offering", highlights=mark("unverified", evidence=[]))}
    run = _run(rows=rows, records={"AAA": _record(71, 60), "BBB": _record(52, 58), "CCC": _record(40, 41),
                                   "DDD": _record(60, 60), "EEE": _record(30, 30), "FFF": _record(35, 35)})
    run["category"] = CDMO.as_dict()
    return run


def test_the_report_singles_out_the_members_focused_on_a_highlight(tmp_path):
    run = _highlight_run()
    md = R.render_report(run, tmp_path)
    sec = md[md.index("### In focus — Peptides"):md.index("**Every member, every skill, one line each.**")]
    assert "**3 of the 6 members are focused on peptides:** **1** core" in sec and "**1** significant" in sec and "**1** emerging" in sec
    order = re.findall(r"^\| \*\*(\w+)\*\* ", sec, re.M)
    assert order == ["BBB", "AAA", "CCC"], "core first, then significant, then emerging"
    assert "For 1 of them it is for their own products rather than for customers (CCC)" in sec
    assert "| core | customers | 52 | Peptide APIs for innovators. | 2,000 litres of capacity | \"a dedicated peptide block\"" in sec
    assert "its own products" in sec
    assert "*Mention it only in passing (1): DDD.*" in sec and "*Never mention it in any stored document (1): EEE.*" in sec
    assert "*Not settled (1): FFF (the model's quotes could not be found).*" in sec
    glance = md[md.index("**Every member, every skill, one line each.**"):md.index("### The read across")]
    assert "| Company | Place in the category | Peptides | Long-term rating /100 |" in glance
    assert "| **BBB** Bbb Ltd. | core segment | core |" in glance and "| **EEE** Eee Ltd. | offering | — |" in glance
    assert "**Peptides: core focus.** Peptide APIs for innovators." in md[md.index("## 4."):md.index("## 5.")]
    assert not JARGON.search(md), JARGON.search(md)
    page = R.render_company(run["facts"][0], run, tmp_path)
    assert "**Peptides: significant focus.**" in page and "\"a dedicated peptide block\"" in page


def test_a_category_without_highlights_has_no_highlight_column(tmp_path):
    md = R.render_report(_run(), tmp_path)
    assert "In focus —" not in md
    assert "| Company | Place in the category | Long-term rating /100 |" in md


def test_a_highlight_no_member_focuses_on_says_so(tmp_path):
    run = _highlight_run()
    for f in run["facts"]:
        f["highlights"]["peptides"]["focus"] = "none"
    md = R.render_report(run, tmp_path)
    assert "No member's documents show peptides as more than an incidental mention." in md


def test_the_members_file_carries_the_focus(tmp_path):
    run = _highlight_run()
    R.write_all(run, {}, tmp_path)
    rows = {r["symbol"]: r for r in csv.DictReader(open(tmp_path / "_members.csv"))}
    assert rows["BBB"]["focus_peptides"] == "core" and rows["BBB"]["focus_peptides_scale"] == "2,000 litres of capacity"
    assert rows["EEE"]["focus_peptides"] == "none"
    latest = json.loads((tmp_path / "category_latest.json").read_text())
    assert latest["category"]["highlights"]["peptides"]["title"] == "Peptides"
    assert [f["highlights"]["peptides"]["focus"] for f in latest["facts"]][:2] == ["significant", "core"]
    assert '"in_focus": {"peptides": {"focus": "core"' in R.synth_rows(run["facts"])


def test_the_saved_sweep_knows_which_highlights_it_was_made_for(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "universe", lambda: {"AAA": {"company": "A", "industry": ""}})
    monkeypatch.setattr(C, "fingerprints", lambda syms: {s: "x" for s in syms})
    n = []
    monkeypatch.setattr(C, "sweep", lambda cat, symbols=None, workers=4, progress=None: n.append(1) or
                        {s: {"symbol": s} for s in symbols})
    A.load_sweep(CDMO, tmp_path, None, False)
    A.load_sweep(CDMO, tmp_path, None, False)
    assert len(n) == 1
    other = CAT.Category("CDMO", {"strong": ["CDMO", "custom synthesis"], "supporting": ["drug substance"],
                                  "in_scope": "Sells contract development and manufacturing.",
                                  "out_of_scope": "Makes only its own products.",
                                  "highlights": {"biologics": {"terms": ["biologic"]}}}, "curated")
    A.load_sweep(other, tmp_path, None, False)
    assert len(n) == 2, "a new highlight needs the documents read again for it"

# --------------------------------------------------------------- the report

def _analyst(score=63, grade="Decent"):
    return {"status": "ok", "statuses": {"business": "with_calls"},
            "rating": {"score": score, "grade": grade, "stars": 3, "derivation": f"Overall = {score} out of 100.",
                       "pillars": {"quality": {"points": 60, "derivation": "q why"},
                                   "patterns": {"points": 40, "derivation": "p why"},
                                   "safety": {"points": 80, "derivation": "s why"},
                                   "ext:StockToIndexPriceEarningsRatio": {"points": 55, "derivation": "i why",
                                                                          "verdict": "GAINED on the index"}}},
            "business": {"coverage": 0.9, "params": {"ROC.headline": {"score": 2, "rationale": "High returns.", "module": "ROC"},
                                                     "MOAT.x": {"score": -2, "rationale": "Thin moat.", "module": "MOAT"}}},
            "patterns": {"core_gate": {"status": "PASS", "checks": [{"explanation": "Cash every year."}]},
                         "verdicts": [{"name": "Recurring Revenue", "verdict": "STRONG FIT", "derivation": "calls and numbers agree"},
                                      {"name": "Toll Roads", "verdict": "NO FIT", "derivation": "nothing"}]},
            "risks": {"fragility": {"status": "SOUND", "derivation": "nothing flagged"},
                      "verdicts": [{"name": "Technological Innovation", "verdict": "ELEVATED", "derivation": "exposed",
                                    "qual": {"rationale": "AI may replace it.", "quote": "we are re-platforming"}},
                                   {"name": "Fashion Risk", "verdict": "LOW", "derivation": "mitigated"}]}}


def _comparison(score=63, recent=70):
    return {"status": "ok",
            "rating": {"full": {"score": score, "grade": "Decent"}, "recent": {"score": recent, "grade": "Strong"},
                       "delta": recent - score, "direction": "improved" if recent > score else "declined",
                       "derivation": f"Long-term view: {score}/100. Last one year: {recent}/100."},
            "numbers": [{"measure": "Sales (₹ crore)", "long_avg": "900", "prior": "1,000", "latest": "1,200",
                         "change": "▲ 20% vs the year before"},
                        {"measure": "Operating margin (%)", "long_avg": "18", "prior": "17", "latest": "19", "change": "▲"},
                        {"measure": "Return on capital employed (%)", "long_avg": "22", "prior": "20", "latest": "24", "change": "▲"},
                        {"measure": "Cash conversion cycle (days; negative = customers pay first)", "long_avg": "60",
                         "prior": "62", "latest": "55", "change": "▼"}],
            "pillars": [{"pillar": "Business quality", "full": 60, "recent": 70, "delta": 10}],
            "business": {"areas": [{"area": "Growth", "full": 1.0, "full_word": "Good", "recent": 1.5, "recent_word": "Good",
                                    "delta": 0.5}],
                         "overall": "Of the 34 checks, 3 improved.",
                         "improved": [{"check": "Profit margin", "full_word": "Neutral", "recent_word": "Good",
                                       "explanation": "Now: better."}], "regressed": []},
            "patterns": {"overall": "1 strengthened."}, "risks": {"overall": "0 eased."},
            "relative": {"full_verdict": "GAINED on the index", "recent_verdict": "LAGGED the index",
                         "windows": [{"measure": "PAT ratio", "window": 5, "pct": 31.4, "word": "gained"}]}}


def _darvas(fq=False):
    return {"status": "ok", "symbol": "X", "bars_source": "the DarvasSkill's stored archive (2026-10-03)", "to": "2026-10-01",
            "last_close": 512.5, "price_change_pct": 18.2, "off_high_pct": -6.5, "fully_qualifies": fq,
            "volume": {"volume_multiple": 2.1 if fq else 0.8, "price_change_pct": 3.0, "qualifies": fq, "partial_week": False},
            "month_gate": {"month_vs_year_multiple": 1.7 if fq else 0.9, "qualifies": fq},
            "ladder_gate": {"qualifies": fq, "why": "the last 3 boxes step upward"}, "boxes": [{}, {}, {}],
            "box_state": "BREAKOUT" if fq else "IN_BOX",
            "recommendation": {"action": "BUY" if fq else "WATCH", "box_top": 520.0, "box_bottom": 480.0, "stop_loss": 456.0,
                               "buy_above": None if fq else 520.0},
            "monthly_trend": {"verdict": "BUILDING"}, "earnings_power": {"verdict": "RISING", "why": "EBITDA +20%"},
            "new_age": {"new_age": "yes", "theme": "cyber security"},
            "latest_run": {"pick": None, "ledger": None, "ladder_watch": None, "events": []}}


def _record(score=63, recent=70, fq=False, mgmt=None, spin=None):
    return {"analyst": _analyst(score), "comparison": _comparison(score, recent), "darvas": _darvas(fq),
            "management_change": mgmt or {"covered": True, "seat_changes": [], "ownership": [], "history": []},
            "spin_off": spin or {"situations": [], "call_mentions": [], "offerings": []},
            "reports": {}, "market": {"mcap_cr": 12345.0, "pe": 31.2}, "extensions": {}}


def _row(sym, tier="core segment", **kw):
    base = {"symbol": sym, "company": f"{sym.title()} Ltd.", "industry": "Information Technology", "tier": tier,
            "basis": "judge", "what_it_sells": "Managed security services for banks.", "share_of_business": "about 12% of revenue",
            "why": "A named practice with its own head.", "confidence": "high", "score": 30.0, "score_derivation": "x",
            "strong_hits": 12, "named_by_model": False, "model_note": "", "shortlisted": True, "set_aside": "",
            "documents": {"name": 1, "overview": 1, "calls": 8, "presentations": 0, "annual_reports": 2, "filings": 40},
            "strong": {s: 1 for s in C.STORES},
            "evidence": [{"quote": "Our cyber security practice won three large deals", "store": "calls",
                          "label": "Call, May 2026", "ref": "ConferenceCalls/NiftyTotalMarket/X.pdf", "page": None}]}
    return {**base, **kw}


def _run(rows=None, records=None, synthesis=None):
    rows = rows or {"AAA": _row("AAA", "pure play"), "BBB": _row("BBB"),
                    "EDGE": _row("EDGE", "peripheral", why="One order only."),
                    "BANK": _row("BANK", "not a member", why="It protects itself.", evidence=[], what_it_sells=""),
                    "MENT": _row("MENT", "not a member", basis="mechanical", shortlisted=False, why="not read", evidence=[]),
                    "NODOC": _row("NODOC", "not a member", basis="mechanical", shortlisted=False, strong_hits=0,
                                  documents={"name": 1, "filings": 2}, evidence=[])}
    if records is None:
        records = {"AAA": _record(71, 60, fq=True), "BBB": _record(52, 58)}
    counts = {}
    for r in rows.values():
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    ident = {"rows": rows, "counts": counts, "queue": 4, "judged": 4, "judge_failed": [], "judge": "claude-test",
             "knowledge": {"status": "ok", "named": {"AAA": {"what": "x"}, "BANK": {"what": "y"}}}}
    uni = {s: {"mcap_rank": i} for i, s in enumerate(rows, 1)}
    fs = [R.facts(s, rows[s], records[s], uni) for s in records]
    return {"meta": {"run_date": "2026-12-11", "universe": 1253, "filings_from": "2024-03-31",
                     "stores": {s: {"documents": 10, "companies": 5} for s in C.STORES}},
            "category": CYBER.as_dict(), "identification": ident, "facts": fs, "synthesis": synthesis or {"status": "omitted: test"},
            "skills": {"coverage": B.coverage(),
                       "meta": {"mode": "with the reading model", "extensions": [],
                                "darvas": {"fetched": 0, "fetch_failed": [], "latest_run": "2026-10-03"},
                                "management_change": {"status": "latest universe run", "run_date": "2026-11-26",
                                                      "window_from": "2025-11-26", "window_to": "2026-11-26"},
                                "spin_off": {"status": "latest universe run", "run_date": "2026-11-24",
                                             "window_from": "2024-06-13", "window_to": "2026-11-15"}}}}


# code leaking into prose: a bare None/True/False where a value should be (after ':', '=', '|', '(' or ','),
# not the English words ("True pure plays are a minority")
JARGON = re.compile(r"\bnan\b|\bNaN\b|Traceback|\{'|\['|<function|dict_keys|"
                    r"(?:^|[:=|(\[,—–-])\s*(?:None|True|False)\b(?!\s+[a-z])", re.M)


def test_facts_flatten_every_skill():
    f = R.facts("AAA", _row("AAA"), _record(71, 60, fq=True), {"AAA": {"mcap_rank": 5}})
    assert (f["score"], f["grade"], f["quality"], f["fit"], f["safety"], f["index_pts"]) == (71, "Decent", 60, 40, 80, 55)
    assert (f["recent_score"], f["delta"], f["direction"]) == (60, -11, "declined")
    assert f["strong"] == ["Recurring Revenue"] and f["elevated"] == ["Technological Innovation"] and f["fragility"] == "SOUND"
    assert f["numbers"]["Sales"]["latest"] == "1,200" and f["numbers"]["Cash conversion cycle"]["latest"] == "55"
    assert f["darvas"]["signal"].startswith("BUY — all three gates") and f["darvas"]["position"] == "above its box"
    assert f["mgmt"]["summary"] == "nothing in the window" and f["spin"]["summary"] == "nothing on file"
    assert f["mcap_cr"] == 12345.0 and f["mcap_rank"] == 5


def test_a_darvas_signal_needs_all_three_gates():
    d = R._darvas_facts(_darvas(fq=False))
    assert d["signal"] == "no signal (0 of 3 gates)"
    assert d["gates_failed"] == ["weekly volume", "month-vs-year volume", "rising ladder"]
    assert R._darvas_facts(_darvas(fq=True))["gates_failed"] == []
    assert d["action"] == "WATCH" and d["buy_above"] == 520.0
    assert R._darvas_facts({"status": "too few daily bars to read"}) == {"status": "too few daily bars to read"}
    assert R._darvas_facts({})["status"] == "not read"


def test_management_and_spin_summaries_name_what_happened():
    m = R._mgmt_facts({"covered": True, "seat_changes": [
        {"group": "CEO/MD", "seat": "MD & CEO", "outgoing": "A", "incoming": "B", "status": "effective"},
        {"group": "CFO", "seat": "CFO", "outgoing": "C", "incoming": "D", "status": "effective"}],
        "ownership": [{"verdict": "none"}, {"verdict": "change_of_control", "status": "in progress"}], "history": []})
    assert m["summary"] == "MD & CEO: A → B (effective); 1 CFO change; change of control (in progress)"
    assert R._mgmt_facts({"covered": False})["summary"] == "outside the skill's universe"
    s = R._spin_facts({"situations": [{"kind": "demerger", "confidence": "confirmed", "stage": "exchange_noc"},
                                      {"kind": "merger", "confidence": "other", "stage": "announced"}],
                       "call_mentions": [{"tone": "forward"}, {"tone": "backward"}], "offerings": []})
    assert s["summary"] == "demerger — confirmed, exchange noc; 1 other scheme or capital filing"
    assert len(s["forward_mentions"]) == 1 and len(s["spin"]) == 1 and len(s["other"]) == 1
    only_other = R._spin_facts({"situations": [{"kind": "merger", "confidence": "other"}] * 2, "call_mentions": [{"tone": "forward"}]})
    assert only_other["summary"] == "no spin-off; 2 other scheme or capital filings; 1 forward-looking mention on the calls"
    assert R._spin_facts({})["summary"] == "nothing on file"


def test_the_report_has_every_section_in_order_and_no_jargon(tmp_path):
    md = R.render_report(_run(), tmp_path)
    heads = [h for h in re.findall(r"^## (.+)$", md, re.M)]
    assert [h[:2] for h in heads] == ["1.", "2.", "3.", "4.", "5.", "6."]
    subs = re.findall(r"^### (3\.\d+)", md, re.M)
    assert subs == [f"3.{i}" for i in range(1, 11)], "one table per sibling skill"
    assert not JARGON.search(md), JARGON.search(md)
    for word in ("AnalystSkill", "ComparisonSkill", "BusinessAnalysis", "MultibaggerPattern", "QualityRisks",
                 "StockToIndexPriceEarningsRatio", "DarvasSkill", "ManagementChangeSkill", "SpinOffSkill",
                 "RecentAnalystSkill"):
        assert word in md, f"{word} is not accounted for in the report"
    assert md.index("AAA") < md.index("BBB")
    assert "Our cyber security practice won three large deals" in md
    assert "One order only." in md and "It protects itself." in md and "MENT" in md and "NODOC" in md


def test_the_report_tables_are_well_formed(tmp_path):
    md = R.render_report(_run(), tmp_path)
    block: list[str] = []
    for line in md.splitlines() + [""]:
        if line.startswith("|"):
            block.append(line)
            continue
        if block:
            widths = {len(re.findall(r"(?<!\\)\|", row)) for row in block}
            assert len(widths) == 1, f"ragged table: {block[0]}"
            assert re.fullmatch(r"\|(\s*:?-+:?\s*\|)+", block[1].replace(" ", "")), block[1]
            block = []


def test_the_two_ratings_cannot_be_read_backwards(tmp_path):
    """AAA: long-term 71, latest year 60 — weaker now. BBB: long-term 52,
    latest year 58 — stronger now. Beside two rating columns the words
    'improved' and 'declined' were read the other way round."""
    run = _run()
    md = R.render_report(run, tmp_path)
    glance = md[md.index("**Every member, every skill, one line each.**"):md.index("### The read across")]
    assert "| Long-term rating /100 | Latest-year rating /100 | Latest year vs long-term |" in glance
    assert "| 71 — Decent | 60 — Strong | weaker now (-11) |" in glance
    assert "| 52 — Decent | 58 — Strong | stronger now (+6) |" in glance
    assert "Latest year ABOVE long-term means the business looks stronger now" in glance
    sec = md[md.index("### 3.2"):md.index("### 3.3")]
    assert "| AAA | 71 | 60 | -11 | weaker now |" in sec and "| BBB | 52 | 58 | +6 | stronger now |" in sec
    assert "Stronger now than their long-term record: BBB. Weaker now: AAA." in sec
    for word in ("| improved |", "| declined |", "Last year"):
        assert word not in glance and word not in sec, word
    assert R.now_word({"delta": 1, "direction": "held steady"}) == "in line (+1)" and R.now_word({"delta": None}) == "—"
    R.write_all(run, {}, tmp_path)
    rows = {r["symbol"]: r for r in csv.DictReader(open(tmp_path / "_members.csv"))}
    assert (rows["AAA"]["long_term_rating"], rows["AAA"]["latest_year_rating"], rows["AAA"]["latest_minus_long_term"],
            rows["AAA"]["latest_year_vs_long_term"]) == ("71", "60", "-11", "weaker now")
    assert rows["BBB"]["latest_year_vs_long_term"] == "stronger now"


def test_rated_members_are_ranked_highest_first(tmp_path):
    md = R.render_report(_run(), tmp_path)
    sec = md[md.index("### 3.1"):md.index("### 3.2")]
    order = re.findall(r"^\| \d+ \| (\w+) \| (\d+) ", sec, re.M)
    assert order == [("AAA", "71"), ("BBB", "52")]
    assert "highest 71, median 61.5, lowest 52" in sec


def test_an_empty_category_says_so(tmp_path):
    rows = {"BANK": _row("BANK", "not a member", why="It protects itself.", evidence=[])}
    md = R.render_report(_run(rows=rows, records={}), tmp_path)
    assert "No company in the universe was identified as a member" in md
    assert "## 3." not in md and "## 5. Read and set aside" in md and not JARGON.search(md)


def test_an_unrated_member_is_shown_as_unrated_not_as_zero(tmp_path):
    rec = _record()
    rec["analyst"] = {"status": "no rating: too little stored data", "rating": {"score": None}}
    rec["comparison"] = {"status": "failed: boom"}
    rec["darvas"] = {"status": "too few daily bars to read"}
    run = _run(rows={"NEW": _row("NEW", "known, unconfirmed", basis="knowledge", evidence=[])}, records={"NEW": rec})
    md = R.render_report(run, tmp_path)
    assert "not rated" in md and "NEW: AnalystSkill no rating" in md and "NEW: ComparisonSkill failed: boom" in md
    assert "NEW: DarvasSkill too few daily bars" in md and not JARGON.search(md)
    assert "Named from general knowledge" in md


def test_company_file_carries_every_skill(tmp_path):
    run = _run()
    md = R.render_company(run["facts"][0], run, tmp_path)
    for word in ("In the category", "The rating: Decent — 71 out of 100", "The eleven patterns", "The eight risk channels",
                 "Then against now", "The numbers", "Against the Nifty 50", "The tape", "Management and ownership",
                 "Restructuring", "Weekly volume surge", "AI may replace it."):
        assert word in md, word
    assert not JARGON.search(md)


def test_synthesis_is_grounded_or_dropped():
    fs = _run()["facts"]
    good = {"headline": "**AAA** leads at 71/100.", "watch": ["Watch **BBB** at 52/100 and 58/100."]}
    assert R.grounded(good, fs) == (True, "")
    ok, why = R.grounded({"headline": "**TCS** is the best."}, fs)
    assert not ok and "TCS" in why
    ok, why = R.grounded({"headline": "**AAA** is rated 88/100."}, fs)
    assert not ok and "88/100" in why
    assert R.grounded({"headline": "**AAA** scores 60/100 on business quality and 80/100 on risk safety."}, fs)[0], \
        "a pillar's points are the records' own figure too"
    ok, _ = R.grounded({"headline": "**Strong** growth at **AAA**."}, fs)
    assert not ok, "only member symbols may be bold"


def test_synthesize_statuses():
    run = _run()
    cat, fs = run["category"], run["facts"]
    full = {k: "**AAA** at 71/100." for k in ("headline", "strongest", "weakest", "exposure", "shared_patterns",
                                             "shared_risks", "momentum", "events")} | {"watch": ["**BBB**"]}
    assert R.synthesize(cat, fs, runner=lambda p: json.dumps(full))["status"] == "ok"
    bad = dict(full, strongest="**INFY** at 99/100.")
    assert "could not be grounded" in R.synthesize(cat, fs, runner=lambda p: json.dumps(bad))["status"]
    assert "not run" in R.synthesize(cat, fs, allow_ai=False)["status"]
    assert "fewer than two" in R.synthesize(cat, fs[:1], runner=lambda p: pytest.fail("not asked"))["status"]
    assert "judge failed" in R.synthesize(cat, fs, runner=lambda p: "{}")["status"]


def test_the_synthesis_prompt_holds_only_the_records():
    rows = R.synth_rows(_run()["facts"])
    assert len(rows.splitlines()) == 2 and '"symbol": "AAA"' in rows and '"rating": "71/100 (Decent)"' in rows
    assert "all three gates" in rows


def test_a_grounded_synthesis_is_printed_and_an_omitted_one_is_explained(tmp_path):
    syn = {"status": "ok", **{k: f"{k} text" for k in ("headline", "strongest", "weakest", "exposure", "shared_patterns",
                                                       "shared_risks", "momentum", "events")}, "watch": ["w1", "w2"]}
    md = R.render_report(_run(synthesis=syn), tmp_path)
    assert "**headline text**" in md and "- w2" in md
    md = R.render_report(_run(synthesis={"status": "omitted: the reading model was not run"}), tmp_path)
    assert "No written summary: the reading model was not run" in md


def test_write_all_writes_every_file(tmp_path):
    run = _run()
    ev = {"AAA": {"passages": PASSAGES}, "BBB": {"passages": []}}
    res = R.write_all(run, ev, tmp_path)
    assert res["companies"] == 2
    for name in ("CATEGORY_REPORT.md", "_members.csv", "_screen.csv", "_evidence.csv", "category_latest.json",
                 "companies/AAA.md", "companies/BBB.md"):
        assert (tmp_path / name).exists(), name
    members = list(csv.DictReader(open(tmp_path / "_members.csv")))
    assert [m["symbol"] for m in members] == ["AAA", "BBB"] and members[0]["long_term_rating"] == "71"
    screen = list(csv.DictReader(open(tmp_path / "_screen.csv")))
    assert {r["symbol"] for r in screen} == {"AAA", "BBB", "EDGE", "BANK", "MENT"}, "every company with a mention, listed or not"
    assert len(list(csv.DictReader(open(tmp_path / "_evidence.csv")))) == 3
    latest = json.loads((tmp_path / "category_latest.json").read_text())
    assert latest["members"] == ["AAA", "BBB"] and latest["placements"]["EDGE"]["tier"] == "peripheral"
    # a stale company file from an earlier run does not survive
    (tmp_path / "companies" / "GONE.md").write_text("old")
    R.write_all(run, ev, tmp_path)
    assert not (tmp_path / "companies" / "GONE.md").exists()


def test_a_run_saved_before_a_field_existed_still_renders(tmp_path):
    run = _run()
    for f in run["facts"]:
        for k in ("highlights", "exchange", "outside_constituents"):
            f.pop(k, None)
    assert R.write_all(run, {}, tmp_path)["companies"] == 2
    assert "weaker now" in (tmp_path / "CATEGORY_REPORT.md").read_text()


def test_links_are_relative_to_where_the_file_sits(tmp_path):
    out = C.INDIA / "Analysis" / "NiftyTotalMarketAnalysis" / "CategoryResearch" / "x"
    assert R.link("r", "Analysis/NiftyTotalMarketAnalysis/QualityAnalysis/TCS_analysis.md", out) == \
        "[r](../../QualityAnalysis/TCS_analysis.md)"
    assert R.link("r", "https://example.com/a.pdf", out) == "[r](https://example.com/a.pdf)"
    assert R.link("r", "", out) == "r"
    assert R.esc("a | b\n c") == "a \\| b c" and R.short("word " * 50, 20).endswith("…")


# --------------------------------------------------------- the sibling skills

EXPECTED_SIBLINGS = {"AnalystSkill", "BusinessAnalysis", "ComparisonSkill", "DarvasSkill", "ManagementChangeSkill",
                     "MultibaggerPattern", "QualityRisks", "RecentAnalystSkill", "SpinOffSkill",
                     "StockToIndexPriceEarningsRatio"}


def test_every_skill_in_the_folder_is_used():
    """The guarantee behind 'use all the other skills': a skill folder
    this skill has no route for fails this test until it is wired in."""
    found = set(B.discover())
    assert EXPECTED_SIBLINGS <= found, EXPECTED_SIBLINGS - found
    assert "CategoryResearchSkill" not in found
    unused = [r["skill"] for r in B.coverage() if not r["used"]]
    assert not unused, f"sibling skills with no route: {unused}"
    assert set(B.ROUTES) <= found, "a route names a skill folder that no longer exists"


def _fake_skills(tmp_path, monkeypatch, files: dict[str, str]):
    for rel, text in files.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    monkeypatch.setattr(B, "SKILLS", tmp_path)


def test_a_new_skill_without_a_route_is_reported_not_hidden(tmp_path, monkeypatch):
    _fake_skills(tmp_path, monkeypatch, {"AnalystSkill/SKILL.md": "x", "BrandNewSkill/SKILL.md": "x", "notaskill/readme": "x"})
    cov = {r["skill"]: r for r in B.coverage()}
    assert set(cov) == {"AnalystSkill", "BrandNewSkill"}
    assert cov["AnalystSkill"]["used"] and not cov["BrandNewSkill"]["used"] and "NOT USED" in cov["BrandNewSkill"]["how"]


def test_a_future_skill_joins_through_its_category_interface(tmp_path, monkeypatch):
    _fake_skills(tmp_path, monkeypatch, {
        "FutureSkill/SKILL.md": "x",
        "FutureSkill/category_interface.py":
            "def run(symbols):\n    return {'name': 'Future read', 'status': 'ok', 'companies': "
            "{s: {'summary': s + ' looks fine', 'section_md': 'detail'} for s in symbols}}\n",
        "BrokenSkill/SKILL.md": "x", "BrokenSkill/category_interface.py": "def run(symbols):\n    raise RuntimeError('boom')\n",
        "WrongSkill/SKILL.md": "x", "WrongSkill/category_interface.py": "def run(symbols):\n    return ['not a dict']\n"})
    assert all(r["used"] for r in B.coverage())
    ext = {e["skill"]: e for e in B.extensions(["AAA", "BBB"])}
    assert ext["FutureSkill"]["status"] == "ok" and ext["FutureSkill"]["companies"]["BBB"]["summary"] == "BBB looks fine"
    assert ext["BrokenSkill"]["status"].startswith("failed: boom") and ext["BrokenSkill"]["companies"] == {}
    assert ext["WrongSkill"]["status"].startswith("failed")


def test_an_extension_reaches_the_report(tmp_path):
    run = _run()
    run["skills"]["meta"]["extensions"] = [{"skill": "FutureSkill", "name": "Future read", "status": "ok"}]
    run["facts"][0]["extensions"] = {"FutureSkill": {"summary": "AAA looks fine", "section_md": "the detail"}}
    md = R.render_report(run, tmp_path)
    assert "### Future read (FutureSkill)" in md and "AAA looks fine" in md
    assert "the detail" in R.render_company(run["facts"][0], run, tmp_path)


def test_a_sibling_that_fails_is_reported_with_its_error(monkeypatch):
    monkeypatch.setattr(B, "SKILLS", Path("/nonexistent"))
    assert B.analyst("TCS")["status"].startswith("failed: AnalystSkill/scripts/analyze.py is missing")
    assert B.comparison("TCS")["status"].startswith("failed")


# ------------------------------------------- on the repository's stored data

def _sha(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest() if path.exists() else ""


SIBLING_STATE = [B.SKILLS / "AnalystSkill" / ".qual_cache.json", B.SKILLS / "AnalystSkill" / ".synth_cache.json",
                 B.SKILLS / "MultibaggerPattern" / ".qual_cache.json", B.SKILLS / "QualityRisks" / ".qual_cache.json",
                 B.SKILLS / "RecentAnalystSkill" / ".ba_qual_cache.json", B.SKILLS / "ManagementChangeSkill" / ".judge_cache.json",
                 B.SKILLS / "SpinOffSkill" / ".judge_cache.json", B.SKILLS / "DarvasSkill" / ".qual_cache.json",
                 B.DARVAS_OUT / "_positions.csv", B.DARVAS_OUT / "darvas_latest.json",
                 B.MGMT_OUT / "management_change_latest.json", B.SPIN_OUT / "spinoff_latest.json",
                 C.INDIA / "VolumeAndPricing" / "NiftyTotalMarket" / "_all_daily_long.csv"]


@pytest.fixture(scope="module")
def stored_run(tmp_path_factory):
    """Every sibling skill on two real companies, numbers only, stored prices."""
    out = tmp_path_factory.mktemp("cat")
    before = {p: _sha(p) for p in SIBLING_STATE}
    res = B.run_all(["TCS", "INFY"], quick=True, fetch_prices=False, out_dir=out)
    after = {p: _sha(p) for p in SIBLING_STATE}
    return res, before, after, out


def test_the_universe_is_read():
    uni = C.universe()
    assert len(uni) > 1000 and uni["TCS"]["company"].startswith("Tata Consultancy") and uni["TCS"]["mcap_rank"]


def test_stored_texts_are_found():
    assert "cybersecurity" in C.overview_text("TCS").lower()
    docs = C.documents("TCS")
    stores = {d["store"] for d in docs}
    assert {"overview", "calls"} <= stores
    assert sum(1 for d in docs if d["store"] == "calls") >= 8 and all(d["label"].startswith("Call, ") for d in docs
                                                                      if d["store"] == "calls")
    assert C.documents("NOSUCHSYMBOL") == [] and C.call_text("NOSUCHSYMBOL") == ""
    assert len(C.filings_by_symbol().get("TCS", [])) > 50


def test_all_siblings_run_on_real_companies(stored_run):
    res, *_ = stored_run
    for sym in ("TCS", "INFY"):
        c = res["companies"][sym]
        assert c["analyst"]["status"] == "ok" and 0 <= c["analyst"]["rating"]["score"] <= 100
        assert c["analyst"]["business"]["coverage"] > 0 and len(c["analyst"]["patterns"]["verdicts"]) == 11
        assert len(c["analyst"]["risks"]["verdicts"]) == 8
        assert any(k.startswith("ext:StockToIndex") for k in c["analyst"]["rating"]["pillars"]), \
            "the index skill arrives through the AnalystSkill's extension contract"
        assert c["comparison"]["status"] == "ok" and c["comparison"]["rating"]["direction"]
        assert c["comparison"]["rating"]["recent"]["score"] is not None, "the one-year lens ran"
        assert c["darvas"]["status"] == "ok" and "stored archive" in c["darvas"]["bars_source"]
        assert c["darvas"]["recommendation"]["action"] in ("BUY", "ACCUMULATE", "WATCH", "SELL")
        assert c["management_change"]["covered"] is True
        assert set(c["spin_off"]) == {"situations", "call_only", "call_mentions", "offerings"}
        assert {"analysis", "comparison", "stock_to_index"} <= set(c["reports"])
        assert c["market"]["mcap_cr"] > 10000
    assert res["meta"]["mode"].startswith("numbers only")
    assert res["meta"]["management_change"]["run_date"] and res["meta"]["spin_off"]["run_date"]
    assert all(r["used"] for r in res["coverage"])


def test_a_known_management_change_is_carried_through(stored_run):
    res, *_ = stored_run
    seats = res["companies"]["INFY"]["management_change"]["seat_changes"]
    assert any(s["group"] == "CEO/MD" and s["incoming"] for s in seats), "Infosys's CEO succession is in the stored run"
    f = R.facts("INFY", _row("INFY"), res["companies"]["INFY"], C.universe())
    assert "MD & CEO" in f["mgmt"]["summary"]


def test_running_the_siblings_leaves_their_own_state_untouched(stored_run):
    _, before, after, out = stored_run
    changed = [str(p.relative_to(C.INDIA)) for p in SIBLING_STATE if before[p] != after[p]]
    assert not changed, f"the category run rewrote a sibling's own files: {changed}"
    assert not (out / "_daily_bars.csv").exists(), "no fetch was asked for, so no bars are written"


def test_real_records_render_into_a_clean_report(stored_run, tmp_path):
    res, *_ = stored_run
    rows = {"TCS": _row("TCS", "offering"), "INFY": _row("INFY", "core segment")}
    run = _run(rows=rows, records=res["companies"])
    run["skills"] = res
    md = R.render_report(run, tmp_path)
    assert not JARGON.search(md), JARGON.search(md)
    assert len(re.findall(r"^### 3\.\d+", md, re.M)) == 10
    assert "MD & CEO" in md[md.index("### 3.9"):md.index("### 3.10")]
    for f in run["facts"]:
        page = R.render_company(f, run, tmp_path)
        assert not JARGON.search(page), JARGON.search(page)
        assert len(re.findall(r"^\| ", page, re.M)) > 25


def test_stored_report_links_resolve(stored_run):
    res, *_ = stored_run
    out = R.OUT_ROOT / "cyber_security"
    for kind, rel in res["companies"]["TCS"]["reports"].items():
        target = re.search(r"\((.+)\)", R.link("x", rel, out)).group(1)
        assert (out / target).resolve().exists(), (kind, target)


def test_a_company_with_no_statements_is_unrated_not_broken():
    uni = C.universe()
    sym = next(s for s, m in uni.items() if m["source"] == "mcap1250" and not C.documents(s))
    rec = B.analyst(sym, quick=True)
    assert rec["status"].startswith("no rating") and rec["rating"]["score"] is None
    f = R.facts(sym, _row(sym, "known, unconfirmed"), {"analyst": rec, "comparison": B.comparison(sym, quick=True),
                                                      "darvas": {}, "reports": {}}, uni)
    assert f["score"] is None and f["darvas"]["status"] == "not read"


LABELLED = sorted(p.name[:-len("_labelled.csv")] for p in (HERE.parent / "evals").glob("*_labelled.csv"))


def _labels(slug: str) -> list[dict]:
    return list(csv.DictReader(open(HERE.parent / "evals" / f"{slug}_labelled.csv")))


@pytest.mark.parametrize("slug", LABELLED)
def test_the_document_route_alone_shortlists_the_labelled_members(slug):
    """Recall of the mechanical shortlist, with no model: every labelled
    member that has documents on file must reach the reading model."""
    labels = _labels(slug)
    cat = CAT.load(slug.replace("_", " "))
    assert cat.slug == slug and cat.source == "curated"
    want = [r["symbol"] for r in labels if r["label"] == "member" and r["route"] == "documents"]
    assert len(want) >= 10
    ev = C.sweep(cat, symbols=want, workers=2)
    missed = [s for s in want if not I.shortlisted(ev[s], I.mechanical(ev[s]))]
    assert not missed, f"labelled members the sweep would never show the model: {missed}"


def test_the_sweep_does_not_shortlist_the_labelled_bystanders():
    labels = list(csv.DictReader(open(HERE.parent / "evals" / "cyber_security_labelled.csv")))
    quiet = [r["symbol"] for r in labels if r["label"] == "not_member" and r["route"] == "never_shortlisted"]
    assert len(quiet) >= 5
    ev = C.sweep(CYBER, symbols=quiet, workers=2)
    assert all(sum(ev[s]["strong"].values()) > 0 for s in quiet), "these DO mention the category — in their risk sections"
    wrong = [s for s in quiet if I.shortlisted(ev[s], I.mechanical(ev[s]))]
    assert not wrong, f"annual-report boilerplate shortlisted: {wrong}"


@pytest.mark.parametrize("slug", LABELLED)
def test_the_committed_run_agrees_with_the_labels(slug):
    """The evaluation: each stored category run against its hand labels."""
    latest = R.OUT_ROOT / slug / "category_latest.json"
    if not latest.exists():
        pytest.skip(f"no stored {slug} run")
    run = json.loads(latest.read_text())
    if run["identification"]["judge"].startswith("not run"):
        pytest.skip("the stored run is mechanical only")
    placed = {s: p["tier"] for s, p in run["placements"].items()}
    labels = _labels(slug)
    missed = [r["symbol"] for r in labels if r["label"] == "member" and placed.get(r["symbol"]) not in I.MEMBER_TIERS]
    wrongly = [r["symbol"] for r in labels if r["label"] == "not_member"
               and placed.get(r["symbol"], "not a member") in I.MEMBER_TIERS]
    assert not missed, f"labelled members not listed: {missed}"
    assert not wrongly, f"labelled non-members listed as members: {wrongly}"
    assert set(run["members"]) >= {r["symbol"] for r in labels if r["label"] == "member"}


STORED_RUNS = sorted(p.parent.name for p in R.OUT_ROOT.glob("*/category_latest.json")) or ["cyber_security"]


@pytest.mark.parametrize("slug", STORED_RUNS)
def test_the_committed_run_is_internally_consistent(slug):
    out = R.OUT_ROOT / slug
    if not (out / "category_latest.json").exists():
        pytest.skip(f"no stored {slug} run")
    run = json.loads((out / "category_latest.json").read_text())
    md = (out / "CATEGORY_REPORT.md").read_text()
    assert not JARGON.search(md), JARGON.search(md)
    members = list(csv.DictReader(open(out / "_members.csv")))
    assert [m["symbol"] for m in members] == run["members"]
    for m in members:
        assert (out / "companies" / f"{m['symbol'].replace('&', '_')}.md").exists(), m["symbol"]
        assert f"**{m['symbol']}**" in md
    assert len(list((out / "companies").glob("*.md"))) == len(members)
    # every member placed by the model stands on a quote that is in the stored evidence
    evidence: dict[str, str] = {}
    for r in csv.DictReader(open(out / "_evidence.csv")):
        evidence[r["symbol"]] = evidence.get(r["symbol"], "") + " " + I._norm(r["passage"])
    for f in run["facts"]:
        if f["basis"] != "judge":
            continue
        assert f["evidence"], f"{f['symbol']} is listed with no quote"
        for e in f["evidence"]:
            runs = [I._norm(x) for x in re.split(r"\.{3,}|…", e["quote"])]
            assert all(x in evidence[f["symbol"]] for x in runs if len(x) >= 12), (f["symbol"], e["quote"])
    # a member's focus on a highlight stands on a quote that is in the stored highlight passages
    saved = json.load(gzip.open(out / "category_run.json.gz", "rt"))["evidence"]
    for f in run["facts"]:
        for key, x in (f.get("highlights") or {}).items():
            if x.get("focus") not in ("core", "significant", "emerging"):
                continue
            assert x.get("evidence"), f"{f['symbol']}: a {key} focus with no quote"
            pool = " ".join(I._norm(p["text"]) for p in ((saved.get(f["symbol"]) or {}).get("highlights") or {})
                            .get(key, {}).get("passages", []))
            for e in x["evidence"]:
                runs = [I._norm(q) for q in re.split(r"\.{3,}|…", e["quote"])]
                assert all(q in pool for q in runs if len(q) >= 12), (f["symbol"], key, e["quote"])
    # links in the report point at files that exist
    for target in re.findall(r"\]\((?!http)([^)]+)\)", md):
        assert (out / target.replace("%20", " ")).exists(), target


# ------------------------------------------------------------ the whole run

def test_the_whole_run_end_to_end_on_real_companies(tmp_path, monkeypatch):
    """Sweep → identify → every sibling → report, on four real companies,
    with the three questions to the model answered by a stand-in."""
    def runner(prompt):
        if "THE LIST" in prompt:
            return json.dumps({"members": [{"symbol": "HAPPSTMNDS", "what": "Managed security.", "confidence": "high"}]})
        if "THE RECORDS" in prompt:
            return json.dumps({k: "**HAPPSTMNDS** and **TCS** are the members." for k in
                               ("headline", "strongest", "weakest", "exposure", "shared_patterns", "shared_risks",
                                "momentum", "events")} | {"watch": ["**TCS**"]})
        sym = re.search(r"COMPANY: .*\((\w+)\)", prompt).group(1)
        if sym in ("HAPPSTMNDS", "TCS"):
            quote = re.search(r"\[1\] \([^\n]*\)\n([^\n]{60,})", prompt).group(1)
            words = quote.split()[:12]
            return json.dumps({"membership": "core segment" if sym == "HAPPSTMNDS" else "offering",
                               "what_it_sells": "Security services.", "share_of_business": "not stated",
                               "why": "It sells them.", "evidence": [{"passage": 1, "quote": " ".join(words)}],
                               "confidence": "high"})
        return _answer("not a member", quote="")
    args = types.SimpleNamespace(category="Cyber security", quick=False, only="HAPPSTMNDS,TCS,UCOBANK,ITC", workers=2,
                                 resweep=False, out=str(tmp_path), include_peripheral=False, no_fetch=True,
                                 fresh_scans=False)
    before = {p: _sha(p) for p in SIBLING_STATE}
    run = A.cmd_run(args, runner=runner)
    assert [f["symbol"] for f in run["facts"]] == ["HAPPSTMNDS", "TCS"]
    tiers = {s: r["tier"] for s, r in run["identification"]["rows"].items()}
    assert tiers == {"HAPPSTMNDS": "core segment", "TCS": "offering", "UCOBANK": "not a member", "ITC": "not a member"}
    assert run["synthesis"]["status"] == "ok"
    assert all(f["score"] is not None and f["recent_score"] is not None for f in run["facts"])
    md = (tmp_path / "CATEGORY_REPORT.md").read_text()
    assert not JARGON.search(md) and "UCOBANK" in md[md.index("## 5."):]
    assert (tmp_path / "companies" / "TCS.md").exists() and (tmp_path / "category_run.json.gz").exists()
    assert {p: _sha(p) for p in SIBLING_STATE} == before, "a full run must not rewrite a sibling's own state"
    # the saved sweep is reused, and render reproduces the report byte for byte
    monkeypatch.setattr(C, "sweep", lambda *a, **k: pytest.fail("the saved sweep must be reused"))
    cat = CAT.load("Cyber security")
    assert set(A.load_sweep(cat, tmp_path, ["HAPPSTMNDS", "TCS", "UCOBANK", "ITC"], False)) == set(tiers)
    (tmp_path / "CATEGORY_REPORT.md").write_text("gone")
    A.cmd_render(types.SimpleNamespace(category="Cyber security", out=str(tmp_path)))
    assert (tmp_path / "CATEGORY_REPORT.md").read_text() == md


def test_render_without_a_saved_run_says_what_to_do(tmp_path):
    with pytest.raises(SystemExit) as e:
        A.cmd_render(types.SimpleNamespace(category="Cyber security", out=str(tmp_path)))
    assert "run the category first" in str(e.value)


@pytest.mark.skipif(not os.environ.get("RUN_PRICE_FETCH"), reason="network: set RUN_PRICE_FETCH=1")
def test_fresh_prices_are_fetched_into_the_category_folder_only(tmp_path):
    archive = C.INDIA / "VolumeAndPricing" / "NiftyTotalMarket" / "_all_daily_long.csv"
    before = _sha(archive)
    res = B.darvas(["TCS"], fetch=True, bars_out=tmp_path / "_daily_bars.csv")
    assert res["companies"]["TCS"]["bars_source"] == "fetched now" and (tmp_path / "_daily_bars.csv").exists()
    assert _sha(archive) == before
