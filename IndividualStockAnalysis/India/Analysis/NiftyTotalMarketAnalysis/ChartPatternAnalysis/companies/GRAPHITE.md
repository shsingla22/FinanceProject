# GRAPHITE — Graphite India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-25 over the pivot ₹705.00 on volume +205.2% vs normal; last close ₹818.95, +16.2% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/GRAPHITE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +49.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹818.95 | ₹874.35 | ₹516.20 | 6.3% | ₹772.67 | ₹728.00 | 925,713 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-31 | ₹641.70 |
| top +13% | 2026-01-06 | ₹685.00 |
| 2nd base low | 2026-02-02 | ₹574.75 |
| Pivot | 2026-02-18 | ₹705.00 |
| Breakout | 2026-02-25 | ₹719.30 |
| Last close | 2026-12-07 | ₹818.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-30): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-30): up 78.2% from ₹365.75 (2025-03-04) to ₹651.80 (2025-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 7.5%, 16.9%, 11.1%, 9.1%, 10.7%, 10.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 47.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-02, 2026-02-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-12-31 over ₹607.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.8% over that pivot, to ₹685.00 on 2026-01-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹574.75 is 5.4% under the first base's pivot ₹607.30 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-25 the stock closed at a 52-week high; the Nifty 500 stood 2.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +205.2% against the 50-day average on 2026-02-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹719.30, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-09 | Second base forming for 60 sessions; pivot ₹874.35 is 6.8% above the last close ₹818.95 | no | on top |
| Cup with handle | 2026-05-15 | Breakout on 2026-09-09 over the pivot ₹755.50 on volume +2537.1% vs normal; last close ₹818.95, +8.4% from the pivot | no | vs market, shakeout |
| Flat base | 2026-08-14 | Breakout on 2026-09-09 over the pivot ₹755.50 on volume +2537.1% vs normal; last close ₹818.95, +8.4% from the pivot | no | flat length |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹767.60 on volume +194.9% vs normal; last close ₹818.95, +6.7% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹659.85 on volume +28.2% vs normal; last close ₹818.95, +24.1% from the pivot | no | rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-01-06 | Breakout on 2026-02-18 over the pivot ₹677.90 on volume +175.7% vs normal; last close ₹818.95, +20.8% from the pivot | no | vs market, base length |
| Cup with handle | 2026-01-06 | Breakout on 2026-01-28 over the pivot ₹659.75 on volume +33.4% vs normal; last close ₹818.95, +24.1% from the pivot | no | vs market, rounded, base length, upper half, breakout volume |
| Double bottom | 2025-10-30 | Breakout on 2025-12-31 over the pivot ₹607.30 on volume +1042.8% vs normal; last close ₹818.95, +34.9% from the pivot | no | vs market, base length |
| Base on top of base | 2025-11-18 | Breakout on 2025-12-31 over the pivot ₹619.10 on volume +1042.8% vs normal; last close ₹818.95, +32.3% from the pivot | no | on top, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
