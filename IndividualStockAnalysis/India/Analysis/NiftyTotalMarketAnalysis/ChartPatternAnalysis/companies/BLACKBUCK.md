# BLACKBUCK — Blackbuck Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 74 sessions; pivot ₹659.70 is 32.0% above the last close ₹499.95.** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/BLACKBUCK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹499.95 | ₹707.40 | ₹496.00 | 29.3% | ₹542.73 | ₹561.34 | 448,903 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-07 | ₹577.65 |
| top +10% | 2026-08-20 | ₹635.00 |
| 2nd base low | 2026-12-07 | ₹497.35 |
| Pivot | 2026-09-22 | ₹659.70 |
| Last close | 2026-12-07 | ₹499.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-13): the left peak is 20.3% under the year's high ₹748.00 (2025-10-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-13): up 39.2% from ₹428.25 (2025-07-03) to ₹596.25 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 8.1%, 6.7%, 10.0%, 2.7%, 5.3%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-09-11, 2026-09-18); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-07 over ₹575.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.4% over that pivot, to ₹635.00 on 2026-08-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹497.35 is 13.5% under the first base's pivot ₹575.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 74 sessions (14.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-19 | Breakout on 2026-08-19 over the pivot ₹596.25 on volume +737.9% vs normal; last close ₹499.95, -16.2% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Cup with handle | 2026-07-13 | Breakout on 2026-08-07 over the pivot ₹575.00 on volume -8.5% vs normal; last close ₹499.95, -13.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
