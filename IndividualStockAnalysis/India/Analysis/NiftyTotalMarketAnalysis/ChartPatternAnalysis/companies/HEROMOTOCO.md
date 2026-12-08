# HEROMOTOCO — Hero MotoCorp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 82 sessions; pivot ₹5,937.00 is 9.6% above the last close ₹5,415.00 (the same base also meets the ascending base and flat base rules).** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/HEROMOTOCO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -14.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,415.00 | ₹6,388.50 | ₹4,671.50 | 15.2% | ₹5,326.25 | ₹5,236.46 | 646,116 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-23 | ₹5,173.80 |
| top +15% | 2026-08-10 | ₹5,933.00 |
| 2nd base low | 2026-10-09 | ₹4,825.00 |
| Pivot | 2026-08-11 | ₹5,937.00 |
| Last close | 2026-12-07 | ₹5,415.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 14.6% under the year's high ₹6,388.50 (2025-12-05) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 46.5% from ₹3,725.00 (2025-05-02) to ₹5,458.50 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 8.1%, 3.7%, 6.5%, 6.5%, 8.4%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 62.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-23 over ₹5,140.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.4% over that pivot, to ₹5,933.00 on 2026-08-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,825.00 is 6.1% under the first base's pivot ₹5,140.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 82 sessions (16.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Breakout on 2026-11-19 over the pivot ₹5,550.00 on volume +149.8% vs normal; last close ₹5,415.00, -2.4% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹5,412.00 on volume +54.9% vs normal; last close ₹5,415.00, +0.1% from the pivot | no | clear uptrend, rounded, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹5,448.50 on volume +54.9% vs normal; last close ₹5,415.00, -0.6% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Double bottom | 2026-02-05 | Breakout on 2026-08-04 over the pivot ₹5,484.50 on volume +45.4% vs normal; last close ₹5,415.00, -1.3% from the pivot | no | second bottom, handle length, upper half, above 10wk, handle drop |
| Flat base | 2026-04-10 | Breakout on 2026-08-04 over the pivot ₹5,484.50 on volume +45.4% vs normal; last close ₹5,415.00, -1.3% from the pivot | no | clear uptrend |
| Double bottom | 2026-05-07 | Breakout on 2026-07-23 over the pivot ₹5,140.00 on volume +147.4% vs normal; last close ₹5,415.00, +5.4% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
