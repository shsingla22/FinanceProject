# V2RETAIL — V2 Retail Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-05-13 over the pivot ₹226.98 on volume +208.5% vs normal; last close ₹144.83, -36.2% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/V2RETAIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -41.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹144.83 | ₹259.25 | ₹122.73 | 44.1% | ₹157.69 | ₹200.72 | 17,065,689 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹252.07 | 2025-11-27 | ₹252.07 |
| 1st bottom | 2026-01-27 | ₹176.97 |
| middle of the W | 2026-02-04 | ₹226.98 |
| 2nd bottom -2.8% | 2026-03-23 | ₹172.03 |
| Pivot | 2026-02-04 | ₹226.98 |
| Breakout | 2026-05-13 | ₹237.79 |
| Last close | 2026-12-07 | ₹144.83 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.7% under the year's high ₹256.41 (2025-11-03); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 109.9% from ₹120.10 (2024-11-22) to ₹252.07 (2025-11-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 6.4%, 5.5%, 10.2%, 6.9%, 13.3%, 13.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 53.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-08, 2026-05-15); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.8% from the peak ₹252.07 (2025-11-27) to the low ₹172.03 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.8% against the Nifty 500's 14.3% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.5 months, 2025-11-27 to 2026-05-13 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹172.03 (2026-03-23) is -2.8% against the first ₹176.97 (2026-01-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹226.98 (2026-02-04) is 10.0% below the peak ₹252.07 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹226.98 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +208.5% against the 50-day average on 2026-05-13 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹237.79, +4.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-13 | Breakout on 2026-06-04 over the pivot ₹247.50 on volume +190.6% vs normal; last close ₹144.83, -41.5% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Flat base | 2026-03-25 | Breakout on 2026-05-08 over the pivot ₹218.00 on volume +9.0% vs normal; last close ₹144.83, -33.6% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, breakout volume |
| Double bottom | 2026-02-04 | Breakout on 2026-05-07 over the pivot ₹209.89 on volume +39.5% vs normal; last close ₹144.83, -31.0% from the pivot — since fallen below the base's last low | no | clear uptrend, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-03-25 | Breakout on 2026-04-22 over the pivot ₹201.63 on volume +86.5% vs normal; last close ₹144.83, -28.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
