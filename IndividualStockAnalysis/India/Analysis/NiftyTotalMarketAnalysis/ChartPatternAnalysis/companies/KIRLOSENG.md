# KIRLOSENG — Kirloskar Oil Eng Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-29 over the pivot ₹2,317.10 on volume +1076.4% vs normal; last close ₹1,713.90, -26.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/KIRLOSENG.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +53.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,713.90 | ₹2,720.00 | ₹1,058.50 | 37.0% | ₹1,811.29 | ₹2,024.61 | 654,310 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,317.10 | 2026-09-09 | ₹2,317.10 |
| low −17% | 2026-09-16 | ₹1,934.00 |
| Pivot | 2026-09-09 | ₹2,317.10 |
| Breakout | 2026-09-29 | ₹2,402.00 |
| Last close | 2026-12-07 | ₹1,713.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.4% under the year's high ₹2,720.00 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 168.8% from ₹855.80 (2025-09-08) to ₹2,300.50 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 5.7%, 10.5%, 7.4%, 12.9%, 6.3%, 15.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 56.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-08-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹2,317.10 to its low ₹1,934.00 (2026-09-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1076.4% against the 50-day average on 2026-09-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,402.00, +3.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-01 | Breakout on 2026-06-22 over the pivot ₹2,052.70 on volume +318.2% vs normal; last close ₹1,713.90, -16.5% from the pivot — since fallen below the base's last low | no | flat length |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-27 over the pivot ₹1,775.00 on volume +44.8% vs normal; last close ₹1,713.90, -3.4% from the pivot | no | market new lows |
| Flat base | 2026-03-06 | Breakout on 2026-04-15 over the pivot ₹1,530.00 on volume +181.4% vs normal; last close ₹1,713.90, +12.0% from the pivot | no | flat length, flat depth |
| Base on top of base | 2025-12-22 | Breakout on 2026-02-12 over the pivot ₹1,329.00 on volume +770.7% vs normal; last close ₹1,713.90, +29.0% from the pivot | no | on top |
| Cup with handle | 2025-11-20 | Breakout on 2025-12-16 over the pivot ₹1,180.00 on volume +627.9% vs normal; last close ₹1,713.90, +45.2% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half |
| Saucer with handle | 2024-12-10 | Breakout on 2025-12-16 over the pivot ₹1,194.95 on volume +627.9% vs normal; last close ₹1,713.90, +43.4% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market |
| Base on top of base | 2025-11-19 | Breakout on 2025-12-16 over the pivot ₹1,194.95 on volume +627.9% vs normal; last close ₹1,713.90, +43.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
