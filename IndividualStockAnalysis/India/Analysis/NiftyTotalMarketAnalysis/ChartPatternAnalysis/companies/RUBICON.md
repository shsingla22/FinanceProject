# RUBICON — Rubicon Research Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-09 over the pivot ₹822.00 on volume +248.1% vs normal; last close ₹1,970.00, +139.7% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/RUBICON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +207.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,970.00 | ₹2,031.30 | ₹609.25 | 3.0% | ₹1,703.82 | ₹1,560.75 | 254,430 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-03 | ₹721.90 |
| top +17% | 2026-02-05 | ₹822.00 |
| 2nd base low | 2026-03-05 | ₹732.05 |
| Pivot | 2026-02-05 | ₹822.00 |
| Breakout | 2026-04-09 | ₹856.20 |
| Last close | 2026-12-07 | ₹1,970.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-17): only 20 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-17): only 20 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.4%, 11.5%, 5.7%, 7.3%, 5.3%, 14.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 48.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-06, 2026-04-10); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-02-03 over ₹704.65 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +16.7% over that pivot, to ₹822.00 on 2026-02-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹732.05 is 3.9% above the first base's pivot ₹704.65 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 41 sessions (8.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-09 the stock closed at a 52-week high; the Nifty 500 stood 8.6% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +248.1% against the 50-day average on 2026-04-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹856.20, +4.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-28 | Breakout on 2026-11-26 over the pivot ₹1,777.90 on volume +105.6% vs normal; last close ₹1,970.00, +10.8% from the pivot | no | vs market, rounded, upper half |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-01 over the pivot ₹1,020.00 on volume +1496.7% vs normal; last close ₹1,970.00, +93.1% from the pivot | no | short advance, second length, market new lows |
| Cup with handle | 2026-02-05 | Breakout on 2026-04-09 over the pivot ₹820.40 on volume +248.1% vs normal; last close ₹1,970.00, +140.1% from the pivot | no | depth, rounded, base length, shakeout, upper half, no wedge |
| Double bottom | 2026-02-05 | Breakout on 2026-04-09 over the pivot ₹820.40 on volume +248.1% vs normal; last close ₹1,970.00, +140.1% from the pivot | no | depth, base length, shakeout, upper half, no wedge |
| Flat base | 2025-11-17 | Breakout on 2026-02-04 over the pivot ₹754.80 on volume +703.7% vs normal; last close ₹1,970.00, +161.0% from the pivot | no | flat depth |
| Cup with handle | 2025-11-17 | Breakout on 2026-02-03 over the pivot ₹704.65 on volume +96.6% vs normal; last close ₹1,970.00, +179.6% from the pivot | no | vs market, base length, upper half, above 10wk |
| Double bottom | 2025-11-17 | Breakout on 2026-02-03 over the pivot ₹704.65 on volume +96.6% vs normal; last close ₹1,970.00, +179.6% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
