---
name: chart-pattern
description: Find and judge chart patterns — for now the cup with handle — in the NiftyTotalMarket companies, by the rules of "Common chart patterns" (general rules for strong price patterns; cup, handle, pivot and breakout volume). Daily NSE prices and NSE + BSE volume from the exchanges' own files, adjusted for splits and bonuses; a weekly chart and a page per company, and one report.
---

# ChartPattern skill

*Every rule, exactly how it is measured, with a worked example: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The rules come from the document *Common chart patterns*. It has general
rules for every strong price pattern and the rules of one pattern, the CUP
WITH HANDLE. The skill is built so that more patterns can be added beside it.

## The document's rules, and how each is measured

Where the document gives a number it is used as written. Where it does not,
the skill's reading is stated here, kept in `scripts/config.py` (marked
SKILL), and printed beside every result.

**General rules for strong price patterns** (`scripts/rules.py`, shared by every pattern)

| Document | Measured as | Core? |
|---|---|---|
| A clear and definite price uptrend before the base | The left peak is within 10% of the highest high of the year before it (a lower high under an earlier top is a base in a downtrend), and the 30-week average is rising into it | core |
| At least 30% increase in the prior uptrend | The left peak's high against the lowest low of the year before it (needs three months of history) | core |
| Tight price areas — small variation from high to low of a week | A week whose range is at most 60% of the stock's median weekly range of the year before the base; at least two in the base's last six weeks | strengthens |
| Volume dry-ups near the lows | The quietest week in the lowest quarter of the cup at most 75% of the base's average weekly volume | strengthens |
| Big volume increases on the buy side — accumulation, on weekly volume | Up weeks on volume ≥ 1.5x the 10-week average, outnumbering such down weeks, from the cup's low to the handle | strengthens |

**Cup with handle** (`scripts/patterns/cup_with_handle.py`)

