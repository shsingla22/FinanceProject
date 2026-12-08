# ZENSARTECH — Zensar Technolgies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 22 sessions; pivot ₹582.00 is 2.1% above the last close ₹570.00 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/ZENSARTECH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -23.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹570.00 | ₹758.90 | ₹416.15 | 24.9% | ₹530.25 | ₹493.64 | 1,510,742 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-14 | ₹490.15 |
| top +18% | 2026-11-05 | ₹570.80 |
| 2nd base low | 2026-11-20 | ₹510.00 |
| Pivot | 2026-11-06 | ₹582.00 |
| Last close | 2026-12-07 | ₹570.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-15): the left peak is 44.8% under the year's high ₹868.95 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-15): up 14.0% from ₹421.00 (2026-09-11) to ₹479.90 (2026-09-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 11.1%, 5.0%, 8.6%, 6.5%, 7.1%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 76.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-14 over ₹483.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.0% over that pivot, to ₹570.80 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹510.00 is 5.4% above the first base's pivot ₹483.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-06 | Breakout on 2026-12-04 over the pivot ₹557.00 on volume -57.6% vs normal; last close ₹570.00, +2.3% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume |
| Double bottom | 2026-04-21 | Breakout on 2026-11-05 over the pivot ₹558.00 on volume -2.3% vs normal; last close ₹570.00, +2.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume |
| Flat base | 2026-09-15 | Breakout on 2026-10-14 over the pivot ₹483.90 on volume +41.3% vs normal; last close ₹570.00, +17.8% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹583.00 on volume +82.9% vs normal; last close ₹570.00, -2.2% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
