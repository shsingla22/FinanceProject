# BDL — Bharat Dynamics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹1,151.60 is 1.9% above the last close ₹1,130.00.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/BDL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -26.2%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,130.00 | ₹1,593.90 | ₹974.00 | 29.1% | ₹1,065.38 | ₹1,201.01 | 1,262,268 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2026-10-30 | ₹974.00 |
| base high ₹1,151.60 | 2026-12-03 | ₹1,151.60 |
| Pivot | 2026-12-03 | ₹1,151.60 |
| Last close | 2026-12-07 | ₹1,130.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.1% under the year's high ₹1,633.40 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.0% from ₹1,047.70 (2026-10-08) to ₹1,141.80 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 11.7%, 10.6%, 4.7%, 7.3%, 5.9%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 49.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.4% from the base's high ₹1,151.60 to its low ₹974.00 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -21.3% from the cup with handle pivot ₹1,450.70 (breakout 2026-05-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-03-11 | Breakout on 2026-05-07 over the pivot ₹1,450.70 on volume +57.0% vs normal; last close ₹1,130.00, -22.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
