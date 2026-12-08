# BGRENERGY — BGR ENERGY SYSTEMS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 277 sessions; pivot ₹366.00 is 11.6% above the last close ₹327.90.** Does not qualify — fails depth, vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/BGRENERGY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,207). It ranks 1,207 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹327.90 | ₹434.00 | ₹218.00 | 24.4% | ₹298.89 | ₹288.90 | 79,743 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹490.80 | 2025-10-24 | ₹490.80 |
| 1st bottom | 2026-04-01 | ₹240.10 |
| middle of the W | 2026-04-17 | ₹366.00 |
| 2nd bottom +2.5% | 2026-08-06 | ₹246.10 |
| Pivot | 2026-04-17 | ₹366.00 |
| Last close | 2026-12-07 | ₹327.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 1322.6% from ₹34.50 (2024-10-28) to ₹490.80 (2025-10-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 13.4%, 8.0%, 10.0%, 6.2%, 11.6%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 32.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-10-16); 1 such down week(s) (2026-04-30) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 51.1% from the peak ₹490.80 (2025-10-24) to the low ₹240.10 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 51.1% against the Nifty 500's 14.8% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.4 months, 2025-10-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹246.10 (2026-08-06) is +2.5% against the first ₹240.10 (2026-04-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹366.00 (2026-04-17) is 25.4% below the peak ₹490.80 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹366.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-10 | Breakout on 2026-12-07 over the pivot ₹325.00 on volume +62.9% vs normal; last close ₹327.90, +0.9% from the pivot | no | clear uptrend, vs market, handle length, upper half, no wedge, handle drop |
| Flat base | 2026-10-19 | Breakout on 2026-12-07 over the pivot ₹325.00 on volume +62.9% vs normal; last close ₹327.90, +0.9% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-11-04 | Breakout on 2026-12-07 over the pivot ₹323.00 on volume +62.9% vs normal; last close ₹327.90, +1.5% from the pivot | no | clear uptrend, market new lows |
| Cup with handle | 2026-10-19 | Breakout on 2026-11-04 over the pivot ₹295.80 on volume +86.1% vs normal; last close ₹327.90, +10.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half |
| Base on top of base | 2026-09-22 | Breakout on 2026-10-12 over the pivot ₹281.00 on volume +135.7% vs normal; last close ₹327.90, +16.7% from the pivot | no | clear uptrend, on top, second length |
| Flat base | 2026-08-27 | Breakout on 2026-09-22 over the pivot ₹269.75 on volume +21.5% vs normal; last close ₹327.90, +21.6% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
