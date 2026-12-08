# MANGLMCEM — MANGALAM CEMENT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹963.35 is 0.7% above the last close ₹957.05.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/MANGLMCEM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,037). It ranks 1,037 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +29.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹957.05 | ₹1,120.00 | ₹702.65 | 14.5% | ₹916.13 | ₹939.76 | 76,230 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹963.35 | 2026-11-11 | ₹963.35 |
| low −11% | 2026-11-25 | ₹860.40 |
| Pivot | 2026-11-11 | ₹963.35 |
| Last close | 2026-12-07 | ₹957.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.0% under the year's high ₹1,120.00 (2026-09-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.8% from ₹679.35 (2025-11-27) to ₹963.35 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 8.3%, 7.1%, 4.8%, 4.3%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 42.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.7% from the base's high ₹963.35 to its low ₹860.40 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +6.4% from the double bottom pivot ₹905.00 (breakout 2026-06-24) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-15 | Breakout on 2026-08-21 over the pivot ₹1,023.45 on volume +509.3% vs normal; last close ₹957.05, -6.5% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top, market new lows |
| Base on top of base | 2026-02-25 | Breakout on 2026-07-15 over the pivot ₹974.95 on volume +64.8% vs normal; last close ₹957.05, -1.8% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-04-22 | Breakout on 2026-06-24 over the pivot ₹905.00 on volume +29.8% vs normal; last close ₹957.05, +5.8% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹855.00 on volume +39.1% vs normal; last close ₹957.05, +11.9% from the pivot | no | base length, second bottom, breakout volume |
| Base on top of base | 2025-09-03 | Breakout on 2026-02-17 over the pivot ₹827.20 on volume +888.2% vs normal; last close ₹957.05, +15.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
