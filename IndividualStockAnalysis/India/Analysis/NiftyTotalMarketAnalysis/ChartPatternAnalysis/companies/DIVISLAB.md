# DIVISLAB — Divi's Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹11,824.00 on volume +38.9% vs normal; last close ₹12,875.00, +8.9% from the pivot.** Does not qualify — fails short advance, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/DIVISLAB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +100.5%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,875.00 | ₹12,926.00 | ₹5,647.50 | 0.4% | ₹10,821.00 | ₹8,862.67 | 744,069 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-30 | ₹9,780.00 |
| top +21% | 2026-11-09 | ₹11,824.00 |
| 2nd base low | 2026-11-16 | ₹10,954.00 |
| Pivot | 2026-11-09 | ₹11,824.00 |
| Breakout | 2026-11-30 | ₹12,158.50 |
| Last close | 2026-12-07 | ₹12,875.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-24): up 72.8% from ₹5,636.50 (2025-09-29) to ₹9,740.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 6.6%, 5.3%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 80.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-30 over ₹9,740.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +21.4% over that pivot, to ₹11,824.00 on 2026-11-09 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹10,954.00 is 12.5% above the first base's pivot ₹9,740.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +38.9% against the 50-day average on 2026-11-30 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹12,158.50, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-24 | Breakout on 2026-10-30 over the pivot ₹9,740.00 on volume +90.6% vs normal; last close ₹12,875.00, +32.2% from the pivot | no | flat length |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-29 over the pivot ₹7,479.00 on volume +172.6% vs normal; last close ₹12,875.00, +72.1% from the pivot | no | prior uptrend, second length, market new lows |
| Base on top of base | 2026-05-14 | Breakout on 2026-07-14 over the pivot ₹6,968.00 on volume +197.0% vs normal; last close ₹12,875.00, +84.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-07-08 | Breakout on 2026-05-14 over the pivot ₹6,904.50 on volume +40.2% vs normal; last close ₹12,875.00, +86.5% from the pivot | no | vs market, base length |
| Double bottom | 2025-11-06 | Breakout on 2026-05-13 over the pivot ₹6,793.00 on volume +68.2% vs normal; last close ₹12,875.00, +89.5% from the pivot | no | vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-01-07 | Breakout on 2026-05-13 over the pivot ₹6,793.00 on volume +68.2% vs normal; last close ₹12,875.00, +89.5% from the pivot | no | flat depth |
| Double bottom | 2026-02-11 | Breakout on 2026-05-04 over the pivot ₹6,564.50 on volume +24.2% vs normal; last close ₹12,875.00, +96.1% from the pivot | no | clear uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
