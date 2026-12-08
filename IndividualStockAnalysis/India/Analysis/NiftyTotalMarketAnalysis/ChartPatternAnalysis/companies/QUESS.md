# QUESS — Quess Corp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹356.60 is 4.2% above the last close ₹342.35.** Does not qualify — fails upper half, above 10wk.

![weekly chart with the general market](../charts/QUESS.png)

**The market around it.** It ranks 826 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +60.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹342.35 | ₹388.75 | ₹166.30 | 11.9% | ₹327.32 | ₹308.40 | 286,045 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹388.75 | 2026-08-31 | ₹388.75 |
| 1st bottom | 2026-09-08 | ₹324.00 |
| middle of the W | 2026-09-22 | ₹372.25 |
| 2nd bottom -2.4% | 2026-10-09 | ₹316.25 |
| Pivot | 2026-11-11 | ₹356.60 |
| Last close | 2026-12-07 | ₹342.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 133.8% from ₹166.30 (2026-03-30) to ₹388.75 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 9.9%, 12.1%, 8.1%, 7.3%, 5.9%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 40.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.6% from the peak ₹388.75 (2026-08-31) to the low ₹316.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.6% against the Nifty 500's 7.8% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹316.25 (2026-10-09) is -2.4% against the first ₹324.00 (2026-09-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹372.25 (2026-09-22) is 4.2% below the peak ₹388.75 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹356.60 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹317.00 on 2026-11-26, 5.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹317.00 against the base's midpoint ₹352.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹317.00 against the 10-week average ₹326.92 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.1% from the pivot ₹356.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹356.60 is 4.2% above the last close ₹342.35 | no | flat length |
| Cup with handle | 2026-08-31 | Breakout on 2026-09-21 over the pivot ₹359.85 on volume -4.5% vs normal; last close ₹342.35, -4.9% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-07-31 | Breakout on 2026-08-26 over the pivot ₹350.75 on volume +596.6% vs normal; last close ₹342.35, -2.4% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹319.95 on volume +1625.9% vs normal; last close ₹342.35, +7.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Flat base | 2026-05-05 | Breakout on 2026-06-30 over the pivot ₹254.70 on volume +204.1% vs normal; last close ₹342.35, +34.4% from the pivot | no | clear uptrend, flat depth, sideways |
| Double bottom | 2025-10-28 | Breakout on 2026-01-07 over the pivot ₹220.00 on volume +16.7% vs normal; last close ₹342.35, +55.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
