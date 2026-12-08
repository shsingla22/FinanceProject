# AXISCADES — AXISCADES Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-31 over the pivot ₹1,645.00 on volume +43.1% vs normal; last close ₹1,866.00, +13.4% from the pivot.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/AXISCADES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +30.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,866.00 | ₹2,360.00 | ₹1,063.30 | 20.9% | ₹1,926.60 | ₹1,811.10 | 221,473 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-08-14 | ₹1,416.10 |
| base high ₹1,645.00 | 2026-08-28 | ₹1,645.00 |
| Pivot | 2026-08-28 | ₹1,645.00 |
| Breakout | 2026-08-31 | ₹1,671.20 |
| Last close | 2026-12-07 | ₹1,866.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.6% under the year's high ₹2,211.00 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.6% from ₹1,063.30 (2026-01-22) to ₹1,644.00 (2026-08-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 6.8%, 13.2%, 9.4%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 124.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-08-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹1,645.00 to its low ₹1,416.10 (2026-08-14) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.0% from the double bottom pivot ₹1,494.40 (breakout 2026-03-30) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +43.1% against the 50-day average on 2026-08-31 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,671.20, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹2,046.70 on volume +62.6% vs normal; last close ₹1,866.00, -8.8% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Cup with handle | 2026-01-07 | Breakout on 2026-04-01 over the pivot ₹1,546.90 on volume +53.7% vs normal; last close ₹1,866.00, +20.6% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| Flat base | 2026-02-19 | Breakout on 2026-04-01 over the pivot ₹1,546.90 on volume +53.7% vs normal; last close ₹1,866.00, +20.6% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-02-19 | Breakout on 2026-03-30 over the pivot ₹1,494.40 on volume +93.7% vs normal; last close ₹1,866.00, +24.9% from the pivot | no | clear uptrend, base length, second bottom, shakeout, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
