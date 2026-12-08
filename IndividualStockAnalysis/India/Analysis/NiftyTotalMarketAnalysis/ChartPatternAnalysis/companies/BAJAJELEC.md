# BAJAJELEC — Bajaj Electricals Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 149 sessions; pivot ₹407.50 is 45.6% above the last close ₹279.85.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/BAJAJELEC.png)

**The market around it.** It ranks 945 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -42.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹279.85 | ₹491.00 | ₹263.25 | 43.0% | ₹282.33 | ₹314.13 | 519,619 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹432.55 | 2026-05-05 | ₹432.55 |
| 1st bottom | 2026-06-11 | ₹301.00 |
| middle of the W | 2026-08-06 | ₹407.50 |
| 2nd bottom -4.0% | 2026-10-08 | ₹289.05 |
| Pivot | 2026-08-06 | ₹407.50 |
| Last close | 2026-12-07 | ₹279.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.2% under the year's high ₹711.00 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.1% from ₹330.00 (2026-03-30) to ₹432.55 (2026-05-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.7%, 5.3%, 3.8%, 3.3%, 2.8%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.2% from the peak ₹432.55 (2026-05-05) to the low ₹289.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.2% against the Nifty 500's 9.2% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.1 months, 2026-05-05 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹289.05 (2026-10-08) is -4.0% against the first ₹301.00 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹407.50 (2026-08-06) is 5.8% below the peak ₹432.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹407.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-07 | Breakout on 2026-08-04 over the pivot ₹345.15 on volume +597.1% vs normal; last close ₹279.85, -18.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-03-12 | Breakout on 2026-05-05 over the pivot ₹411.50 on volume +84.3% vs normal; last close ₹279.85, -32.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
