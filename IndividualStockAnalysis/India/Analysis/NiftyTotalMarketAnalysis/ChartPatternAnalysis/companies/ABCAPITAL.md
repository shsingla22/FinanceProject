# ABCAPITAL — Aditya Birla Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-22 over the pivot ₹377.25 on volume +141.1% vs normal; last close ₹414.00, +9.7% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ABCAPITAL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +16.3%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹414.00 | ₹430.70 | ₹287.70 | 3.9% | ₹395.01 | ₹392.16 | 3,520,993 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-06-11 | ₹334.80 |
| base high ₹377.25 | 2026-06-19 | ₹377.25 |
| Pivot | 2026-06-19 | ₹377.25 |
| Breakout | 2026-06-22 | ₹391.95 |
| Last close | 2026-12-07 | ₹414.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 99.5% from ₹188.41 (2025-05-07) to ₹375.95 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.7%, 5.7%, 2.7%, 7.2%, 6.8%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 49.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 31 sessions (6.2 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.3% from the base's high ₹377.25 to its low ₹334.80 (2026-06-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +141.1% against the 50-day average on 2026-06-22 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹391.95, +3.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-09-18 over the pivot ₹407.40 on volume +103.2% vs normal; last close ₹414.00, +1.6% from the pivot | no | depth, vs market, base length, upper half, above 10wk |
| Base on top of base | 2026-07-06 | Breakout on 2026-08-03 over the pivot ₹413.00 on volume +271.7% vs normal; last close ₹414.00, +0.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Ascending base | 2026-03-25 | Breakout on 2026-06-22 over the pivot ₹375.95 on volume +141.1% vs normal; last close ₹414.00, +10.1% from the pivot | no | clear uptrend, three pullbacks, higher lows |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹369.80 on volume -25.8% vs normal; last close ₹414.00, +12.0% from the pivot | no | depth, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
