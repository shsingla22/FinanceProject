# BHARTIARTL — Bharti Airtel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 15 sessions; pivot ₹2,172.90 is 5.7% above the last close ₹2,055.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/BHARTIARTL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -1.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,055.00 | ₹2,172.90 | ₹1,726.30 | 5.4% | ₹2,010.10 | ₹1,922.16 | 8,675,727 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-27 | ₹1,978.80 |
| top +13% | 2026-11-16 | ₹2,172.30 |
| 2nd base low | 2026-12-03 | ₹2,013.80 |
| Pivot | 2026-11-23 | ₹2,172.90 |
| Last close | 2026-12-07 | ₹2,055.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-05): the left peak is 6.6% under the year's high ₹2,174.50 (2025-11-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-05): up 16.7% from ₹1,740.50 (2026-05-13) to ₹2,031.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 2.3%, 5.6%, 6.5%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 15.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-27 over ₹1,929.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.6% over that pivot, to ₹2,172.30 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,013.80 is 4.4% above the first base's pivot ₹1,929.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-21 | Breakout on 2026-11-03 over the pivot ₹2,031.00 on volume +153.2% vs normal; last close ₹2,055.00, +1.2% from the pivot | no | base length |
| Double bottom | 2026-08-05 | Breakout on 2026-11-03 over the pivot ₹2,005.80 on volume +153.2% vs normal; last close ₹2,055.00, +2.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, second bottom |
| Base on top of base | 2026-07-31 | Breakout on 2026-11-03 over the pivot ₹2,031.00 on volume +153.2% vs normal; last close ₹2,055.00, +1.2% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top |
| Cup with handle | 2026-08-05 | Breakout on 2026-10-27 over the pivot ₹1,929.60 on volume +71.7% vs normal; last close ₹2,055.00, +6.5% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, no wedge |
| Double bottom | 2025-12-23 | Breakout on 2026-07-31 over the pivot ₹1,966.00 on volume -15.5% vs normal; last close ₹2,055.00, +4.5% from the pivot | no | base length, second bottom, upper half, no wedge, breakout volume |
| Base on top of base | 2026-05-18 | Breakout on 2026-07-31 over the pivot ₹1,966.00 on volume -15.5% vs normal; last close ₹2,055.00, +4.5% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-05-18 over the pivot ₹1,929.10 on volume +29.1% vs normal; last close ₹2,055.00, +6.5% from the pivot | no | second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
