# DYCL — DYNAMIC CABLES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹394.85 is 20.8% above the last close ₹326.75.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/DYCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,146). It ranks 1,146 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -3.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹326.75 | ₹560.00 | ₹236.80 | 41.6% | ₹357.04 | ₹385.61 | 266,693 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹394.85 | 2026-11-11 | ₹394.85 |
| low −18% | 2026-11-27 | ₹325.00 |
| Pivot | 2026-11-11 | ₹394.85 |
| Last close | 2026-12-07 | ₹326.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.5% under the year's high ₹560.00 (2026-09-01) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.7% from ₹236.80 (2026-03-30) to ₹394.85 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 7.3%, 9.2%, 6.4%, 4.9%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.7% from the base's high ₹394.85 to its low ₹325.00 (2026-11-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.7% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +2.3% from the cup with handle pivot ₹385.80 (breakout 2026-07-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Breakout on 2026-08-28 over the pivot ₹475.00 on volume +74.6% vs normal; last close ₹326.75, -31.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Saucer with handle | 2025-10-27 | Breakout on 2026-07-20 over the pivot ₹425.85 on volume +2628.4% vs normal; last close ₹326.75, -23.3% from the pivot | no | clear uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-14 over the pivot ₹385.80 on volume +1677.6% vs normal; last close ₹326.75, -15.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
