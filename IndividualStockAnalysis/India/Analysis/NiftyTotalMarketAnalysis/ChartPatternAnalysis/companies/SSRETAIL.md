# SSRETAIL — SS RETAIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 50 sessions; pivot ₹830.00 is 27.1% above the last close ₹652.85.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/SSRETAIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 805). It ranks 805 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.8%, Nifty 500 +5.7%, Nifty Microcap 250 -6.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹652.85 | ₹888.00 | ₹603.05 | 26.5% | ₹669.32 | — | 5,495,841 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹888.00 | 2026-09-24 | ₹888.00 |
| 1st bottom | 2026-10-06 | ₹665.50 |
| middle of the W | 2026-10-14 | ₹830.00 |
| 2nd bottom -5.8% | 2026-10-30 | ₹626.60 |
| Pivot | 2026-10-14 | ₹830.00 |
| Last close | 2026-12-07 | ₹652.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 1 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 1 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 0.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.4% from the peak ₹888.00 (2026-09-24) to the low ₹626.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.4% against the Nifty 500's 5.2% over the same weeks: 5.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹626.60 (2026-10-30) is -5.8% against the first ₹665.50 (2026-10-06) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹830.00 (2026-10-14) is 6.5% below the peak ₹888.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹830.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹756.90 is 15.9% above the last close ₹652.85 | no | flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
