# DCBBANK — DCB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-23 over the pivot ₹237.22 on volume +28.9% vs normal; last close ₹219.11, -7.6% from the pivot.** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/DCBBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +19.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹219.11 | ₹242.99 | ₹157.95 | 9.8% | ₹213.43 | ₹200.92 | 1,639,323 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-21 | ₹203.59 |
| top +19% | 2026-09-08 | ₹234.80 |
| 2nd base low | 2026-11-04 | ₹183.50 |
| Pivot | 2026-11-20 | ₹237.22 |
| Breakout | 2026-11-23 | ₹237.93 |
| Last close | 2026-12-07 | ₹219.11 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-27): the left peak is 0.6% under the year's high ₹205.90 (2026-04-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-27): up 71.3% from ₹119.51 (2025-08-28) to ₹204.74 (2026-07-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.0%, 8.5%, 5.6%, 12.7%, 13.3%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 76.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-08-28); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-21 over ₹196.76 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.3% over that pivot, to ₹234.80 on 2026-09-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹183.50 is 6.7% under the first base's pivot ₹196.76 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 51 sessions (10.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-23 the stock closed at a 52-week high; the Nifty 500 stood 1.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +28.9% against the 50-day average on 2026-11-23 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹237.93, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-08 | Breakout on 2026-11-11 over the pivot ₹218.48 on volume +99.0% vs normal; last close ₹219.11, +0.3% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-04-27 | Breakout on 2026-08-25 over the pivot ₹206.00 on volume +433.3% vs normal; last close ₹219.11, +6.4% from the pivot | no | flat depth |
| Double bottom | 2026-07-27 | Breakout on 2026-08-21 over the pivot ₹196.76 on volume +726.9% vs normal; last close ₹219.11, +11.4% from the pivot | no | vs market, base length |
| Cup with handle | 2026-01-29 | Breakout on 2026-02-10 over the pivot ₹198.00 on volume +56.4% vs normal; last close ₹219.11, +10.7% from the pivot | no | vs market, rounded, base length, shakeout, upper half |
| Flat base | 2025-12-02 | Breakout on 2026-01-19 over the pivot ₹190.50 on volume -9.0% vs normal; last close ₹219.11, +15.0% from the pivot | no | breakout volume |
| Cup with handle | 2025-12-02 | Breakout on 2026-01-14 over the pivot ₹186.28 on volume +52.9% vs normal; last close ₹219.11, +17.6% from the pivot | no | vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
