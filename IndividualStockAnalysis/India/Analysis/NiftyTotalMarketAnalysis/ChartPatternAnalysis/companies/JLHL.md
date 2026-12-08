# JLHL — Jupiter Life Line Hospitals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-14 over the pivot ₹295.78 on volume -66.9% vs normal; last close ₹314.70, +6.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume.

![weekly chart with the general market](../charts/JLHL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +6.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹314.70 | ₹357.60 | ₹233.40 | 12.0% | ₹288.38 | ₹288.49 | 1,183,191 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-14 | ₹264.80 |
| top +1% | 2026-05-14 | ₹266.68 |
| 2nd base low | 2026-05-22 | ₹256.00 |
| Pivot | 2026-07-09 | ₹295.78 |
| Breakout | 2026-07-14 | ₹296.70 |
| Last close | 2026-12-07 | ₹314.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-05): the left peak is 24.6% under the year's high ₹354.00 (2025-03-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-05): up 11.4% from ₹239.76 (2026-02-05) to ₹267.00 (2026-03-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 4.9%, 3.7%, 4.4%, 6.4%, 3.6%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 23.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-05-22, 2026-07-17); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-05-14 over ₹262.74 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.5% over that pivot, to ₹266.68 on 2026-05-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹256.00 is 2.6% under the first base's pivot ₹262.74 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 41 sessions (8.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-14 the stock did not close at a 52-week high; the Nifty 500 stood 3.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -66.9% against the 50-day average on 2026-07-14 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹296.70, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-03-05 | Breakout on 2026-05-14 over the pivot ₹262.74 on volume +1422.9% vs normal; last close ₹314.70, +19.8% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
