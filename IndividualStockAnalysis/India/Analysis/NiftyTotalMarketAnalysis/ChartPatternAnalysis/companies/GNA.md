# GNA — GNA AXLES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 50 sessions; pivot ₹604.15 is 13.1% above the last close ₹534.40.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/GNA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,071). It ranks 1,071 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +71.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹534.40 | ₹648.00 | ₹295.00 | 17.5% | ₹542.71 | ₹512.05 | 480,314 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹648.00 | 2026-09-24 | ₹648.00 |
| 1st bottom | 2026-10-23 | ₹495.00 |
| middle of the W | 2026-11-12 | ₹604.15 |
| 2nd bottom +2.6% | 2026-11-30 | ₹508.05 |
| Pivot | 2026-11-12 | ₹604.15 |
| Last close | 2026-12-07 | ₹534.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.7% from ₹295.00 (2025-12-30) to ₹648.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 9.7%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 26.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.6% from the peak ₹648.00 (2026-09-24) to the low ₹495.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 5.2% over the same weeks: 4.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹508.05 (2026-11-30) is +2.6% against the first ₹495.00 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹604.15 (2026-11-12) is 6.8% below the peak ₹648.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹604.15 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-28 | Flat base forming for 28 sessions; pivot ₹604.15 is 13.1% above the last close ₹534.40 | no | flat depth |
| Base on top of base | 2026-09-24 | Second base forming for 50 sessions; pivot ₹648.00 is 21.3% above the last close ₹534.40 | no | on top |
| Base on top of base | 2026-07-16 | Breakout on 2026-09-24 over the pivot ₹601.65 on volume +1071.7% vs normal; last close ₹534.40, -11.2% from the pivot (the same base also meets the flat base rules) | no | short advance |
| Cup with handle | 2026-07-16 | Breakout on 2026-09-23 over the pivot ₹592.00 on volume +514.2% vs normal; last close ₹534.40, -9.7% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-08-18 | Breakout on 2026-09-21 over the pivot ₹564.00 on volume -48.8% vs normal; last close ₹534.40, -5.2% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-02-06 | Breakout on 2026-07-13 over the pivot ₹482.00 on volume +506.5% vs normal; last close ₹534.40, +10.9% from the pivot | no | clear uptrend, on top |
| Double bottom | 2026-02-09 | Breakout on 2026-07-02 over the pivot ₹467.00 on volume +127.0% vs normal; last close ₹534.40, +14.4% from the pivot | no | second bottom |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹390.00 on volume +512.0% vs normal; last close ₹534.40, +37.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length |
| Double bottom | 2025-09-24 | Breakout on 2026-01-05 over the pivot ₹331.00 on volume +1774.0% vs normal; last close ₹534.40, +61.5% from the pivot (2 other bases of the same kind, from 2025-08-20, 2025-07-24, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk |
| Base on top of base | 2025-07-18 | Breakout on 2026-01-05 over the pivot ₹342.30 on volume +1774.0% vs normal; last close ₹534.40, +56.1% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
