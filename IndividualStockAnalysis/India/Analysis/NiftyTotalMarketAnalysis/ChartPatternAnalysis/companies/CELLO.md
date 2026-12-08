# CELLO — Cello World Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 42 sessions; pivot ₹398.00 is 11.1% above the last close ₹358.10.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/CELLO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -38.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹358.10 | ₹603.90 | ₹314.00 | 40.7% | ₹362.08 | ₹360.31 | 1,089,716 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹398.00 | 2026-10-07 | ₹398.00 |
| low −18% | 2026-10-30 | ₹326.00 |
| Pivot | 2026-10-07 | ₹398.00 |
| Last close | 2026-12-07 | ₹358.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.9% under the year's high ₹673.80 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.8% from ₹314.00 (2026-10-01) to ₹398.00 (2026-10-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 13.9%, 4.5%, 4.8%, 4.0%, 7.3%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 27.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 42 sessions (8.4 weeks) from 2026-10-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.1% from the base's high ₹398.00 to its low ₹326.00 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-07 | Breakout on 2026-11-25 over the pivot ₹378.10 on volume -70.6% vs normal; last close ₹358.10, -5.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
