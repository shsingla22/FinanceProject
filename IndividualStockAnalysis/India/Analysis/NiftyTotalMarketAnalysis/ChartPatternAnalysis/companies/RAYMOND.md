# RAYMOND — Raymond Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-12-07 over the pivot ₹1,349.70 on volume +15.4% vs normal; last close ₹1,383.40, +2.5% from the pivot.** Does not qualify — fails pole weeks, breakout volume.

![weekly chart with the general market](../charts/RAYMOND.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +189.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,383.40 | ₹1,390.00 | ₹320.00 | 0.5% | ₹1,188.12 | ₹863.09 | 1,191,170 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹577.60 | 2026-07-31 | ₹577.60 |
| flag top +132% | 2026-10-06 | ₹1,339.00 |
| flag low −24% | 2026-10-29 | ₹1,015.00 |
| Pivot | 2026-12-02 | ₹1,349.70 |
| Breakout | 2026-12-07 | ₹1,383.40 |
| Last close | 2026-12-07 | ₹1,383.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 318.4% from ₹320.00 (2026-03-30) to ₹1,339.00 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 13.2%, 12.1%, 10.6%, 9.3%, 10.3%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 51.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-11, 2026-09-25); 1 such down week(s) (2026-09-18) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 131.8% from ₹577.60 (2026-07-31) to ₹1,339.00 (2026-10-06) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 45 sessions (9.0 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 24.2% from the top ₹1,339.00 to the flag's low ₹1,015.00 (2026-10-29) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 8.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 22.1% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 9 weekly closes lie within 22.1% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-10-06) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +15.4% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,383.40, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-06 | Breakout on 2026-11-17 over the pivot ₹1,199.40 on volume -73.5% vs normal; last close ₹1,383.40, +15.3% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Double bottom | 2026-10-06 | Breakout on 2026-11-17 over the pivot ₹1,199.40 on volume -73.5% vs normal; last close ₹1,383.40, +15.3% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-08-17 | Breakout on 2026-09-02 over the pivot ₹658.95 on volume +300.5% vs normal; last close ₹1,383.40, +109.9% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-07-06 | Breakout on 2026-08-17 over the pivot ₹646.00 on volume +91.0% vs normal; last close ₹1,383.40, +114.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-07-14 | Breakout on 2026-08-13 over the pivot ₹641.00 on volume +61.0% vs normal; last close ₹1,383.40, +115.8% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half |
| Saucer with handle | 2025-10-23 | Breakout on 2026-07-06 over the pivot ₹617.90 on volume +55.4% vs normal; last close ₹1,383.40, +123.9% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout, no wedge |
| Ascending base | 2026-03-19 | Breakout on 2026-05-22 over the pivot ₹544.00 on volume -4.9% vs normal; last close ₹1,383.40, +154.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
