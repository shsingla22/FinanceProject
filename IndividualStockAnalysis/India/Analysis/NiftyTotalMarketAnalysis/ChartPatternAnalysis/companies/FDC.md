# FDC — FDC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 300 sessions; pivot ₹442.00 is 24.5% above the last close ₹355.15.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/FDC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 792). It ranks 792 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹355.15 | ₹442.00 | ₹312.95 | 19.7% | ₹362.42 | ₹373.56 | 206,744 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹527.80 | 2025-09-19 | ₹527.80 |
| 1st bottom | 2026-03-30 | ₹312.95 |
| middle of the W | 2026-07-09 | ₹442.00 |
| 2nd bottom +2.7% | 2026-10-09 | ₹321.30 |
| Pivot | 2026-07-09 | ₹442.00 |
| Last close | 2026-12-07 | ₹355.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.6% under the year's high ₹604.15 (2024-09-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.1% from ₹366.25 (2025-03-03) to ₹527.80 (2025-09-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.0%, 7.7%, 3.4%, 5.5%, 7.8%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 22.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-05-29, 2026-10-30); 2 such down week(s) (2026-06-05, 2026-08-07) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 40.7% from the peak ₹527.80 (2025-09-19) to the low ₹312.95 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.7% against the Nifty 500's 14.8% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 14.6 months, 2025-09-19 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹321.30 (2026-10-09) is +2.7% against the first ₹312.95 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹442.00 (2026-07-09) is 16.3% below the peak ₹527.80 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹442.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-04 | Second base forming for 23 sessions; pivot ₹396.85 is 11.7% above the last close ₹355.15 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-09-21 | Breakout on 2026-10-28 over the pivot ₹364.90 on volume +1219.8% vs normal; last close ₹355.15, -2.7% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-09-21 | Breakout on 2026-10-28 over the pivot ₹364.90 on volume +1219.8% vs normal; last close ₹355.15, -2.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Flat base | 2026-09-21 | Breakout on 2026-10-28 over the pivot ₹365.60 on volume +1219.8% vs normal; last close ₹355.15, -2.9% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
