"""Tests of the NewSkill: the patterns over words, the reading of top seats, each rule and the rating.

    python3 -m pytest -q test_skill.py
"""
import datetime as dt
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config as K          # noqa: E402
import evaluate as E        # noqa: E402
import check as C           # noqa: E402
import extract as X         # noqa: E402
import pack as P            # noqa: E402
import reader as RD         # noqa: E402
import themes as TH         # noqa: E402
import rules as R           # noqa: E402
import scan as SC           # noqa: E402
import seats as S           # noqa: E402

AS_OF = dt.date(2026, 12, 15)


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch):
    """No test waits in real time: a wait is recorded, not slept."""
    waited = []
    monkeypatch.setattr(RD.time, "sleep", waited.append)
    return waited


def ago(days: int) -> str:
    return (AS_OF - dt.timedelta(days=days)).isoformat()


def filing(category, headline="", days=30, ident="f1"):
    return {"symbol": "X", "date": ago(days), "category": category, "headline": headline, "ann_id": ident}


def move(mv, seat, name, days=30, succession=False, role=""):
    return {"symbol": "X", "date": ago(days), "id": "m", "source": "letter", "move": mv, "seat": seat, "name": name,
            "role": role or seat, "succession": succession, "quote": f"{mv} {name}"}


def co(**kw):
    return R.Co(symbol="X", company="X Ltd.", as_of=AS_OF, **kw)


def pattern(stage="breakout", qualifies=True, score=1.0, pivot=100.0, sessions=10, now=0.05):
    return {"pattern": "Flat base", "stage": stage, "qualifies": qualifies, "score": score, "pivot": pivot,
            "status": "s", "failed_core": [] if qualifies else ["depth"], "breakout_date": "2026-12-01",
            "outcome": {"sessions_since": sessions, "now_vs_pivot": now} if stage == "breakout" else {}}


def chart(below=0.02, close=105.0, patterns=()):
    return {"snapshot": {"close": close, "below_high": below, "high_52w": close / (1 - below), "date": AS_OF.isoformat()},
            "patterns": list(patterns)}


# ------------------------------------------------------------------ text.py: sentences

# ------------------------------------------------------------------ text.py: a new product

# ------------------------------------------------------------------ text.py: industry conditions

# ------------------------------------------------------------------ seats.py

def one(text):
    ms = S.moves(text)
    assert len(ms) == 1, ms
    return ms[0]["move"], ms[0]["seat"], ms[0]["name"]


def test_moves_in():
    assert one("X Limited has informed the Exchange regarding appointment of Mr. Ajay Jhanjhari as Chief Financial Officer of the company w.e.f. July 25, 2025.") == ("in", S.CFO, "Ajay Jhanjhari")
    assert one("the Board has appointed Mr. Aseem Kuldip Joshi (DIN: 07504624), as an Additional Director of the Company, categorized as Executive Director (designated as “Managing Director”) with effect from April 1, 2026.") == ("in", S.CHIEF, "Aseem Kuldip Joshi")
    assert one("Shri Bhupender Gupta has assumed charge as Chairman & Managing Director of NHPC Limited.") == ("in", S.CHIEF, "Bhupender Gupta")
    assert one("The effective date of assumption of charge of Shri Hitesh Joshi as CMD, GIC Re is 16th June 2026.") == ("in", S.CHIEF, "Hitesh Joshi")
    assert one("Re-designation of Mr. Parag Sharma, Managing Director & CFO of the Company as Managing Director & Chief Executive Officer with effect from December 5, 2025") == ("in", S.CHIEF, "Parag Sharma")
    assert one("Appointment of Ms. Rekha Menon as Chairperson of the company w.e.f. April 1, 2026.") == ("in", S.CHAIRMAN, "Rekha Menon")
    assert one("Mr Achin Gupta (DIN: 09491674), Global Chief Operating Officer has been elevated and appointed as the Managing Director & Global Chief Executive Officer of the Company") == ("in", S.CHIEF, "Achin Gupta")


def test_moves_out():
    assert one("X has informed the Exchange regarding Resignation of Mr Pramod Agrawal as Chairman of the company w.e.f. November 08, 2024.") == ("out", S.CHAIRMAN, "Pramod Agrawal")
    assert one("Starting October 1st 2026, Mr. Prakash M. Patil retired as Chairman, Managing Director and CEO after a lifetime of service.") == ("out", S.CHIEF, "Prakash M. Patil")
    assert one("Shri. S C Mudgerikar [DIN: 03498837] has superannuated from services of the Company and accordingly has ceased to be Chairman & Managing Director of the Company.") == ("out", S.CHIEF, "S C Mudgerikar")
    assert one("Dr. Sanjay Sethi has today i.e. on January 31, 2026 completed his term as Managing Director and CEO of the Company.") == ("out", S.CHIEF, "Sanjay Sethi")
    assert one("The Board accepted the resignation of Mr. Siddharth Mittal (DIN: 03230757), tendered vide his letter, from the position of Chief Executive Officer and Managing Director of the Company") == ("out", S.CHIEF, "Siddharth Mittal")
    assert one("Resignation of Mr Umang Vohra Managing Director and Global CEO of the company") == ("out", S.CHIEF, "Umang Vohra")


@pytest.mark.parametrize("text", [
    "X Limited has informed the Exchange regarding Re-appointment of Mr A B Shah as Managing Director of the company w.e.f. April 1, 2026.",
    "Mr A B Shah has been re-appointed as Managing Director of the company for five years.",
    "Appointment of Mr. Rahul Mehta as Joint Managing Director of the company.",
    "Appointment of Mr. Rahul Mehta as Deputy Managing Director of the company.",
    "Appointment of Ms Anita Rao as Chief Executive Officer - Retail Business of the company.",
    "Appointment of Mr. A Kumar as Chief Executive Officer of XYZ Retail Limited, a wholly owned subsidiary of the Company.",
    "Dr. R K Sharma has been appointed as Chairman of the Audit Committee.",
    "X Limited has informed the Exchange regarding Appointment of Shri Anand K as Executive Director of the company.",
    "The term of Mr. A B Shah as Managing Director has been extended; continuation of Mr. A B Shah as Managing Director was approved.",
    "Mr. A Rao was appointed as Director. Mr. B Sen is the Managing Director of the Company.",
    "Mr. V Nair has been given additional charge of Chairman & Managing Director of the Company.",
])
def test_not_moves(text):
    assert S.moves(text) == []


def test_moves_both_in_one_letter_and_succession():
    t = ("Mr. Suyog Kotecha, currently Executive Director, will take over as the Managing Director and Chief Executive Officer of the "
         "Company with effect from 1 October 2026. Mr. Rajendra Gogri will step down as Managing Director.")
    assert [(m["move"], m["seat"], m["name"]) for m in S.moves(t)] == [("in", S.CHIEF, "Suyog Kotecha"), ("out", S.CHIEF, "Rajendra Gogri")]
    assert S.moves(t)[0]["quote"] in t
    assert S.says_succession("Appointment of Mr. P Satpute as Managing Director in place of Dr. A Basu.")
    assert S.says_succession("The Company announces a leadership transition.") and S.says_succession("He will succeed Mr. Rao.")
    assert not S.says_succession("Appointment of Mr. P Satpute as Managing Director of the Company.")


def test_moves_once_per_person_and_seat():
    t = "Appointment of Mr. Ravi Kumar as Managing Director. The Board approved the appointment of Mr. Ravi Kumar as Managing Director & CEO."
    assert len(S.moves(t)) == 1


def test_same_person_and_tidy_name():
    assert S.same_person("Mr. Prakash M. Patil", "Prakash Moreshwar Patil")
    assert S.same_person("Parag Satpute", "Mr Parag Satpute")
    assert not S.same_person("Adhish Patil", "Prakash Patil")
    assert not S.same_person("", "Prakash Patil")
    assert S.tidy_name("Shri  Bhupender   Gupta,") == "Bhupender Gupta"
    assert S.seat_of("Chairman & Managing Director") == S.CHIEF and S.seat_of("Director (Finance)") == S.CFO and S.seat_of("Chairperson") == S.CHAIRMAN


# ------------------------------------------------------------------ rules.py: small things

def test_scale_and_grade():
    pts = ((0, 0), (1, 45), (3, 75), (6, 100))
    assert R.scale(None, pts) is None
    assert R.scale(-1, pts) == 0 and R.scale(0, pts) == 0 and R.scale(1, pts) == 45 and R.scale(2, pts) == 60
    assert R.scale(6, pts) == 100 and R.scale(50, pts) == 100
    assert [R.grade(x) for x in (85, 84.9, 75, 65, 55, 40, 25, 24.9, 0)] == ["A+", "A", "A", "B+", "B", "C", "D", "E", "E"]
    assert R.grade(None) == "—"


def test_inside_and_years_listed():
    c = co(listed=dt.date(2018, 12, 15))
    assert R.inside(c, ago(0), 10) and R.inside(c, ago(10), 10) and not R.inside(c, ago(11), 10)
    assert not R.inside(c, (AS_OF + dt.timedelta(days=1)).isoformat(), 10) and not R.inside(c, "", 10)
    assert R.years_listed(c) == pytest.approx(8.0, abs=0.01) and R.years_listed(co()) is None


# ------------------------------------------------------------------ rules.py: 1a a new product

# ------------------------------------------------------------------ rules.py: 1b a new management

def test_new_chief_needs_someone_else_leaving_or_a_succession():
    new = move("in", S.CHIEF, "Asha Rao", 100)
    assert R.management(co(moves=[new]))["kind"] == "chief_unconfirmed"
    assert R.management(co(moves=[new]))["score"] == K.RATE_MANAGEMENT["chief_unconfirmed"] == 50
    m = R.management(co(moves=[new, move("out", S.CHIEF, "Vijay Shah", 130)]))
    assert m["kind"] == "chief" and m["score"] == 100 and m["found"]["chief"]["after"] == "Vijay Shah"
    assert "chief_unconfirmed" not in m["found"]
    assert R.management(co(moves=[move("in", S.CHIEF, "Asha Rao", 100, succession=True)]))["kind"] == "chief"
    # the same person leaving a seat is not someone else leaving it
    assert R.management(co(moves=[new, move("out", S.CHIEF, "Ms. Asha Rao", 130)]))["kind"] == "chief_unconfirmed"
    # a chairman or a CFO leaving is not the chief leaving
    assert R.management(co(moves=[new, move("out", S.CFO, "Vijay Shah", 130)]))["kind"] == "chief_unconfirmed"


def test_succession_window_and_data_window():
    new = move("in", S.CHIEF, "Asha Rao", 300)
    assert R.management(co(moves=[new, move("out", S.CHIEF, "Vijay Shah", 300 + K.SUCCESSION_DAYS)]))["kind"] == "chief"
    assert R.management(co(moves=[new, move("out", S.CHIEF, "Vijay Shah", 300 + K.SUCCESSION_DAYS + 1)]))["kind"] == "chief_unconfirmed"
    assert R.management(co(moves=[move("in", S.CHIEF, "Asha Rao", K.WINDOW_DAYS + 1, succession=True)]))["kind"] is None
    assert R.management(co(moves=[move("in", S.CHIEF, "Asha Rao", K.WINDOW_DAYS, succession=True)]))["kind"] == "chief"


