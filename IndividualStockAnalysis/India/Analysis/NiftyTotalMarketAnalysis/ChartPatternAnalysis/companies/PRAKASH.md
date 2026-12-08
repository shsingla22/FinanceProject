# PRAKASH — PRAKASH INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 271 sessions; pivot ₹159.00 is 48.9% above the last close ₹106.78.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/PRAKASH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,159). It ranks 1,159 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -20.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹106.78 | ₹159.00 | ₹105.92 | 32.8% | ₹113.18 | ₹125.52 | 558,744 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹172.90 | 2025-11-03 | ₹172.90 |
| 1st bottom | 2026-01-27 | ₹110.24 |
| middle of the W | 2026-05-07 | ₹159.00 |
| 2nd bottom -0.2% | 2026-10-26 | ₹110.02 |
| Pivot | 2026-05-07 | ₹159.00 |
| Last close | 2026-12-07 | ₹106.78 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.4% under the year's high ₹190.90 (2025-08-05); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.5% from ₹132.51 (2025-03-03) to ₹172.90 (2025-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 7.1%, 5.7%, 4.2%, 5.2%, 5.0%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 23.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.4% from the peak ₹172.90 (2025-11-03) to the low ₹110.02 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.4% against the Nifty 500's 14.8% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.1 months, 2025-11-03 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹110.02 (2026-10-26) is -0.2% against the first ₹110.24 (2026-01-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹159.00 (2026-05-07) is 8.0% below the peak ₹172.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹159.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Right side of the W forming for 78 sessions; pivot ₹129.00 is 20.8% above the last close ₹106.78 | no | clear uptrend, vs market |
| Flat base | 2026-09-30 | Flat base forming for 46 sessions; pivot ₹129.00 is 20.8% above the last close ₹106.78 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Cup with handle | 2025-12-31 | Breakout on 2026-04-27 over the pivot ₹144.40 on volume +81.5% vs normal; last close ₹106.78, -26.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded |
| Double bottom | 2025-12-31 | Breakout on 2026-04-16 over the pivot ₹140.50 on volume -17.9% vs normal; last close ₹106.78, -24.0% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹128.90 on volume -2.4% vs normal; last close ₹106.78, -17.2% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
