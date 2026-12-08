# BODALCHEM — BODAL CHEMICALS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 48 sessions; pivot ₹181.37 is 28.8% above the last close ₹140.81.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/BODALCHEM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,085). It ranks 1,085 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +161.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹140.81 | ₹207.70 | ₹42.81 | 32.2% | ₹154.09 | ₹117.09 | 460,651 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹207.70 | 2026-09-28 | ₹207.70 |
| 1st bottom | 2026-10-27 | ₹132.60 |
| middle of the W | 2026-11-03 | ₹181.37 |
| 2nd bottom -4.1% | 2026-11-26 | ₹127.11 |
| Pivot | 2026-11-03 | ₹181.37 |
| Last close | 2026-12-07 | ₹140.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 385.2% from ₹42.81 (2026-03-16) to ₹207.70 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 13.7%, 7.5%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 38.8% from the peak ₹207.70 (2026-09-28) to the low ₹127.11 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 38.8% against the Nifty 500's 3.8% over the same weeks: 10.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.3 months, 2026-09-28 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹127.11 (2026-11-26) is -4.1% against the first ₹132.60 (2026-10-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹181.37 (2026-11-03) is 12.7% below the peak ₹207.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹181.37 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-11-03 | Flag forming for 24 sessions; pivot ₹181.37 is 28.8% above the last close ₹140.81 | no | clear uptrend, pole weeks, flag depth |
| Base on top of base | 2026-04-07 | Breakout on 2026-05-07 over the pivot ₹71.49 on volume +57.7% vs normal; last close ₹140.81, +97.0% from the pivot | no | clear uptrend, market new lows |
| Saucer with handle | 2025-09-18 | Breakout on 2026-04-06 over the pivot ₹59.90 on volume +412.4% vs normal; last close ₹140.81, +135.1% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
