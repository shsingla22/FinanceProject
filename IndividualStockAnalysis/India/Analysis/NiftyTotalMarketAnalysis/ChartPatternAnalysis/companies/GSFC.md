# GSFC — Gujarat State Fertilizers & Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 225 sessions; pivot ₹180.59 is 33.4% above the last close ₹135.33.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom.

![weekly chart with the general market](../charts/GSFC.png)

**The market around it.** It ranks 752 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹135.33 | ₹187.99 | ₹132.25 | 28.0% | ₹139.99 | ₹153.18 | 780,202 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹186.55 | 2026-01-08 | ₹186.55 |
| 1st bottom | 2026-03-30 | ₹138.83 |
| middle of the W | 2026-05-21 | ₹180.59 |
| 2nd bottom -4.7% | 2026-10-23 | ₹132.25 |
| Pivot | 2026-05-21 | ₹180.59 |
| Last close | 2026-12-07 | ₹135.33 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.4% under the year's high ₹220.59 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.8% from ₹158.30 (2025-03-03) to ₹186.55 (2026-01-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 7.3%, 9.0%, 4.9%, 3.1%, 4.6%, 0.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.1% from the peak ₹186.55 (2026-01-08) to the low ₹132.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.1% against the Nifty 500's 13.7% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.9 months, 2026-01-08 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹132.25 (2026-10-23) is -4.7% against the first ₹138.83 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹180.59 (2026-05-21) is 3.2% below the peak ₹186.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹180.59 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-04 | Right side of the W forming for 63 sessions; pivot ₹153.95 is 13.8% above the last close ₹135.33 | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, handle drop |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹153.87 is 13.7% above the last close ₹135.33 | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
