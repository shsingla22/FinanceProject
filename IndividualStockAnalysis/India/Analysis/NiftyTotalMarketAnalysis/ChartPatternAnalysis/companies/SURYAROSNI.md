# SURYAROSNI — Surya Roshni Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 148 sessions; pivot ₹275.79 is 34.8% above the last close ₹204.52.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/SURYAROSNI.png)

**The market around it.** It ranks 840 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹204.52 | ₹282.55 | ₹187.35 | 27.6% | ₹207.71 | ₹228.57 | 448,629 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹282.55 | 2026-05-06 | ₹282.55 |
| 1st bottom | 2026-05-25 | ₹213.00 |
| middle of the W | 2026-06-22 | ₹275.79 |
| 2nd bottom +0.1% | 2026-09-02 | ₹213.11 |
| Pivot | 2026-06-22 | ₹275.79 |
| Last close | 2026-12-07 | ₹204.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.3% under the year's high ₹359.00 (2025-06-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.8% from ₹187.35 (2026-03-30) to ₹282.55 (2026-05-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 9.3%, 7.3%, 8.2%, 6.3%, 5.5%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 323.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05); 2 such down week(s) (2026-05-29, 2026-08-14) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.6% from the peak ₹282.55 (2026-05-06) to the low ₹213.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.6% against the Nifty 500's 3.9% over the same weeks: 6.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.1 months, 2026-05-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹213.11 (2026-09-02) is +0.1% against the first ₹213.00 (2026-05-25) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹275.79 (2026-06-22) is 2.4% below the peak ₹282.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹275.79 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-01 | Flat base forming for 45 sessions; pivot ₹229.66 is 12.3% above the last close ₹204.52 | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
