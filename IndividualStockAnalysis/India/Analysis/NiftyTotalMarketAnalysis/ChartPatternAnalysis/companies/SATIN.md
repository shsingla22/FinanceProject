# SATIN — SATIN CREDIT NET LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 22 sessions; pivot ₹273.49 is 18.3% above the last close ₹231.25 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/SATIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,078). It ranks 1,078 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +51.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹231.25 | ₹274.14 | ₹135.81 | 15.7% | ₹241.54 | ₹235.92 | 615,766 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹251.18 |
| top +11% | 2026-11-05 | ₹266.32 |
| 2nd base low | 2026-12-07 | ₹227.99 |
| Pivot | 2026-11-13 | ₹273.49 |
| Last close | 2026-12-07 | ₹231.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-29): the left peak is 11.0% under the year's high ₹274.14 (2026-07-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-29): up 79.7% from ₹135.81 (2025-12-09) to ₹244.00 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 11.1%, 5.9%, 5.2%, 4.9%, 10.4%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹239.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.2% over that pivot, to ₹266.32 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹227.99 is 4.8% under the first base's pivot ₹239.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-29 | Breakout on 2026-10-29 over the pivot ₹239.40 on volume +2249.9% vs normal; last close ₹231.25, -3.4% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-27 | Breakout on 2026-10-29 over the pivot ₹239.40 on volume +2249.9% vs normal; last close ₹231.25, -3.4% from the pivot | no | vs market, second bottom, upper half, above 10wk |
| Flat base | 2026-09-29 | Breakout on 2026-10-29 over the pivot ₹244.00 on volume +2249.9% vs normal; last close ₹231.25, -5.2% from the pivot | no | clear uptrend, flat length, flat depth |
| Flat base | 2026-05-12 | Breakout on 2026-07-01 over the pivot ₹248.20 on volume +21.9% vs normal; last close ₹231.25, -6.8% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2025-07-04 | Breakout on 2026-04-17 over the pivot ₹164.00 on volume +739.1% vs normal; last close ₹231.25, +41.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2025-10-27 | Breakout on 2026-04-17 over the pivot ₹166.90 on volume +739.1% vs normal; last close ₹231.25, +38.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Double bottom | 2026-01-29 | Breakout on 2026-04-08 over the pivot ₹155.80 on volume +39.2% vs normal; last close ₹231.25, +48.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
