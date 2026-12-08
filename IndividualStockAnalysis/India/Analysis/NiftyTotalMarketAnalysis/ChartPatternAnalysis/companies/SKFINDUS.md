# SKFINDUS — SKF India (Industrial) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 115 sessions; pivot ₹3,218.70 is 18.6% above the last close ₹2,713.80.** Does not qualify — fails short advance.

![weekly chart with the general market](../charts/SKFINDUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +1.6%, Nifty 500 +1.7%, Nifty Smallcap 250 +9.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,713.80 | ₹3,218.70 | ₹1,994.10 | 15.7% | ₹2,518.17 | ₹2,639.16 | 38,152 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-05 | ₹2,416.40 |
| top +22% | 2026-06-23 | ₹2,945.00 |
| 2nd base low | 2026-10-26 | ₹2,310.40 |
| Pivot | 2026-09-18 | ₹3,218.70 |
| Last close | 2026-12-07 | ₹2,713.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-27): only 58 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-27): only 58 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 8.2%, 9.1%, 5.9%, 3.2%, 12.0%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 14.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25, 2026-07-10, 2026-08-21, 2026-09-18); 1 such down week(s) (2026-07-03) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-05 over ₹2,413.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.0% over that pivot, to ₹2,945.00 on 2026-06-23 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,310.40 is 4.3% under the first base's pivot ₹2,413.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 115 sessions (23.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-09 | Breakout on 2026-08-26 over the pivot ₹2,850.20 on volume -1.3% vs normal; last close ₹2,713.80, -4.8% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-04-16 | Breakout on 2026-06-15 over the pivot ₹2,479.80 on volume +11.9% vs normal; last close ₹2,713.80, +9.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-06-15 over the pivot ₹2,479.80 on volume +11.9% vs normal; last close ₹2,713.80, +9.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-06-05 over the pivot ₹2,413.90 on volume -45.2% vs normal; last close ₹2,713.80, +12.4% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
