# VAIBHAVGBL — Vaibhav Global Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-10 over the pivot ₹260.00 on volume +205.0% vs normal; last close ₹147.94, -43.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/VAIBHAVGBL.png)

**The market around it.** It ranks 970 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -38.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹147.94 | ₹282.30 | ₹146.70 | 47.6% | ₹170.39 | ₹211.04 | 449,906 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹242.22 |
| top +6% | 2026-06-18 | ₹256.70 |
| 2nd base low | 2026-06-30 | ₹226.51 |
| Pivot | 2026-07-08 | ₹260.00 |
| Breakout | 2026-07-10 | ₹261.36 |
| Last close | 2026-12-07 | ₹147.94 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-22): the left peak is 17.5% under the year's high ₹293.25 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-22): up 39.0% from ₹174.13 (2026-03-30) to ₹242.00 (2026-05-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 10.2%, 7.0%, 6.1%, 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 38.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-07-10); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-15 over ₹242.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.1% over that pivot, to ₹256.70 on 2026-06-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹226.51 is 6.4% under the first base's pivot ₹242.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-10 the stock did not close at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +205.0% against the 50-day average on 2026-07-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹261.36, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-22 | Breakout on 2026-06-15 over the pivot ₹242.00 on volume +144.6% vs normal; last close ₹147.94, -38.9% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
