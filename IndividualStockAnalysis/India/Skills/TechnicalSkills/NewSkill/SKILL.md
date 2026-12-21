---
name: new-skill
description: Find what is genuinely new at each NiftyTotalMarket company (and the 1,250 largest outside the index) and how much it can add to the business, by the points of the document "New". A reading model (Claude Fable 5.2) reads each company's year of call transcripts, investor presentations and exchange filings and sets out its new business lines, products, order wins, joint ventures, partnerships, acquisitions and industry conditions — each sized against the company's sales and order book, with quotes that are checked against the documents. New management comes from the ManagementChange skill; new highs off chart bases from the ChartPattern skill. A rating follows from the findings. Use when asked what is new at a company, which companies are entering a new business (robotics, peptides, data centres …), how big a new product or order is against a company's sales, for the "N" of a growth-stock screen, or for the top-rated companies on it.
---

# NewSkill

*Every step, how the reading model is held to the documents, the tests and a worked example: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document *New* says: **"It takes something new to produce a startling advance in the price of a stock."** — a new
product that sells rapidly, a new management, or new industry conditions; newer companies; new highs off properly
formed chart bases; and a caution: a mammoth older company's new product may add too little to its sales to matter.

**First, what is new and how big it can be. Second, a rating.** The skill does not match keywords. A reading model
reads each company's own documents and builds the picture:

| What it sets out | From | How it is sized |
|---|---|---|
| **New business lines, products, segments, geographies** — what the company is entering or building, launched or still in development; and older things only now becoming a meaningful, fast-growing part of the business | every call transcript of the last year, the two latest presentations, the year's filings | revenue, share of sales, growth, order book, capital spending, management's target and the market, as the documents state them; then a judgement of the share of the company's sales it can reach in about three years, with the reasoning |
| **Order wins** | the year's filings (the letters opened) and the calls | value against the last four quarters' sales and against the stated order book; whether the order opens a new segment |
| **Joint ventures, partnerships, technology tie-ups, licences, acquisitions** | the same | what each opens for the company; any stated value |
| **Industry conditions** — shortages, price increases, new technology, regulation, shifts in demand | the calls | for or against the company; strong, moderate or weak; and how widely the company's industry says the same |
| **New management** | the **ManagementChange skill** (new owners, new chief executives and CFOs, each verified against its filing) | for companies that skill does not follow, this skill's own reading of filings, marked as less sure |
| **New high off a properly formed base; a newer company** | the ChartPattern skill; listing dates and price history | as those skills measure them |

Every item the model gives carries a sentence **quoted word for word** and the document it is in. Each quote is found
again in that document before anything is printed or scored; an item with no quote that can be found is dropped. The
model gives no score: the rating is worked out from its graded findings by the tables in `scripts/config.py`.

## Run it

```bash
cd IndividualStockAnalysis/India/Skills/TechnicalSkills
python3 run_all.py                      # refresh everything, then all four skills (this one last)

cd NewSkill/scripts                     # or this skill alone, on the data as it is:
python3 read.py                         # the reading model reads every company whose documents have changed (8 at a time)
python3 read.py --only SONACOMS,PARAGMILK
python3 read.py --dry                   # how many would be read, and how large
python3 scan.py                         # hold every reading to its documents, size, rate, write
python3 scan.py --only SONACOMS         # print one company's page
python3 evaluate.py                     # check the scan against the files (NEW_EVAL.md)
python3 -m pytest -q test_skill.py      # the tests
python3 ../evals/mutate.py              # deliberate faults the tests must catch
```

**The reading model** is `NEW_READER_MODEL` (default `claude-fable-5-2`), run through the `claude` command with no
tools: it can only read what it is handed and answer. No key is stored. A company's pack is about 60,000–120,000
tokens; reading all 1,254 companies takes several hours and a large share of a plan's weekly usage. Each answer is
kept as it arrives (`readings/{SYMBOL}.json`), so a run stopped by a usage limit loses nothing: `read.py` again
continues from where it stopped, and later runs ask only about companies whose documents have changed.

