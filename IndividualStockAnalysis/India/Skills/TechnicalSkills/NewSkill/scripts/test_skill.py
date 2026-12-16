"""Tests of the NewSkill: the patterns over words, the reading of top seats, each rule and the rating.

    python3 -m pytest -q test_skill.py
"""
import datetime as dt
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import config as K          # noqa: E402
import evaluate as E        # noqa: E402
import extract as X         # noqa: E402
import rules as R           # noqa: E402
import scan as SC           # noqa: E402
import seats as S           # noqa: E402
import text as T            # noqa: E402

AS_OF = dt.date(2026, 12, 15)


def ago(days: int) -> str:
    return (AS_OF - dt.timedelta(days=days)).isoformat()


def doc(kind="transcript", days=30, ident="1", **counts):
    return dict({"symbol": "X", "kind": kind, "date": ago(days), "id": ident, "sentences": 300, "product": 0, "share": 0,
                 "shortage": 0, "price": 0, "technology": 0}, **counts)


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

def test_sentences_join_lines_and_drop_questions_and_fragments():
    text = ("We launched two new products in the quarter and they have\nbeen received very well by the trade.\n\n"
            "Have you taken any price increase in the quarter gone by, sir?\n\nPage 3 of 19\n\n"
            "Rs. 205 crores was the revenue for the quarter against Rs. 190 crores a year ago. Mr. Rao will now take questions from here.")
    ss = T.sentences(text)
    assert ss[0] == "We launched two new products in the quarter and they have been received very well by the trade."
    assert not any(s.endswith("?") for s in ss)
    assert not any("Page 3" in s for s in ss)
    assert "Rs. 205 crores was the revenue for the quarter against Rs. 190 crores a year ago." in ss      # "Rs." does not end it
    assert ss[-1].startswith("Mr. Rao will now")


def test_sentences_keep_every_character_of_the_text():
    text = ("The company launched its new brand through a subsidiary (Novel Jewels Ltd.) This trend of launching new formats "
            "continued through the year. He said, “We launched two new products in the quarter.” The response was strong across all of our markets.")
    ss = T.sentences(text)
    assert " ".join(ss) == text                                   # nothing dropped where a bracket or a quote closes a sentence
    assert ss[0].endswith("(Novel Jewels Ltd.)") and ss[2].endswith("quarter.”") and len(ss) == 4


def test_sentences_length_limits():
    short, long = "A" * (T.MIN_CHARS - 2) + ".", "Word " * 200 + "end."
    assert T.sentences(short) == [] and T.sentences(long) == []
    ok = "B" * (T.MIN_CHARS - 1) + "."
    assert T.sentences(ok) == [ok]
    assert T.sentences("a word broken over a line is joined when sen-\ntences are cut from the page.")[0].count("sentences") == 1


# ------------------------------------------------------------------ text.py: a new product

@pytest.mark.parametrize("s", [
    "We have introduced various new models of chair and cabinet in the furniture segment.",
    "In the last 6 months, we have successfully launched 2 products and tested them.",
    "Two new launches during the quarter appealed to the consumers significantly.",
    "The newly launched brand has done well in the southern markets this year.",
    "We commercialized three molecules in the US market during this quarter.",
    "This engagement is one of the earliest implementations of our new platform.",
])
def test_product_sentences(s):
    assert T.is_product(s) and T.PRODUCT in T.topics(s)


@pytest.mark.parametrize("s", [
    "We added twelve new stores and four new customers during the quarter.",
    "There were no new products in this quarter from our side at all.",
    "We are yet to launch the product in the domestic market as of now.",
    "Value of new business grew and the new business premium was up in the year.",
    "We plan to launch 170 showrooms across the country in the coming year.",
    "The new plant was commissioned and the new capacity is now available.",
    "We have not launched anything in the category so far this year.",
])
def test_not_product_sentences(s):
    assert not T.is_product(s) and T.PRODUCT not in T.topics(s)