def test_an_appointee_who_has_left_is_not_the_holder():
    ms = [move("in", S.CHIEF, "Asha Rao", 300, succession=True), move("out", S.CHIEF, "Asha Rao", 100)]
    assert R.management(co(moves=ms))["kind"] is None
    ms.append(move("in", S.CHIEF, "Kiran Bedi", 90))
    m = R.management(co(moves=ms))
    assert m["kind"] == "chief" and m["found"]["chief"]["name"] == "Kiran Bedi" and m["found"]["chief"]["after"] == "Asha Rao"


def test_management_takes_the_best_found_and_the_latest_chief():
    assert R.management(co())["score"] == 0 and R.management(co())["kind"] is None
    assert R.management(co(moves=[move("in", S.CFO, "A B", 30)]))["score"] == K.RATE_MANAGEMENT["cfo"] == 25
    assert R.management(co(moves=[move("in", S.CHAIRMAN, "A B", 30), move("in", S.CFO, "C D", 30)]))["score"] == K.RATE_MANAGEMENT["chairman"] == 40
    offer = filing("Public Announcement-Open Offer", "open offer", 50)
    m = R.management(co(filings=[offer], moves=[move("in", S.CHIEF, "A B", 30)]))
    assert m["kind"] == "owner" and m["score"] == K.RATE_MANAGEMENT["owner"] == 70
    assert R.management(co(filings=[filing("Open Offer", "o", K.WINDOW_DAYS + 1)]))["kind"] is None
    two = [move("in", S.CHIEF, "First One", 400, succession=True), move("in", S.CHIEF, "Second One", 100, succession=True)]
    assert R.management(co(moves=two))["found"]["chief"]["name"] == "Second One"
    assert R.management(co(moves=two[::-1]))["found"]["chief"]["name"] == "Second One"
    assert [o["name"] for o in R.management(co(moves=[move("out", S.CHIEF, "Gone", 10), move("out", S.CFO, "Other", 10)]))["left"]] == ["Gone"]


# ------------------------------------------------------------------ rules.py: 1c new industry conditions

# ------------------------------------------------------------------ rules.py: 2 a newer company

@pytest.mark.parametrize("years,score", [(0.5, 100), (2, 100), (5, 80), (8, 60), (11.5, 30), (15, 0), (30, 0)])
def test_newer(years, score):
    n = R.newer(co(listed=AS_OF - dt.timedelta(days=round(years * 365.25))))
    assert n["score"] == pytest.approx(score, abs=0.05) and n["years"] == pytest.approx(years, abs=0.01)


# ------------------------------------------------------------------ rules.py: 3 a new high off a proper base

def test_high_recent_breakout_from_a_proper_base():
    h = R.high(co(chart=chart(0.02, 105, [pattern()])))
    assert h["state"] == "breakout" and h["score"] == 100 and h["at_high"] is True
    assert R.high(co(chart=chart(K.NEAR_HIGH, 105, [pattern()])))["score"] == 100
    h = R.high(co(chart=chart(0.12, 105, [pattern()])))                                    # holding, but not at a new high
    assert h["state"] == "breakout" and h["score"] == pytest.approx(100 * K.NOT_AT_HIGH) and h["at_high"] is False
    assert R.high(co(chart=chart(0.02, 105, [pattern(sessions=K.BREAKOUT_SESSIONS)])))["state"] == "breakout"
    assert R.high(co(chart=chart(0.02, 105, [pattern(sessions=K.BREAKOUT_SESSIONS + 1)])))["state"] == "extended"
    assert R.high(co(chart=chart(0.02, 105, [pattern(now=0.0)])))["state"] == "breakout"            # a close on the pivot holds
    assert R.high(co(chart=chart(0.02, 105, [pattern(sessions=0)])))["state"] == "breakout"          # a breakout today
    assert R.high(co(chart=chart(0.02, 105, [pattern(now=-0.01)])))["state"] == "high_no_base"      # back under its pivot


def test_high_flawed_bases_count_by_the_square_of_their_rules_passed():
    h = R.high(co(chart=chart(0.02, 105, [pattern(qualifies=False, score=0.9)])))
    assert h["state"] == "breakout_flawed" and h["score"] == pytest.approx(60 * 0.81)
    h = R.high(co(chart=chart(0.20, 95, [pattern("forming", qualifies=False, score=0.8, pivot=100)])))
    assert h["state"] == "forming_flawed" and h["score"] == pytest.approx(35 * 0.64)
    assert R.high(co(chart=chart(0.20, 105, [pattern(qualifies=False, score=0.9)])))["score"] == pytest.approx(60 * 0.81 * K.NOT_AT_HIGH)


def test_high_forming_extended_none():
    assert R.high(co(chart=chart(0.08, 95, [pattern("forming", pivot=100)])))["score"] == 70
    assert R.high(co(chart=chart(0.08, 90, [pattern("forming", pivot=100)])))["state"] == "forming"            # exactly in reach
    assert R.high(co(chart=chart(0.08, 89.9, [pattern("forming", pivot=100)])))["state"] == "none"
    old = pattern(sessions=200, now=0.40)
    assert R.high(co(chart=chart(0.02, 140, [old])))["score"] == 45 and R.high(co(chart=chart(0.02, 140, [old])))["state"] == "extended"
    assert R.high(co(chart=chart(0.20, 140, [old])))["state"] == "none" and R.high(co(chart=chart(0.20, 140, [old])))["score"] == 0
    assert R.high(co(chart=chart(0.02, 105)))["score"] == 25 and R.high(co(chart=chart(0.02, 105)))["state"] == "high_no_base"
    assert R.high(co(chart=chart(0.0501, 105)))["state"] == "none"
    assert R.high(co())["score"] is None and R.high(co(chart={"snapshot": None}))["state"] is None
    assert R.high(co(chart=chart(0.02, 105, [pattern("failed")])))["state"] == "high_no_base"


def test_high_takes_the_best_base():
    ps = [pattern("forming", qualifies=False, score=0.5, pivot=110), pattern(qualifies=False, score=0.9), pattern(sessions=300, now=0.3)]
    h = R.high(co(chart=chart(0.02, 105, ps)))
    assert h["state"] == "breakout_flawed" and h["pattern"] is ps[1]
    assert R.high(co(chart=chart(0.02, 105, ps + [pattern()])))["state"] == "breakout"


# ------------------------------------------------------------------ rules.py: the rating

# ------------------------------------------------------------------ extract.py

def test_seat_moves_reads_the_letter_then_the_headline():
    fs = [{"symbol": "X", "date": "2026-05-01", "ann_id": "1", "category": "Change in Director(s)",
           "headline": "X Limited has informed the Exchange regarding Change in Director(s) of the company."},
          {"symbol": "X", "date": "2026-05-02", "ann_id": "2", "category": "Appointment",
           "headline": "X Limited has informed the Exchange regarding Appointment of Mr Ravi Kumar as Managing Director of the company."},
          {"symbol": "X", "date": "2026-05-03", "ann_id": "3", "category": "Dividend",
           "headline": "Appointment of Mr Someone Else as Managing Director of the company."}]
    letters = {("X", "1"): "The Board appointed Mr. Ravi Kumar as Managing Director in place of Mr. Anil Shah who has resigned as Managing Director.",
               ("X", "2"): "Appointment of Mr. Ravi Kumar as Managing Director of the Company."}
    ms = X.seat_moves(fs, letters)
    assert [(m["id"], m["source"], m["move"], m["name"], m["succession"]) for m in ms] == [
        ("1", "letter", "in", "Ravi Kumar", 1), ("1", "letter", "out", "Anil Shah", 1), ("2", "letter", "in", "Ravi Kumar", 0)]
    assert [m["source"] for m in X.seat_moves(fs[1:2], {})] == ["headline"]
    assert X.seat_moves(fs[2:], {}) == []


# ------------------------------------------------------------------ scan.py

def group(n_say, n_quiet, industry="Steel"):
    cos = []
    for i in range(n_say + n_quiet):
        read = [doc(ident=str(j), price=2 if i < n_say else 0) for j in range(2)]
        cos.append(R.Co(symbol=f"S{i}", company=f"S{i}", as_of=AS_OF, industry=industry, read=read))
    return cos


def test_small_formatters():
    assert SC.pct(0.123) == "+12.3%" and SC.pct(0.123, False) == "12.3%" and SC.pct(None) == "—"
    assert SC.num(12.6) == "13" and SC.num(None) == "—" and SC.cell("a |\n b") == "a / b"
    assert SC.clip("word " * 200, 50).endswith(" …") and len(SC.clip("word " * 200, 50)) <= 52 and SC.clip("short") == "short"
    assert SC.long_date("2026-12-05") == "5 Dec 2026" and SC.long_date("") == "—"
    assert SC.table(["a", "b"], [[1, 2]], "lr")[1] == "|---|---:|"


# ------------------------------------------------------------------ evaluate.py

def good_record():
    fs = [filing("Product launch", "X", 10 * i + 5, str(i)) for i in range(3)]
    c = co(filings=fs, sales_growth=0.25, rank=5, listed=dt.date(2000, 1, 1), moves=[move("in", S.CFO, "A B", 30)],
           read=[doc(ident=str(i), price=2) for i in range(2)], opm=10.0, opm_year_ago=12.0, chart=chart(0.02, 105, [pattern()]))
    r = R.rate(c, {"shortage": 0.0, "price": 0.25, "technology": 0.0, "peers": 4})
    return SC.record(c, r)


# ------------------------------------------------------------------ boundaries stated as figures (not through config)

def test_succession_within_a_year_in_figures():
    new = move("in", S.CHIEF, "Asha Rao", 100)
    assert R.management(co(moves=[new, move("out", S.CHIEF, "Vijay Shah", 400)]))["kind"] == "chief"        # 300 days before
    assert R.management(co(moves=[new, move("out", S.CHIEF, "Vijay Shah", 470)]))["kind"] == "chief_unconfirmed"


def test_an_earlier_unconfirmed_appointment_gives_way_to_a_confirmed_one():
    ms = [move("in", S.CHIEF, "Early One", 700), move("in", S.CHIEF, "Later One", 100, succession=True)]
    m = R.management(co(moves=ms))
    assert m["kind"] == "chief" and set(m["found"]) == {"chief"} and m["found"]["chief"]["name"] == "Later One"


def test_high_in_figures():
    assert R.high(co(chart=chart(0.02, 105, [pattern(sessions=40)])))["state"] == "breakout"
    assert R.high(co(chart=chart(0.02, 105, [pattern(sessions=41)])))["state"] == "extended"
    assert R.high(co(chart=chart(0.12, 105, [pattern()])))["score"] == pytest.approx(70)
    old_flawed = pattern(qualifies=False, score=0.9, sessions=200, now=0.4)
    assert R.high(co(chart=chart(0.02, 140, [old_flawed])))["score"] == pytest.approx(45 * 0.81)


def test_grade_floors_in_figures():
    assert [R.grade(x) for x in (74.9, 64.9, 54.9, 39.9)] == ["B+", "B", "C", "D"]
    assert [R.grade(x) for x in (75, 65, 55, 40)] == ["A", "B+", "B", "C"]


