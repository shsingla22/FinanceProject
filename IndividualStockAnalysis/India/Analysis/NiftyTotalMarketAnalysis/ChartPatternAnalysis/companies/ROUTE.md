# ROUTE — Route Mobile Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 239 sessions; pivot ₹649.95 is 48.1% above the last close ₹438.95.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, middle.

![weekly chart with the general market](../charts/ROUTE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -34.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹438.95 | ₹769.45 | ₹407.10 | 43.0% | ₹436.01 | ₹489.02 | 203,602 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹769.45 | 2025-12-18 | ₹769.45 |
| 1st bottom | 2026-03-30 | ₹410.70 |
| middle of the W | 2026-07-23 | ₹649.95 |
| 2nd bottom +0.3% | 2026-10-08 | ₹412.10 |
| Pivot | 2026-07-23 | ₹649.95 |
| Last close | 2026-12-07 | ₹438.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.3% under the year's high ₹1,487.85 (2024-12-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.9% from ₹636.45 (2025-11-24) to ₹769.45 (2025-12-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 8.1%, 4.6%, 10.5%, 7.1%, 6.7%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 23.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 46.6% from the peak ₹769.45 (2025-12-18) to the low ₹410.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 46.6% against the Nifty 500's 14.8% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.6 months, 2025-12-18 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹412.10 (2026-10-08) is +0.3% against the first ₹410.70 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹649.95 (2026-07-23) is 15.5% below the peak ₹769.45 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹649.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹469.75 is 7.0% above the last close ₹438.95 | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2026-02-10 | Breakout on 2026-07-13 over the pivot ₹580.20 on volume +969.5% vs normal; last close ₹438.95, -24.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| Cup with handle | 2026-05-07 | Breakout on 2026-07-13 over the pivot ₹564.25 on volume +969.5% vs normal; last close ₹438.95, -22.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-13 over the pivot ₹580.20 on volume +969.5% vs normal; last close ₹438.95, -24.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-13 over the pivot ₹564.25 on volume +969.5% vs normal; last close ₹438.95, -22.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹541.95 on volume -30.5% vs normal; last close ₹438.95, -19.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Flat base | 2026-03-18 | Breakout on 2026-04-22 over the pivot ₹518.60 on volume -55.0% vs normal; last close ₹438.95, -15.4% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
