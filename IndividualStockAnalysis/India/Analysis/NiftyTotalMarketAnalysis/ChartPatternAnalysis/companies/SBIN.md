# SBIN — State Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-18 over the pivot ₹1,124.50 on volume +217.6% vs normal; last close ₹1,129.80, +0.5% from the pivot.** Does not qualify — fails on top.

![weekly chart with the general market](../charts/SBIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +16.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,129.80 | ₹1,234.70 | ₹933.90 | 8.5% | ₹1,048.38 | ₹1,028.06 | 13,794,480 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-06 | ₹1,085.00 |
| top +5% | 2026-08-07 | ₹1,124.50 |
| 2nd base low | 2026-10-08 | ₹937.50 |
| Pivot | 2026-08-07 | ₹1,124.50 |
| Breakout | 2026-11-18 | ₹1,135.00 |
| Last close | 2026-12-07 | ₹1,129.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-24): up 81.6% from ₹680.00 (2025-03-03) to ₹1,234.70 (2026-02-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.1%; the stock's usual weekly range 3.5%); ranges 2.9%, 3.5%, 3.0%, 6.3%, 6.3%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 58.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-06 over ₹1,067.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.4% over that pivot, to ₹1,124.50 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹937.50 is 12.1% under the first base's pivot ₹1,067.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 70 sessions (14.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-18 the stock did not close at a 52-week high; the Nifty 500 stood 1.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +217.6% against the 50-day average on 2026-11-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,135.00, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-24 | Breakout on 2026-08-06 over the pivot ₹1,067.00 on volume +19.2% vs normal; last close ₹1,129.80, +5.9% from the pivot | no | second bottom, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-06 over the pivot ₹1,067.00 on volume +19.2% vs normal; last close ₹1,129.80, +5.9% from the pivot | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-04-20 | Breakout on 2026-07-20 over the pivot ₹1,059.80 on volume +6.9% vs normal; last close ₹1,129.80, +6.6% from the pivot | no | vs market, upper half, breakout volume |
| Ascending base | 2025-01-20 | Breakout on 2026-04-20 over the pivot ₹1,083.60 on volume +72.5% vs normal; last close ₹1,129.80, +4.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Flat base | 2025-11-26 | Breakout on 2026-01-06 over the pivot ₹1,015.50 on volume +0.8% vs normal; last close ₹1,129.80, +11.3% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