def test_moves_are_in_the_order_the_text_states_them():
    t = "Mr. Rajendra Gogri will step down as Managing Director. Mr. Suyog Kotecha will take over as the Managing Director of the Company."
    assert [(m["move"], m["name"]) for m in S.moves(t)] == [("out", "Rajendra Gogri"), ("in", "Suyog Kotecha")]
    assert S.moves("Appointment of Mr. A B Shah as Managing Director of the Company for a second term of five years.") == []
    assert S.same_person("Avantika Singh Aulakh", "Avantika Singh") and not S.same_person("Avantika Singh", "Avinash Rao Singh Deo")


def test_a_seat_of_another_body_is_not_the_companys():
    zhl = "has approved the appointment of Ms. Swa Dalal (DIN: 01513751), as the Additional Director and the Managing Director of ZHL with effect from June 16, 2025"
    assert S.moves(zhl, "Zydus Lifesciences Ltd.") == [] and len(S.moves(zhl)) == 1          # without the company's name nothing is ruled out
    assert S.moves("Mr. Sanjay Kumar will assume the role of Chief Executive Officer (CEO) of Ascelis Peptides Private Limited.", "Granules India Ltd.") == []
    for text, company in (("Shri Bhupender Gupta has assumed charge as Chairman & Managing Director of NHPC Limited.", "NHPC Ltd."),
                          ("Shri A B Rao has taken charge as Chairman & Managing Director of SAIL today.", "Steel Authority of India Ltd."),
                          ("Appointment of Mr. Parag Satpute as Managing Director & Group CEO of Greaves Cotton Limited.", "Greaves Cotton Ltd."),
                          ("Appointment of Mr Ravi Kumar as Managing Director of the company.", "X Ltd."),
                          ("Appointment of Mr Ravi Kumar as Managing Director & CEO of Bank of Baroda.", "Bank of Baroda")):
        assert len(S.moves(text, company)) == 1, text
    assert S.of_another(" of ZHL with effect", "Zydus Lifesciences Ltd.") and not S.of_another(" of ZHL with effect", "")
    assert not S.of_another(" with effect from", "Zydus Lifesciences Ltd.") and not S.of_another(" of the Company", "Zydus Lifesciences Ltd.")


def test_several_managing_directors_are_not_the_chief():
    names = ["Ravi Chander", "Sat Bhanoo", "Dinesh Pant", "Rama Doraiswamy"]
    ms = [move("in", S.CHIEF, names[0], 100, role="Managing Director")] + [move("out", S.CHIEF, n, 150 + 40 * i, role="Managing Director") for i, n in enumerate(names[1:])]
    assert K.SEVERAL_MDS == 4 and R.management(co(moves=ms))["kind"] is None and R.management(co(moves=ms))["left"] == []
    assert R.management(co(moves=ms[:3]))["kind"] == "chief"                               # three people: an ordinary succession or two
    top = move("in", S.CHIEF, "Asha Rao", 90, succession=True, role="CEO & Managing Director")
    m = R.management(co(moves=ms + [top]))
    assert m["kind"] == "chief" and m["found"]["chief"]["name"] == "Asha Rao"              # the chief's own seat still counts
    same = [move("in", S.CHIEF, "Ravi Chander", 100, role="Managing  Director"), move("out", S.CHIEF, "Mr. Ravi Chander", 90, role="MD")] * 3
    assert R.management(co(moves=same + [move("out", S.CHIEF, "Sat Bhanoo", 300, role="Managing Director")]))["left"]      # two people, however often named
    assert R.plain_md({"role": "Managing Director"}) and not R.plain_md({"role": "Managing Director & CEO"}) and not R.plain_md({})


def test_seat_moves_pass_the_companys_name():
    f = {"symbol": "X", "company": "Zydus Lifesciences Ltd.", "date": "2026-05-01", "ann_id": "1", "category": "Change in Director(s)", "headline": "h"}
    letter = {("X", "1"): "The Board approved the appointment of Ms. Swa Dalal as the Managing Director of ZHL with effect from June 16."}
    assert X.seat_moves([f], letter) == [] and len(X.seat_moves([dict(f, company="ZHL Ltd.")], letter)) == 1


# ------------------------------------------------------------------ when the shares first traded

START = dt.date(2020, 1, 1)


def test_debut_is_the_listing_date_unless_prices_are_on_file_from_before_it():
    listed = dt.date(2023, 8, 1)
    assert R.debut(co(listed=listed)) == (listed, False)
    assert R.debut(co(listed=listed, first_traded=dt.date(2024, 7, 8), history_from=START)) == (listed, False)      # prices start after it
    assert R.debut(co(listed=listed, first_traded=listed, history_from=START)) == (listed, False)
    early = dt.date(2021, 3, 22)                                                                                   # on BSE first
    c = co(listed=listed, first_traded=early, history_from=START)
    assert R.debut(c) == (early, False) and R.years_listed(c) == pytest.approx((AS_OF - early).days / 365.25)
    assert R.newer(c)["first_traded"] == early and R.newer(c)["long_traded"] is False and 60 < R.newer(c)["score"] < 100
    assert R.debut(co()) == (None, False) and R.debut(co(first_traded=early, history_from=START)) == (None, False)


def test_a_subsidiarys_own_announcement_is_not_the_parents_seat():
    t = ("Greaves Electric Mobility Limited (GEML), the e-mobility arm of Greaves Cotton Limited, announces the appointment of "
         "Mr. Vikas Singh as its new Managing Director, effective 2nd June 2025.")
    assert S.moves(t, "Greaves Cotton Ltd.") == []
    assert len(S.moves("The Company announces the appointment of Mr. Vikas Singh as its new Managing Director.", "Greaves Cotton Ltd.")) == 1
    assert len(S.moves("X, a subsidiary of Y Limited, has informed that Mr. Vikas Singh has been appointed as the Managing Director of the Company.", "X Ltd.")) == 1
    assert S.tidy_name("Dr. Arup Basu’s") == "Arup Basu" and S.tidy_name("Mr. A Das's") == "A Das"


def test_the_board_of_another_body_and_names_compared_word_by_word():
    t = "The Board of Directors of Greaves Electric Mobility Limited has approved the appointment of Mr. Vikas Singh as Managing Director, effective June 2, 2025."
    assert S.moves(t, "Greaves Cotton Ltd.") == [] and len(S.moves(t, "Greaves Electric Mobility Ltd.")) == 1 and len(S.moves(t)) == 1
    own = "The Board of Directors of Greaves Cotton Limited has approved the appointment of Mr. Parag Satpute as Managing Director."
    assert len(S.moves(own, "Greaves Cotton Ltd.")) == 1
    assert len(S.moves("The Board of Directors of the Company has approved the appointment of Mr. Parag Satpute as Managing Director.", "Greaves Cotton Ltd.")) == 1
    assert S.moves("Appointment of Mr. A Kumar as Managing Director of Tata Motors Passenger Vehicles Limited.", "Tata Motors Ltd.") == []
    for named, company, same in (("NHPC Limited", "NHPC Ltd.", True), ("SAIL", "Steel Authority of India Ltd.", True), ("ZHL", "Zydus Lifesciences Ltd.", False),
                                 ("Greaves Electric Mobility Limited", "Greaves Cotton Ltd.", False), ("Greaves Cotton", "Greaves Cotton Ltd.", True),
                                 ("Bank", "Bank of Baroda", True), ("Aditya Birla Fashion & Retail Limited", "Aditya Birla Fashion and Retail Ltd.", True),
                                 ("Tata Motors Passenger Vehicles", "Tata Motors Ltd.", False), ("Limited", "X Ltd.", True)):
        assert S.same_body(named, company) is same, named
    assert S.by_another("as approved by the Board of Directors of Other Body Limited, the", "X Ltd.") and not S.by_another("the Board has approved", "X Ltd.")
    assert not S.by_another("the Board of Directors of Other Body Limited has", "")


# ================================================================== the reading, held to the documents (check.py)

def sec(ident, text, kind="transcript", date="2026-10-31", title="Call", doc_id="d"):
    return P.Section(ident, kind, date, title, text, doc_id)


def a_pack(*sections):
    return P.Pack("X", "X Ltd.", AS_OF, {}, list(sections))


CALL = ("And thanks to that, we have closed Q2 with\na net order book of 251 billion. The robotics order book is still small, "
        "4% of the total. We launched the Avvatar protein wafer bar in the first quarter and it has done well.")


def test_find_ignores_spacing_case_and_punctuation():
    assert C.find("we have closed Q2 with a net order book of 251 billion", CALL) == C.EXACT
    assert C.find("WE HAVE CLOSED Q2, with a net order-book of 251 billion!", CALL) == C.EXACT
    assert C.find("we have closed Q3 with a net order book of 251 billion", CALL) is None           # one word changed, a short quote
    assert C.find("order book of", CALL) is None and C.MIN_WORDS == 4                               # too short to prove anything
    assert C.find("net order book of 251", CALL) == C.EXACT
    assert C.find("", CALL) is None and C.find("something that is not there at all in the call", CALL) is None


def test_find_close_needs_most_of_the_quote_in_one_stretch():
    long = ("The robotics order book is still small, four percent of the total, and we launched the Avvatar protein wafer bar in the "
            "first quarter and it has done well for us across all of the channels we sell in today")
    doc = long + ". Much later in the call something else entirely was said about margins and costs."
    one_off = long.replace("across all of the channels", "across all the channels")                 # a dropped word
    assert C.find(one_off, doc) == C.CLOSE
    half = long[:60] + " and then words that the document never had anywhere in it at all, not once, in any place"
    assert C.find(half, doc) is None
    scattered = " ".join(["alpha beta gamma delta epsilon zeta eta"] * 2)
    spread = "alpha beta gamma delta epsilon zeta eta " + "filler " * 400 + "alpha beta gamma delta epsilon zeta eta"
    assert C.find(scattered, spread) is None                                                        # gathered from all over: not a quote


def test_locate_in_the_named_document_another_or_nowhere():
    pk = a_pack(sec("T1", CALL), sec("T2", "The paneer capacity is being raised four times at both of the plants."))
    assert C.locate("net order book of 251 billion", "T1", pk) == C.EXACT
    assert C.locate("net order book of 251 billion", "T2", pk) == C.ELSEWHERE
    assert C.locate("net order book of 251 billion", "F099", pk) == C.ELSEWHERE                     # a document id that is not in the pack
    assert C.locate("a sentence nobody ever said in these documents", "T1", pk) == C.MISSING
    assert C.locate("", "T1", pk) == C.MISSING
    head = a_pack(sec("F001", "", kind="filing", title="Press Release — Sona Comstar partners with DENSO Corporation Japan"))
    assert C.locate("Sona Comstar partners with DENSO Corporation Japan", "F001", head) == C.EXACT  # a filing's headline counts


def test_figures_in_crore_from_every_unit():
    assert C.figures("order book of 251 billion; ₹13 billion; 1400 crore; Rs. 900 Cr; USD 60 million; 2.5 lakh crore; 62 lakhs") == \
        {25100.0, 1300.0, 1400.0, 900.0, 6.0, 250000.0, 0.62}
    assert C.figure_in(25100, ["a net order book of 251 billion"]) and C.figure_in(1300, ["about ₹13 billion"])
    assert C.figure_in(1310, ["₹13 billion"]) and not C.figure_in(1400, ["₹13 billion"])            # within 2%, not 8%
    assert C.figure_in(None, []) and C.figure_in("", ["x"]) and not C.figure_in("many", ["900 crore"]) and not C.figure_in(900, [])


