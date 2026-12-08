# GMRP&UI — GMR Power and Urban Infra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 259 sessions; pivot ₹117.90 is 33.1% above the last close ₹88.57.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/GMRP_UI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹88.57 | ₹123.00 | ₹85.28 | 28.0% | ₹92.13 | ₹97.21 | 1,228,449 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹136.30 | 2025-11-20 | ₹136.30 |
| 1st bottom | 2026-03-30 | ₹89.00 |
| middle of the W | 2026-05-21 | ₹117.90 |
| 2nd bottom -2.5% | 2026-09-02 | ₹86.80 |
| Pivot | 2026-05-21 | ₹117.90 |
| Last close | 2026-12-07 | ₹88.57 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.3% under the year's high ₹141.01 (2025-04-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 52.5% from ₹89.36 (2025-03-03) to ₹136.30 (2025-11-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 6.9%, 5.5%, 6.6%, 4.6%, 5.7%, 4.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-25, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.3% from the peak ₹136.30 (2025-11-20) to the low ₹86.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.3% against the Nifty 500's 14.8% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.5 months, 2025-11-20 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹86.80 (2026-09-02) is -2.5% against the first ₹89.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹117.90 (2026-05-21) is 13.5% below the peak ₹136.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹117.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-30 | Second base forming for 46 sessions; pivot ₹106.84 is 20.6% above the last close ₹88.57 | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-07-22 | Breakout on 2026-09-24 over the pivot ₹98.35 on volume +187.9% vs normal; last close ₹88.57, -9.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Cup with handle | 2026-02-25 | Breakout on 2026-05-14 over the pivot ₹113.13 on volume +462.7% vs normal; last close ₹88.57, -21.7% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
