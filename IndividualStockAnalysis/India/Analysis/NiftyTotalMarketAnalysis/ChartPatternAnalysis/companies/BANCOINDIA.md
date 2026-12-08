# BANCOINDIA — Banco Products (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹731.55 is 4.5% above the last close ₹700.35.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/BANCOINDIA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +2.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹700.35 | ₹757.00 | ₹502.00 | 7.5% | ₹648.94 | ₹642.96 | 338,337 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹618.80 |
| top +17% | 2026-11-17 | ₹723.80 |
| 2nd base low | 2026-11-26 | ₹676.30 |
| Pivot | 2026-11-19 | ₹731.55 |
| Last close | 2026-12-07 | ₹700.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 21.2% under the year's high ₹879.80 (2025-10-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 38.2% from ₹502.00 (2026-03-30) to ₹693.60 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.3%, 6.2%, 5.4%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 56.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 1 such down week(s) (2026-11-13) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹618.20 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.1% over that pivot, to ₹723.80 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹676.30 is 9.4% above the first base's pivot ₹618.20 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-06 | Breakout on 2026-11-17 over the pivot ₹697.90 on volume +521.1% vs normal; last close ₹700.35, +0.4% from the pivot | no | clear uptrend, rounded, shakeout |
| Double bottom | 2026-07-03 | Breakout on 2026-11-17 over the pivot ₹697.90 on volume +521.1% vs normal; last close ₹700.35, +0.4% from the pivot | no | clear uptrend, vs market, second bottom, shakeout, upper half |
| Double bottom | 2026-08-06 | Breakout on 2026-11-05 over the pivot ₹618.20 on volume +48.3% vs normal; last close ₹700.35, +13.3% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Double bottom | 2026-09-09 | Breakout on 2026-11-05 over the pivot ₹618.20 on volume +48.3% vs normal; last close ₹700.35, +13.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-12 over the pivot ₹688.00 on volume +195.1% vs normal; last close ₹700.35, +1.8% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-29 over the pivot ₹652.60 on volume +1060.8% vs normal; last close ₹700.35, +7.3% from the pivot | no | clear uptrend, upper half, above 10wk, no wedge, handle drop |
| Ascending base | 2025-04-22 | Breakout on 2026-05-29 over the pivot ₹652.60 on volume +1060.8% vs normal; last close ₹700.35, +7.3% from the pivot | no | clear uptrend, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
