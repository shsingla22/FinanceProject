# BHARATRAS — BHARAT RASAYAN LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-11 over the pivot ₹1,041.00 on volume +1031.3% vs normal; last close ₹868.95, -16.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/BHARATRAS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,213). It ranks 1,213 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -66.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹868.95 | ₹2,853.00 | ₹841.00 | 69.5% | ₹936.95 | ₹1,173.57 | 21,187 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,041.00 | 2026-10-19 | ₹1,041.00 |
| low −12% | 2026-10-26 | ₹915.60 |
| Pivot | 2026-10-19 | ₹1,041.00 |
| Breakout | 2026-11-11 | ₹1,044.00 |
| Last close | 2026-12-07 | ₹868.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 65.2% under the year's high ₹2,987.50 (2025-10-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.7% from ₹958.00 (2026-10-08) to ₹1,041.00 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 11.4%, 4.7%, 7.6%, 15.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 42.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-10-19 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.0% from the base's high ₹1,041.00 to its low ₹915.60 (2026-10-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1031.3% against the 50-day average on 2026-11-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,044.00, +0.3% over the pivot, in the lower half of the day's range | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
