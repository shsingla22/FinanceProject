# NBCC — NBCC (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 233 sessions; pivot ₹114.29 is 54.9% above the last close ₹73.80.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/NBCC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -37.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹73.80 | ₹125.85 | ₹67.02 | 41.4% | ₹74.77 | ₹87.81 | 7,498,510 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹125.85 | 2025-12-29 | ₹125.85 |
| 1st bottom | 2026-03-30 | ₹77.18 |
| middle of the W | 2026-06-18 | ₹114.29 |
| 2nd bottom -4.2% | 2026-10-08 | ₹73.90 |
| Pivot | 2026-06-18 | ₹114.29 |
| Last close | 2026-12-07 | ₹73.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹130.70 (2025-06-09); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.8% from ₹70.80 (2025-03-03) to ₹125.85 (2025-12-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 14.2%, 6.7%, 4.7%, 7.6%, 5.2%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 41.3% from the peak ₹125.85 (2025-12-29) to the low ₹73.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 41.3% against the Nifty 500's 14.8% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2025-12-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹73.90 (2026-10-08) is -4.2% against the first ₹77.18 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹114.29 (2026-06-18) is 9.2% below the peak ₹125.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹114.29 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 18 sessions; pivot ₹80.46 is 9.0% above the last close ₹73.80 | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹82.80 is 12.2% above the last close ₹73.80 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-06-01 | Breakout on 2026-06-16 over the pivot ₹108.88 on volume +17.7% vs normal; last close ₹73.80, -32.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-06-01 over the pivot ₹102.67 on volume +244.6% vs normal; last close ₹73.80, -28.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Cup with handle | 2025-09-22 | Breakout on 2025-12-26 over the pivot ₹119.81 on volume +288.4% vs normal; last close ₹73.80, -38.4% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, handle length, upper half, above 10wk |
| Double bottom | 2025-10-31 | Breakout on 2025-12-26 over the pivot ₹119.64 on volume +288.4% vs normal; last close ₹73.80, -38.3% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2025-10-30 | Breakout on 2025-12-26 over the pivot ₹119.81 on volume +288.4% vs normal; last close ₹73.80, -38.4% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2025-10-31 | Breakout on 2025-12-22 over the pivot ₹116.24 on volume +14.8% vs normal; last close ₹73.80, -36.5% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
