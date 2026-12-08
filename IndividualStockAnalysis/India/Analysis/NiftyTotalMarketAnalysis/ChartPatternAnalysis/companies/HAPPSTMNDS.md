# HAPPSTMNDS — Happiest Minds Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-14 over the pivot ₹419.90 on volume +413.7% vs normal; last close ₹299.95, -28.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, market new lows.

![weekly chart with the general market](../charts/HAPPSTMNDS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -39.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹299.95 | ₹519.90 | ₹271.55 | 42.3% | ₹305.82 | ₹345.71 | 1,760,745 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-13 | ₹407.55 |
| top +4% | 2026-07-13 | ₹419.90 |
| 2nd base low | 2026-07-24 | ₹353.80 |
| Pivot | 2026-07-13 | ₹419.90 |
| Breakout | 2026-08-14 | ₹420.20 |
| Last close | 2026-12-07 | ₹299.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-11): the left peak is 36.4% under the year's high ₹714.30 (2025-03-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-11): up 37.6% from ₹330.20 (2026-03-09) to ₹454.30 (2026-03-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 12.2%, 9.4%, 7.2%, 11.9%, 9.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 30.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 1 such down week(s) (2026-07-17) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-13 over ₹404.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.9% over that pivot, to ₹419.90 on 2026-07-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹353.80 is 12.4% under the first base's pivot ₹404.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-14 the stock did not close at a 52-week high; the Nifty 500 stood 2.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +413.7% against the 50-day average on 2026-08-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹420.20, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-13 | Breakout on 2026-08-05 over the pivot ₹399.00 on volume +380.1% vs normal; last close ₹299.95, -24.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half |
| Double bottom | 2026-07-13 | Breakout on 2026-08-05 over the pivot ₹399.00 on volume +380.1% vs normal; last close ₹299.95, -24.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Double bottom | 2026-03-11 | Breakout on 2026-07-13 over the pivot ₹404.00 on volume +838.6% vs normal; last close ₹299.95, -25.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-05-06 | Breakout on 2026-07-13 over the pivot ₹394.40 on volume +838.6% vs normal; last close ₹299.95, -23.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-05-06 | Breakout on 2026-07-13 over the pivot ₹404.00 on volume +838.6% vs normal; last close ₹299.95, -25.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
