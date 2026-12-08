# TRENT — Trent Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-02 over the pivot ₹3,399.70 on volume +130.3% vs normal; last close ₹3,321.10, -2.3% from the pivot.** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/TRENT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +18.2%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,321.10 | ₹3,465.00 | ₹2,183.67 | 4.2% | ₹3,104.89 | ₹2,972.95 | 1,149,503 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-17 | ₹3,102.80 |
| top +15% | 2026-07-02 | ₹3,344.90 |
| 2nd base low | 2026-10-01 | ₹2,545.80 |
| Pivot | 2026-07-03 | ₹3,399.70 |
| Breakout | 2026-12-02 | ₹3,450.00 |
| Last close | 2026-12-07 | ₹3,321.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-22): the left peak is 28.2% under the year's high ₹4,174.00 (2025-06-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-22): up 37.3% from ₹2,183.67 (2026-03-30) to ₹2,998.67 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 12.3%, 4.6%, 6.7%, 4.0%, 4.7%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 48.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-10-09, 2026-10-30); 1 such down week(s) (2026-07-10) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-17 over ₹2,903.33 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.2% over that pivot, to ₹3,344.90 on 2026-07-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,545.80 is 12.3% under the first base's pivot ₹2,903.33 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 105 sessions (21.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-02 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +130.3% against the 50-day average on 2026-12-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,450.00, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Breakout on 2026-11-20 over the pivot ₹3,244.50 on volume +37.3% vs normal; last close ₹3,321.10, +2.4% from the pivot | no | clear uptrend, vs market, breakout volume |
| Cup with handle | 2026-08-06 | Breakout on 2026-10-30 over the pivot ₹3,004.70 on volume +408.6% vs normal; last close ₹3,321.10, +10.5% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk |
| Double bottom | 2026-04-22 | Breakout on 2026-06-17 over the pivot ₹2,903.33 on volume +238.2% vs normal; last close ₹3,321.10, +14.4% from the pivot | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-04-22 | Breakout on 2026-06-17 over the pivot ₹2,998.67 on volume +238.2% vs normal; last close ₹3,321.10, +10.8% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
