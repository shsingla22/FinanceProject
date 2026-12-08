# STALLION — STALLION IND FLUOROCHEM L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 45 sessions; pivot ₹207.91 is 18.0% above the last close ₹176.22.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/STALLION.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,076). It ranks 1,076 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹176.22 | ₹279.00 | ₹99.32 | 36.8% | ₹189.41 | ₹204.47 | 347,704 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹239.20 | 2026-10-01 | ₹239.20 |
| 1st bottom | 2026-10-27 | ₹171.77 |
| middle of the W | 2026-11-09 | ₹207.91 |
| 2nd bottom -0.9% | 2026-11-17 | ₹170.20 |
| Pivot | 2026-11-09 | ₹207.91 |
| Last close | 2026-12-07 | ₹176.22 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 43.6% under the year's high ₹423.80 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 140.8% from ₹99.32 (2026-03-10) to ₹239.20 (2026-10-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 8.5%; the stock's usual weekly range 14.2%); ranges 8.1%, 9.1%, 9.2%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 15.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.8% from the peak ₹239.20 (2026-10-01) to the low ₹170.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.8% against the Nifty 500's 3.8% over the same weeks: 7.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-10-01 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹170.20 (2026-11-17) is -0.9% against the first ₹171.77 (2026-10-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹207.91 (2026-11-09) is 13.1% below the peak ₹239.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹207.91 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Flat base forming for 19 sessions; pivot ₹207.91 is 18.0% above the last close ₹176.22 | no | clear uptrend, flat length, flat depth, sideways |
| Flat base | 2026-06-22 | Breakout on 2026-07-21 over the pivot ₹221.00 on volume +976.7% vs normal; last close ₹176.22, -20.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
