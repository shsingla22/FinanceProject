# AVL — Aditya Vision Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 54 sessions; pivot ₹625.00 is 15.8% above the last close ₹539.85.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/AVL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +1.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹539.85 | ₹705.00 | ₹436.55 | 23.4% | ₹549.04 | ₹585.95 | 166,736 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹642.00 | 2026-09-18 | ₹642.00 |
| 1st bottom | 2026-10-01 | ₹560.90 |
| middle of the W | 2026-10-07 | ₹625.00 |
| 2nd bottom -5.5% | 2026-10-23 | ₹530.00 |
| Pivot | 2026-10-07 | ₹625.00 |
| Last close | 2026-12-07 | ₹539.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.9% under the year's high ₹705.00 (2026-06-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.1% from ₹436.55 (2026-03-16) to ₹642.00 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 7.1%, 10.7%, 7.4%, 4.4%, 8.8%, 1.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 25.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.4% from the peak ₹642.00 (2026-09-18) to the low ₹530.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.4% against the Nifty 500's 6.6% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-09-18 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹530.00 (2026-10-23) is -5.5% against the first ₹560.90 (2026-10-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹625.00 (2026-10-07) is 2.6% below the peak ₹642.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹625.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹578.80 is 7.2% above the last close ₹539.85 | no | clear uptrend, flat length |
| Base on top of base | 2026-06-25 | Second base forming for 113 sessions; pivot ₹705.00 is 30.6% above the last close ₹539.85 | no | clear uptrend, short advance |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-16 over the pivot ₹570.85 on volume +167.1% vs normal; last close ₹539.85, -5.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-05-11 | Breakout on 2026-06-15 over the pivot ₹562.40 on volume +107.4% vs normal; last close ₹539.85, -4.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-05-11 | Breakout on 2026-06-15 over the pivot ₹562.40 on volume +107.4% vs normal; last close ₹539.85, -4.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk |
| Flat base | 2026-02-12 | Breakout on 2026-04-28 over the pivot ₹534.85 on volume +45.1% vs normal; last close ₹539.85, +0.9% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-13 over the pivot ₹493.00 on volume +41.4% vs normal; last close ₹539.85, +9.5% from the pivot | no | clear uptrend, base length, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
