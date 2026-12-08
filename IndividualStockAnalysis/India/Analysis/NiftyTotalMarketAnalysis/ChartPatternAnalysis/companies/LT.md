# LT — Larsen & Toubro Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 121 sessions; pivot ₹4,272.30 is 2.9% above the last close ₹4,150.00 (the same base also meets the flat base rules).** Does not qualify — fails on top.

![weekly chart with the general market](../charts/LT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +1.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,150.00 | ₹4,440.00 | ₹3,288.10 | 6.5% | ₹3,968.12 | ₹3,974.17 | 2,124,477 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹4,169.80 |
| top +2% | 2026-06-15 | ₹4,214.90 |
| 2nd base low | 2026-10-13 | ₹3,592.90 |
| Pivot | 2026-06-25 | ₹4,272.30 |
| Last close | 2026-12-07 | ₹4,150.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-24): up 49.7% from ₹2,965.30 (2025-04-07) to ₹4,440.00 (2026-02-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 6.3%, 3.9%, 2.4%, 3.2%, 2.5%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 85.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-15 over ₹4,149.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.6% over that pivot, to ₹4,214.90 on 2026-06-15 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,592.90 is 13.4% under the first base's pivot ₹4,149.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 121 sessions (24.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹4,259.00 is 2.6% above the last close ₹4,150.00 | no | prior uptrend, second length, market new lows |
| Double bottom | 2026-06-25 | Breakout on 2026-11-09 over the pivot ₹4,125.30 on volume +75.1% vs normal; last close ₹4,150.00, +0.6% from the pivot | no | prior uptrend, vs market, second bottom |
| Base on top of base | 2026-08-25 | Breakout on 2026-11-09 over the pivot ₹4,130.00 on volume +75.1% vs normal; last close ₹4,150.00, +0.5% from the pivot | no | prior uptrend, on top |
| Cup with handle | 2026-06-25 | Breakout on 2026-08-17 over the pivot ₹4,080.00 on volume -45.0% vs normal; last close ₹4,150.00, +1.7% from the pivot | no | prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2026-02-24 | Breakout on 2026-06-15 over the pivot ₹4,149.00 on volume +38.7% vs normal; last close ₹4,150.00, +0.0% from the pivot | no | handle length, upper half, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-06-15 over the pivot ₹4,149.00 on volume +38.7% vs normal; last close ₹4,150.00, +0.0% from the pivot | no | breakout volume |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-16 over the pivot ₹4,199.00 on volume -40.8% vs normal; last close ₹4,150.00, -1.2% from the pivot (the same base also meets the flat base rules) | no | on top, breakout volume |
| Ascending base | 2025-03-27 | Breakout on 2026-02-16 over the pivot ₹4,195.00 on volume -40.8% vs normal; last close ₹4,150.00, -1.1% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, breakout volume |
| Base on top of base | 2025-11-27 | Breakout on 2026-01-01 over the pivot ₹4,140.00 on volume -7.6% vs normal; last close ₹4,150.00, +0.2% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
