# KOTAKBANK — Kotak Mahindra Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-07 over the pivot ₹435.60 on volume +153.2% vs normal; last close ₹522.40, +19.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/KOTAKBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +21.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹522.40 | ₹537.05 | ₹345.50 | 2.7% | ₹481.77 | ₹426.70 | 23,916,440 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-21 | ₹402.80 |
| top +7% | 2026-08-27 | ₹427.70 |
| 2nd base low | 2026-09-29 | ₹394.70 |
| Pivot | 2026-10-01 | ₹435.60 |
| Breakout | 2026-10-07 | ₹440.00 |
| Last close | 2026-12-07 | ₹522.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-25): the left peak is 8.7% under the year's high ₹453.20 (2025-10-20); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-25): up 19.8% from ₹345.50 (2026-04-02) to ₹413.80 (2026-06-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 2.4%, 3.9%, 2.7%, 5.3%, 9.8%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 68.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01, 2026-10-09); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-21 over ₹400.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.9% over that pivot, to ₹427.70 on 2026-08-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹394.70 is 1.3% under the first base's pivot ₹400.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-07 the stock did not close at a 52-week high; the Nifty 500 stood 8.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +153.2% against the 50-day average on 2026-10-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹440.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-02-09 | Breakout on 2026-08-26 over the pivot ₹413.80 on volume +45.4% vs normal; last close ₹522.40, +26.2% from the pivot | no | prior uptrend, handle length, upper half, above 10wk, no wedge |
| Flat base | 2026-06-25 | Breakout on 2026-08-26 over the pivot ₹413.80 on volume +45.4% vs normal; last close ₹522.40, +26.2% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2026-06-25 | Breakout on 2026-08-21 over the pivot ₹400.00 on volume +3.8% vs normal; last close ₹522.40, +30.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
