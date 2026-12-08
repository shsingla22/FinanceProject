# UFLEX — UFLEX LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 65 sessions; pivot ₹664.00 is 16.3% above the last close ₹570.80.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/UFLEX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 855). It ranks 855 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +18.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹570.80 | ₹723.50 | ₹330.00 | 21.1% | ₹591.32 | ₹541.78 | 134,491 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹723.50 | 2026-09-02 | ₹723.50 |
| 1st bottom | 2026-10-23 | ₹547.00 |
| middle of the W | 2026-11-16 | ₹664.00 |
| 2nd bottom +2.8% | 2026-12-04 | ₹562.05 |
| Pivot | 2026-11-16 | ₹664.00 |
| Last close | 2026-12-07 | ₹570.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.2% from ₹330.00 (2026-03-30) to ₹723.50 (2026-09-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 6.5%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 32.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.4% from the peak ₹723.50 (2026-09-02) to the low ₹547.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.4% against the Nifty 500's 7.9% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-09-02 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹562.05 (2026-12-04) is +2.8% against the first ₹547.00 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹664.00 (2026-11-16) is 8.2% below the peak ₹723.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹664.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹664.00 is 16.3% above the last close ₹570.80 | no | flat length, flat depth, sideways |
| Base on top of base | 2026-07-22 | Breakout on 2026-08-17 over the pivot ₹516.70 on volume +951.3% vs normal; last close ₹570.80, +10.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-22 over the pivot ₹475.50 on volume +7553.0% vs normal; last close ₹570.80, +20.0% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-05-04 | Breakout on 2026-07-22 over the pivot ₹475.50 on volume +7553.0% vs normal; last close ₹570.80, +20.0% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-06-01 | Breakout on 2026-07-10 over the pivot ₹448.65 on volume -4.4% vs normal; last close ₹570.80, +27.2% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