def test_share_of_sales_needs_a_share_not_a_growth_rate():
    yes = "The share of sales on new products for the year stands at 24% as against 14% last year."
    also = "New products contributed 18% of revenue this quarter, which is encouraging."
    no = "Revenue increased 37.1% on a year-on-year basis, driven by the new product launches."
    assert T.topics(yes) == (T.PRODUCT, T.SHARE) and T.percent(yes) == 24.0
    assert T.SHARE in T.topics(also) and T.percent(also) == 18.0
    assert T.topics(no) == (T.PRODUCT,)
    assert T.SHARE not in T.topics("Exports were 24% of sales in the year gone by for us.")        # not about a new product
    assert T.topics("Exports to new markets were 24% of sales in the year gone by.") == ()        # … whatever else is new
    assert T.topics("The weather was pleasant and the monsoon arrived on time this year.") == ()
    assert T.percent("no figure here") is None and T.percent("up 12.5 per cent") == 12.5


def test_planned():
    assert T.planned("We will launch the new model next year in the domestic market.")
    assert T.planned("Three new products are in the pipeline for the US market.")
    assert not T.planned("We launched the new model in October in the domestic market.")


# ------------------------------------------------------------------ text.py: industry conditions

@pytest.mark.parametrize("s", [
    "There is an acute shortage of timber in the South at this point.",
    "Demand is far ahead of supply in the pellets market right now.",
    "We are sold out for the next two years on the turbine side.",
    "The supply is tight and the demand-supply gap is widening further.",
    "Soda ash is in short supply globally and the market remains firm.",
    "Global supply tightness is supporting margins in the current quarter.",
    "We increased our output to 290,000 tonnes, which is fully sold out now.",
    "Supply constraints in global markets improved the competitiveness of our products.",
])
def test_shortage_sentences(s):
    assert T.is_shortage(s)


@pytest.mark.parametrize("s", [
    "We do not foresee any shortage of compressors this season for us.",
    "The chip shortage has eased considerably over the last two quarters.",
    "There is a shortage of skilled labour at the project sites today.",
    "Fund scarcity meant that the projects did not take off as planned.",
    "The supply shortage is getting normalized in the current quarter.",
    "There is no shortage of orders or of demand in this business.",
    "Severe short supply of certain key raw materials led to production delays.",
    "Skilled labour is in extreme short supply at all of our project sites.",
    "The rigs are in short supply with the oil prices high at this point.",
    "Because of these disruptions and shortages, we were around seventy percent.",
    "Our internal controls minimize product shortage and out-of-stock events.",
    "We are sold out to the story of the Indian Railways in every way.",
    "Every customer, every component shortage is being monitored at the top.",
])
def test_not_shortage_sentences(s):
    assert not T.is_shortage(s)


@pytest.mark.parametrize("s", [
    "We took a price increase of 3% in January across the portfolio.",
    "Realisations have improved by about 8% over the previous quarter.",
    "When industry utilization goes up, pricing power also improves for us.",
    "Steel prices have gone up by Rs. 2,000 a tonne since October.",
    "We have increased our prices twice in the last six months.",
    "Higher realizations helped the margins in the quarter under review.",
])
def test_price_up_sentences(s):
    assert T.is_price_up(s) and T.PRICE in T.topics(s)


@pytest.mark.parametrize("s", [
    "Raw material prices have gone up and that hurt us in this quarter.",
    "Commodity prices increased during the quarter after the events in West Asia.",
    "We were unable to take a price increase in a competitive market.",
    "There is no pricing power in the commodity end of the business.",
    "Fuel prices have risen and freight costs have moved up as well.",
    "Prices have fallen by about 5% over the previous quarter for us.",
    "Nobody expects us as a contract manufacturer to absorb all the price increases.",
    "This further reduced our pricing power and our ability to pass through costs.",
    "We were not able to pass on the price increases that happened in commodities.",
    "A diesel and petrol price hike is an event which will happen quickly now.",
    "Customers have agreed to accept the increased tariffs on the exports to the US.",
    "If we are getting a better pricing on the gold loan, we will go for it.",
    "But if the average price increases, then the capacity of the machines will fall.",
])
def test_not_price_up_sentences(s):
    assert not T.is_price_up(s)


