# ICIL — Indo Count Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹474.65 on volume +76.2% vs normal; last close ₹688.30, +45.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails on top, second length.

![weekly chart with the general market](../charts/ICIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +114.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹688.30 | ₹699.00 | ₹216.90 | 1.5% | ₹531.11 | ₹445.60 | 1,006,626 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-31 | ₹469.45 |
| top +3% | 2026-08-31 | ₹474.65 |
| 2nd base low | 2026-09-16 | ₹408.05 |
| Pivot | 2026-08-31 | ₹474.65 |
| Breakout | 2026-09-23 | ₹476.55 |
| Last close | 2026-12-07 | ₹688.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-03): up 113.8% from ₹216.90 (2026-03-23) to ₹463.80 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 11.4%, 10.1%, 9.2%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 43.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-31 over ₹462.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.7% over that pivot, to ₹474.65 on 2026-08-31 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹408.05 is 11.7% under the first base's pivot ₹462.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +76.2% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹476.55, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Breakout on 2026-08-31 over the pivot ₹462.00 on volume +96.1% vs normal; last close ₹688.30, +49.0% from the pivot | no | vs market, base length, shakeout, upper half |
| Flat base | 2026-07-03 | Breakout on 2026-08-31 over the pivot ₹463.80 on volume +96.1% vs normal; last close ₹688.30, +48.4% from the pivot | no | flat depth |
| Base on top of base | 2026-06-02 | Breakout on 2026-06-18 over the pivot ₹360.40 on volume +1027.3% vs normal; last close ₹688.30, +91.0% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2025-05-14 | Breakout on 2026-06-02 over the pivot ₹327.00 on volume +259.8% vs normal; last close ₹688.30, +110.5% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
