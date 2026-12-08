# PARKHOTELS — PARKHOTELS

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 237 sessions; pivot ₹134.80 is 34.4% above the last close ₹100.30.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart with the general market](../charts/PARKHOTELS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,136). It ranks 1,136 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹100.30 | ₹139.90 | ₹93.20 | 28.3% | ₹101.93 | ₹111.81 | 152,557 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹139.90 | 2025-12-22 | ₹139.90 |
| 1st bottom | 2026-03-30 | ₹95.10 |
| middle of the W | 2026-05-06 | ₹134.80 |
| 2nd bottom -2.0% | 2026-10-26 | ₹93.20 |
| Pivot | 2026-05-06 | ₹134.80 |
| Last close | 2026-12-07 | ₹100.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.2% under the year's high ₹206.20 (2025-01-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.2% from ₹126.91 (2025-12-11) to ₹139.90 (2025-12-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.5%, 4.6%, 8.3%, 4.2%, 4.1%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.4% from the peak ₹139.90 (2025-12-22) to the low ₹93.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.4% against the Nifty 500's 14.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹93.20 (2026-10-26) is -2.0% against the first ₹95.10 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹134.80 (2026-05-06) is 3.6% below the peak ₹139.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹134.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-16 | Flat base forming for 35 sessions; pivot ₹108.50 is 8.2% above the last close ₹100.30 | no | clear uptrend, prior uptrend |
| Double bottom | 2026-05-06 | Breakout on 2026-07-09 over the pivot ₹126.06 on volume -52.3% vs normal; last close ₹100.30, -20.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2025-12-22 | Breakout on 2026-02-10 over the pivot ₹130.64 on volume +178.2% vs normal; last close ₹100.30, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
