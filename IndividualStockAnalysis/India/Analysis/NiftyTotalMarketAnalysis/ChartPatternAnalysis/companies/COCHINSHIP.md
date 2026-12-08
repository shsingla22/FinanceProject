# COCHINSHIP — Cochin Shipyard Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹1,293.10 is 13.9% above the last close ₹1,135.50.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/COCHINSHIP.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -31.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,135.50 | ₹1,842.80 | ₹1,071.10 | 38.4% | ₹1,166.59 | ₹1,352.62 | 1,245,471 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,293.10 | 2026-11-09 | ₹1,293.10 |
| low −17% | 2026-11-25 | ₹1,071.10 |
| Pivot | 2026-11-09 | ₹1,293.10 |
| Last close | 2026-12-07 | ₹1,135.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.8% under the year's high ₹1,842.80 (2026-05-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.4% from ₹1,101.20 (2026-10-27) to ₹1,293.10 (2026-11-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 9.9%, 5.6%, 6.5%, 3.7%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.2% from the base's high ₹1,293.10 to its low ₹1,071.10 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.9% from the cup with handle pivot ₹1,536.90 (breakout 2026-08-26) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-03 | Breakout on 2026-08-26 over the pivot ₹1,536.90 on volume +19.3% vs normal; last close ₹1,135.50, -26.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
