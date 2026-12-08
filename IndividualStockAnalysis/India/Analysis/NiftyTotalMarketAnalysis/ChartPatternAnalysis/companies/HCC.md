# HCC — Hindustan Construction Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-16 over the pivot ₹25.00 on volume +159.5% vs normal; last close ₹15.67, -37.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/HCC.png)

**The market around it.** It ranks 791 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -34.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹15.67 | ₹28.50 | ₹13.65 | 45.0% | ₹17.35 | ₹20.91 | 17,873,360 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −19% | 2026-05-21 | ₹20.35 |
| base high ₹25.00 | 2026-06-15 | ₹25.00 |
| Pivot | 2026-06-15 | ₹25.00 |
| Breakout | 2026-06-16 | ₹25.49 |
| Last close | 2026-12-07 | ₹15.67 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.1% under the year's high ₹37.39 (2025-06-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 80.6% from ₹13.65 (2026-03-30) to ₹24.65 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 10.3%, 6.2%, 12.2%, 11.2%, 11.3%, 17.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 53.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-29, 2026-06-19); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.6% from the base's high ₹25.00 to its low ₹20.35 (2026-05-21) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +159.5% against the 50-day average on 2026-06-16 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹25.49, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
