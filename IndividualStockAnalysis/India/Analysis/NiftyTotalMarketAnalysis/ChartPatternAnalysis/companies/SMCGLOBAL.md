# SMCGLOBAL — SMC GLOBAL SECURITIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-28 over the pivot ₹95.00 on volume +1661.7% vs normal; last close ₹86.01, -9.5% from the pivot (the same base also meets the ascending base rules).** Does not qualify — fails clear uptrend, second length.

![weekly chart with the general market](../charts/SMCGLOBAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,220). It ranks 1,220 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +46.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹86.01 | ₹124.00 | ₹54.44 | 30.6% | ₹94.21 | ₹82.58 | 8,788,304 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-07 | ₹84.95 |
| top +2% | 2026-09-07 | ₹85.40 |
| 2nd base low | 2026-09-16 | ₹78.83 |
| Pivot | 2026-09-10 | ₹95.00 |
| Breakout | 2026-09-28 | ₹97.23 |
| Last close | 2026-12-07 | ₹86.01 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-20): the left peak is 12.5% under the year's high ₹94.90 (2026-01-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-20): up 52.5% from ₹54.44 (2026-03-30) to ₹83.00 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 18.6%, 10.5%, 10.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 21.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-07 over ₹83.59 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.2% over that pivot, to ₹85.40 on 2026-09-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹78.83 is 5.7% under the first base's pivot ₹83.59 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-28 the stock closed at a 52-week high; the Nifty 500 stood 7.7% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +1661.7% against the 50-day average on 2026-09-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹97.23, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-20 | Breakout on 2026-09-07 over the pivot ₹83.59 on volume +531.6% vs normal; last close ₹86.01, +2.9% from the pivot | no | clear uptrend |
| Base on top of base | 2026-06-11 | Breakout on 2026-07-10 over the pivot ₹74.80 on volume +230.3% vs normal; last close ₹86.01, +15.0% from the pivot | no | clear uptrend, market new lows |
| Flat base | 2026-04-29 | Breakout on 2026-06-11 over the pivot ₹69.99 on volume +321.6% vs normal; last close ₹86.01, +22.9% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-04-29 | Breakout on 2026-06-09 over the pivot ₹65.39 on volume +250.2% vs normal; last close ₹86.01, +31.5% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2025-06-13 | Breakout on 2025-12-12 over the pivot ₹80.00 on volume +1469.8% vs normal; last close ₹86.01, +7.5% from the pivot | no | clear uptrend, prior uptrend, short advance, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
