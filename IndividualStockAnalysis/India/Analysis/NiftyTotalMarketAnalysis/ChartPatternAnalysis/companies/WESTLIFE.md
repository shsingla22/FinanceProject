# WESTLIFE — Westlife Foodworld Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 19 sessions; pivot ₹723.60 is 14.5% above the last close ₹632.00.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/WESTLIFE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +9.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹632.00 | ₹723.60 | ₹398.40 | 12.7% | ₹616.58 | ₹550.79 | 437,484 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹644.35 |
| top +7% | 2026-11-09 | ₹677.85 |
| 2nd base low | 2026-12-03 | ₹602.05 |
| Pivot | 2026-11-19 | ₹723.60 |
| Last close | 2026-12-07 | ₹632.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-07): the left peak is 21.4% under the year's high ₹775.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-07): up 52.8% from ₹398.40 (2026-03-23) to ₹608.95 (2026-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.9%, 11.2%, 12.8%, 6.3%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹636.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.6% over that pivot, to ₹677.85 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹602.05 is 5.3% under the first base's pivot ₹636.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-07 | Breakout on 2026-11-05 over the pivot ₹636.00 on volume -18.0% vs normal; last close ₹632.00, -0.6% from the pivot | no | clear uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Base on top of base | 2026-08-05 | Breakout on 2026-11-05 over the pivot ₹636.00 on volume -18.0% vs normal; last close ₹632.00, -0.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Cup with handle | 2026-02-05 | Breakout on 2026-08-04 over the pivot ₹540.10 on volume -8.0% vs normal; last close ₹632.00, +17.0% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Flat base | 2026-03-30 | Breakout on 2026-08-04 over the pivot ₹540.10 on volume -8.0% vs normal; last close ₹632.00, +17.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Base on top of base | 2026-07-01 | Breakout on 2026-07-21 over the pivot ₹512.40 on volume +1691.2% vs normal; last close ₹632.00, +23.3% from the pivot | no | clear uptrend, prior uptrend, on top, second length, market new lows |
| Cup with handle | 2026-05-12 | Breakout on 2026-07-01 over the pivot ₹501.85 on volume -30.1% vs normal; last close ₹632.00, +25.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
