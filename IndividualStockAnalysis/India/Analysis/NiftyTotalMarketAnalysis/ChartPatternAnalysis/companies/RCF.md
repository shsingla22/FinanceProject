# RCF — Rashtriya Chemicals & Fertilizers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 46 sessions; pivot ₹111.90 is 10.6% above the last close ₹101.13.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/RCF.png)

**The market around it.** It ranks 766 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹101.13 | ₹150.95 | ₹93.11 | 33.0% | ₹101.74 | ₹116.11 | 1,003,494 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹111.90 | 2026-09-30 | ₹111.90 |
| low −17% | 2026-10-30 | ₹93.11 |
| Pivot | 2026-09-30 | ₹111.90 |
| Last close | 2026-12-07 | ₹101.13 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.8% under the year's high ₹157.20 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 5.6% from ₹106.00 (2026-03-30) to ₹111.90 (2026-09-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.9%, 8.6%, 5.9%, 3.9%, 4.4%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 111.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 46 sessions (9.2 weeks) from 2026-09-30 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.8% from the base's high ₹111.90 to its low ₹93.11 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -14.4% from the double bottom pivot ₹130.70 (breakout 2026-04-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-06-19 over the pivot ₹136.49 on volume +186.6% vs normal; last close ₹101.13, -25.9% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-05-22 | Breakout on 2026-06-17 over the pivot ₹134.40 on volume +148.2% vs normal; last close ₹101.13, -24.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Double bottom | 2026-01-05 | Breakout on 2026-04-17 over the pivot ₹130.70 on volume +25.8% vs normal; last close ₹101.13, -22.6% from the pivot | no | clear uptrend, breakout volume |
| Flat base | 2026-03-11 | Breakout on 2026-04-17 over the pivot ₹131.43 on volume +25.8% vs normal; last close ₹101.13, -23.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
