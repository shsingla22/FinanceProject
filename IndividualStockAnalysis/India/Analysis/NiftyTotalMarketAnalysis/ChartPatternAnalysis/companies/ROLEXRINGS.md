# ROLEXRINGS — ROLEX RINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹220.00 is 18.2% above the last close ₹186.10.** Does not qualify — fails flat length, flat depth, sideways.

![weekly chart with the general market](../charts/ROLEXRINGS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 811). It ranks 811 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +79.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹186.10 | ₹220.00 | ₹101.70 | 15.4% | ₹183.96 | ₹167.13 | 2,708,662 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹220.00 | 2026-11-12 | ₹220.00 |
| low −17% | 2026-12-04 | ₹182.05 |
| Pivot | 2026-11-12 | ₹220.00 |
| Last close | 2026-12-07 | ₹186.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 120.5% from ₹99.79 (2025-11-24) to ₹220.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 7.3%, 12.2%, 7.0%, 10.0%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 30.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.2% from the base's high ₹220.00 to its low ₹182.05 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -15.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +35.9% from the double bottom pivot ₹161.90 (breakout 2026-08-11) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-20 | Breakout on 2026-09-25 over the pivot ₹189.40 on volume +78.3% vs normal; last close ₹186.10, -1.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Double bottom | 2026-04-22 | Breakout on 2026-08-11 over the pivot ₹161.90 on volume +2360.9% vs normal; last close ₹186.10, +14.9% from the pivot | no | clear uptrend, vs market |
| Flat base | 2026-07-15 | Breakout on 2026-08-11 over the pivot ₹161.90 on volume +2360.9% vs normal; last close ₹186.10, +14.9% from the pivot | no | flat length, flat depth |
| Base on top of base | 2026-02-11 | Breakout on 2026-04-21 over the pivot ₹151.95 on volume +9085.9% vs normal; last close ₹186.10, +22.5% from the pivot | no | clear uptrend, on top |
| Cup with handle | 2025-12-12 | Breakout on 2026-02-11 over the pivot ₹138.00 on volume +293.1% vs normal; last close ₹186.10, +34.9% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge |
| Flat base | 2025-12-12 | Breakout on 2026-02-11 over the pivot ₹138.50 on volume +293.1% vs normal; last close ₹186.10, +34.4% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2025-12-12 | Breakout on 2026-02-09 over the pivot ₹127.70 on volume +23.8% vs normal; last close ₹186.10, +45.7% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
