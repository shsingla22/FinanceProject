# NIACL — The New India Assurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-04 over the pivot ₹203.82 on volume +1949.3% vs normal; last close ₹145.66, -28.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/NIACL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -14.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.66 | ₹242.60 | ₹116.97 | 40.0% | ₹157.07 | ₹171.83 | 3,791,496 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-08-10 | ₹174.80 |
| base high ₹203.82 | 2026-09-03 | ₹203.82 |
| Pivot | 2026-09-03 | ₹203.82 |
| Breakout | 2026-09-04 | ₹229.91 |
| Last close | 2026-12-07 | ₹145.66 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.1% under the year's high ₹218.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.9% from ₹116.97 (2026-03-30) to ₹189.37 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 10.2%, 6.9%, 6.5%, 4.7%, 22.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 16.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-08-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.2% from the base's high ₹203.82 to its low ₹174.80 (2026-08-10) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +7.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1949.3% against the 50-day average on 2026-09-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹229.91, +12.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-09-04 over the pivot ₹218.00 on volume +1949.3% vs normal; last close ₹145.66, -33.2% from the pivot — since fallen below the base's last low | no | clear uptrend, on top, market new lows |
| Flat base | 2026-04-15 | Breakout on 2026-06-19 over the pivot ₹188.50 on volume +2078.5% vs normal; last close ₹145.66, -22.7% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
