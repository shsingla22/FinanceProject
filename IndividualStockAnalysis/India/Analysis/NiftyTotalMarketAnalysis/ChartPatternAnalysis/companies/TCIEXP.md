# TCIEXP — TCI EXPRESS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-24 over the pivot ₹546.00 on volume +14572.6% vs normal; last close ₹385.95, -29.3% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/TCIEXP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,194). It ranks 1,194 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -34.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹385.95 | ₹625.00 | ₹372.15 | 38.2% | ₹449.95 | ₹504.61 | 215,200 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹593.55 | 2026-05-08 | ₹593.55 |
| 1st bottom | 2026-05-29 | ₹487.00 |
| middle of the W | 2026-06-04 | ₹546.00 |
| 2nd bottom +2.8% | 2026-06-12 | ₹500.40 |
| Pivot | 2026-06-04 | ₹546.00 |
| Breakout | 2026-06-24 | ₹615.65 |
| Last close | 2026-12-07 | ₹385.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.0% under the year's high ₹848.00 (2025-06-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.6% from ₹447.55 (2026-03-27) to ₹593.55 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.5%, 5.5%, 18.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-06-25) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.0% from the peak ₹593.55 (2026-05-08) to the low ₹487.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 3.5% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-05-08 to 2026-06-24 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹500.40 (2026-06-12) is +2.8% against the first ₹487.00 (2026-05-29) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹546.00 (2026-06-04) is 8.0% below the peak ₹593.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹546.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +14572.6% against the 50-day average on 2026-06-24 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹615.65, +12.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-07 | Breakout on 2026-06-24 over the pivot ₹593.55 on volume +14572.6% vs normal; last close ₹385.95, -35.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Double bottom | 2026-01-05 | Breakout on 2026-05-07 over the pivot ₹572.25 on volume +337.0% vs normal; last close ₹385.95, -32.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
