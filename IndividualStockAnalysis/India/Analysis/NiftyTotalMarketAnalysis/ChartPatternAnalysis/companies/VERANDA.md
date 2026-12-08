# VERANDA — VERANDA LEARNING SOL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-08 over the pivot ₹32.58 on volume -98.3% vs normal; last close ₹20.23, -37.9% from the pivot.** Does not qualify — fails vs market, base length, second bottom, breakout volume.

![weekly chart with the general market](../charts/VERANDA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,134). It ranks 1,134 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹20.23 | ₹43.84 | ₹17.36 | 53.8% | ₹29.93 | ₹31.14 | 1,032,132 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹35.70 | 2026-08-04 | ₹35.70 |
| 1st bottom | 2026-09-16 | ₹28.20 |
| middle of the W | 2026-09-28 | ₹32.58 |
| 2nd bottom -4.6% | 2026-10-06 | ₹26.90 |
| Pivot | 2026-09-28 | ₹32.58 |
| Breakout | 2026-10-08 | ₹32.76 |
| Last close | 2026-12-07 | ₹20.23 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.9% under the year's high ₹36.38 (2025-10-28); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 105.7% from ₹17.36 (2026-03-19) to ₹35.70 (2026-08-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 21.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 15.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.7% from the peak ₹35.70 (2026-08-04) to the low ₹26.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.7% against the Nifty 500's 7.9% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.1 months, 2026-08-04 to 2026-10-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹26.90 (2026-10-06) is -4.6% against the first ₹28.20 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹32.58 (2026-09-28) is 8.8% below the peak ₹35.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹32.58 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -98.3% against the 50-day average on 2026-10-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹32.76, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-28 | Breakout on 2026-07-06 over the pivot ₹33.63 on volume +279.2% vs normal; last close ₹20.23, -39.8% from the pivot — since fallen below the base's last low | no | saucer shallow, rounded, vs market, above 10wk, no wedge |
| High tight flag | 2026-05-21 | Breakout on 2026-07-06 over the pivot ₹33.63 on volume +279.2% vs normal; last close ₹20.23, -39.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, pole gain |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
