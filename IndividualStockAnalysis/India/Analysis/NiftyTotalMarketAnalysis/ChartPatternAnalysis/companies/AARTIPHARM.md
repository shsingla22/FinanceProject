# AARTIPHARM — Aarti Pharmalabs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹1,068.40 on volume +21.2% vs normal; last close ₹1,134.60, +6.2% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/AARTIPHARM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +61.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,134.60 | ₹1,153.00 | ₹585.00 | 1.6% | ₹961.03 | ₹822.73 | 691,713 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹1,010.50 |
| top +5% | 2026-11-12 | ₹1,019.00 |
| 2nd base low | 2026-11-16 | ₹979.65 |
| Pivot | 2026-12-01 | ₹1,068.40 |
| Breakout | 2026-12-03 | ₹1,070.70 |
| Last close | 2026-12-07 | ₹1,134.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-30): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-30): up 71.4% from ₹585.00 (2026-03-30) to ₹1,002.40 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 10.4%, 6.8%, 6.0%, 11.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 65.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-12 over ₹970.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.1% over that pivot, to ₹1,019.00 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹979.65 is 1.0% above the first base's pivot ₹970.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +21.2% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,070.70, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-30 | Breakout on 2026-11-12 over the pivot ₹970.00 on volume +149.8% vs normal; last close ₹1,134.60, +17.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-09-29 | Breakout on 2026-11-12 over the pivot ₹1,002.40 on volume +149.8% vs normal; last close ₹1,134.60, +13.2% from the pivot | no | clear uptrend, on top |
| Double bottom | 2026-08-11 | Breakout on 2026-09-23 over the pivot ₹894.70 on volume +252.8% vs normal; last close ₹1,134.60, +26.8% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-23 over the pivot ₹932.60 on volume +252.8% vs normal; last close ₹1,134.60, +21.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Cup with handle | 2026-05-05 | Breakout on 2026-08-10 over the pivot ₹743.60 on volume +1339.9% vs normal; last close ₹1,134.60, +52.6% from the pivot | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-23 | Breakout on 2026-08-10 over the pivot ₹735.00 on volume +1339.9% vs normal; last close ₹1,134.60, +54.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-06-23 | Breakout on 2026-08-10 over the pivot ₹743.60 on volume +1339.9% vs normal; last close ₹1,134.60, +52.6% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2025-10-21 | Breakout on 2026-01-14 over the pivot ₹784.25 on volume +108.5% vs normal; last close ₹1,134.60, +44.7% from the pivot | no | vs market, upper half, above 10wk, no wedge |
| Flat base | 2025-12-23 | Breakout on 2026-01-14 over the pivot ₹784.25 on volume +108.5% vs normal; last close ₹1,134.60, +44.7% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
