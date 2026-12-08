# MEESHO — Meesho Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹275.75 is 2.6% above the last close ₹268.65.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/MEESHO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +57.9%, Nifty 500 +3.5%, Nifty Midcap 150 +5.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹268.65 | ₹275.75 | ₹125.56 | 2.6% | ₹244.43 | ₹210.96 | 24,067,394 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹233.53 |
| top +11% | 2026-11-12 | ₹259.00 |
| 2nd base low | 2026-11-26 | ₹248.80 |
| Pivot | 2026-12-07 | ₹275.75 |
| Last close | 2026-12-07 | ₹268.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-12): the left peak is 3.5% under the year's high ₹254.40 (2025-12-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-12): up 95.5% from ₹125.56 (2026-03-16) to ₹245.50 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 5.6%; the stock's usual weekly range 9.4%); ranges 11.8%, 5.5%, 6.5%, 7.4%, 3.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 62.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹232.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹259.00 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹248.80 is 7.0% above the first base's pivot ₹232.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-22 | Breakout on 2026-11-11 over the pivot ₹245.50 on volume +54.6% vs normal; last close ₹268.65, +9.4% from the pivot | no | flat depth |
| Cup with handle | 2026-10-12 | Breakout on 2026-11-05 over the pivot ₹232.50 on volume -35.1% vs normal; last close ₹268.65, +15.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-09 over the pivot ₹216.67 on volume +80.9% vs normal; last close ₹268.65, +24.0% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-07-09 | Breakout on 2026-08-20 over the pivot ₹200.00 on volume +50.7% vs normal; last close ₹268.65, +34.3% from the pivot | no | clear uptrend |
| Double bottom | 2026-07-09 | Breakout on 2026-08-17 over the pivot ₹193.20 on volume -79.0% vs normal; last close ₹268.65, +39.1% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
