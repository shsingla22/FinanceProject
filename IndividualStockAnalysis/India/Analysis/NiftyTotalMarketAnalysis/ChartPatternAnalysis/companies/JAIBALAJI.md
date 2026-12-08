# JAIBALAJI — JAI BALAJI INDUSTRIES Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 36 sessions; pivot ₹72.00 is 19.9% above the last close ₹60.04.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/JAIBALAJI.png)

**The market around it.** It ranks 769 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹60.04 | ₹88.50 | ₹53.65 | 32.2% | ₹64.67 | ₹65.92 | 817,240 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹76.30 | 2026-10-15 | ₹76.30 |
| 1st bottom | 2026-10-30 | ₹61.21 |
| middle of the W | 2026-11-05 | ₹72.00 |
| 2nd bottom -2.9% | 2026-12-07 | ₹59.43 |
| Pivot | 2026-11-05 | ₹72.00 |
| Last close | 2026-12-07 | ₹60.04 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.0% under the year's high ₹99.04 (2025-10-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.2% from ₹53.65 (2026-03-30) to ₹76.30 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 6.5%; the stock's usual weekly range 10.8%); ranges 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.1% from the peak ₹76.30 (2026-10-15) to the low ₹59.43 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.1% against the Nifty 500's 3.8% over the same weeks: 5.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹59.43 (2026-12-07) is -2.9% against the first ₹61.21 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹72.00 (2026-11-05) is 5.6% below the peak ₹76.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹72.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-15 | Second base forming for 36 sessions; pivot ₹76.30 is 27.1% above the last close ₹60.04 | no | clear uptrend, on top, market new lows |
| Flat base | 2026-08-17 | Breakout on 2026-10-15 over the pivot ₹74.20 on volume +603.7% vs normal; last close ₹60.04, -19.1% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-09-01 | Breakout on 2026-10-08 over the pivot ₹67.90 on volume +246.4% vs normal; last close ₹60.04, -11.6% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-01-05 | Breakout on 2026-02-05 over the pivot ₹74.50 on volume +59.3% vs normal; last close ₹60.04, -19.4% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
