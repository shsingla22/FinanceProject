# RAMCOCEM — The Ramco Cements Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-01-30 over the pivot ₹1,112.50 on volume +160.4% vs normal; last close ₹794.10, -28.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/RAMCOCEM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -22.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹794.10 | ₹1,214.50 | ₹658.80 | 34.6% | ₹798.22 | ₹864.37 | 194,501 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2025-11-14 | ₹965.50 |
| base high ₹1,112.50 | 2026-01-29 | ₹1,112.50 |
| Pivot | 2026-01-29 | ₹1,112.50 |
| Breakout | 2026-01-30 | ₹1,121.00 |
| Last close | 2026-12-07 | ₹794.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.0% under the year's high ₹1,209.00 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.0% from ₹788.20 (2025-03-12) to ₹1,064.00 (2025-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 4.7%, 3.4%, 4.6%, 4.2%, 4.3%, 9.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-12) traded 112.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-09); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 63 sessions (12.6 weeks) from 2025-10-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.2% from the base's high ₹1,112.50 to its low ₹965.50 (2025-11-14) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +7.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +160.4% against the 50-day average on 2026-01-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,121.00, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
