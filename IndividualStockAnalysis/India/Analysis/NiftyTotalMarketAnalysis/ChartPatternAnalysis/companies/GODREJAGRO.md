# GODREJAGRO — Godrej Agrovet Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 66 sessions; pivot ₹698.40 is 19.3% above the last close ₹585.35.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/GODREJAGRO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -3.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹585.35 | ₹698.40 | ₹506.10 | 16.2% | ₹596.44 | ₹593.34 | 167,754 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-17 | ₹597.00 |
| top +17% | 2026-09-01 | ₹695.60 |
| 2nd base low | 2026-10-30 | ₹550.35 |
| Pivot | 2026-09-24 | ₹698.40 |
| Last close | 2026-12-07 | ₹585.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-17): the left peak is 28.1% under the year's high ₹876.35 (2025-07-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-17): up 24.5% from ₹506.10 (2026-01-27) to ₹630.00 (2026-04-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 10.7%, 5.7%, 4.4%, 5.7%, 5.7%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-09-04); 1 such down week(s) (2026-08-21) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-17 over ₹595.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +16.9% over that pivot, to ₹695.60 on 2026-09-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹550.35 is 7.5% under the first base's pivot ₹595.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 66 sessions (13.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-09-01 over the pivot ₹634.45 on volume +4541.0% vs normal; last close ₹585.35, -7.7% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows |
| Double bottom | 2026-04-17 | Breakout on 2026-08-17 over the pivot ₹595.00 on volume +246.8% vs normal; last close ₹585.35, -1.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, second bottom, handle length, upper half, above 10wk |
| Double bottom | 2026-02-13 | Breakout on 2026-04-15 over the pivot ₹600.60 on volume -68.6% vs normal; last close ₹585.35, -2.5% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |
| Flat base | 2025-11-27 | Breakout on 2026-02-12 over the pivot ₹620.00 on volume +4406.5% vs normal; last close ₹585.35, -5.6% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
