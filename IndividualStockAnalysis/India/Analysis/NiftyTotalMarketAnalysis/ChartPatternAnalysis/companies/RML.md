# RML — RANE (MADRAS) LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 43 sessions; pivot ₹1,388.00 is 25.1% above the last close ₹1,109.50.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/RML.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 948). It ranks 948 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +44.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,109.50 | ₹1,440.00 | ₹608.50 | 22.9% | ₹1,192.47 | ₹1,158.51 | 37,521 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,437.30 | 2026-10-06 | ₹1,437.30 |
| 1st bottom | 2026-10-23 | ₹1,125.30 |
| middle of the W | 2026-11-03 | ₹1,388.00 |
| 2nd bottom -2.5% | 2026-11-26 | ₹1,097.70 |
| Pivot | 2026-11-03 | ₹1,388.00 |
| Last close | 2026-12-07 | ₹1,109.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.2% under the year's high ₹1,440.00 (2026-09-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 136.2% from ₹608.50 (2026-03-30) to ₹1,437.30 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 9.2%, 5.8%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.6% from the peak ₹1,437.30 (2026-10-06) to the low ₹1,097.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,097.70 (2026-11-26) is -2.5% against the first ₹1,125.30 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,388.00 (2026-11-03) is 3.4% below the peak ₹1,437.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,388.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹953.55 on volume +332.2% vs normal; last close ₹1,109.50, +16.4% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half |
| Saucer with handle | 2025-06-17 | Breakout on 2026-06-16 over the pivot ₹966.80 on volume +332.2% vs normal; last close ₹1,109.50, +14.8% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, no wedge |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹953.55 on volume +332.2% vs normal; last close ₹1,109.50, +16.4% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹966.80 on volume +332.2% vs normal; last close ₹1,109.50, +14.8% from the pivot | no | clear uptrend |
| Double bottom | 2025-11-06 | Breakout on 2026-01-01 over the pivot ₹806.00 on volume -26.8% vs normal; last close ₹1,109.50, +37.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
