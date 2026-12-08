# ACMESOLAR — ACME Solar Holdings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 53 sessions; pivot ₹476.90 is 18.6% above the last close ₹402.15.** Does not qualify — fails on top.

![weekly chart with the general market](../charts/ACMESOLAR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +77.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹402.15 | ₹476.90 | ₹195.90 | 15.7% | ₹406.10 | ₹386.38 | 1,059,296 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-04 | ₹418.00 |
| top +13% | 2026-09-21 | ₹464.45 |
| 2nd base low | 2026-10-26 | ₹366.30 |
| Pivot | 2026-09-22 | ₹476.90 |
| Last close | 2026-12-07 | ₹402.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-14): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-14): up 103.5% from ₹195.90 (2026-01-27) to ₹398.65 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 9.0%, 6.0%, 4.3%, 6.4%, 8.8%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 86.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-04 over ₹411.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.9% over that pivot, to ₹464.45 on 2026-09-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹366.30 is 11.0% under the first base's pivot ₹411.50 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 53 sessions (10.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-29 | Breakout on 2026-11-30 over the pivot ₹432.50 on volume +10.3% vs normal; last close ₹402.15, -7.0% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-04 over the pivot ₹411.50 on volume +199.2% vs normal; last close ₹402.15, -2.3% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Cup with handle | 2026-07-14 | Breakout on 2026-08-20 over the pivot ₹391.05 on volume +390.4% vs normal; last close ₹402.15, +2.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk |
| Base on top of base | 2026-06-05 | Breakout on 2026-06-29 over the pivot ₹366.30 on volume +89.4% vs normal; last close ₹402.15, +9.8% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-24 | Breakout on 2026-06-02 over the pivot ₹324.40 on volume +444.0% vs normal; last close ₹402.15, +24.0% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-03-13 | Breakout on 2026-04-02 over the pivot ₹274.00 on volume +119.2% vs normal; last close ₹402.15, +46.8% from the pivot | no | clear uptrend, second length |
| Base on top of base | 2026-02-10 | Breakout on 2026-03-13 over the pivot ₹243.44 on volume +1949.7% vs normal; last close ₹402.15, +65.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Double bottom | 2026-02-10 | Breakout on 2026-03-12 over the pivot ₹237.80 on volume +72.1% vs normal; last close ₹402.15, +69.1% from the pivot | no | clear uptrend, depth, base length |
| Cup with handle | 2025-12-24 | Breakout on 2026-02-10 over the pivot ₹231.82 on volume +18.5% vs normal; last close ₹402.15, +73.5% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