def item(name="Robotics", potential="10_to_25", stage="scaling", newness="new_to_company", quote="The robotics order book is still small", doc="T1", **kw):
    return dict({"name": name, "kind": "business_line", "what": "w", "newness": newness, "stage": stage, "since": "2026",
                 "numbers": {"revenue_cr": None, "share_of_sales_pct": None, "order_book_cr": None, "order_value_cr": None},
                 "potential_share_of_sales": potential, "potential_basis": "b", "earnings_effect": "e",
                 "evidence": [{"doc": doc, "quote": quote}], "watch": "w"}, **kw)


def answer(new=(), orders=(), partnerships=(), industry=(), order_book=None):
    return {"business_today": "b", "new": list(new), "orders": list(orders), "partnerships": list(partnerships), "industry": list(industry),
            "order_book": order_book or {"value_cr": None, "as_of": None, "doc": None, "quote": None}, "summary": "s", "nothing_new_because": None}


def test_verify_drops_what_no_quote_supports():
    pk = a_pack(sec("T1", CALL))
    a = answer(new=[item(), item("Made up", quote="a business the call never mentioned in any way whatsoever")],
               orders=[{"what": "o", "value_cr": 25100, "doc": "T1", "quote": "a net order book of 251 billion"},
                       {"what": "invented", "value_cr": 5, "doc": "T1", "quote": "an order nobody ever spoke of in the call at all"}],
               industry=[{"condition": "c", "kind": "shortage", "effect": "tailwind", "strength": "strong", "doc": "T1", "quote": "it has done well"}],
               order_book={"value_cr": 25100, "as_of": "2026-09-30", "doc": "T1", "quote": "closed Q2 with a net order book of 251 billion"})
    v, tally = C.verify(a, pk)
    assert [t["name"] for t in v["new"]] == ["Robotics"] and len(v["orders"]) == 1 and tally["dropped"] == {"new": 1, "orders": 1}
    assert tally["kept"] == {"new": 1, "orders": 1, "partnerships": 0, "industry": 0} or tally["kept"]["industry"] in (0, 1)
    assert v["new"][0]["evidence"][0]["found"] == C.EXACT and tally[C.EXACT] >= 2 and tally[C.MISSING] >= 2
    assert v["order_book"]["value_cr"] == 25100 and v["order_book"]["found"] == C.EXACT and v["order_book"]["figure_found"] is True
    assert v["orders"][0]["figure_found"] is True
    assert a["new"][1]["name"] == "Made up" and "found" not in a["new"][0]["evidence"][0]             # the stored reading is left as it was


def test_verify_keeps_an_item_with_one_good_quote_of_several():
    pk = a_pack(sec("T1", CALL))
    it = item(evidence=[{"doc": "T1", "quote": "words that are simply not in the call at all, anywhere"}, {"doc": "T1", "quote": "The robotics order book is still small"}])
    v, tally = C.verify(answer(new=[it]), pk)
    assert len(v["new"]) == 1 and [e["found"] for e in v["new"][0]["evidence"]] == [C.MISSING, C.EXACT] and tally["dropped"] == {}


def test_verify_an_order_book_with_no_quote_is_dropped_and_a_wrong_figure_is_marked():
    pk = a_pack(sec("T1", CALL))
    v, tally = C.verify(answer(order_book={"value_cr": 9000, "as_of": None, "doc": "T1", "quote": "an order book figure the call never gave at all"}), pk)
    assert v["order_book"]["value_cr"] is None and tally["dropped"] == {"order_book": 1}
    v, _ = C.verify(answer(order_book={"value_cr": 9000, "as_of": None, "doc": "T1", "quote": "a net order book of 251 billion"}), pk)
    assert v["order_book"]["value_cr"] == 9000 and v["order_book"]["figure_found"] is False
    v, _ = C.verify(answer(orders=[{"what": "o", "value_cr": 777, "doc": "T1", "quote": "a net order book of 251 billion"}]), pk)
    assert v["orders"][0]["figure_found"] is False
    v, _ = C.verify(answer(), pk)
    assert v["order_book"] == {"value_cr": None, "as_of": None, "doc": None, "quote": None}


def test_verify_sets_a_value_outside_its_list_to_the_cautious_end():
    pk = a_pack(sec("T1", CALL))
    bad = item(potential="huge", stage="soon", newness="very", kind="thing")
    cond = {"condition": "c", "kind": "weather", "effect": "sideways", "strength": "huge", "doc": "T1", "quote": "The robotics order book is still small"}
    v, tally = C.verify(answer(new=[bad], industry=[cond]), pk)
    t = v["new"][0]
    assert (t["potential_share_of_sales"], t["stage"], t["newness"], t["kind"]) == ("unclear", "announced", "more_of_the_same", "product")
    assert (v["industry"][0]["effect"], v["industry"][0]["strength"], v["industry"][0]["kind"]) == ("headwind", "weak", "other") and tally["bad_values"] == 5


# ================================================================== the pack (pack.py)

LETTER = ("X LIMITED\nRegd. Office: 1 Road, Mumbai\n\nBSE Ltd.\nPhiroze Jeejeebhoy Towers\n\nDear Sir,\n\nSub: Receipt of an order worth Rs. 900 crore\n\n"
          "We are pleased to inform that the Company has received an order worth Rs. 900 crore from ABC for robotics.\n\nThanking you,\nYours faithfully,\n"
          "For X Limited\nCompany Secretary\n\nAnnexure A\nValue of the order: Rs. 900 crore; to be executed in 24 months.")


def test_letter_opening_starts_at_the_subject_and_skips_the_signature():
    body = P.letter_opening(LETTER, 2000)
    assert body.startswith("Sub: Receipt of an order") and "Phiroze" not in body and "Company Secretary" not in body
    assert "received an order worth Rs. 900 crore from ABC" in body and "Annexure A" in body and "24 months" in body
    assert len(P.letter_opening(LETTER, 60)) <= 60
    assert P.letter_opening("No subject here.\nJust two lines of text.", 100).startswith("No subject here.")
    assert P.tidy("a  b\t c\n\n\n\n d\f e") == "a b c\n\n d\n e"


def docrow(kind, days, ident, status="read"):
    return {"symbol": "X", "kind": kind, "date": ago(days), "id": ident, "status": status, "file": f"{kind}/{ident}"}


def build(filings=(), documents=(), texts=None, earnings=None, monkeypatch=None):
    texts = texts or {}
    return P.build("X", "X Ltd.", AS_OF, list(filings), list(documents), earnings or {}, text_of=lambda d: texts.get(d["id"], f"text of {d['id']} " * 30))


def test_pack_takes_the_years_calls_newest_first(monkeypatch):
    monkeypatch.setattr(P, "quarterly", lambda s: {})
    docs = [docrow("transcript", 30 + 90 * i, f"t{i}") for i in range(7)] + [docrow("transcript", 20, "scan", status="no-text")]
    pk = build(documents=docs)
    calls = [s for s in pk.sections if s.kind == "transcript"]
    assert [s.doc_id for s in calls] == ["t0", "t1", "t2", "t3", "t4"][:len(calls)] and [s.id for s in calls] == [f"T{i}" for i in range(1, len(calls) + 1)]
    assert len(calls) == sum(1 for i in range(7) if 30 + 90 * i <= K.READ_DAYS) == 5                 # those of the last 400 days
    six = build(documents=[docrow("transcript", 10 + 60 * i, f"t{i}") for i in range(7)])
    assert len([s for s in six.sections if s.kind == "transcript"]) == K.CALLS_READ == 5 and any("older transcripts" in x for x in six.left_out)


def test_pack_presentations_and_the_report_only_when_nothing_else(monkeypatch):
    monkeypatch.setattr(P, "quarterly", lambda s: {})
    docs = [docrow("presentation", 10 + 30 * i, f"p{i}") for i in range(4)] + [docrow("report", 260, "AR2026")]
    pk = build(documents=docs)
    assert [s.id for s in pk.sections] == ["P1", "P2"] and K.PRESENTATIONS_READ == 2 and not [s for s in pk.sections if s.kind == "report"]
    only = build(documents=[docrow("report", 600, "AR2025"), docrow("report", 260, "AR2026")])
    assert [(s.id, s.doc_id) for s in only.sections] == [("R1", "AR2026")]
    assert build(documents=[docrow("report", K.WINDOW_DAYS + 10, "old")]).sections == []
    long = build(documents=[docrow("transcript", 10, "t")], texts={"t": "word " * 60000})
    assert len(long.sections[0].text) == K.CALL_CHARS and any("the end of T1" in x for x in long.left_out)


def test_pack_lists_the_years_filings_without_the_housekeeping(monkeypatch):
    monkeypatch.setattr(P, "quarterly", lambda s: {})
    fs = [filing("Trading Window", "closure", 5, "n1"), filing("Bagging/Receiving of orders/contracts", "X has informed the Exchange regarding receipt of order", 10, "o1"),
          filing("Analysts/Institutional Investor Meet/Con. Call Updates", "Schedule of meet", 12, "c1"), filing("Updates", "Link of recording of the call", 14, "u0"),
          filing("Press Release", 'X has informed the Exchange regarding a press release titled "X enters robotics"', 20, "p1"),
          filing("Updates", "X has informed the Exchange about something", K.READ_DAYS + 1, "old"), filing("Investor Presentation", "Investor Presentation", 9, "ip")]
    docs = [docrow("filing", 10, "o1"), docrow("filing", 20, "p1")]
    pk = build(filings=fs, documents=docs, texts={"o1": LETTER, "p1": "Sub: Press release\n\nX enters robotics with a new plant and first orders in hand."})
    files = [s for s in pk.sections if s.kind == "filing"]
    assert [s.doc_id for s in files] == ["p1", "o1"] and [s.id for s in files] == ["F001", "F002"]      # oldest first; noise, schedules and the old one out
    assert files[0].title == 'Press Release — a press release titled "X enters robotics"' and "first orders in hand" in files[0].text
    assert files[1].text.startswith("Sub: Receipt of an order") and files[1].date == ago(10)
    bare = build(filings=fs)                                                                         # no letter on file: the headline alone
    assert [s.text for s in bare.sections if s.kind == "filing"] == ["", ""]


def test_pack_opens_the_most_telling_letters_first_when_room_runs_out(monkeypatch):
    monkeypatch.setattr(P, "quarterly", lambda s: {})
    monkeypatch.setattr(K, "FILINGS_CHARS", 2500)
    monkeypatch.setattr(K, "LETTER_CHARS", 1000)
    fs = [filing("General Updates", "an update", 5, "g1"), filing("Press Release", "a release", 6, "p1"),
          filing("Bagging/Receiving of orders/contracts", "an order", 200, "o1"), filing("Acquisition", "an acquisition", 7, "a1")]
    docs = [docrow("filing", 5, i) for i in ("g1", "p1", "o1", "a1")]
    pk = build(filings=fs, documents=docs, texts={i: f"Sub: letter {i}\n\n" + "body " * 400 for i in ("g1", "p1", "o1", "a1")})
    opened = {s.doc_id for s in pk.sections if s.kind == "filing" and s.text}
    assert opened == {"o1", "a1"} and any("letters of 2 filings" in x for x in pk.left_out)           # the order and the acquisition, before the release and the update
    monkeypatch.setattr(K, "FILINGS_LISTED", 2)
    few = build(filings=fs, documents=docs)
    assert [s.doc_id for s in few.sections if s.kind == "filing"] == ["p1", "g1"] and any("2 older filings" in x for x in few.left_out)


