# KMEW — KNOWLEDGE MARINE & EN W L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-12 over the pivot ₹683.40 on volume +607.4% vs normal; last close ₹709.40, +3.8% from the pivot.** Does not qualify — fails market new lows.

![weekly chart with the general market](../charts/KMEW.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 704). Its size segment is the Nifty Microcap 250. Over the last year: the stock +138.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹709.40 | ₹773.40 | ₹278.63 | 8.3% | ₹679.03 | ₹557.49 | 771,903 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-29 | ₹612.96 |
| top +10% | 2026-10-12 | ₹670.80 |
| 2nd base low | 2026-11-06 | ₹592.00 |
| Pivot | 2026-11-05 | ₹683.40 |
| Breakout | 2026-11-12 | ₹713.00 |
| Last close | 2026-12-07 | ₹709.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-03): up 272.8% from ₹170.33 (2025-09-09) to ₹635.00 (2026-09-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 7.1%; the stock's usual weekly range 11.9%); ranges 6.5%, 13.0%, 12.7%, 13.6%, 13.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 83.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-09-29 over ₹607.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.4% over that pivot, to ₹670.80 on 2026-10-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹592.00 is 2.6% under the first base's pivot ₹607.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-12 the stock closed at a 52-week high; the Nifty 500 stood 1.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +607.4% against the 50-day average on 2026-11-12 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹713.00, +4.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-03 | Breakout on 2026-09-29 over the pivot ₹607.60 on volume +470.3% vs normal; last close ₹709.40, +16.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-09-03 | Breakout on 2026-09-29 over the pivot ₹607.60 on volume +470.3% vs normal; last close ₹709.40, +16.8% from the pivot | no | depth, vs market, base length |
| Flat base | 2026-07-29 | Breakout on 2026-08-28 over the pivot ₹599.98 on volume +20.0% vs normal; last close ₹709.40, +18.2% from the pivot | no | flat length, flat depth, sideways, breakout volume |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-10 over the pivot ₹481.76 on volume +11.8% vs normal; last close ₹709.40, +47.3% from the pivot | no | second length, market new lows, breakout volume |
| Double bottom | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹444.00 on volume +204.1% vs normal; last close ₹709.40, +59.8% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2025-11-10 | Breakout on 2025-12-08 over the pivot ₹308.90 on volume +199.0% vs normal; last close ₹709.40, +129.7% from the pivot | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
