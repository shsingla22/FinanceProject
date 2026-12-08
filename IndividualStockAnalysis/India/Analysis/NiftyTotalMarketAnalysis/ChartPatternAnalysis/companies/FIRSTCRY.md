# FIRSTCRY — Brainbees Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 78 sessions; pivot ₹195.30 is 18.8% above the last close ₹164.35.** Does not qualify — fails clear uptrend, prior uptrend, vs market, second bottom.

![weekly chart with the general market](../charts/FIRSTCRY.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -45.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹164.35 | ₹312.65 | ₹156.40 | 47.4% | ₹165.84 | ₹191.26 | 7,005,222 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹222.50 | 2026-08-14 | ₹222.50 |
| 1st bottom | 2026-09-18 | ₹163.37 |
| middle of the W | 2026-09-28 | ₹195.30 |
| 2nd bottom +1.7% | 2026-10-08 | ₹166.10 |
| Pivot | 2026-09-28 | ₹195.30 |
| Last close | 2026-12-07 | ₹164.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.3% under the year's high ₹438.70 (2025-09-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.8% from ₹202.56 (2026-07-09) to ₹222.50 (2026-08-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.3%, 5.5%, 15.2%, 9.3%, 9.7%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 12.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25, 2026-11-20); 1 such down week(s) (2026-10-01) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.6% from the peak ₹222.50 (2026-08-14) to the low ₹163.37 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.6% against the Nifty 500's 4.8% over the same weeks: 5.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-14 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹166.10 (2026-10-08) is +1.7% against the first ₹163.37 (2026-09-18) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹195.30 (2026-09-28) is 12.2% below the peak ₹222.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹195.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-28 | Right side of the W forming for 48 sessions; pivot ₹182.40 is 11.0% above the last close ₹164.35 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-09-28 | Flat base forming for 48 sessions; pivot ₹195.30 is 18.8% above the last close ₹164.35 | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
