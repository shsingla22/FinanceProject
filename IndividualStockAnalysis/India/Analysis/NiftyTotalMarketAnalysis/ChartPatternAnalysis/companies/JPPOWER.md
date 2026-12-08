# JPPOWER — Jaiprakash Power Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹14.61 is 12.5% above the last close ₹12.99.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/JPPOWER.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -30.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12.99 | ₹24.50 | ₹12.50 | 47.0% | ₹13.56 | ₹16.14 | 43,041,730 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹14.61 | 2026-11-12 | ₹14.61 |
| low −12% | 2026-12-04 | ₹12.91 |
| Pivot | 2026-11-12 | ₹14.61 |
| Last close | 2026-12-07 | ₹12.99 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.4% under the year's high ₹24.50 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.9% from ₹12.50 (2026-10-26) to ₹14.61 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 6.0%, 6.9%, 4.0%, 3.3%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.6% from the base's high ₹14.61 to its low ₹12.91 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -28.3% from the cup with handle pivot ₹20.38 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-11-20 | Breakout on 2026-05-27 over the pivot ₹21.05 on volume +794.7% vs normal; last close ₹12.99, -38.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, upper half, handle drop |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-27 over the pivot ₹20.38 on volume +794.7% vs normal; last close ₹12.99, -36.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, no wedge |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-27 over the pivot ₹21.05 on volume +794.7% vs normal; last close ₹12.99, -38.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-03-19 | Breakout on 2026-04-15 over the pivot ₹17.79 on volume +290.8% vs normal; last close ₹12.99, -27.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, second length |
| Flat base | 2026-02-04 | Breakout on 2026-03-19 over the pivot ₹16.18 on volume +1611.1% vs normal; last close ₹12.99, -19.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
