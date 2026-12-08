# CPPLUS — Aditya Infotech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-03-25 over the pivot ₹1,759.00 on volume +128.4% vs normal; last close ₹4,225.60, +140.2% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/CPPLUS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +178.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,225.60 | ₹4,620.00 | ₹1,348.30 | 8.5% | ₹4,097.19 | ₹3,693.91 | 304,179 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-07 | ₹1,534.90 |
| top +18% | 2025-11-19 | ₹1,745.10 |
| 2nd base low | 2026-01-19 | ₹1,348.30 |
| Pivot | 2026-03-02 | ₹1,759.00 |
| Breakout | 2026-03-25 | ₹1,809.40 |
| Last close | 2026-12-07 | ₹4,225.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-17): only 29 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-17): only 29 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 12.5%, 16.7%, 11.0%, 8.2%, 9.7%, 14.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 16.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-07, 2025-11-14, 2026-02-13, 2026-02-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2025-11-07 over ₹1,475.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.3% over that pivot, to ₹1,745.10 on 2025-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,348.30 is 8.6% under the first base's pivot ₹1,475.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 87 sessions (17.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 12 new three-month low(s) during the second base (the last on 2026-03-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-03-25 the stock closed at a 52-week high; the Nifty 500 stood 10.9% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +128.4% against the 50-day average on 2026-03-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,809.40, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-14 | Handle forming for 6 sessions; pivot ₹4,430.00 is 4.8% above the last close ₹4,225.60 | no | vs market, rounded, base length |
| Flat base | 2026-11-06 | Flat base forming for 21 sessions; pivot ₹4,430.00 is 4.8% above the last close ₹4,225.60 | no | flat length |
| Base on top of base | 2026-10-13 | Second base forming for 38 sessions; pivot ₹4,620.00 is 9.3% above the last close ₹4,225.60 | no | market new lows |
| Base on top of base | 2026-07-16 | Breakout on 2026-10-13 over the pivot ₹4,279.20 on volume +57.6% vs normal; last close ₹4,225.60, -1.3% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-08-13 | Breakout on 2026-10-05 over the pivot ₹3,900.00 on volume -3.9% vs normal; last close ₹4,225.60, +8.3% from the pivot | no | vs market, base length, second bottom, breakout volume |
| High tight flag | 2026-06-05 | Breakout on 2026-07-16 over the pivot ₹3,787.00 on volume -36.7% vs normal; last close ₹4,225.60, +11.6% from the pivot (the same base also meets the flat base rules) | no | pole weeks, breakout volume |
| Base on top of base | 2026-03-25 | Breakout on 2026-04-15 over the pivot ₹1,999.00 on volume +35.1% vs normal; last close ₹4,225.60, +111.4% from the pivot | no | second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
