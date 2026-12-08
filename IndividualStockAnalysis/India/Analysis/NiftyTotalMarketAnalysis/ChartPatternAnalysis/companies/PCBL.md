# PCBL — PCBL Chemical Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-22 over the pivot ₹346.00 on volume -22.8% vs normal; last close ₹274.65, -20.6% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, breakout volume.

![weekly chart with the general market](../charts/PCBL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -15.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹274.65 | ₹374.00 | ₹226.50 | 26.6% | ₹280.57 | ₹303.32 | 776,433 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹374.00 | 2026-07-29 | ₹374.00 |
| 1st bottom | 2026-08-17 | ₹308.15 |
| middle of the W | 2026-09-10 | ₹346.00 |
| 2nd bottom +0.7% | 2026-09-16 | ₹310.25 |
| Pivot | 2026-09-10 | ₹346.00 |
| Breakout | 2026-09-22 | ₹347.75 |
| Last close | 2026-12-07 | ₹274.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.0% under the year's high ₹430.00 (2025-07-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.1% from ₹226.50 (2026-03-24) to ₹374.00 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 8.2%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 24.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.6% from the peak ₹374.00 (2026-07-29) to the low ₹308.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.6% against the Nifty 500's 1.0% over the same weeks: 17.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.8 months, 2026-07-29 to 2026-09-22 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹310.25 (2026-09-16) is +0.7% against the first ₹308.15 (2026-08-17) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹346.00 (2026-09-10) is 7.5% below the peak ₹374.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹346.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -22.8% against the 50-day average on 2026-09-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹347.75, +0.5% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-23 | Breakout on 2026-07-29 over the pivot ₹338.00 on volume +1633.6% vs normal; last close ₹274.65, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market |
| Flat base | 2026-05-08 | Breakout on 2026-07-29 over the pivot ₹338.00 on volume +1633.6% vs normal; last close ₹274.65, -18.7% from the pivot | no | clear uptrend, flat depth, sideways |
| Ascending base | 2026-03-25 | Breakout on 2026-06-24 over the pivot ₹312.55 on volume +133.1% vs normal; last close ₹274.65, -12.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
