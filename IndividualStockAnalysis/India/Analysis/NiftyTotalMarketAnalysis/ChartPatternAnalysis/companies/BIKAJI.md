# BIKAJI — Bikaji Foods International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-17 over the pivot ₹648.60 on volume +81.3% vs normal; last close ₹500.90, -22.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/BIKAJI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -30.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹500.90 | ₹768.50 | ₹446.10 | 34.8% | ₹487.78 | ₹575.97 | 297,242 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-03-16 | ₹592.55 |
| base high ₹648.60 | 2026-04-09 | ₹648.60 |
| Pivot | 2026-04-09 | ₹648.60 |
| Breakout | 2026-04-17 | ₹660.05 |
| Last close | 2026-12-07 | ₹500.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.1% under the year's high ₹818.70 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.7% from ₹594.50 (2026-03-09) to ₹646.00 (2026-03-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.5%, 6.5%, 4.9%, 5.9%, 5.2%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 75.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-03-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.6% from the base's high ₹648.60 to its low ₹592.55 (2026-03-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -14.5% from the cup with handle pivot ₹755.20 (breakout 2025-12-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +81.3% against the 50-day average on 2026-04-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹660.05, +1.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-09-04 | Breakout on 2025-12-29 over the pivot ₹755.20 on volume +34.0% vs normal; last close ₹500.90, -33.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
