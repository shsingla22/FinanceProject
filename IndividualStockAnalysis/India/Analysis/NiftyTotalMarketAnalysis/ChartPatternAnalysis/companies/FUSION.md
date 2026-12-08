# FUSION — FUSION FINANCE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 17 sessions; pivot ₹161.89 is 8.2% above the last close ₹149.66.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/FUSION.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,032). It ranks 1,032 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹149.66 | ₹243.00 | ₹126.81 | 38.4% | ₹152.65 | ₹181.50 | 922,017 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹173.25 | 2026-11-12 | ₹173.25 |
| 1st bottom | 2026-11-20 | ₹152.55 |
| middle of the W | 2026-11-26 | ₹161.89 |
| 2nd bottom -4.2% | 2026-12-07 | ₹146.12 |
| Pivot | 2026-11-26 | ₹161.89 |
| Last close | 2026-12-07 | ₹149.66 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.7% under the year's high ₹243.00 (2026-07-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.6% from ₹126.81 (2026-10-30) to ₹173.25 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 25.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.7% from the peak ₹173.25 (2026-11-12) to the low ₹146.12 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 1.4% over the same weeks: 11.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹146.12 (2026-12-07) is -4.2% against the first ₹152.55 (2026-11-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹161.89 (2026-11-26) is 6.6% below the peak ₹173.25 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹161.89 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹173.25 is 15.8% above the last close ₹149.66 | no | clear uptrend, flat length, flat depth, sideways |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-03 over the pivot ₹224.77 on volume +301.2% vs normal; last close ₹149.66, -33.4% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, on top, market new lows |
| Cup with handle | 2026-02-26 | Breakout on 2026-04-29 over the pivot ₹186.69 on volume +177.1% vs normal; last close ₹149.66, -19.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout |
| Double bottom | 2025-06-25 | Breakout on 2026-02-26 over the pivot ₹200.09 on volume +433.6% vs normal; last close ₹149.66, -25.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
