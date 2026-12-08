# INOXWIND — Inox Wind Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹68.39 is 33.5% above the last close ₹51.21.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/INOXWIND.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -61.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹51.21 | ₹135.79 | ₹50.80 | 62.3% | ₹59.02 | ₹73.49 | 14,380,245 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹78.89 | 2026-09-22 | ₹78.89 |
| 1st bottom | 2026-10-30 | ₹55.10 |
| middle of the W | 2026-11-11 | ₹68.39 |
| 2nd bottom -5.2% | 2026-11-25 | ₹52.22 |
| Pivot | 2026-11-11 | ₹68.39 |
| Last close | 2026-12-07 | ₹51.21 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 50.5% under the year's high ₹159.30 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.0% from ₹68.00 (2026-09-02) to ₹78.89 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 8.8%, 5.5%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.8% from the peak ₹78.89 (2026-09-22) to the low ₹52.22 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.8% against the Nifty 500's 6.6% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹52.22 (2026-11-25) is -5.2% against the first ₹55.10 (2026-10-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹68.39 (2026-11-11) is 13.3% below the peak ₹78.89 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹68.39 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-12 | Breakout on 2026-04-13 over the pivot ₹86.95 on volume +93.2% vs normal; last close ₹51.21, -41.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
