---
name: new-skill
description: Rate the NiftyTotalMarket companies (and the 1,250 largest outside the index) on what is new about them, by the points of the document "New" — something new (a new product that sells rapidly, a new management, new industry conditions such as shortages, price increases or a new technology), a newer company, a new high off a properly formed chart base, and the caution that a mammoth older company's new product may add little. Reads two years of each company's NSE filings, call transcripts, investor presentations and annual reports, the EarningsGrowth scan (sales growth, margins) and the ChartPattern scan (bases, pivots, highs). Use when asked which companies have something new, a new product, a new chief executive, a shortage or price rises in their industry, for the "N" of a growth-stock screen, or for the top-rated companies on it.
---

# NewSkill

*Every point, exactly how it is measured, how it is tested and a worked example: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document *New* says: **"It takes something new to produce a startling advance in the price of a stock."** It names
three kinds of new — a new product that sells rapidly, a new management, new industry conditions — and says more than
95% of successful growth stocks had one of them. Its title adds two more: **newer companies** and **new highs off
properly formed chart bases**. And it gives one caution: a mammoth older company's new product may not help, because
it adds too little to the company's sales.

The skill measures each point for every company and **rates** the company from 0 to 100, with a grade (A+ to E). There
is no pass or fail: the document gives no thresholds, only what to look for.

| The document | Measured as | Counts |
|---|---|---|
| **A new product that sells rapidly** | the launches the company told the exchange of in two years (NSE's subjects *Product launch* and *Adoption of new line(s) of business*, and press releases whose title tells of a launch), and how much its calls, presentations or annual report speak of new products — the better of the two, **scaled by the latest quarter's sales growth** on a year earlier | part 1a |
| "If a mammoth older company creates a new product it might not help the stock" | among the 100 largest by market value and listed over 15 years: the product score is halved | part 1a |
| **A new management** that brings new vigor, ideas | an appointment to the chief executive's seat (MD, CEO, chairman & MD, executive chairman) **after someone else left it** — 100; an open offer for the company's shares — 70; an appointment with nobody seen leaving — 50; a new chairman — 40; a new CFO — 25. A subsidiary's seat is not the company's | part 1b |
| **New industry conditions**: supply shortages, price increases, a revolutionary technology | how many of the company's calls of the last year speak (in two or more sentences) of what it sells being scarce, of selling prices rising, or of a new technology — one call 25, every quarter's call 100; halved when its operating margin is lower than a year ago — and the share of its industry's other companies that say the same | part 1c |
| "More than 95% … fell into the above 3 categories" | **Something new** = the best of the three parts × 60% + the second × 25% + the third × 15% | 55% of the rating |
| **New highs off properly formed chart bases** | the ChartPattern skill's bases: a breakout of the last 8 weeks from a base that passes every core rule, holding, at a new high — 100; such a base still forming — 70; a flawed base, an older breakout, a new high without a base — less | 30% of the rating |
| **Newer companies** | years since the shares first traded (NSE's listing date, or the first day of prices on file where that is earlier): 2 years or less — 100; 8 years — 60; 15 years or more — 0 | 15% of the rating |

What cannot be measured is said so: whether a new management "brings new vigor, ideas" (only that it is new), and
whether a technology is "revolutionary" (only that the company calls it new or disruptive).

## Run it

```bash
cd IndividualStockAnalysis/India/Skills/TechnicalSkills
python3 run_all.py                      # refresh everything, then all four skills (this one last)

cd NewSkill/scripts                     # or this skill alone, on the data as it is:
python3 scan.py                         # read the documents, rate every company, write the results
python3 scan.py --no-extract            # rate again from the sentences already kept
python3 scan.py --only GREAVESCOT --no-extract     # print one company's page
python3 evaluate.py                     # check the scan against the files (NEW_EVAL.md)
python3 -m pytest -q test_skill.py      # 162 tests
python3 ../evals/mutate.py              # 222 deliberate faults; the tests must catch each
python3 extract.py --moves-only         # read the top seats again without re-reading the documents
```

The data: `ExchangeFilings/fetch_filings.py` reads NSE's announcements feed for the whole exchange (two years, month by
month), keeps the universe's filings, and reduces to text — with `pdftotext`, no OCR — every call transcript, the
latest four investor presentations and the latest two annual reports of each company, and the first pages of the
filings on launches and on who runs the company. It adds what is new on each run. The skill also reads the latest
EarningsGrowth and ChartPattern scans, which `run_all.py` makes on the same day.

## What it writes

In `Analysis/NiftyTotalMarketAnalysis/NewSkillAnalysis/`:

- **`NEW_REPORT.md`** — the ratings, the 50 highest rated, each kind of new in turn (new products that sell, new
  management, industry conditions by industry and by company, newer companies with something new, new highs off proper
  bases, mammoth older companies), what was read, the method with every setting, and every company.
- **`TOP_50.md`** — the 50 highest rated.
- **`companies/{SYMBOL}.md`** — a page per company: the rating part by part, the launches filed, **the sentences its
  scores rest on** (with the document and its date), who took and who left the top seat, the industry's breadth, the
  listing date, the base and where the price stands.
- `_new.csv`, `new_latest.json.gz` — the results as data; `_evidence.csv.gz`, `_documents_read.csv`,
  `_seat_moves.csv` — every sentence kept, every document's counts, every move of a top seat.
- `NEW_EVAL.md` — the evaluation.

## How far to trust it

The filings, listing dates, sales growth and chart facts are exact. **What a company *says* is found by patterns over
words: sentences are counted, not understood.** A random draw of the sentences kept, read by hand
(`evals/labels.csv`), puts the patterns right about three times in four — 76% for new products, 73% for rising
prices, 70% for shortages, 80% for the share of sales new products make, 70% for a new technology. So:

- a score that rests on many sentences across several documents is firmer than one that rests on two;
- **read the quoted sentences on a company's page before relying on its score** — they are there for that;
- a company that files no transcript and no presentation with NSE has less to be read and tends to score lower;
- a new chief executive is read from the filings' own words; where the outgoing chief is named nowhere the
  appointment counts half, and the evaluation says how this compares with the ManagementChange skill's list.

Every number is in `scripts/config.py`, each marked as the document's, the request's or the skill's. Almost all are
the skill's: the document says what to look for and gives no figures.
