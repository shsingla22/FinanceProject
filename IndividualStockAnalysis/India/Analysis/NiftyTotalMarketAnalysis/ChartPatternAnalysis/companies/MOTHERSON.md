# MOTHERSON — Samvardhana Motherson International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 83 sessions; pivot ₹173.27 is 3.8% above the last close ₹167.00 (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/MOTHERSON.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +43.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹167.00 | ₹173.27 | ₹102.82 | 3.6% | ₹160.37 | ₹156.07 | 16,947,264 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-07 | ₹168.50 |
| top +7% | 2026-08-07 | ₹169.80 |
| 2nd base low | 2026-10-26 | ₹147.27 |
| Pivot | 2026-08-19 | ₹173.27 |
| Last close | 2026-12-07 | ₹167.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-29): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-29): up 69.2% from ₹89.70 (2025-08-11) to ₹151.77 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 10.6%, 6.5%, 6.7%, 4.7%, 6.7%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-07 over ₹157.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.5% over that pivot, to ₹169.80 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹147.27 is 6.8% under the first base's pivot ₹157.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 83 sessions (16.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-25 | Breakout on 2026-11-30 over the pivot ₹169.69 on volume +87.4% vs normal; last close ₹167.00, -1.6% from the pivot | no | depth, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-11-11 | Breakout on 2026-11-30 over the pivot ₹169.69 on volume +87.4% vs normal; last close ₹167.00, -1.6% from the pivot | no | second length, market new lows |
| Double bottom | 2026-08-19 | Breakout on 2026-11-05 over the pivot ₹162.77 on volume +380.1% vs normal; last close ₹167.00, +2.6% from the pivot | no | base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-09-25 | Breakout on 2026-11-05 over the pivot ₹162.77 on volume +380.1% vs normal; last close ₹167.00, +2.6% from the pivot | no | depth, base length |
| Base on top of base | 2026-05-27 | Breakout on 2026-08-07 over the pivot ₹157.99 on volume +397.3% vs normal; last close ₹167.00, +5.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-04-22 | Breakout on 2026-05-21 over the pivot ₹136.00 on volume +191.0% vs normal; last close ₹167.00, +22.8% from the pivot | no | flat length |
| Cup with handle | 2026-01-02 | Breakout on 2026-02-10 over the pivot ₹125.49 on volume +283.8% vs normal; last close ₹167.00, +33.1% from the pivot | no | vs market, rounded, base length, above 10wk |
| Base on top of base | 2025-12-12 | Breakout on 2026-02-10 over the pivot ₹125.49 on volume +283.8% vs normal; last close ₹167.00, +33.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