def test_technology_sentences():
    assert T.is_technology("This is a disruptive technology that changes how underwriting is done.")
    assert T.is_technology("The technological shift from fixed speed to inverter machines is under way.")
    assert T.is_technology("The adoption of new technologies by customers is driving demand for us.")
    assert not T.is_technology("We have earmarked 500 crores towards new technologies and capacity.")
    assert not T.is_technology("Our cutting-edge technology team is based in Pune and Chennai.")


def test_topics_can_be_several_and_none():
    s = "There is an acute shortage of timber and prices have gone up sharply as a result."
    assert T.topics(s) == (T.SHORTAGE, T.PRICE)
    assert T.topics("Revenue for the quarter was Rs. 205 crores against Rs. 190 crores.") == ()


@pytest.mark.parametrize("h,want", [
    ('X Limited has informed the Exchange regarding a press release dated July 17, 2024, titled "Announcing the launch of Sangam World Malt Whisky in Indian Markets".', True),
    ('X has informed the Exchange regarding a press release titled "X Unveils India\'s First Zero Busbar Solar Cell".', True),
    ('X has informed the Exchange regarding a press release titled "X Launches 1.45 Lakh Sq. Ft. of Premium Workspaces".', False),
    ('X has informed the Exchange regarding a press release titled "X Launches Tower B with a Revenue Potential of Rs. 700 Crores".', False),
    ('X has informed the Exchange regarding a press release titled "X opens its 100th retail store in Gujarat".', False),
    ('X has informed the Exchange regarding a press release titled "X launches QIP to raise Rs. 500 crores".', False),
    ("X Limited has informed the Exchange about launch of new Products.", True),
    ("X Limited has informed the Exchange about the New Logo Launch", False),
    ('X has informed the Exchange regarding a press release titled "Q2 FY26 Results".', False),
])
def test_launch_title(h, want):
    assert T.launch_title(h) is want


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

def test_launches_subjects_titles_window_and_one_a_day():
    fs = [filing("Product launch", "X has informed the Exchange about Product launch", 10, "a"),
          filing("Press Release", 'X has informed the Exchange regarding a press release titled "X launches the new Model Z"', 10, "b"),   # same day
          filing("Adoption of new line(s) of business", "X", 20, "c"),
          filing("Press Release", 'X has informed the Exchange regarding a press release titled "X launches the new Model Y"', 40, "d"),
          filing("Press Release", 'X has informed the Exchange regarding a press release titled "Q2 results"', 50, "e"),
          filing("Outcome of Board Meeting", 'titled "X launches the new Model W"', 60, "f"),      # not a subject read by its title
          filing("Product launch", "X", K.WINDOW_DAYS + 1, "g"),                                     # before the window
          filing("Product launch", "X", K.WINDOW_DAYS, "h")]
    got = R.launches(co(filings=fs))
    assert sorted(f["ann_id"] for f in got) == ["a", "c", "d", "h"]


def test_talk_uses_the_first_kind_on_file():
    read = [doc("transcript", 30, "t1", product=4), doc("transcript", 200, "t2", product=2), doc("transcript", K.TALK_DAYS + 1, "t3", product=90),
            doc("presentation", 30, "p1", product=50), doc("report", 300, "r1", product=70)]
    assert R.talk(co(read=read), T.PRODUCT) == ("transcript", 3.0, 2)
    assert R.talk(co(read=read[3:]), T.PRODUCT) == ("presentation", 50.0, 1)
    assert R.talk(co(read=[doc("report", 600, "r0", product=10), doc("report", 250, "r1", product=70)]), T.PRODUCT) == ("report", 70.0, 1)
    assert R.talk(co(read=[doc("report", K.WINDOW_DAYS + 5, "r0", product=10)]), T.PRODUCT) is None
    assert R.talk(co(), T.PRODUCT) is None
    assert R.talk(co(read=[doc("transcript", K.TALK_DAYS, "t", product=6)]), T.PRODUCT) == ("transcript", 6.0, 1)


