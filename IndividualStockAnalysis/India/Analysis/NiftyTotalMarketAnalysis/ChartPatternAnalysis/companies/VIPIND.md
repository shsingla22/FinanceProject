# VIPIND — V.I.P. Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-01 over the pivot ₹314.00 on volume +5375.4% vs normal; last close ₹232.64, -25.9% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/VIPIND.png)

**The market around it.** It ranks 897 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -36.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹232.64 | ₹435.00 | ₹230.60 | 46.5% | ₹250.97 | ₹287.15 | 356,519 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹332.50 | 2026-05-07 | ₹332.50 |
| 1st bottom | 2026-05-14 | ₹285.85 |
| middle of the W | 2026-05-25 | ₹314.00 |
| 2nd bottom +2.4% | 2026-05-29 | ₹292.60 |
| Pivot | 2026-05-25 | ₹314.00 |
| Breakout | 2026-06-01 | ₹332.30 |
| Last close | 2026-12-07 | ₹232.64 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.5% under the year's high ₹492.30 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹292.05 (2026-04-30) to ₹332.50 (2026-05-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 62.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22); 1 such down week(s) (2026-05-29) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.0% from the peak ₹332.50 (2026-05-07) to the low ₹285.85 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 3.9% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-05-07 to 2026-06-01 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹292.60 (2026-05-29) is +2.4% against the first ₹285.85 (2026-05-14) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹314.00 (2026-05-25) is 5.6% below the peak ₹332.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹314.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +5375.4% against the 50-day average on 2026-06-01 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹332.30, +5.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-12-24 | Breakout on 2026-02-10 over the pivot ₹390.70 on volume -77.4% vs normal; last close ₹232.64, -40.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
