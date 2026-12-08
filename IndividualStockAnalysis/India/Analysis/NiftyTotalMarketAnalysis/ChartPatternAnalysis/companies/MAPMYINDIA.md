# MAPMYINDIA — C.E. Info Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹970.85 is 22.8% above the last close ₹790.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/MAPMYINDIA.png)

**The market around it.** It ranks 853 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -52.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹790.80 | ₹1,810.00 | ₹785.50 | 56.3% | ₹835.87 | ₹914.57 | 133,048 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,033.00 | 2026-08-31 | ₹1,033.00 |
| 1st bottom | 2026-09-16 | ₹865.60 |
| middle of the W | 2026-09-22 | ₹969.80 |
| 2nd bottom -3.7% | 2026-10-01 | ₹833.15 |
| Pivot | 2026-11-04 | ₹970.85 |
| Last close | 2026-12-07 | ₹790.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.3% under the year's high ₹1,998.00 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.9% from ₹795.00 (2026-03-30) to ₹1,033.00 (2026-08-31) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 21.3%, 7.3%, 8.9%, 4.0%, 5.7%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 39.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.3% from the peak ₹1,033.00 (2026-08-31) to the low ₹833.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.3% against the Nifty 500's 6.8% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹833.15 (2026-10-01) is -3.7% against the first ₹865.60 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹969.80 (2026-09-22) is 6.1% below the peak ₹1,033.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹970.85 (2026-11-04) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹785.50 on 2026-12-07, 5.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹785.50 against the base's midpoint ₹933.08 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹785.50 against the 10-week average ₹835.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 19.1% from the pivot ₹970.85 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Flat base forming for 23 sessions; pivot ₹970.85 is 22.8% above the last close ₹790.80 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