def test_product_evidence_is_the_better_of_filed_and_said():
    fs = [filing("Product launch", "X", 10 * i + 5, str(i)) for i in range(3)]            # 3 launches → 75
    said = [doc("transcript", 30, "t", product=6)]                                         # 6 a call → 80
    p = R.product(co(filings=fs, read=said, sales_growth=0.40))
    assert p["launches"] == 3 and p["filed"] == 75 and p["said"] == 80 and p["evidence"] == 80 and p["score"] == 80
    p = R.product(co(filings=fs, read=[doc("transcript", 30, "t", product=1)], sales_growth=0.40))
    assert p["said"] == 30 and p["evidence"] == 75
    p = R.product(co(filings=fs, sales_growth=0.40))
    assert p["said"] is None and p["talk"] is None and p["evidence"] == 75
    assert R.product(co(sales_growth=0.40))["score"] == 0


def test_product_talk_scale_depends_on_the_kind_of_document():
    assert R.product(co(read=[doc("report", 200, "r", product=10)], sales_growth=0.40))["said"] == 55
    assert R.product(co(read=[doc("report", 200, "r", product=27)], sales_growth=0.40))["said"] == 90
    assert R.product(co(read=[doc("presentation", 20, "p", product=3)], sales_growth=0.40))["said"] == 80
    assert R.product(co(read=[doc("presentation", 20, "p", product=1)], sales_growth=0.40))["said"] == 40
    assert R.product(co(read=[doc("transcript", 20, "p", product=3)], sales_growth=0.40))["said"] == 55
    assert R.product(co(read=[doc("transcript", 20, "p", product=15)], sales_growth=0.40))["said"] == 100


@pytest.mark.parametrize("g,factor", [(-0.20, 0.30), (0.0, 0.30), (0.10, 0.50), (0.175, 0.675), (0.25, 0.85), (0.40, 1.0), (0.90, 1.0), (None, 0.50)])
def test_product_is_scaled_by_how_it_sells(g, factor):
    fs = [filing("Product launch", "X", 10 * i + 5, str(i)) for i in range(6)]            # 6 launches → 100
    p = R.product(co(filings=fs, sales_growth=g))
    assert p["sells"] == pytest.approx(factor) and p["score"] == pytest.approx(100 * factor)


def test_mammoth_older_company_halves_the_product_score():
    fs = [filing("Product launch", "X", 10 * i + 5, str(i)) for i in range(6)]
    old, young = dt.date(2000, 1, 1), AS_OF - dt.timedelta(days=int(K.OLDER_YEARS * 365.25) - 30)
    assert R.product(co(filings=fs, sales_growth=0.40, rank=K.MAMMOTH_RANK, listed=old))["score"] == 50
    assert R.product(co(filings=fs, sales_growth=0.40, rank=K.MAMMOTH_RANK + 1, listed=old))["score"] == 100
    assert R.product(co(filings=fs, sales_growth=0.40, rank=1, listed=young))["score"] == 100
    assert R.product(co(filings=fs, sales_growth=0.40, rank=None, listed=old))["score"] == 100
    assert R.product(co(filings=fs, sales_growth=0.40, rank=1, listed=None))["score"] == 100
    assert R.mammoth_older(co(rank=1, listed=old)) and not R.mammoth_older(co(rank=1, listed=young))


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

def test_a_document_speaks_of_a_condition_from_two_sentences():
    read = [doc(ident="1", price=1), doc(ident="2", price=2), doc(ident="3", price=9),
            doc("transcript", K.TALK_DAYS + 1, "4", price=9), doc("presentation", 40, "5", price=2), doc("report", 250, "6", price=20)]
    c = co(read=read)
    assert R.says(c, "price") == 2 and R.says(c, "shortage") == 0                          # its calls only: not the presentation, not the report
    assert R.level(c, "price") == 50 and R.says_so(c, "price") and K.SAYS_SO == 50
    assert R.says(co(read=read[:2]), "price") == 1 and not R.says_so(co(read=read[:2]), "price")
    assert R.said_in(c)[0] == "transcript" and len(R.said_in(c)[1]) == 3
    assert R.says(co(read=read[4:]), "price") == 1 and R.said_in(co(read=read[4:]))[0] == "presentation"
    assert R.says(co(), "price") is None and R.level(co(), "price") is None and not R.says_so(co(), "price") and R.said_in(co()) is None


