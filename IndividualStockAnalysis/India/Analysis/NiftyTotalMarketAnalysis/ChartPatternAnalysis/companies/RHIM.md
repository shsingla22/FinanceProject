# RHIM — RHI MAGNESITA INDIA LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 226 sessions; pivot ₹443.80 is 26.0% above the last close ₹352.30.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/RHIM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -24.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹352.30 | ₹499.60 | ₹323.05 | 29.5% | ₹356.86 | ₹377.35 | 370,023 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹499.60 | 2026-01-07 | ₹499.60 |
| 1st bottom | 2026-03-30 | ₹323.05 |
| middle of the W | 2026-07-02 | ₹443.80 |
| 2nd bottom +1.0% | 2026-11-17 | ₹326.20 |
| Pivot | 2026-07-02 | ₹443.80 |
| Last close | 2026-12-07 | ₹352.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.8% under the year's high ₹547.90 (2025-04-01); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.7% from ₹376.45 (2025-02-18) to ₹499.60 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 12.3%, 5.7%, 5.1%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-10) traded 14.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-05-29, 2026-07-03, 2026-09-25); 1 such down week(s) (2026-06-05) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 35.3% from the peak ₹499.60 (2026-01-07) to the low ₹323.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.3% against the Nifty 500's 14.5% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.0 months, 2026-01-07 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹326.20 (2026-11-17) is +1.0% against the first ₹323.05 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹443.80 (2026-07-02) is 11.2% below the peak ₹499.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹443.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-10 | Right side of the W forming for 82 sessions; pivot ₹401.00 is 13.8% above the last close ₹352.30 | no | clear uptrend, vs market |
| Double bottom | 2026-09-23 | Right side of the W forming for 51 sessions; pivot ₹374.00 is 6.2% above the last close ₹352.30 | no | clear uptrend, prior uptrend, base length, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹374.00 is 6.2% above the last close ₹352.30 | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2025-11-13 | Breakout on 2026-01-06 over the pivot ₹480.00 on volume +63.5% vs normal; last close ₹352.30, -26.6% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
