# CANHLIFE — Canara HSBC Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-15 over the pivot ₹151.59 on volume +134.5% vs normal; last close ₹131.02, -13.6% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/CANHLIFE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹131.02 | ₹166.69 | ₹114.06 | 21.4% | ₹128.98 | ₹140.56 | 1,158,933 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹159.00 | 2026-02-16 | ₹159.00 |
| 1st bottom | 2026-03-02 | ₹135.00 |
| middle of the W | 2026-03-11 | ₹151.59 |
| 2nd bottom -0.2% | 2026-03-27 | ₹134.72 |
| Pivot | 2026-03-11 | ₹151.59 |
| Breakout | 2026-07-15 | ₹153.10 |
| Last close | 2026-12-07 | ₹131.02 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.0% from ₹106.00 (2025-10-17) to ₹159.00 (2026-02-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.9%, 4.5%, 7.3%, 7.6%, 3.7%, 9.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 21.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30, 2026-07-10, 2026-07-17); 1 such down week(s) (2026-04-24) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.3% from the peak ₹159.00 (2026-02-16) to the low ₹134.72 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.3% against the Nifty 500's 12.6% over the same weeks: 1.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.9 months, 2026-02-16 to 2026-07-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹134.72 (2026-03-27) is -0.2% against the first ₹135.00 (2026-03-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹151.59 (2026-03-11) is 4.7% below the peak ₹159.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹151.59 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +134.5% against the 50-day average on 2026-07-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹153.10, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹139.89 is 6.8% above the last close ₹131.02 | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹145.00 on volume +2508.6% vs normal; last close ₹131.02, -9.6% from the pivot — since fallen below the base's last low | no | vs market, shakeout, upper half, above 10wk, no wedge |
| Flat base | 2025-11-10 | Breakout on 2025-12-22 over the pivot ₹128.89; last close ₹131.02, +1.7% from the pivot | yes | — |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
