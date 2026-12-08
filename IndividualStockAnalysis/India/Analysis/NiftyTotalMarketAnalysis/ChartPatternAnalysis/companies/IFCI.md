# IFCI — IFCI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹64.70 is 19.3% above the last close ₹54.23.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/IFCI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +5.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹54.23 | ₹107.50 | ₹46.23 | 49.5% | ₹60.02 | ₹71.65 | 27,230,869 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹64.70 | 2026-11-11 | ₹64.70 |
| low −17% | 2026-12-07 | ₹54.02 |
| Pivot | 2026-11-11 | ₹64.70 |
| Last close | 2026-12-07 | ₹54.23 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.8% under the year's high ₹107.50 (2026-09-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.0% from ₹46.23 (2025-12-18) to ₹64.70 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 6.3%, 6.9%, 6.6%, 8.7%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹64.70 to its low ₹54.02 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -15.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -2.3% from the double bottom pivot ₹66.25 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-05-29 | Breakout on 2026-05-27 over the pivot ₹66.25 on volume +279.8% vs normal; last close ₹54.23, -18.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length |
| Flat base | 2026-04-20 | Breakout on 2026-05-27 over the pivot ₹66.25 on volume +279.8% vs normal; last close ₹54.23, -18.1% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Base on top of base | 2026-01-16 | Breakout on 2026-02-09 over the pivot ₹63.48 on volume +587.2% vs normal; last close ₹54.23, -14.6% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, second length |
| Double bottom | 2025-07-14 | Breakout on 2026-01-19 over the pivot ₹60.69 on volume +442.2% vs normal; last close ₹54.23, -10.6% from the pivot | no | clear uptrend, vs market |
| Double bottom | 2025-10-31 | Breakout on 2026-01-12 over the pivot ₹55.10 on volume +3947.4% vs normal; last close ₹54.23, -1.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
