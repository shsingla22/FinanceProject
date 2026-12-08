# JSWDULUX — JSW Dulux Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 251 sessions; pivot ₹337.62 is 28.3% above the last close ₹263.10.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart with the general market](../charts/JSWDULUX.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.10 | ₹374.50 | ₹257.15 | 29.8% | ₹280.42 | ₹300.45 | 511,524 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹374.50 | 2025-12-02 | ₹374.50 |
| 1st bottom | 2026-02-01 | ₹265.87 |
| middle of the W | 2026-07-01 | ₹337.62 |
| 2nd bottom -3.3% | 2026-11-04 | ₹257.15 |
| Pivot | 2026-07-01 | ₹337.62 |
| Last close | 2026-12-07 | ₹263.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.4% under the year's high ₹395.79 (2025-01-17); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹302.20 (2025-03-03) to ₹374.50 (2025-12-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.5%, 8.9%, 9.0%, 3.7%, 6.3%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.3% from the peak ₹374.50 (2025-12-02) to the low ₹257.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 14.8% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.2 months, 2025-12-02 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹257.15 (2026-11-04) is -3.3% against the first ₹265.87 (2026-02-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹337.62 (2026-07-01) is 9.8% below the peak ₹374.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹337.62 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Right side of the W forming for 51 sessions; pivot ₹300.00 is 14.0% above the last close ₹263.10 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-08-17 | Flat base forming for 77 sessions; pivot ₹326.80 is 24.2% above the last close ₹263.10 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Base on top of base | 2026-03-27 | Breakout on 2026-05-29 over the pivot ₹307.00 on volume +958.2% vs normal; last close ₹263.10, -14.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-02-25 | Breakout on 2026-03-27 over the pivot ₹294.10 on volume +18.8% vs normal; last close ₹263.10, -10.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-25 | Breakout on 2026-03-27 over the pivot ₹294.10 on volume +18.8% vs normal; last close ₹263.10, -10.5% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
