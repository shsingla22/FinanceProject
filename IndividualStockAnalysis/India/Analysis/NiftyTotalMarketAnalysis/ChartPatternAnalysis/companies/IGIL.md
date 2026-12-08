# IGIL — International Gemological Institute Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹453.65 on volume +233.0% vs normal; last close ₹486.15, +7.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, short advance, second length, market new lows.

![weekly chart with the general market](../charts/IGIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +47.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹486.15 | ₹507.35 | ₹287.00 | 4.2% | ₹412.09 | ₹368.44 | 2,008,453 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-22 | ₹353.20 |
| top +27% | 2026-11-08 | ₹430.30 |
| 2nd base low | 2026-11-26 | ₹413.25 |
| Pivot | 2026-11-11 | ₹453.65 |
| Breakout | 2026-11-30 | ₹470.90 |
| Last close | 2026-12-07 | ₹486.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 16.0% under the year's high ₹442.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 29.4% from ₹287.00 (2026-01-27) to ₹371.40 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 9.3%, 7.5%, 8.3%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 83.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23, 2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-22 over ₹337.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +27.3% over that pivot, to ₹430.30 on 2026-11-08 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹413.25 is 22.3% above the first base's pivot ₹337.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +233.0% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹470.90, +3.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-10-22 over the pivot ₹337.90 on volume +1203.5% vs normal; last close ₹486.15, +43.9% from the pivot | no | clear uptrend, prior uptrend, base length |
| Flat base | 2026-09-18 | Breakout on 2026-10-22 over the pivot ₹337.90 on volume +1203.5% vs normal; last close ₹486.15, +43.9% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2025-12-29 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹486.15, +40.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹486.15, +40.6% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-11-06 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹486.15, +40.6% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2025-12-29 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹486.15, +40.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
