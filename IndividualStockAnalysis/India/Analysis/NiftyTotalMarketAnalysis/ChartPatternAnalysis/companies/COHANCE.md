# COHANCE — Cohance Lifesciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹520.00 on volume +1254.0% vs normal; last close ₹549.35, +5.6% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules).** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/COHANCE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -0.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹549.35 | ₹572.00 | ₹266.70 | 4.0% | ₹472.46 | ₹451.06 | 1,535,581 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-20 | ₹475.55 |
| top +2% | 2026-08-20 | ₹484.00 |
| 2nd base low | 2026-11-08 | ₹415.00 |
| Pivot | 2026-11-25 | ₹520.00 |
| Breakout | 2026-12-03 | ₹520.45 |
| Last close | 2026-12-07 | ₹549.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-17): the left peak is 57.7% under the year's high ₹1,121.15 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-17): up 77.6% from ₹266.70 (2026-03-09) to ₹473.70 (2026-07-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 11.5%, 9.8%, 10.2%, 4.4%, 13.0%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-09-25, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-20 over ₹474.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.0% over that pivot, to ₹484.00 on 2026-08-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹415.00 is 12.6% under the first base's pivot ₹474.70 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 71 sessions (14.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock did not close at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +1254.0% against the 50-day average on 2026-12-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹520.45, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-20 | Breakout on 2026-10-29 over the pivot ₹476.50 on volume +26.3% vs normal; last close ₹549.35, +15.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-09-21 | Breakout on 2026-10-27 over the pivot ₹471.55 on volume +2.1% vs normal; last close ₹549.35, +16.5% from the pivot | no | clear uptrend, depth, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-09-21 | Breakout on 2026-10-27 over the pivot ₹471.55 on volume +2.1% vs normal; last close ₹549.35, +16.5% from the pivot | no | clear uptrend, depth, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-07-17 | Breakout on 2026-08-20 over the pivot ₹474.70 on volume +359.6% vs normal; last close ₹549.35, +15.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-06-23 | Breakout on 2026-08-20 over the pivot ₹474.70 on volume +359.6% vs normal; last close ₹549.35, +15.7% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
