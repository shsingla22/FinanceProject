# RBLBANK — RBL Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-19 over the pivot ₹332.00 on volume +268.1% vs normal; last close ₹416.80, +25.5% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/RBLBANK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +35.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹416.80 | ₹429.60 | ₹287.20 | 3.0% | ₹386.89 | ₹382.40 | 4,956,810 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-10-08 | ₹286.45 |
| top +17% | 2025-10-20 | ₹328.80 |
| 2nd base low | 2026-01-23 | ₹287.20 |
| Pivot | 2025-11-03 | ₹332.00 |
| Breakout | 2026-02-19 | ₹332.55 |
| Last close | 2026-12-07 | ₹416.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-05): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-05): up 91.0% from ₹146.10 (2025-01-20) to ₹279.00 (2025-09-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 9.5%, 7.6%, 4.8%, 7.3%, 5.1%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-19) traded 51.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2025-10-17, 2025-10-24, 2026-02-20); 2 such down week(s) (2026-01-09, 2026-01-23) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-10-08 over ₹281.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +16.7% over that pivot, to ₹328.80 on 2025-10-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹287.20 is 2.0% above the first base's pivot ₹281.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 84 sessions (16.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-19 the stock closed at a 52-week high; the Nifty 500 stood 3.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +268.1% against the 50-day average on 2026-02-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹332.55, +0.2% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-23 | Second base forming for 51 sessions; pivot ₹429.60 is 3.1% above the last close ₹416.80 | no | on top |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-20 over the pivot ₹394.55 on volume +0.5% vs normal; last close ₹416.80, +5.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-08-05 | Breakout on 2026-09-03 over the pivot ₹394.50 on volume +323.0% vs normal; last close ₹416.80, +5.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-05 over the pivot ₹384.50 on volume +17.6% vs normal; last close ₹416.80, +8.4% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-04 over the pivot ₹353.00 on volume +9.7% vs normal; last close ₹416.80, +18.1% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume |
| Ascending base | 2026-01-16 | Breakout on 2026-06-04 over the pivot ₹349.90 on volume +9.7% vs normal; last close ₹416.80, +19.1% from the pivot | no | three pullbacks, breakout volume |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹345.65 on volume -3.7% vs normal; last close ₹416.80, +20.6% from the pivot | no | base length, shakeout, breakout volume |
| Base on top of base | 2026-02-19 | Breakout on 2026-04-29 over the pivot ₹340.40 on volume +287.0% vs normal; last close ₹416.80, +22.4% from the pivot (the same base also meets the flat base rules) | no | on top |
| Base on top of base | 2026-01-16 | Breakout on 2026-02-19 over the pivot ₹328.45 on volume +268.1% vs normal; last close ₹416.80, +26.9% from the pivot | yes | — |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-31 over the pivot ₹314.45 on volume +2.7% vs normal; last close ₹416.80, +32.5% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-11-03 | Breakout on 2025-12-31 over the pivot ₹314.45 on volume +2.7% vs normal; last close ₹416.80, +32.5% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
