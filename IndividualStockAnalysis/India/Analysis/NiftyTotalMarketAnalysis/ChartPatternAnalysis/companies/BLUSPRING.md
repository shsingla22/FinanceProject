# BLUSPRING — BLUSPRING ENTERPRISES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 36 sessions; pivot ₹172.03 is 16.4% above the last close ₹147.74.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/BLUSPRING.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,155). It ranks 1,155 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +109.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹147.74 | ₹181.90 | ₹43.98 | 18.8% | ₹152.93 | ₹127.08 | 635,887 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹181.90 | 2026-10-15 | ₹181.90 |
| 1st bottom | 2026-10-26 | ₹141.75 |
| middle of the W | 2026-11-11 | ₹172.03 |
| 2nd bottom -5.8% | 2026-11-30 | ₹133.53 |
| Pivot | 2026-11-11 | ₹172.03 |
| Last close | 2026-12-07 | ₹147.74 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 313.6% from ₹43.98 (2026-03-23) to ₹181.90 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.8%; the stock's usual weekly range 11.3%); ranges 12.2%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.6% from the peak ₹181.90 (2026-10-15) to the low ₹133.53 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.6% against the Nifty 500's 3.8% over the same weeks: 7.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹133.53 (2026-11-30) is -5.8% against the first ₹141.75 (2026-10-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹172.03 (2026-11-11) is 5.4% below the peak ₹181.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹172.03 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-04 | Breakout on 2026-09-24 over the pivot ₹139.80 on volume +200.4% vs normal; last close ₹147.74, +5.7% from the pivot | no | second length |
| High tight flag | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹131.82 on volume +80.3% vs normal; last close ₹147.74, +12.1% from the pivot | no | pole weeks |
| Double bottom | 2026-07-03 | Breakout on 2026-08-21 over the pivot ₹124.74 on volume +158.2% vs normal; last close ₹147.74, +18.4% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-04-15 | Breakout on 2026-05-20 over the pivot ₹71.88 on volume +113.3% vs normal; last close ₹147.74, +105.5% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