@pytest.mark.parametrize("n,score", [(0, 0), (1, 12.5), (2, 25), (4, 50), (6, 62.5), (8, 75), (15, 100), (40, 100)])
def test_with_only_an_annual_report_its_sentences_are_counted(n, score):
    c = co(read=[doc("report", 250, "r", shortage=n), doc("report", 600, "old", shortage=99)])
    got = R.conditions(c)
    assert R.says(c, "shortage") == n and got["own"] == score and got["kind"] == "report" and got["counts"]["shortage"] == n
    assert R.says_so(c, "shortage") is (n >= 4) and got["says_so"]["shortage"] is (n >= 4)


@pytest.mark.parametrize("n,score", [(0, 0), (1, 25), (2, 50), (3, 75), (4, 100), (5, 100)])
def test_conditions_own_score(n, score):
    read = [doc(ident=str(i), shortage=2 if i < n else 0) for i in range(5)]
    c = R.conditions(co(read=read))
    assert c["own"] == score and c["score"] == score and c["counts"]["shortage"] == n and c["wide"] is None


def test_conditions_takes_the_most_spoken_of_the_three():
    read = [doc(ident="1", shortage=2, technology=3), doc(ident="2", technology=2), doc(ident="3", price=1)]
    c = R.conditions(co(read=read))
    assert c["which"] == "technology" and c["counts"] == {"shortage": 1, "price": 0, "technology": 2} and c["own"] == 50


def test_conditions_margin_lower_halves_the_companys_own_words():
    read = [doc(ident=str(i), price=2) for i in range(4)]
    assert R.conditions(co(read=read, opm=10.0, opm_year_ago=11.0))["own"] == 100          # one point is within rounding
    assert R.conditions(co(read=read, opm=10.0, opm_year_ago=11.5))["own"] == 50
    assert R.conditions(co(read=read, opm=10.0, opm_year_ago=None))["own"] == 100
    assert R.conditions(co(read=read, opm=12.0, opm_year_ago=10.0))["margin_lower"] is False
    assert R.margin_lower(co(opm=5.0, opm_year_ago=6.01)) and not R.margin_lower(co(opm=None, opm_year_ago=6.0))


def test_conditions_breadth_and_weights():
    read = [doc(ident=str(i), price=2) for i in range(3)]                                  # own 75
    b = {"shortage": 0.10, "price": 0.25, "technology": 0.0, "peers": 8}
    c = R.conditions(co(read=read), b)
    assert c["wide_topic"] == "price" and c["wide"] == 50 and c["score"] == pytest.approx(0.6 * 75 + 0.4 * 50)
    assert R.conditions(co(read=read), {"shortage": 0.5, "price": 0.0, "technology": 0.0, "peers": 3})["wide"] == 100
    assert R.conditions(co(read=read), {"shortage": 0.125, "price": 0.0, "technology": 0.0, "peers": 3})["wide"] == 25
    none = R.conditions(co(), b)                                                           # nothing to read: the breadth alone
    assert none["own"] is None and none["counts"] is None and none["score"] == 50
    assert R.conditions(co())["score"] is None


# ------------------------------------------------------------------ rules.py: 2 a newer company

@pytest.mark.parametrize("years,score", [(0.5, 100), (2, 100), (5, 80), (8, 60), (11.5, 30), (15, 0), (30, 0)])
def test_newer(years, score):
    n = R.newer(co(listed=AS_OF - dt.timedelta(days=round(years * 365.25))))
    assert n["score"] == pytest.approx(score, abs=0.05) and n["years"] == pytest.approx(years, abs=0.01)


def test_newer_without_a_listing_date():
    assert R.newer(co())["score"] is None and R.rate(co())["scores"]["newer"] == 0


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

def test_something_new_the_best_counts_most():
    parts = {"product": {"score": 40.0}, "management": {"score": 100.0}, "conditions": {"score": None}}
    assert R.something_new(parts) == pytest.approx(0.60 * 100 + 0.25 * 40 + 0.15 * 0)
    parts["conditions"]["score"] = 80.0
    assert R.something_new(parts) == pytest.approx(0.60 * 100 + 0.25 * 80 + 0.15 * 40)
    assert sum(K.NEW_WEIGHTS) == pytest.approx(1.0) and sum(w for _, _, w in K.WEIGHTS) == 100


