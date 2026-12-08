# QPOWER — QUALITY POWER ELECTRICAL EQUIPMENTS Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-27 over the pivot ₹1,357.00 on volume +34.1% vs normal; last close ₹1,722.10, +26.9% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/QPOWER.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +134.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,722.10 | ₹1,753.10 | ₹581.00 | 1.8% | ₹1,510.44 | ₹1,351.88 | 365,243 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-11 | ₹1,239.30 |
| top +10% | 2026-08-12 | ₹1,301.20 |
| 2nd base low | 2026-08-14 | ₹1,235.50 |
| Pivot | 2026-08-18 | ₹1,357.00 |
| Breakout | 2026-08-27 | ₹1,363.10 |
| Last close | 2026-12-07 | ₹1,722.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is 7.3% under the year's high ₹1,441.00 (2026-04-28); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 179.4% from ₹478.00 (2025-06-13) to ₹1,335.50 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 13.1%, 7.7%, 11.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 102.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-08-28); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-11 over ₹1,185.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.8% over that pivot, to ₹1,301.20 on 2026-08-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,235.50 is 4.3% above the first base's pivot ₹1,185.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-27 the stock did not close at a 52-week high; the Nifty 500 stood 2.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +34.1% against the 50-day average on 2026-08-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,363.10, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-19 | Breakout on 2026-08-11 over the pivot ₹1,185.00 on volume -36.7% vs normal; last close ₹1,722.10, +45.3% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2025-10-31 | Breakout on 2026-04-09 over the pivot ₹925.00 on volume +92.5% vs normal; last close ₹1,722.10, +86.2% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-02-17 | Breakout on 2026-04-09 over the pivot ₹925.00 on volume +92.5% vs normal; last close ₹1,722.10, +86.2% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2025-10-31 | Breakout on 2026-02-17 over the pivot ₹862.15 on volume +397.8% vs normal; last close ₹1,722.10, +99.7% from the pivot | no | vs market, second bottom, middle |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
