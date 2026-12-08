# PARKHOSPS — Park Medi World Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹267.40 is 11.7% above the last close ₹239.45.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/PARKHOSPS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +61.8%, Nifty 500 +3.2%, Nifty Microcap 250 +13.6%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹239.45 | ₹305.00 | ₹138.10 | 21.5% | ₹240.14 | ₹267.99 | 816,007 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹267.40 | 2026-11-09 | ₹267.40 |
| low −14% | 2026-12-04 | ₹228.70 |
| Pivot | 2026-11-09 | ₹267.40 |
| Last close | 2026-12-07 | ₹239.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹305.00 (2026-07-01) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.6% from ₹138.10 (2025-12-18) to ₹267.40 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 13.9%, 7.4%, 4.7%, 8.7%, 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 25.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.5% from the base's high ₹267.40 to its low ₹228.70 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.9% from the double bottom pivot ₹287.25 (breakout 2026-07-31) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-01 | Breakout on 2026-07-31 over the pivot ₹287.25 on volume +180.3% vs normal; last close ₹239.45, -16.6% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, shakeout, upper half, above 10wk |
| Base on top of base | 2026-05-11 | Breakout on 2026-05-25 over the pivot ₹266.80 on volume +199.0% vs normal; last close ₹239.45, -10.3% from the pivot (the same base also meets the ascending base rules) | no | short advance, second length, market new lows |
| Flat base | 2026-03-10 | Breakout on 2026-04-17 over the pivot ₹216.20 on volume +16.2% vs normal; last close ₹239.45, +10.8% from the pivot | no | flat length, flat depth, breakout volume |
| Ascending base | 2026-01-09 | Breakout on 2026-04-08 over the pivot ₹205.55 on volume +17.4% vs normal; last close ₹239.45, +16.5% from the pivot | no | three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
