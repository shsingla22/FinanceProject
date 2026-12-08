# UEL — UJAAS ENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 81 sessions; pivot ₹245.80 is 57.9% above the last close ₹155.70.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/UEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 759). It ranks 759 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +66.5%, Nifty 500 +4.0%, Nifty Microcap 250 +3.6%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹155.70 | ₹284.20 | ₹84.43 | 45.2% | ₹178.65 | ₹171.99 | 21,536 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹284.20 | 2026-08-11 | ₹284.20 |
| 1st bottom | 2026-08-26 | ₹157.10 |
| middle of the W | 2026-09-07 | ₹245.80 |
| 2nd bottom -3.2% | 2026-12-07 | ₹152.00 |
| Pivot | 2026-09-07 | ₹245.80 |
| Last close | 2026-12-07 | ₹155.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 340.7% from ₹64.48 (2024-08-07) to ₹284.20 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 18.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 46.5% from the peak ₹284.20 (2026-08-11) to the low ₹152.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 46.5% against the Nifty 500's 9.5% over the same weeks: 4.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-08-11 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹152.00 (2026-12-07) is -3.2% against the first ₹157.10 (2026-08-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹245.80 (2026-09-07) is 13.5% below the peak ₹284.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹245.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Right side of the W forming for 62 sessions; pivot ₹233.60 is 50.0% above the last close ₹155.70 | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-06-11 | Breakout on 2026-07-31 over the pivot ₹137.85 on volume +2847.6% vs normal; last close ₹155.70, +12.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
