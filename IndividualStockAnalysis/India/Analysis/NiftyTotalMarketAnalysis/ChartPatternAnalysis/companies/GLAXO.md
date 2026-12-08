# GLAXO — Glaxosmithkline Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-14 over the pivot ₹2,684.00 on volume -16.9% vs normal; last close ₹2,985.10, +11.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/GLAXO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +19.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,985.10 | ₹3,120.70 | ₹2,088.10 | 4.3% | ₹2,661.40 | ₹2,602.36 | 101,827 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-22 | ₹2,552.80 |
| top +6% | 2026-07-28 | ₹2,669.00 |
| 2nd base low | 2026-08-05 | ₹2,515.00 |
| Pivot | 2026-08-04 | ₹2,684.00 |
| Breakout | 2026-08-14 | ₹2,688.80 |
| Last close | 2026-12-07 | ₹2,985.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-23): the left peak is 28.0% under the year's high ₹3,515.70 (2025-06-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-23): up 14.1% from ₹2,217.60 (2026-03-30) to ₹2,529.90 (2026-04-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 7.0%, 6.5%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 93.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-22 over ₹2,527.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.6% over that pivot, to ₹2,669.00 on 2026-07-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,515.00 is 0.5% under the first base's pivot ₹2,527.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-14 the stock did not close at a 52-week high; the Nifty 500 stood 2.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -16.9% against the 50-day average on 2026-08-14 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,688.80, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-04-23 | Breakout on 2026-07-22 over the pivot ₹2,527.00 on volume -19.9% vs normal; last close ₹2,985.10, +18.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, no wedge, breakout volume |
| Double bottom | 2025-10-23 | Breakout on 2026-02-11 over the pivot ₹2,635.00 on volume +29.1% vs normal; last close ₹2,985.10, +13.3% from the pivot | no | clear uptrend, vs market, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
