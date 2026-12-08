# KROSS — KROSS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 34 sessions; pivot ₹316.00 is 13.3% above the last close ₹278.90.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/KROSS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,236). It ranks 1,236 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +61.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹278.90 | ₹326.40 | ₹150.52 | 14.5% | ₹281.99 | ₹231.71 | 1,948,504 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹326.40 | 2026-10-19 | ₹326.40 |
| 1st bottom | 2026-11-02 | ₹265.40 |
| middle of the W | 2026-11-09 | ₹316.00 |
| 2nd bottom +0.4% | 2026-11-25 | ₹266.35 |
| Pivot | 2026-11-09 | ₹316.00 |
| Last close | 2026-12-07 | ₹278.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 116.8% from ₹150.52 (2026-04-02) to ₹326.40 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 5.5%, 8.0%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 40.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.7% from the peak ₹326.40 (2026-10-19) to the low ₹265.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 2.8% over the same weeks: 6.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-10-19 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹266.35 (2026-11-25) is +0.4% against the first ₹265.40 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹316.00 (2026-11-09) is 3.2% below the peak ₹326.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹316.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Second base forming for 34 sessions; pivot ₹326.40 is 17.0% above the last close ₹278.90 (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-09-23 | Breakout on 2026-10-19 over the pivot ₹283.00 on volume +1279.1% vs normal; last close ₹278.90, -1.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, second length |
| Cup with handle | 2026-07-20 | Breakout on 2026-09-10 over the pivot ₹223.17 on volume +808.0% vs normal; last close ₹278.90, +25.0% from the pivot (another base of the same kind, from 2026-05-13, broke out the same day) | no | vs market, rounded, base length, upper half |
| Base on top of base | 2026-07-20 | Breakout on 2026-09-10 over the pivot ₹224.00 on volume +808.0% vs normal; last close ₹278.90, +24.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-06-22 | Breakout on 2026-07-20 over the pivot ₹201.50 on volume +2564.7% vs normal; last close ₹278.90, +38.4% from the pivot | no | clear uptrend, flat length |
| Ascending base | 2026-04-01 | Breakout on 2026-05-07 over the pivot ₹199.49 on volume +4303.8% vs normal; last close ₹278.90, +39.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹205.90 on volume -61.3% vs normal; last close ₹278.90, +35.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
