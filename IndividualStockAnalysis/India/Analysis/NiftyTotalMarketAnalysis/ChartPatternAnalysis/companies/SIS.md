# SIS — SIS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-02-05 over the pivot ₹350.00 on volume +95.6% vs normal; last close ₹372.75, +6.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/SIS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 770). It ranks 770 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +15.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹372.75 | ₹480.95 | ₹257.05 | 22.5% | ₹380.28 | ₹409.31 | 154,403 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-01-21 | ₹315.80 |
| base high ₹350.00 | 2026-02-04 | ₹350.00 |
| Pivot | 2026-02-04 | ₹350.00 |
| Breakout | 2026-02-05 | ₹350.70 |
| Last close | 2026-12-07 | ₹372.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.2% under the year's high ₹401.85 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.2% from ₹287.90 (2025-03-19) to ₹349.00 (2026-01-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 5.7%, 5.4%, 6.0%, 7.1%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 36.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-01-07 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.8% from the base's high ₹350.00 to its low ₹315.80 (2026-01-21) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.8% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +95.6% against the 50-day average on 2026-02-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹350.70, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
