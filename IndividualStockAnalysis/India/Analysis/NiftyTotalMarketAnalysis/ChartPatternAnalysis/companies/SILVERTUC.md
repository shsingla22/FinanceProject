# SILVERTUC — SILVER TOUCH TECHNO LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹149.28 is 9.2% above the last close ₹136.69.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/SILVERTUC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,203). It ranks 1,203 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +75.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹136.69 | ₹216.80 | ₹70.81 | 37.0% | ₹128.08 | ₹160.92 | 367,476 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹149.28 | 2026-11-16 | ₹149.28 |
| low −19% | 2026-11-19 | ₹120.93 |
| Pivot | 2026-11-16 | ₹149.28 |
| Last close | 2026-12-07 | ₹136.69 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.1% under the year's high ₹216.80 (2026-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 110.8% from ₹70.81 (2025-12-09) to ₹149.28 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 7.0%; the stock's usual weekly range 11.6%); ranges 22.4%, 5.2%, 7.8%, 5.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 67.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.0% from the base's high ₹149.28 to its low ₹120.93 (2026-11-19) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.1% from the double bottom pivot ₹194.00 (breakout 2026-07-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-15 | Breakout on 2026-07-29 over the pivot ₹209.80 on volume +41.7% vs normal; last close ₹136.69, -34.8% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Double bottom | 2026-06-16 | Breakout on 2026-07-14 over the pivot ₹194.00 on volume +81.9% vs normal; last close ₹136.69, -29.5% from the pivot | no | vs market, base length |
| Flat base | 2026-05-04 | Breakout on 2026-06-01 over the pivot ₹169.00 on volume -49.2% vs normal; last close ₹136.69, -19.1% from the pivot — since fallen below the base's last low | no | flat length, flat depth, breakout volume |
| Cup with handle | 2025-11-18 | Breakout on 2025-12-24 over the pivot ₹88.60 on volume +163.4% vs normal; last close ₹136.69, +54.3% from the pivot | no | vs market, rounded, base length, shakeout, no wedge |
| Base on top of base | 2025-11-07 | Breakout on 2025-12-16 over the pivot ₹86.60 on volume +229.8% vs normal; last close ₹136.69, +57.8% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market new lows |
| Ascending base | 2025-09-15 | Breakout on 2025-12-15 over the pivot ₹80.00 on volume +135.0% vs normal; last close ₹136.69, +70.9% from the pivot | no | prior uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
