# TIMKEN — Timken India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹3,236.90 is 8.6% above the last close ₹2,981.70.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/TIMKEN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,981.70 | ₹3,925.00 | ₹2,687.90 | 24.0% | ₹2,976.07 | ₹3,214.88 | 74,508 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-17 | ₹3,148.50 |
| top +1% | 2026-11-17 | ₹3,160.00 |
| 2nd base low | 2026-12-07 | ₹2,936.60 |
| Pivot | 2026-12-01 | ₹3,236.90 |
| Last close | 2026-12-07 | ₹2,981.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 13.6% under the year's high ₹3,925.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 21.1% from ₹2,800.50 (2025-11-28) to ₹3,390.40 (2026-08-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 3.0%, 2.9%, 9.6%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-17 over ₹3,141.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.6% over that pivot, to ₹3,160.00 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,936.60 is 6.5% under the first base's pivot ₹3,141.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-06 | Breakout on 2026-11-17 over the pivot ₹3,141.10 on volume -36.7% vs normal; last close ₹2,981.70, -5.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-02-27 | Breakout on 2026-04-22 over the pivot ₹3,618.00 on volume +116.2% vs normal; last close ₹2,981.70, -17.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Saucer with handle | 2025-07-23 | Breakout on 2026-02-26 over the pivot ₹3,356.00 on volume -33.0% vs normal; last close ₹2,981.70, -11.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹3,356.00 on volume -33.0% vs normal; last close ₹2,981.70, -11.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume |
| Base on top of base | 2025-10-31 | Breakout on 2026-02-03 over the pivot ₹3,179.00 on volume +598.8% vs normal; last close ₹2,981.70, -6.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
