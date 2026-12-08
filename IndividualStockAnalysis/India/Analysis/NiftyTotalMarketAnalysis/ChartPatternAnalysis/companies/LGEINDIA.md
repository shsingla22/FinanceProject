# LGEINDIA — LG Electronics India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 44 sessions; pivot ₹1,836.00 is 5.9% above the last close ₹1,733.20 (the same base also meets the ascending base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/LGEINDIA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +5.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,733.20 | ₹1,836.00 | ₹1,304.10 | 5.6% | ₹1,726.73 | ₹1,642.52 | 1,045,582 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-05 | ₹1,770.90 |
| top +4% | 2026-10-05 | ₹1,825.00 |
| 2nd base low | 2026-10-23 | ₹1,588.00 |
| Pivot | 2026-11-05 | ₹1,836.00 |
| Last close | 2026-12-07 | ₹1,733.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is 2.5% under the year's high ₹1,749.00 (2025-10-14) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 30.8% from ₹1,304.10 (2026-04-02) to ₹1,705.20 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 9.9%, 5.4%, 7.1%, 5.6%, 3.1%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 37.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 1 such down week(s) (2026-11-20) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-05 over ₹1,755.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.0% over that pivot, to ₹1,825.00 on 2026-10-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,588.00 is 9.5% under the first base's pivot ₹1,755.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 44 sessions (8.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-05 | Handle forming for 22 sessions; pivot ₹1,836.00 is 5.9% above the last close ₹1,733.20 | no | vs market, rounded, base length, upper half, above 10wk |
| Cup with handle | 2026-06-19 | Breakout on 2026-10-05 over the pivot ₹1,755.00 on volume +337.1% vs normal; last close ₹1,733.20, -1.2% from the pivot | no | vs market, rounded, handle length, above 10wk, no wedge |
| Base on top of base | 2026-08-14 | Breakout on 2026-10-05 over the pivot ₹1,755.00 on volume +337.1% vs normal; last close ₹1,733.20, -1.2% from the pivot (the same base also meets the flat base rules) | no | prior uptrend |
| Double bottom | 2026-04-22 | Breakout on 2026-08-14 over the pivot ₹1,705.20 on volume +1705.3% vs normal; last close ₹1,733.20, +1.6% from the pivot | no | prior uptrend, depth, vs market, handle length, upper half, above 10wk, handle drop |
| Ascending base | 2026-04-27 | Breakout on 2026-08-14 over the pivot ₹1,705.20 on volume +1705.3% vs normal; last close ₹1,733.20, +1.6% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
