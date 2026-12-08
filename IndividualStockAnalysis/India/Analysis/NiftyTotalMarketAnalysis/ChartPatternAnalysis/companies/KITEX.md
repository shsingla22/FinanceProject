# KITEX — Kitex Garments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹146.97 on volume +2732.6% vs normal; last close ₹167.76, +14.1% from the pivot.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/KITEX.png)

**The market around it.** It ranks 1,118 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹167.76 | ₹230.90 | ₹110.00 | 27.4% | ₹133.91 | ₹139.67 | 4,929,850 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹146.97 | 2026-11-05 | ₹146.97 |
| low −18% | 2026-11-26 | ₹120.94 |
| Pivot | 2026-11-05 | ₹146.97 |
| Breakout | 2026-11-30 | ₹153.58 |
| Last close | 2026-12-07 | ₹167.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.3% under the year's high ₹230.90 (2026-02-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.6% from ₹110.00 (2026-10-27) to ₹146.97 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 25.1%, 6.9%, 7.7%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 20.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.7% from the base's high ₹146.97 to its low ₹120.94 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +2732.6% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹153.58, +4.5% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
