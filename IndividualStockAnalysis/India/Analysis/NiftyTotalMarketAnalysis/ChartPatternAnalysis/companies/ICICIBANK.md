# ICICIBANK — ICICI Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹1,480.00 on volume +245.4% vs normal; last close ₹1,652.20, +11.6% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails prior uptrend.

![weekly chart with the general market](../charts/ICICIBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +18.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,652.20 | ₹1,685.10 | ₹1,187.60 | 1.9% | ₹1,524.14 | ₹1,422.79 | 15,791,274 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-02 | ₹1,400.00 |
| top +6% | 2026-07-20 | ₹1,480.00 |
| 2nd base low | 2026-09-29 | ₹1,291.00 |
| Pivot | 2026-07-20 | ₹1,480.00 |
| Breakout | 2026-11-05 | ₹1,500.00 |
| Last close | 2026-12-07 | ₹1,652.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-20): the left peak is 3.7% under the year's high ₹1,500.00 (2025-07-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-20): up 21.8% from ₹1,186.00 (2025-01-23) to ₹1,445.00 (2025-10-20) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 3.5%, 4.2%, 5.0%, 2.6%, 3.1%, 12.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 90.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-02 over ₹1,393.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.2% over that pivot, to ₹1,480.00 on 2026-07-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,291.00 is 7.3% under the first base's pivot ₹1,393.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 75 sessions (15.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock closed at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +245.4% against the 50-day average on 2026-11-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,500.00, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-20 | Breakout on 2026-11-03 over the pivot ₹1,411.80 on volume +55.7% vs normal; last close ₹1,652.20, +17.0% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| Cup with handle | 2026-04-21 | Breakout on 2026-07-17 over the pivot ₹1,433.00 on volume -24.8% vs normal; last close ₹1,652.20, +15.3% from the pivot | no | clear uptrend, prior uptrend, vs market, shakeout, no wedge, breakout volume |
| Saucer with handle | 2025-10-20 | Breakout on 2026-07-17 over the pivot ₹1,433.00 on volume -24.8% vs normal; last close ₹1,652.20, +15.3% from the pivot | no | prior uptrend, rounded, shakeout, no wedge, breakout volume |
| Flat base | 2026-02-13 | Breakout on 2026-07-17 over the pivot ₹1,434.40 on volume -24.8% vs normal; last close ₹1,652.20, +15.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Double bottom | 2025-10-20 | Breakout on 2026-07-02 over the pivot ₹1,393.10 on volume -3.9% vs normal; last close ₹1,652.20, +18.6% from the pivot | no | prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
