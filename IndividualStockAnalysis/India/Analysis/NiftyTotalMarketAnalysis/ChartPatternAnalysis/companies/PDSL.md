# PDSL — PDS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹429.00 on volume +2200.6% vs normal; last close ₹489.05, +14.0% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/PDSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 828). It ranks 828 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +37.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹489.05 | ₹511.00 | ₹246.05 | 4.3% | ₹395.76 | ₹363.60 | 801,644 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹402.10 |
| top +9% | 2026-11-05 | ₹422.40 |
| 2nd base low | 2026-11-06 | ₹387.80 |
| Pivot | 2026-11-25 | ₹429.00 |
| Breakout | 2026-11-30 | ₹478.00 |
| Last close | 2026-12-07 | ₹489.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-14): the left peak is 3.5% under the year's high ₹433.90 (2025-07-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-14): up 70.1% from ₹246.05 (2026-03-23) to ₹418.50 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 23.5%, 4.8%, 5.3%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 318.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹389.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.6% over that pivot, to ₹422.40 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹387.80 is 0.3% under the first base's pivot ₹389.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +2200.6% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹478.00, +11.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-10 | Breakout on 2026-11-05 over the pivot ₹367.90 on volume +11568.8% vs normal; last close ₹489.05, +32.9% from the pivot (another base of the same kind, from 2026-07-14, broke out the same day) | no | clear uptrend |
| Flat base | 2026-09-22 | Breakout on 2026-11-05 over the pivot ₹367.90 on volume +11568.8% vs normal; last close ₹489.05, +32.9% from the pivot | no | clear uptrend |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-14 over the pivot ₹381.15 on volume +4627.0% vs normal; last close ₹489.05, +28.3% from the pivot | no | clear uptrend, vs market |
| Base on top of base | 2026-06-23 | Breakout on 2026-07-14 over the pivot ₹381.15 on volume +4627.0% vs normal; last close ₹489.05, +28.3% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-07 | Breakout on 2026-06-16 over the pivot ₹329.00 on volume +292.3% vs normal; last close ₹489.05, +48.6% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-04-07 | Breakout on 2026-06-04 over the pivot ₹307.85 on volume -10.7% vs normal; last close ₹489.05, +58.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
