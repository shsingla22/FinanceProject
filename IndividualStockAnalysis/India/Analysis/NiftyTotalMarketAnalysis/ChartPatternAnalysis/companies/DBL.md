# DBL — Dilip Buildcon Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 145 sessions; pivot ₹474.70 is 23.9% above the last close ₹383.25.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/DBL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -17.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹383.25 | ₹497.00 | ₹352.80 | 22.9% | ₹390.80 | ₹412.37 | 238,740 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹497.00 | 2026-05-11 | ₹497.00 |
| 1st bottom | 2026-07-24 | ₹381.55 |
| middle of the W | 2026-08-05 | ₹474.70 |
| 2nd bottom +2.2% | 2026-09-07 | ₹390.00 |
| Pivot | 2026-08-05 | ₹474.70 |
| Last close | 2026-12-07 | ₹383.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹585.00 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.1% from ₹382.05 (2026-03-27) to ₹497.00 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 8.0%, 6.0%, 8.4%, 6.1%, 4.6%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 14.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31, 2026-09-11); 1 such down week(s) (2026-11-20) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.2% from the peak ₹497.00 (2026-05-11) to the low ₹381.55 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 3.7% over the same weeks: 6.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.9 months, 2026-05-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹390.00 (2026-09-07) is +2.2% against the first ₹381.55 (2026-07-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹474.70 (2026-08-05) is 4.5% below the peak ₹497.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹474.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹414.95 is 8.3% above the last close ₹383.25 | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-02-11 | Breakout on 2026-04-28 over the pivot ₹461.65 on volume +29.6% vs normal; last close ₹383.25, -17.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-27 over the pivot ₹463.30 on volume -36.9% vs normal; last close ₹383.25, -17.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, shakeout, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