def test_rate_adds_the_parts_up():
    fs = [filing("Product launch", "X", 10 * i + 5, str(i)) for i in range(6)]
    c = co(filings=fs, sales_growth=0.40, moves=[move("in", S.CHIEF, "Asha Rao", 100, succession=True)],
           read=[doc(ident=str(i), price=2) for i in range(4)], listed=AS_OF - dt.timedelta(days=366), chart=chart(0.02, 105, [pattern()]))
    r = R.rate(c)
    assert r["parts"]["product"]["score"] == 100 and r["parts"]["management"]["score"] == 100 and r["parts"]["conditions"]["score"] == 100
    assert r["scores"] == {"new": 100.0, "high": 100.0, "newer": 100.0} and r["score"] == 100 and r["grade"] == "A+"
    assert r["read"] == {"transcript": 4, "presentation": 0, "report": 0}
    bare = R.rate(co())
    assert bare["score"] == 0 and bare["grade"] == "E"
    only_high = R.rate(co(chart=chart(0.02, 105, [pattern()])))
    assert only_high["score"] == pytest.approx(30.0)
    only_new = R.rate(co(moves=[move("in", S.CHIEF, "Asha Rao", 100, succession=True)]))
    assert only_new["scores"]["new"] == 60 and only_new["score"] == pytest.approx(0.55 * 60)
    only_newer = R.rate(co(listed=AS_OF - dt.timedelta(days=366)))
    assert only_newer["score"] == pytest.approx(15.0)
    assert R.rate(c, {"shortage": 0, "price": 0, "technology": 0, "peers": 5})["parts"]["conditions"]["score"] == pytest.approx(60)


# ------------------------------------------------------------------ extract.py

def test_read_counts_each_sentence_once_and_keeps_it():
    text = ("We launched two new products in the quarter and they did well.\n\n"
            "We launched two new products in the quarter and they did well.\n\n"
            "The share of sales on new products for the year stands at 24% of revenue for us.\n\n"
            "There is an acute shortage of timber and prices have gone up sharply as a result.\n\n"
            "Will you launch any new products in the next quarter, sir?")
    row, ev = X.read({"symbol": "X", "kind": "transcript", "date": "2026-11-01", "id": "7"}, text)
    assert (row["product"], row["share"], row["shortage"], row["price"], row["technology"]) == (2, 1, 1, 1, 0)
    assert row["sentences"] == 4 and len(ev) == 5
    share = next(e for e in ev if e["topic"] == T.SHARE)
    assert share["percent"] == 24.0 and share["sentence"].startswith("The share of sales")
    assert {e["planned"] for e in ev if e["topic"] == T.PRODUCT} == {0}
    assert all(e["symbol"] == "X" and e["id"] == "7" and e["kind"] == "transcript" for e in ev)


def test_read_of_a_filing_keeps_only_its_subject():
    letter = "Dear Sir,\n\nSub: Launch of the new Model Z in the\ndomestic market\n\nPursuant to Regulation 30 we launched new products."
    row, ev = X.read({"symbol": "X", "kind": "filing", "date": "2026-11-01", "id": "7"}, letter)
    assert ev == [] and row["subject"] == "Launch of the new Model Z in the domestic market" and row["product"] == 0
    assert X.subject("no subject line here") == ""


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


def test_breadths_leave_the_company_itself_out():
    cos = group(2, 2)
    b = SC.breadths(cos)
    assert b["S0"]["price"] == pytest.approx(1 / 3) and b["S3"]["price"] == pytest.approx(2 / 3) and b["S0"]["peers"] == 3
    assert b["S0"]["shortage"] == 0
    assert SC.breadths(group(2, 1))["S0"] is None                                          # two others: too few
    lone = R.Co(symbol="L", company="L", as_of=AS_OF, industry="", read=[doc(price=2)])
    assert SC.breadths(cos + [lone])["L"] is None
    empty = R.Co(symbol="E", company="E", as_of=AS_OF, industry="Steel")                   # nothing to read: not a peer, but has peers
    b = SC.breadths(cos + [empty])
    assert b["E"]["peers"] == 4 and b["E"]["price"] == 0.5 and b["S0"]["peers"] == 3


