# KPITTECH — KPIT Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹571.40 is 4.3% above the last close ₹547.90.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/KPITTECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -56.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹547.90 | ₹1,284.90 | ₹470.10 | 57.4% | ₹529.11 | ₹593.83 | 2,132,321 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹571.40 | 2026-10-28 | ₹571.40 |
| low −11% | 2026-12-04 | ₹506.00 |
| Pivot | 2026-10-28 | ₹571.40 |
| Last close | 2026-12-07 | ₹547.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 55.5% under the year's high ₹1,284.90 (2025-12-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.5% from ₹470.10 (2026-10-08) to ₹571.40 (2026-10-28) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.3%, 5.5%, 8.3%, 4.4%, 4.7%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 50.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-10-28 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.4% from the base's high ₹571.40 to its low ₹506.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-28 | Breakout on 2026-12-07 over the pivot ₹538.80 on volume +429.2% vs normal; last close ₹547.90, +1.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| Flat base | 2026-05-06 | Breakout on 2026-06-02 over the pivot ₹805.85 on volume +66.3% vs normal; last close ₹547.90, -32.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
