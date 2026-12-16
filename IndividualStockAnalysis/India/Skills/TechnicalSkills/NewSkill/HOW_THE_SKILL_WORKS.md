# How the NewSkill works

The document *New* is short. This page goes through each of its points — what it says, exactly how the skill measures
it, and whose each number is — then the data, how the reading of words is done and how far it can be trusted, the
tests, and a worked example.

- [The document](#the-document)
- [The data](#the-data)
- [Reading words](#reading-words)
- [1a. A new product that sells rapidly](#1a-a-new-product-that-sells-rapidly)
- [1b. A new management](#1b-a-new-management)
- [1c. New industry conditions](#1c-new-industry-conditions)
- [1. Something new](#1-something-new)
- [2. A newer company](#2-a-newer-company)
- [3. A new high off a properly formed base](#3-a-new-high-off-a-properly-formed-base)
- [The rating](#the-rating)
- [What the skill cannot do](#what-the-skill-cannot-do)
- [How it is tested](#how-it-is-tested)
- [Worked example](#worked-example)

## The document

> **New = Newer companies, new products, new management. New Highs Off properly formed chart bases.**
>
> - It takes something new to produce a startling advance in the price of a stock.
>   - Can be a new product that sells rapidly
>   - Can be a new management that brings new vigor, ideas.
>   - New industry conditions such as supply shortages, price increases, introduction of a revolutionary technology.
>   - More than 95% of successful growth stocks in America fell into the above 3 categories
> - Some examples of new products that helped skyrocket the stock: Northern Pacific (the first transcontinental
>   railroad), RCA (commercial radio), Rexall's Tupperware division, Thiokol (rocket fuel), Syntex (the oral
>   contraceptive pill), McDonald's (low-priced fast-food franchise).
> - If a mammoth older company creates a new product it might not help the stock as the new product's contribution to
>   the overall sales might be less.

It gives no figures to judge a company by. Every number the skill uses is therefore its own reading, kept in
`scripts/config.py` with a note on each, and set out in the report's method table. Change a number there and run
`scan.py --no-extract` to see what it does.

## The data

| What | Where from | Covers |
|---|---|---|
| Every filing with the exchange, with NSE's subject for it | `ExchangeFilings/fetch_filings.py`: NSE's corporate-announcements feed, read for the whole exchange half a month at a time and kept for the universe's companies (matched on symbol or ISIN) | two years and a month; 1,250 of the 1,254 companies have filings |
| Call transcripts | every filing whose headline says it is a transcript; the PDF from NSE's archive, reduced to text | all filed in the window |
| Investor presentations | filings under *Investor Presentation* (or a call update that says "presentation") | the latest 4 of a company, one a month at most |
| Annual reports | NSE's annual-reports list for each company | the latest 2 |
| First pages of letters | filings under *Product launch*, *Adoption of new line(s) of business*, *Commencement of commercial production*, *Capacity addition*, *Change in Management*, *Change in Director(s)*, open offers and a few more; and appointments, resignations and press releases whose headline names a managing director or chief executive | first 4 pages |
| Sales growth, operating margin, industry | the EarningsGrowth skill's latest scan | the latest quarter on a year earlier |
| Bases, pivots, breakouts, the 52-week high, market-value rank | the ChartPattern skill's latest scan | to the last day of prices |
| Listing dates | `PriceVolume/NiftyTotalMarket/_listings.csv` (NSE's list) | every company |

PDFs are reduced to text with `pdftotext` and not kept. A scanned PDF has no text; it is recorded as unreadable and
nothing is read by OCR. The report's section 9 counts what was read and what could not be.

The company is judged **on the last day of prices** (the ChartPattern scan's day). "The two years" are the 730 days to
then; "the last year" — what the company says *now* — is the 400 days to then, so that four quarterly calls fall
inside.

## Reading words

Two files hold every pattern: `text.py` (sentences and topics) and `seats.py` (who took or left a top seat).

**Sentences.** A document's lines are joined into paragraphs and cut into sentences. A sentence shorter than 40
characters (a heading, a page number) or longer than 700 (a table run together) is dropped. **A sentence ending in a
question mark is dropped**: in a call it is what an analyst asked, not what the company said. A sentence repeated in a
document counts once.

**Topics.** A sentence is kept when it speaks of:

| Topic | Kept when it has | Not kept when |
|---|---|---|
| a new product | "new / newly / recently" before something offered for sale — a product, offering, model, variant, brand, molecule, platform, SKU, category, vertical, business line, division, drug, formulation, device — or "new launches"; or a launch word (launched, introduced, unveiled, rolled out, commercialised) with such a thing after it | it says "no new …", "not any new …", "don't have any new …", "yet to launch"; an insurer's "new business premium" or "value of new business". Stores, plants, projects, customers and orders are not products |
| the share of sales new products make | a new-product sentence with "x% of sales / revenue / turnover", "contributed x%", "share of … x%" | (shown on the page; never scored) |
| a supply shortage | what the company *sells* being scarce: short supply, supply tightness / crunch / deficit, tight supply, a demand–supply gap, demand exceeding supply, under-supplied, fully / nearly / already sold out, capacity sold out or booked, a shortage "in the market / industry", an "industry-wide / acute / severe" shortage | it names something the company *buys or hires* (raw material, input, feedstock, component, packaging, labour, rigs, containers, chips, fuel, suppliers, the supply chain, funds, water …), or says there is no shortage or that it has eased |
| rising selling prices | a price hike or increase, "took a price increase", prices / realisations / ASP / ARR / ARPU having gone up, improved, firmed, higher or better realisations, pricing power | the price is of a cost (raw material, input, commodity, fuel, freight, energy, packaging, wages, interest …), or the sentence says it could not be taken, was absorbed, or pricing power was lost |
| a new technology | revolutionary / disruptive / breakthrough / game-changing / first-of-its-kind before a technology, platform, product, solution or innovation; a technology shift, disruption or transition; the adoption or arrival of new technologies | — |

**How often the patterns are right.** 130 kept sentences, drawn at random after the patterns were settled, were read
and labelled by hand (`evals/labels.csv`; an earlier draw of 120 was used to narrow the patterns and is in
`evals/labels_tuning.csv`). A sentence is *right* when it means what the topic means for the company itself.

| Topic | Right |
|---|---:|
| a new product | 76% |
| rising selling prices | 73% |
| a supply shortage | 70% |
| the share of sales new products make | 80% |
| a new technology | 70% |

The misses are of a few kinds: a customer's or a competitor's launch; a property developer's "new launches" (projects,
not products); an analyst's remark without a question mark; a price rise spoken of as a possibility. About one kept
sentence in four is such a miss. The skill therefore never scores a single sentence: it counts sentences per document
and documents per year, and prints the sentences so they can be read.

The first draw showed something worth knowing: read loosely, three "shortage" sentences in four were about what a
company *buys* (in these two years, raw materials after the West Asia crisis) — the opposite of the document's
meaning. The pattern was narrowed to the seller's side, which is why it now keeps few sentences.

The evaluation's check that every kept sentence is in its document, word for word (N4), found a fault of its own
kind in the first full run: the sentence cutter dropped a bracket or quote that closed a sentence. It was fixed; all
48,617 sentences now match.

**Top seats** (`seats.py`). A move is a named person appointed to, or leaving, the seat of the chief executive
(managing director, chief executive officer, MD & CEO, chairman & managing director, executive chairman), the
chairman, or the chief financial officer. It is read from the filing's headline — NSE's own form reads "Appointment of
Mr X as Managing Director of the company w.e.f. …" — and from the first pages of its letter, where most successions
are actually stated ("…has been elevated and appointed as the Managing Director & Global Chief Executive Officer…",
"…will step down as Managing Director"). Left out: a re-appointment, an extension or a second term; a joint, deputy
or vice holder; "additional charge"; the chief executive *of a division or a subsidiary*; a chairman of a committee.

## 1a. A new product that sells rapidly

> "Can be a new product that sells rapidly"

1. **Launches told to the exchange** in the two years: filings under NSE's subjects *Product launch* and *Adoption of
   new line(s) of business*, and press releases and updates whose **title** tells of a launch (a launch word in the
   title, and none of the things companies also "launch" that are not products — a store, a plant, a project, a tower,
   an issue of shares, a campaign, a logo …). One a day at most: a launch is often filed twice. Score: 0 → 0,
   1 → 45, 3 → 75, 6 or more → 100.
2. **What the company says**: sentences on new products per document, averaged over the last year's call transcripts.
   With no transcript, its presentations are used; with neither, its latest annual report. One kind only: a call and
   the presentation made for it say the same things, and reading both would count them twice. Each kind has its own
   scale, set so that the middle document of the kind scores about 30 and one in ten about 80. Calls: 0 → 0, 1 → 30,
   3 → 55, 6 → 80, 12 → 100 sentences a call. Presentations (shorter): 1 → 40, 3 → 80, 6 → 100. Annual reports
   (far longer): 4 → 30, 10 → 55, 18 → 80, 36 → 100.
3. The **evidence** is the better of the two.
4. **"Sells rapidly"**: the evidence is multiplied by a factor from the latest quarter's sales growth on a year
   earlier (the EarningsGrowth skill's figure): 0% or less → ×0.30, 10% → ×0.50, 25% → ×0.85, 40% or more → ×1.00.
   25% and 40% are the *Earnings growth* document's figures for a quarter's growth. No figure on file → ×0.50.
5. **A mammoth older company**: among the 100 largest of the universe by market value *and* listed more than 15 years —
   the score is halved. "The new product's contribution to the overall sales might be less."

Sentences that put a figure on what new products add to sales ("new products contributed 33% of sales") are printed
on the page. They are not scored: a pattern cannot tie a percentage to the right product.

## 1b. A new management

> "Can be a new management that brings new vigor, ideas."

The best of what is found in the two years:

| Found | Score |
|---|---:|
| **A new chief executive**: an appointment to the chief's seat, and someone *else* seen leaving that seat within a year either side of it — or the letter itself speaks of a succession ("in place of", "succeeds", "takes over from", "leadership transition") | 100 |
| An open offer for the company's shares (NSE's subjects for it): control, or a large stake, changing hands | 70 |
| An appointment to the chief's seat with nobody seen leaving it: a newly created post, or the same person under a new title — the filings do not say which | 50 |
| A new non-executive chairman | 40 |
| A new chief financial officer | 25 |

Someone appointed and later seen leaving the same seat is not counted as its holder. Where there are two successions
in the window the later one is shown. Three things are kept out, each met in the first runs:

- **A subsidiary's seat.** A parent files its subsidiary's news. "Managing Director of ZHL" in a letter from Zydus
  Lifesciences, or "the Board of Directors of Greaves Electric Mobility Limited has approved the appointment of …" in
  one from Greaves Cotton, is another body's seat: a body named after the seat, or as the appointing board, is compared
  with the company's own name word by word (and with its initials: "SAIL", "ONGC").
- **"Its new Managing Director"** in a sentence about "the … arm of" or "a subsidiary of" the company.
- **Several managing directors.** Where four or more people took or left a plain "Managing Director" seat in the two
  years (LIC, State Bank), those are seats under a chairman or chief executive, not the chief's own.

"New vigor, ideas" is not measured. The skill finds that the management is new, not what it brings.

## 1c. New industry conditions

> "New industry conditions such as supply shortages, price increases, introduction of a revolutionary technology."

1. **The company's own words.** Of its calls of the last year (with none, its presentations), how many *speak of* a
   shortage, of rising selling prices, of a new technology. A call speaks of a condition when **two or more** of its
   sentences do — one sentence on prices is in most calls; a condition that matters is returned to. The most-spoken
   of the three is scored: 0 calls → 0, 1 → 25, 2 → 50, 3 → 75, 4 or more → 100 — a condition spoken of in every
   quarter's call scores in full. With only an annual report to read, its sentences on the condition are counted
   instead: 2 → 25, 4 → 50, 8 → 75, 15 → 100.
2. **The margin test.** A shortage or a price rise that helps a company shows in its margin. If the operating margin
   of the latest quarter is more than one point below the same quarter a year earlier, the company's own words count
   half: whatever the conditions are, they are not lifting its prices over its costs.
3. **The breadth across the industry.** Conditions are an industry's, not one company's. For the company's industry
   (the source's own industry name), the share of the *other* companies whose own score on the condition is 50 or
   more (two calls, or four sentences of an annual report): 0% → 0, 25% → 50, 50% or more → 100. Read only when at
   least 3 other companies have documents.
4. The part is 60% the company's own words and 40% the breadth; with nothing to read for the company it is the
   breadth alone.

## 1. Something new

> "More than 95% of successful growth stocks in America fell into the above 3 categories"

One of the three is enough to have something new, so the three are not averaged: **the best counts 60%, the second
25%, the third 15%.** A company with one clear thing — a new chief executive, say — scores 60 on its own.

## 2. A newer company

> "Newer companies"

By years since the shares first traded: 2 years or less → 100, 8 years → 60, 15 years or more → 0. Eight years is the
*Earnings growth* document's "young" (two cycles of the market).

The day is NSE's listing date — with one correction. NSE's date is not always when the shares first traded: Nestlé
India is "listed" on NSE from August 2023, having traded for decades. The price store holds prices on both exchanges
from January 2020, so:

- where a company's prices start **before** its NSE listing date, the first day of prices is used (14 companies — a
  company that listed on BSE first and came to NSE a year or two later);
- where they start at the very beginning of the price history (within 10 days of it), the shares are older than the
  history and the true day is not on file: **an older listing, scored 0** (55 companies).

A listing on BSE before 2020 by a company whose NSE listing is also before 2020 cannot be seen this way. A company
demerged or re-listed counts from its own listing, whatever the age of its business.

## 3. A new high off a properly formed base

> "New Highs Off properly formed chart bases."

The bases — cup with handle, saucer with handle, double bottom, flat base, high tight flag, base on top of base,
ascending base — and their rules are the ChartPattern skill's; nothing is judged again here. The best of:

| State | Score |
|---|---:|
| A breakout in the last 40 sessions (8 weeks) from a base that passes every core rule, the close still at or above the pivot, within 5% of the 52-week high | 100 |
| … the same, more than 5% under the 52-week high (a double bottom breaks out under the old high) | 70 |
| Such a base still forming, the close within 10% under its pivot | 70 |
| A recent breakout from a base that fails a core rule | 60 × (share of its rules passed)², and × 0.70 when not at a new high |
| An older breakout still above its pivot, at a new high | 45 × the same quality |
| A base that fails a core rule, still forming, within 10% of its pivot | 35 × (share of its rules passed)² |
| At a new high with no base under it | 25 |
| None of these | 0 |

## The rating

**55% something new + 30% a new high off a proper base + 15% a newer company.** Grades: A+ from 85, A from 75, B+ from
65, B from 55, C from 40, D from 25, E below — the same bands as the TechnicalAnalysis rating.

The weights are the skill's. The document's body is about the three kinds of new, which is why they carry most; the
title's two other points share the rest, the chart ahead of the age because it is the one that says *when*.

Few companies rate high, and that is the point of the document: something new, at a new high off a proper base, in a
newer company, all at once, is rare.

## What the skill cannot do

- **Understand a sentence.** See [Reading words](#reading-words): about one kept sentence in four is not what its
  topic means.
- **Tell how much a new product matters**, except through sales growth and the mammoth-older-company halving. The
  "share of sales" sentences are shown for that reason.
- **Read what is not filed as text.** A company that files no transcript and no presentation with NSE, or files
  scans, has less to be read and tends to score lower on 1a and 1c. Each page says what was read for it.
- **Know a new chief executive when the filings do not name the outgoing one.** Such an appointment counts half. The
  evaluation (N10) compares the result with the ManagementChange skill's own, separately verified, list.
- **Judge vigor, ideas, or whether a technology is revolutionary.**
- **See a new industry condition nobody speaks of.** The conditions part rests on what companies say; it does not read
  prices of goods or industry statistics.

## How it is tested

- **`test_skill.py` — 162 tests**: the sentence cutter; each topic's pattern on sentences it must keep and sentences
  it must not (many of them real sentences the first versions got wrong); the reading of top seats; every rule at its
  boundaries, stated as figures; the rating's arithmetic; the extraction; the industry breadth; the page and the
  report's ordering; the evaluation's own arithmetic check.
- **`evals/mutate.py` — 222 mutations**: each setting and each rule's logic is changed in turn in a copy of the
  scripts; the tests must fail. All 222 are caught.
- **`evaluate.py` — on every scan**: N1 every company is rated and has a page · N2 each rating is the stated
  arithmetic, done again from its parts · N3 launches counted again from the filings file · N4 **every sentence kept is
  in the document it is said to come from** · N5 each document's counts equal its sentences kept · N6 every move of a
  top seat is in its headline or letter, and each new chief executive rests on one · N7 listing dates · N8 the chart
  facts are the ChartPattern scan's and each state holds by its definition · N9 the scans leaned on are of the same
  day · N10 (information) agreement with the ManagementChange skill · N11 (information) the hand-labelled precision
  of the patterns.

## Worked example

**Greaves Cotton (GREAVESCOT), judged on 15 December 2026 — B+ 72.** Read: 247 filings, 8 call transcripts, 4
presentations, 2 annual reports.

*1a. A new product that sells rapidly — 100.* Eight launches told to the exchange in two years (Ampere Magnus Neo,
the Eltra City XTRA, the Ampere Reo VYB, a 750 HP fire-fighting engine, the Nexus EX+ …): 6 or more → **100**. Its 5
calls of the last year speak of new products in 4.4 sentences each: between 3 → 55 and 6 → 80, **67**. The evidence is
the better, 100. Sales of the September 2026 quarter were up 44.3% on a year earlier: 40% or more → ×1.00. Rank 799 by
market value: not a mammoth. 100 × 1.00 = **100**.

*1b. A new management — 100.* A press release of 14 April 2025: "…Strengthens Leadership with the Appointment of
Mr. Parag Satpute as Managing Director & Group CEO". Arup Basu is seen leaving the managing director's seat on
12 February 2025, within a year of it: a new chief executive, **100**. (A second release, of June 2025, has the board
of *Greaves Electric Mobility* appointing its own managing director. That is the subsidiary's seat and is left out —
the first runs took it for the parent's.) A new group CFO in March 2026 would count 25; the best found counts.

*1c. New industry conditions — 47.* Of its 5 calls, one speaks of rising selling prices in two or more sentences
("We began implementing price increases in parts …"), none of a shortage or a new technology: 1 → **25**. Its
operating margin is 6% against 6% a year ago: not lower, so not halved. In its industry (Compressors, Pumps & Diesel
Engines) 4 of the 10 other companies with documents speak of rising prices in two or more calls: 40% → **80**.
0.6 × 25 + 0.4 × 80 = **47**.

*1. Something new.* The three, best first: 100, 100, 47 → 0.60 × 100 + 0.25 × 100 + 0.15 × 47 = **92**.

*2. A newer company — 0.* Listed on NSE on 9 September 2004, 22.3 years ago; no prices on file from before it.

*3. A new high off a properly formed base — 70.* The ChartPattern skill finds a high tight flag, forming for 9
sessions, that passes every core rule; its pivot of ₹366.20 is 4.7% above the last close of ₹349.60, within reach. A
proper base still forming: **70**. (A close above the pivot would make it a breakout at a new high: 100.)

*The rating.* 0.55 × 92 + 0.30 × 70 + 0.15 × 0 = 50.6 + 21.0 + 0 = **71.7 → B+**.

What the figures do not say: the earnings. The EarningsGrowth skill fails Greaves on eight core rules (EPS of the
same quarter fell 81%). This skill rates what is new, not what is earned; the two are to be read together.
