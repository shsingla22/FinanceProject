# RALLIS — Rallis India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 36 sessions; pivot ₹194.44 is 7.2% above the last close ₹181.46.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart with the general market](../charts/RALLIS.png)

**The market around it.** It ranks 925 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -31.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹181.46 | ₹298.40 | ₹180.60 | 39.2% | ₹190.06 | ₹209.97 | 488,674 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹206.86 | 2026-10-15 | ₹206.86 |
| 1st bottom | 2026-10-30 | ₹182.10 |
| middle of the W | 2026-11-05 | ₹194.44 |
| 2nd bottom -0.8% | 2026-12-04 | ₹180.60 |
| Pivot | 2026-11-05 | ₹194.44 |
| Last close | 2026-12-07 | ₹181.46 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.6% under the year's high ₹306.80 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.0% from ₹193.40 (2026-10-09) to ₹206.86 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 4.7%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.7% from the peak ₹206.86 (2026-10-15) to the low ₹180.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.7% against the Nifty 500's 3.8% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹180.60 (2026-12-04) is -0.8% against the first ₹182.10 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹194.44 (2026-11-05) is 6.0% below the peak ₹206.86 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹194.44 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Flat base forming for 36 sessions; pivot ₹206.86 is 14.0% above the last close ₹181.46 | no | clear uptrend, prior uptrend |
| Flat base | 2026-06-22 | Breakout on 2026-07-15 over the pivot ₹236.19 on volume +583.0% vs normal; last close ₹181.46, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2025-12-30 | Breakout on 2026-02-17 over the pivot ₹288.00 on volume +18.1% vs normal; last close ₹181.46, -37.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