def test_scan_record_page_and_order():
    fs = [filing("Product launch", "X has informed the Exchange about Product launch", 10 * i + 5, str(i)) for i in range(6)]
    a = R.Co(symbol="AAA", company="A | Ltd.", as_of=AS_OF, industry="Steel", rank=5, filings=fs, sales_growth=0.40,
             moves=[move("in", S.CHIEF, "Asha Rao", 100, succession=True)], listed=AS_OF - dt.timedelta(days=400),
             read=[doc(ident="1", product=3)], evidence=[{"symbol": "AAA", "kind": "transcript", "date": ago(30), "id": "1",
                                                           "topic": "product", "planned": "0", "percent": "", "sentence": "We launched a new product."}],
             chart=chart(0.02, 105, [pattern()]))
    b = R.Co(symbol="BBB", company="B Ltd.", as_of=AS_OF)
    res = SC.scan([b, a])
    recs = [rec for _, _, rec in res]
    assert [r["symbol"] for r in SC.by_score(recs)] == ["AAA", "BBB"]
    ra = next(r for r in recs if r["symbol"] == "AAA")
    assert ra["best_new"] in ("product", "management") and ra["management_kind"] == "chief" and ra["high_state"] == "breakout"
    assert ra["launches"] == 6 and ra["talk_kind"] == "transcript" and ra["talk"] == 3.0 and ra["filings"] == 6
    assert SC.new_words(ra) == "a new product selling; a new chief executive"
    assert SC.new_words(next(r for r in recs if r["symbol"] == "BBB")) == "nothing new found"
    pg = SC.page(*next(x for x in res if x[0].symbol == "AAA"))
    assert "We launched a new product." in pg and "Asha Rao" in pg and "A new high off a properly formed base — 100 of 100" in pg
    assert E.arithmetic(ra) == [] and E.arithmetic(recs[0]) == []
    top = SC.top50(recs, {"as_of": AS_OF.isoformat()})
    assert top.index("AAA") < top.index("BBB") and "A / Ltd." in top
    rows = SC.top_rows(SC.by_score(recs), 1)
    assert len(rows) == 1 and rows[0][0] == 1 and rows[0][2] == "AAA"


def test_quotes_newest_first_once_each():
    ev = [{"kind": "transcript", "date": ago(d), "id": str(d), "topic": "price", "sentence": s}
          for d, s in ((200, "Old price increase taken across the whole portfolio in the year."), (20, "New price increase taken across the whole portfolio now."),
                       (10, "New price increase taken across the whole portfolio now."), (K.TALK_DAYS + 5, "Too old to show at all here."))]
    q = SC.quotes(co(evidence=ev), "price", K.TALK_DAYS, 5)
    assert len(q) == 2 and "New price increase" in q[0] and "Old price increase" in q[1]
    assert len(SC.quotes(co(evidence=ev), "price", K.TALK_DAYS, 1)) == 1 and SC.quotes(co(evidence=ev), "shortage", K.TALK_DAYS, 5) == []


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


def test_arithmetic_passes_a_true_record_and_catches_each_wrong_figure():
    rec = good_record()
    assert rec["mammoth_older"] and rec["margin_lower"] and E.arithmetic(rec) == []
    for key, wrong in (("score", rec["score"] + 1), ("new", rec["new"] + 1), ("grade", "A+"), ("product", rec["product"] + 1), ("filed", 10.0),
                       ("management", 100.0), ("management_kind", "chairman"), ("newer", 50.0), ("mammoth_older", False),
                       ("conditions", rec["conditions"] + 1), ("opm", 12.0), ("sales_growth", 0.40), ("launches", 6)):
        assert E.arithmetic(dict(rec, **{key: wrong})), key
    assert E.arithmetic(dict(rec, breadth=None))                       # the breadth is part of the conditions score
    assert E.arithmetic(dict(rec, high=0.0))                           # … and the chart part of the rating
    assert E.norm("  a \n b\t c ") == "a b c"


# ------------------------------------------------------------------ boundaries stated as figures (not through config)

