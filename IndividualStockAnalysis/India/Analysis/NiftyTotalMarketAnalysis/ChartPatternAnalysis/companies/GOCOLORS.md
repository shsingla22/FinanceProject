# GOCOLORS — GO FASHION INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹287.08 is 10.9% above the last close ₹258.95.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, second bottom.

![weekly chart with the general market](../charts/GOCOLORS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,241). It ranks 1,241 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -48.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹258.95 | ₹523.90 | ₹232.70 | 50.6% | ₹267.93 | ₹314.30 | 419,613 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹288.38 | 2026-11-11 | ₹288.38 |
| 1st bottom | 2026-11-16 | ₹269.02 |
| middle of the W | 2026-11-19 | ₹287.08 |
| 2nd bottom -5.2% | 2026-12-02 | ₹255.00 |
| Pivot | 2026-11-19 | ₹287.08 |
| Last close | 2026-12-07 | ₹258.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 55.4% under the year's high ₹645.95 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹232.70 (2026-10-30) to ₹288.38 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 8.8%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 32.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.6% from the peak ₹288.38 (2026-11-11) to the low ₹255.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.6% against the Nifty 500's 1.4% over the same weeks: 8.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹255.00 (2026-12-02) is -5.2% against the first ₹269.02 (2026-11-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹287.08 (2026-11-19) is 0.5% below the peak ₹288.38 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹287.08 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹288.38 is 11.4% above the last close ₹258.95 | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
