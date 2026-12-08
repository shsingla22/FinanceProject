# VIKRAMSOLR — Vikram Solar Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-04 over the pivot ₹146.24 on volume +598.5% vs normal; last close ₹145.61, -0.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/VIKRAMSOLR.png)

**The market around it.** It ranks 775 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -43.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.61 | ₹264.50 | ₹124.50 | 45.0% | ₹139.48 | ₹167.77 | 3,129,924 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-11-16 | ₹131.00 |
| base high ₹146.24 | 2026-12-02 | ₹146.24 |
| Pivot | 2026-12-02 | ₹146.24 |
| Breakout | 2026-12-04 | ₹147.08 |
| Last close | 2026-12-07 | ₹145.61 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 56.1% under the year's high ₹332.75 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.3% from ₹124.50 (2026-10-23) to ₹146.00 (2026-11-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 15.0%, 5.9%, 10.6%, 9.2%, 9.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 60.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.4% from the base's high ₹146.24 to its low ₹131.00 (2026-11-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +598.5% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹147.08, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