def test_windows_are_two_years_and_a_year_and_a_month():
    assert R.launches(co(filings=[filing("Product launch", "X", 730)])) and not R.launches(co(filings=[filing("Product launch", "X", 731)]))
    assert R.talk(co(read=[doc("transcript", 400, "t", product=6)]), T.PRODUCT) is not None
    assert R.talk(co(read=[doc("transcript", 401, "t", product=6)]), T.PRODUCT) is None
    assert R.product(co(filings=[filing("Product launch", "X", 5)], sales_growth=0.40))["filed"] == 45


def test_mammoth_older_in_figures():
    old = AS_OF - dt.timedelta(days=int(15.2 * 365.25))
    assert R.mammoth_older(co(rank=100, listed=old)) and not R.mammoth_older(co(rank=101, listed=old))
    assert not R.mammoth_older(co(rank=100, listed=AS_OF - dt.timedelta(days=int(14.8 * 365.25))))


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


def test_a_thirty_character_line_is_a_fragment():
    assert T.sentences("Thirty characters, no more...") == [] and len("Thirty characters, no more...") < 40


def test_launch_title_reads_the_title_only_and_needs_a_launch_word():
    assert not T.launch_title('X has informed the Exchange regarding a press release titled "X wins the best employer award for the year".')
    assert T.launch_title('X Stores Limited has informed the Exchange regarding a press release titled "X launches the new Model Z".')


def test_moves_are_in_the_order_the_text_states_them():
    t = "Mr. Rajendra Gogri will step down as Managing Director. Mr. Suyog Kotecha will take over as the Managing Director of the Company."
    assert [(m["move"], m["name"]) for m in S.moves(t)] == [("out", "Rajendra Gogri"), ("in", "Suyog Kotecha")]
    assert S.moves("Appointment of Mr. A B Shah as Managing Director of the Company for a second term of five years.") == []
    assert S.same_person("Avantika Singh Aulakh", "Avantika Singh") and not S.same_person("Avantika Singh", "Avinash Rao Singh Deo")


def test_companies_with_no_industry_are_nobodys_peers():
    cos = group(2, 3, industry="")
    assert all(v is None for v in SC.breadths(cos).values())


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


def test_shares_trading_when_the_history_begins_are_an_older_listing():
    listed = dt.date(2023, 8, 1)
    for first in (START, START + dt.timedelta(days=10)):
        c = co(listed=listed, first_traded=first, history_from=START, rank=20)
        n = R.newer(c)
        assert R.debut(c) == (None, True) and n["score"] == 0 and n["years"] is None and n["long_traded"] is True
        assert R.mammoth_older(c) and R.rate(c)["scores"]["newer"] == 0
    c = co(listed=listed, first_traded=START + dt.timedelta(days=11), history_from=START, rank=20)
    assert R.debut(c) == (START + dt.timedelta(days=11), False) and not R.mammoth_older(c)
    assert not R.mammoth_older(co(listed=listed, first_traded=START, history_from=START, rank=101))
    assert R.debut(co(listed=dt.date(2019, 5, 1), first_traded=START, history_from=START)) == (dt.date(2019, 5, 1), False)   # listed before the history
    assert R.debut(co(listed=listed, first_traded=START)) == (START, False)                                                  # no word of where the history begins


def test_record_and_arithmetic_carry_the_older_listing():
    c = co(listed=dt.date(2023, 8, 1), first_traded=START, history_from=START, rank=20,
           filings=[filing("Product launch", "X", 10 * i + 5, str(i)) for i in range(6)], sales_growth=0.40)
    rec = SC.record(c, R.rate(c))
    assert rec["long_traded"] is True and rec["first_traded"] is None and rec["years_listed"] is None and rec["newer"] == 0
    assert rec["mammoth_older"] is True and rec["product"] == 50 and E.arithmetic(rec) == []
    assert E.arithmetic(dict(rec, long_traded=False)) and E.arithmetic(dict(rec, newer=60.0))
    assert "not counted as newer" in SC.page(c, R.rate(c), rec) and "January 2020" in SC.page(c, R.rate(c), rec)
    early = co(listed=dt.date(2023, 8, 1), first_traded=dt.date(2021, 3, 22), history_from=START)
    assert "first traded on 22 Mar 2021" in SC.page(early, R.rate(early), SC.record(early, R.rate(early)))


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