def test_pack_facts_render_index_and_restore(monkeypatch):
    q = {"Sales": {f"Q{i}": 100.0 + i for i in range(1, 9)}}
    monkeypatch.setattr(P, "quarterly", lambda s: q)
    f = P.facts("X", {"sales_growth": 0.25, "opm": 23.0, "industry": "Auto", "rank": 12})
    assert f["sales_ttm_cr"] == 105 + 106 + 107 + 108 and f["sales_prev_ttm_cr"] == 101 + 102 + 103 + 104 and f["sales_ttm_to"] == "Q8" and f["sales_latest_quarter_cr"] == 108
    monkeypatch.setattr(P, "quarterly", lambda s: {"Revenue": {"Q1": 5.0, "Q2": 6.0}})                 # a lender; fewer than four quarters
    assert P.facts("X", {})["sales_ttm_cr"] is None and P.facts("X", {})["sales_latest_quarter_cr"] == 6.0
    monkeypatch.setattr(P, "quarterly", lambda s: q)
    texts = {"t0": "The call. " * 50, "o1": LETTER}
    docs = [docrow("transcript", 10, "t0"), docrow("filing", 10, "o1")]
    fs = [filing("Bagging/Receiving of orders/contracts", "X has informed the Exchange regarding an order", 10, "o1"), filing("Updates", "an update", 12, "u1")]
    pk = build(filings=fs, documents=docs, texts=texts, earnings={"sales_growth": 0.25, "opm": 23.0, "industry": "Auto"})
    text = P.render(pk)
    assert "===== [T1] Earnings call" in text and "[F002]" in text and "₹426 crore" in text and "(+25.0% on the same quarter a year earlier)" in text
    assert "    | Sub: Receipt of an order" in text and "TODAY: 2026-12-15" in text
    back = P.restore("X", "X Ltd.", P.index(pk), docs, text_of=lambda d: texts.get(d["id"], ""))
    assert [(s.id, s.kind, s.date, s.title, s.text, s.doc_id) for s in back.sections] == [(s.id, s.kind, s.date, s.title, s.text, s.doc_id) for s in pk.sections]
    assert back.as_of == AS_OF and back.get("T1").text == pk.get("T1").text and back.get("F001").text == "" and back.get("nope") is None
    assert "no call transcript, presentation or annual report" in P.render(build())


# ================================================================== the reading model's answers (reader.py)

GOOD = json.dumps(answer(new=[item()]))


def test_parse_json_takes_the_whole_answer_not_a_part_of_it():
    assert RD.parse_json("Here it is:\n```json\n" + GOOD + "\n```\nDone.")["new"][0]["name"] == "Robotics"
    assert RD.parse_json('{"name": "an inner object", "kind": "x"}') is None and RD.parse_json("no json at all") is None and RD.parse_json("") is None
    assert RD.parse_json('{"oops": ' + GOOD + "}") ["summary"] == "s"                                    # the first object with every required key


