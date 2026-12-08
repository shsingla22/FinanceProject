# RUSTOMJEE — KEYSTONE REALTORS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 208 sessions; pivot ₹446.15 is 14.6% above the last close ₹389.15.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom.

![weekly chart with the general market](../charts/RUSTOMJEE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 873). It ranks 873 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹389.15 | ₹549.95 | ₹327.05 | 29.2% | ₹362.13 | ₹378.10 | 89,799 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹514.90 | 2026-02-03 | ₹514.90 |
| 1st bottom | 2026-03-23 | ₹358.80 |
| middle of the W | 2026-06-30 | ₹446.15 |
| 2nd bottom +2.3% | 2026-08-11 | ₹367.00 |
| Pivot | 2026-06-30 | ₹446.15 |
| Last close | 2026-12-07 | ₹389.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.1% under the year's high ₹697.00 (2025-07-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.8% from ₹456.55 (2026-01-29) to ₹514.90 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 14.0%, 5.5%, 4.9%, 8.9%, 5.9%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 8.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-07-03, 2026-10-30, 2026-11-08); 1 such down week(s) (2026-08-07) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.3% from the peak ₹514.90 (2026-02-03) to the low ₹358.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.3% against the Nifty 500's 13.1% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹367.00 (2026-08-11) is +2.3% against the first ₹358.80 (2026-03-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹446.15 (2026-06-30) is 13.4% below the peak ₹514.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹446.15 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-08 | Breakout on 2026-11-30 over the pivot ₹393.90 on volume +94.9% vs normal; last close ₹389.15, -1.2% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2026-10-08 | Breakout on 2026-11-26 over the pivot ₹382.00 on volume -14.4% vs normal; last close ₹389.15, +1.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-08-04 | Breakout on 2026-11-26 over the pivot ₹382.00 on volume -14.4% vs normal; last close ₹389.15, +1.9% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-29 over the pivot ₹413.00 on volume +9922.6% vs normal; last close ₹389.15, -5.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| Flat base | 2026-04-10 | Breakout on 2026-05-07 over the pivot ₹414.75 on volume +546.8% vs normal; last close ₹389.15, -6.2% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