A reading made by one model is kept when the model is changed: `NEW_READER_MODEL=claude-opus-5-5 python3 read.py`
reads only the companies not yet read. **The run of 16–17 December 2026 was read by two models**: claude-fable-5-2
read the first 289 companies (the largest by market value, and twelve named first) until the plan's Fable limit was
reached; claude-opus-5-5 read the rest. Every page says which model read it, and the report gives the count of each.

**The data**: `ExchangeFilings/fetch_filings.py` — every filing with NSE for two years, the call transcripts,
presentations and annual reports filed, and the opening of every letter on orders, agreements, joint ventures,
acquisitions, launches, press releases and updates of the last year.

## What it writes

In `Analysis/NiftyTotalMarketAnalysis/NewSkillAnalysis/`:

- **`companies/{SYMBOL}.md`** — a page per company, in this order: what is new in short; what the company does today;
  each new thing with its figures, how big it can become and why, what it does to earnings, what is unproven, and the
  documents' own words; orders against sales and the order book; joint ventures, partnerships and acquisitions;
  industry conditions; management; listing; the chart; and last, the rating.
- **`NEW_REPORT.md`** — across the companies: the largest new things; companies entering something new, early; themes
  across companies (the same new market at several companies — peptides, data centres …); orders that are large for the
  company; order books against sales; partnerships; industry conditions by industry; new management; then the
  ratings, what was read and how far to trust it, the method, and every company.
- **`TOP_50.md`** — the 50 highest rated, with the new thing each rests on.
- **`TOP_50_NEW_BUSINESS.md`** — the 50 with the most new business and products (part 1a alone, whatever the rest of
  the rating). Many companies reach that part's cap of 100, so among them: the score before the cap (more than one
  large new thing), then the share of today's sales a new thing already has, then the rating.
- **`TOP_50_NEW_MANAGEMENT.md`** — the 50 with the strongest new management (part 1b alone). Among equal scores: a
  change the ManagementChange skill confirmed before one read from filings by patterns, then a new controlling owner
  before a new chief, then what is new in the business, then the rating.
- **`TOP_50_PAGES.md`, `TOP_50_NEW_BUSINESS_PAGES.md`, `TOP_50_NEW_MANAGEMENT_PAGES.md`** — the full company pages of
  each of the three lists, in its order, in one file each.
- `_new.csv`, `_new_things.csv`, `_orders.csv`, `_partnerships.csv`, `new_latest.json.gz` — the results as data;
  `readings/` — the model's answers as given; `_themes.json`; `_reading_log.csv`; `NEW_EVAL.md` — the evaluation.

## The rating (second)

| Part | Score |
|---|---|
| 1a. New business and products | each new thing: the share of sales it can reach (over 25% → 100 … under 2% → 15) × how far along it is (growing fast or significant ×1.00 … announced ×0.50) × how new it is to the company (new ×1.00, adjacent ×0.90, more of the same ×0.50). The best thing in full, the next two at 0.30 and 0.15 |
| 1b. A new management | a new controlling owner or a chief executive from outside 100; from inside 80; a new co-promoter 70; a hand-over in the promoter family 60; a promoter's exit 50; a new CFO 25 |
| 1c. New industry conditions | the strongest condition for the company (strong 100, moderate 60, weak 30), ×0.60 when one at least as strong is against it; 60% that, 40% the breadth across its industry |
| **1. Something new** | the best of the three × 60% + the second × 25% + the third × 15% — **55% of the rating** |
| **2. Newer company** | years since the shares first traded: 2 → 100, 8 → 60, 15 → 0 — **15%** |
| **3. New high off a proper base** | the ChartPattern skill's bases — **30%** |

Size is always judged against the company's own sales, which is the document's caution about the mammoth older
company put to work: a launch that cannot move a large company's sales scores little.

## How far to trust it

- **The facts are the documents'.** That a business exists, what was said of it, and the figures given are checked
  against the documents, quote by quote (`check.py`; the evaluation counts every quote found and not found).
- **The judgements are the model's.** How large a thing can become, how far along it is and how new it is are its
  reading of those documents, with its reasoning printed beside each. They can be wrong, and management's targets are
  management's.
- **Only what was filed with NSE as text**, and nothing from outside the documents.
- The ManagementChange skill follows the Nifty Total Market only; for other companies management is read from
  filings by patterns and marked as less sure.

Every number is in `scripts/config.py`, each marked as the document's, the request's or the skill's.
