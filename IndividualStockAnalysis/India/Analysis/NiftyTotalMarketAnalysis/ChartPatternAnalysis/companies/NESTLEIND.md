# NESTLEIND — Nestle India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-30 over the pivot ₹1,515.80 on volume +74.3% vs normal; last close ₹1,310.00, -13.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails prior uptrend, market new lows.

![weekly chart with the general market](../charts/NESTLEIND.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +3.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,310.00 | ₹1,553.00 | ₹1,147.40 | 15.7% | ₹1,272.34 | ₹1,375.00 | 1,779,220 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-21 | ₹1,379.90 |
| top +11% | 2026-05-06 | ₹1,490.00 |
| 2nd base low | 2026-06-02 | ₹1,368.10 |
| Pivot | 2026-07-29 | ₹1,515.80 |
| Breakout | 2026-07-30 | ₹1,520.70 |
| Last close | 2026-12-07 | ₹1,310.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 26.3% from ₹1,055.00 (2025-03-05) to ₹1,332.70 (2026-01-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.2%; the stock's usual weekly range 3.6%); ranges 3.6%, 5.6%, 2.8%, 3.3%, 6.2%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 62.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-07-24, 2026-07-31); 1 such down week(s) (2026-05-29) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-21 over ₹1,340.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.2% over that pivot, to ₹1,490.00 on 2026-05-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,368.10 is 2.1% above the first base's pivot ₹1,340.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 59 sessions (11.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-30 the stock closed at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +74.3% against the 50-day average on 2026-07-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,520.70, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-05 | Breakout on 2026-04-21 over the pivot ₹1,340.40 on volume +769.4% vs normal; last close ₹1,310.00, -2.3% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, on top |
| Base on top of base | 2025-10-17 | Breakout on 2026-01-05 over the pivot ₹1,311.60 on volume +162.3% vs normal; last close ₹1,310.00, -0.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
