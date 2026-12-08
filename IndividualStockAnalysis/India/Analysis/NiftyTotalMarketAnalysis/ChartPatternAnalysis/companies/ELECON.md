# ELECON — Elecon Engineering Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 148 sessions; pivot ₹509.60 is 16.8% above the last close ₹436.35.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ELECON.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹436.35 | ₹579.00 | ₹352.00 | 24.6% | ₹437.99 | ₹460.57 | 1,380,117 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹579.00 | 2026-05-06 | ₹579.00 |
| 1st bottom | 2026-09-16 | ₹402.40 |
| middle of the W | 2026-10-16 | ₹509.60 |
| 2nd bottom -0.3% | 2026-10-23 | ₹401.20 |
| Pivot | 2026-10-16 | ₹509.60 |
| Last close | 2026-12-07 | ₹436.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹716.25 (2025-06-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.5% from ₹352.00 (2026-03-30) to ₹579.00 (2026-05-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 8.1%, 7.6%, 5.4%, 5.2%, 6.1%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.7% from the peak ₹579.00 (2026-05-06) to the low ₹401.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.7% against the Nifty 500's 10.0% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.1 months, 2026-05-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹401.20 (2026-10-23) is -0.3% against the first ₹402.40 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹509.60 (2026-10-16) is 12.0% below the peak ₹579.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹509.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-28 | Second base forming for 48 sessions; pivot ₹509.60 is 16.8% above the last close ₹436.35 (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Double bottom | 2026-06-16 | Breakout on 2026-10-15 over the pivot ₹489.50 on volume +207.3% vs normal; last close ₹436.35, -10.9% from the pivot | no | clear uptrend, vs market, second bottom, middle |
| Ascending base | 2026-08-24 | Breakout on 2026-10-15 over the pivot ₹489.50 on volume +207.3% vs normal; last close ₹436.35, -10.9% from the pivot | no | clear uptrend, higher lows, market pullbacks |
| Double bottom | 2026-08-24 | Breakout on 2026-09-23 over the pivot ₹457.00 on volume +5624.3% vs normal; last close ₹436.35, -4.5% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-08-24 | Breakout on 2026-09-23 over the pivot ₹459.30 on volume +5624.3% vs normal; last close ₹436.35, -5.0% from the pivot | no | clear uptrend, flat length |
| Double bottom | 2026-01-08 | Breakout on 2026-04-22 over the pivot ₹494.00 on volume +257.8% vs normal; last close ₹436.35, -11.7% from the pivot | no | clear uptrend, vs market, second bottom |
| Cup with handle | 2026-02-10 | Breakout on 2026-04-20 over the pivot ₹435.50 on volume +176.1% vs normal; last close ₹436.35, +0.2% from the pivot | no | clear uptrend, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
