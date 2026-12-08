# IPCALAB — Ipca Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 99 sessions; pivot ₹2,038.00 is 13.3% above the last close ₹1,798.80.** Does not qualify — fails on top.

![weekly chart with the general market](../charts/IPCALAB.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +26.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,798.80 | ₹2,038.00 | ₹1,361.70 | 11.7% | ₹1,868.59 | ₹1,813.61 | 322,917 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-30 | ₹1,701.00 |
| top +14% | 2026-07-16 | ₹1,909.90 |
| 2nd base low | 2026-11-27 | ₹1,458.40 |
| Pivot | 2026-09-18 | ₹2,038.00 |
| Last close | 2026-12-07 | ₹1,798.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-20): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-20): up 34.1% from ₹1,251.60 (2025-10-24) to ₹1,678.30 (2026-05-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 6.2%, 6.5%, 4.0%, 22.5%, 7.4%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 45.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-08-21, 2026-11-08, 2026-12-04); 1 such down week(s) (2026-08-14) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-30 over ₹1,670.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.4% over that pivot, to ₹1,909.90 on 2026-07-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,458.40 is 12.7% under the first base's pivot ₹1,670.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 99 sessions (19.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-20 | Breakout on 2026-06-30 over the pivot ₹1,670.00 on volume +232.3% vs normal; last close ₹1,798.80, +7.7% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-01-09 | Breakout on 2026-06-30 over the pivot ₹1,678.30 on volume +232.3% vs normal; last close ₹1,798.80, +7.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Base on top of base | 2025-11-14 | Breakout on 2026-01-09 over the pivot ₹1,550.00 on volume +115.2% vs normal; last close ₹1,798.80, +16.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2025-11-17 | Breakout on 2026-01-08 over the pivot ₹1,521.50 on volume +53.4% vs normal; last close ₹1,798.80, +18.2% from the pivot | no | clear uptrend, market new lows |
| Double bottom | 2025-11-14 | Breakout on 2026-01-07 over the pivot ₹1,487.90 on volume +47.5% vs normal; last close ₹1,798.80, +20.9% from the pivot | no | clear uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
