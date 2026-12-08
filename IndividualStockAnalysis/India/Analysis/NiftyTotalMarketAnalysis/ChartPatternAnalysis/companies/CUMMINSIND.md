# CUMMINSIND — Cummins India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-10 over the pivot ₹4,987.00 on volume +64.2% vs normal; last close ₹4,320.00, -13.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/CUMMINSIND.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -4.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,320.00 | ₹6,100.00 | ₹3,883.10 | 29.2% | ₹4,366.53 | ₹5,053.83 | 834,600 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-18 | ₹4,725.80 |
| top +8% | 2026-02-26 | ₹4,975.00 |
| 2nd base low | 2026-03-23 | ₹4,394.00 |
| Pivot | 2026-02-27 | ₹4,987.00 |
| Breakout | 2026-04-10 | ₹5,138.70 |
| Last close | 2026-12-07 | ₹4,320.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-12): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-12): up 78.9% from ₹2,580.00 (2025-04-07) to ₹4,615.00 (2025-12-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 7.5%, 8.4%, 6.2%, 8.2%, 4.6%, 11.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 61.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-27, 2026-03-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-02-18 over ₹4,615.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.8% over that pivot, to ₹4,975.00 on 2026-02-26 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,394.00 is 4.8% under the first base's pivot ₹4,615.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-10 the stock closed at a 52-week high; the Nifty 500 stood 7.3% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +64.2% against the 50-day average on 2026-04-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,138.70, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Flat base forming for 23 sessions; pivot ₹4,755.00 is 10.1% above the last close ₹4,320.00 | no | clear uptrend, prior uptrend, flat length, flat depth |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-07 over the pivot ₹5,355.50 on volume -38.1% vs normal; last close ₹4,320.00, -19.3% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹4,775.00 on volume +40.8% vs normal; last close ₹4,320.00, -9.5% from the pivot — since fallen below the base's last low | no | depth, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2025-12-12 | Breakout on 2026-02-18 over the pivot ₹4,615.00 on volume +102.6% vs normal; last close ₹4,320.00, -6.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
