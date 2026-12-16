---
name: ExportTrendSkill
description: Rates every company of the universe on India's export trend — how much it exports, how much India's trade agreements help it, and whether the gain is already showing — and blends that with the AnalystSkill's quality rating into one ranked list. Use it for "which companies benefit from the FTAs", "who are the export-focused companies", "who gains from the UK / EU deal", "who is hurt by tariffs".
---

# ExportTrendSkill

India is signing trade agreements quickly — the UK and Oman and New Zealand
in 2026, EFTA in 2025, the EU about to be signed, a US arrangement agreed
in principle. This skill answers, for every company of the universe (the
Nifty Total Market and the 1,250 largest listed companies):

1. **Does it export, and how much?** From the company's own words.
2. **Do the agreements help it?** By what it sells and where it sells it.
3. **Is the gain already showing?** Growing exports; what management says.
4. **Is it a good business?** The AnalystSkill's rating.

and ranks them all, best first.

## What it reads

| Stage | What happens | Module |
|---|---|---|
| Evidence | Every stored document of every company — business description, conference calls, investor presentations, annual reports — is searched for passages about exports, overseas sales, trade agreements, tariffs and duties. The passages most likely to carry a fact are kept: a percentage beside the word, a named market, a named agreement, a recent date | `scripts/evidence.py` |
| Reading | The passages are read into a record: what is exported, what share of revenue, to which markets, the trend, what management has said about agreements and tariffs, and the risk from India's own duty cuts. **Every figure must be quoted in the company's words; a quotation that is not in the passages is dropped, and the figure with it** | `scripts/reader.py` |
| Quality | The AnalystSkill's rating: from the stored full analysis where there is one, otherwise from the AnalystSkill's numbers-only mode | `scripts/quality.py` |
| Scoring | The export and trade-agreement score, by arithmetic; then the export-trend rating | `scripts/score.py` |
| Report | The ranked list and its cuts | `scripts/trend_report.py` |

Three kinds of company, three ways of reading:

- **Says enough about exports** (four or more mentions) → read from its documents.
- **Has documents that barely mention exports** → taken as a business serving India; no model is asked.
- **Has nothing on file** → read from the model's memory, marked ᵐ, given a range and never a figure or a quotation.

## The map of agreements — `reference/agreements.yaml`

The one file to re-research when agreements move. It holds:

- **Markets** — UK, EU, EFTA, UAE and Oman, Australia and New Zealand, the US, Canada, and the rest of the world; each with its agreement, where it stands, the source, and **how much of it is counted today**: 100% in force, 75% concluded and about to be signed, 40% agreed in principle.
- **Sectors** — 24 kinds of exporter; for each, the duty advantage every agreement gives it (none, small, meaningful, large) and where the sector's exports typically go (used only when a company's documents do not say).
- **Concessions** — what India gave on imports: Scotch whisky, wine, cars, machinery, medical devices, chemicals.

`as_of` dates the map. Agreements that are only under negotiation are listed nowhere and count for nothing.

## The score

**Export and trade-agreement score, 0–100**

| Part | Points | How |
|---|---:|---|
| Export intensity | 0–35 | Share of revenue exported from India; 70% or more earns all 35. Sales from plants abroad are not exports |
| Advantage from the agreements | 0–45 | Σ over markets of (share of exports going there × sector's duty advantage ÷ 3 × how much of the agreement is counted), scaled so that half counts as full, then scaled by export share (50% or more counts in full) |
| Already showing | 0–20 | Exports growing 8, steady 3; management reports a gain from an agreement 12, or expects one 5. In full once exports are 15% of revenue |
| Import competition | −10 to 0 | High risk −10, medium −5 |

**Export-trend rating, 0–100** = 65% of that score + 35% of the quality
rating. A company with no quality rating is given the middle rating of
the rated companies in the blend, and marked ‡.

## Run it

```
python3 scripts/analyze.py run                 # every company
python3 scripts/analyze.py run --only KPRMILL,GOKEX,TCS
python3 scripts/analyze.py run --quick         # no reading model
python3 scripts/analyze.py run --no-memory     # leave companies with nothing on file unread
python3 scripts/analyze.py render              # rebuild the report from the saved run
```

`EXPORT_READER_MODEL` names the reading model (default: the category
skill's, `claude-opus-5`, through the `claude` CLI). Answers are cached per
company and per evidence in `.reader_cache.json`, so a second run reads only
what changed. A full first run reads about 650 companies and takes over an
hour.

## Outputs — `Analysis/NiftyTotalMarketAnalysis/ExportTrend/`

| File | What |
|---|---|
| `EXPORT_TREND_REPORT.md` | In short · how to read the ratings · the agreements · **every company, best rating first** · who gains most from each agreement · by sector · the most export-focused · already benefiting · who is hurt · limits |
| `_export_trend.csv` | The list as data: every part of every score |
| `_export_evidence.csv` | The company's own words behind each export share, trend and trade statement |
| `export_trend_run.json.gz` | The saved run, from which `render` rebuilds the report byte for byte |
| `_numbers_only_ratings.json` | Numbers-only quality ratings, reused while a company's statements are unchanged |

## How it uses the other skills and stores

- **AnalystSkill** (and through it BusinessAnalysis, MultibaggerPattern, QualityRisks, StockToIndexPriceEarningsRatio): the quality rating, from the stored reports in `QualityAnalysis/` or its numbers-only mode.
- **ComparisonSkill**: the one-year direction of the quality rating, carried in the CSV.
- **CategoryResearchSkill**: its reader of the stores (`corpus.py`) and its cached, checked model calls (`judge.py`).
- **ListedUniverse/onboard_companies.py**: brings a universe company with nothing on file into the stores (statements, stock data, conference calls) so it can be rated and read.

## Tests — `scripts/test_skill.py`

Offline. Covered: the map (faults named; the advantage follows sector,
market and status); the evidence (words matched and look-alikes not,
passages cut at sentences, a figure beside the word worth most, routing);
the reader (a grounded answer kept whole; a figure without a true quotation
set aside; quotations surviving PDF spacing damage but not invention; talk
of agreements counted only when quoted and helpful; memory giving a range
and never a figure); the score (the sum of its parts, ranges for missing
figures, small exporters getting little credit, the blend); the quality
ratings; the report (every company listed, tables well formed, ordering);
a whole run with a stand-in reader, and `render` reproducing the report.
One test holds the committed run to its own rules: every universe company
listed, ranks in order, every score the sum of its parts, every stated
share carrying the company's words.

## Limits, stated

- An export share is only as good as what the company says. Where no figure is stated, the share is a range.
- Destinations are often not stated; the sector's typical destinations then stand in, and are marked.
- The duty advantage is set by sector, not by product.
- Agreements not yet in force are counted in part. If one slips, scores leaning on it are too high.
- A duty cut is an opening, not an order.
- Conference calls on file for some companies stop a year or more ago; their record is as old as their documents.
