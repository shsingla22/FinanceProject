# TURTLEMINT — TURTLEMINT FINTECH SOLS L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 13 sessions; pivot ₹70.88 is 11.8% above the last close ₹63.41.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/TURTLEMINT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,081). It ranks 1,081 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -53.2%, Nifty 500 +5.4%, Nifty Microcap 250 +1.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹63.41 | ₹160.00 | ₹51.81 | 60.4% | ₹62.88 | — | 1,431,800 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹74.27 | 2026-11-18 | ₹74.27 |
| 1st bottom | 2026-11-20 | ₹64.23 |
| middle of the W | 2026-11-27 | ₹70.88 |
| 2nd bottom -2.8% | 2026-12-07 | ₹62.40 |
| Pivot | 2026-11-27 | ₹70.88 |
| Last close | 2026-12-07 | ₹63.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 53.6% under the year's high ₹160.00 (2026-08-28) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.4% from ₹51.81 (2026-10-29) to ₹74.27 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 7.1%; the stock's usual weekly range 11.8%); ranges 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.0% from the peak ₹74.27 (2026-11-18) to the low ₹62.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 1.4% over the same weeks: 11.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.6 months, 2026-11-18 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹62.40 (2026-12-07) is -2.8% against the first ₹64.23 (2026-11-20) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹70.88 (2026-11-27) is 4.6% below the peak ₹74.27 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹70.88 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
