# STYLEBAAZA — BAAZAR STYLE RETAIL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-09 over the pivot ₹416.70 on volume +179.6% vs normal; last close ₹589.70, +41.5% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails on top.

![weekly chart with the general market](../charts/STYLEBAAZA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,046). It ranks 1,046 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +102.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹589.70 | ₹590.95 | ₹229.95 | 0.2% | ₹452.13 | ₹380.17 | 1,818,325 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-29 | ₹405.00 |
| top +1% | 2026-09-29 | ₹407.95 |
| 2nd base low | 2026-10-30 | ₹350.00 |
| Pivot | 2026-10-16 | ₹416.70 |
| Breakout | 2026-11-09 | ₹417.90 |
| Last close | 2026-12-07 | ₹589.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-21): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-21): up 94.4% from ₹229.95 (2026-03-23) to ₹447.10 (2026-08-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.7%; the stock's usual weekly range 11.2%); ranges 11.8%, 9.2%, 10.9%, 12.5%, 7.1%, 13.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 45.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-29 over ₹403.05 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.2% over that pivot, to ₹407.95 on 2026-09-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹350.00 is 13.2% under the first base's pivot ₹403.05 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-09 the stock did not close at a 52-week high; the Nifty 500 stood 2.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +179.6% against the 50-day average on 2026-11-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹417.90, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-21 | Breakout on 2026-09-29 over the pivot ₹403.05 on volume +66.9% vs normal; last close ₹589.70, +46.3% from the pivot | no | vs market, base length, shakeout, upper half |
| Cup with handle | 2026-06-18 | Breakout on 2026-08-11 over the pivot ₹338.30 on volume +567.3% vs normal; last close ₹589.70, +74.3% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2025-10-03 | Breakout on 2026-04-22 over the pivot ₹362.55 on volume +600.7% vs normal; last close ₹589.70, +62.7% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