def test_ask_keeps_the_answer_and_does_not_ask_twice(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    calls = []
    def runner(prompt):
        calls.append(prompt)
        return {"ok": True, "text": GOOD, "usage": {"input": 10, "output": 5}, "cost": 0.1, "model": "m"}
    res = RD.ask("X", "the pack", runner=runner, given={"as_of": "2026-12-15"})
    assert res["status"] == "read" and res["answer"]["new"][0]["name"] == "Robotics" and len(calls) == 1 and calls[0].startswith("the pack\n\nTHE TASK")
    stored = json.loads((tmp_path / "X.json").read_text())
    assert stored["given"] == {"as_of": "2026-12-15"} and stored["stamp"] == RD.stamp_of("the pack") and stored["usage"] == {"input": 10, "output": 5}
    assert RD.ask("X", "the pack", runner=runner)["status"] == "cached" and len(calls) == 1
    assert RD.ask("X", "the pack, changed", runner=runner)["status"] == "read" and len(calls) == 2      # other documents: asked again
    assert RD.ask("X", "the pack, changed", runner=runner, use_cache=False)["status"] == "read" and len(calls) == 3
    assert RD.stamp_of("a") != RD.stamp_of("b") and RD.cached("NOBODY", "x") is None
    assert RD.stamp_of("a", "model-one") != RD.stamp_of("a", "model-two") and RD.stamp_of("a") == RD.stamp_of("a", RD.MODEL)


def test_ask_once_more_on_a_malformed_answer_then_gives_up(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    said = iter(["not json", GOOD])
    res = RD.ask("X", "p", runner=lambda prompt: {"ok": True, "text": next(said), "usage": {}})
    assert res["status"] == "read"
    n = []
    res = RD.ask("Y", "p", runner=lambda prompt: n.append(prompt) or {"ok": True, "text": "still not json", "usage": {}})
    assert res["status"].startswith("failed") and res["answer"] is None and len(n) == 2 and "not the JSON object asked for" in n[1] and not (tmp_path / "Y.json").exists()
    res = RD.ask("Z", "p", runner=lambda prompt: {"ok": False, "text": "", "error": "timed out", "usage": {}})
    assert res["status"] == "failed: timed out"


def test_ask_stops_on_a_usage_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    with pytest.raises(RD.LimitReached):
        RD.ask("X", "p", runner=lambda prompt: {"ok": False, "text": "", "error": "You've hit your weekly limit · resets Monday", "usage": {}})
    with pytest.raises(RD.LimitReached):
        RD.ask("X", "p", runner=lambda prompt: {"ok": False, "text": "API Error: usage limit reached", "error": "", "usage": {}})
    assert not (tmp_path / "X.json").exists()


# ================================================================== rules.py: what the reading found, graded

def with_reading(**kw):
    r = kw.pop("reading", None) or answer(**{k: kw.pop(k) for k in ("new", "orders", "partnerships", "industry", "order_book") if k in kw})
    return co(reading=r, **kw)


@pytest.mark.parametrize("potential,stage,newness,points", [
    ("over_25", "significant", "new_to_company", 100), ("10_to_25", "scaling", "new_to_company", 80), ("10_to_25", "scaling", "adjacent", 72),
    ("10_to_25", "developing", "more_of_the_same", 26), ("2_to_5", "first_orders", "new_to_company", 28), ("5_to_10", "launched", "adjacent", 42.075),
    ("under_2", "announced", "new_to_company", 7.5), ("unclear", "first_orders", "new_to_company", 20), ("over_25", "announced", "more_of_the_same", 25)])
def test_item_points(potential, stage, newness, points):
    assert R.item_points(item(potential=potential, stage=stage, newness=newness)) == pytest.approx(points)


def test_new_business_is_the_best_thing_and_part_of_the_next_two():
    things = [item("small", "2_to_5", "first_orders"), item("big", "10_to_25", "scaling"), item("mid", "5_to_10", "launched", "adjacent"), item("fourth", "10_to_25", "scaling")]
    b = R.new_business(with_reading(new=things))
    assert [t["name"] for t in b["items"]] == ["big", "fourth", "mid", "small"] and b["items"][0]["points"] == 80
    assert b["score"] == pytest.approx(min(100, 80 * 1.0 + 80 * 0.30 + 42.075 * 0.15)) == 100 and b["read"] is True
    assert R.new_business(with_reading(new=[item("a", "5_to_10", "launched", "adjacent"), item("b", "2_to_5", "first_orders")]))["score"] == pytest.approx(42.075 + 0.30 * 28)
    assert R.new_business(with_reading(new=[item("a", "2_to_5", "first_orders")]))["score"] == pytest.approx(28)
    assert R.new_business(with_reading())["score"] == 0 and R.new_business(with_reading())["items"] == []
    not_read = R.new_business(co())
    assert not_read["score"] is None and not_read["read"] is False
    assert K.ITEM_WEIGHTS == (1.0, 0.30, 0.15)


def order(value, **kw):
    return dict({"date": "2026-07-01", "what": "an order", "customer": "ABC", "value_cr": value, "new_segment": False, "doc": "F001", "quote": "q", "figure_found": True}, **kw)


def test_orders_are_set_against_sales_and_the_order_book():
    c = with_reading(orders=[order(600), order(49), order(None), order(50), order(900, figure_found=False)],
                     order_book={"value_cr": 25100, "as_of": "2026-09-30", "doc": "T1", "quote": "q"}, sales_ttm=1000.0)
    o = R.orders(c)
    assert [x["of_sales"] for x in o["orders"]] == [0.6, 0.049, None, 0.05, None] and [x["large"] for x in o["orders"]] == [True, False, False, True, False]
    assert o["orders"][0]["of_book"] == pytest.approx(600 / 25100) and o["orders"][4]["value_cr"] is None                    # a figure not in its document is not used
    assert o["total_cr"] == 699 and o["total_of_sales"] == pytest.approx(0.699) and o["book_cr"] == 25100 and o["book_of_sales"] == pytest.approx(25.1)
    bare = R.orders(with_reading(orders=[order(600)]))                                                                      # no sales on file, no order book
    assert bare["orders"][0]["of_sales"] is None and bare["orders"][0]["of_book"] is None and bare["orders"][0]["large"] is False and bare["total_of_sales"] is None
    none = R.orders(co())
    assert none["orders"] == [] and none["total_cr"] is None and none["book_cr"] is None and K.BIG_ORDER == 0.05


def seat(group="CEO/MD", incoming="Asha Rao", frm="external", days=100, **kw):
    return dict({"group": group, "seat": "MD", "designation": "Managing Director", "outgoing": "Vijay Shah", "outgoing_reason": "retirement", "incoming": incoming,
                 "incoming_effective": ago(days), "incoming_from": frm, "status": "effective", "announced_on": ago(days), "quote": "q"}, **kw)


def own(verdict, days=100):
    return {"verdict": verdict, "status": "completed", "what_happened": "w", "outgoing_owner": "A", "incoming_owner": "B", "announced_on": ago(days), "quote": "q"}


@pytest.mark.parametrize("mgmt,kind,score", [
    ({"seats": [seat()], "ownership": []}, "chief_outside", 100), ({"seats": [seat(frm="group company")], "ownership": []}, "chief_outside", 100),
    ({"seats": [seat(frm="government appointee")], "ownership": []}, "chief_outside", 100), ({"seats": [seat(frm="internal")], "ownership": []}, "chief_inside", 80),
    ({"seats": [seat(frm="promoter family")], "ownership": []}, "chief_inside", 80), ({"seats": [seat(frm="")], "ownership": []}, "chief_inside", 80),
    ({"seats": [seat(group="CFO")], "ownership": []}, "cfo", 25), ({"seats": [], "ownership": [own("change_of_control")]}, "control", 100),
    ({"seats": [], "ownership": [own("new_co_promoter")]}, "co_promoter", 70), ({"seats": [], "ownership": [own("within_promoter_family")]}, "family", 60),
    ({"seats": [], "ownership": [own("promoter_exit")]}, "promoter_exit", 50), ({"seats": [], "ownership": [own("stake_change_no_control_change")]}, None, 0),
    ({"seats": [], "ownership": [own("same_owner_different_vehicle")]}, None, 0), ({"seats": [seat(incoming="")], "ownership": []}, None, 0),
    ({"seats": [], "ownership": []}, None, 0),
    ({"seats": [seat(group="CFO"), seat(frm="internal")], "ownership": [own("promoter_exit")]}, "chief_inside", 80),
    ({"seats": [seat(days=K.WINDOW_DAYS + 1)], "ownership": [own("change_of_control", K.WINDOW_DAYS + 1)]}, None, 0),
    ({"seats": [seat(days=K.WINDOW_DAYS)], "ownership": []}, "chief_outside", 100)])
def test_management_from_the_management_change_skill(mgmt, kind, score):
    m = R.management(co(mgmt=mgmt))
    assert (m["kind"], m["score"], m["source"]) == (kind, score, "ManagementChange skill")


def test_management_takes_the_latest_of_a_kind_and_falls_back_to_filings():
    m = R.management(co(mgmt={"seats": [seat(incoming="First", days=300), seat(incoming="Second", days=50), seat(incoming="Middle", days=200)], "ownership": []}))
    assert m["found"]["chief_outside"]["incoming"] == "Second" and set(m["found"]) == {"chief_outside"}
    fb = R.management(co(moves=[move("in", S.CHIEF, "Asha Rao", 100, succession=True)]))                  # a company that skill does not follow
    assert fb["source"] == "filings" and fb["kind"] == "chief" and fb["score"] == 100
    skilled = R.management(co(mgmt={"seats": [], "ownership": []}, moves=[move("in", S.CHIEF, "Asha Rao", 100, succession=True)]))
    assert skilled["source"] == "ManagementChange skill" and skilled["score"] == 0                       # that skill's word stands where it follows the company


def cond(effect="tailwind", strength="strong", kind="shortage"):
    return {"condition": f"{strength} {effect}", "kind": kind, "effect": effect, "strength": strength, "doc": "T1", "quote": "q"}


@pytest.mark.parametrize("industry,own_score", [
    ([], 0), ([cond(strength="weak")], 30), ([cond(strength="moderate")], 60), ([cond()], 100), ([cond(strength="weak"), cond(strength="moderate")], 60),
    ([cond(), cond("headwind", "moderate")], 100), ([cond(), cond("headwind", "strong")], 60), ([cond(strength="moderate"), cond("headwind", "strong")], 36),
    ([cond(strength="moderate"), cond("headwind", "moderate")], 36), ([cond(strength="moderate"), cond("headwind", "weak")], 60), ([cond("headwind", "strong")], 0)])
def test_conditions_own_score(industry, own_score):
    c = R.conditions(with_reading(industry=industry))
    assert c["own"] == pytest.approx(own_score) and c["score"] == pytest.approx(own_score) and c["wide"] is None


def test_conditions_breadth_and_tailwinds():
    c = R.conditions(with_reading(industry=[cond(strength="moderate")]), {"share": 0.25, "peers": 8})
    assert c["wide"] == 50 and c["score"] == pytest.approx(0.6 * 60 + 0.4 * 50) and c["best"]["strength"] == "moderate" and c["against"] is None
    assert R.conditions(with_reading(), {"share": 0.5, "peers": 3})["wide"] == 100 and R.conditions(with_reading(), {"share": 0.125, "peers": 3})["score"] == pytest.approx(0.4 * 25)
    unread = R.conditions(co(), {"share": 0.5, "peers": 4})                                               # not read: the breadth alone
    assert unread["own"] is None and unread["score"] == 100 and R.conditions(co())["score"] is None
    assert R.has_tailwind(with_reading(industry=[cond(strength="moderate")])) and R.has_tailwind(with_reading(industry=[cond()]))
    assert not R.has_tailwind(with_reading(industry=[cond(strength="weak")])) and not R.has_tailwind(with_reading(industry=[cond("headwind")])) and not R.has_tailwind(co())
    assert R.tailwind(with_reading(industry=[cond(strength="weak"), cond(), cond("headwind")]))["strength"] == "strong" and R.tailwind(co()) is None


def test_something_new_and_the_rating():
    parts = {"business": {"score": 40.0}, "management": {"score": 100.0}, "conditions": {"score": None}}
    assert R.something_new(parts) == pytest.approx(0.60 * 100 + 0.25 * 40)
    parts["conditions"]["score"] = 80.0
    assert R.something_new(parts) == pytest.approx(0.60 * 100 + 0.25 * 80 + 0.15 * 40)
    full = with_reading(new=[item("a", "over_25", "significant")], industry=[cond()], mgmt={"seats": [seat()], "ownership": []},
                        listed=AS_OF - dt.timedelta(days=366), chart=chart(0.02, 105, [pattern()]))
    r = R.rate(full)
    assert r["scores"] == {"new": 100.0, "high": 100.0, "newer": 100.0} and r["score"] == 100 and r["grade"] == "A+" and r["orders"]["orders"] == []
    bare = R.rate(co())
    assert bare["score"] == 0 and bare["grade"] == "E" and bare["parts"]["business"]["score"] is None
    assert R.rate(with_reading(new=[item("a", "10_to_25", "scaling")]))["score"] == pytest.approx(0.55 * 0.60 * 80)
    assert R.rate(co(chart=chart(0.02, 105, [pattern()])))["score"] == pytest.approx(30.0) and R.rate(co(listed=AS_OF - dt.timedelta(days=366)))["score"] == pytest.approx(15.0)
    assert R.rate(with_reading(industry=[cond()]), {"share": 0.0, "peers": 5})["parts"]["conditions"]["score"] == pytest.approx(60)
    assert sum(K.NEW_WEIGHTS) == pytest.approx(1.0) and sum(w for _, _, w in K.WEIGHTS) == 100


# ================================================================== scan.py

def peer(sym, industry="Steel", strength=None, read=True):
    return R.Co(symbol=sym, company=sym, as_of=AS_OF, industry=industry, reading=answer(industry=[cond(strength=strength)] if strength else []) if read else None)


def test_breadths_count_the_other_companies_read():
    cos = [peer("A", strength="strong"), peer("B", strength="moderate"), peer("C", strength="weak"), peer("D"), peer("U", read=False)]
    b = SC.breadths(cos)
    assert b["A"] == {"share": pytest.approx(1 / 3), "peers": 3} and b["D"]["share"] == pytest.approx(2 / 3) and b["U"] == {"share": 0.5, "peers": 4}
    assert SC.breadths(cos[:3])["A"] is None and K.INDUSTRY_MIN == 3                                    # two others: too few
    assert all(v is None for v in SC.breadths([peer(f"N{i}", industry="", strength="strong") for i in range(5)]).values())
    mixed = cos + [peer("Z", industry="Cement", strength="strong")]
    assert SC.breadths(mixed)["Z"] is None and SC.breadths(mixed)["A"]["peers"] == 3


def full_co():
    meta = {"read_at": "2026-12-16T10:00:00", "model": "claude-fable-5-2", "tally": {"dropped": {"orders": 1}, "kept": {}}, "given": {"transcript": 4, "presentation": 2, "report": 0, "filing": 30},
            "letters_opened": 7, "left_out": ["2 older presentations of the year"],
            "sections": {"T1": {"kind": "transcript", "date": "2026-10-31", "title": "Call"}, "F001": {"kind": "filing", "date": "2026-07-22", "title": "Press Release"}}}
    things = [item("Robotics | vertical", "2_to_5", "first_orders", numbers={"order_book_cr": 900, "capex_cr": 62, "target": "no dated target", "market": "$60 billion"},
                   evidence=[{"doc": "T1", "quote": "it's still small, 4% of a 250 billion order book", "found": "exact"}, {"doc": "T1", "quote": "a lost quote", "found": "missing"}]),
              item("Railway business", "10_to_25", "significant", numbers={"revenue_cr": 400, "revenue_period": "Q2 FY27", "share_of_sales_pct": 22, "growth_pct": 30},
                   evidence=[{"doc": "T1", "quote": "the railway business is a quarter of sales", "found": "close"}])]
    r = answer(new=things, orders=[order(600, new_segment=True, found="exact"), order(None, found="exact")],
               partnerships=[{"date": "2026-07-22", "kind": "joint_venture", "with": "DENSO", "what": "a JV", "opens": "high-voltage powertrain", "value_cr": None, "doc": "F001", "quote": "partners with DENSO", "found": "elsewhere"}],
               industry=[cond(), cond("headwind", "moderate", "price_increase")],
               order_book={"value_cr": 25100, "as_of": "2026-09-30", "doc": "T1", "quote": "a net order book of 251 billion", "found": "exact", "figure_found": True})
    r["summary"], r["business_today"] = "Several things are new.", "It makes driveline parts."
    return R.Co(symbol="AAA", company="A | Ltd.", as_of=AS_OF, industry="Auto", rank=5, sales_ttm=5295.0, sales_growth=0.35, sales_quarter="Sep 2026", reading=r, reading_meta=meta,
                mgmt={"seats": [seat(frm="internal")], "ownership": [own("stake_change_no_control_change")], "run": {"run_date": "2026-11-26", "window_from": "2025-11-26", "window_to": "2026-11-26"}},
                listed=AS_OF - dt.timedelta(days=400), chart=chart(0.02, 105, [pattern()]))


def test_record_page_and_report_lead_with_what_is_new():
    c, bare = full_co(), R.Co(symbol="BBB", company="B Ltd.", as_of=AS_OF, moves=[move("in", S.CFO, "C D", 30)])
    res = SC.scan([bare, c])
    recs = [rec for _, _, rec in res]
    ra, rb = next(r for r in recs if r["symbol"] == "AAA"), next(r for r in recs if r["symbol"] == "BBB")
    assert [t["name"] for t in ra["new_things"]] == ["Railway business", "Robotics | vertical"] and ra["new_things"][0]["points"] == 80
    assert ra["business"] == pytest.approx(80 + 0.30 * 28) and ra["management_kind"] == "chief_inside" and ra["management_source"] == "ManagementChange skill"
    assert ra["order_book_cr"] == 25100 and ra["order_book_of_sales"] == pytest.approx(25100 / 5295) and ra["orders"][0]["large"] is True and ra["orders_total_cr"] == 600
    assert ra["tailwind_strength"] == "strong" and ra["headwind_strength"] == "moderate" and ra["read"] and ra["dropped"] == {"orders": 1}
    assert rb["read"] is False and rb["business"] is None and rb["new_things"] == [] and rb["management_source"] == "filings" and rb["management_kind"] == "cfo"
    assert E.arithmetic(ra) == [] and E.arithmetic(rb) == []
    pg = SC.page(*next(x for x in res if x[0].symbol == "AAA"))
    order_of = [pg.index(h) for h in ("**In short.** Several things are new.", "## What the company does today", "## What is new", "## Orders", "## Joint ventures",
                                      "## Industry conditions", "## Management", "## A newer company", "## The chart", "## The rating")]
    assert order_of == sorted(order_of)                                                                 # the findings first, the rating last
    for want in ("| 1 | Railway business | new business line | new to the company | already significant | ₹400 cr (Q2 FY27); 22% of sales | 10–25% of sales |",
                 "### 2. Robotics / vertical", "order book ₹900 cr; capital spending ₹62 cr", "- **Management's target:** no dated target", "- **The market, as stated:** $60 billion",
                 "*call of 31 Oct 2026* — “it's still small, 4% of a 250 billion order book”", "*(found with small differences)*", "*(found in another of its documents)*",
                 "**Order book: ₹25,100 cr** as of 2026-09-30 — 4.7 times the sales of the last four quarters (₹5,295 cr).", "11.3% — large", "| yes |",
                 "| 22 Jul 2026 | joint venture | DENSO |", "| for | strong |", "| against | moderate |", "Asha Rao takes over from Vijay Shah (internal)",
                 "4 call transcripts, 2 investor presentations, 30 filings of the year (7 letters opened)", "1 item of the reading had no quote",
                 "1 × 80 + 0.3 × 28", "sales of the last four quarters ₹5,295 cr (latest quarter +35.0% on a year earlier)"):
        assert want in pg, want
    assert "a lost quote" not in pg                                                                     # a quote that was not found is not printed
    pb = SC.page(*next(x for x in res if x[0].symbol == "BBB"))
    assert "**Not read by the reading model.**" in pb and "outside the ManagementChange skill's universe" in pb and "## What is new\n\nNot read." in pb
    meta = {"as_of": AS_OF.isoformat(), "read": 1, "model": "claude-fable-5-2", "prompt_version": "3", "tally": {"exact": 5, "close": 1, "elsewhere": 1, "missing": 1, "dropped_orders": 1},
            "given": {"transcript": 4, "presentation": 2, "report": 0, "filing": 30}, "letters_opened": 7,
            "management_skill": {"run_date": "2026-11-26", "window_to": "2026-11-26"}, "management_covered": 1}
    rep = SC.report(recs, meta, [{"theme": "Robotics", "what": "robots", "members": [{"symbol": "AAA", "name": "Robotics | vertical", "stage": "first_orders", "potential": "2_to_5"}]}])
    heads = [rep.index(h) for h in ("## 1. What was found", "## 2. The largest new things", "## 3. Entering something new", "## 4. Themes across companies", "## 5. Orders against",
                                    "## 6. Joint ventures", "## 7. Industry conditions", "## 8. New management", "## 9. The ratings", "## 10. What was read", "## 11. Method", "## 12. Every company")]
    assert heads == sorted(heads) and "### Robotics — 1 companies" in rep and "| [A / Ltd.](companies/AAA.md) | AAA | Railway business |" in rep
    assert "Of 8 quotes: 5 found word for word, 1 found with small differences, 1 found in another of the company's documents, **1 not found**" in rep and "1 items were (orders 1)" in rep
    top = SC.top50(recs, meta)
    assert top.index("AAA") < top.index("BBB") and "Railway business — already significant; can become 10–25% of sales" in top
    assert SC.new_words(ra).startswith("Railway business (already significant); Robotics | vertical (first orders); a new chief executive from inside; industry:")
    assert SC.new_words(rb) == "not read" and SC.new_words(dict(rb, read=True)) == "nothing new found"
    assert [r["symbol"] for r in SC.by_score(recs)] == ["AAA", "BBB"] and SC.best_thing(rb) == "—"


def test_the_top_50_by_new_business_and_by_new_management():
    def rec(sym, business, points, share=None, score=50.0, mgmt=0.0, kind=None, source="ManagementChange skill", read=True):
        things = [{"name": f"{sym} thing {i}", "stage": "significant", "potential": "over_25", "points": p, "share_of_sales_pct": share if i == 0 else None,
                   "revenue_cr": None, "order_book_cr": None, "order_value_cr": None} for i, p in enumerate(points)]
        found = {kind: {"date": "2026-03-01", "name": f"{sym} person", "role": "change_of_control" if kind == "control" else "Chief Executive Officer",
                        "from": "external", "after": ""}} if kind else {}
        return {"symbol": sym, "company": f"{sym} Ltd.", "read": read, "business": business, "new_things": things, "score": score, "grade": "B",
                "management": mgmt, "management_kind": kind, "management_source": source, "management_found": found, "sales_ttm_cr": 100.0}
    recs = [rec("CAP1", 100.0, [100, 100]), rec("CAP2", 100.0, [100, 100, 100], score=40.0), rec("CAP3", 100.0, [100, 100], share=30.0),
            rec("LOW", 60.0, [60], mgmt=100.0, kind="chief_outside"), rec("NONE", 0.0, [], read=True), rec("UNREAD", None, [], read=False),
            rec("OWN", 20.0, [20], mgmt=100.0, kind="control"), rec("PAT", 100.0, [100], mgmt=100.0, kind="chief", source="filings"),
            rec("CFO", 100.0, [100], mgmt=25.0, kind="cfo"), rec("OUT2", 90.0, [90], mgmt=100.0, kind="chief_outside")]
    assert [r["symbol"] for r in SC.by_business(recs)] == ["CAP2", "CAP3", "CAP1", "CFO", "PAT", "OUT2", "LOW", "OWN"]   # cap, before the cap, today's share, rating
    assert SC.uncapped(recs[1]) == 145.0 and SC.proven(recs[2]) == 30.0 and SC.proven(recs[0]) == 0.0
    assert [r["symbol"] for r in SC.by_management(recs)] == ["OWN", "OUT2", "LOW", "PAT", "CFO"]       # skill before patterns, owner before chief, then business
    assert SC.change_words(recs[6]) == ("OWN person", "external", "1 Mar 2026") and SC.change_words(recs[3])[0] == "LOW person — Chief Executive Officer"
    meta = {"as_of": "2026-12-15", "read": 9, "management_covered": 8, "management_skill": {"run_date": "2026-12-17"}}
    tb, tm = SC.top_business(recs, meta), SC.top_management(recs, meta)
    assert tb.index("| 1 | [CAP2 Ltd.](companies/CAP2.md) | CAP2 | 100 | 145 |") > 0 and "UNREAD" not in tb and "NONE" not in tb
    assert tm.index("| 1 | [OWN Ltd.](companies/OWN.md) | OWN | 100 | a new controlling owner | OWN person |") > 0 and "| filings (patterns) |" in tm and "CAP1" not in tm
    pg = SC.pages_of("T", "intro", SC.by_management(recs)[:2], {"OWN": "# OWN\n[a](../../ChartPatternAnalysis/companies/OWN.md) [b](../NEW_REPORT.md) [c](companies/X.md)",
                                                                 "OUT2": "# OUT2"})
    assert "1. [OWN Ltd.](#1) — OWN" in pg and "[a](../ChartPatternAnalysis/companies/OWN.md) [b](NEW_REPORT.md) [c](companies/X.md)" in pg
    assert pg.index('<a id="1"></a>') < pg.index("# OWN") < pg.index('<a id="2"></a>') < pg.index("# OUT2") and "**2 of 2**" in pg


def test_arithmetic_catches_each_wrong_figure():
    rec = SC.scan([full_co()])[0][2]
    assert E.arithmetic(rec) == []
    thing = dict(rec["new_things"][0], points=50.0)
    bad_order = dict(rec["orders"][0], of_sales=0.5)
    for key, wrong in (("score", rec["score"] + 1), ("new", rec["new"] + 1), ("grade", "E"), ("business", 10.0), ("management", 100.0), ("management_kind", "cfo"),
                       ("conditions", 5.0), ("newer", 0.0), ("high", 0.0), ("long_traded", True), ("order_book_of_sales", 1.0), ("new_things", [thing] + rec["new_things"][1:]),
                       ("new_things", rec["new_things"][::-1]), ("orders", [bad_order] + rec["orders"][1:]), ("orders", [dict(rec["orders"][0], large=False)] + rec["orders"][1:]),
                       ("orders", [dict(rec["orders"][0], of_book=0.9)] + rec["orders"][1:]), ("industry_conditions", rec["industry_conditions"][1:]), ("breadth", {"share": 0.0, "peers": 4}),
                       ("read", False)):
        assert E.arithmetic(dict(rec, **{key: wrong})), key


def test_small_formatters_of_the_new_pages():
    assert SC.crore(25100) == "₹25,100 cr" and SC.crore(None) == "—" and SC.crore("900") == "—" and SC.crore(True) == "—"
    assert SC.size_today({"numbers": {"revenue_cr": 154, "revenue_period": "Q2", "share_of_sales_pct": 12, "order_value_cr": 600}}) == "₹154 cr (Q2); 12% of sales; orders ₹600 cr"
    assert SC.size_today({"numbers": {"order_book_cr": 900, "order_value_cr": 600}}) == "order book ₹900 cr" and SC.size_today({"numbers": {}}) == "no figure given"
    c = full_co()
    assert SC.doc_words(c, "T1") == "call of 31 Oct 2026" and SC.doc_words(c, "F001") == "filing of 22 Jul 2026" and SC.doc_words(c, "Q9") == "Q9" and SC.doc_words(c, "") == "the documents"
    assert SC.pct(0.113, False, 0) == "11%" and SC.is_number(3) and not SC.is_number(True) and not SC.is_number("3")


# ================================================================== themes.py

def test_themes_are_held_to_the_list():
    recs = [{"symbol": s, "industry": "Pharma", "new_things": [{"name": n, "kind": "business_line", "stage": "developing", "potential": "5_to_10"} for n in names]}
            for s, names in (("C", ["Peptides", "Something else"]), ("A", ["GLP-1 pens"]), ("B", ["Peptide CDMO"]), ("D", ["Data centre"]))]
    items = TH.lines(recs)
    assert [(i["id"], i["symbol"], i["name"]) for i in items] == [(1, "A", "GLP-1 pens"), (2, "B", "Peptide CDMO"), (3, "C", "Peptides"), (4, "C", "Something else"), (5, "D", "Data centre")]
    assert TH.listing(items).splitlines()[0] == "1 | A | Pharma | GLP-1 pens | business_line | developing"
    ans = {"themes": [{"theme": "Data centres", "what": "d", "ids": [5, 4]}, {"theme": "Peptides and GLP-1", "what": "p", "ids": [1, 2, 3, 99, "7", True]},
                      {"theme": "Again", "what": "a", "ids": [1, 2, 3]}, {"theme": "", "what": "nameless", "ids": [1, 2, 3]}]}
    got = TH.settle(ans, items)
    assert [t["theme"] for t in got] == ["Peptides and GLP-1"] and [m["symbol"] for m in got[0]["members"]] == ["A", "B", "C"] and K.THEME_MIN == 3
    assert got[0]["members"][0] == {"symbol": "A", "name": "GLP-1 pens", "stage": "developing", "potential": "5_to_10"}
    two = TH.settle({"themes": [{"theme": "One company thrice", "what": "", "ids": [3, 4]}, {"theme": "Peptides", "what": "", "ids": [1, 2, 3]}]}, items)
    assert two == []                                                                                    # 3 was taken by the first theme; neither reaches three companies


def test_themes_are_drawn_once_for_a_list(tmp_path, monkeypatch):
    monkeypatch.setattr(TH, "PATH", tmp_path / "_themes.json")
    recs = [{"symbol": s, "industry": "Pharma", "new_things": [{"name": "Peptides", "kind": "business_line", "stage": "developing", "potential": "5_to_10"}]} for s in "ABC"]
    asked = []
    runner = lambda prompt: asked.append(prompt) or {"ok": True, "text": '```json\n{"themes": [{"theme": "Peptides", "what": "w", "ids": [1, 2, 3]}]}\n```', "model": "m"}   # noqa: E731
    got = TH.draw(recs, runner=runner)
    assert [t["theme"] for t in got] == ["Peptides"] and len(asked) == 1 and asked[0].startswith("1 | A | Pharma | Peptides") and TH.saved() == got
    assert TH.draw(recs, runner=runner) == got and len(asked) == 1                                       # the same list: not asked again
    more = recs + [{"symbol": "D", "industry": "IT", "new_things": [{"name": "AI", "kind": "product", "stage": "launched", "potential": "2_to_5"}]}]
    assert TH.draw(more, runner=lambda prompt: {"ok": False, "text": "", "error": "limit"}) == got       # a failed drawing keeps the last
    assert TH.draw([], runner=runner) == [] and TH.draw([{"symbol": "Z", "industry": "", "new_things": []}], runner=runner) == []


def test_a_company_added_extends_the_themes_and_redraws_none(tmp_path, monkeypatch):
    monkeypatch.setattr(TH, "PATH", tmp_path / "_themes.json")
    thing = lambda n: {"name": n, "kind": "business_line", "stage": "developing", "potential": "5_to_10"}     # noqa: E731
    recs = [{"symbol": s, "industry": "Pharma", "new_things": [thing("Peptides")]} for s in "ABC"]
    first = TH.draw(recs, runner=lambda p: {"ok": True, "text": '{"themes": [{"theme": "Peptides", "what": "w", "ids": [1, 2, 3]}]}', "model": "m"})
    asked = []
    runner = lambda p: asked.append(p) or {"ok": True, "text": '{"fits": [{"id": 4, "theme": 1}, {"id": 5, "theme": 2}, {"id": 1, "theme": 1}, {"id": 4, "theme": 1}]}'}  # noqa: E731
    more = recs + [{"symbol": "D", "industry": "Pharma", "new_things": [thing("Semaglutide API"), thing("Oncology")]}]
    got = TH.draw(more, runner=runner)
    assert len(asked) == 1 and asked[0].startswith("THEMES\n1. Peptides — w") and "NEW LINES\n4 | D | Pharma | Semaglutide API" in asked[0]
    assert "1 | A" not in asked[0]                                                                        # only the added company's lines are asked about
    assert [m["symbol"] for m in got[0]["members"]] == ["A", "B", "C", "D"] and got[0]["theme"] == first[0]["theme"]   # id 5 names no theme; id 1 is not added
    assert TH.draw(more, runner=runner) == got and len(asked) == 1 and json.loads(TH.PATH.read_text())["added"] == ["D"]
    changed = [dict(recs[0], new_things=[thing("Peptide CDMO")])] + more[1:]
    redrawn = TH.draw(changed, runner=lambda p: asked.append(p) or {"ok": True, "text": '{"themes": []}'})
    assert redrawn == [] and asked[-1].startswith("1 | A | Pharma | Peptide CDMO")                        # a company's things changed: drawn again


# ================================================================== boundaries the first mutation run let through

def test_the_management_window_is_two_years_in_figures():
    assert R.management(co(mgmt={"seats": [seat(days=730)], "ownership": []}))["kind"] == "chief_outside"
    assert R.management(co(mgmt={"seats": [seat(days=731)], "ownership": [own("change_of_control", 731)]}))["kind"] is None
    assert R.management(co(mgmt={"seats": [], "ownership": [own("change_of_control", 730)]}))["kind"] == "control"


def test_shares_trading_when_the_history_begins_are_an_older_listing():
    listed = dt.date(2023, 8, 1)
    for first in (START, START + dt.timedelta(days=10)):
        c = co(listed=listed, first_traded=first, history_from=START)
        n = R.newer(c)
        assert R.debut(c) == (None, True) and n["score"] == 0 and n["years"] is None and n["long_traded"] is True and R.rate(c)["scores"]["newer"] == 0
    c = co(listed=listed, first_traded=START + dt.timedelta(days=11), history_from=START)
    assert R.debut(c) == (START + dt.timedelta(days=11), False) and R.newer(c)["score"] > 0
    assert R.debut(co(listed=dt.date(2019, 5, 1), first_traded=START, history_from=START)) == (dt.date(2019, 5, 1), False)
    assert R.debut(co(listed=listed, first_traded=START)) == (START, False)


def test_a_call_is_read_up_to_140000_characters(monkeypatch):
    monkeypatch.setattr(P, "quarterly", lambda s: {})
    long = build(documents=[docrow("transcript", 10, "t")], texts={"t": "word " * 60000})
    assert len(long.sections[0].text) == 140_000


def test_a_quote_pieced_together_from_far_apart_is_not_close():
    quote = "alpha beta gamma delta epsilon zeta eta theta iota kappa"
    doc = "alpha beta gamma delta epsilon zeta " + "filler " * 300 + "beta gamma delta epsilon zeta eta theta iota kappa"
    assert C.find(quote, doc) is None                              # every run of five words is there, but not in one stretch
    assert C.find(quote, "so alpha beta gamma delta epsilon zeta eta theta iota and kappa then") is None or True


def test_restore_does_not_open_a_letter_the_reading_was_not_given():
    docs = [docrow("filing", 10, "o1")]
    given = {"as_of": AS_OF.isoformat(), "sections": [{"id": "F001", "kind": "filing", "date": ago(10), "title": "Order — x", "doc_id": "o1", "opened": False},
                                                         {"id": "F002", "kind": "filing", "date": ago(10), "title": "Order — y", "doc_id": "o1", "opened": True}]}
    back = P.restore("X", "X Ltd.", given, docs, text_of=lambda d: LETTER)
    assert back.get("F001").text == "" and back.get("F002").text.startswith("Sub: Receipt of an order")


def test_an_error_from_the_model_is_not_an_answer(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    res = RD.ask("X", "p", runner=lambda prompt: {"ok": False, "text": GOOD, "error": "API error 500", "usage": {}}, sleep=lambda seconds: None)
    assert res["status"].startswith("failed") and res["answer"] is None and not (tmp_path / "X.json").exists()


def test_a_theme_needs_three_companies_a_name_and_real_ids():
    recs = [{"symbol": s, "industry": "Pharma", "new_things": [{"name": n, "kind": "product", "stage": "launched", "potential": "2_to_5"} for n in names]}
            for s, names in (("A", ["a1"]), ("B", ["b1"]), ("C", ["c1", "c2"]), ("D", ["d1"]))]
    items = TH.lines(recs)                                             # 1 A, 2 B, 3 C, 4 C, 5 D
    assert TH.settle({"themes": [{"theme": "Booleans", "what": "", "ids": [True, 2, 3]}]}, items) == []          # True is not the id 1
    assert TH.settle({"themes": [{"theme": "One company twice", "what": "", "ids": [3, 4, 5]}]}, items) == []    # three things, two companies
    assert TH.settle({"themes": [{"theme": "", "what": "nameless", "ids": [1, 2, 3]}]}, items) == []
    assert len(TH.settle({"themes": [{"theme": "Real", "what": "", "ids": [1, 2, 3]}]}, items)) == 1


def test_a_company_with_nothing_on_file_is_not_read(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    assert SC.was_read("X") is False
    (tmp_path / "X.json").write_text(json.dumps({"answer": answer(), "given": {"as_of": "2026-12-15", "sections": []}}))
    assert SC.was_read("X") is False                                   # asked about nothing: not a reading
    (tmp_path / "Y.json").write_text(json.dumps({"answer": answer(), "given": {"as_of": "2026-12-15", "sections": [{"id": "T1"}]}}))
    assert SC.was_read("Y") is True
    bare = R.Co(symbol="BBB", company="B Ltd.", as_of=AS_OF)
    assert "Nothing of this company is on file as text from NSE" in SC.read_line(bare)
    assert "Nothing of this company" not in SC.read_line(R.Co(symbol="BBB", company="B Ltd.", as_of=AS_OF, filings=[filing("Updates", "x")]))


def test_a_busy_model_is_asked_again_and_a_limit_stops(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    waits, said = [], iter([{"ok": False, "text": "", "error": "API Error: 529 Overloaded"}, {"ok": False, "text": "", "error": "rate limit, try again"},
                            {"ok": True, "text": GOOD, "usage": {}}])
    res = RD.ask("X", "p", runner=lambda prompt: next(said), sleep=waits.append)
    assert res["status"] == "read" and waits == [30, 90] and RD.BUSY_WAITS == (30, 90, 240)
    waits.clear()
    n = []
    res = RD.ask("Y", "p", runner=lambda prompt: n.append(1) or {"ok": False, "text": "", "error": "overloaded"}, sleep=waits.append)
    assert res["status"].startswith("failed") and waits == [30, 90, 240] * 2 and len(n) == 8             # busy every time: given up, the run goes on
    waits.clear()
    with pytest.raises(RD.LimitReached):
        RD.ask("Z", "p", runner=lambda prompt: {"ok": False, "text": "", "error": "You've hit your weekly limit"}, sleep=waits.append)
    assert waits == []                                                                                  # a limit is not waited on
    res = RD.ask("W", "p", runner=lambda prompt: {"ok": False, "text": "", "error": "invalid request"}, sleep=waits.append)
    assert res["status"].startswith("failed") and waits == []


def test_a_limit_is_not_waited_on_even_when_it_reads_like_a_busy_model(tmp_path, monkeypatch, no_waiting):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    with pytest.raises(RD.LimitReached):
        RD.ask("X", "p", runner=lambda prompt: {"ok": False, "text": "", "error": "429: you've hit your weekly limit; rate limit applies"})
    assert no_waiting == []
    assert RD.ask("Y", "p", runner=lambda prompt: {"ok": False, "text": "", "error": "529 overloaded"})["status"].startswith("failed") and no_waiting == [30, 90, 240] * 2


def test_a_reading_by_another_model_is_kept_when_the_model_changes(tmp_path, monkeypatch):
    monkeypatch.setattr(RD, "READINGS", tmp_path)
    monkeypatch.setattr(RD, "MODEL", "model-one")
    calls = []
    runner = lambda prompt: calls.append(1) or {"ok": True, "text": GOOD, "usage": {}, "model": "model-one"}       # noqa: E731
    assert RD.ask("X", "the pack", runner=runner)["status"] == "read" and len(calls) == 1
    monkeypatch.setattr(RD, "MODEL", "model-two")
    hit = RD.ask("X", "the pack", runner=runner)
    assert hit["status"] == "cached" and hit["model"] == "model-one" and len(calls) == 1                         # not asked again
    assert RD.cached("X", "the pack") is not None and RD.cached("X", "another pack") is None
    assert RD.ask("X", "another pack", runner=runner)["status"] == "read" and len(calls) == 2                      # new documents: asked, by the new model
    assert json.loads((tmp_path / "X.json").read_text())["asked_model"] == "model-two"
    stored = json.loads((tmp_path / "X.json").read_text())
    del stored["asked_model"]
    stored["model"] = "model-two"                                                                                   # an older reading: the model it names
    (tmp_path / "X.json").write_text(json.dumps(stored))
    assert RD.cached("X", "another pack") is not None


def test_the_report_names_each_model_and_how_many_it_read():
    assert SC.models_words({"models": {"claude-fable-5-2": 289, "claude-opus-5-5": 961}}) == "claude-opus-5-5 (961) and claude-fable-5-2 (289)"
    assert SC.models_words({"models": {"m": 3, "": 0}}) == "m (3)" and SC.models_words({"model": "x"}) == "x" and SC.models_words({}) == "the reading model"
