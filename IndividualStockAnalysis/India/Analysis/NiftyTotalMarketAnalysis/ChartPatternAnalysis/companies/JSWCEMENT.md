# JSWCEMENT — JSW Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹127.90 on volume +121.5% vs normal; last close ₹126.29, -1.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/JSWCEMENT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +11.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹126.29 | ₹143.40 | ₹106.65 | 11.9% | ₹121.14 | ₹125.97 | 4,149,239 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −7% | 2026-11-06 | ₹119.46 |
| base high ₹127.90 | 2026-11-26 | ₹127.90 |
| Pivot | 2026-11-26 | ₹127.90 |
| Breakout | 2026-11-30 | ₹131.18 |
| Last close | 2026-12-07 | ₹126.29 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.3% under the year's high ₹143.40 (2026-07-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.2% from ₹106.65 (2025-12-04) to ₹127.15 (2026-11-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 9.5%, 4.5%, 3.2%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 47.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 6.6% from the base's high ₹127.90 to its low ₹119.46 (2026-11-06) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +121.5% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹131.18, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-05 | Breakout on 2026-05-22 over the pivot ₹137.83 on volume +4564.9% vs normal; last close ₹126.29, -8.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-01-07 | Breakout on 2026-02-05 over the pivot ₹123.20 on volume +1690.0% vs normal; last close ₹126.29, +2.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
