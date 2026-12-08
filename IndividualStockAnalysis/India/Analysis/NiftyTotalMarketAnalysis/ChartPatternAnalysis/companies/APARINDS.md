# APARINDS — Apar Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-18 over the pivot ₹18,465.00 on volume +79.8% vs normal; last close ₹15,424.00, -16.5% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/APARINDS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +71.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹15,424.00 | ₹19,265.00 | ₹6,801.00 | 19.9% | ₹15,280.40 | ₹15,586.47 | 174,575 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹18,465.00 | 2026-08-12 | ₹18,465.00 |
| low −13% | 2026-09-16 | ₹16,015.00 |
| Pivot | 2026-08-12 | ₹18,465.00 |
| Breakout | 2026-09-18 | ₹18,858.00 |
| Last close | 2026-12-07 | ₹15,424.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 171.5% from ₹6,801.00 (2026-01-21) to ₹18,465.00 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 12.8%, 7.9%, 7.9%, 8.9%, 8.3%, 16.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 77.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-08-12 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.3% from the base's high ₹18,465.00 to its low ₹16,015.00 (2026-09-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +79.8% against the 50-day average on 2026-09-18 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹18,858.00, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-12 | Breakout on 2026-09-18 over the pivot ₹18,132.00 on volume +79.8% vs normal; last close ₹15,424.00, -14.9% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-08-27 | Breakout on 2026-09-18 over the pivot ₹18,132.00 on volume +79.8% vs normal; last close ₹15,424.00, -14.9% from the pivot — since fallen below the base's last low | no | second length |
| Cup with handle | 2026-08-12 | Breakout on 2026-08-27 over the pivot ₹17,525.00 on volume +23.7% vs normal; last close ₹15,424.00, -12.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
