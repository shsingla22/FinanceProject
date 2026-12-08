# EMIL — Electronics Mart India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-09-30 over the pivot ₹204.50 on volume +87.0% vs normal; last close ₹135.11, -33.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails pole gain, pole weeks.

![weekly chart with the general market](../charts/EMIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +12.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹135.11 | ₹212.64 | ₹84.90 | 36.5% | ₹150.75 | ₹151.49 | 2,874,030 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹100.45 | 2026-06-11 | ₹100.45 |
| flag top +96% | 2026-08-13 | ₹196.74 |
| flag low −15% | 2026-09-04 | ₹167.54 |
| Pivot | 2026-09-28 | ₹204.50 |
| Breakout | 2026-09-30 | ₹205.36 |
| Last close | 2026-12-07 | ₹135.11 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 131.7% from ₹84.90 (2026-01-27) to ₹196.74 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 7.7%, 8.9%, 13.5%, 14.9%, 8.0%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 16.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-31, 2026-08-07, 2026-08-14); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 95.9% from ₹100.45 (2026-06-11) to ₹196.74 (2026-08-13) | ❌ **fail** |
| Pole · core | … in 4–8 weeks. | 44 sessions (8.8 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 14.8% from the top ₹196.74 to the flag's low ₹167.54 (2026-09-04) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.6 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 38.2% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 8 weekly closes lie within 17.4% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-08-13) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +87.0% against the 50-day average on 2026-09-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹205.36, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-13 | Breakout on 2026-09-25 over the pivot ₹196.40 on volume -8.6% vs normal; last close ₹135.11, -31.2% from the pivot | no | vs market, base length, breakout volume |
| Saucer with handle | 2025-10-23 | Breakout on 2026-08-05 over the pivot ₹143.65 on volume +892.1% vs normal; last close ₹135.11, -5.9% from the pivot | no | clear uptrend, saucer shallow, vs market |
| Double bottom | 2026-07-03 | Breakout on 2026-08-05 over the pivot ₹136.00 on volume +892.1% vs normal; last close ₹135.11, -0.7% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-07-03 | Breakout on 2026-08-05 over the pivot ₹143.65 on volume +892.1% vs normal; last close ₹135.11, -5.9% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
