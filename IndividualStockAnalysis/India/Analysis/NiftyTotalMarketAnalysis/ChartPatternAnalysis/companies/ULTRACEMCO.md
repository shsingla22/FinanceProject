# ULTRACEMCO — UltraTech Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹12,988.00 is 7.6% above the last close ₹12,070.00 (the same base also meets the ascending base rules).** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/ULTRACEMCO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +3.5%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,070.00 | ₹13,110.00 | ₹10,325.00 | 7.9% | ₹11,773.20 | ₹11,558.27 | 294,098 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-06 | ₹12,450.00 |
| top +5% | 2026-11-20 | ₹12,939.00 |
| 2nd base low | 2026-12-07 | ₹11,856.00 |
| Pivot | 2026-11-23 | ₹12,988.00 |
| Last close | 2026-12-07 | ₹12,070.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-10): up 30.5% from ₹10,047.85 (2025-02-28) to ₹13,110.00 (2026-02-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 6.4%, 4.1%, 8.2%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-06 over ₹12,282.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.3% over that pivot, to ₹12,939.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹11,856.00 is 3.5% under the first base's pivot ₹12,282.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-05 | Breakout on 2026-11-20 over the pivot ₹12,600.00 on volume +73.8% vs normal; last close ₹12,070.00, -4.2% from the pivot | no | clear uptrend, prior uptrend, rounded, no wedge |
| Double bottom | 2026-02-10 | Breakout on 2026-11-06 over the pivot ₹12,282.00 on volume +62.1% vs normal; last close ₹12,070.00, -1.7% from the pivot | no | base length |
| Base on top of base | 2026-07-21 | Breakout on 2026-08-05 over the pivot ₹12,172.00 on volume -36.1% vs normal; last close ₹12,070.00, -0.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-04-28 | Breakout on 2026-07-15 over the pivot ₹11,751.00 on volume +17.5% vs normal; last close ₹12,070.00, +2.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-04-28 | Breakout on 2026-07-03 over the pivot ₹11,674.00 on volume -56.3% vs normal; last close ₹12,070.00, +3.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-01-27 | Breakout on 2026-02-09 over the pivot ₹12,952.00 on volume -7.4% vs normal; last close ₹12,070.00, -6.8% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume |
| Cup with handle | 2025-09-04 | Breakout on 2026-01-14 over the pivot ₹12,250.00 on volume +89.6% vs normal; last close ₹12,070.00, -1.5% from the pivot | no | vs market, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
