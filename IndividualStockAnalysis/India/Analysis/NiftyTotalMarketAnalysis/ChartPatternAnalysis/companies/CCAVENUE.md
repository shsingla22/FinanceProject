# CCAVENUE — AvenuesAI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-25 over the pivot ₹160.00 on volume +154.2% vs normal; last close ₹125.92, -21.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/CCAVENUE.png)

**The market around it.** It ranks 793 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -34.5%, Nifty 500 +2.5%, Nifty Microcap 250 +9.6%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹125.92 | ₹198.80 | ₹107.00 | 36.7% | ₹126.68 | ₹146.59 | 1,559,889 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹160.00 | 2026-04-08 | ₹160.00 |
| low −18% | 2026-06-11 | ₹132.00 |
| Pivot | 2026-04-08 | ₹160.00 |
| Breakout | 2026-06-25 | ₹160.70 |
| Last close | 2026-12-07 | ₹125.92 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.3% under the year's high ₹236.40 (2025-06-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.8% from ₹129.20 (2026-03-30) to ₹160.00 (2026-04-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 5.8%, 3.1%, 5.9%, 5.3%, 11.9%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 55.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 53 sessions (10.6 weeks) from 2026-04-08 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.5% from the base's high ₹160.00 to its low ₹132.00 (2026-06-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +154.2% against the 50-day average on 2026-06-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹160.70, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-08 | Breakout on 2026-06-18 over the pivot ₹149.90 on volume +198.8% vs normal; last close ₹125.92, -16.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹170.50 on volume +71.4% vs normal; last close ₹125.92, -26.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
