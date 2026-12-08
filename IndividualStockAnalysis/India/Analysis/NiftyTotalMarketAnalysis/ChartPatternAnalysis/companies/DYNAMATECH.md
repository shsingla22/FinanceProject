# DYNAMATECH — Dynamatic Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-22 over the pivot ₹10,962.50 on volume +292.0% vs normal; last close ₹14,454.00, +31.8% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/DYNAMATECH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +56.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹14,454.00 | ₹14,939.00 | ₹7,673.00 | 3.2% | ₹13,386.20 | ₹11,948.00 | 21,771 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-09 | ₹9,374.00 |
| top +13% | 2026-02-17 | ₹10,254.50 |
| 2nd base low | 2026-03-30 | ₹8,773.00 |
| Pivot | 2026-04-21 | ₹10,962.50 |
| Breakout | 2026-04-22 | ₹11,541.00 |
| Last close | 2026-12-07 | ₹14,454.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-26): up 84.4% from ₹5,444.15 (2025-04-07) to ₹10,039.50 (2025-12-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 12.3%, 10.7%, 8.3%, 10.9%, 6.2%, 18.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20, 2026-04-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-02-09 over ₹9,058.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹10,254.50 on 2026-02-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹8,773.00 is 3.1% under the first base's pivot ₹9,058.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 41 sessions (8.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-22 the stock closed at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +292.0% against the 50-day average on 2026-04-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹11,541.00, +5.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-14 | Breakout on 2026-11-30 over the pivot ₹14,498.00 on volume +97.0% vs normal; last close ₹14,454.00, -0.3% from the pivot | no | market new lows |
| Cup with handle | 2026-10-14 | Breakout on 2026-11-27 over the pivot ₹13,785.00 on volume -20.4% vs normal; last close ₹14,454.00, +4.9% from the pivot | no | vs market, rounded, base length, above 10wk, breakout volume |
| Base on top of base | 2026-04-27 | Breakout on 2026-09-25 over the pivot ₹12,966.00 on volume +130.1% vs normal; last close ₹14,454.00, +11.5% from the pivot | no | short advance |
| Base on top of base | 2026-08-06 | Breakout on 2026-09-22 over the pivot ₹12,454.00 on volume +214.4% vs normal; last close ₹14,454.00, +16.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-06-23 | Breakout on 2026-08-06 over the pivot ₹11,149.00 on volume +49.7% vs normal; last close ₹14,454.00, +29.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-08 | Breakout on 2026-08-06 over the pivot ₹11,150.00 on volume +49.7% vs normal; last close ₹14,454.00, +29.6% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-23 | Breakout on 2026-08-06 over the pivot ₹11,149.00 on volume +49.7% vs normal; last close ₹14,454.00, +29.6% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-06-23 | Breakout on 2026-08-06 over the pivot ₹11,150.00 on volume +49.7% vs normal; last close ₹14,454.00, +29.6% from the pivot | no | clear uptrend |
| Double bottom | 2026-03-05 | Breakout on 2026-04-10 over the pivot ₹10,145.00 on volume -37.6% vs normal; last close ₹14,454.00, +42.5% from the pivot | no | base length, breakout volume |
| Cup with handle | 2025-12-26 | Breakout on 2026-02-09 over the pivot ₹9,058.00 on volume +259.5% vs normal; last close ₹14,454.00, +59.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2025-11-19 | Breakout on 2025-12-22 over the pivot ₹9,773.50 on volume -3.5% vs normal; last close ₹14,454.00, +47.9% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
