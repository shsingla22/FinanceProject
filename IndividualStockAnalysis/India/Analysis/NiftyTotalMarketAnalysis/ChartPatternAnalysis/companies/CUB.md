# CUB — City Union Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 91 sessions; pivot ₹253.99 is 16.0% above the last close ₹219.00 (the same base also meets the base on top of base and base on top of base and flat base rules).** Does not qualify — fails on top.

![weekly chart with the general market](../charts/CUB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +3.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹219.00 | ₹253.99 | ₹169.84 | 13.8% | ₹226.02 | ₹217.70 | 4,590,543 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-28 | ₹238.14 |
| top +5% | 2026-07-28 | ₹245.38 |
| 2nd base low | 2026-08-04 | ₹200.74 |
| Pivot | 2026-11-23 | ₹253.99 |
| Last close | 2026-12-07 | ₹219.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-03): up 126.8% from ₹107.18 (2025-03-27) to ₹243.08 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 7.6%, 9.4%, 8.9%, 9.5%, 13.2%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 60.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 3 such down week(s) (2026-07-31, 2026-10-30, 2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-28 over ₹234.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.7% over that pivot, to ₹245.38 on 2026-07-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹200.74 is 14.4% under the first base's pivot ₹234.40 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 91 sessions (18.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-09-18 | Breakout on 2026-11-20 over the pivot ₹238.95 on volume +581.5% vs normal; last close ₹219.00, -8.3% from the pivot | no | higher lows, market pullbacks |
| Double bottom | 2026-09-07 | Breakout on 2026-11-12 over the pivot ₹235.18 on volume +41.8% vs normal; last close ₹219.00, -6.9% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Cup with handle | 2026-07-28 | Breakout on 2026-08-26 over the pivot ₹225.85 on volume -31.4% vs normal; last close ₹219.00, -3.0% from the pivot | no | vs market, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-28 over the pivot ₹234.40 on volume +664.0% vs normal; last close ₹219.00, -6.6% from the pivot | no | vs market |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-28 over the pivot ₹234.40 on volume +664.0% vs normal; last close ₹219.00, -6.6% from the pivot | no | second length, market new lows |
| Flat base | 2026-04-28 | Breakout on 2026-07-06 over the pivot ₹220.24 on volume -24.4% vs normal; last close ₹219.00, -0.6% from the pivot | no | flat depth, breakout volume |
| Ascending base | 2026-03-18 | Breakout on 2026-07-06 over the pivot ₹220.13 on volume -24.4% vs normal; last close ₹219.00, -0.5% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |
| Cup with handle | 2026-04-28 | Breakout on 2026-06-30 over the pivot ₹208.50 on volume +3.5% vs normal; last close ₹219.00, +5.0% from the pivot | no | vs market, base length, upper half, breakout volume |
| Base on top of base | 2025-11-17 | Breakout on 2025-12-23 over the pivot ₹213.83 on volume -59.2% vs normal; last close ₹219.00, +2.4% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows, breakout volume |
| Ascending base | 2025-08-01 | Breakout on 2025-12-23 over the pivot ₹213.00 on volume -59.2% vs normal; last close ₹219.00, +2.8% from the pivot | no | three pullbacks, higher lows, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
