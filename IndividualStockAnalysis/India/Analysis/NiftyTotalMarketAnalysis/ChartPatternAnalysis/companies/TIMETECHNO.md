# TIMETECHNO — Time Technoplast Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹206.10 on volume +211.6% vs normal; last close ₹201.92, -2.0% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/TIMETECHNO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +1.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹201.92 | ₹218.60 | ₹153.60 | 7.6% | ₹183.91 | ₹185.04 | 3,033,937 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹196.67 |
| top +6% | 2026-11-11 | ₹201.10 |
| 2nd base low | 2026-11-18 | ₹187.50 |
| Pivot | 2026-11-26 | ₹206.10 |
| Breakout | 2026-11-30 | ₹208.92 |
| Last close | 2026-12-07 | ₹201.92 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-30): the left peak is 24.4% under the year's high ₹249.15 (2025-09-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-30): up 22.3% from ₹154.00 (2026-03-23) to ₹188.40 (2026-09-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 15.1%, 4.7%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 91.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-11 over ₹189.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.9% over that pivot, to ₹201.10 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹187.50 is 1.3% under the first base's pivot ₹189.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock did not close at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +211.6% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹208.92, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-30 | Breakout on 2026-11-11 over the pivot ₹189.90 on volume +196.8% vs normal; last close ₹201.92, +6.3% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-04-16 | Breakout on 2026-07-17 over the pivot ₹204.00 on volume +120.9% vs normal; last close ₹201.92, -1.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-04-20 | Breakout on 2026-07-13 over the pivot ₹185.70 on volume +55.1% vs normal; last close ₹201.92, +8.7% from the pivot | no | clear uptrend, vs market, upper half, above 10wk |
| Double bottom | 2026-02-13 | Breakout on 2026-04-10 over the pivot ₹180.70 on volume +41.9% vs normal; last close ₹201.92, +11.7% from the pivot | no | clear uptrend, base length, second bottom |
| Flat base | 2026-01-02 | Breakout on 2026-02-10 over the pivot ₹199.40 on volume +64.5% vs normal; last close ₹201.92, +1.3% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
