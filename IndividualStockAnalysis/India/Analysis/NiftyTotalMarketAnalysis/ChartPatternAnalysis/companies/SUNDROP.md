# SUNDROP — SUNDROP BRANDS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹667.95 is 4.8% above the last close ₹637.20.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/SUNDROP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,041). It ranks 1,041 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -14.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹637.20 | ₹775.00 | ₹556.00 | 17.8% | ₹633.20 | ₹657.42 | 24,210 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹667.95 | 2026-11-13 | ₹667.95 |
| low −10% | 2026-11-19 | ₹598.80 |
| Pivot | 2026-11-13 | ₹667.95 |
| Last close | 2026-12-07 | ₹637.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.0% under the year's high ₹795.00 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.1% from ₹556.00 (2026-03-30) to ₹667.95 (2026-11-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 5.6%, 8.9%, 4.0%, 7.5%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 64.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.4% from the base's high ₹667.95 to its low ₹598.80 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -2.5% from the cup with handle pivot ₹685.00 (breakout 2026-09-21) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-22 | Second base forming for 52 sessions; pivot ₹775.00 is 21.6% above the last close ₹637.20 | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2026-06-12 | Breakout on 2026-09-22 over the pivot ₹718.70 on volume +919.6% vs normal; last close ₹637.20, -11.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, handle length, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-11 | Breakout on 2026-09-22 over the pivot ₹718.70 on volume +919.6% vs normal; last close ₹637.20, -11.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, no wedge |
| Flat base | 2026-05-11 | Breakout on 2026-09-22 over the pivot ₹723.00 on volume +919.6% vs normal; last close ₹637.20, -11.9% from the pivot | no | clear uptrend |
| Cup with handle | 2026-08-07 | Breakout on 2026-09-21 over the pivot ₹685.00 on volume +787.1% vs normal; last close ₹637.20, -7.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| Double bottom | 2026-08-07 | Breakout on 2026-09-21 over the pivot ₹685.00 on volume +787.1% vs normal; last close ₹637.20, -7.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
