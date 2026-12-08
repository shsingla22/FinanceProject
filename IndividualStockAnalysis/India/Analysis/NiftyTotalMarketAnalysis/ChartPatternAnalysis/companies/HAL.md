# HAL — Hindustan Aeronautics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹5,149.90 on volume +287.1% vs normal; last close ₹5,445.00, +5.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/HAL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +20.2%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,445.00 | ₹5,520.00 | ₹3,479.10 | 1.4% | ₹4,979.81 | ₹4,735.86 | 957,065 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-21 | ₹4,581.70 |
| top +14% | 2026-08-17 | ₹5,149.90 |
| 2nd base low | 2026-09-29 | ₹4,549.30 |
| Pivot | 2026-08-17 | ₹5,149.90 |
| Breakout | 2026-11-30 | ₹5,274.20 |
| Last close | 2026-12-07 | ₹5,445.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 6.4% under the year's high ₹5,165.00 (2025-05-16); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 39.0% from ₹3,479.10 (2026-03-30) to ₹4,836.30 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 6.3%, 5.9%, 6.2%, 6.6%, 3.9%, 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 64.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-14, 2026-09-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-21 over ₹4,535.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.6% over that pivot, to ₹5,149.90 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,549.30 is 0.3% above the first base's pivot ₹4,535.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 71 sessions (14.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +287.1% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,274.20, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-04 over the pivot ₹5,012.00 on volume +66.3% vs normal; last close ₹5,445.00, +8.6% from the pivot | no | second length, market new lows |
| Double bottom | 2026-08-17 | Breakout on 2026-10-14 over the pivot ₹4,890.00 on volume -21.5% vs normal; last close ₹5,445.00, +11.3% from the pivot | no | depth, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-08-06 over the pivot ₹4,836.30 on volume +492.5% vs normal; last close ₹5,445.00, +12.6% from the pivot | no | clear uptrend |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,535.00 on volume -30.3% vs normal; last close ₹5,445.00, +20.1% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,524.90 on volume -30.3% vs normal; last close ₹5,445.00, +20.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, breakout volume |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹4,413.00 on volume +91.1% vs normal; last close ₹5,445.00, +23.4% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-02-01 | Breakout on 2026-04-16 over the pivot ₹4,296.00 on volume +22.0% vs normal; last close ₹5,445.00, +26.7% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
