# PTCIL — PTC Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-01 over the pivot ₹26,085.00 on volume -13.4% vs normal; last close ₹26,610.00, +2.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails market new lows, breakout volume.

![weekly chart with the general market](../charts/PTCIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +45.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹26,610.00 | ₹27,890.00 | ₹14,499.00 | 4.6% | ₹24,921.00 | ₹21,263.67 | 32,573 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-07 | ₹24,685.00 |
| top +7% | 2026-10-12 | ₹25,875.00 |
| 2nd base low | 2026-10-26 | ₹23,095.00 |
| Pivot | 2026-10-13 | ₹26,085.00 |
| Breakout | 2026-12-01 | ₹26,200.00 |
| Last close | 2026-12-07 | ₹26,610.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-04): up 80.0% from ₹13,400.00 (2025-09-05) to ₹24,125.00 (2026-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 7.5%, 5.9%, 6.2%, 5.7%, 7.0%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 62.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-07 over ₹24,125.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.3% over that pivot, to ₹25,875.00 on 2026-10-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹23,095.00 is 4.3% under the first base's pivot ₹24,125.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 34 sessions (6.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-01 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -13.4% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹26,200.00, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-13 | Breakout on 2026-11-27 over the pivot ₹25,415.00 on volume +273.6% vs normal; last close ₹26,610.00, +4.7% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-10-13 | Breakout on 2026-11-27 over the pivot ₹25,415.00 on volume +273.6% vs normal; last close ₹26,610.00, +4.7% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-09-03 | Breakout on 2026-10-07 over the pivot ₹24,125.00 on volume +239.9% vs normal; last close ₹26,610.00, +10.3% from the pivot (the same base also meets the flat base rules) | no | short advance |
| Base on top of base | 2026-06-02 | Breakout on 2026-08-17 over the pivot ₹19,851.00 on volume +1562.7% vs normal; last close ₹26,610.00, +34.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-12 | Breakout on 2026-06-01 over the pivot ₹17,400.00 on volume +1623.8% vs normal; last close ₹26,610.00, +52.9% from the pivot | no | rounded, upper half, above 10wk |
| Flat base | 2026-05-06 | Breakout on 2026-06-01 over the pivot ₹17,400.00 on volume +1623.8% vs normal; last close ₹26,610.00, +52.9% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
