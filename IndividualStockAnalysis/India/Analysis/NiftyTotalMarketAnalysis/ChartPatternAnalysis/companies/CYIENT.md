# CYIENT — Cyient Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹1,277.00 on volume +474.9% vs normal; last close ₹1,384.80, +8.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, market new lows.

![weekly chart with the general market](../charts/CYIENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +19.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,384.80 | ₹1,389.00 | ₹750.30 | 0.3% | ₹1,198.74 | ₹1,024.31 | 1,228,271 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-23 | ₹1,233.00 |
| top +4% | 2026-10-23 | ₹1,268.00 |
| 2nd base low | 2026-11-18 | ₹1,065.80 |
| Pivot | 2026-10-26 | ₹1,277.00 |
| Breakout | 2026-12-03 | ₹1,320.40 |
| Last close | 2026-12-07 | ₹1,384.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-01): the left peak is 5.1% under the year's high ₹1,284.70 (2025-09-17); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-01): up 62.5% from ₹750.30 (2026-03-30) to ₹1,219.00 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 14.7%, 6.1%, 4.8%, 9.6%, 4.5%, 14.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 28.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-23 over ₹1,224.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹1,268.00 on 2026-10-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,065.80 is 13.0% under the first base's pivot ₹1,224.40 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +474.9% against the 50-day average on 2026-12-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,320.40, +3.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Breakout on 2026-10-23 over the pivot ₹1,224.40 on volume +1657.6% vs normal; last close ₹1,384.80, +13.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Flat base | 2026-04-17 | Breakout on 2026-08-26 over the pivot ₹989.50 on volume +1556.0% vs normal; last close ₹1,384.80, +39.9% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-04-17 | Breakout on 2026-08-25 over the pivot ₹927.60 on volume +684.3% vs normal; last close ₹1,384.80, +49.3% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-05-26 | Breakout on 2026-08-25 over the pivot ₹912.80 on volume +684.3% vs normal; last close ₹1,384.80, +51.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market |
| Double bottom | 2025-10-23 | Breakout on 2026-01-16 over the pivot ₹1,181.60 on volume -11.7% vs normal; last close ₹1,384.80, +17.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
