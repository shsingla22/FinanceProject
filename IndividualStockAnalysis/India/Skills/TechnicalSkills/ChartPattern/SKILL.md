---
name: chart-pattern
description: Find and judge the chart patterns of "Common chart patterns" in the NiftyTotalMarket companies — seven different patterns (cup with handle, saucer with handle, double bottom, flat base, high tight flag, base on top of base, ascending base), each by its own rules and the document's general rules, overlaid with its sections 9–12 (wide and loose structures, faulty patterns, relative strength against the Nifty 500, newer stocks), with the general market (Nifty 50, Midcap, Smallcap and more) read from NSE's index files. Daily NSE prices and NSE + BSE volume from the exchanges' own files, adjusted for splits and bonuses; a weekly chart with the market beneath and a page per company, and one report.
---

# ChartPattern skill

*Every pattern and every rule, exactly how each is measured, with a worked example: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document *Common chart patterns* gives **general rules for strong price
patterns** and the rules of **seven different patterns**. Each pattern is its
own module, with its own way of being found and its own rules, and each is
also judged by the general rules.

| Pattern | Module | Its own core rules, in brief |
|---|---|---|
| Cup with handle | `patterns/cup_with_handle.py` | 12–50% deep · ≤ 2.5× the market's fall · rounded · 3–6 months · the handle: 1–6 weeks, shakeout, upper half, above the 10-week average, no upward wedge, ≤ 12% drop |
| Saucer with handle | `patterns/saucer_with_handle.py` | longer than a cup (over 6 months, up to 15) · shallower (≤ 25%) · rounded · ≤ 2.5× the market · the cup's handle rules |
| Double bottom | `patterns/double_bottom.py` | second bottom matches or slightly undercuts the first (−4% to +1%) · middle of the W a little below the peak (≤ 15%) · depth and length like a cup's · the pivot at the middle, or a handle's high (then the cup's handle rules) |
| Flat base | `patterns/flat_base.py` | sideways ≥ 5 weeks · corrects ≤ 15% · moves straight sideways · (usually after a 20%+ advance off a cup, saucer or double bottom) |
| High tight flag | `patterns/high_tight_flag.py` | a pole of 100%+ in 4–8 weeks · a flag ≤ 25% deep · volume subsiding in the flag · (3–5 weeks, tight closes, a bull market) |
| Base on top of base | `patterns/base_on_base.py` | an earlier base broke out but advanced < 20% · a second base on top of it (low ≤ 10% under the first pivot) of ≥ 4 weeks · the market makes new lows meanwhile · (first to new highs) |
| Ascending base | `patterns/ascending_base.py` | three 10–20% pullbacks · each low higher · the market declining in each · (after a run-up off a base; 9–18 weeks) |

Shared rules:
- **General rules, every pattern** (`rules.py`). Core: a clear and definite uptrend into the base, and a 30%+ prior rise. Strengtheners: tight weeks, volume drying up at the low, and accumulation on weekly volume.
- **Breakout, every pattern.** A close over the pivot on volume at least 40% above the 50-day average (the document's cup number).
- **Sections 9–11, every pattern** (`overlay.py`, added to each pattern's own checks — the seven patterns themselves are unchanged). Core: not wide and loose (40%+ deep *and* 6+ months to the last low) · 7+ weeks of consolidation (a flat base 5+, a square box 4–7 weeks ≤ 15% deep; high tight flags excepted) · no heavy selling volume in the base · fewer than three bottoms · the RS line (stock ÷ Nifty 500) not falling throughout the base · an RS decline offset by as long an RS improvement · the stock beating the Nifty 500 over the six months into the base's end. Strengtheners: the RS line improving over the base's last 6 weeks · not a head and shoulders. After a breakout, §11's sell signal: 20%+ above the pivot with the RS line at a 52-week high.
- **Section 12, newer stocks** (`overlay.py`). NSE's listing date (`PriceVolume/NiftyTotalMarket/_listings.csv`) marks each company listed in the last 15 years (5–10 years: young), and newcomers bouncing back: a 52-week low made in a Nifty 500 correction after a 15%+ fall (not a listing-day low), the close now 25%+ above it and over a rising 10-week average. The report lists them; it is not a rule a pattern must pass.
- **Qualifying.** A pattern qualifies when every core rule passes — its own, the general rules and sections 9–11. The report also shows which patterns pass their own rules but are set aside by sections 9–11. Section 9's earnings rule (a drastic increase in earnings) is not measured: the store holds prices and volume only.

## The general market — `scripts/market.py`

NSE's index file gives Nifty 50, Next 50, 100, 500, Total Market, Midcap 150 / 100, Smallcap 250 / 100 and Microcap 250, each with close, volume and turnover. From these the skill reads:
- each index's **phase**: uptrend = above its rising 30-week average; correction = below its falling one;
- its **new three-month lows**;
- its **falls**, and its **turnover** against normal.

These serve the rules that need the market:
- the cup's, saucer's and double bottom's "2.5 times the market decline";
- the high tight flag's "bull market";
- the base on top of base's "market keeps making new lows" and "first to emerge to new highs";
- the ascending base's "each pullback due to the market declining".

The report opens with the market. Every chart shows it in a third panel: Nifty 50, Midcap 150, Smallcap 250 and the stock's relative strength, with corrections shaded.

## Data — `IndividualStockAnalysis/India/PriceVolume/`

```bash
cd IndividualStockAnalysis/India/PriceVolume
python3 fetch_price_volume.py                     # every day missing, up to today
python3 fetch_price_volume.py --reread-indices    # NSE's index files again (all indices, with volume and turnover)
python3 fetch_price_volume.py --reread-actions    # NSE's corporate-action files again
python3 fetch_price_volume.py --add CENTUM        # a company outside the index list (kept from then on)
python3 fetch_price_volume.py --listings          # NSE's listing date of every company (_listings.csv, for section 12)
```

The store holds the Nifty Total Market members and the rest of the 1,250 largest
companies by market value (the size list, added with `--add`). The report marks
each company **NTM** or **Size**; a size-list company ranked beyond 750 is
compared with the Nifty Microcap 250, the nearest index.

## Run

**Refresh first:** `python3 ../run_all.py` (in `Skills/TechnicalSkills/`) brings the data up to today and then runs the three skills; the commands below are the single steps.

```bash
cd IndividualStockAnalysis/India/Skills/TechnicalSkills/ChartPattern/scripts
python3 scan.py                          # every company, as of the last day on file
python3 scan.py --only VARROC,PGIL       # some companies (joins the same day's full report)
python3 scan.py --as-of 2026-06-30       # as things stood that day (nothing later is read)
python3 evaluate.py                      # the evaluation
python3 backtest.py --start 2022-04-01 --end 2025-03-31   # replay the skill day by day over a past period (store Backtest2022to2025)
python3 -m pytest -q test_skill.py       # 45 offline tests
```

Needs `numpy` and `matplotlib`.

## Outputs — `Analysis/NiftyTotalMarketAnalysis/ChartPatternAnalysis/`

| File | What |
|---|---|
| `CHART_PATTERN_REPORT.md` | The general market · the seven patterns at a glance · qualifying breakouts of the last month · qualifying patterns forming now (with §11's sell signal) · earlier qualifying breakouts and what followed · near misses by pattern · why each pattern fails · what sections 9–11 change · newer stocks (§12) · volume in the last 3 weeks against the 10 before · how every rule is read · every company |
| `companies/<SYMBOL>.md` | The chart; the market around the stock; the last 3 weeks' volume against the 10 weeks before, week by week, with the price's move; where it stands; the pattern's points; every rule with the document's words, the measurement and the result; the other patterns found |
| `charts/<SYMBOL>.png` | Price (the pattern drawn on it), weekly volume, and the general market, with corrections shaded |
| `_patterns.csv`, `chart_pattern_latest.json.gz` | Every pattern found, every rule's result |
| `CHART_PATTERN_EVAL.md`, `_eval.json` | The evaluation |

## Tests and evaluation

- **Tests:** a synthetic price path built to pass each pattern, and variants that break its defining rules; weeks of known volume for the last-three-weeks reading (a short week, each level and each price move at its edge); for sections 9–12, paths and markets built to pass and fail each check (`test_skill.py`).
- **Evaluation:** E1 coverage · E2 NSE vs BSE · E3 corporate actions · E4 a second price source · E5 every breakout of every pattern found forming the day before · E6 what the breakouts did afterwards, by pattern (`evaluate.py`).
- **Reviewed exceptions** are kept in `evals/reviewed_exceptions.csv`.

## Adding a pattern

Write `scripts/patterns/<pattern>.py` with:
- `NAME`, `KEY`, `STAGES`, `METHOD` (how its rules are read);
- `detect(bars, market, since, context)`, returning `common.Pattern` records.

The shared parts are in `patterns/common.py`: `general()` for the general rules, `handle_checks()`, `breakout_checks()`, `status()`. Give it `marks` and `spans` so the chart can draw it, then list it in `patterns/__init__.py`.

## Limits

See section 14 of HOW_THE_SKILL_WORKS.md:
- **History** starts on 8 July 2024.
- **Qualitative rules** (the market's phase, "a little below", "keep making new lows" …) are read with the skill's own numbers.
- **Breakout volume:** +40% is applied to every pattern.
- **Relative strength** is read against the Nifty 500 for every company; **listing dates** are NSE's (a company listed earlier on BSE alone counts from its NSE listing).
- **Overlaps:** one base meeting two patterns' rules is listed once, as the more specific; bases of one kind breaking out together (or forming under one pivot) are listed once.

## Backtest

`scripts/backtest.py` replays the skill on every trading day of a past
period, for every company that was in the point-in-time universe that month
(the rolling month-by-month list of the largest companies by market value,
companies since delisted or renamed included), on the bars and the indices as
they stood at that day's close. A **buy** is a breakout that day passing every
core rule. The buy price is the day's close; what followed is the highest
price traded afterwards and the latest close. Prices come from
`PriceVolume/Backtest2022to2025/` (the exchanges' files from 2020). The report,
with data checks on every company bought, is written to
`Analysis/NiftyTotalMarketAnalysis/ChartPatternAnalysis/Backtest_<start>_to_<end>/`.
The report on file was run before sections 9–12 were added; a new run applies them (the backtest store has no listing file, so section 12 is left out there).
