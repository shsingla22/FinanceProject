# TECHM — Tech Mahindra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹934.70 on volume -13.7% vs normal; last close ₹963.05, +3.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume.

![weekly chart with the general market](../charts/TECHM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +25.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹963.05 | ₹964.00 | ₹652.05 | 0.1% | ₹889.64 | ₹805.93 | 6,324,413 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-15 | ₹825.00 |
| top +12% | 2026-10-21 | ₹917.35 |
| 2nd base low | 2026-11-19 | ₹849.25 |
| Pivot | 2026-11-27 | ₹934.70 |
| Breakout | 2026-11-30 | ₹950.50 |
| Last close | 2026-12-07 | ₹963.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-30): the left peak is 9.0% under the year's high ₹927.00 (2026-02-03); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-30): up 29.3% from ₹652.05 (2026-03-09) to ₹843.30 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 5.2%, 4.5%, 5.4%, 3.9%, 5.4%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 80.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-15 over ₹816.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.3% over that pivot, to ₹917.35 on 2026-10-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹849.25 is 4.0% above the first base's pivot ₹816.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -13.7% against the 50-day average on 2026-11-30 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹950.50, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-02-03 | Breakout on 2026-10-16 over the pivot ₹843.30 on volume +790.3% vs normal; last close ₹963.05, +14.2% from the pivot | no | saucer shallow, vs market, handle length, upper half, above 10wk |
| Base on top of base | 2026-07-29 | Breakout on 2026-10-16 over the pivot ₹843.30 on volume +790.3% vs normal; last close ₹963.05, +14.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-07-30 | Breakout on 2026-10-15 over the pivot ₹816.60 on volume +279.4% vs normal; last close ₹963.05, +17.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, upper half, above 10wk |
| Cup with handle | 2026-06-02 | Breakout on 2026-07-28 over the pivot ₹807.30 on volume +81.2% vs normal; last close ₹963.05, +19.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, no wedge |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-28 over the pivot ₹807.30 on volume +81.2% vs normal; last close ₹963.05, +19.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Ascending base | 2026-04-20 | Breakout on 2026-07-28 over the pivot ₹794.50 on volume +81.2% vs normal; last close ₹963.05, +21.2% from the pivot | no | clear uptrend, prior uptrend, higher lows, market pullbacks |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹738.40 on volume -5.9% vs normal; last close ₹963.05, +30.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-04-20 | Breakout on 2026-06-01 over the pivot ₹753.40 on volume +119.2% vs normal; last close ₹963.05, +27.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-04-20 | Breakout on 2026-06-01 over the pivot ₹765.65 on volume +119.2% vs normal; last close ₹963.05, +25.8% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2025-12-22 | Breakout on 2026-01-16 over the pivot ₹824.90 on volume +115.5% vs normal; last close ₹963.05, +16.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2025-06-18 | Breakout on 2025-12-18 over the pivot ₹797.85 on volume -7.1% vs normal; last close ₹963.05, +20.7% from the pivot | no | clear uptrend, vs market, shakeout, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
