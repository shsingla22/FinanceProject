# JKLAKSHMI — JK Lakshmi Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-25 over the pivot ₹535.00 on volume +31.3% vs normal; last close ₹537.55, +0.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, breakout volume.

![weekly chart with the general market](../charts/JKLAKSHMI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -30.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹537.55 | ₹810.95 | ₹452.65 | 33.7% | ₹496.78 | ₹538.68 | 167,511 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹535.00 | 2026-09-18 | ₹535.00 |
| low −15% | 2026-10-30 | ₹452.65 |
| Pivot | 2026-09-18 | ₹535.00 |
| Breakout | 2026-11-25 | ₹535.20 |
| Last close | 2026-12-07 | ₹537.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 42.3% under the year's high ₹927.75 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.0% from ₹495.20 (2026-09-09) to ₹535.00 (2026-09-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.2%, 7.3%, 6.6%, 8.7%, 7.2%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 58.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 45 sessions (9.0 weeks) from 2026-09-18 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.4% from the base's high ₹535.00 to its low ₹452.65 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +31.3% against the 50-day average on 2026-11-25 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹535.20, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-17 | Breakout on 2026-05-11 over the pivot ₹679.95 on volume -10.6% vs normal; last close ₹537.55, -20.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