| Document | Measured as | Core? |
|---|---|---|
| Correction 12–15% to upwards of 33%; deep 50% cuts don't work | Left peak's high to the cup's low: 12% to under 50% (33% or less preferred) | core |
| A downturn more than 2.5x the average market decline is too wide and loose | The Nifty 500's deepest fall (closes) between the left peak and the cup low; the cup at most 2.5x it | core |
| Rounded U, not a narrow V | At least 40% of the cup's weekly closes, and at least three, in its lower third (a straight V spends a third of its time there) | core |
| Base 3–6 months | Left peak to the breakout (or to today, for a handle still forming), ± a quarter month | core |
| Handle more than 1–2 weeks, up to 6 | 5 to 30 sessions from the handle's high | core |
| A downward shakeout | The handle's low comes after its first three days and undercuts their low | core |
| Volume may dry up near the handle's lows | The quietest five sessions at most 75% of the 50-day average before the handle | strengthens |
| Upper half of the base | The handle's low above the midpoint of peak and cup low | core |
| Above the 10-week moving average | The handle's low above the 10-week average as it stood that day | core |
| Upward wedging is error-prone | The handle's lows and highs both trending up (least squares) | core |
| Handle drop within 10–12%, unless a very big cup | At most 12% below the pivot; 15% for a cup ≥ 33% deep or over six months | core |
| Pivot usually 5–10% below the previous peak | The handle's high against the left peak | strengthens |
| Breakout volume at least 40–50% above normal; major +200%, +500%, +1000% | The breakout day's NSE + BSE volume against the 50 sessions before: +40% | core |
| The stock charges upward from the handle | The breakout day closes over the pivot in the upper half of its range | strengthens |
| Choose the bases that deteriorate the least | "Cup vs market" (depth over the market's fall) shown beside every pattern | — |

A pattern **qualifies** when every core rule passes. A rule that cannot be
judged yet (the breakout volume of a handle still forming) does not count
against it.

**Finding the shape** (permissive, so the rules can judge it):
- **Left peak:** a high that is the highest within three weeks either side.
- **Cup:** from the left peak to the lowest low, until the right side is back within 12% of the peak and in the upper half of the base. A decline under 10% is not looked at.
- **Handle:** the pullback from the right side's high. That high is the pivot.
- **Breakout:** the first close above the pivot.
- **Cup without a handle:** a right side that runs 3% past the left peak without a week's pullback. It is listed but not judged.

**Window and stages.** The scan reports bases whose handle forms in the last year, each at one of these stages:
- breakout
- handle forming
- handle not yet formed
- cup forming
- cup without handle
- base failed
- handle stalled

## Data — `IndividualStockAnalysis/India/PriceVolume/`

`fetch_price_volume.py` reads the exchanges' own end-of-day files from their
archive hosts:

- **NSE bhavcopy:** open, high, low, close, volume, value and trades.
- **BSE bhavcopy:** the company's BSE close and volume.
- **NSE index closes:** Nifty 500 and others.
- **NSE corporate-action file:** splits, bonuses, consolidations and demergers.

It keeps one CSV per company in `PriceVolume/NiftyTotalMarket/`. Prices are stored as traded, with an `adj_factor` on each ex-date; the skill makes them comparable across those dates. Volume is NSE + BSE. Running it again reads only the days not yet on file:

```bash
cd IndividualStockAnalysis/India/PriceVolume
python3 fetch_price_volume.py                     # every day missing, up to today
python3 fetch_price_volume.py --reread-actions    # NSE's corporate-action files again
python3 fetch_price_volume.py --rebuild           # everything again, from 2024-07-08
```

**Corporate actions.** An action stated in NSE's file is applied only where the
price bears it out (NSE lists revised ex-dates beside the first). An action
dated on a day without trading applies on the next trade. An overnight move
beyond 0.7x or 1.4x that is a clean split or bonus ratio, and that BSE shows
too, is read as an action where NSE's file is silent. A demerger states no
ratio, so the ex-date's open over the last close is used.

## Run

```bash
cd IndividualStockAnalysis/India/Skills/TechnicalSkills/ChartPattern/scripts
python3 scan.py                          # every company, as of the last day on file
python3 scan.py --only VARROC,M&MFIN     # some companies
python3 scan.py --as-of 2026-06-30       # as things stood that day (nothing later is read)
python3 scan.py --no-charts
python3 evaluate.py                      # the evaluation
python3 -m pytest -q test_skill.py       # offline tests
```

Needs `numpy` and `matplotlib` (`python3 -m pip install numpy matplotlib`).

## Outputs — `Analysis/NiftyTotalMarketAnalysis/ChartPatternAnalysis/`

| File | What |
|---|---|
| `CHART_PATTERN_REPORT.md` | Qualifying breakouts of the last month · qualifying handles forming now · earlier qualifying breakouts and what followed · near misses (one core rule failed, named) · why cups fail · how each rule is read · every company |
| `companies/<SYMBOL>.md` | The company's chart, where it stands, the pattern's key levels, every rule with what was measured and the result, the other bases of the year; for a company with no base, the general rules as they stand today |
| `charts/<SYMBOL>.png` | Weekly bars with the 10- and 30-week averages, the cup and handle shaded, the left peak, cup low, pivot and breakout marked; weekly NSE + BSE volume with its 10-week average |
| `_patterns.csv` | Every base found, every rule's result |
| `chart_pattern_latest.json.gz`, `_eval.json`, `CHART_PATTERN_EVAL.md` | The run, and its evaluation |

## Tests and evaluation

`scripts/test_skill.py` is offline. It covers:
- **Synthetic price paths built to pass**, plus one built to break each rule:
  - a narrow V;
  - a 50% cut;
  - a cup too deep for the market's fall;
  - a handle in the lower half;
  - an upward-wedging handle;
  - a weak-volume breakout;
  - a handle that drops too far;
  - a right side that runs through the peak;
  - no prior uptrend;
  - a base under an earlier top;
  - too little history.
- **No lookahead:** a breakout is found the day before with the same pivot.
- **The data:** weekly bars and averages, the split adjustment, the market's fall.
- **The collector's corporate actions:** a superseded ex-date, an action during a suspension, and a split NSE's file missed (read only when BSE agrees).

`scripts/evaluate.py`:

| | Check | Fails hard when |
|---|---|---|
| E1 | Every company has prices for every trading day on file (suspensions and once-a-week trading listed) | a gap not yet reviewed |
| E2 | NSE and BSE closes of the same day agree within 1% | — (listed) |
| E3 | Every corporate action applied is borne out by its ex-date's price; no large overnight move without one | an unexplained move |
| E4 | The adjusted closes match an independent series (Yahoo, kept for the Darvas skill), net of what Yahoo does not adjust | — (listed) |
| E5 | Every breakout re-run on the bars of the day before: the same cup, handle forming, same pivot | one not found |
| E6 | What the year's breakouts did afterwards: qualifying against not (descriptive) | — |

Exceptions a person has read are in `evals/reviewed_exceptions.csv`.

## Adding a pattern

Write `scripts/patterns/<pattern>.py` beside `cup_with_handle.py`. It needs
`NAME`, `STAGES` and `detect(bars, market, since)`, which returns objects with
the same fields (`stage`, `lip`, `low`, `hs`, `end`, `breakout`, `pivot`,
`checks`, `status`, `qualifies()`). Judge them with the shared rules in
`rules.py` and the pattern's own numbers in `config.py`, then list the module
in `patterns/__init__.py`. The scan, the pages, the charts, the report and the
evaluation pick it up.

## Limits

- **History:** the exchanges' common file layout starts on 8 July 2024. A left peak early in that history has less than a year before it, and the 30% rise is then measured over what there is (three months at least).
- **Prices:** NSE's prices are used, so a company's BSE-only trades are not charted; BSE adds only its volume.
- **Dividends:** prices are not adjusted for dividends, so a large special dividend shows as a gap.
- **Volume:** "normal" volume is the 50-session average before the day, and the weekly volume is the sum of NSE and BSE.
- **Calibration:** rules the document leaves qualitative carry the skill's own numbers. They are stated above and in `config.py`, and can be tuned there.
