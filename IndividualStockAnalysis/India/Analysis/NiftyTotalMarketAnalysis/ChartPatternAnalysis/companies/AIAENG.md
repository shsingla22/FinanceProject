# AIAENG — AIA Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹3,747.00 is 18.1% above the last close ₹3,172.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/AIAENG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -17.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,172.00 | ₹5,180.00 | ₹3,082.70 | 38.8% | ₹3,420.50 | ₹4,077.67 | 132,863 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,747.00 | 2026-11-03 | ₹3,747.00 |
| low −18% | 2026-11-09 | ₹3,082.70 |
| Pivot | 2026-11-03 | ₹3,747.00 |
| Last close | 2026-12-07 | ₹3,172.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.7% under the year's high ₹5,180.00 (2026-06-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.4% from ₹3,220.00 (2025-11-07) to ₹3,747.00 (2026-11-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 20.7%, 4.1%, 9.1%, 4.6%, 7.1%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 31.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-03 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.7% from the base's high ₹3,747.00 to its low ₹3,082.70 (2026-11-09) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-29 | Breakout on 2026-06-22 over the pivot ₹4,775.00 on volume +143.1% vs normal; last close ₹3,172.00, -33.6% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Base on top of base | 2025-11-20 | Breakout on 2026-05-27 over the pivot ₹4,206.10 on volume +1404.5% vs normal; last close ₹3,172.00, -24.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
