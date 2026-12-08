# SYNGENE — Syngene International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹461.00 on volume +28.2% vs normal; last close ₹467.00, +1.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/SYNGENE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -27.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹467.00 | ₹678.95 | ₹344.45 | 31.2% | ₹419.63 | ₹414.79 | 1,682,268 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-28 | ₹410.85 |
| top +8% | 2026-11-08 | ₹438.60 |
| 2nd base low | 2026-11-09 | ₹423.90 |
| Pivot | 2026-11-23 | ₹461.00 |
| Breakout | 2026-12-07 | ₹467.00 |
| Last close | 2026-12-07 | ₹467.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is 38.7% under the year's high ₹684.60 (2025-08-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 11.8% from ₹375.25 (2026-07-30) to ₹419.50 (2026-08-26) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.9%, 6.7%, 5.7%, 4.5%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 89.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-28 over ₹405.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.2% over that pivot, to ₹438.60 on 2026-11-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹423.90 is 4.6% above the first base's pivot ₹405.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +28.2% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹467.00, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-26 | Breakout on 2026-11-08 over the pivot ₹426.70 on volume -54.3% vs normal; last close ₹467.00, +9.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Cup with handle | 2026-08-26 | Breakout on 2026-10-28 over the pivot ₹405.40 on volume +4386.3% vs normal; last close ₹467.00, +15.2% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
