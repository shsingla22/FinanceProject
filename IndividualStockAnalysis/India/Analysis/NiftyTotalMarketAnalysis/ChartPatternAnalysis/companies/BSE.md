# BSE — BSE Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-01 over the pivot ₹4,079.90 on volume +2.6% vs normal; last close ₹4,078.90, -0.0% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/BSE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +41.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,078.90 | ₹4,446.80 | ₹2,377.40 | 8.3% | ₹3,705.54 | ₹3,648.75 | 4,525,640 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-28 | ₹3,485.00 |
| top +13% | 2026-11-11 | ₹3,929.30 |
| 2nd base low | 2026-11-20 | ₹3,694.00 |
| Pivot | 2026-11-27 | ₹4,079.90 |
| Breakout | 2026-12-01 | ₹4,080.00 |
| Last close | 2026-12-07 | ₹4,078.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-07): the left peak is 21.9% under the year's high ₹4,446.80 (2026-05-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-07): up 71.9% from ₹2,021.50 (2025-09-26) to ₹3,474.50 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 5.1%, 8.2%, 9.0%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 99.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-28 over ₹3,474.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.1% over that pivot, to ₹3,929.30 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,694.00 is 6.3% above the first base's pivot ₹3,474.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-01 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +2.6% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,080.00, +0.0% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-07 | Breakout on 2026-10-28 over the pivot ₹3,474.50 on volume -38.0% vs normal; last close ₹4,078.90, +17.4% from the pivot | no | clear uptrend, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-09 over the pivot ₹3,227.00 on volume +42.4% vs normal; last close ₹4,078.90, +26.4% from the pivot | no | on top |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹3,009.00 on volume +106.9% vs normal; last close ₹4,078.90, +35.6% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Flat base | 2025-11-20 | Breakout on 2026-02-09 over the pivot ₹2,960.00 on volume +28.4% vs normal; last close ₹4,078.90, +37.8% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2025-11-20 | Breakout on 2026-01-13 over the pivot ₹2,800.00 on volume +40.2% vs normal; last close ₹4,078.90, +45.7% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
