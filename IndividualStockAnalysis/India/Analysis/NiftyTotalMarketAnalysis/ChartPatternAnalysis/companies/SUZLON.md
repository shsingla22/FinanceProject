# SUZLON — Suzlon Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 269 sessions; pivot ₹60.45 is 73.5% above the last close ₹34.85.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/SUZLON.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -35.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹34.85 | ₹60.45 | ₹33.15 | 42.4% | ₹37.15 | ₹45.77 | 74,871,703 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹61.50 | 2025-11-06 | ₹61.50 |
| 1st bottom | 2026-03-09 | ₹38.19 |
| middle of the W | 2026-06-19 | ₹60.45 |
| 2nd bottom -4.9% | 2026-10-08 | ₹36.31 |
| Pivot | 2026-06-19 | ₹60.45 |
| Last close | 2026-12-07 | ₹34.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.2% under the year's high ₹74.30 (2025-05-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.3% from ₹46.15 (2025-04-07) to ₹61.50 (2025-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 15.7%, 4.4%, 6.6%, 4.7%, 6.9%, 1.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 41.0% from the peak ₹61.50 (2025-11-06) to the low ₹36.31 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 41.0% against the Nifty 500's 14.8% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.0 months, 2025-11-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹36.31 (2026-10-08) is -4.9% against the first ₹38.19 (2026-03-09) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹60.45 (2026-06-19) is 1.7% below the peak ₹61.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹60.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹39.59 is 13.6% above the last close ₹34.85 | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-04-29 | Breakout on 2026-06-17 over the pivot ₹59.24 on volume +48.3% vs normal; last close ₹34.85, -41.2% from the pivot — since fallen below the base's last low | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
