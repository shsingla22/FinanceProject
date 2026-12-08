# RELTD — RAVINDRA ENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 17 sessions; pivot ₹140.49 is 6.0% above the last close ₹132.55.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart with the general market](../charts/RELTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,022). It ranks 1,022 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹132.55 | ₹196.45 | ₹117.07 | 32.5% | ₹135.97 | ₹149.60 | 183,028 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹147.60 | 2026-11-12 | ₹147.60 |
| 1st bottom | 2026-11-18 | ₹130.51 |
| middle of the W | 2026-11-26 | ₹140.49 |
| 2nd bottom -1.8% | 2026-12-04 | ₹128.10 |
| Pivot | 2026-11-26 | ₹140.49 |
| Last close | 2026-12-07 | ₹132.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.9% under the year's high ₹196.45 (2026-07-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.1% from ₹117.07 (2026-06-01) to ₹147.60 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 7.5%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 27.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.2% from the peak ₹147.60 (2026-11-12) to the low ₹128.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.2% against the Nifty 500's 1.4% over the same weeks: 9.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹128.10 (2026-12-04) is -1.8% against the first ₹130.51 (2026-11-18) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹140.49 (2026-11-26) is 4.8% below the peak ₹147.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹140.49 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹147.60 is 11.4% above the last close ₹132.55 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-07 over the pivot ₹179.80 on volume +124.3% vs normal; last close ₹132.55, -26.3% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Double bottom | 2025-12-24 | Breakout on 2026-06-19 over the pivot ₹157.00 on volume +1074.9% vs normal; last close ₹132.55, -15.6% from the pivot | no | clear uptrend |
| Base on top of base | 2026-06-04 | Breakout on 2026-06-19 over the pivot ₹150.00 on volume +1074.9% vs normal; last close ₹132.55, -11.6% from the pivot | no | clear uptrend, on top, second length, market new lows |
| Double bottom | 2026-04-29 | Breakout on 2026-06-04 over the pivot ₹137.39 on volume +712.0% vs normal; last close ₹132.55, -3.5% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
