# MOTISONS — MOTISONS JEWELLERS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-17 over the pivot ₹17.50 on volume +406.6% vs normal; last close ₹13.01, -25.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/MOTISONS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,172). It ranks 1,172 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹13.01 | ₹19.78 | ₹10.62 | 34.2% | ₹14.54 | ₹14.84 | 27,152,193 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹17.70 | 2026-08-24 | ₹17.70 |
| 1st bottom | 2026-09-01 | ₹15.67 |
| middle of the W | 2026-09-04 | ₹17.50 |
| 2nd bottom -4.1% | 2026-09-16 | ₹15.02 |
| Pivot | 2026-09-04 | ₹17.50 |
| Breakout | 2026-09-17 | ₹17.94 |
| Last close | 2026-12-07 | ₹13.01 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.9% under the year's high ₹20.81 (2025-08-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.7% from ₹10.62 (2026-01-27) to ₹17.70 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 22.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 52.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.1% from the peak ₹17.70 (2026-08-24) to the low ₹15.02 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.1% against the Nifty 500's 4.8% over the same weeks: 3.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-08-24 to 2026-09-17 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹15.02 (2026-09-16) is -4.1% against the first ₹15.67 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹17.50 (2026-09-04) is 1.1% below the peak ₹17.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹17.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +406.6% against the 50-day average on 2026-09-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹17.94, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-14 | Breakout on 2026-09-17 over the pivot ₹17.70 on volume +406.6% vs normal; last close ₹13.01, -26.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-02-13 | Breakout on 2026-08-14 over the pivot ₹16.34 on volume +927.0% vs normal; last close ₹13.01, -20.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-16 | Breakout on 2026-08-14 over the pivot ₹15.08 on volume +927.0% vs normal; last close ₹13.01, -13.7% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-09-17, broke out the same day) | no | clear uptrend, vs market, base length, upper half, above 10wk |
| Flat base | 2026-06-16 | Breakout on 2026-08-14 over the pivot ₹16.34 on volume +927.0% vs normal; last close ₹13.01, -20.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
