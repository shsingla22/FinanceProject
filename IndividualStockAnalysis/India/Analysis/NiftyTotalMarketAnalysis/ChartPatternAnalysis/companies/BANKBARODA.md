# BANKBARODA — Bank of Baroda

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹290.40 on volume -29.4% vs normal; last close ₹292.35, +0.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/BANKBARODA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -1.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹292.35 | ₹325.50 | ₹223.82 | 10.2% | ₹260.17 | ₹254.64 | 11,518,349 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹241.31 |
| top +20% | 2026-11-20 | ₹288.80 |
| 2nd base low | 2026-11-25 | ₹272.23 |
| Pivot | 2026-12-04 | ₹290.40 |
| Breakout | 2026-12-07 | ₹292.35 |
| Last close | 2026-12-07 | ₹292.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-12): the left peak is 22.8% under the year's high ₹325.50 (2026-02-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-12): up 8.9% from ₹230.81 (2025-08-29) to ₹251.40 (2026-08-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.9%, 6.3%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 65.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹240.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.8% over that pivot, to ₹288.80 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹272.23 is 13.0% above the first base's pivot ₹240.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -29.4% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹292.35, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-23 | Breakout on 2026-11-19 over the pivot ₹276.85 on volume +163.9% vs normal; last close ₹292.35, +5.6% from the pivot | no | clear uptrend, prior uptrend, vs market, shakeout |
| Cup with handle | 2026-08-12 | Breakout on 2026-10-29 over the pivot ₹240.99 on volume +6.7% vs normal; last close ₹292.35, +21.3% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-08-12 | Breakout on 2026-10-29 over the pivot ₹240.99 on volume +6.7% vs normal; last close ₹292.35, +21.3% from the pivot | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-18 over the pivot ₹282.50 on volume -5.0% vs normal; last close ₹292.35, +3.5% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-04-20 | Breakout on 2026-05-25 over the pivot ₹271.90 on volume +56.4% vs normal; last close ₹292.35, +7.5% from the pivot | no | clear uptrend, depth, vs market, base length |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-25 over the pivot ₹315.25 on volume -2.6% vs normal; last close ₹292.35, -7.3% from the pivot (the same base also meets the flat base rules) | no | on top, breakout volume |
| Cup with handle | 2026-01-16 | Breakout on 2026-02-17 over the pivot ₹295.00 on volume +101.6% vs normal; last close ₹292.35, -0.9% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2025-12-02 | Breakout on 2026-01-02 over the pivot ₹303.95 on volume +13.4% vs normal; last close ₹292.35, -3.8% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
