# LODHA — Lodha Developers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-28 over the pivot ₹1,225.20 on volume +336.9% vs normal; last close ₹1,200.20, -2.0% from the pivot.** Does not qualify — fails clear uptrend, short advance, second length, market new lows.

![weekly chart with the general market](../charts/LODHA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +6.4%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,200.20 | ₹1,344.95 | ₹650.80 | 10.8% | ₹1,143.21 | ₹1,116.79 | 1,726,150 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-01 | ₹992.30 |
| top +26% | 2026-07-10 | ₹1,225.20 |
| 2nd base low | 2026-07-24 | ₹1,124.00 |
| Pivot | 2026-07-10 | ₹1,225.20 |
| Breakout | 2026-07-28 | ₹1,301.40 |
| Last close | 2026-12-07 | ₹1,200.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 36.3% under the year's high ₹1,531.00 (2025-06-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 49.8% from ₹650.80 (2026-04-02) to ₹974.90 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 14.4%, 6.4%, 7.1%, 15.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 42.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-10, 2026-07-31); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-01 over ₹969.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.4% over that pivot, to ₹1,225.20 on 2026-07-10 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,124.00 is 16.0% above the first base's pivot ₹969.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-28 the stock did not close at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +336.9% against the 50-day average on 2026-07-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,301.40, +6.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹969.00 on volume +17.6% vs normal; last close ₹1,200.20, +23.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Ascending base | 2026-03-11 | Breakout on 2026-07-01 over the pivot ₹974.90 on volume +17.6% vs normal; last close ₹1,200.20, +23.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
