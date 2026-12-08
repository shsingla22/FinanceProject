# CRAMC — Canara Robeco Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 233 sessions; pivot ₹294.00 is 36.9% above the last close ₹214.82.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/CRAMC.png)

**The market around it.** It ranks 874 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹214.82 | ₹324.70 | ₹199.26 | 33.8% | ₹220.68 | ₹239.92 | 314,136 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹324.70 | 2025-12-29 | ₹324.70 |
| 1st bottom | 2026-03-09 | ₹214.20 |
| middle of the W | 2026-07-22 | ₹294.00 |
| 2nd bottom +0.8% | 2026-10-01 | ₹216.00 |
| Pivot | 2026-07-22 | ₹294.00 |
| Last close | 2026-12-07 | ₹214.82 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 49 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 49 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 13.2%, 5.9%, 4.2%, 3.2%, 7.4%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 31.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.0% from the peak ₹324.70 (2025-12-29) to the low ₹214.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.0% against the Nifty 500's 8.5% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2025-12-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹216.00 (2026-10-01) is +0.8% against the first ₹214.20 (2026-03-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹294.00 (2026-07-22) is 9.5% below the peak ₹324.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹294.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Second base forming for 22 sessions; pivot ₹237.01 is 10.3% above the last close ₹214.82 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Flat base | 2026-10-12 | Breakout on 2026-11-05 over the pivot ₹232.00 on volume +22.2% vs normal; last close ₹214.82, -7.4% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume |
| Flat base | 2026-06-15 | Breakout on 2026-07-13 over the pivot ₹260.79 on volume +218.8% vs normal; last close ₹214.82, -17.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-02-11 | Breakout on 2026-04-16 over the pivot ₹268.00 on volume -19.6% vs normal; last close ₹214.82, -19.8% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Double bottom | 2025-10-27 | Breakout on 2025-12-31 over the pivot ₹314.60 on volume -67.1% vs normal; last close ₹214.82, -31.7% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
