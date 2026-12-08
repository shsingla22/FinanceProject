# AJMERA — AJMERA REALTY & INF I LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-20 over the pivot ₹146.30 on volume +990.2% vs normal; last close ₹146.85, +0.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/AJMERA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,111). It ranks 1,111 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.85 | ₹205.10 | ₹98.03 | 28.4% | ₹137.45 | ₹128.09 | 1,393,937 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-16 | ₹129.17 |
| top +14% | 2026-10-29 | ₹140.00 |
| 2nd base low | 2026-11-09 | ₹124.88 |
| Pivot | 2026-11-04 | ₹146.30 |
| Breakout | 2026-11-20 | ₹149.29 |
| Last close | 2026-12-07 | ₹146.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-23): the left peak is 44.4% under the year's high ₹221.40 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-23): up 25.5% from ₹98.03 (2026-03-30) to ₹122.99 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.7%; the stock's usual weekly range 9.6%); ranges 14.1%, 14.3%, 7.4%, 15.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 19.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-30, 2026-11-20); 1 such down week(s) (2026-11-08) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-16 over ₹122.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.8% over that pivot, to ₹140.00 on 2026-10-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹124.88 is 1.5% above the first base's pivot ₹122.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-20 the stock did not close at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +990.2% against the 50-day average on 2026-11-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹149.29, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-23 | Breakout on 2026-10-16 over the pivot ₹122.99 on volume +429.5% vs normal; last close ₹146.85, +19.4% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
