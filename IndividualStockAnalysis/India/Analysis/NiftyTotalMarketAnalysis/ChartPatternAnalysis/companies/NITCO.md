# NITCO — NITCO LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹83.90 is 11.0% above the last close ₹75.56.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/NITCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,160). It ranks 1,160 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹75.56 | ₹119.40 | ₹64.00 | 36.7% | ₹78.50 | ₹92.27 | 497,601 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹92.04 | 2026-11-11 | ₹92.04 |
| 1st bottom | 2026-11-20 | ₹79.51 |
| middle of the W | 2026-11-23 | ₹83.90 |
| 2nd bottom -5.7% | 2026-12-07 | ₹75.00 |
| Pivot | 2026-11-23 | ₹83.90 |
| Last close | 2026-12-07 | ₹75.56 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.9% under the year's high ₹119.40 (2026-07-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.8% from ₹64.00 (2026-03-13) to ₹92.04 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 22.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.5% from the peak ₹92.04 (2026-11-11) to the low ₹75.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 1.4% over the same weeks: 13.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹75.00 (2026-12-07) is -5.7% against the first ₹79.51 (2026-11-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹83.90 (2026-11-23) is 8.8% below the peak ₹92.04 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹83.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹92.04 is 21.8% above the last close ₹75.56 | no | clear uptrend, flat length, flat depth, sideways |
| Flat base | 2026-05-11 | Breakout on 2026-06-19 over the pivot ₹110.93 on volume +343.2% vs normal; last close ₹75.56, -31.9% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-05-11 | Breakout on 2026-06-18 over the pivot ₹102.50 on volume +1873.5% vs normal; last close ₹75.56, -26.3% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
