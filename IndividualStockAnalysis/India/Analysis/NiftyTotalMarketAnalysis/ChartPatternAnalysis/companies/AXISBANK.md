# AXISBANK — Axis Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-01-30 over the pivot ₹1,369.40 on volume +146.9% vs normal; last close ₹1,454.00, +6.2% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/AXISBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +14.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,454.00 | ₹1,462.70 | ₹1,150.30 | 0.6% | ₹1,335.24 | ₹1,297.36 | 7,917,879 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-20 | ₹1,285.20 |
| top +1% | 2025-11-20 | ₹1,287.30 |
| 2nd base low | 2025-12-16 | ₹1,216.90 |
| Pivot | 2026-01-28 | ₹1,369.40 |
| Breakout | 2026-01-30 | ₹1,370.40 |
| Last close | 2026-12-07 | ₹1,454.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-23): up 36.7% from ₹933.50 (2025-01-27) to ₹1,276.10 (2025-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.9%); ranges 1.4%, 5.0%, 2.7%, 4.3%, 6.3%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 35.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-01); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-11-20 over ₹1,276.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.9% over that pivot, to ₹1,287.30 on 2025-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,216.90 is 4.6% under the first base's pivot ₹1,276.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 48 sessions (9.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 4 new three-month low(s) during the second base (the last on 2026-01-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-01-30 the stock closed at a 52-week high; the Nifty 500 stood 4.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +146.9% against the 50-day average on 2026-01-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,370.40, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 11 sessions; pivot ₹1,462.70 is 0.6% above the last close ₹1,454.00 | no | second length, market new lows |
| Double bottom | 2026-02-03 | Breakout on 2026-11-20 over the pivot ₹1,400.10 on volume +223.8% vs normal; last close ₹1,454.00, +3.8% from the pivot | no | base length, second bottom |
| Base on top of base | 2026-06-24 | Breakout on 2026-11-20 over the pivot ₹1,400.10 on volume +223.8% vs normal; last close ₹1,454.00, +3.8% from the pivot | no | on top |
| Cup with handle | 2026-06-25 | Breakout on 2026-11-06 over the pivot ₹1,293.80 on volume +60.0% vs normal; last close ₹1,454.00, +12.4% from the pivot | no | vs market, upper half, above 10wk |
| Double bottom | 2026-06-25 | Breakout on 2026-11-06 over the pivot ₹1,293.80 on volume +60.0% vs normal; last close ₹1,454.00, +12.4% from the pivot | no | vs market, upper half, above 10wk |
| Flat base | 2026-08-31 | Breakout on 2026-11-06 over the pivot ₹1,300.00 on volume +60.0% vs normal; last close ₹1,454.00, +11.8% from the pivot | no | prior uptrend |
| Cup with handle | 2026-04-22 | Breakout on 2026-06-24 over the pivot ₹1,378.00 on volume +14.9% vs normal; last close ₹1,454.00, +5.5% from the pivot | no | vs market, base length, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-12 over the pivot ₹1,339.50 on volume +5.5% vs normal; last close ₹1,454.00, +8.5% from the pivot | no | second length, market new lows, breakout volume |
| Double bottom | 2026-04-22 | Breakout on 2026-05-25 over the pivot ₹1,308.10 on volume -28.9% vs normal; last close ₹1,454.00, +11.2% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
